#!/usr/bin/env python3
"""Java enhanced collection replay: current-value iteration, exact stock comparisons."""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

IMPORTS = ("import java.util.List; import java.util.ArrayList; "
           "import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; "
           "import net.minecraft.network.chat.Component; ")
ORIGINAL = ('int[] items=new int[3];for(int i:items){items[0]=i;}')
CASES = {
 "original-enhanced-array-write": (ORIGINAL,"positive","capture"),
 "live-future-slot": ('int[] a=new int[3]; a[0]=1; for(int n:a){client.player.sendSystemMessage(Component.literal(""+n)); a[1]=n+1;} client.player.sendSystemMessage(Component.literal(""+a[1]));',"positive","proper"),
 "live-same-array-rhs": ('int[] a=new int[3]; a[0]=2; a[1]=1; for(int n:a){a[2]=a[1]+n; client.player.sendSystemMessage(Component.literal(""+n));} client.player.sendSystemMessage(Component.literal(""+a[2]));',"positive","proper"),
 "live-overflow-future-slot": ('int[] a=new int[2]; a[0]=2147483647; for(int n:a){a[1]=n+1; client.player.sendSystemMessage(Component.literal(""+n));} client.player.sendSystemMessage(Component.literal(""+a[1]));',"positive","proper"),
 "array-list-append-order": ('ArrayList<String> words=new ArrayList<>(); words.add("one"); words.add("two"); for(String word:words){client.player.sendSystemMessage(Component.literal(word));} words.add("three"); for(String word:words){client.player.sendSystemMessage(Component.literal(word));}',"positive","proper"),
 "list-interface-two-iterations": ('List<String> words=new ArrayList<>(); words.add("x"); for(String word:words){client.player.sendSystemMessage(Component.literal(word));} words.add("y"); for(String word:words){client.player.sendSystemMessage(Component.literal(word));}',"positive","proper"),
 "live-list-nonstructural-set": ('List<String> a=new ArrayList<>();a.add("one");a.add("two");a.add("three");for(String word:a){client.player.sendSystemMessage(Component.literal(word));a.set(1,"next");a.set(2,word);}for(String word:a){client.player.sendSystemMessage(Component.literal(word));}',"positive","proper"),
 "live-concrete-list-element-copy": ('ArrayList<String> a=new ArrayList<>();a.add("first");a.add("second");for(String word:a){client.player.sendSystemMessage(Component.literal(word));a.set(1,word);}',"positive","proper"),
 "read-only-enhanced-pure-prior": ('int[] items=new int[3];items[1]=2;int n=0;for(int i:items){if(i>0)n++;}',"prior","capture"),
 "read-only-enhanced-host-prior": ('int[] items=new int[3];items[1]=2;for(int i:items){client.player.sendSystemMessage(Component.literal("x"+i));}',"prior","proper"),
 "list-add-prior": ('List<String> all=new ArrayList<>(); all.add("a"); if(!all.isEmpty())return;',"prior","proper"),
 "refuse-dynamic-index": ('int[] a=new int[3];for(int n:a){a[n]=n;}','refuse','proper'),
 "refuse-out-of-bounds": ('int[] a=new int[3];for(int n:a){a[3]=n;}','refuse','proper'),
 "refuse-owner-escape": ('int[] a=new int[3];for(int n:a){consume(a);a[0]=n;}','refuse','proper'),
 "refuse-owner-alias": ('int[] a=new int[3];for(int n:a){int[] alias=a;alias[0]=n;}','refuse','proper'),
 "refuse-owner-capture": ('int[] a=new int[3];for(int n:a){other.run(()->{a[0]=n;});}','refuse','proper'),
 "refuse-nested-array-write": ('int[] a=new int[3];for(int n:a){if(true){a[0]=n;}}','refuse','proper'),
 "refuse-unknown-rhs": ('int[] a=new int[3];for(int n:a){a[0]=unknown();}','refuse','proper'),
 "refuse-element-write": ('int[] a=new int[3];for(int n:a){a[0]=n;n++;}','refuse','proper'),
 "refuse-long-narrowing": ('int[] a=new int[3];for(int n:a){a[0]=2147483648L;}','refuse','proper'),
 "refuse-zero-length-write": ('int[] a=new int[0];for(int n:a){a[0]=n;}','refuse','proper'),
 "refuse-list-structural-write": ('List<String> words=new ArrayList<>(); words.add("a"); for(String word:words){words.add("late");client.player.sendSystemMessage(Component.literal(word));}','refuse','proper'),
 "refuse-list-escape": ('List<String> words=new ArrayList<>(); words.add("a"); for(String word:words){consume(words);client.player.sendSystemMessage(Component.literal(word));}','refuse','proper'),
 "refuse-list-element-alias-assignment": ('List<String> words=new ArrayList<>(); words.add("a"); for(String word:words){word="b";client.player.sendSystemMessage(Component.literal(word));}','refuse','proper'),
 "refuse-list-later-length": ('List<String> a=new ArrayList<>();a.add("one");for(String word:a){a.set(1,"x");}a.add("later");',"refuse","proper"),
 "refuse-list-unknown-set": ('List<String> a=new ArrayList<>();a.add("one");for(String word:a){a.set(0,other);}',"refuse","proper"),
 "refuse-list-remove": ('List<String> a=new ArrayList<>();a.add("one");for(String word:a){a.remove(0);}',"refuse","proper"),
 "refuse-foreign-list": ('List<String> words=new ArrayList<>(); words.add("a"); for(String word:words){client.player.sendSystemMessage(Component.literal(word));}','refuse','foreign'),
}
FIELDS=("hooks","sunrise","settings","variables","classes","converted","statements","key_defaults","kept")
EVENT="""package net.fabricmc.fabric.api.client.event.lifecycle.v1;
public final class ClientTickEvents{
 public static final Tick END_CLIENT_TICK=new Tick();
 public static final class Tick{private java.util.function.Consumer<Client> cb;public void register(java.util.function.Consumer<Client> c){cb=c;}public void fire(){cb.accept(new Client());}}
 public static final class Client{public final Player player=new Player();}
 public static final class Player{public void sendSystemMessage(net.minecraft.network.chat.Component c){System.out.println(c.text);}}
}"""
COMPONENT="""package net.minecraft.network.chat;
public final class Component{public final String text;private Component(String t){text=t;}public static Component literal(String t){return new Component(t);}}"""
PROBE="""import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Probe{public static void main(String[] a){new Main().init();ClientTickEvents.END_CLIENT_TICK.fire();ClientTickEvents.END_CLIENT_TICK.fire();}}"""
KEY="class KeyMapping{KeyMapping(String name,int key,String group){}}"
GLFW="class GLFW{static final int GLFW_KEY_N=78;}"
RUST_PREFIX='#![allow(dead_code,unused_variables,unused_mut,unused_imports,unused_parens,unused_assignments)]\n'
MODEL=RUST_PREFIX+'''struct Text(String);
impl Text{fn literal(s:impl Into<String>)->Self{Self(s.into())}}
#[derive(Default)] struct Probe{trace:Vec<String>}
impl Probe{fn chat_line(&mut self,t:Text)->Result<(),()>{self.trace.push(t.0);Ok(())}}
'''
def run(args,**kw):return subprocess.run(args,check=True,capture_output=True,timeout=120,**kw).stdout
def js(args,**kw):return json.loads(run(args,**kw))
def front(binary,folder,lib,env):return js([binary,"convert",folder,"--library",lib,"--json"],env=env)
def source(code,kind):
 if kind=="capture":
  # Literal source header/body from the original flow_differential fixture.
  return 'import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main {static final KeyMapping KEY=new KeyMapping("key.a.go",GLFW.GLFW_KEY_N,"a");void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{'+code+'});}}'
 imp=IMPORTS if kind!="foreign" else IMPORTS.replace("java.util.List","fake.List")
 return imp+"class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{"+code+"});}}"

def java_trace(java,folder,root):
 stubs=root/"stubs";stubs.mkdir(exist_ok=True)
 for name,data in [("ClientTickEvents.java",EVENT),("Component.java",COMPONENT),("Probe.java",PROBE),("KeyMapping.java",KEY),("GLFW.java",GLFW)]:
  (stubs/name).write_text(data)
 dest=root/("java-"+folder.name);dest.mkdir()
 run([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",dest,folder/"Main.java",*sorted(stubs.glob("*.java"))])
 return run([java,"-cp",dest,"Probe"]).decode().splitlines()

def sdk_checks(a,target,sdk,lock,root,cases):
 package=target+"-mod-api";proj=root/("sdk-"+target);proj.mkdir();(proj/"src").mkdir()
 (proj/"Cargo.toml").write_text('[package]\nname="hopper-hud-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
 shutil.copyfile(lock,proj/"Cargo.lock")
 host_parts=[RUST_PREFIX+'use mod_api::Text;\n']
 model_parts=[MODEL]
 for idx,(lines,trace,assertion) in enumerate(cases):
  code="\n".join(lines)
  host_parts.append(f"fn case_{idx}(host:&mut dyn mod_api::ClientHost){{\n{code}\n}}")
  expected=f"vec!{json.dumps(trace)}" if trace else "Vec::<String>::new()"
  model_parts.append(f'#[test] fn case_{idx}(){{let mut p=Probe::default();for _ in 0..2{{let host=&mut p;\n{code}\n{assertion}}}assert_eq!(p.trace,{expected});}}')
 sdk_src="\n".join(host_parts);(proj/"src/lib.rs").write_text(sdk_src)
 env=dict(os.environ);env["CARGO_TARGET_DIR"]=str(a.target.resolve())
 check=subprocess.run([a.cargo,"check","--offline","--tests"],cwd=proj,env=env,capture_output=True,text=True,timeout=180)
 if check.returncode:raise AssertionError((target,check.stderr[-10000:],sdk_src))
 model="\n".join(model_parts);(proj/"model.rs").write_text(model)
 run([a.rustc,"--test","--edition=2024",proj/"model.rs","-o",proj/"model"])
 runtime=run([proj/"model"]).decode().strip()
 return {"cases":len(cases),"actual_sdk_host_typecheck":"passed","recording_rust_runtime":"passed","sdk_linked_runtime":"not-run","test_output":runtime,
         "sdk_manifest_sha256":hashlib.sha256((sdk/"Cargo.toml").read_bytes()).hexdigest(),"host_source_sha256":hashlib.sha256(sdk_src.encode()).hexdigest()}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for role in ("baseline","backend","reference","oracle","java","cargo","rustc","horizon","sunrise","horizon_lock","sunrise_lock","target"):
  p.add_argument("--"+role.replace("_","-"),type=pathlib.Path,required=True)
 p.add_argument("--front",type=pathlib.Path);a=p.parse_args()
 rows=[];cases={"horizon":[],"sunrise":[]};bad_original=None
 with tempfile.TemporaryDirectory(prefix="hopper-live-collections-") as td:
  root=pathlib.Path(td);lib=root/"library";lib.mkdir()
  env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-fallback")
  for name,(code,mode,kind) in CASES.items():
   folder=root/name;folder.mkdir();src=source(code,kind);(folder/"Main.java").write_text(src)
   req=json.dumps([{"path":"Main.java","text":src}]).encode()
   old=front(a.baseline,folder,lib,env);stock_cli=front(a.reference,folder,lib,env)
   stock=js([a.oracle,lib],input=req);blood=js([a.backend],input=req);blood["classes"]=blood["classes"]["files"]
   projection={k:blood[k] for k in old}
   if a.front:assert front(a.front,folder,lib,env)==projection,name
   diff=[k for k in FIELDS if stock[k]!=blood[k]];trace=None
   if mode=="positive":
    assert not blood["complete"] and blood["converted"]==blood["statements"]>old["converted"],(name,blood)
    trace=java_trace(a.java,folder,root)
    for target,key in [("horizon","hooks"),("sunrise","sunrise")]:
     lines=blood[key].get("client_tick_post",blood["hooks"]["client_tick_post"])[0]["lines"]
     assert not any(l.strip().startswith("// TODO") for l in lines),name
     assertion="assert_eq!(items,vec![0i32,0,0]);" if name=="original-enhanced-array-write" else ""
     cases[target].append((lines,trace,assertion))
    if name=="original-enhanced-array-write":
     # The actual original generator writes into an immutable vector while
     # .iter().copied() still holds its borrow. Compile that exact output.
     file=root/"old.rs";file.write_text("fn main(){\n"+"\n".join(stock["hooks"]["client_tick_post"][0]["lines"])+"\n}")
     result=subprocess.run([a.rustc,"--edition=2024",file,"-o",root/"old"],capture_output=True,text=True,timeout=30)
     assert result.returncode!=0 and ("E0502" in result.stderr or "E0596" in result.stderr),result.stderr
     bad_original={"compiled":False,"diagnostics":result.stderr}
   else:
    assert projection==old,(name,projection,old)
   rows.append({"case":name,"mode":mode,"source_sha256":hashlib.sha256(req).hexdigest(),
                "baseline":[old["converted"],old["statements"]],"blood":[blood["converted"],blood["statements"]],
                "rust":[stock["converted"],stock["statements"]],"original_core_differences":diff,"original_cli_exact":stock_cli==projection,
                "java_rust_expected_trace":trace})
  sdk={target:sdk_checks(a,target,path,lock,root,cases[target]) for target,path,lock in [("horizon",a.horizon,a.horizon_lock),("sunrise",a.sunrise,a.sunrise_lock)]}
  hashes={}
  for role in ("baseline","backend","reference","oracle","front"):
   path=getattr(a,role)
   if path:
    with path.open("rb") as f:hashes[role]=hashlib.file_digest(f,"sha256").hexdigest()
  print(json.dumps({"cases":len(rows),"positive":sum(r["mode"]=="positive" for r in rows),"prior_unchanged":sum(r["mode"]=="prior" for r in rows),
    "negative_preserved":sum(r["mode"]=="refuse" for r in rows),"original_invalid_borrow_proof":bad_original,"default_cli_replays":len(rows) if a.front else 0,
    "sdk":sdk,"binary_sha256":hashes,"rows":rows},indent=2))
if __name__=="__main__":main()
