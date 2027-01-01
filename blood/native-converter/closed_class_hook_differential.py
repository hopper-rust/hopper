#!/usr/bin/env python3
"""Actual unchanged Rust and native Blood converter exercise with fully imported sources.

Only stateless helper-class hooks are admitted by the new bridge. The emitted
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
METHODS="""static int twice(int x) { int y = x * 2; return y + 1; }
static boolean positive(int x) { return x > 0; }"""
BASE="int n = Numbers.twice(3); if (Numbers.positive(n) && client.isPaused()) return;"
def main_source(body,extra="",nested=True):
    classes=f"static class Numbers {{ {METHODS} {extra} }}" if nested else ""
    return IMPORTS+f"""class Main implements ClientModInitializer {{
{classes}
public void onInitializeClient() {{
ClientTickEvents.END_CLIENT_TICK.register(client -> {{ {body} }});
}}
}}
"""
def cases():
    for name,body in [
        ("nested",BASE),
        ("nested_negative_argument","int n = Numbers.twice(-2); if (Numbers.positive(n) && client.isPaused()) return;"),
        ("mixed_direct_before","if (client.isPaused()) return; "+BASE),
        ("local_update","int n = Numbers.twice(3); n = Numbers.twice(n); if (Numbers.positive(n) && client.isPaused()) return;"),
    ]:
        yield name,{"Main.java":main_source(body)},True
    yield "separate_file",{"Main.java":main_source(BASE,nested=False),"Numbers.java":f"class Numbers {{ {METHODS} }}"},True
    for name,body,extra in [
        ("retained_static_storage",BASE,"static int ticks = 1;"),
        ("static_initializer",BASE,"static { other(); }"),
        ("unknown_statement","int n = Numbers.twice(3); other.use(n);",""),
        ("unproved_receiver","int n = Numbers.twice(3); var numbers = null; numbers.positive(n);",""),
    ]:
        yield name,{"Main.java":main_source(body,extra)},False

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
    assert len(classes)==1
    name,code=classes[0]
    hook=raw["hooks"]["client_tick_post"][0]["lines"]
    with tempfile.TemporaryDirectory() as t:
        root=Path(t); cls=root/"classes"; cls.mkdir(); (cls/f"{name}.rs").write_text(code)
        (root/"main.rs").write_text(f"""mod classes {{ pub mod {name}; }}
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
        exact=n==r
        runtime=None;error=None;unchanged=n==before
        if positive and n["converted"]>0 and not any("TODO (Java)" in l for b in n["hooks"].values() for row in b for l in row["lines"]):
            try:runtime=execute(n,a.rustc.resolve())==execute(r,a.rustc.resolve())
            except subprocess.CalledProcessError as e:error=e.stderr[-2000:]
        rows.append({"case":name,"positive":positive,"native_converted":n["converted"],"prior_converted":before["converted"],
                     "rust_converted":r["converted"],"exact":exact,"unchanged":unchanged,"runtime_equal":runtime,
                     "error":error,"native_lines":n["hooks"],"rust_lines":r["hooks"]})
    out={"scope":"Fresh native default folder CLI and unchanged Rust folder CLI conversion, real compiled class/hook runtime on deterministic Rust host stub",
         "native_sha256":hashlib.sha256(a.native.read_bytes()).hexdigest(),
         "original_sha256":hashlib.sha256(a.rust.read_bytes()).hexdigest(),
         "prior_native_cli_sha256":hashlib.sha256(a.prior.read_bytes()).hexdigest(),"rows":rows}
    if a.out:a.out.write_text(json.dumps(out,indent=2)+"\n")
    for row in rows:print(row["case"],{k:v for k,v in row.items() if k not in ("case","native_lines","rust_lines")})
    expected={"nested","nested_negative_argument","mixed_direct_before","local_update"}
    if not all(row["exact"] and row["runtime_equal"] and row["native_converted"]>row["prior_converted"] for row in rows if row["case"] in expected):
        raise SystemExit("Closed-class admitted case mismatched")
    if not all(row["unchanged"] for row in rows if row["case"] not in expected):
        raise SystemExit("Refusal/control case changed")
if __name__=="__main__":main()
