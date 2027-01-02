#!/usr/bin/env python3
"""Exact normalized parser AST parity, not Java→Rust translation parity."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

FIXTURES = {
    "Empty": "",
    "Whitespace": "\r\n\t  ",
    "Fabric": """package example;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Demo implements ClientModInitializer {
  private int ticks;
  @Override public void onInitializeClient() {
    ClientTickEvents.END_CLIENT_TICK.register(this::tick);
  }
  private void tick(Minecraft client) { if (client.player != null) { ticks++; } }
}""",
    "NeoForge": """package demo;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.Mod;
@Mod(value="demo") public class Demo {
 @SubscribeEvent public static void tick(ClientTickEvent.Post ev) { update(ev); }
 public Demo(IEventBus bus) { bus.addListener(this::register); }
 private void register(RegisterKeyMappingsEvent event) { }
}""",
    "Mixin": """@Mixin(value = {Example.class, Other.class}, priority=900)
abstract class Mix {
    @Shadow @Final private int a;
    @Inject(method = {"tick()V", "render"}, at = @At(value = "HEAD"), cancellable = true)
    private void onTick(CallbackInfo ci) { if (this.a > 0) ci.cancel(); }
}""",
    "Unicode": 'package café.テスト; class Δemo { int 变量 = 3; String π = "😀雪"; /* é \u03bb */ int \U00010400 = 2; }\r\n',
    "Nul": 'class A { String s="a\x00b"; }\x00',
    "Comments": "/*head*/ class A /*between*/ { int a=1, /*inline*/ b=2; void f(/*x*/ int x, int y) { //hi\n x /*gap*/ += y; } }",
    "Generics": """package example;
import java.util.Map;
import java.util.List;
class Box<T extends Number & Comparable<T>> {
 Map<String, List<? super T[]>> values;
 <U extends T> U f(U a) throws Exception { return a; }
 void test(){ Map.<String,Integer>of("x", 3); }
}""",
    "Records": """package example;
record Point<T>(T x, T y) implements java.io.Serializable {
  Point { if (x == null) throw new IllegalArgumentException(); }
  T first(){return x;}
}
record Empty(){}""",
    "Sealed": """sealed interface Shape permits Circle, Rect {}
final class Circle implements Shape {}
non-sealed class Rect implements Shape {}""",
    "LambdasRefs": """class R {
 void f() {
   Runnable x = this::go;
   var y = String::valueOf;
   var z = R::new;
   list.stream().map((String t) -> t.length()).forEach(System.out::println);
   var q = (var a, var b) -> { return a+b; };
 }
 void go(){} }""",
    "Switch": """class Case {
 int x(Object a){return switch(a) {
 case String s when s.length()>0 -> s.length();
 case Integer i -> i;
 case null -> 0;
 default -> {yield -1;}
 };}
 void old(int s){switch(s){case 1:case 2: go(); break; default: return;}}
}""",
    "Flow": """class Loop { void f(java.util.List<String> ls){
 outer: for(int i=0,j=1;i<5 && j>0;i++,j--){
 for(String s:ls){if(s.isEmpty())continue outer; else break;}
 }
 while(true){break;}
 do {foo();} while (false);
 try(var r = open()){throw new Error();}catch(java.io.IOException|RuntimeException e){foo();}finally{bar();}
 synchronized(this){assert true : "test";}
 }}""",
    "Nested": """class Outer {
 interface Entry { default int f(){return 0;} }
 static class Inner { class More{} }
 enum X { A(1), B(2) { @Override int f(){return 3;} }; X(int i){} int f(){return 2;} }
 Object z=new Object(){public String toString(){return "z";}};
 void go(){ class Local{} }
}""",
    "Arrays": "class A { int[] x={1,2}; int y[][] = new int[2][3]; void f(int... n){int v=n[0]; x[0]++;} }",
    "Module": "open module demo.mod { requires static transitive base.mod; exports demo.api to a,b; opens demo.impl; uses demo.S; provides demo.S with demo.T; }",
    "TextBlock": 'class Text { String s = """\n text \\n\n unicode 雪\n """; char c = \'ß\'; }',
    "Trailing": "// head\n\n class A {} \n\t",
    "MalformedEmpty": "class",
    "MalformedTruncated": "class Broken { @Anno(x={1,2}) void m( { int x = ;",
    "MalformedDangling": "class A { void f(){ x.; if (true { f(,); } return; }",
    "MalformedMissing": "class A { int x = 1 void f() {}; }",
    "MalformedComment": "class A { /* unclosed comment",
    "MalformedText": 'class A { String s = "unterminated\n int x = 1; }',
    "IndependentA": "package p; class A { private B b; int f(){return b.g();} }",
    "IndependentB": "package p; class B { int g(){return 1;} }",
}

def fixture_set(upstream):
    files = [{"path":f"synthetic/{name}.java", "text":text} for name,text in FIXTURES.items()]
    if upstream:
        # Rust test raw strings that contain representative Java declarations.
        # Source material is read from the pinned Hopper checkout, not regenerated.
        for rel in ("core/src/convert/tests.rs","core/src/convert/classes/tests.rs"):
            p = upstream / rel
            for i,match in enumerate(re.finditer(r'r(#+)"([\s\S]*?)"\1', p.read_text())):
                s=match.group(2)
                if re.search(r"\b(class|interface|record|enum)\s+[A-Za-z_$]",s) and "{" in s:
                    files.append({"path":f"upstream/{p.parent.name}-raw-{i}.java", "text":s})
    return files

def run(exe, data, *, ok=True):
    result=subprocess.run([str(exe)],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=90)
    if ok and result.returncode:
        raise RuntimeError(f"{exe} exit {result.returncode}: {result.stderr.decode(errors='replace')}")
    return result

def wire(files):
    return json.dumps(files,ensure_ascii=False,separators=(",",":")).encode()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--blood",type=Path,required=True)
    p.add_argument("--rust",type=Path,required=True)
    p.add_argument("--upstream",type=Path)
    p.add_argument("--extra-java",type=Path,action="append",default=[],help="additional authored/licensed source tree")
    p.add_argument("--report",type=Path,required=True)
    args=p.parse_args()
    files=fixture_set(args.upstream)
    for i,d in enumerate(args.extra_java):
        for path in sorted(d.rglob("*.java")):
            files.append({"path":f"extra{i}/{path.relative_to(d).as_posix()}","text":path.read_bytes().decode("utf-8")})
    req=wire(files)
    b=run(args.blood,req)
    r=run(args.rust,req)
    blood=json.loads(b.stdout)
    rust=json.loads(r.stdout)
    assert len(blood["files"])==len(rust["files"])==len(files)
    mismatches=[]
    per_file=[]
    nodes=0
    recovering=0
    for f,rf in zip(blood["files"],rust["files"]):
        n=len(rf["nodes"]); nodes+=n
        recovering+=int(rf["nodes"][0]["has_error"])
        if f!=rf:
            details=[]
            for i,(a,z) in enumerate(zip(f["nodes"],rf["nodes"])):
                if a!=z:
                    details.append({"id":i, "differing":{k:[a[k],z[k]] for k in a if a[k]!=z[k]}})
                    if len(details)==3: break
            mismatches.append({"file":rf["path"],"blood_nodes":len(f["nodes"]),"rust_nodes":n,"first_differing_nodes":details})
        per_file.append({"path":rf["path"],"bytes":len(rf["text"].encode()),"nodes":n,"recovery":rf["nodes"][0]["has_error"],"exact":f==rf})
    repeat=run(args.blood,req)
    deterministic=(repeat.stdout==b.stdout)
    oversized=[{"path":"TooLarge.java","text":" "*(8388608+1)}]
    duplicate=[files[0],files[0]]
    deeply_nested=[{"path":"Deep.java","text":"class Deep { int f(){return "+"("*2100+"1"+")"*2100+";} }"}]
    guard={}
    for label,case in [("oversized",oversized),("duplicate",duplicate),("too_deep",deeply_nested)]:
        bad=run(args.blood,wire(case),ok=False)
        guard[label]={"exit":bad.returncode,"stderr":bad.stderr.decode(errors="replace").strip(),"stdout_bytes":len(bad.stdout)}
    report={"tree_sitter":"0.25.10","tree_sitter_java":"0.23.5",
            "fixtures":len(files),"nodes":nodes,"recovering_roots":recovering,
            "exact":len(files)-len(mismatches),"deterministic_stdout":deterministic,
            "input_sha256":hashlib.sha256(req).hexdigest(),
            "blood_sha256":hashlib.sha256(b.stdout).hexdigest(),
            "rust_sha256":hashlib.sha256(r.stdout).hexdigest(),
            "cursor_direct_field_distinctions":r.stderr.decode(errors="replace").splitlines(),
            "guards":guard,"mismatches":mismatches,"files":per_file}
    args.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k not in ("files","cursor_direct_field_distinctions")},ensure_ascii=False,indent=2))
    assert not mismatches, "AST parity differences"
    assert deterministic
    assert all(g["exit"]==1 and g["stdout_bytes"]==0 for g in guard.values())
if __name__=="__main__": main()
