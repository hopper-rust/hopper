#!/usr/bin/env python3
"""Actual JDK typed/else fixtures and primitive expression/dispatch Rust differential."""
import argparse,hashlib,json,pathlib,re,subprocess,tempfile,zipfile
p=argparse.ArgumentParser(description=__doc__)
for name in ("blood-bin","rust-bin","rustc","jdk","fixtures","output"):
    p.add_argument("--"+name,required=True)
args=p.parse_args()
def read(p):return pathlib.Path(p).read_bytes()
def sha(b):return hashlib.sha512(b).hexdigest()
def run_json(binary,req):return json.loads(subprocess.check_output([str(binary)],input=json.dumps(req).encode()))
def graph(files,game="26.3"):return run_json(args.blood_bin,{"mode":"emit","source_game":game,"files":files})
def fixture(name,game):
    d=pathlib.Path(args.fixtures)/name/game
    m=json.loads((d/"manifest.json").read_text())
    assert m["real_compile_classpath"] and m["runtime_recording_doubles_only"] and m["class_major"]==69 and m["game_compiled"]==game
    assert sha(read(d/"source.zip"))==m["source_sha512"] and sha(read(d/"original.jar"))==m["jar_sha512"]
    files=[]
    with zipfile.ZipFile(d/"source.zip") as z:
        for path,h in sorted(m["sources"].items()):
            b=read(d/path);member=[n for n in z.namelist() if n.endswith("/"+path)]
            assert sha(b)==h and len(member)==1 and b==z.read(member[0])
            files.append({"path":path,"text":b.decode()})
    with zipfile.ZipFile(d/"original.jar") as z:
        for path,h in m["classes"].items():
            b=z.read(path);assert sha(b)==h and int.from_bytes(b[6:8],"big")==69
    return files,m
prelude='''use std::sync::atomic::{AtomicI32, Ordering::Relaxed};
struct Text<'a>(&'a str);
impl<'a> Text<'a> { fn literal(s:&'a str)->Self {Self(s)} }
struct Host { present:bool }
impl Host {
    fn local_player(&self)->Option<()> {self.present.then_some(())}
    fn chat_line(&mut self,t:Text<'_>)->Result<(),()> {println!("message:{}",t.0); Ok(())}
}
'''
def rust_source(result,drive,raw=False):
    vars="\n".join(v[1] for v in result["variables"])
    methods=[]
    for hook,func in (("client_tick_pre","pre"),("client_tick_post","post")):
        lines=([line for block in result["hooks"].get(hook,[]) for line in block["lines"]]
               if raw else result["tick_dispatch"].get(hook,[]))
        methods.append("fn "+func+"(host:&mut Host){\n"+"\n".join("    "+l for l in lines)+"\n}")
    return prelude+vars+"\n"+"\n".join(methods)+"\nfn main(){let mut host=Host{present:true};\n"+drive+"\n}\n"
def rust_exec(d,name,source,release_wrap=False):
    src=d/(name+".rs");exe=d/name;src.write_text(source)
    command=[args.rustc,str(src),"-o",str(exe)]
    if release_wrap:command+=["-C","overflow-checks=off"]
    compile_result=subprocess.run(command,capture_output=True,text=True)
    if compile_result.returncode:raise RuntimeError(source+"\n"+compile_result.stderr)
    run=subprocess.run([str(exe)],capture_output=True,text=True)
    return {"returncode":run.returncode,"trace":run.stdout.splitlines(),"stderr":run.stderr,"source_sha512":sha(source.encode())}
def java_exec(d,case,source):
    f=d/(case+".java");f.write_text(source)
    jdk=pathlib.Path(args.jdk)
    subprocess.run([str(jdk/"javac"),"-d",str(d),str(f)],check=True,capture_output=True,text=True)
    return subprocess.check_output([str(jdk/"java"),"-cp",str(d),case]).decode().splitlines()
def trace_drive(manifest):
    # Only driver actions, not recorded outputs, are replayed.
    lo=manifest["comparison_low"];hi=manifest["comparison_high"];out=[];second=False
    state='println!("counter:{}",TICKS.load(Relaxed));'
    for event in manifest["trace"]:
        if event.startswith(("counter:","message:")):continue
        q=json.dumps(event);out.append(f'println!("{{}}",{q});')
        if event=="registrations:1":
            if second:out.append(state)
        elif event=="initial":out.append(state)
        elif event=="factory:second":second=True
        elif event.startswith("tick:"):
            present="false" if "absent" in event else "true"
            out.extend([f"host.present={present};post(&mut host);",state])
        elif event.startswith("instrumentation:"):
            value={"set-max":"i32::MAX","low-minus-one":str(lo-2),"low":str(lo-1),"high":str(hi-1),"high-plus-one":str(hi),"reset-zero":"0"}[event.split(":")[1]]
            out.extend([f"TICKS.store({value},Relaxed);",state])
        else:raise AssertionError(event)
    return "\n".join(out)
meta_keys=("variables","converted","statements","kept","keys","key_defaults","key_ids","sunrise")
official=[];generic=[]
imports="package demo; import net.fabricmc.api.ClientModInitializer; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component;"
def java_callback(body):
    return re.sub(r'say\(("(?:[^"\\]|\\.)*")\)',r'c.player.sendSystemMessage(Component.literal(\1))',body)
def fabric(fields,body):
    source=imports+' public final class Main implements ClientModInitializer {'+fields+' @Override public void onInitializeClient(){ClientTickEvents.END_CLIENT_TICK.register(c->{if(c.player==null)return;'+java_callback(body)+'});}}'
    return [{"path":"src/main/java/demo/Main.java","text":source}]
with tempfile.TemporaryDirectory(prefix="hopper-typed-ops-") as tmp:
    d=pathlib.Path(tmp)
    for name in ("typed","typed-multi"):
        for game in ("26.3","26.4.1"):
            fs,m=fixture(name,game);g=graph(fs,game);old=run_json(args.rust_bin,fs)
            assert g["emitted"]==1 and g["recognized"]==1 and not g["gaps"] and not g["complete"]
            assert all(g[k]==old[k] for k in meta_keys),(name,game,g,old)
            assert len(g["typed_callbacks"])==1 and len(g["state_variables"])==1
            t=g["typed_callbacks"][0];locals=t["locals"]
            assert [(v["name"],v["ty"]) for v in locals]==[("next","i32"),("reached","bool")]
            assert locals[0]["binding_id"]!=locals[1]["binding_id"] and locals[0]["declaration"]!=locals[1]["declaration"]
            assert [t["statements"][i]["op"] for i in t["roots"]]==["if","local_decl","local_decl","if"]
            assert g["statements"]==m["sends_per_threshold"]+7
            primary=rust_exec(d,name+"-graph-"+game.replace(".","_"),rust_source(g,trace_drive(m)))
            original_release=rust_exec(d,name+"-old-release-"+game.replace(".","_"),rust_source(old,trace_drive(m),True),True)
            original_debug=rust_exec(d,name+"-old-debug-"+game.replace(".","_"),rust_source(old,trace_drive(m),True))
            assert primary["returncode"]==0 and primary["trace"]==m["trace"]
            assert original_release["returncode"]==0 and original_release["trace"]==m["trace"]
            assert original_debug["returncode"]!=0 and "overflow" in original_debug["stderr"],original_debug
            official.append({"name":name,"game":game,"manifest":m,"files":fs,"graph":g,"upstream":{k:old[k] for k in (*meta_keys,"hooks")},"graph_debug_execution":primary,"upstream_wrapping_release_execution":original_release,"upstream_debug_execution":original_debug})
    # These independent JDK primitive programs are not certified Fabric mods.
    # The operation source is the same Java text, replacing only the host
    # null guard and literal chat receiver with a pure recording method.
    cases=[
     ("Effects", "private static int ticks=1,aux=2;",
      'int x=1,y=x++; boolean off=false&&++x==99; boolean on=true||++y==99; int z=on?x++:++y; '
      'int v=2; int w=(v+=v++); boolean flag=false; boolean assigned=(flag|=true); '
      'ticks+=(ticks=9); aux+=(aux+=aux++); if(off||(on&&assigned&&w==4)){say("Chosen");}else{say("Else");} '
      'ticks=(ticks+z+w)^y; aux=aux+(z++ + ++x)+(flag?1:0);'),
     ("Radix", "private static int ticks=0,aux=0;",
      'int x=0x80000000,y=0xffff_ffff; int q=x/-1,r=x%-1; int mix=(x>>>33)|(y<<32); '
      'int shift=x>>34; boolean good=(q==x&&r==0)&((mix^~mix)==-1); '
      'ticks=good?mix:0; ticks>>>=1; aux=shift+(y>>>-1); if(good){say("Radix");}else{say("Unexpected");}'),
     ("Assignment", "private static int ticks=3,aux=1;",
      'int old=ticks++; int pref=++ticks; int saved=(ticks+=ticks++); '
      'boolean gate=false; boolean x=gate&&(aux++>0); boolean y=true||(aux++>0); '
      'boolean eager=x|(gate=true); aux+=eager?old:pref; ticks=saved^aux; '
      'if(gate&&y){say("Assign");}else{say("Unexpected");}')
    ]
    for name,fields,body in cases:
        fs=fabric(fields,body);g=graph(fs);old=run_json(args.rust_bin,fs)
        assert g["emitted"]==1 and not g["gaps"] and len(g["state_variables"])==2,(name,g)
        pure='public final class '+name+'{'+fields+' static void say(String s){System.out.println("message:"+s);} static void tick(boolean present){if(!present)return;'+body+'} public static void main(String[]a){for(boolean present:new boolean[]{false,true,true,false,true}){tick(present);System.out.println("state:"+ticks+":"+aux);}}}'
        j=java_exec(d,name,pure)
        drive='for present in [false,true,true,false,true]{host.present=present;post(&mut host);println!("state:{}:{}",TICKS.load(Relaxed),AUX.load(Relaxed));}'
        rr=rust_exec(d,name+"-rust",rust_source(g,drive))
        assert rr["returncode"]==0 and rr["trace"]==j,(name,rr,j)
        generic.append({"case":name,"java_source":pure,"fabric_source":fs,"graph":g,"upstream":{k:old[k] for k in (*meta_keys,"hooks")},"jdk_trace":j,"graph_debug_execution":rr})
    # Multiple direct registrations: first END callback returns when absent.
    # The second END callback must still run, even when the first returned.
    fields="private static int ticks=0,aux=0;"
    start='if(c.player==null)return;ticks++;c.player.sendSystemMessage(Component.literal("Start"));'
    end1='if(c.player==null)return;int next=ticks+1;ticks=next;'
    end2='aux+=2;if(c.player!=null){c.player.sendSystemMessage(Component.literal("End"));}'
    fs=[{"path":"src/main/java/demo/Main.java","text":imports+' public final class Main implements ClientModInitializer {'+fields+' @Override public void onInitializeClient(){ClientTickEvents.START_CLIENT_TICK.register(c->{'+start+'});ClientTickEvents.END_CLIENT_TICK.register(c->{'+end1+'});ClientTickEvents.END_CLIENT_TICK.register(c->{'+end2+'});}}'}]
    g=graph(fs);old=run_json(args.rust_bin,fs)
    assert g["emitted"]==3 and len(g["typed_callbacks"])==3 and len(g["hooks"]["client_tick_post"])==2 and len(g["state_variables"])==2
    assert g["tick_dispatch"]["client_tick_post"][0].startswith("'listener0:")
    pure='''public final class Multiple {private static int ticks=0,aux=0;
      static void say(String s){System.out.println("message:"+s);}
      static void pre(boolean present){if(!present)return;ticks++;say("Start");}
      static void post1(boolean present){if(!present)return;int next=ticks+1;ticks=next;}
      static void post2(boolean present){aux+=2;if(present)say("End");}
      public static void main(String[]a){for(boolean present:new boolean[]{false,true,true,false,true}){pre(present);post1(present);post2(present);System.out.println("state:"+ticks+":"+aux);}}}
    '''
    j=java_exec(d,"Multiple",pure)
    drive='for present in [false,true,true,false,true]{host.present=present;pre(&mut host);post(&mut host);println!("state:{}:{}",TICKS.load(Relaxed),AUX.load(Relaxed));}'
    rr=rust_exec(d,"Multiple-rust",rust_source(g,drive))
    assert rr["returncode"]==0 and rr["trace"]==j,(rr,j)
    generic.append({"case":"Multiple","java_source":pure,"fabric_source":fs,"graph":g,"upstream":{k:old[k] for k in (*meta_keys,"hooks")},"jdk_trace":j,"graph_debug_execution":rr})
report={"official_fixtures":len(official),"official_graph_debug_trace_matches":len(official),"official_upstream_release_wrap_trace_matches":len(official),"official_upstream_debug_overflow_observed":len(official),"generic_jdk_graph_debug_trace_matches":len(generic),"blood_bin_sha512":sha(read(args.blood_bin)),"upstream_bin_sha512":sha(read(args.rust_bin)),"official":official,"generic":generic}
pathlib.Path(args.output).write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:v for k,v in report.items() if isinstance(v,int)}))
