#!/usr/bin/env python3
"""Prove hook-local nullable String source dominance against original/JVM/Rust/SDK."""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import tempfile
import bounded_collection_replay as previous

ORIGIN = {
    "nullable-value": ("core/src/convert/classes/tests.rs", r'return a > 1 ? \"b\" : null;'),
    "nullable-early-return": ("core/src/convert/classes/tests.rs", 'if (a == null) return 0; return a.length();'),
    "nullable-short-circuit": ("core/src/convert/classes/tests.rs", 'return a != null && a.isEmpty();'),
    "nullable-map": ("core/src/convert/classes/tests.rs", r'String b = a.get(\"b\"); return b != null ? b : \"\";'),
    "nullable-no-exit": ("core/src/convert/classes/tests.rs", 'if (b == null) { zz(1); } return g(b);'),
}
# Valid focused adaptations of the actual original source patterns, preserving
# the null semantics but using one fresh listener-local owner and a chat trace.
CASES = {
    "original-nullable-map-ternary-missing": ('Map<String,String> a=new HashMap<>();String b=a.get("b");String show=b!=null?b:"";client.player.sendSystemMessage(Component.literal(show));',"positive","proper","nullable-map"),
    "original-nullable-map-ternary-present": ('Map<String,String> a=new HashMap<>();a.put("b","present");String b=a.get("b");client.player.sendSystemMessage(Component.literal(b!=null?b:""));',"positive","proper","nullable-map"),
    "original-nullable-value-ternary": ('String b=client.isPaused()?"b":null;client.player.sendSystemMessage(Component.literal(b!=null?b:"none"));',"positive","proper","nullable-value"),
    "original-early-return-utf16": ('String b=client.isPaused()?"🔥":null;if(b==null)return;client.player.sendSystemMessage(Component.literal(b+"/"+b.length()));',"positive","proper","nullable-early-return"),
    "original-nullable-short-circuit": ('String b=client.isPaused()?"":null;if(b!=null&&b.isEmpty())client.player.sendSystemMessage(Component.literal("empty"));if(null==b||b.length()==0)client.player.sendSystemMessage(Component.literal("empty-or-none"));',"positive","proper","nullable-short-circuit"),
    "then-else-exact-null": ('String b=client.isPaused()?null:"yes";if(null!=b){client.player.sendSystemMessage(Component.literal(b));}else{client.player.sendSystemMessage(Component.literal("none"));}',"positive","proper",None),
    "else-exit-present": ('String b=client.isPaused()?"a":null;if(b!=null)client.player.sendSystemMessage(Component.literal("present"));else return;client.player.sendSystemMessage(Component.literal(b));',"positive","proper",None),
    "negated-parenthesized-check": ('String b=(client.isPaused()?null:"a");if(!(b!=null))return;client.player.sendSystemMessage(Component.literal(b));',"positive","proper",None),
    "literal-null-and-present": ('String b=null;if(b==null)client.player.sendSystemMessage(Component.literal("none"));String v="ok";if(v!=null)client.player.sendSystemMessage(Component.literal(v));',"positive","proper",None),
    "map-removed-key-guarded": ('Map<String,String> a=new HashMap<>();a.put("x","old");a.remove("x");String b=a.get("x");client.player.sendSystemMessage(Component.literal(null==b?"removed":b));',"positive","proper",None),
    "guarded-repeated-content-observation": ('String b=client.isPaused()?"yes":null;if(b==null)return;client.player.sendSystemMessage(Component.literal(b));client.player.sendSystemMessage(Component.literal(b+"!"));',"positive","proper",None),
    "unguarded-read": ('String b=client.isPaused()?"x":null;client.player.sendSystemMessage(Component.literal(b));',"refuse","proper",None),
    "guard-not-outside-branch": ('String b=client.isPaused()?"x":null;if(b!=null)client.player.sendSystemMessage(Component.literal(b));client.player.sendSystemMessage(Component.literal(b));',"refuse","proper",None),
    "wrong-short-circuit-or": ('String b=client.isPaused()?"x":null;if(b!=null||b.isEmpty())client.player.sendSystemMessage(Component.literal("x"));',"refuse","proper",None),
    "wrong-short-circuit-and": ('String b=client.isPaused()?"x":null;if(b==null&&b.isEmpty())client.player.sendSystemMessage(Component.literal("x"));',"refuse","proper",None),
    "nullable-alias": ('String b=client.isPaused()?"x":null;if(b!=null){String alias=b;client.player.sendSystemMessage(Component.literal(alias));}',"refuse","proper",None),
    "parenthesized-alias": ('String b=client.isPaused()?"x":null;if(b==null)return;String alias=(b);client.player.sendSystemMessage(Component.literal(alias));',"refuse","proper",None),
    "nullable-capture": ('String b=client.isPaused()?"x":null;if(b!=null){other.run(()->client.player.sendSystemMessage(Component.literal(b)));}',"refuse","proper",None),
    "nullable-reference-equality": ('String b=client.isPaused()?"x":null;if(b!=null&&b=="x")client.player.sendSystemMessage(Component.literal("identity"));',"refuse","proper",None),
    "nullable-reassignment": ('String b=null;b="x";if(b!=null)client.player.sendSystemMessage(Component.literal(b));',"refuse","proper",None),
    "unknown-nullable-initializer": ('String b=unknown();if(b!=null)client.player.sendSystemMessage(Component.literal(b));',"refuse","proper",None),
    "map-unguarded-missing": ('Map<String,String> m=new HashMap<>();String b=m.get("x");client.player.sendSystemMessage(Component.literal(b));',"refuse","proper","nullable-map"),
    "map-boxed-null-unbox": ('Map<String,Integer> m=new HashMap<>();int b=m.get("x");client.player.sendSystemMessage(Component.literal(""+b));',"refuse","proper",None),
    "unknown-guarded-use": ('String b=null;if(b!=null)unknown(b);',"refuse","proper",None),
    "other-branch-unproved": ('String b=client.isPaused()?"a":null;if(b!=null){client.player.sendSystemMessage(Component.literal(b));}else{client.player.sendSystemMessage(Component.literal(b));}',"refuse","proper",None),
    "original-null-check-no-exit-adapted": ('String b=client.isPaused()?"a":null;if(b==null)client.player.sendSystemMessage(Component.literal("none"));client.player.sendSystemMessage(Component.literal(b));',"refuse","proper","nullable-no-exit"),
    "sibling-scope-no-leak": ('String b=client.isPaused()?"a":null;{if(b==null)return;}client.player.sendSystemMessage(Component.literal(b));',"refuse","proper",None),
    "unknown-lambda-exit-no-proof": ('String b=client.isPaused()?"a":null;if(b==null)other.run(()->{return;});client.player.sendSystemMessage(Component.literal(b));',"refuse","proper",None),
    "foreign-string-type": ('String b=client.isPaused()?"a":null;if(b!=null)client.player.sendSystemMessage(Component.literal(b));',"refuse","foreign-string",None),
}
EVENT="""package net.fabricmc.fabric.api.client.event.lifecycle.v1;
public final class ClientTickEvents{
 public static final Tick END_CLIENT_TICK=new Tick();
 public static final class Tick{private java.util.function.Consumer<Client> cb;public void register(java.util.function.Consumer<Client> c){cb=c;}public void fire(boolean paused){cb.accept(new Client(paused));}}
 public static final class Client{private final boolean paused;public final Player player=new Player();Client(boolean p){paused=p;}public boolean isPaused(){return paused;}}
 public static final class Player{public void sendSystemMessage(net.minecraft.network.chat.Component c){System.out.println(c.text);}}
}"""
PROBE="""import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Probe{public static void main(String[] a){new Main().init();for(boolean p:new boolean[]{false,true,false,true})ClientTickEvents.END_CLIENT_TICK.fire(p);}}"""
MODEL=previous.RUST_PREFIX+'''struct Text(String);
impl Text{fn literal(s:impl Into<String>)->Self{Self(s.into())}}
#[derive(Default)] struct Probe{trace:Vec<String>,paused:bool}
impl Probe{fn chat_line(&mut self,t:Text)->Result<(),()>{self.trace.push(t.0);Ok(())}fn is_paused(&self)->bool{self.paused}}
'''

def java_trace(java,folder,root):
    stubs=root/"stubs";stubs.mkdir(exist_ok=True)
    for name,data in [("ClientTickEvents.java",EVENT),("Component.java",previous.COMPONENT),("Probe.java",PROBE)]: (stubs/name).write_text(data)
    dest=root/("jvm-"+folder.name);dest.mkdir()
    previous.run([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",dest,folder/"Main.java",*sorted(stubs.glob("*.java"))])
    return previous.run([java,"-cp",dest,"Probe"]).decode().splitlines()

def sdk_checks(a,target,sdk,lock,root,cases):
    package=target+"-mod-api";proj=root/("sdk-"+target);proj.mkdir();(proj/"src").mkdir()
    (proj/"Cargo.toml").write_text('[package]\nname="hopper-nullable-hook-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
    shutil.copyfile(lock,proj/"Cargo.lock")
    host_parts=[previous.RUST_PREFIX+'use mod_api::Text;\n'];model_parts=[MODEL]
    for idx,(lines,trace) in enumerate(cases):
        code="\n".join(lines)
        host_parts.append(f"fn case_{idx}(host:&mut dyn mod_api::ClientHost){{\n{code}\n}}")
        expected=f"vec!{json.dumps(trace,ensure_ascii=False)}" if trace else "Vec::<String>::new()"
        # Use a separate callback function so each emitted return exits only
        # that invocation, not the four-invocation comparison test itself.
        model_parts.append(f'fn hook_{idx}(host:&mut Probe){{\n{code}\n}}\n#[test] fn case_{idx}(){{let mut p=Probe::default();for flag in [false,true,false,true]{{p.paused=flag;hook_{idx}(&mut p);}}assert_eq!(p.trace,{expected});}}')
    host_src="\n".join(host_parts);(proj/"src/lib.rs").write_text(host_src)
    env=dict(os.environ);env["CARGO_TARGET_DIR"]=str(a.target.resolve())
    check=subprocess.run([a.cargo,"check","--offline","--tests"],cwd=proj,env=env,capture_output=True,text=True,timeout=180)
    if check.returncode:raise AssertionError((target,check.stderr[-10000:],host_src))
    model="\n".join(model_parts);(proj/"model.rs").write_text(model)
    try:previous.run([a.rustc,"--test","--edition=2024",proj/"model.rs","-o",proj/"model"])
    except subprocess.CalledProcessError as e:raise AssertionError((e.stderr.decode(),model)) from e
    runtime=previous.run([proj/"model"]).decode().strip()
    return {"cases":len(cases),"actual_sdk_host_typecheck":"passed","recording_rust_runtime":"passed","sdk_linked_runtime":"not-run","test_output":runtime,
            "sdk_manifest_sha256":hashlib.sha256((sdk/"Cargo.toml").read_bytes()).hexdigest(),"host_source_sha256":hashlib.sha256(host_src.encode()).hexdigest()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for role in ("baseline","backend","reference","oracle","java","cargo","rustc","horizon","sunrise","horizon_lock","sunrise_lock","target"):
        p.add_argument("--"+role.replace("_","-"),type=pathlib.Path,required=True)
    p.add_argument("--front",type=pathlib.Path);a=p.parse_args()
    repo=pathlib.Path(__file__).resolve().parents[2];origins={}
    for name,(path,snippet) in ORIGIN.items():
        file=repo/path;assert snippet in file.read_text(),(path,snippet)
        origins[name]={"rust_path":path,"source_sha256":hashlib.sha256(file.read_bytes()).hexdigest(),"source_excerpt":snippet}
    rows=[];cases={"horizon":[],"sunrise":[]}
    with tempfile.TemporaryDirectory(prefix="hopper-nullable-hook-") as td:
        root=pathlib.Path(td);lib=root/"library";lib.mkdir()
        env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-fallback")
        fixtures=dict(CASES)
        for name,(code,mode,kind,origin) in previous.CASES.items():
            # The former nullable guard becomes a proved positive, not a
            # silently dropped regression. All other prior hook cases remain
            # exact or safely inert; original class paths are a separate lane.
            fixtures["prior-"+name]=(code,"positive" if name=="refuse-original-nullable-map-adapted" else "prior",kind,"nullable-map" if name=="refuse-original-nullable-map-adapted" else None)
        for name,(code,mode,kind,origin) in fixtures.items():
            folder=root/name;folder.mkdir();src=previous.source(code,kind)
            if kind=="foreign-string":src=src.replace("import java.util.List;","import fake.String; import java.util.List;")
            (folder/"Main.java").write_text(src);req=json.dumps([{"path":"Main.java","text":src}]).encode()
            old=previous.front(a.baseline,folder,lib,env);stock_cli=previous.front(a.reference,folder,lib,env)
            stock=previous.js([a.oracle,lib],input=req);blood=previous.js([a.backend],input=req);blood["classes"]=blood["classes"]["files"]
            projection={k:blood[k] for k in old};exact=projection==old
            if a.front:assert previous.front(a.front,folder,lib,env)==projection,(name,projection)
            trace=None
            if mode=="positive":
                assert not blood["complete"] and blood["converted"]==blood["statements"]>old["converted"],(name,blood)
                trace=java_trace(a.java,folder,root)
                for target,key in [("horizon","hooks"),("sunrise","sunrise")]:
                    lines=blood[key].get("client_tick_post",blood["hooks"]["client_tick_post"])[0]["lines"]
                    assert not any(l.strip().startswith("// TODO") for l in lines),name
                    cases[target].append((lines,trace))
            elif not exact:
                # Inert dependency rollback may group TODOs differently. No
                # changed executing outputs are accepted on this guard path.
                assert projection['converted']==old['converted']==0,(name,projection,old)
                assert all(line.strip().startswith("// TODO") for result in (projection,old) for blocks in result['hooks'].values() for block in blocks for line in block['lines']),(name,projection,old)
                assert all(projection[k]==old[k] for k in old if k not in ('hooks','statements')),(name,projection,old)
            rows.append({"case":name,"mode":mode,"baseline_exact":exact,"original_source_pattern":origin,"source_sha256":hashlib.sha256(req).hexdigest(),"baseline":[old["converted"],old["statements"]],"blood":[blood["converted"],blood["statements"]],"rust":[stock["converted"],stock["statements"]],"original_core_differences":[k for k in previous.FIELDS if stock[k]!=blood[k]],"original_cli_exact":stock_cli==projection,"java_rust_expected_trace":trace})
        sdk={target:sdk_checks(a,target,path,lock,root,cases[target]) for target,path,lock in [("horizon",a.horizon,a.horizon_lock),("sunrise",a.sunrise,a.sunrise_lock)]}
        hashes={}
        for role in ("baseline","backend","reference","oracle","front"):
            path=getattr(a,role)
            if path:
                with path.open("rb") as f:hashes[role]=hashlib.file_digest(f,"sha256").hexdigest()
        print(json.dumps({"cases":len(rows),"positive":sum(r["mode"]=="positive" for r in rows),"prior_unchanged":sum(r["mode"]=="prior" and r["baseline_exact"] for r in rows),"refusal_guards":sum(r["mode"]=="refuse" for r in rows),"inert_regrouped":sum(r["mode"]!="positive" and not r["baseline_exact"] for r in rows),"default_cli_replays":len(rows) if a.front else 0,"original_source_patterns":origins,"sdk":sdk,"binary_sha256":hashes,"rows":rows},indent=2))
if __name__=="__main__": main()
