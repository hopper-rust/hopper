#!/usr/bin/env python3
"""Actual unchanged Rust and native Blood linked-class exercise with fully imported sources.

Only source-keyed stateless multi-class hooks are admitted by the new bridge. The emitted
Rust runs through separately compiled modules on a deterministic host stub; this
does not assert Minecraft, network, ABI or GPU behavior.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

IMPORTS="""import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
"""
CALC="static int plus(int x) { int y = x + 1; return y + 2; }"
NUMBERS="static int twice(int x) { int y = Calc.plus(x); return y * 2; } static boolean positive(int x) { return x > 0; }"
BASE="int n = Numbers.twice(3); if (Numbers.positive(n) && client.isPaused()) return;"
def main_source(body=BASE,calc=CALC,numbers=NUMBERS,more="",foreign=False):
    classes=f"static class Calc {{ {calc} }}" if not foreign else ""
    pre="package demo; import demo.Support.Calc; " if foreign else ""
    return pre+IMPORTS+f"""class Main implements ClientModInitializer {{
{more}
{classes}
static class Numbers {{ {numbers} }}
public void onInitializeClient() {{
ClientTickEvents.END_CLIENT_TICK.register(client -> {{ {body} }});
}}
}}
"""
def cases():
    yield "same_module",{"Main.java":main_source()},True
    yield "mixed_prefix",{"Main.java":main_source("if (client.isPaused()) return; "+BASE)},True
    yield "negative_short_circuit",{"Main.java":main_source("int n = Numbers.twice(-100); if (Numbers.positive(n) && client.isPaused()) return;")},True
    yield "transitive_three_classes",{"Main.java":main_source(calc="static int plus(int x){int y=Base.adjust(x); return y+2;}",more="static class Base { static int adjust(int x) { int z=x+1; return z+1; } }")},True
    yield "same_class_and_foreign",{"Main.java":main_source(numbers="static int own(int x) { int y=Calc.plus(x); return y+1; } static int twice(int x) { int y=own(x); return y*2; } static boolean positive(int x) { return x>0; }")},True
    yield "foreign_file_nested",{"Main.java":main_source(foreign=True),"Support.java":"package demo; public class Support { public static class Calc { public static int plus(int x){ int y=x+1; return y+2;} } }"},True
    yield "retained_field",{"Main.java":main_source(calc="static int retained; static int plus(int x){int y=x+retained; return y+2;}")},False
    yield "unresolved_method",{"Main.java":main_source(calc="static int plus(int x){ return foreign(x); }")},False
    yield "wrong_receiver",{"Main.java":main_source("int n=Numbers.twice(3); other.use(n);")},False
    yield "name_collision",{"Main.java":main_source(more="static class calc { static boolean yes(int x) { return x > 0; } }")},False
    yield "prior_class_module",{"Main.java":main_source(foreign=True).replace("import demo.Support.Calc;",""),"Calc.java":"package demo; class Calc { "+CALC+" }"},False
def run(args,**kw):
    p=subprocess.run([str(x) for x in args],capture_output=True,text=True,check=True,timeout=60,**kw)
    return p.stdout
def rust(root,oracle,files):
    with tempfile.TemporaryDirectory() as t:
        folder=Path(t)
        for name,text in files.items():
            p=folder/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
        return json.loads(run([oracle,"convert",folder,"--json"],cwd=root))
def project(raw,is_blood):
    return {"classes":raw["classes"]["files"] if is_blood else raw.get("classes",[]),
            "hooks":raw.get("hooks",{}),"statements":raw["statements"],"converted":raw["converted"],
            "kept":raw["kept"],"sunrise":raw.get("sunrise",{})}
def execute(raw,compiler):
    classes=raw["classes"]
    assert classes
    name="main"
    hook=raw["hooks"]["client_tick_post"][0]["lines"]
    with tempfile.TemporaryDirectory() as t:
        root=Path(t); cls=root/"classes"; cls.mkdir()
        names=[]
        for module,code in classes:
            names.append(module);(cls/f"{module}.rs").write_text(code)
        decls=" ".join(f"pub mod {module};" for module in names)
        (root/"main.rs").write_text(f"""mod classes {{ {decls} }}
use std::cell::Cell;
struct Host {{ paused: bool, calls: Cell<u32> }}
impl Host {{
    fn is_paused(&self) -> bool {{ self.calls.set(self.calls.get()+1); self.paused }}
}}
fn tick(host: &Host) {{
{chr(10).join(hook)}
}}
fn main() {{
    for x in -2500..=2500 {{
        let n = classes::{name}::Numbers::twice(x);
        println!("{{x}} {{n}} {{}}",classes::{name}::Numbers::positive(n));
    }}
    for paused in [false,true] {{
        let host = Host {{paused,calls:Cell::new(0)}};
        tick(&host);
        println!("paused={{paused}} calls={{}}", host.calls.get());
    }}
}}
""")
        run([compiler,root/"main.rs","--edition=2021","-o",root/"run"])
        return run([root/"run"])
def quote_route(root,actual,oracle,compiler):
    source={'Quote.java':r'class Quote { static String render(int n) { return "say \"" + n + "\"; é=" + (n + 1); } }'}
    native_raw=rust(root,actual,source); reference_raw=rust(root,oracle,source)
    native=project(native_raw,False); reference=project(reference_raw,False)
    assert native_raw==reference_raw and native==reference and len(native["classes"])==1
    def execute_quote(raw):
        name,code=raw["classes"][0]
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); (root/f"{name}.rs").write_text(code)
            file=root/"main.rs"; binary=root/"run"
            file.write_text(f"mod {name}; fn main() {{ for n in -2500..=2500 {{ println!(\"{{}}\",{name}::Quote::render(n)); }} }}")
            run([compiler,file,"--edition=2021","-o",binary])
            return run([binary])
    n=execute_quote(native);r=execute_quote(reference)
    assert n==r and len(n.splitlines())==5001
    return {"exact_full_report":True,"runtime_equal_rows":5001,"source":source,"actual_module":native["classes"][0][1]}
def quote_oracle(root,compiler):
    # Extract the exact unchanged Rust declaration, not an independent Python
    # approximation. The same eight strings/offsets are asserted by the native
    # Blood scanner test; native cw_join and argument splitting are also tested.
    file=root/"core/src/convert/classes/writer.rs"
    original=file.read_text(); start=original.index("fn end_of_text("); end=original.index("\n}\n",start)+2
    fn=original[start:end]
    samples=["","abc",'"tail','abc"tail','a\\"b"tail','a\\\\"tail','é☀"tail','a\\"']
    expected=[-1,-1,0,3,4,3,5,-1]
    with tempfile.TemporaryDirectory() as t:
        root=Path(t);src=root/"quote.rs"; out=root/"quote"
        args=", ".join(json.dumps(x,ensure_ascii=False) for x in samples)
        src.write_text(fn+f"\nfn main() {{ for s in [{args}] {{ println!(\"{{}}\",end_of_text(s).map(|n|n as i64).unwrap_or(-1)); }} }}\n")
        run([compiler,src,"--edition=2021","-o",out])
        result=list(map(int,run([out]).splitlines()))
    assert result==expected,(result,expected)
    return {"samples":samples,"rust_utf8_offsets":result,"blood_native_test_expected":expected,
            "not_found":-1,"upstream_source_sha256":hashlib.sha256(file.read_bytes()).hexdigest()}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--native",required=True,type=Path);p.add_argument("--prior",required=True,type=Path)
    p.add_argument("--rust",required=True,type=Path);p.add_argument("--rustc",required=True,type=Path)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    p.add_argument("--out",type=Path)
    a=p.parse_args()
    rows=[]
    for name,files,positive in cases():
        old=rust(a.root,a.prior.resolve(),files);new=rust(a.root,a.native.resolve(),files)
        original=rust(a.root,a.rust.resolve(),files)
        n=project(new,False);r=project(original,False);before=project(old,False)
        exact=n==r and new==original
        runtime=None;error=None;unchanged=n==before and new==old
        if positive and n["converted"]>0 and not any("TODO (Java)" in l for b in n["hooks"].values() for row in b for l in row["lines"]):
            try:runtime=execute(n,a.rustc.resolve())==execute(r,a.rustc.resolve())
            except subprocess.CalledProcessError as e:error=e.stderr[-2000:]
        rows.append({"case":name,"positive":positive,"native_converted":n["converted"],"prior_converted":before["converted"],
                     "rust_converted":r["converted"],"exact":exact,"full_report_equal":new==original,"unchanged":unchanged,"runtime_equal":runtime,
                     "error":error,"native_lines":n["hooks"],"rust_lines":r["hooks"]})
    out={"scope":"Fresh native default folder CLI and unchanged Rust folder CLI conversion, real compiled class/hook runtime on deterministic Rust host stub",
         "native_sha256":hashlib.sha256(a.native.read_bytes()).hexdigest(),
         "original_sha256":hashlib.sha256(a.rust.read_bytes()).hexdigest(),
         "prior_native_cli_sha256":hashlib.sha256(a.prior.read_bytes()).hexdigest(),
         "quoted_end_original":quote_oracle(a.root,a.rustc.resolve()),
         "escaped_literal_actual_route":quote_route(a.root,a.native.resolve(),a.rust.resolve(),a.rustc.resolve()),"rows":rows}
    if a.out:a.out.write_text(json.dumps(out,indent=2)+"\n")
    for row in rows:print(row["case"],{k:v for k,v in row.items() if k not in ("case","native_lines","rust_lines")})
    expected={"same_module","mixed_prefix","negative_short_circuit","transitive_three_classes","same_class_and_foreign","foreign_file_nested"}
    if not all(row["exact"] and row["runtime_equal"] and row["native_converted"]>row["prior_converted"] for row in rows if row["case"] in expected):
        raise SystemExit("Linked-class admitted case mismatched")
    if not all(row["unchanged"] for row in rows if row["case"] not in expected):
        raise SystemExit("Refusal/control case changed")
if __name__=="__main__":main()
