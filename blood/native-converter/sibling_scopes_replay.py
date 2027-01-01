#!/usr/bin/env python3
"""Actual Java/Rust/Blood scoped-lifetime replay; no game or SDK claims."""
import argparse
import hashlib
import json
import os
import pathlib
import subprocess
import tempfile

PREFIX = ("import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;"
          " import net.minecraft.network.chat.Component; class Main {void init(){"
          "ClientTickEvents.END_CLIENT_TICK.register(client->{ ")
TAIL = " });}}"
EXAMPLES = {
    "long-to-string": ('{ long n = 7L; client.player.sendSystemMessage(Component.literal("n=" + n)); } { String n = "second"; client.player.sendSystemMessage(Component.literal(n)); }', True, True),
    "owned-string-read-again": ('{ String n="a"+1; client.player.sendSystemMessage(Component.literal(n)); client.player.sendSystemMessage(Component.literal(n)); } { long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); }', True, True),
    "long-to-int-prior-conversion": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { int n=4; client.player.sendSystemMessage(Component.literal("n="+n)); }', True, True),
    "long-mutation-and-wrap": ('{ long n=9223372036854775807L; n=n+1L; client.player.sendSystemMessage(Component.literal("n="+n)); } { long n=7L; n=n+1L; client.player.sendSystemMessage(Component.literal("n="+n)); }', True, False),
    "distinct-string-locals": ('{ String first="a"; client.player.sendSystemMessage(Component.literal(first)); } { String second="b"; client.player.sendSystemMessage(Component.literal(second)); }', True, True),
    "refuse-unresolved-initializer": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { String n=count(); client.player.sendSystemMessage(Component.literal(n)); }', False, False),
    "refuse-expired-binding": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { String m="x"+n; client.player.sendSystemMessage(Component.literal(m)); }', False, False),
    "refuse-rust-name-collision": ('{ long maxFPS=3L; client.player.sendSystemMessage(Component.literal("n="+maxFPS)); } { String max_f_p_s="x"; client.player.sendSystemMessage(Component.literal(max_f_p_s)); }', False, False),
    "refuse-captured-local": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { String n="x"; other.run(()->client.player.sendSystemMessage(Component.literal(n))); }', False, False),
    "refuse-same-scope-redeclaration": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { long n=4L; long n=5L; client.player.sendSystemMessage(Component.literal("n="+n)); }', False, False),
    "refuse-return": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { String n="x"; return; }', False, False),
    "refuse-nonsibling-tail": ('{ long n=3L; client.player.sendSystemMessage(Component.literal("n="+n)); } { String n="x"; client.player.sendSystemMessage(Component.literal(n)); } int m=2;', False, False),
}

EVENT = """package net.fabricmc.fabric.api.client.event.lifecycle.v1;
public final class ClientTickEvents {
    public static final Tick END_CLIENT_TICK = new Tick();
    public static final class Tick {private java.util.function.Consumer<Client> cb;
        public void register(java.util.function.Consumer<Client> f){cb=f;}
        public void fire(){cb.accept(new Client());}}
    public static final class Client {public final Player player = new Player();}
    public static final class Player {public void sendSystemMessage(net.minecraft.network.chat.Component c){System.out.println(c.text);}}
}"""
COMPONENT = """package net.minecraft.network.chat;
public final class Component {public final String text; private Component(String t){text=t;} public static Component literal(String t){return new Component(t);}}"""
JAVA_PROBE = """import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class ScopeProbe {public static void main(String[] a){new Main().init();ClientTickEvents.END_CLIENT_TICK.fire();ClientTickEvents.END_CLIENT_TICK.fire();}}"""
RUST_STUB = """struct Text(String);
impl Text {fn literal(t: impl Into<String>)->Self{Self(t.into())}}
struct Host;
impl Host {fn chat_line(&self, t:Text){println!("{}",t.0);}}
"""
FIELDS = ("hooks","sunrise","settings","variables","classes","converted","statements","key_defaults","kept")

def run(argv, **kw):
    return subprocess.run(argv, check=True, capture_output=True, timeout=90, **kw).stdout

def front(binary, inp, lib, env):
    return json.loads(run([binary,"convert",inp,"--library",lib,"--json"], env=env))

def trace_java(java, folder, root):
    event, component, probe = [root/x for x in ("ClientTickEvents.java","Component.java","ScopeProbe.java")]
    event.write_text(EVENT); component.write_text(COMPONENT); probe.write_text(JAVA_PROBE)
    build=root/("java-"+folder.name);build.mkdir()
    run([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",build,folder/"Main.java",event,component,probe])
    return run([java,"-cp",build,"ScopeProbe"])

def trace_rust(rustc, lines, root):
    src, binary = root/"tick.rs",root/"tick"
    src.write_text(RUST_STUB+"fn tick(){let host=Host;\n"+"\n".join(lines)+"\n} fn main(){tick();tick();}")
    run([rustc,"--edition=2024","-A","warnings",src,"-o",binary])
    return run([binary])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for role in ("baseline","backend","reference","oracle","rustc","java"):
        p.add_argument("--"+role,type=pathlib.Path,required=True)
    p.add_argument("--front",type=pathlib.Path)
    a=p.parse_args()
    rows=[]
    with tempfile.TemporaryDirectory(prefix="hopper-scopes-") as t:
        root=pathlib.Path(t);lib=root/"lib";lib.mkdir()
        env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-fallback")
        for name,(code,positive,expected_exact) in EXAMPLES.items():
            inp=root/name;inp.mkdir();java_src=PREFIX+code+TAIL
            (inp/"Main.java").write_text(java_src)
            request=json.dumps([{"path":"Main.java","text":java_src}]).encode()
            prev=front(a.baseline,inp,lib,env)
            stock_cli=front(a.reference,inp,lib,env)
            stock=json.loads(run([a.oracle,lib],input=request))
            native=json.loads(run([a.backend],input=request));native["classes"]=native["classes"]["files"]
            projection={k:native[k] for k in prev}
            if a.front: assert front(a.front,inp,lib,env)==projection,name
            diff=[k for k in FIELDS if native[k]!=stock[k]]
            trace=None
            if positive:
                assert native["converted"]==native["statements"]>prev["converted"],name
                assert not native["complete"] and len(native["hooks"]["client_tick_post"])==1,name
                if expected_exact: assert not diff and projection==stock_cli,(name,diff)
                else: assert diff==["hooks"],(name,diff)
                j=trace_java(a.java,inp,root);r=trace_rust(a.rustc,native["hooks"]["client_tick_post"][0]["lines"],root)
                assert r==j,(name,j,r)
                trace=j.decode().splitlines()
            else:
                assert projection==prev,(name,projection,prev)
            rows.append({"case":name,"positive":positive,"source_sha256":hashlib.sha256(request).hexdigest(),
                         "before":[prev["converted"],prev["statements"]],"blood":[native["converted"],native["statements"]],
                         "rust":[stock["converted"],stock["statements"]],"original_core_differences":diff,
                         "original_cli_exact":stock_cli==projection,"java_rust_trace":trace})
    hashes={}
    for role in ("baseline","backend","reference","oracle","front"):
        path=getattr(a,role)
        if path:
            with path.open("rb") as file:hashes[role]=hashlib.file_digest(file,"sha256").hexdigest()
    print(json.dumps({"cases":len(rows),"positive":sum(x["positive"] for x in rows),
                      "positive_exact":sum(x["positive"] and not x["original_core_differences"] for x in rows),
                      "negative_preserved":sum(not x["positive"] for x in rows),
                      "default_cli_replay":len(rows) if a.front else 0,"binaries_sha256":hashes,"rows":rows},indent=2))

if __name__=="__main__":main()
