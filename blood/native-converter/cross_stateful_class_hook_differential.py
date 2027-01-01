#!/usr/bin/env python3
"""Cross-class retained state and exact primitive helper runtime replay."""
import argparse
import json
from pathlib import Path
from stateful_class_hook_differential import report, digest, invoke, summary
import tempfile
from nested_stateful_class_hook_differential import MIXED, DEFAULT, REG, source, java_runtime, rust_runtime
from linked_class_hook_differential import cases as linked_cases

CALC = "static class Calc { static int adjust(int n){return n*3+1;} }"
LEDGER = """static class Ledger {
 private static int tally=5;
 static int bump(int n){tally+=Calc.adjust(n);return tally;}
 static int value(){return tally;}
}
"""
CROSS = MIXED.replace("add(n);SLOTS[0]+=n;","int m=Ledger.bump(n);add(m);SLOTS[0]+=m;").replace(
    "ticks+SEEN.size()+SLOTS[0]","ticks+SEEN.size()+SLOTS[0]+Ledger.value()")
PURE = MIXED.replace("add(n);SLOTS[0]+=n;","int m=Calc.adjust(n);add(m);SLOTS[0]+=m;")
CYCLE = CROSS.replace("static void tick(int n)", "static int base(int n){return n+4;} static void tick(int n)")
CYCLE_LEDGER = LEDGER.replace("Calc.adjust(n)","State.base(Calc.adjust(n))")
def cases():
    yield "retained_ledger_transitive_pure_calc",source(DEFAULT,CROSS,CALC+LEDGER),True,True
    yield "pure_sibling_direct_and_transitive",source(
        "State.tick(Calc.adjust(2)); int n=State.size(); if(n>4) State.tick(n);",PURE,CALC),True,False
    yield "cyclic_class_reference_acyclic_method_calls",source(
        "State.tick(State.size()); if(client.isPaused()) return; State.tick(-3);",CYCLE,CALC+CYCLE_LEDGER),True,True
    for name,text in [
        ("disconnected_sibling",source("State.tick(2);",CROSS,CALC+LEDGER+"static class Idle{static int value(){return 1;}}")),
        ("cross_direct_field",source("State.tick(2);",CROSS.replace("Ledger.value()","Ledger.tally"),CALC+LEDGER)),
        ("cross_field_initializer",source("State.tick(2);",CROSS,CALC+LEDGER.replace("tally=5","tally=State.size()"))),
        ("pure_call_initializer",source("State.tick(2);",CROSS,CALC+LEDGER.replace("tally=5","tally=Calc.adjust(1)"))),
        ("static_initializer",source("State.tick(2);",CROSS,CALC+LEDGER.replace("tally=5;","tally=5; static {tally++;}"))),
        ("unknown_receiver",source("State.tick(2);",CROSS.replace("Ledger.bump(n)","other.bump(n)"),CALC+LEDGER)),
        ("instance_qualified_static",source("State.tick(2);",CROSS.replace("int m=Ledger.bump(n);","Ledger alias=null; int m=alias.bump(n);"),CALC+LEDGER)),
        ("name_collision",source("State.tick(2);",CROSS,CALC+LEDGER+"static class calc{static int value(){return 8;}}")),
        ("cross_owned_list_accessor",source("State.tick(2);",CROSS,CALC+LEDGER.replace("static int value(){return tally;}","static int value(){return State.SEEN.size();}"))),
        ("unknown_pure_helper",source("State.tick(2);",CROSS,CALC+LEDGER.replace("tally+=Calc.adjust(n)","tally+=Unknown.adjust(n)"))),
        ("synchronized_helper",source("State.tick(2);",CROSS,CALC+LEDGER.replace("static int bump(int n)","static synchronized int bump(int n)"))),
        ("nullable_reference_projection",source("State.tick(2);",CROSS.replace("return last;","return Ledger.text();"),CALC+LEDGER.replace("private static int tally=5;","private static int tally=5; private static String saved=null; static String text(){return saved;}"))),
        ("collection_reference_argument",source("State.tick(2);",CROSS.replace("add(m);","Ledger.store(SEEN);add(m);"),CALC+LEDGER.replace("static int value(){return tally;}","static int value(){return tally;} static void store(List<Integer> ref){ref.add(1);}"))),
        ("partial_hook",source("State.tick(2); int n=State.size(); foreign(n);",CROSS,CALC+LEDGER))
    ]:
        yield name,text,False,False

# That older stateless lane correctly refused this retained field, but the
# new closed-state writer may now admit it without emitting an independent
# atomic or losing state. Prove the exact previous source and callback, not a
# weakened control assertion. Its prior refusal remains part of the record.
def legacy_retained_frontier(a):
    name,files,_=next(row for row in linked_cases() if row[0]=="retained_field")
    fs=[{"path":k,"text":v} for k,v in files.items()]
    old=report(a.prior,a.root,fs);native=report(a.native,a.root,fs);orig=report(a.rust,a.root,fs)
    def java_run():
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            inputs={**files,"net/fabricmc/api/ClientModInitializer.java":"package net.fabricmc.api; public interface ClientModInitializer {void onInitializeClient();}",
                    "net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java":REG,
                    "Runner.java":"""import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Runner {
 static void sample(int n){int x=Main.Numbers.twice(n);System.out.println(n+"|"+x+"|"+Main.Numbers.positive(x)+"|"+Main.Calc.retained);}
 public static void main(String[] args){
  new Main().onInitializeClient();
  for(int n=-2500;n<=2500;n++)sample(n);
  for(int n:new int[]{Integer.MIN_VALUE,Integer.MAX_VALUE,-1,0})sample(n);
  for(boolean paused:new boolean[]{false,true}){
   var c=new ClientTickEvents.Client(paused);ClientTickEvents.END_CLIENT_TICK.fire(c);
   System.out.println(paused+"|"+c.calls+"|"+Main.Calc.retained);
  }
 }
}
"""}
            paths=[]
            for file,content in inputs.items():
                p=root/file;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content);paths.append(p)
            compiled=invoke([a.java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",root,*paths],root,90)
            if compiled.returncode:return summary(compiled)
            return summary(invoke([a.java,"-cp",root,"Runner"],root,90))
    def rust_run(raw,release):
        classes=raw.get("classes",[])
        blocks=raw.get("hooks",{}).get("client_tick_post",[])
        if len(classes)!=1 or len(blocks)!=1 or raw["converted"]!=raw["statements"] or any("TODO (Java)" in x for x in blocks[0]["lines"]):
            return {"ok":False,"error":"Incomplete class/hook"}
        module,code=classes[0];hook="\n".join(blocks[0]["lines"])
        kept=(a.root/"core/src/convert/classes/kept.txt").read_text()
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);sub=root/"classes";sub.mkdir();(sub/f"{module}.rs").write_text(code)
            p=root/"main.rs";binary=root/"run"
            p.write_text(f"""mod classes {{
{kept}
pub mod {module};
}}
use classes::{module}::{{Calc,Numbers}};
use std::cell::Cell;
struct Host{{paused:bool,calls:Cell<i32>}}
impl Host{{fn is_paused(&self)->bool{{self.calls.set(self.calls.get()+1);self.paused}}}}
fn tick(host:&Host){{
{hook}
}}
fn sample(n:i32){{let x=Numbers::twice(n);println!("{{n}}|{{x}}|{{}}|{{}}",Numbers::positive(x),Calc::retained().get());}}
fn main(){{
 for n in -2500..=2500{{sample(n);}}
 for n in [i32::MIN,i32::MAX,-1,0]{{sample(n);}}
 for paused in [false,true]{{let host=Host{{paused,calls:Cell::new(0)}};tick(&host);println!("{{paused}}|{{}}|{{}}",host.calls.get(),Calc::retained().get());}}
}}
""")
            built=invoke([a.rustc,p,"--edition=2021","-o",binary]+(["-O"] if release else []),root,90)
            if built.returncode:return summary(built)
            return summary(invoke([binary],root,90))
    j=java_run();n=rust_run(native,False);r=rust_run(orig,True)
    proof={"case":name,"source":files,"prior_report":old,"native_report":native,"original_report":orig,
           "jvm":j,"native_debug":n,"original_release":r,"original_debug":rust_run(orig,False),
           "native_jvm_equal":j.get("ok") and n.get("ok") and j.get("stdout_sha256")==n.get("stdout_sha256"),
           "original_release_jvm_equal":j.get("ok") and r.get("ok") and j.get("stdout_sha256")==r.get("stdout_sha256")}
    if not proof["native_jvm_equal"] or not proof["original_release_jvm_equal"] or native["converted"]<=old["converted"]:
        raise RuntimeError("Previously refused retained class frontier did not pass actual runtime")
    return proof

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("native","prior","rust","rustc","out"):p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--java",default="/usr/bin/java")
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    a=p.parse_args();rows=[]
    for name,text,pos,ledger in cases():
        fs=[{"path":"Main.java","text":text}]
        old=report(a.prior,a.root,fs);native=report(a.native,a.root,fs);orig=report(a.rust,a.root,fs)
        row={"case":name,"source":text,"positive":pos,"ledger":ledger,
             "prior_converted":old["converted"],"native_converted":native["converted"],"original_converted":orig["converted"],
             "prior_classes":len(old.get("classes",[])),"native_classes":len(native.get("classes",[])),
             "original_classes":len(orig.get("classes",[])),"exact_original_report":native==orig,"unchanged_prior":native==old,
             "native_class_files":native.get("classes",[]),"native_hooks":native.get("hooks",{}),
             "original_class_files":orig.get("classes",[]),"original_hooks":orig.get("hooks",{})}
        if pos:
            j=java_runtime(a.java,text,True,False,"client_tick_post",ledger)
            n=rust_runtime(a.rustc,a.root,native,True,False,"client_tick_post",ledger=ledger)
            r=rust_runtime(a.rustc,a.root,orig,True,False,"client_tick_post",release=True,ledger=ledger)
            d=rust_runtime(a.rustc,a.root,orig,True,False,"client_tick_post",ledger=ledger)
            row.update(jvm=j,native_debug=n,original_release=r,original_debug=d,
                native_jvm_equal=j.get("ok") and n.get("ok") and j.get("stdout_sha256")==n.get("stdout_sha256"),
                original_release_jvm_equal=j.get("ok") and r.get("ok") and j.get("stdout_sha256")==r.get("stdout_sha256"))
        rows.append(row)
        print(name,row["native_converted"],row["native_classes"],row["unchanged_prior"],row.get("native_jvm_equal"),row.get("original_release_jvm_equal"),flush=True)
    proof={"scope":"Exact sibling static class method linkage, independent retained initializers, original/default folder CLIs, actual JVM registration stubs and native/original generated Rust",
           "native_sha256":digest(a.native),"prior_sha256":digest(a.prior),"rust_sha256":digest(a.rust),
           "kept_source_sha256":digest(a.root/"core/src/convert/classes/kept.txt"),"rows":rows,
           "legacy_retained_frontier":legacy_retained_frontier(a)}
    a.out.write_text(json.dumps(proof,indent=2)+"\n")
    if not all(r.get("native_jvm_equal") and r.get("original_release_jvm_equal") and r["native_converted"]>r["prior_converted"] for r in rows if r["positive"]):
        raise SystemExit("Cross-class admitted case or runtime mismatch")
    if not all(r["unchanged_prior"] for r in rows if not r["positive"]):raise SystemExit("Negative/control report changed")
if __name__=="__main__":main()
