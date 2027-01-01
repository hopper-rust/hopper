#!/usr/bin/env python3
"""Actual original retained int/long/boolean source, JVM state and Rust parity."""
import argparse
import ast
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import tempfile
import bounded_collection_replay as common

HERE=pathlib.Path(__file__).resolve().parent
CAPTURES={
    "original-mixed-width-capture":("retained-numeric-original.json","7d2b21afb6455b8cb5d6fb042cd0c341816e4e41da09f218f9cc3d9a852588f8",215),
    "original-constant-wrap-capture":("retained-numeric-overflow-original.json","0ec9809f68732ee246db2979998519743fd1198f3329ab91eb36909af43d5a8a",176),
}

def source(members,code):
    return [{"path":"demo/Main.java","text":"package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component; public class Main {"+members+" public void onInitializeClient(){ClientTickEvents.END_CLIENT_TICK.register(client->{"+code+"});}}"}]

def field(java,kind):return (java,java.upper(),kind)
I=field('ticks','int');L=field('last','long');B=field('enabled','boolean')
IL=[I,L];ILB=[I,L,B]
SEEDS=[(0,0),(2147483647,3000000000),(-2147483648,-9223372036854775808)]
SEEDS_WIDE=[(2147483647,9223372036854775807),(-2147483648,-9223372036854775808),(7,3000000000)]
SEEDS_BOOL=[(1,True),(0,False),(-1,True)]
SEEDS_MIX=[(2,3000000000,True),(-5,-9223372036854775808,False),(2147483647,9223372036854775807,True)]
# Positive variations use valid Java and actual state reads/writes, not a
# separately hand-written substitute for the generated hook implementation.
POSITIVE={
    "mixed-local-overflow": (source('static int ticks=2147483647;static long last=9223372036854775807L;','int local=ticks;long wide=last;local+=wide;wide+=local;ticks=local+1;last=wide+1L;ticks*=last;ticks^=wide;last*=ticks;client.player.sendSystemMessage(Component.literal(""+ticks+"/"+last));'),IL,SEEDS_WIDE),
    "eager-boolean-compounds": (source('static boolean enabled=true;static int ticks=1;','boolean flag=enabled;flag^=true;enabled=flag&&ticks>0;if(enabled)ticks+=2;enabled|=flag;flag&=enabled;enabled^=flag;client.player.sendSystemMessage(Component.literal(""+enabled+"/"+ticks));'),[I,B],SEEDS_BOOL),
    "local-ternary-explicit-narrowing": (source('static int ticks=2;static long last=3000000000L;static boolean enabled=true;','long seen=ticks;int n=ticks;n|=last;seen-=n;enabled=!enabled;last=enabled?seen:5L;ticks=(int)last;client.player.sendSystemMessage(Component.literal(""+ticks+"/"+last));'),ILB,SEEDS_MIX),
    "mutable-widened-local-observed-after-write": (source('static int ticks;static long last;','ticks++;long seen=ticks;seen+=last;seen*=3L;last=seen;if(seen>ticks)ticks=(int)seen;client.player.sendSystemMessage(Component.literal(""+seen));'),IL,SEEDS),
    "mixed-retained-arithmetic-and-bitwise": (source('static int ticks;static long last;','long seen=last;int n=ticks;n-=seen;last=ticks+seen;ticks+=last;last|=n;ticks&=seen;last^=ticks;ticks=n;client.player.sendSystemMessage(Component.literal(""+ticks+"/"+last));'),IL,SEEDS_WIDE),
    "retained-boolean-snapshot-order": (source('static int ticks;static long last;static boolean enabled;','long seen=ticks;boolean flag=last>seen;enabled=flag;last=seen;flag=!flag;enabled&=flag;ticks++;client.player.sendSystemMessage(Component.literal(""+flag+"/"+enabled));'),ILB,SEEDS_MIX),
}
GUARDS={
    "capture-owner":source('static int ticks;static long last;','long seen=ticks;other.run(()->{last=seen;});ticks++;'),
    "unknown-local-value":source('static int ticks;static long last;','long seen=ticks;int bad=unknown();last=seen+bad;ticks++;'),
    "unknown-call-rhs":source('static int ticks;static long last;','long seen=ticks;last=unknown(seen);ticks++;'),
    "illegal-implicit-narrowing":source('static int ticks;static long last;','long seen=last;ticks=seen;last++;'),
    "postfix-rhs-effect":source('static int ticks;static long last;','long seen=ticks;last=seen++;ticks++;'),
    "state-postfix-in-declaration":source('static int ticks;static long last;','int seen=ticks++;last=seen;'),
    "unknown-repeat":source('static int ticks;static long last;','long seen=ticks;while(unknown()){last=seen;seen++;}ticks++;'),
    "repeated-mutable-scope":source('static int ticks;static long last;','long seen=ticks;for(int i=0;i<3;i++){last=seen;seen++;}ticks++;'),
    "unknown-division":source('static int ticks;static long last;','long seen=ticks;last=seen/unknown();ticks++;'),
    "unsupported-mixed-divide-compound":source('static int ticks;static long last;','int seen=ticks;long wide=last;seen/=wide;ticks=seen;last++;'),
    "other-method-owner":source('static int ticks;static long last;static void reset(){ticks=1;}','long seen=ticks;last=seen;ticks++;'),
    "public-mutable-owner":source('public static int ticks;static long last;','long seen=ticks;last=seen;ticks++;'),
    "reflection-owner":source('static int ticks;static long last;Object type=Main.class;','long seen=ticks;last=seen;ticks++;'),
    "unknown-bool-rhs":source('static boolean enabled;static int ticks;','boolean seen=enabled;enabled=unknown(seen);ticks++;'),
    "escaped-retained-use":source('static int ticks;static long last;','long seen=ticks;last=seen;consume(last);ticks++;'),
}

def prior_fixtures():
    # Reuse the actual previous regression definitions, without running the
    # CLI argument parsing or historical replay loops in those scripts.
    out={}
    for filename,defs,assigns,prefix in [("state_differential.py",{"source"},{"fixtures"},"prior-state-"),("own_differential.py",{"f","main","two"},{"state","fixtures"},"prior-own-")]:
        tree=ast.parse((HERE/filename).read_text());nodes=[]
        for node in tree.body:
            if isinstance(node,ast.FunctionDef) and node.name in defs:nodes.append(node)
            if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in assigns for t in node.targets):nodes.append(node)
        env={};exec(compile(ast.Module(body=nodes,type_ignores=[]),filename,"exec"),env)
        for name,files in env['fixtures'].items():
            out[prefix+name]=[{"path":"Main.java","text":files}] if isinstance(files,str) else files
    return out

EVENT="""package net.fabricmc.fabric.api.client.event.lifecycle.v1;
public final class ClientTickEvents{
 public static final Tick END_CLIENT_TICK=new Tick();
 public static final class Tick{private java.util.function.Consumer<Client> cb;public void register(java.util.function.Consumer<Client> c){cb=c;}public void fire(){cb.accept(new Client());}}
 public static final class Client{public final Player player=new Player();}
 public static final class Player{public void sendSystemMessage(net.minecraft.network.chat.Component c){System.out.println("C:"+c.text);}}
}"""
MODEL=common.RUST_PREFIX+'''struct Text(String);
impl Text{fn literal(s:impl Into<String>)->Self{Self(s.into())}}
#[derive(Default)] struct Probe{trace:Vec<String>}
impl Probe{fn chat_line(&mut self,t:Text)->Result<(),()>{self.trace.push(format!("C:{}",t.0));Ok(())}}
'''
ATOMIC='use std::sync::atomic::{AtomicI32,AtomicI64,AtomicBool,Ordering::Relaxed};\n'

def jvalue(n,k):return ('true' if n else 'false') if k=='boolean' else str(n)+('L' if k=='long' else '')
def rvalue(n,k):return ('true' if n else 'false') if k=='boolean' else str(n)+('i64' if k=='long' else 'i32')

def java_trace(java,folder,root,fields,seeds):
    stubs=root/"stubs";stubs.mkdir(exist_ok=True)
    blocks=[]
    for seed in seeds:
        init=''.join('Main.'+f[0]+'='+jvalue(v,f[2])+';' for f,v in zip(fields,seed))
        state='+"/"+'.join('Main.'+f[0] for f in fields)
        blocks.append(init+'for(int i=0;i<3;i++){ClientTickEvents.END_CLIENT_TICK.fire();System.out.println("S:"+'+state+');}')
    probe='package demo;import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Probe{public static void main(String[] a){new Main().onInitializeClient();'+''.join(blocks)+'}}'
    for name,data in [("ClientTickEvents.java",EVENT),("Component.java",common.COMPONENT),("Probe.java",probe)]:(stubs/name).write_text(data)
    dest=root/("jvm-"+folder.name);dest.mkdir()
    common.run([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",dest,folder/"demo/Main.java",*sorted(stubs.glob("*.java"))])
    return common.run([java,"-cp",dest,"demo.Probe"]).decode().splitlines()

def sdk_checks(a,target,sdk,lock,root,cases):
    package=target+"-mod-api";proj=root/("sdk-"+target);proj.mkdir();(proj/"src").mkdir()
    (proj/"Cargo.toml").write_text('[package]\nname="hopper-retained-primitive-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
    shutil.copyfile(lock,proj/"Cargo.lock")
    host_parts=[common.RUST_PREFIX];model_parts=[MODEL]
    for i,(lines,decls,trace,fields,seeds) in enumerate(cases):
        code="\n".join(lines);vars_code="\n".join(v[1] for v in decls)
        host_parts.append(f"mod case_{i}{{\n{ATOMIC}use mod_api::Text;\n{vars_code}\nfn hook(host:&mut dyn mod_api::ClientHost){{\n{code}\n}}\n}}")
        state=','.join(f[1]+'.load(Relaxed)' for f in fields);formats='/'.join('{}' for _ in fields)
        blocks=[]
        for seed in seeds:
            init=''.join(f[1]+'.store('+rvalue(v,f[2])+',Relaxed);' for f,v in zip(fields,seed))
            blocks.append(init+f'for _ in 0..3{{hook(&mut p);p.trace.push(format!("S:{formats}",{state}));}}')
        expected=f"vec!{json.dumps(trace,ensure_ascii=False)}"
        model_parts.append(f'mod case_{i}{{use super::*;\n{ATOMIC}\n{vars_code}\nfn hook(host:&mut Probe){{\n{code}\n}}\n#[test] fn run(){{let mut p=Probe::default();{"".join(blocks)}assert_eq!(p.trace,{expected});}}\n}}')
    host_src="\n".join(host_parts);(proj/"src/lib.rs").write_text(host_src)
    env=dict(os.environ);env["CARGO_TARGET_DIR"]=str(a.target.resolve())
    check=subprocess.run([a.cargo,"check","--offline","--tests"],cwd=proj,env=env,capture_output=True,text=True,timeout=180)
    if check.returncode:raise AssertionError((target,check.stderr[-10000:],host_src))
    model="\n".join(model_parts);(proj/"model.rs").write_text(model)
    try:common.run([a.rustc,"--test","--edition=2024",proj/"model.rs","-o",proj/"model"])
    except subprocess.CalledProcessError as e:raise AssertionError((e.stderr.decode(),model)) from e
    runtime=common.run([proj/"model"]).decode().strip()
    # The same exact emitted fragments must be correct with optimization and
    # overflow checking disabled too; debug execution above retains checks.
    common.run([a.rustc,"--test","--edition=2024","-O",proj/"model.rs","-o",proj/"model-opt"])
    optimized=common.run([proj/"model-opt"]).decode().strip()
    return {"cases":len(cases),"actual_sdk_host_typecheck":"passed","recording_rust_runtime":"passed","optimized_rust_runtime":"passed","sdk_linked_runtime":"not-run","test_output":runtime,"optimized_test_output":optimized,
            "sdk_manifest_sha256":hashlib.sha256((sdk/"Cargo.toml").read_bytes()).hexdigest(),"host_source_sha256":hashlib.sha256(host_src.encode()).hexdigest()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for role in ("baseline","baseline_backend","backend","reference","oracle","java","cargo","rustc","horizon","sunrise","horizon_lock","sunrise_lock","target"):
        p.add_argument("--"+role.replace("_","-"),type=pathlib.Path,required=True)
    p.add_argument("--front",type=pathlib.Path);a=p.parse_args()
    original_file=HERE.parents[1]/"core/src/convert/tests.rs";original_text=original_file.read_text();assert 'fn an_int_beside_a_long_is_made_one()' in original_text and 'fn a_constant_past_an_int_is_worked_out()' in original_text
    positive=dict(POSITIVE);captures={}
    for name,(filename,expected,index) in CAPTURES.items():
        files=json.loads((HERE/filename).read_text());sha=hashlib.sha256(json.dumps(files).encode()).hexdigest();assert sha==expected
        captures[name]={"normalized_request_sha256":sha,"source_capture_zero_based_row":index,"fixture_file":filename,"original_test":"an_int_beside_a_long_is_made_one" if index==215 else "a_constant_past_an_int_is_worked_out"}
        positive[name]=(files,IL,SEEDS) if index==215 else (files,[field('got','int'),field('big','long')],[(0,0),(2147483647,9223372036854775807),(-2147483648,-9223372036854775808)])
    rows=[];cases={"horizon":[],"sunrise":[]}
    with tempfile.TemporaryDirectory(prefix="hopper-retained-primitive-") as td:
        root=pathlib.Path(td);lib=root/"library";lib.mkdir();env=dict(os.environ);env.pop("HOPPER_BLOOD_NATIVE_CONVERT",None);env["HOPPER_RUST_BIN"]=str(root/"no-fallback")
        fixtures={name:(files,"positive",fields,seeds) for name,(files,fields,seeds) in positive.items()}
        fixtures.update({name:(files,"refuse",[],[]) for name,files in GUARDS.items()})
        fixtures.update({name:(files,"prior",[],[]) for name,files in prior_fixtures().items()})
        for name,(files,mode,fields,seeds) in fixtures.items():
            folder=root/name;folder.mkdir()
            for src in files:
                path=folder/src['path'];path.parent.mkdir(parents=True,exist_ok=True);path.write_text(src['text'])
            req=json.dumps(files).encode();old=common.front(a.baseline,folder,lib,env);stock_cli=common.front(a.reference,folder,lib,env)
            old_core=common.js([a.baseline_backend],input=req);old_core['classes']=old_core['classes']['files']
            stock=common.js([a.oracle,lib],input=req);blood=common.js([a.backend],input=req);blood['classes']=blood['classes']['files']
            projection={k:blood[k] for k in old};exact=projection==old;core_exact=all(old_core[k]==blood[k] for k in common.FIELDS)
            if a.front:assert common.front(a.front,folder,lib,env)==projection,(name,projection)
            trace=None
            if mode=="positive":
                assert not blood["complete"] and blood["converted"]==blood["statements"]>old["converted"],(name,blood)
                assert sorted(v[0] for v in blood["variables"])==sorted(f[1] for f in fields),(name,blood['variables'])
                if name in captures:assert all(stock[k]==blood[k] for k in common.FIELDS),(name,stock,blood)
                trace=java_trace(a.java,folder,root,fields,seeds)
                for target,key in [("horizon","hooks"),("sunrise","sunrise")]:
                    lines=blood[key].get("client_tick_post",blood["hooks"]["client_tick_post"])[0]["lines"]
                    assert not any(l.strip().startswith("// TODO") for l in lines),name
                    cases[target].append((lines,blood["variables"],trace,fields,seeds))
            elif not exact or not core_exact:
                assert projection['converted']==old['converted']==0 and not blood['variables'] and not old_core['variables'],(name,projection,old,blood['variables'],old_core['variables'])
                assert all(line.strip().startswith("// TODO") for result in (projection,old) for blocks in result['hooks'].values() for block in blocks for line in block['lines']),(name,projection,old)
                assert all(projection[k]==old[k] for k in old if k not in ('hooks','statements')),(name,projection,old)
                assert all(old_core[k]==blood[k] for k in common.FIELDS if k not in ('hooks','sunrise','statements')),(name,old_core,blood)
            rows.append({"case":name,"mode":mode,"baseline_exact":exact,"baseline_core_exact":core_exact,"source_sha256":hashlib.sha256(req).hexdigest(),"baseline":[old["converted"],old["statements"]],"blood":[blood["converted"],blood["statements"]],"rust":[stock["converted"],stock["statements"]],"original_core_differences":[k for k in common.FIELDS if stock[k]!=blood[k]],"original_cli_exact":stock_cli==projection,"java_rust_expected_trace":trace})
        sdk={target:sdk_checks(a,target,path,lock,root,cases[target]) for target,path,lock in [("horizon",a.horizon,a.horizon_lock),("sunrise",a.sunrise,a.sunrise_lock)]}
        hashes={}
        for role in ("baseline","baseline_backend","backend","reference","oracle","front"):
            path=getattr(a,role)
            if path:
                with path.open("rb") as f:hashes[role]=hashlib.file_digest(f,"sha256").hexdigest()
        print(json.dumps({"cases":len(rows),"positive":sum(r['mode']=='positive' for r in rows),"original_exact":sum(r['case'] in captures and not r['original_core_differences'] for r in rows),"prior_unchanged":sum(r['mode']=='prior' and r['baseline_exact'] and r['baseline_core_exact'] for r in rows),"refusal_guards":sum(r['mode']=='refuse' for r in rows),"inert_regrouped":sum(r['mode']!='positive' and not(r['baseline_exact'] and r['baseline_core_exact']) for r in rows),"default_cli_replays":len(rows) if a.front else 0,"captures":captures,"original_source_sha256":hashlib.sha256(original_file.read_bytes()).hexdigest(),"sdk":sdk,"binary_sha256":hashes,"rows":rows},indent=2))
if __name__=='__main__':main()
