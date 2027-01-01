#!/usr/bin/env python3
"""Actual executable differential: immutable user-defined records and constructor field initialization."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for flag in ("rust","blood","upstream","rustc","cargo","sdk"):p.add_argument("--"+flag,type=pathlib.Path,required=True)
a=p.parse_args()
rust,blood,upstream,rustc,cargo,sdk=(getattr(a,x).resolve() for x in ("rust","blood","upstream","rustc","cargo","sdk"))
PURE=[
 ("record_point","Point.java","record Point(int x,int y){Point plus(Point o){return new Point(x+o.x,y+o.y());} int sum(){return x()+y;} static int f(int a){Point p=new Point(a,2);return p.plus(new Point(1,3)).sum();}}","Point::f(7)"),
 ("record_string","Demo.java",'record Demo(String name,int value){String show(){return name()+"!"+value;} Demo withValue(int n){return new Demo(name,n);} static String f(String s){return new Demo(s,1).withValue(4).show();}}','Demo::f("🔥")'),
 ("blank_final_string","Demo.java","final class Demo {private final String name; private final int count; Demo(String name,int count){this.count=count;this.name=name;} String show(){return name+count;} static String f(String s){return new Demo(s,7).show();}}",'Demo::f("name")'),
 ("final_self_value","Demo.java","final class Demo {private final int n; Demo(int n){this.n=n;} Demo plus(Demo p){return new Demo(n+p.n);} int read(){return n;} static int f(int a){return new Demo(a).plus(new Demo(4)).read();}}","Demo::f(8)"),
 ("record_override","Demo.java","record Demo(int x){public int x(){return x+1;} int field(){return x;} static int f(int a){return new Demo(a).x()+new Demo(a).field();}}","Demo::f(5)"),
 ("declaration_then_prefix","Demo.java",'final class Demo {private final String prefix="prefix:"; private final String value; private final int n=2+3; Demo(String value){this.value=value;} String show(){return prefix+value+n;} static String f(String s){return new Demo(s).show();}}','Demo::f("x")'),
]
GAME=[
 ("blank_identifier","Demo.java",'import net.minecraft.resources.Identifier; final class Demo {private final Identifier id; Demo(String path){this.id=Identifier.fromNamespaceAndPath("demo",path);} String show(){return id.toString();} static String f(String s){return new Demo(s).show();}}','Demo::f("path")'),
 ("record_position","Demo.java","import net.minecraft.core.BlockPos; record Demo(BlockPos at) {Demo up(){return new Demo(at.above());} int f(){return at.getY();} static int run(int x){return new Demo(new BlockPos(0,x,0)).up().f();}}","Demo::run(13)"),
 ("blank_position","Demo.java","import net.minecraft.core.BlockPos; final class Demo {private final BlockPos at; Demo(int x){this.at=new BlockPos(x,0,0);} int read(){return at.getX();} static int f(int x){return new Demo(x).read();}}","Demo::f(-7)"),
 ("blank_vector","Demo.java","import net.minecraft.world.phys.Vec3; final class Demo {private final Vec3 at; Demo(double x){this.at=new Vec3(x,2,3);} double read(){return at.lengthSqr();} static double f(double x){return new Demo(x).read();}}","Demo::f(4.0)"),
 ("record_id","Demo.java",'import net.minecraft.resources.Identifier; record Demo(Identifier id){Demo replace(String path){return new Demo(id.withPath(path));} String read(){return id.toString();} static String f(String s){return new Demo(Identifier.parse("demo:base")).replace(s).read();}}','Demo::f("new_path")'),
]
REFUSALS=[
 ("borrowed_object_return","record Demo(int x){static Demo alias(Demo a){return a;} static int safe(int a){return a+1;}}","pub fn alias(",False),
 ("local_object_alias","record Demo(int x){static int f(int n){Demo p=new Demo(n);Demo q=p;return q.x();} static int safe(int a){return a+1;}}","pub fn f(",False),
 ("unknown_accessor","record Demo(int x){public int x(){return unknown(x);} static int f(int a){return new Demo(a).x();} static int safe(int a){return a+1;}}","pub fn f(",False),
 ("compact_constructor",'record Demo(int x){Demo { if(x<0)throw new RuntimeException("x"); } static int safe(int n){return n+1;}}',"pub fn new(",True),
 ("conditional_blank_reference",'final class Demo {private final String name; Demo(String n){if(n.isEmpty()) name="x";else name=n;} String show(){return name+"!";} static int safe(int a){return a+1;} }',"pub fn new(",False),
 ("mutable_self","final class Demo {private int n; Demo(int n){this.n=n;} Demo next(){return new Demo(n+1);} static int safe(int a){return a+1;}}","pub fn next(",False),
]
def call(cmd,**kw):
 r=subprocess.run([str(x) for x in cmd],text=True,capture_output=True,timeout=120,**kw)
 if r.returncode:raise RuntimeError((cmd,r.stderr))
 return r.stdout
with tempfile.TemporaryDirectory(prefix="hopper-records-diff-") as dt:
 d=pathlib.Path(dt)
 kept=(upstream/"core/src/convert/classes/kept.txt").read_text()
 def convert(name,path,source):
  folder=d/(name+"-java");folder.mkdir()
  (folder/path).write_text(source)
  old=json.loads(call([rust,"convert",folder,"--json"],cwd=upstream))["classes"]
  new=json.loads(call([blood],input=json.dumps([{"path":path,"text":source}]),cwd=upstream))["classes"]["files"]
  return dict(old),dict(new)
 def harness(cases):
  modules=[];runs=[]
  for name,path,source,invocation in cases:
   typename=path.removesuffix(".java")
   module=typename.lower()
   code=source[module]
   modules.append("mod "+name+" {\n"+kept+"\n mod "+module+" {\n"+code+"\n}\npub fn run(){ use "+module+"::"+typename+"; println!(\""+name+": {:?}\","+invocation+");}\n}")
   runs.append(name+"::run();")
  return "#![allow(dead_code,unused_variables,unused_mut,unused_assignments,unused_parens)]\n"+"\n".join(modules)+"\nfn main(){\n"+"\n".join(runs)+"\n}\n"
 report={}
 for group,fixtures in (("records_and_immutable",PURE),("game",GAME)):
  modules=[[],[]]
  for name,path,source,invocation in fixtures:
   pair=convert(name,path,source)
   assert all(path.removesuffix(".java").lower() in classes for classes in pair),name
   for variant,classes in zip(modules,pair):variant.append((name,path,classes,invocation))
  outputs=[]
  for i,parts in enumerate(modules):
   code=harness(parts)
   if group!="game":
    src=d/f"pure-{i}.rs";src.write_text(code);exe=d/f"pure-{i}"
    call([rustc,"--edition=2024","-O",src,"-o",exe]);outputs.append(call([exe]))
   else:
    crate=d/f"game-{i}";(crate/"src").mkdir(parents=True);(crate/"src"/"main.rs").write_text(code)
    (crate/"Cargo.toml").write_text('[package]\nname="hopper-classes-records-differential"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path="'+str(sdk/"crates/horizon-mod-api")+'"}\n')
    outputs.append(call([cargo,"run","--offline","--quiet","--manifest-path",crate/"Cargo.toml"],cwd=crate))
  assert outputs[0]==outputs[1],(group,outputs)
  report[group]={"cases":len(fixtures),"matched":True,"values":outputs[0].splitlines()}
 report["refusals"]={}
 for name,source,method,empty in REFUSALS:
  old,new=convert(name,"Demo.java",source)
  if empty:assert not new,name
  else:assert "pub fn safe(" in new.get("demo","") and method not in new["demo"],name
  report["refusals"][name]={"blood_refused":True,"upstream_refused":method not in old.get("demo",""),"whole_class_refused":empty}
 print(json.dumps(report,indent=2))
