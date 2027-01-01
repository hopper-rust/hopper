#!/usr/bin/env python3
"""Actual original/native CLI plus JVM and stock rustc for owned arrays.

Original immutable-binding bugs are recorded as raw compiler refusals, not
silently repaired. Runtime instruments the exact emitted snippets outside the
array operations; it does not execute Minecraft or claim SDK/gameplay parity.
"""
import argparse
import ast
from pathlib import Path
import subprocess
import tempfile
import hashlib
import json
import re
import copy

IMPORTS="""package demo;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Main {
"""
def source(body,keys=False):
    return IMPORTS+('static final KeyMapping KEY = new KeyMapping("key.a.go", GLFW.GLFW_KEY_N, "a");\n' if keys else '')+'void init(){ClientTickEvents.END_CLIENT_TICK.register(client -> {\n'+body+'\n});}\n}'
def cases():
    # Observations after the exact emitted snippet expose array contents.
    # Cases with a return rely on actual host call counts instead.
    yield "historical_dynamic_index","int n = 1; int[] items = new int[3]; items[n] = 1;",["items[n]"],True,True
    yield "dynamic_length_live_mutation","int size=3; int n=1; int[] items=new int[size]; items[n]=4; items[n]+=2; items[n]++;",["items[n]"],True,False
    yield "reassigned_index","int n=0; int[] items=new int[3]; items[n]=2; n=2; items[n]=4;",["items[0]","items[1]","items[2]","n"],True,False
    yield "branch_merge","int n=0; if(client.isPaused()){n=1;}else{n=1;} int[] items=new int[]{2,3}; items[n]+=4;",["items[n]"],True,False
    yield "boolean_elements","int n=1; boolean[] flags=new boolean[2]; flags[n]=true; if(flags[n] && client.isPaused()) return;",[],True,False
    yield "two_arrays","int n=1; int[] a=new int[]{1,2}; int[] b=new int[]{3,4}; a[n]=b[n];",["a[n]","b[n]"],True,False
    yield "length_as_index","int size=3; int[] items=new int[size]; int n=items.length-1; items[n]=6;",["items[n]","n"],True,False
    yield "live_conditional_elements","int n=1; int[] items=new int[3]; if(client.isPaused()) {items[n]=0;}else{items[n]=7;} if(items[n]>3 && client.isPaused()) return;",[],True,False
    for name,body in [
        ("alias_escape","int n=1; int[] items=new int[3]; consume(items); items[n]=1;"),
        ("aliased_array","int n=1; int[] items=new int[3]; int[] other=items; other[n]=1;"),
        ("out_of_bounds","int n=3; int[] items=new int[3]; items[n]=1;"),
        ("negative_index","int n=-1; int[] items=new int[3]; items[n]=1;"),
        ("conflicting_index","int n=0; if(client.isPaused())n=1; int[] items=new int[3]; items[n]=1;"),
        ("side_effect_index","int n=1; int[] items=new int[3]; items[n++]=1;"),
        ("unbounded_length","int n=4097; int[] items=new int[n]; items[0]=1;"),
        ("capture","int n=1; int[] items=new int[3]; other.run(()->items[n]=1);"),
        ("rebind","int n=1; int[] items=new int[3]; items=new int[4]; items[n]=1;"),
        ("overflow","int n=-(-2147483648); int[] items=new int[3]; items[0]=n;"),
    ]:yield name,body,[],False,False

def invoke(args,cwd=None):
    return subprocess.run([str(x) for x in args],cwd=cwd,text=True,capture_output=True,timeout=60)
def report(exe,repo,text):
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/"Main.java";f.write_text(text,encoding="utf-8")
        p=invoke([exe,"convert",f.parent,"--json"],repo)
        if p.returncode:raise RuntimeError(p.stderr)
        return json.loads(p.stdout)
def runtime_result(cmd,root):
    p=invoke(cmd,root)
    if p.returncode: return {"ok":False,"error":p.stderr[-1500:],"stdout":p.stdout}
    return {"ok":True,"stdout":p.stdout}
def source_observations(items,lang):
    if lang=="java":return "\n".join(f'System.out.println("value="+({x}));' for x in items)
    return "\n".join(f'println!("value={{}}", {x});' for x in items)
def jvm(java,text,obs):
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);f=root/"Probe.java"
        f.write_text(f"""class Probe {{
    static class Host {{
        boolean paused; int calls;
        Host(boolean v) {{ paused=v; }}
        boolean isPaused() {{ calls++; return paused; }}
    }}
    static void tick(Host client) {{
{text}
{source_observations(obs,"java")}
    }}
    public static void main(String[] args) {{
        for(boolean p : new boolean[]{{false,true}}) {{
            Host client = new Host(p); tick(client);
            System.out.println("paused="+p+" calls="+client.calls);
        }}
    }}
}}
""",encoding="utf-8")
        return runtime_result([java,f],root)
def rust_runtime(rustc,r,obs):
    hooks=r.get("hooks",{}).get("client_tick_post",[])
    if len(hooks)!=1 or any("TODO (Java)" in l for l in hooks[0]["lines"]):
        return {"ok":False,"error":"No completely translated hook"}
    lines="\n".join(hooks[0]["lines"])
    # Instrumentation uses the same known nonnegative local index as emitted
    # Rust; direct observer assignments are not part of the port.
    obs_r=[x.replace("[n]","[n as usize]") for x in obs]
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);f=root/"probe.rs";exe=root/"probe"
        f.write_text(f"""struct Host {{ paused:bool, calls:u32 }}
impl Host {{ fn is_paused(&mut self)->bool {{ self.calls+=1; self.paused }} }}
fn tick(host:&mut Host) {{
{lines}
{source_observations(obs_r,"rust")}
}}
fn main() {{
    for paused in [false,true] {{
        let mut host=Host{{paused,calls:0}}; tick(&mut host);
        println!("paused={{paused}} calls={{}}",host.calls);
    }}
}}
""",encoding="utf-8")
        built=runtime_result([rustc,f,"--edition=2021","-o",exe],root)
        if not built["ok"]:return built
        return runtime_result([exe],root)
def repair_mut_for_oracle(report):
    """Diagnostic-only minimal repair of E0596 in original generated output.

    This is explicitly not the original raw report. Only owned local Vec
    declarations with a directly observed indexed mutation are changed.
    """
    fixed=copy.deepcopy(report); repaired=[]
    for blocks in fixed.get("hooks",{}).values():
        for block in blocks:
            lines=block["lines"]
            names=set()
            for line in lines:
                m=re.match(r"^\s*([A-Za-z_][A-Za-z_0-9]*)\[.+\]\s*(?:[+*/%\-]?=)\s+",line)
                if m:names.add(m.group(1))
            for i,line in enumerate(lines):
                m=re.match(r"^(\s*)let ([A-Za-z_][A-Za-z_0-9]*) = vec!\[",line)
                if m and m.group(2) in names:
                    lines[i]=m.group(1)+"let mut "+line[len(m.group(1))+4:]
                    repaired.append(m.group(2))
    return fixed,repaired
def historic_cases(repo):
    p=repo/"blood/converter/state_differential.py"
    tree=ast.parse(p.read_text()); selected=[]
    for n in tree.body:
        if isinstance(n,ast.FunctionDef) and n.name=="source":selected.append(n)
        if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="fixtures" for t in n.targets):selected.append(n)
    scope={}
    # Only evaluate this checked-in fixture data declaration and source wrapper,
    # not the prior harness's external tool execution or argument parsing.
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(p),"exec"),scope)
    return {k:v for k,v in scope["fixtures"].items() if k.startswith("array_")}
def main():
    pa=argparse.ArgumentParser(description=__doc__)
    for name in ("native","prior","rust","rustc"):
        pa.add_argument("--"+name,type=Path,required=True)
    pa.add_argument("--java",default="/usr/bin/java")
    pa.add_argument("--root",default=Path(__file__).resolve().parents[2],type=Path)
    pa.add_argument("--out",type=Path,required=True)
    a=pa.parse_args(); rows=[]; regression=[]
    for name,body,obs,pos,keys in cases():
        text=source(body,keys)
        old=report(a.prior,a.root,text);actual=report(a.native,a.root,text);original=report(a.rust,a.root,text)
        row={"case":name,"positive":pos,"prior_converted":old["converted"],"native_converted":actual["converted"],"rust_converted":original["converted"],
             "exact_original_report":actual==original,"unchanged_prior_report":actual==old,
             "native_hooks":actual.get("hooks",{}),"rust_hooks":original.get("hooks",{})}
        if pos:
            j=jvm(a.java,body,obs); n=rust_runtime(a.rustc,actual,obs); r=rust_runtime(a.rustc,original,obs)
            row.update(java=j,native_runtime=n,original_raw_runtime=r,
                       native_jvm_equal=j.get("ok") and n.get("ok") and j["stdout"]==n["stdout"],
                       original_jvm_equal=j.get("ok") and r.get("ok") and j["stdout"]==r["stdout"])
            if not r.get("ok") and "E0596" in r.get("error",""):
                repaired,names=repair_mut_for_oracle(original)
                rr=rust_runtime(a.rustc,repaired,obs)
                row.update(original_diagnostic_mut_only_names=names,original_diagnostic_mut_only_runtime=rr,
                           native_exact_after_original_mut_fix=actual==repaired,
                           original_diagnostic_mut_only_jvm_equal=rr.get("ok") and j.get("ok") and rr["stdout"]==j["stdout"])
        rows.append(row)
    for name,text in historic_cases(a.root).items():
        old=report(a.prior,a.root,text);new=report(a.native,a.root,text);original=report(a.rust,a.root,text)
        regression.append({"case":name,"old_exact_original":old==original,"new_exact_original":new==original,
                           "unchanged_prior_report":new==old,"prior_converted":old["converted"],"native_converted":new["converted"],
                           "rust_converted":original["converted"]})
    proof={"scope":"Actual default folder CLI, original CLI, generated Rust and real JVM source execution on deterministic local hook stub",
           "native_sha256":hashlib.sha256(a.native.read_bytes()).hexdigest(),
           "prior_sha256":hashlib.sha256(a.prior.read_bytes()).hexdigest(),
           "rust_sha256":hashlib.sha256(a.rust.read_bytes()).hexdigest(),
           "rows":rows,"original_regression":regression}
    a.out.write_text(json.dumps(proof,indent=2)+"\n")
    for r in rows:print(r["case"],"new/rust/prior",r["native_converted"],r["rust_converted"],r["prior_converted"],
                        "native JVM",r.get("native_jvm_equal"),"raw Rust JVM",r.get("original_jvm_equal"),"prior exact",r["unchanged_prior_report"])
    for r in regression:print("historic",r)
    if not all(r.get("native_jvm_equal") for r in rows if r["positive"]):raise SystemExit("Positive runtime mismatch")
    if not all(r["unchanged_prior_report"] for r in rows if not r["positive"]):raise SystemExit("Negative report changed")
    if not all(r["unchanged_prior_report"] or r["case"]=="array_dynamic_index" for r in regression):raise SystemExit("Original array regression")
if __name__=="__main__":main()
