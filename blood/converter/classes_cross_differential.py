#!/usr/bin/env python3
"""Compare cross-class calls, owned local collections, and remaining SDK value rules."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for flag in ("rust","blood","upstream","rustc","cargo","sdk"):p.add_argument("--"+flag,type=pathlib.Path,required=True)
a=p.parse_args()
rust,blood,upstream,rustc,cargo,sdk=(getattr(a,x).resolve() for x in ("rust","blood","upstream","rustc","cargo","sdk"))
LIST="import java.util.List; import java.util.ArrayList;"
GAME="import net.minecraft.core.BlockPos; import net.minecraft.core.Direction; import net.minecraft.world.level.ChunkPos; import net.minecraft.world.phys.Vec3; import net.minecraft.resources.Identifier;"
def one(source):return [("Demo.java",source)]
PURE=[
 ("upstream_cross_partial",[("demo/Demo.java","package demo; class Demo {static int f(int a){return Helper.twice(a)+Helper.lost(a);} static int g(int a){return Helper.twice(a)+1;}}"),("demo/Helper.java","package demo; class Helper {static int twice(int a){return a*2;} static int lost(int a){return Thing.of(a);}}"),("demo/Unused.java","package demo; class Unused {static final int A=1; int get(){return 1;} }")],"Demo::g(8)"),
 ("cross_chain",[("Demo.java","class Demo {static int f(int a){return Middle.go(a)+2;}}"),("Middle.java","class Middle {static int go(int a){return Leaf.seed()+a;}}"),("Leaf.java","class Leaf {static int seed(){return 7;}}")],"Demo::f(9)"),
 ("public_cross_package",[("demo/Demo.java","package demo; import other.Helper; class Demo {static int f(int a){return Helper.twice(a)+1;}}"),("other/Helper.java","package other; public class Helper {public static int twice(int a){return a*2;}}")],"Demo::f(14)"),
 ("dedup_string",one(LIST+" class Demo {static List<String> f(List<String> in){List<String> out=new ArrayList<>();for(String s:in){if(!out.contains(s))out.add(s);}return out;} }"),'Demo::f(&["a","b","a","🔥"].map(str::to_string))'),
 ("foreach_int",one(LIST+" class Demo {static List<Integer> f(List<Integer> in){List<Integer> out=new ArrayList<>();for(int n:in){out.add(n*2);}return out;} }"),"Demo::f(&[-2,1,100])"),
 ("list_readonly_call",one(LIST+" class Demo {static int f(List<Integer> a){return a.size()+a.get(0);} static int g(int n){List<Integer> out=new ArrayList<>();out.add(n);return f(out);} }"),"Demo::g(12)"),
 ("list_return_fresh",one(LIST+" class Demo {static List<String> make(){return new ArrayList<>();} static int f(int a){return a+make().size();}}"),"Demo::f(7)"),
 ("string_immutable_reuse",one(LIST+' class Demo {static List<String> f(List<String> in){List<String> out=new ArrayList<>();for(String s:in){out.add(s);out.add(s+"!");}return out;}}'),'Demo::f(&["a","b"].map(str::to_string))'),
]
GAME_CASES=[
 ("position_radius",one(GAME+" class Demo {static boolean f(BlockPos p,BlockPos q,double d){return p.closerThan(q,d);} }"),"Demo::f(mod_api::BlockPos::new(0,0,0),mod_api::BlockPos::new(3,4,0),6.0)"),
 ("chunk_fields",one(GAME+" class Demo {static int f(ChunkPos p){return p.x+p.z;} }"),"Demo::f(mod_api::ChunkPos::new(-2,8))"),
 ("identifier_path",one(GAME+" class Demo {static boolean f(Identifier id,String path,Identifier other){return id.withPath(path).equals(other);} }"),'Demo::f(&mod_api::Identifier::parse("demo:a").unwrap(),"b",&mod_api::Identifier::parse("demo:b").unwrap())'),
 ("chunk_direction_equals",one(GAME+" class Demo {static boolean f(ChunkPos a,ChunkPos b,Direction d){return a.equals(b)&&d.equals(Direction.NORTH);} }"),"Demo::f(mod_api::ChunkPos::new(1,2),mod_api::ChunkPos::new(1,2),mod_api::Direction::North)"),
 ("vector_bits",one(GAME+" class Demo {static boolean f(Vec3 a,Vec3 b){return a.equals(b);} }"),"(Demo::f([1.0,2.0,3.0],[1.0,2.0,3.0]),Demo::f([0.0,2.0,3.0],[-0.0,2.0,3.0]))"),
]
REFUSALS=[
 ("recursive_graph",[("Demo.java","class Demo {static int f(int a){return Helper.g(a)+1;} static int safe(int a){return a+1;}}"),("Helper.java","class Helper {static int g(int a){return Demo.f(a)+1;}}")],"pub fn f("),
 ("private_target",[("Demo.java","class Demo {static int f(int a){return Helper.g(a)+1;} static int safe(int a){return a+1;}}"),("Helper.java","class Helper {private static int g(int a){return a+1;}}")],"pub fn f("),
 ("unimported_target",[("demo/Demo.java","package demo; class Demo {static int f(int a){return Helper.g(a)+1;} static int safe(int a){return a+1;}}"),("other/Helper.java","package other; public class Helper {public static int g(int a){return a+1;}}")],"pub fn f("),
 ("borrowed_list_mutation",one(LIST+" class Demo {static void f(List<Integer> a){a.add(1);} static int safe(int a){return a+1;}}"),"pub fn f("),
 ("borrowed_list_return",one(LIST+" class Demo {static List<Integer> f(List<Integer> a){return a;} static int safe(int a){return a+1;}}"),"pub fn f("),
 ("local_alias",one(LIST+" class Demo {static List<Integer> f(List<Integer> a){List<Integer> b=a;return b;} static int safe(int a){return a+1;}}"),"pub fn f("),
 ("foreach_mutation",one(LIST+" class Demo {static int f(int n){List<Integer> a=new ArrayList<>();a.add(n);for(int v:a){a.add(v);}return a.size();} static int safe(int a){return a+1;}}"),"pub fn f("),
]
def call(cmd,**kw):
 r=subprocess.run([str(x) for x in cmd],text=True,capture_output=True,timeout=120,**kw)
 if r.returncode:raise RuntimeError((cmd,r.stderr))
 return r.stdout
with tempfile.TemporaryDirectory(prefix="hopper-classes-cross-") as dt:
 d=pathlib.Path(dt)
 kept=(upstream/"core/src/convert/classes/kept.txt").read_text()
 def convert(n,files):
  folder=d/(n+"-java")
  folder.mkdir()
  for path,text in files:
   f=folder/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text)
  old=json.loads(call([rust,"convert",folder,"--json"],cwd=upstream))["classes"]
  new=json.loads(call([blood],input=json.dumps([{"path":path,"text":text} for path,text in files]),cwd=upstream))["classes"]["files"]
  return dict(old),dict(new)
 def harness(cases):
  modules=[];runs=[]
  for name,classes,invocation in cases:
   parts=["mod "+module+" {\n"+code+"\n}" for module,code in classes.items()]
   modules.append("mod "+name+" {\n"+kept+"\n"+"\n".join(parts)+"\npub fn run(){use demo::Demo; println!(\""+name+": {:?}\","+invocation+");}\n}")
   runs.append(name+"::run();")
  return "#![allow(dead_code,unused_variables,unused_mut,unused_parens)]\n"+"\n".join(modules)+"\nfn main(){\n"+"\n".join(runs)+"\n}\n"
 report={}
 for group,fixtures in (("cross_and_owned_lists",PURE),("game",GAME_CASES)):
  modules=[[],[]]
  for name,files,invocation in fixtures:
   pair=convert(name,files)
   assert all("demo" in classes for classes in pair),name
   for variant,classes in zip(modules,pair): variant.append((name,classes,invocation))
  outputs=[]
  for i,parts in enumerate(modules):
   code=harness(parts)
   if group!="game":
    src=d/f"pure-{i}.rs";src.write_text(code);exe=d/f"pure-{i}"
    call([rustc,"--edition=2024","-O",src,"-o",exe]);outputs.append(call([exe]))
   else:
    crate=d/f"sdk-{i}";(crate/"src").mkdir(parents=True);(crate/"src"/"main.rs").write_text(code)
    (crate/"Cargo.toml").write_text('[package]\nname="hopper-classes-cross-differential"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path="'+str(sdk/"crates/horizon-mod-api")+'"}\n')
    outputs.append(call([cargo,"run","--offline","--quiet","--manifest-path",crate/"Cargo.toml"],cwd=crate))
  assert outputs[0]==outputs[1],(group,outputs)
  report[group]={"cases":len(fixtures),"matched":True,"values":outputs[0].splitlines()}
 report["refusals"]={}
 for name,files,unavailable in REFUSALS:
  old,new=convert(name,files)
  code=new.get("demo","")
  assert "pub fn safe(" in code and unavailable not in code,name
  report["refusals"][name]={"blood_refused":True,"upstream_refused":unavailable not in old.get("demo","")}
 # Java Double.compare canonicalizes every NaN payload. The upstream raw-bit rule does not;
 # independently compile Blood's generated comparison with distinct NaN payloads.
 name="nan_payload"
 _,new=convert(name,GAME_CASES[-1][1])
 src=d/"nan.rs";src.write_text(harness([(name,new,"Demo::f([f64::NAN,0.0,0.0],[f64::from_bits(0x7ff8000000000001),0.0,0.0])")]))
 exe=d/"nan";call([rustc,"--edition=2024","-O",src,"-o",exe])
 value=call([exe]).strip();assert value=="nan_payload: true",value
 report["independent_java_numeric_edge"]={"matched_java_expected":True,"value":value,"note":"Distinct NaN payloads canonicalized; not claimed equal to upstream raw-bit output."}
 print(json.dumps(report,indent=2))
