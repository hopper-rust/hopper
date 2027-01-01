#!/usr/bin/env python3
"""Supplemental constructor/dispatch fixtures through both actual executables."""
import argparse, json, pathlib, subprocess, tempfile
p=argparse.ArgumentParser()
for flag in ("rust","blood","upstream","rustc"):
    p.add_argument("--"+flag, type=pathlib.Path, required=True)
a=p.parse_args()
rust,blood,upstream,rustc=(getattr(a,x).resolve() for x in ("rust","blood","upstream","rustc"))
CASES=[
    ("constructor_shadow",
     "class Demo {private int score=7; Demo(int score){this.score=score;} int add(int delta){score+=delta;return score;}}",
     "{let mut d=Demo::new(9); (d.add(4),d.add(-3))}"),
    ("constructor_multiple_fields",
     "class Demo {private int x=2+3; private int y=4; Demo(int n){this.x=n;this.y+=3;} int sum(){return x+y;} }",
     "Demo::new(11).sum()"),
    ("final_dispatch",
     "final class Demo {private int score=7; Demo(int score){this.score=score;} int base(){return score;} int add(int delta){return this.base()+delta;}}",
     "Demo::new(5).add(3)"),
    ("private_dispatch",
     "class Demo {private int score=7; Demo(int score){this.score=score;} private int base(){return score;} int add(int delta){return base()+delta;}}",
     "Demo::new(12).add(-7)"),
    ("static_void",
     "class Demo {private static int ticks; static void add(int a){ticks+=a;} static int run(int a){Demo.add(a);return ticks;} }",
     "(Demo::run(7),Demo::run(-2))"),
    ("parameter_vs_field",
     "class Demo {private int score=7; Demo(int score){this.score=score;} int add(int score){return this.score+score;} }",
     "Demo::new(10).add(9)"),
]
REFUSALS=[
    ("virtual_dispatch",
     "class Demo {int base(){return 7;} int f(int a){return base()+a;} static int safe(int a){return a+1;}}",
     "pub fn f("),
    ("constructor_overload",
     "class Demo {private int score; Demo(int score){this.score=score;} Demo(){score=1;} static int safe(int a){return a+1;}}",
     "pub fn new("),
    ("overload_unavailable",
     "class Demo {static int run(int a){return a+1;} static int run(Unknown a){return 2;} static int f(int a){return run(a)+1;} static int safe(int a){return a+1;}}",
     "pub fn f("),
]
def call(cmd, **kw):
    r=subprocess.run([str(x) for x in cmd],text=True,capture_output=True,timeout=60,**kw)
    if r.returncode: raise RuntimeError((cmd,r.stderr))
    return r.stdout
with tempfile.TemporaryDirectory(prefix="hopper-classes-dispatch-") as d:
    d=pathlib.Path(d)
    kept=(upstream/"core/src/convert/classes/kept.txt").read_text()
    def convert(name,source):
        folder=d/name
        folder.mkdir()
        code="package demo; "+source
        (folder/"Demo.java").write_text(code)
        baseline=json.loads(call([rust,"convert",folder,"--json"],cwd=upstream))["classes"]
        port=json.loads(call([blood],input=json.dumps([{"path":"Demo.java","text":code}]),cwd=upstream))["classes"]["files"]
        return (dict(baseline).get("demo",""),dict(port).get("demo",""))
    modules=[[],[]]
    results={}
    for name,java,invocation in CASES:
        pair=convert(name,java)
        assert all(pair),name
        results[name]={"both_emitted":True}
        for out,code in zip(modules,pair):
            out.append("mod "+name+" {\n"+kept+"\nmod demo {\n"+code+"\n}\npub fn run(){ use demo::Demo; println!(\""+name+": {:?}\","+invocation+");}\n}")
    results["conservative_refusals"]={}
    for name,java,method in REFUSALS:
        old,new=convert(name,java)
        assert "pub fn safe(" in new and method not in new,name
        results["conservative_refusals"][name]={"blood_refused":True,"upstream_refused":method not in old}
    outputs=[]
    for i,parts in enumerate(modules):
        src=d/f"output-{i}.rs"
        src.write_text("#![allow(dead_code,unused_variables,unused_mut)]\n"+"\n".join(parts)+"\nfn main(){\n"+"\n".join(n+"::run();" for n,_,_ in CASES)+"\n}\n")
        exe=d/f"output-{i}"
        call([rustc,"--edition=2024","-O",src,"-o",exe])
        outputs.append(call([exe]))
    assert outputs[0]==outputs[1], outputs
    results["execution"]={"matched":True,"cases":len(CASES),"values":outputs[0].splitlines()}
    print(json.dumps(results,indent=2))
