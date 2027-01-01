#!/usr/bin/env python3
"""Conditional/scoped text ownership, actual default CLI and both SDK checks."""
import argparse
import hashlib
import importlib.util
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

spec=importlib.util.spec_from_file_location("text_proof", pathlib.Path(__file__).with_name("owned_text_replay.py"))
base=importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
PAUSE='client.isPaused()'
DECL='MutableComponent t=Component.literal("a");'
OBS='client.player.sendSystemMessage(t);'
CASES={
 "two-dynamic-branches": (DECL+' if(client.isPaused()){t.append("b"); t.withStyle(ChatFormatting.BOLD);} else {t.append("c"); t.withStyle(ChatFormatting.ITALIC);} '+OBS,"full"),
 "one-arm-dynamic": (DECL+' if(!client.isPaused())t.append("b"); '+OBS,"full"),
 "nested-empty-else": ('MutableComponent t=Component.empty(); if(client.isPaused()){if(!client.isPaused()){t.append("x");}else{t.append("y");}}else{} '+OBS,"full"),
 "constant-arm-previous-negative": (DECL+' if(true){t.append("b");} '+OBS,"full"),
 "siblings-reused-local": ('{ MutableComponent t=Component.literal("a"); if(client.isPaused())t.append("b"); else t.append("c"); '+OBS+' } { MutableComponent t=Component.literal("d"); t.append("e"); '+OBS+' }',"full"),
 "two-branch-local-lifetimes": ('if (client.isPaused()) { MutableComponent t=Component.literal("a"); t.append("b"); '+OBS+' } else { MutableComponent t=Component.literal("c"); t.append("d"); '+OBS+' }',"full"),
 "original-mixed-first-conditional-prefix": (base.MIXED.replace('a.append("b");','if (client.isPaused()) {a.append("b");} else {a.append("c");}'),"prefix"),
 "original-row0-unchanged": (base.MIXED,"prior"),
 "refuse-unknown-condition": (DECL+' if(unknown()){t.append("b");}else{t.append("c");} '+OBS,"refuse"),
 "refuse-alias-arm": (DECL+' if(client.isPaused()){t.append("b");}else{MutableComponent alias=t; alias.append("c");} '+OBS,"refuse"),
 "refuse-escape-arm": (DECL+' if(client.isPaused()){t.append("b");}else{sendSomewhere(t);} '+OBS,"refuse"),
 "refuse-repeated-observation": (DECL+' if(client.isPaused()){t.append("b");}else{t.append("c");} '+OBS+OBS,"refuse"),
 "refuse-observation-in-arm": (DECL+' if(client.isPaused()){t.append("b"); '+OBS+'}else{t.append("c");} '+OBS,"refuse"),
 "refuse-non-mutation-arm": (DECL+' if(client.isPaused()){t.append("b");}else{unknown();} '+OBS,"refuse"),
 "refuse-return-arm": (DECL+' if(client.isPaused()){t.append("b");}else{t.append("c");return;} '+OBS,"refuse"),
 "refuse-self-append-arm": (DECL+' if(client.isPaused()){t.append("b");}else{t.append(t);} '+OBS,"refuse"),
 "refuse-shared-child": (DECL+' if(client.isPaused()){t.append("b");}else{t.append(other);} '+OBS,"refuse"),
 "refuse-loop": (DECL+' while(client.isPaused()){t.append("b");} '+OBS,"refuse"),
}
RUN_PREFIX=base.RUST_PREFIX.replace("struct Probe{lines:Vec<String>}","struct Probe{lines:Vec<String>,paused:bool}").replace("impl Probe {fn chat_line","impl Probe {fn is_paused(&self)->bool{self.paused} fn chat_line")
base.JAVA_SRC["ClientTickEvents.java"]=base.JAVA_SRC["ClientTickEvents.java"].replace("public void fire(){cb.accept(new Client());}", "private boolean paused=false; public void fire(){cb.accept(new Client(paused));paused=!paused;}").replace("public static final class Client {public final Player player=new Player();}","public static final class Client {public final Player player=new Player(); private final boolean paused; public Client(boolean b){paused=b;} public boolean isPaused(){return paused;}}")

def sdk_checks(cargo,rustc,sdk,package,lock,target,root,cases):
 proj=root/("sdk-"+package);proj.mkdir();(proj/"src").mkdir()
 (proj/"Cargo.toml").write_text('[package]\nname="hopper-hud-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
 shutil.copyfile(lock,proj/"Cargo.lock")
 host_parts=[RUN_PREFIX];runtime=[]
 for idx,(lines,trace) in enumerate(cases):
  code="\n".join(lines);want=json.dumps(trace)
  host_parts.append(f"fn host_case_{idx}(host:&mut dyn mod_api::ClientHost){{\n{code}\n}}\n")
  runtime.append(f'#[test] fn run_case_{idx}(){{let mut p=Probe::default(); for _ in 0..2{{let host=&mut p;\n{code}\np.paused=!p.paused;}} assert_eq!(p.lines,vec!{want});}}\n')
 source="\n".join(host_parts);(proj/"src/lib.rs").write_text(source)
 env=dict(os.environ);env["CARGO_TARGET_DIR"]=str(target.resolve())
 check=subprocess.run([cargo,"check","--offline","--tests"],cwd=proj,env=env,capture_output=True,text=True,timeout=240)
 if check.returncode:raise AssertionError((package,check.stderr[-10000:],source))
 model=RUN_PREFIX.replace("use mod_api::Text;","").replace("use mod_api::text::TextContent;","")+base.MODEL_PREFIX+"\n"+"\n".join(runtime)
 (proj/"model.rs").write_text(model)
 base.run([rustc,"--test","--edition=2024",proj/"model.rs","-o",proj/"model"])
 out=base.run([proj/"model"]).decode().strip()
 return {"cases":len(cases),"actual_sdk_host_typecheck":"passed","recording_model_runtime":"passed","sdk_linked_runtime":"not-run","test_output":out,
         "sdk_manifest_sha256":hashlib.sha256((sdk/"Cargo.toml").read_bytes()).hexdigest(),"host_source_sha256":hashlib.sha256(source.encode()).hexdigest()}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for role in ("baseline","backend","reference","oracle","java","cargo","rustc","horizon","sunrise","horizon_lock","sunrise_lock","target"):
  p.add_argument("--"+role.replace("_","-"),type=pathlib.Path,required=True)
 p.add_argument("--front",type=pathlib.Path);a=p.parse_args()
 rows=[];sdk_cases={"horizon":[],"sunrise":[]}
 with tempfile.TemporaryDirectory(prefix="owned-text-branches-") as td:
  root=pathlib.Path(td);lib=root/"library";lib.mkdir()
  env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-Rust-fallback")
  for name,(code,mode) in CASES.items():
   folder=root/name;folder.mkdir()
   src=base.EVENT_IMPORT+base.MOJ+" class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{"+code+"});}}"
   (folder/"Main.java").write_text(src)
   wire=json.dumps([{"path":"Main.java","text":src}]).encode()
   old=base.front(a.baseline,folder,lib,env);stock_cli=base.front(a.reference,folder,lib,env)
   stock=base.jsonrun([a.oracle,lib],input=wire);blood=base.jsonrun([a.backend],input=wire);blood["classes"]=blood["classes"]["files"]
   projection={k:blood[k] for k in old}
   if a.front:assert base.front(a.front,folder,lib,env)==projection,name
   diff=[k for k in base.FIELDS if stock[k]!=blood[k]]
   trace=None
   if mode in ("full","prefix"):
    assert not blood["complete"] and blood["converted"]>old["converted"],(name,blood)
    java=base.java_trace(a.java,folder,root)
    if mode=="prefix":
     assert blood["converted"]==5 and blood["statements"]==8 and len(java)==6,(name,blood)
     trace=java[0:1]+java[3:4]
    else:
     assert blood["converted"]==blood["statements"],(name,blood)
     trace=java
    for target,key in [("horizon","hooks"),("sunrise","sunrise")]:
     lines=blood[key].get("client_tick_post",blood["hooks"]["client_tick_post"])[0]["lines"]
     if mode=="prefix":
      assert len([l for l in lines if l.strip().startswith("// TODO")])==3,(name,lines)
      lines=[l for l in lines if not l.strip().startswith("// TODO")]
     else:assert not any(l.strip().startswith("// TODO") for l in lines),name
     sdk_cases[target].append((lines,trace))
   else:
    assert projection==old,(name,old,projection)
   rows.append({"case":name,"mode":mode,"source_sha256":hashlib.sha256(wire).hexdigest(),
                "baseline":[old["converted"],old["statements"]],"blood":[blood["converted"],blood["statements"]],
                "rust":[stock["converted"],stock["statements"]],"core_differences":diff,
                "original_cli_exact":stock_cli==projection,"expected_java_trace":trace})
  sdk={}
  for name,path,lock in [("horizon",a.horizon,a.horizon_lock),("sunrise",a.sunrise,a.sunrise_lock)]:
   sdk[name]=sdk_checks(a.cargo,a.rustc,path,name+"-mod-api",lock,a.target,root,sdk_cases[name])
  hashes={}
  for role in ("baseline","backend","reference","oracle","front"):
   path=getattr(a,role)
   if path:
    with path.open("rb") as f:hashes[role]=hashlib.file_digest(f,"sha256").hexdigest()
  print(json.dumps({"cases":len(rows),"fully_new":sum(r["mode"]=="full" for r in rows),
   "new_safe_prefix":sum(r["mode"]=="prefix" for r in rows),"old_unchanged":sum(r["mode"]=="prior" for r in rows),
   "negative_preserved":sum(r["mode"]=="refuse" for r in rows),"sdk":sdk,"default_cli_replays":len(rows) if a.front else 0,
   "binary_sha256":hashes,"rows":rows},indent=2))
if __name__=="__main__":main()
