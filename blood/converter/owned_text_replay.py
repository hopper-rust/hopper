#!/usr/bin/env python3
"""Replay fresh text ownership with Java stub lifecycle and real SDK Rust Text.

Actual Java source executes the mutation/alias semantics on a minimal JVM
component double; Rust uses the pinned SDK's real Text and ClientHost types.
The observed chat sink is a recording double. No game launch or runtime
Minecraft class implementation is claimed.
"""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import tempfile

EVENT_IMPORT="import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;"
MOJ="import net.minecraft.network.chat.Component; import net.minecraft.network.chat.MutableComponent; import net.minecraft.ChatFormatting;"
YARN="import net.minecraft.text.Text; import net.minecraft.text.MutableText; import net.minecraft.util.Formatting;"
APPEND='MutableComponent t=Component.literal("a"); t.append("b"); client.player.sendSystemMessage(t);'
MIXED='MutableComponent a = Component.literal("a"); a.append("b"); client.player.sendSystemMessage(a); MutableComponent b = Component.literal("b"); client.player.sendSystemMessage(b.withStyle(ChatFormatting.RED)); client.player.sendSystemMessage(b);'
CASES={
    "rich-text-shared-mutation-refusal": (APPEND,MOJ,"full"),
    "multi-append-and-style": ('MutableComponent t=Component.literal("a"); t.append("b").append(Component.literal("c")); t.withStyle(ChatFormatting.BOLD,ChatFormatting.RED); client.player.sendSystemMessage(t);',MOJ,"full"),
    "empty-style-then-append": ('MutableComponent t=Component.empty(); t.withStyle(ChatFormatting.ITALIC); t.append(Component.literal("z")); client.player.sendSystemMessage(t);',MOJ,"full"),
    "yarn-fresh-append-style": ('MutableText x=Text.literal("a"); x.append("b").formatted(Formatting.ITALIC); client.player.sendMessage(x,false);',YARN,"full"),
    "original-dual-local-proper-imports": (MIXED,MOJ,"prefix"),
    "original-dual-local-no-imports": (MIXED,"","refuse"),
    "refuse-multiple-observations": (APPEND+' client.player.sendSystemMessage(t);',MOJ,"refuse"),
    "refuse-observation-before-write": ('MutableComponent t=Component.literal("a"); client.player.sendSystemMessage(t); t.append("b"); client.player.sendSystemMessage(t);',MOJ,"refuse"),
    "refuse-shared-alias": ('MutableComponent t=Component.literal("a"); MutableComponent x=t; t.append("b"); client.player.sendSystemMessage(x);',MOJ,"refuse"),
    "refuse-explicit-escape": (APPEND.replace('t.append("b");','publish(t); t.append("b");'),MOJ,"refuse"),
    "refuse-self-append": (APPEND.replace('t.append("b")','t.append(t)'),MOJ,"refuse"),
    "refuse-reset": (APPEND.replace('t.append("b")','t.withStyle(ChatFormatting.RESET)'),MOJ,"refuse"),
    "refuse-conditional": (APPEND.replace('t.append("b");','if(true){t.append("b");}'),MOJ,"refuse"),
    "refuse-unknown-child": (APPEND.replace('t.append("b")','t.append(other)'),MOJ,"refuse"),
    "refuse-borrowed-initializer": (APPEND.replace('Component.literal("a")','existing()'),MOJ,"refuse"),
    "refuse-fake-import": (APPEND,MOJ.replace('net.minecraft.network.chat.MutableComponent','fake.MutableComponent'),"refuse"),
    "refuse-duplicate-import": (APPEND,MOJ+' import fake.Component;',"refuse"),
}
FIELDS=("hooks","sunrise","settings","variables","classes","converted","statements","key_defaults","kept")
JAVA_SRC={
 "ProbeText.java": """package probe;
public class ProbeText {
 public String root,color="-";
 public boolean bold=false,italic=false,underlined=false,strikethrough=false,obfuscated=false;
 public java.util.List<ProbeText> children=new java.util.ArrayList<>();
 public ProbeText(String s){root=s;}
 protected void style(String name){ switch(name){
 case "BOLD":bold=true;break;case "ITALIC":italic=true;break;
 case "UNDERLINE":underlined=true;break;case "STRIKETHROUGH":strikethrough=true;break;
 case "OBFUSCATED":obfuscated=true;break;
 default:color=name.toLowerCase(java.util.Locale.ROOT);}}
 public String snapshot(){var out=new StringBuilder("("+root+"|"+color+"|"+bold+"|"+italic+"|"+underlined+"|"+strikethrough+"|"+obfuscated);
 for(var child:children)out.append(child.snapshot());return out.append(")").toString();}
}""",
 "Component.java": """package net.minecraft.network.chat;
public class Component extends probe.ProbeText{
 protected Component(String s){super(s);}
 public static MutableComponent empty(){return new MutableComponent("");}
 public static MutableComponent literal(String s){return new MutableComponent(s);}
}""",
 "MutableComponent.java": """package net.minecraft.network.chat;
public class MutableComponent extends Component{
 public MutableComponent(String s){super(s);}
 public MutableComponent append(String s){return append(Component.literal(s));}
 public MutableComponent append(Component c){children.add(c);return this;}
 public MutableComponent withStyle(net.minecraft.ChatFormatting... flags){for(var f:flags)style(f.name());return this;}
}""",
 "ChatFormatting.java": "package net.minecraft; public enum ChatFormatting{BOLD,RED,ITALIC,RESET,UNDERLINE,STRIKETHROUGH,OBFUSCATED}",
 "Formatting.java": "package net.minecraft.util; public enum Formatting{BOLD,RED,ITALIC,RESET,UNDERLINE,STRIKETHROUGH,OBFUSCATED}",
 "Text.java": """package net.minecraft.text;
public class Text extends probe.ProbeText{
 protected Text(String s){super(s);}
 public static MutableText literal(String s){return new MutableText(s);}
 public static MutableText empty(){return new MutableText("");}
}""",
 "MutableText.java": """package net.minecraft.text;
public class MutableText extends Text{
 public MutableText(String s){super(s);}
 public MutableText append(String s){return append(Text.literal(s));}
 public MutableText append(Text t){children.add(t);return this;}
 public MutableText formatted(net.minecraft.util.Formatting... flags){for(var f:flags)style(f.name());return this;}
}""",
 "ClientTickEvents.java": """package net.fabricmc.fabric.api.client.event.lifecycle.v1;
public final class ClientTickEvents {
 public static final Tick END_CLIENT_TICK=new Tick();
 public static final class Tick {private java.util.function.Consumer<Client> cb;
 public void register(java.util.function.Consumer<Client> c){cb=c;}
 public void fire(){cb.accept(new Client());}}
 public static final class Client {public final Player player=new Player();}
 public static final class Player {
 public void sendSystemMessage(net.minecraft.network.chat.Component c){System.out.println(c.snapshot());}
 public void sendMessage(net.minecraft.text.Text c, boolean ignored){System.out.println(c.snapshot());}}
}""",
 "Probe.java": """import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Probe{public static void main(String[] a){new Main().init();ClientTickEvents.END_CLIENT_TICK.fire();ClientTickEvents.END_CLIENT_TICK.fire();}}"""
}

RUST_PREFIX=r'''
#![allow(dead_code, unused_mut, unused_imports, unused_variables)]
use mod_api::Text;
use mod_api::text::TextContent;
fn snapshot(t:&Text)->String{
 let root=match &t.content {TextContent::Literal(s)=>s.as_str(),_=>panic!("nonliteral text")};
 let mut out=format!("({}|{}|{}|{}|{}|{}|{}",root,t.style.color.as_deref().unwrap_or("-"),
   t.style.bold.unwrap_or(false),t.style.italic.unwrap_or(false),t.style.underlined.unwrap_or(false),
   t.style.strikethrough.unwrap_or(false),t.style.obfuscated.unwrap_or(false));
 for c in &t.children{out.push_str(&snapshot(c));}out.push(')');out
}
#[derive(Default)] struct Probe{lines:Vec<String>}
impl Probe {fn chat_line(&mut self,t:Text)->Result<(), ()>{self.lines.push(snapshot(&t));Ok(())}}
'''

def run(args,**kw):
 p=subprocess.run(args,check=True,capture_output=True,timeout=180,**kw);return p.stdout
def jsonrun(args,**kw):return json.loads(run(args,**kw))
def front(binary,folder,library,env):
 return jsonrun([binary,"convert",folder,"--json","--library",library],env=env)
def java_trace(java,folder,root):
 stub=root/"stubs";stub.mkdir(exist_ok=True)
 for name,src in JAVA_SRC.items():(stub/name).write_text(src)
 dest=root/("java-"+folder.name);dest.mkdir()
 run([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",dest,folder/"Main.java",*sorted(stub.glob("*.java"))])
 return run([java,"-cp",dest,"Probe"]).decode().splitlines()
MODEL_PREFIX=r'''
#[derive(Default,Clone)] struct Style {color:Option<String>,bold:Option<bool>,italic:Option<bool>,underlined:Option<bool>,strikethrough:Option<bool>,obfuscated:Option<bool>}
#[derive(Clone)] struct Text {content:TextContent,style:Style,children:Vec<Text>}
#[derive(Clone)] enum TextContent {Literal(String),Other}
impl Text {fn literal(s:impl Into<String>)->Self{Text{content:TextContent::Literal(s.into()),style:Style::default(),children:vec![]}}
fn append(mut self, child:Text)->Self{self.children.push(child);self}}
'''
def sdk_tests(cargo,sdk,package,lock,target,root,cases,rustc,linked):

 proj=root/("sdk-"+package);proj.mkdir();(proj/"src").mkdir()
 (proj/"Cargo.toml").write_text('[package]\nname="hopper-hud-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
 shutil.copyfile(lock,proj/"Cargo.lock")
 parts=[RUST_PREFIX]
 for idx,(name,lines,trace) in enumerate(cases):
  code="\n".join(lines)
  # Compile the exact emitted statements against the actual SDK host trait,
  # and run them again with a capture sink using the same SDK Text tree.
  parts.append(f"fn host_case_{idx}(host:&mut dyn mod_api::ClientHost){{\n{code}\n}}\n")
  want=json.dumps(trace)
  parts.append(f'#[test] fn run_case_{idx}(){{let mut p=Probe::default(); for _ in 0..2{{let host=&mut p;\n{code}\n}} assert_eq!(p.lines,vec!{want});}}\n')
 source="\n".join(parts);(proj/"src/lib.rs").write_text(source)
 env=dict(os.environ);env["CARGO_TARGET_DIR"]=str(target.resolve())
 check=subprocess.run([cargo,"check","--offline","--tests"],cwd=proj,env=env,capture_output=True,text=True,timeout=240)
 if check.returncode:raise AssertionError((package,check.stderr[-10000:],source))
 if linked:
  test=subprocess.run([cargo,"test","--offline","--lib"],cwd=proj,env=env,capture_output=True,text=True,timeout=900)
  if test.returncode:raise AssertionError((package,test.stderr[-10000:],test.stdout[-8000:],source))
 else:
  # Independently execute the generated Rust against a trivial recording
  # model; actual SDK typechecking above is a distinct proof and not
  # mislabeled as SDK runtime execution.
  base=RUST_PREFIX.replace("use mod_api::Text;","").replace("use mod_api::text::TextContent;", "")
  model=base+MODEL_PREFIX+"\n"+"\n".join(parts[2::2])
  (proj/"model.rs").write_text(model)
  run([rustc,"--test","--edition=2024",proj/"model.rs","-o",proj/"model"])
  test=subprocess.run([proj/"model"],cwd=proj,env=env,capture_output=True,text=True,timeout=30)
  if test.returncode:raise AssertionError((package,test.stderr,test.stdout,model))
 return {"cases":len(cases),"host_api_check":"passed","sdk_runtime":"passed" if linked else "not-run",
         "generated_rust_model_runtime":"not-run" if linked else "passed","test_output":test.stdout.strip(),
         "sdk_manifest_sha256":hashlib.sha256((sdk/"Cargo.toml").read_bytes()).hexdigest(),
         "generated_source_sha256":hashlib.sha256(source.encode()).hexdigest()}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for role in ("baseline","backend","reference","oracle","java","cargo","horizon","sunrise","horizon_lock","sunrise_lock","target","rustc"):
  p.add_argument("--"+role.replace("_","-"),type=pathlib.Path,required=True)
 p.add_argument("--front",type=pathlib.Path)
 p.add_argument("--linked-sdk-runtime",action="store_true",help="Attempt full linked SDK tests instead of local recording model; can take several minutes")
 a=p.parse_args()
 rows=[];sdk_cases={"horizon":[],"sunrise":[]}
 with tempfile.TemporaryDirectory(prefix="hopper-owned-text-") as td:
  root=pathlib.Path(td);library=root/"library";library.mkdir()
  env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-Rust-fallback")
  for name,(code,imports,mode) in CASES.items():
   folder=root/name;folder.mkdir();src=EVENT_IMPORT+imports+" class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{"+code+"});}}"
   (folder/"Main.java").write_text(src)
   wire=json.dumps([{"path":"Main.java","text":src}]).encode()
   old=front(a.baseline,folder,library,env);stock_cli=front(a.reference,folder,library,env)
   stock=jsonrun([a.oracle,library],input=wire);blood=jsonrun([a.backend],input=wire);blood["classes"]=blood["classes"]["files"]
   projection={k:blood[k] for k in old}
   if a.front:assert front(a.front,folder,library,env)==projection,name
   diff=[k for k in FIELDS if stock[k]!=blood[k]]
   trace=None
   if mode in ("full","prefix"):
    assert not blood["complete"] and blood["converted"]>old["converted"],name
    java=java_trace(a.java,folder,root)
    if name=="rich-text-shared-mutation-refusal":
     # The actual old original emits a stale "a" after retaining append
     # as TODO. Execute this original snippet as a separate counterexample.
     stale=["(a|-|false|false|false|false|false)"]*2
     assert java!=stale
     for target,key in [("horizon","hooks"),("sunrise","sunrise")]:
      lines=stock[key].get("client_tick_post",stock["hooks"]["client_tick_post"])[0]["lines"]
      sdk_cases[target].append(("original-stale-counterexample",lines,stale))
    if mode=="prefix":
     assert blood["converted"]==3 and blood["statements"]==6 and len(java)==6
     trace=java[0:1]+java[3:4]
    else:
     assert blood["converted"]==blood["statements"],name
     trace=java
    for target,key in [("horizon","hooks"),("sunrise","sunrise")]:
     lines=blood[key].get("client_tick_post",blood["hooks"]["client_tick_post"])[0]["lines"]
     if mode=="prefix":
      assert len([l for l in lines if l.strip().startswith("// TODO")])==3
      lines=lines[:3]
     else:assert not any(l.strip().startswith("// TODO") for l in lines),name
     sdk_cases[target].append((name,lines,trace))
   else:
    assert projection==old,(name,old,projection)
   rows.append({"case":name,"mode":mode,"source_sha256":hashlib.sha256(wire).hexdigest(),
                "baseline":[old["converted"],old["statements"]],"blood":[blood["converted"],blood["statements"]],
                "rust":[stock["converted"],stock["statements"]],"core_differences":diff,"original_cli_exact":stock_cli==projection,
                "java_expected_rust_trace":trace})
  report={}
  for name,path,lock in [("horizon",a.horizon,a.horizon_lock),("sunrise",a.sunrise,a.sunrise_lock)]:
   report[name]=sdk_tests(a.cargo,path,name+"-mod-api",lock,a.target,root,sdk_cases[name],a.rustc,a.linked_sdk_runtime)
  hashes={}
  for name in ("baseline","backend","reference","oracle","front"):
   path=getattr(a,name)
   if path:
    with open(path,"rb") as f:hashes[name]=hashlib.file_digest(f,"sha256").hexdigest()
  print(json.dumps({"cases":len(rows),"full":sum(x["mode"]=="full" for x in rows),"partial_prefix":sum(x["mode"]=="prefix" for x in rows),
    "refused_unchanged":sum(x["mode"]=="refuse" for x in rows),"original_stale_counterexample_executed_each_target":True,"sdk":report,"default_cli_replays":len(rows) if a.front else 0,
    "binary_sha256":hashes,"rows":rows},indent=2))
if __name__=="__main__":main()
