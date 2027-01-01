#!/usr/bin/env python3
"""Compile both actual converters' cross-source immutable object graphs and compare runtime output."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for flag in ("rust","blood","upstream","rustc","cargo","sdk"):p.add_argument("--"+flag,type=pathlib.Path,required=True)
a=p.parse_args()
rust,blood,upstream,rustc,cargo,sdk=(getattr(a,x).resolve() for x in ("rust","blood","upstream","rustc","cargo","sdk"))
POINT=("Point.java","record Point(int x,int y){int sum(){return x+y;}}")
PURE=[
 ("record_chain",[("Point.java","record Point(int x,int y){Point plus(Point q){return new Point(x+q.x,y+q.y());} int sum(){return x+y;}}"),("Demo.java","class Demo {static int f(int a){Point p=new Point(a,2);return p.plus(new Point(3,4)).sum();}}")],"Demo::f(7)"),
 ("explicit_public_import",[("p/Point.java","package p; public record Point(int x,int y){public int sum(){return x+y;}}"),("demo/Demo.java","package demo; import p.Point; class Demo {static int f(int a){return new Point(a,2).sum()+new Point(1,3).x();}}")],"Demo::f(7)"),
 ("final_foreign_field",[POINT,("Box.java","final class Box {private final Point p; Box(Point p){this.p=p;} int read(){return p.sum();}}"),("Demo.java","class Demo {static int f(int a){return new Box(new Point(a,2)).read();}}")],"Demo::f(6)"),
 ("record_foreign_component",[POINT,("Box.java","record Box(Point p,int n){int show(){return p.sum()+n;}}"),("Demo.java","class Demo {static int f(int a){return new Box(new Point(a,2),5).p().sum();}}")],"Demo::f(11)"),
 ("foreign_factory",[("Point.java","record Point(int x,int y){static Point make(int x){return new Point(x,7);} int sum(){return x+y;}}"),("Demo.java","class Demo {static int f(int a){return Point.make(a).sum();}}")],"Demo::f(12)"),
 ("distinct_type_slots",[POINT,("Size.java","record Size(int width,int height){int sum(){return width+height;}}"),("Demo.java","class Demo {static int f(Point p,Size s){return p.sum()+s.sum();} static int g(int a){return f(new Point(a,2),new Size(3,4));}}")],"Demo::g(10)"),
 ("foreign_field_initializer",[POINT,("Box.java","final class Box {private final Point p=new Point(3,4); int read(){return p.sum();}}"),("Demo.java","class Demo {static int f(int a){return new Box().read()+a;}}")],"Demo::f(11)"),
 ("self_slot_adaptation",[("Point.java","record Point(int x,int y){static int f(int a){return Helper.sum(new Point(a,2));} int read(){return x+y;}}"),("Helper.java","class Helper {static int sum(Point p){return p.read();}}"),("Demo.java","class Demo {static int f(int a){return Point.f(a)+1;}}")],"Demo::f(6)"),
 ("public_field",[("Point.java","final class Point {public final int x; Point(int n){this.x=n;} int read(){return x;}}"),("Demo.java","class Demo {static int f(int a){Point p=new Point(a);return p.x+p.read();}}")],"Demo::f(13)"),
]
GAME=[
 ("nested_position_record",[("Position.java","import net.minecraft.core.BlockPos; record Position(BlockPos at){Position up(){return new Position(at.above());} int y(){return at.getY();}}"),("Wrap.java","record Wrap(Position pos){}"),("Demo.java","import net.minecraft.core.BlockPos; class Demo {static int f(int a){return new Wrap(new Position(new BlockPos(0,a,0))).pos().up().y();}}")],"Demo::f(9)"),
 ("foreign_identifier",[("Value.java",'import net.minecraft.resources.Identifier; final class Value {private final Identifier id; Value(String path){this.id=Identifier.fromNamespaceAndPath("demo",path);} String show(){return id.toString();}}'),("Demo.java","class Demo {static String f(String p){return new Value(p).show();}}")],'Demo::f("item")'),
 ("foreign_vector",[("Vector.java","import net.minecraft.world.phys.Vec3; record Vector(Vec3 value){double length(){return value.lengthSqr();}}"),("Demo.java","import net.minecraft.world.phys.Vec3; class Demo {static double f(double x){return new Vector(new Vec3(x,2,3)).length();}}")],"Demo::f(4.0)"),
]
REFUSALS=[
 ("wrong_type_slot",[("Point.java","record Point(int x,int y){}"),("Size.java","record Size(int x,int y){}"),("Demo.java","class Demo {static int f(Point p){return p.x();} static int g(int a){return f(new Size(a,2));} static int safe(int a){return a+1;}}")],"pub fn g("),
 ("private_field",[("Point.java","final class Point {private final int x; Point(int n){this.x=n;} int read(){return x;}}"),("Demo.java","class Demo {static int f(Point p){return p.x;} static int safe(int a){return a+1;}}")],"pub fn f("),
 ("missing_import",[("p/Point.java","package p; public record Point(int x,int y){}"),("demo/Demo.java","package demo; class Demo {static int f(int a){return new Point(a,2).x();} static int safe(int a){return a+1;}}")],"pub fn f("),
 ("mutable_object",[("Point.java","final class Point {private int x; Point(int n){this.x=n;} int read(){return x;}}"),("Demo.java","class Demo {static int f(int a){return new Point(a).read();} static int safe(int a){return a+1;}}")],"pub fn f("),
 ("borrowed_alias",[("Point.java","record Point(int x,int y){}"),("Demo.java","class Demo {static Point f(Point p){return p;} static int safe(int a){return a+1;}}")],"pub fn f("),
 ("local_alias",[("Point.java","record Point(int x,int y){}"),("Demo.java","class Demo {static int f(int a){Point p=new Point(a,2);Point q=p;return q.x();} static int safe(int a){return a+1;}}")],"pub fn f("),
 ("compact_ctor",[("Point.java",'record Point(int x){Point { if(x<0)throw new RuntimeException("x"); }}'),("Demo.java","class Demo {static int f(int a){return new Point(a).x();} static int safe(int a){return a+1;}}")],"pub fn f("),
 ("unproved_accessor",[("Point.java","record Point(int x){public int x(){return unknown(x);}}"),("Demo.java","class Demo {static int f(int a){return new Point(a).x();} static int safe(int a){return a+1;}}")],"pub fn f("),
]
def call(cmd,**kw):
 r=subprocess.run([str(x) for x in cmd],text=True,capture_output=True,timeout=120,**kw)
 if r.returncode:raise RuntimeError((cmd,r.stderr))
 return r.stdout
with tempfile.TemporaryDirectory(prefix="hopper-foreign-diff-") as dt:
 d=pathlib.Path(dt)
 kept=(upstream/"core/src/convert/classes/kept.txt").read_text()
 def convert(n,files):
  folder=d/(n+"-java");folder.mkdir()
  for name,source in files:
   p=folder/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(source)
  old=json.loads(call([rust,"convert",folder,"--json"],cwd=upstream))["classes"]
  new=json.loads(call([blood],input=json.dumps([{"path":name,"text":source} for name,source in files]),cwd=upstream))["classes"]["files"]
  return dict(old),dict(new)
 def harness(cases):
  modules=[];runs=[]
  for name,classes,invocation in cases:
   parts=["mod "+module+" {\n"+code+"\n}" for module,code in classes.items()]
   modules.append("mod "+name+" {\n"+kept+"\n"+"\n".join(parts)+"\npub fn run(){use demo::Demo;println!(\""+name+": {:?}\","+invocation+");}\n}")
   runs.append(name+"::run();")
  return "#![allow(dead_code,unused_variables,unused_mut,unused_assignments,unused_parens)]\n"+"\n".join(modules)+"\nfn main(){\n"+"\n".join(runs)+"\n}\n"
 report={}
 for group,fixtures in (("foreign_immutable_graph",PURE),("game",GAME)):
  modules=[[],[]]
  for name,files,invocation in fixtures:
   pair=convert(name,files)
   assert all("demo" in classes for classes in pair),name
   for variant,classes in zip(modules,pair):variant.append((name,classes,invocation))
  outputs=[]
  for i,parts in enumerate(modules):
   code=harness(parts)
   if group!="game":
    src=d/f"pure-{i}.rs";src.write_text(code);exe=d/f"pure-{i}"
    call([rustc,"--edition=2024","-O",src,"-o",exe]);outputs.append(call([exe]))
   else:
    crate=d/f"game-{i}";(crate/"src").mkdir(parents=True);(crate/"src"/"main.rs").write_text(code)
    (crate/"Cargo.toml").write_text('[package]\nname="hopper-classes-foreign-differential"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path="'+str(sdk/"crates/horizon-mod-api")+'"}\n')
    outputs.append(call([cargo,"run","--offline","--quiet","--manifest-path",crate/"Cargo.toml"],cwd=crate))
  assert outputs[0]==outputs[1],(group,outputs)
  report[group]={"cases":len(fixtures),"matched":True,"values":outputs[0].splitlines()}
 report["refusals"]={}
 for name,files,method in REFUSALS:
  old,new=convert(name,files)
  code=new.get("demo","")
  assert "pub fn safe(" in code and method not in code,name
  report["refusals"][name]={"blood_refused":True,"upstream_refused":method not in old.get("demo","")}
 print(json.dumps(report,indent=2))
