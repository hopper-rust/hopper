#!/usr/bin/env python3
"""Direct original Own/Finder differential on actual native Java ASTs.

Matches declaration source coordinates, resolved call/reference targets, and
owned field references. Separately asserts deliberate lexical-scope/identity
improvements and conservative visibility refusals. No generated mod claim.
"""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for flag in ("semantic","parser","oracle","hopper","upstream"):p.add_argument("--"+flag,type=pathlib.Path,required=True)
a=p.parse_args()
semantic,parser,oracle,hopper,upstream=(getattr(a,n).resolve() for n in ("semantic","parser","oracle","hopper","upstream"))
def f(path,text):return {"path":path,"text":text}
TICK="import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; "
FIXTURES=[
 ("static_and_references",[
  f("demo/Main.java","package demo; import demo.util.Helper; class Main {private void pulse(){Helper.pulse();} void init(){Runnable a=this::pulse; Runnable b=Helper::pulse; Helper.pulse();}}"),
  f("demo/util/Helper.java","package demo.util; public final class Helper {public static void pulse(){}}")],[],[]),
 ("nested_owner_fields",[
  f("Outer.java","class Outer {int value=1; static int s=2; class Inner {int read(){return value+Outer.s;} private void ping(){Outer.helper();}} static void helper(){}}")],[],[]),
 ("ambiguous_same_arity",[
  f("Main.java","class Main {void f(int x){} void f(String x){} void run(){f(1); java.util.function.IntConsumer c=this::f;}}")],[],[]),
 ("inheritance_guard",[
  f("Base.java","class Base {void run(){} final void sure(){} static void st(){}}"),
  f("Sub.java","class Sub extends Base {void run(){}}"),
  f("Main.java","class Main {Base base;void init(){base.run();base.sure();Base.st();}}")],[],[]),
 ("anonymous_override",[
  f("Base.java","class Base {void go(){} final void safe(){}}"),
  f("Main.java","class Main {Base base;void init(){Base anonymous=new Base(){void go(){}};base.go();base.safe();}}")],[],[]),
 ("mixin_shadow",[
  f("Main.java","import org.spongepowered.asm.mixin.Mixin; import org.spongepowered.asm.mixin.Shadow; @Mixin(Target.class) class Main {@Shadow void q(){} private void call(){q();}}")],[],[]),
 ("upstream_own_callback",[
  f("demo/Main.java","package demo; "+TICK+"import demo.util.Helper; import net.minecraft.client.Minecraft; import net.minecraft.network.chat.Component; class Main {private void greet(Minecraft mc,String text){if(mc.player==null)return; mc.player.sendSystemMessage(Component.literal(text));} void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{greet(client,\"Hi\");Helper.more(client);});}}"),
  f("demo/util/Helper.java","package demo.util; import net.minecraft.client.Minecraft; import net.minecraft.network.chat.Component; public final class Helper {public static void more(Minecraft client){client.player.sendSystemMessage(Component.literal(\"More\"));}}")],[],[]),
 ("typed_local_receiver",[
  f("demo/Main.java","package demo; import demo.util.Helper; class Main{void run(int n){Helper h=new Helper();Helper.twice(n);h.read();}}"),
  f("demo/util/Helper.java","package demo.util; public final class Helper {public static int twice(int n){return n*2;}public int read(){return 7;}}")],["h.read()"],[]),
 ("lexical_shadow_scope",[
  f("Main.java","class Main{int x;void run(){{int x=1;x++;} x++;}}")],[],["x"]),
 ("explicit_import_does_not_fall_back",[
  f("demo/Main.java","package demo; import external.Helper; class Main{void run(){Helper.f();}}"),
  f("demo/Helper.java","package demo; class Helper {static void f(){}}")],["Helper.f()"],[]),
 ("private_receiver_refusal",[
  f("Main.java","class Main{void run(){Helper.f();}}"),
  f("Helper.java","class Helper{private static void f(){}}")],["Helper.f()"],[]),
 ("exact_new_receiver",[
  f("Base.java","class Base{void run(){}}"),
  f("Sub.java","class Sub extends Base{void run(){}}"),
  f("Main.java","class Main{void go(){new Base().run();}}")],["new Base().run()"],[]),
 ("records_and_components",[
  f("Point.java","record Point(int x,int y){int sum(){return x+y;}}"),
  f("Main.java","class Main{int f(){return new Point(1,2).x();}}")],[],["x","y"]),
 ("constructor_and_scope",[
  f("Main.java","class Main{void go(){for(int i=0;i<3;i++){int x=i;}for(int a:new int[]{1}){} try{}catch(RuntimeException ex){} java.util.function.Consumer<Integer> c=(Integer q)->{int x=q;};}}")],[],[]),
]
def run(cmd,payload=None,cwd=None):
 r=subprocess.run([str(x) for x in cmd],input=None if payload is None else json.dumps(payload,ensure_ascii=False),text=True,capture_output=True,timeout=60,cwd=cwd)
 if r.returncode:raise RuntimeError((cmd,r.returncode,r.stderr))
 return json.loads(r.stdout)
def coords(ast,r):
 n=ast["files"][r["file"]]["nodes"][r["node"]]
 return (r["file"],n["start"],n["end"])
def method_key(ast,g,method_id):
 if method_id is None:return None
 m=g["methods"][method_id];file,start,_=coords(ast,m["at"]);return (file,start)
def class_key(ast,g,id):
 return coords(ast,g["classes"][id]["at"])[:2]
def is_identifier_candidate(ast,key):
 file,start,end=key
 nodes=ast["files"][file]["nodes"]
 for n in nodes:
  if n["start"]==start and n["end"]==end and n["kind"] in ("identifier","field_access"):
   if n["kind"]=="field_access":return True
   if n["parent"] is None:return False
   par=nodes[n["parent"]]
   if par["kind"] in ("package_declaration","import_declaration","scoped_identifier","scoped_type_identifier","annotation","marker_annotation","method_reference"):return False
   return n["field"] not in ("name","field","type")
 return False
results={};total_calls=0;total_fields=0;matched_calls=0;matched_fields=0
for name,files,expected_calls,expected_fields in FIXTURES:
 ast=run([parser],files)
 graph=run([semantic],files)
 assert graph==run([semantic],ast),name+" parser-direct vs AST-protocol mismatch"
 exact=run([oracle],files)
 old_classes={(c["file"],c["start"],c["name"]) for c in exact["classes"]}
 new_classes={(*coords(ast,c["at"])[:2],c["name"]) for c in graph["classes"]}
 assert old_classes==new_classes,(name,old_classes,new_classes)
 old_methods={(c["file"],m["start"],m["name"]) for c in exact["classes"] for m in c["methods"]}
 new_methods={(*coords(ast,m["at"])[:2],m["name"]) for m in graph["methods"] if m["kind"]=="method_declaration"}
 assert old_methods==new_methods,(name,old_methods,new_methods)
 old_calls={(c["file"],c["start"],c["end"],c["kind"]):(None if c["target"] is None else (c["target"]["file"],c["target"]["start"]),c["text"]) for c in exact["calls"]}
 new_calls={(*coords(ast,c["at"]),c["kind"]):(method_key(ast,graph,c["method"]),c["text"],c["proof"],c["reason"]) for c in graph["calls"] if c["kind"]!="object_creation_expression"}
 assert old_calls.keys()==new_calls.keys(),(name,old_calls.keys()^new_calls.keys())
 call_diffs=[]
 for key,(old,text) in old_calls.items():
  new,_,proof,reason=new_calls[key]
  total_calls+=1
  if old==new:matched_calls+=1
  else:call_diffs.append({"text":text,"rust":old,"blood":new,"proof":proof,"reason":reason,"source":key})
 assert sorted(d["text"] for d in call_diffs)==sorted(expected_calls),(name,call_diffs)
 old_fields={(u["file"],u["start"],u["end"]):((u["class_file"],u["class_start"]),u["name"],u["text"]) for u in exact["fields"] if is_identifier_candidate(ast,(u["file"],u["start"],u["end"]))}
 new_fields={}
 for u in graph["field_uses"]:
  field=graph["fields"][u["field"]]
  key=coords(ast,u["at"])
  content=files[key[0]]["text"].encode("utf8")[key[1]:key[2]].decode("utf8")
  new_fields[key]=(class_key(ast,graph,field["owner"]),field["name"],content)
 field_diffs=[]
 for key in sorted(old_fields.keys()|new_fields.keys()):
  old=old_fields.get(key);new=new_fields.get(key)
  total_fields+=1
  if old==new:matched_fields+=1
  else:field_diffs.append({"text":(new or old)[2],"rust":old,"blood":new,"source":key})
 assert sorted(d["text"] for d in field_diffs)==sorted(expected_fields),(name,field_diffs)
 with tempfile.TemporaryDirectory(prefix="semantic-own-original-") as tmp:
  for item in files:
   path=pathlib.Path(tmp)/item["path"];path.parent.mkdir(parents=True,exist_ok=True);path.write_text(item["text"])
  production=run([hopper,"convert",tmp,"--json"],cwd=upstream)
 # Original production converter is also exercised; graph comparison itself uses original Own/Finder.
 results[name]={"classes":len(new_classes),"methods":len(new_methods),"calls":len(old_calls),"call_diffs":call_diffs,
   "field_refs":len(old_fields.keys()|new_fields.keys()),"field_diffs":field_diffs,
   "binding_count":len(graph["bindings"]),"original_production":{"converted":production["converted"],"statements":production["statements"],"class_modules":len(production["classes"])}}
print(json.dumps({"fixtures":results,"call_resolution":{"matched":matched_calls,"total":total_calls},"field_resolution":{"matched":matched_fields,"total":total_fields},
 "intentional_differences":"Typed local instance resolution, lexical scope refinement, exact constructed receiver, strict explicit import/private access, and record component metadata are asserted; not counted as original parity."},indent=2))
