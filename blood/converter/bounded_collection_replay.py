#!/usr/bin/env python3
"""Fresh local collection replay: ordered bounds, non-null lookup, original source and exact target comparison."""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

IMPORTS = ("import java.util.List; import java.util.ArrayList; import java.util.Map; import java.util.HashMap; import java.util.Set; import java.util.HashSet; "
           "import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component; ")
# Each original-expression adaptation makes the JDK types explicit and gives the
# callback a fresh owner rather than asserting a class-field or argument proof.
ORIGIN = {
 "names-last": ("core/src/convert/tests.rs", 'static String last() { return all.get(all.size() - 1); }'),
 "int-list-self-size": ("core/src/convert/classes/tests.rs", 'SEEN.add(n); SEEN.add(SEEN.size());'),
 "contains": ("core/src/convert/classes/tests.rs", 'if (!out.contains(s)) out.add(s);'),
 "map-unbox": ("core/src/convert/classes/tests.rs", r'return a.get(\"b\");'),
 "nullable-map": ("core/src/convert/classes/tests.rs", r'String b = a.get(\"b\"); return b != null ? b : \"\";'),
}
CASES = {
 "original-last-adapted": ('List<String> all = new ArrayList<>(); all.add("a"); String last = all.get(all.size() - 1); client.player.sendSystemMessage(Component.literal(last));',"positive","proper","names-last"),
 "original-int-list-self-size-adapted": ('List<Integer> SEEN = new ArrayList<>(); SEEN.add(7); SEEN.add(SEEN.size()); int last = SEEN.get(SEEN.size() - 1); client.player.sendSystemMessage(Component.literal(""+last));',"positive","proper","int-list-self-size"),
 "original-list-contains-adapted": ('List<String> out = new ArrayList<>(); out.add("a"); if (!out.contains("b")) client.player.sendSystemMessage(Component.literal("missing")); if (out.contains("a")) client.player.sendSystemMessage(Component.literal("found"));',"positive","proper","contains"),
 "original-map-unbox-adapted": ('Map<String,Integer> a = new HashMap<>(); a.put("b",2147483647); a.put("b",a.get("b")+1); int last=a.get("b"); client.player.sendSystemMessage(Component.literal(""+last));',"positive","proper","map-unbox"),
 "list-write-then-read": ('List<String> all=new ArrayList<>(); all.add("a"); all.add("b"); String last=all.get(all.size()-1); all.set(1,"c"); all.add(0,"d"); all.remove(1); client.player.sendSystemMessage(Component.literal(last+all.get(0)+all.get(1)));',"positive","proper",None),
 "int-list-self-get-and-positional": ('ArrayList<Integer> a=new ArrayList<>();a.add(7);a.add(a.size());a.add(a.get(0)+1);a.set(1,a.get(2)*2);a.add(0,5);a.remove(1);int last=a.get(a.size()-1);client.player.sendSystemMessage(Component.literal(""+last+"/"+a.size()));',"positive","proper",None),
 "map-key-default-overwrite-remove": ('Map<String,Integer> m=new HashMap<>();m.put("x",1);m.put("x",m.get("x")+1);int got=m.get("x");int missing=m.getOrDefault("y",9);int present=m.getOrDefault("x",42);if(m.containsKey("x"))client.player.sendSystemMessage(Component.literal(""+got+missing+present));m.remove("x");if(!m.containsKey("x"))client.player.sendSystemMessage(Component.literal("gone"));m.clear();int clear=m.getOrDefault("x",8);client.player.sendSystemMessage(Component.literal(""+clear));',"positive","proper",None),
 "string-map-copy-and-default": ('HashMap<String,String> map=new HashMap<>();map.put("x","🔥");String first=map.get("x");map.put("x","b");String d=map.getOrDefault("missing","none");String p=map.getOrDefault("x","fallback");map.put("second",map.get("x"));client.player.sendSystemMessage(Component.literal(first+d+p+map.get("second")));',"positive","proper",None),
 "set-membership-and-duplicates": ('Set<String> set=new HashSet<>();set.add("x");set.add("x");set.add("🔥");if(set.contains("x"))client.player.sendSystemMessage(Component.literal(""+set.size()));set.remove("x");if(!set.contains("x"))client.player.sendSystemMessage(Component.literal(""+set.size()));set.clear();if(set.isEmpty())client.player.sendSystemMessage(Component.literal("empty"));',"positive","proper",None),
 "prior-list-size": ('List<String> all=new ArrayList<>(); all.add("a"); if(all.size()>0)return;',"prior","proper",None),
 "prior-list-is-empty": ('List<String> all=new ArrayList<>(); all.add("a"); if(!all.isEmpty())return;',"prior","proper",None),
 "prior-list-live-loop": ('List<String> a=new ArrayList<>();a.add("one");a.add("two");a.add("three");for(String word:a){client.player.sendSystemMessage(Component.literal(word));a.set(1,"next");a.set(2,word);}for(String word:a){client.player.sendSystemMessage(Component.literal(word));}',"prior","proper",None),
 "prior-fixed-array": ('int[] items=new int[3];for(int i:items){items[0]=i;}',"prior","proper",None),
 "refuse-late-list-length": ('List<String> a=new ArrayList<>();String x=a.get(0);a.add("late");client.player.sendSystemMessage(Component.literal(x));',"refuse","proper",None),
 "refuse-cleared-list": ('List<String> a=new ArrayList<>();a.add("x");a.clear();String x=a.get(a.size()-1);client.player.sendSystemMessage(Component.literal(x));',"refuse","proper",None),
 "refuse-list-set-oob": ('List<String> a=new ArrayList<>();a.add("x");a.set(1,"b");',"refuse","proper",None),
 "refuse-list-remove-oob": ('List<String> a=new ArrayList<>();a.add("x");a.remove(1);',"refuse","proper",None),
 "refuse-list-dynamic-index": ('List<String> a=new ArrayList<>();a.add("x");int idx=0;String x=a.get(idx);client.player.sendSystemMessage(Component.literal(x));',"refuse","proper",None),
 "refuse-map-late-key": ('Map<String,Integer> m=new HashMap<>();int got=m.get("x");m.put("x",1);client.player.sendSystemMessage(Component.literal(""+got));',"refuse","proper",None),
 "refuse-map-conditional-key": ('Map<String,Integer> m=new HashMap<>();if(client.isPaused())m.put("x",1);int got=m.get("x");client.player.sendSystemMessage(Component.literal(""+got));',"refuse","proper",None),
 "refuse-map-removed-key": ('Map<String,Integer> m=new HashMap<>();m.put("x",1);m.remove("x");int got=m.get("x");client.player.sendSystemMessage(Component.literal(""+got));',"refuse","proper",None),
 "refuse-null-map-value": ('Map<String,String> m=new HashMap<>();m.put("x",null);String x=m.get("x");client.player.sendSystemMessage(Component.literal(x));',"refuse","proper",None),
 "refuse-original-nullable-map-adapted": ('Map<String,String> a=new HashMap<>();String b=a.get("b");if(b!=null)client.player.sendSystemMessage(Component.literal(b));',"refuse","proper","nullable-map"),
 "refuse-map-alias": ('Map<String,String> m=new HashMap<>();m.put("x","a");Map<String,String> alias=m;alias.put("x","b");',"refuse","proper",None),
 "refuse-boxed-reference-equality": ('Map<String,Integer> m=new HashMap<>();m.put("x",129);m.put("y",129);if(m.get("x")==m.get("y"))client.setScreen(null);',"refuse","proper",None),
 "refuse-map-unknown-eager-default": ('Map<String,String> m=new HashMap<>();m.put("x","a");String x=m.getOrDefault("x",unknown());client.player.sendSystemMessage(Component.literal(x));',"refuse","proper",None),
 "refuse-map-capture": ('Map<String,String> m=new HashMap<>();m.put("x","a");other.run(()->m.get("x"));',"refuse","proper",None),
 "refuse-map-owner-escape": ('Map<String,String> m=new HashMap<>();m.put("x","a");consume(m);',"refuse","proper",None),
 "refuse-set-unordered-iteration": ('Set<String> s=new HashSet<>();s.add("x");for(String item:s){client.player.sendSystemMessage(Component.literal(item));}',"refuse","proper",None),
 "refuse-set-fail-fast-structural": ('Set<String> s=new HashSet<>();s.add("x");for(String item:s){s.remove(item);}',"refuse","proper",None),
 "refuse-foreign-map": ('Map<String,Integer> m=new HashMap<>();m.put("x",1);int got=m.get("x");client.player.sendSystemMessage(Component.literal(""+got));',"refuse","foreign-map",None),
 "refuse-foreign-integer": ('Map<String,Integer> m=new HashMap<>();m.put("x",1);int got=m.get("x");client.player.sendSystemMessage(Component.literal(""+got));',"refuse","foreign-int",None),
 "refuse-string-reference-equality": ('Map<String,String> m=new HashMap<>();m.put("x","a");String a=m.get("x");if(a=="a")client.player.sendSystemMessage(Component.literal("identity"));',"refuse","proper",None),
 "refuse-escaped-key": (r'Map<String,Integer> m=new HashMap<>();m.put("\u0078",1);int got=m.get("x");client.player.sendSystemMessage(Component.literal(""+got));',"refuse","proper",None),
}
# Exact original test bodies, with proper JDK imports, are independent class
# paths; these verify the hook proof did not rewrite their separate behavior.
CLASS_CASES = {
 "original-list-contains-class": ('static List<String> f(List<String> in){List<String> out = new ArrayList<>(); for (String s : in) { if (!out.contains(s)) out.add(s); } return out;}',"contains"),
 "original-map-int-class": ('static int f(Map<String, Integer> a){return a.get("b");}',"map-unbox"),
 "original-map-null-class": ('static String f(Map<String, String> a){String b = a.get("b"); return b != null ? b : "";}',"nullable-map"),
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
    imp=IMPORTS
    if kind=="foreign-map":imp=imp.replace("java.util.Map","fake.Map")
    if kind=="foreign-int":imp+="import fake.Integer; "
    if kind=="class":return imp+"class Main {"+code+" static int zz(int a){return a+1;} }"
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
 (proj/"Cargo.toml").write_text('[package]\nname="hopper-bounded-collection-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
 shutil.copyfile(lock,proj/"Cargo.lock")
 host_parts=[RUST_PREFIX+'use mod_api::Text;\n']
 model_parts=[MODEL]
 for idx,(lines,trace,assertion) in enumerate(cases):
  code="\n".join(lines)
  host_parts.append(f"fn case_{idx}(host:&mut dyn mod_api::ClientHost){{\n{code}\n}}")
  expected=f"vec!{json.dumps(trace,ensure_ascii=False)}" if trace else "Vec::<String>::new()"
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
    repo=pathlib.Path(__file__).resolve().parents[2]
    original={}
    for name,(path,snippet) in ORIGIN.items():
        file=repo/path
        # Original Rust literal uses escaped double quotes.
        assert snippet in file.read_text(), (path,snippet)
        original[name]={"rust_path":path,"source_sha256":hashlib.sha256(file.read_bytes()).hexdigest(),"source_excerpt":snippet}
    rows=[];cases={"horizon":[],"sunrise":[]}
    with tempfile.TemporaryDirectory(prefix="hopper-bounded-collection-") as td:
        root=pathlib.Path(td);lib=root/"library";lib.mkdir()
        env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-fallback")
        fixtures=dict(CASES)
        fixtures.update({name:(code,"original-class","class",origin) for name,(code,origin) in CLASS_CASES.items()})
        for name,(code,mode,kind,origin) in fixtures.items():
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
                    cases[target].append((lines,trace,""))
            elif mode=="refuse" and projection!=old:
                # Dependency rollback may collapse separate Java TODOs into
                # one inert group. Do not equate this with active code parity.
                assert projection['converted']==old['converted']==0,(name,projection,old)
                assert all(line.strip().startswith("// TODO") for result in (projection,old) for blocks in result['hooks'].values() for block in blocks for line in block['lines']),(name,projection,old)
                assert all(projection[k]==old[k] for k in old if k not in ('hooks','statements')),(name,projection,old)
            else:
                assert projection==old,(name,projection,old)
            rows.append({"case":name,"mode":mode,"baseline_exact":projection==old,"original_source_pattern":origin,"source_sha256":hashlib.sha256(req).hexdigest(),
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
                "negative_preserved":sum(r["mode"]=="refuse" for r in rows),"original_class_controls":sum(r["mode"]=="original-class" for r in rows),"default_cli_replays":len(rows) if a.front else 0,
                "original_source_patterns":original,"sdk":sdk,"binary_sha256":hashes,"rows":rows},indent=2))
if __name__=="__main__": main()
