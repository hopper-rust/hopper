#!/usr/bin/env python3
"""Actual emitted-Rust differential for primitive arrays, HashMaps and explicit nullable Strings."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for flag in ("rust","blood","upstream","rustc","cargo","sdk"):p.add_argument("--"+flag,type=pathlib.Path,required=True)
a=p.parse_args()
rust,blood,upstream,rustc,cargo,sdk=(getattr(a,x).resolve() for x in ("rust","blood","upstream","rustc","cargo","sdk"))
MAP="import java.util.Map; import java.util.HashMap;"
PURE=[
 ("array_allocate","class Demo {static int f(int[] a){int[] b=new int[a.length];b[b.length-1]=a[0];return b[0];}}","(Demo::f(&[8]),Demo::f(&[8,9,10]))"),
 ("array_literal_compound","class Demo {static int[] f(int a){int[] b={1,2,3};b[1]+=a;b[0]++;return b;}}","Demo::f(6)"),
 ("array_foreach","class Demo {static int f(int[] a){int n=0;for(int i:a){n+=i;}return n;}}","Demo::f(&[7,-2,4])"),
 ("array_kept","class Demo {private static final int[] SLOTS={1,2};static void f(int a){SLOTS[0]+=a;SLOTS[1]=SLOTS[0]+1;}static int read(){return SLOTS[0]+SLOTS[1];}}","{Demo::f(5);let a=Demo::read();Demo::f(-2);(a,Demo::read())}"),
 ("array_fresh_call","class Demo {static int[] make(int n){return new int[n];}static int f(int n){return make(n).length+make(n)[0];}}","Demo::f(7)"),
 ("array_bool","class Demo {static boolean[] f(boolean value){boolean[] a=new boolean[2];a[1]=value;return a;}}","Demo::f(true)"),
 ("array_long","class Demo {static long[] f(long n){long[] a={1L,2L};a[1]+=n;return a;}}","Demo::f(2147483648_i64)"),
 ("map_int",MAP+' class Demo {static int f(int n){Map<String,Integer> m=new HashMap<>();m.put("a",n);m.put("b",m.get("a")+1);return m.get("b")+m.size();}}',"Demo::f(12)"),
 ("map_default",MAP+' class Demo {static String f(Map<String,String> m,String key){return m.getOrDefault(key,"none");}}','{let m=std::collections::HashMap::from([("x".to_string(),"value".to_string())]);(Demo::f(&m,"x"),Demo::f(&m,"y"))}'),
 ("map_kept",MAP+' class Demo {private static final Map<String,Integer> S=new HashMap<>();static void f(int n){S.put("a",n);S.put("b",S.get("a")+1);}static int read(){return S.getOrDefault("b",0)+S.size();}}',"{let a=Demo::read();Demo::f(9);let b=Demo::read();Demo::f(5);(a,b,Demo::read())}"),
 ("map_owned_return",MAP+' class Demo {static Map<String,String> f(String s){Map<String,String> m=new HashMap<>();m.put("x",s);m.remove("y");return m;}}','{let mut m=Demo::f("🔥");(m.len(),m.remove("x"),m.len())}'),
 ("map_borrowed_helper",MAP+' class Demo {static int f(Map<String,Integer> m,int n){return m.getOrDefault("a",n);}static int g(int n){Map<String,Integer> m=new HashMap<>();return f(m,n);}}',"Demo::g(7)"),
 ("map_contains_clear",MAP+' class Demo {static boolean f(int n){Map<String,Integer> m=new HashMap<>();m.put("x",n);boolean before=m.containsKey("x");m.clear();return before&&m.isEmpty();}}',"Demo::f(5)"),
 ("nullable_return",'class Demo {static String f(int a){return a>1?"b":null;}}',"(Demo::f(0),Demo::f(2))"),
 ("nullable_utf16","class Demo {static int f(String a){if(a==null)return 0;return a.length();}}",'(Demo::f(&None),Demo::f(&Some("🔥".to_string())))'),
 ("nullable_shortcircuit","class Demo {static boolean f(String a){return a!=null&&a.isEmpty();}}",'(Demo::f(&None),Demo::f(&Some("".to_string())),Demo::f(&Some("x".to_string())))'),
 ("nullable_map_get",MAP+' class Demo {static String f(Map<String,String> a){String b=a.get("b");return b!=null?b:"";}}','{let m=std::collections::HashMap::from([("b".to_string(),"value".to_string())]);(Demo::f(&m),Demo::f(&std::collections::HashMap::new()))}'),
 ("nullable_local",'class Demo {static String f(int n){String a=null;if(n>0)a="foo";return a!=null?a:"";}}',"(Demo::f(0),Demo::f(1))"),
 ("nullable_guarded_param",'class Demo {static String f(String a){return a!=null?a:"";}}','(Demo::f(&None),Demo::f(&Some("hi".to_string())))'),
]
GAME=[
 ("sdk_array","import net.minecraft.core.BlockPos; class Demo {static int f(BlockPos p,int[] values){int[] a=new int[2];a[0]=p.getX();a[1]=values[0];return a[0]+a[1];}}","Demo::f(mod_api::BlockPos::new(5,4,3),&[2])"),
 ("sdk_map",MAP+' import net.minecraft.core.BlockPos; class Demo {static int f(BlockPos p){Map<String,Integer> m=new HashMap<>();m.put("x",p.getX());return m.get("x")+m.size();}}',"Demo::f(mod_api::BlockPos::new(7,2,3))"),
]
REFUSALS=[
 ("borrowed_array_mutation","class Demo {static void f(int[] a){a[0]=1;}static int safe(int a){return a+1;}}","pub fn f("),
 ("borrowed_array_return","class Demo {static int[] f(int[] a){return a;}static int safe(int a){return a+1;}}","pub fn f("),
 ("public_array","class Demo {public static final int[] S={1};static int f(){return S[0];}static int safe(int a){return a+1;}}","pub fn f("),
 ("object_array","class Demo {static String[] f(int n){return new String[n];}static int safe(int a){return a+1;}}","pub fn f("),
 ("borrowed_map_mutation",MAP+' class Demo {static void f(Map<String,Integer> a){a.put("x",1);}static int safe(int a){return a+1;}}',"pub fn f("),
 ("borrowed_map_return",MAP+' class Demo {static Map<String,Integer> f(Map<String,Integer> a){return a;}static int safe(int a){return a+1;}}',"pub fn f("),
 ("null_map_value",MAP+' class Demo {private static final Map<String,String> S=new HashMap<>();static void lost(){S.put("a",null);}static int f(){return S.size();}static int safe(int a){return a+1;}}',"pub fn f("),
 ("unguarded_nullable_return",MAP+' class Demo {static String f(Map<String,String> a){return a.get("b");}static int safe(int a){return a+1;}}',"pub fn f("),
 ("nullable_nonnull_call","class Demo {static int f(String a){if(a==null)return 0;return g(a);}static int g(String a){return a.length();}static int safe(int a){return a+1;}}","pub fn f("),
 ("string_identity","class Demo {static boolean f(String a,String b){return a==b;}static int safe(int a){return a+1;}}","pub fn f("),
]
def call(cmd,**kw):
 r=subprocess.run([str(x) for x in cmd],text=True,capture_output=True,timeout=120,**kw)
 if r.returncode:raise RuntimeError((cmd,r.stderr))
 return r.stdout
with tempfile.TemporaryDirectory(prefix="hopper-containers-diff-") as dt:
 d=pathlib.Path(dt)
 kept=(upstream/"core/src/convert/classes/kept.txt").read_text()
 def convert(n,java):
  folder=d/(n+"-java");folder.mkdir()
  (folder/"Demo.java").write_text(java)
  old=json.loads(call([rust,"convert",folder,"--json"],cwd=upstream))["classes"]
  new=json.loads(call([blood],input=json.dumps([{"path":"Demo.java","text":java}]),cwd=upstream))["classes"]["files"]
  return dict(old).get("demo",""),dict(new).get("demo","")
 def harness(cases):
  modules=[];runs=[]
  for name,code,invocation in cases:
   modules.append("mod "+name+" {\n"+kept+"\n mod demo {\n"+code+"\n}\npub fn run(){use demo::Demo;println!(\""+name+": {:?}\","+invocation+");}\n}")
   runs.append(name+"::run();")
  return "#![allow(dead_code,unused_variables,unused_mut,unused_assignments,unused_parens)]\n"+"\n".join(modules)+"\nfn main(){\n"+"\n".join(runs)+"\n}\n"
 report={}
 for group,fixtures in (("arrays_maps_nullable",PURE),("game",GAME)):
  modules=[[],[]]
  for name,java,invocation in fixtures:
   pair=convert(name,java)
   assert all(pair),name
   for variant,code in zip(modules,pair): variant.append((name,code,invocation))
  outputs=[]
  for i,parts in enumerate(modules):
   code=harness(parts)
   if group!="game":
    src=d/f"pure-{i}.rs";src.write_text(code);exe=d/f"pure-{i}"
    call([rustc,"--edition=2024","-O",src,"-o",exe]);outputs.append(call([exe]))
   else:
    crate=d/f"game-{i}";(crate/"src").mkdir(parents=True);(crate/"src"/"main.rs").write_text(code)
    (crate/"Cargo.toml").write_text('[package]\nname="hopper-containers-differential"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path="'+str(sdk/"crates/horizon-mod-api")+'"}\n')
    outputs.append(call([cargo,"run","--offline","--quiet","--manifest-path",crate/"Cargo.toml"],cwd=crate))
  assert outputs[0]==outputs[1],(group,outputs)
  report[group]={"cases":len(fixtures),"matched":True,"values":outputs[0].splitlines()}
 report["refusals"]={}
 for name,java,method in REFUSALS:
  old,new=convert(name,java)
  assert "pub fn safe(" in new and method not in new,name
  report["refusals"][name]={"blood_refused":True,"upstream_refused":method not in old}
 # Independent safety: negative array counts must panic without requesting huge allocation, and index < 0 panics.
 _,code=convert("array_negative","class Demo {static int[] f(int n){return new int[n];}static int g(int[] a,int i){return a[i];}}")
 src=d/"negative.rs"
 src.write_text(harness([("negative",code,"(std::panic::catch_unwind(|| Demo::f(-1)).is_err(),std::panic::catch_unwind(|| Demo::g(&[7],-1)).is_err())")]))
 exe=d/"negative";call([rustc,"--edition=2024","-O",src,"-o",exe]);v=call([exe]).strip();assert v=="negative: (true, true)",v
 report["independent_negative_array_safety"]={"matched_expected":True,"values":v,"note":"Checked negative lengths and indices before allocation/access; did not execute upstream's unchecked negative usize cast."}
 print(json.dumps(report,indent=2))
