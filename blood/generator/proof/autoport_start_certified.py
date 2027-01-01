#!/usr/bin/env python3
"""Actual JDK25 official-classpath source/JVM and phase-specific START proof.
The recording runtime has separate pre/post events and changes player presence
between them. Exact emitted Rust is exercised at its emitted hook phase.
"""
import argparse,hashlib,json,os,pathlib,subprocess,sys,zipfile
from autoport_stride_certified import PINS,ROOT,CLASS,SOURCE_PATH,MIT,archive,read_zip,sh,run,ok,replace_method
from autoport_ordered_certified import javac,verified_cp,write_sources,modern_stubs,stock
from autoport_certified import replace_once
URL='https://modrinth.com/mod/autoport-start';REPO='https://github.com/example/autoport-start';LABEL='strict_fabric_start_guarded_literal_chat_v1';END_LABEL='strict_fabric_guarded_literal_chat_v1'
CASES={'start-one':(True,['early chat']),'start-multi':(True,['first early','second early','']),'start-max':(True,[f'early {i}' for i in range(15)]+['x'*256]),'legacy-end-one':(False,['early chat']),'legacy-end-multi':(False,['first early','second early',''])}
EVENTS='''package net.fabricmc.fabric.api.client.event.lifecycle.v1;
import net.fabricmc.fabric.api.event.Event;
import net.minecraft.client.Minecraft;
import java.util.*;
import java.util.function.Consumer;
public final class ClientTickEvents {
    public interface StartTick { void onStartTick(Minecraft client); }
    public interface EndTick { void onEndTick(Minecraft client); }
    private static final class Recorded<T> extends Event<T> {
        final List<T> callbacks=new ArrayList<>();
        public void register(T callback){callbacks.add(callback);}
        void fire(Consumer<T> invoke){for(T c:callbacks)invoke.accept(c);}
    }
    private static final Recorded<StartTick> start=new Recorded<>();
    private static final Recorded<EndTick> end=new Recorded<>();
    public static final Event<StartTick> START_CLIENT_TICK=start;
    public static final Event<EndTick> END_CLIENT_TICK=end;
    public static void fireStart(Minecraft client){start.fire(c->c.onStartTick(client));}
    public static void fireEnd(Minecraft client){end.fire(c->c.onEndTick(client));}
    public static int startCount(){return start.callbacks.size();}
    public static int endCount(){return end.callbacks.size();}
}
'''
RUNNER='''package probe;
import demo.Main;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public final class Runner {
  public static void main(String[] args){
    new Main().onInitializeClient();
    System.out.println("registrations:"+ClientTickEvents.startCount()+","+ClientTickEvents.endCount());
    Minecraft c=new Minecraft();
    for(int i=0;i<8;i++){
      c.player=(i%3==0)?null:new LocalPlayer();
      System.out.println("pre:"+i);ClientTickEvents.fireStart(c);
      System.out.println("body:"+i);
      c.player=(i%2==0)?new LocalPlayer():null;
      System.out.println("post:"+i);ClientTickEvents.fireEnd(c);
      System.out.println("done:"+i);
    }
  }
}
'''

def source(start,messages):
    event='START_CLIENT_TICK' if start else 'END_CLIENT_TICK'
    return '''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        ClientTickEvents.'''+event+'''.register(client -> {
            if (client.player == null) return;
'''+''.join(f'            client.player.sendSystemMessage(Component.literal("{m}"));\n' for m in messages)+'''        });
    }
}
'''

def fixture(a,target,case):
    start,messages=CASES[case];game=PINS[target][0];d=a.work/(case+'-'+target+'-inputs');d.mkdir();text=source(start,messages);java=a.jdk/'bin/java';files=write_sources(d,{SOURCE_PATH:text});classes=d/'official-classes';classes.mkdir();cp=verified_cp(a.api_root,game)
    warnings=javac(java,files,classes,cp);assert [p.relative_to(classes).as_posix() for p in classes.rglob('*.class')]==[CLASS];cb=(classes/CLASS).read_bytes();assert int.from_bytes(cb[6:8],'big')==69
    meta=json.dumps({'schemaVersion':1,'id':'autoport_start','version':'1.0.0','name':'Synthetic phase-specific chat fixture','description':'Authored JDK25 fixture compiled against exact official API classpath; recording runtime doubles only.','authors':['Hopper QA'],'environment':'client','license':'MIT','entrypoints':{'client':['demo.Main']},'depends':{'fabricloader':'>=0.20.1','minecraft':'>=26.3','fabric-api':'*'}},separators=(',',':')).encode();jar=d/'original.jar';src=d/'source.zip'
    archive(jar,{'fabric.mod.json':meta,'LICENSE':MIT.encode(),CLASS:cb,'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'});archive(src,{ROOT+'/LICENSE':MIT.encode(),ROOT+'/'+SOURCE_PATH:text.encode(),ROOT+'/src/main/resources/fabric.mod.json':meta})
    stub_dir=d/'recording-classes';stub_dir.mkdir();stubs=modern_stubs()|{'src/probe/Runner.java':RUNNER,'src/net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java':EVENTS};stub_files=write_sources(d/'recording-inputs',stubs);sw=javac(java,stub_files,stub_dir,[jar]);assert not (stub_dir/'demo').exists()
    trace=ok([java,'-cp',os.pathsep.join(map(str,[jar,stub_dir])),'probe.Runner']).stdout.splitlines();assert trace[0]==('registrations:1,0' if start else 'registrations:0,1');assert (classes/CLASS).read_bytes()==read_zip(jar)[CLASS]==cb
    m={'target':target,'game':game,'fixture':case,'start':start,'message_count':len(messages),'official_classpath':[(p.name,sh(p,256)) for p in cp],'class_sha512':hashlib.sha512(cb).hexdigest(),'source_text_sha512':hashlib.sha512(text.encode()).hexdigest(),'jar_sha512':sh(jar),'source_sha512':sh(src),'class_major':69,'java_version':subprocess.check_output([java,'-version'],stderr=subprocess.STDOUT,text=True).strip(),'javac_warnings':warnings,'stub_warnings':sw,'runtime_recording_doubles_only':True}
    return jar,src,text,trace,m

def export(a,d,target,jar,src):
    game,date,_,_=PINS[target];d.mkdir(mode=0o700)
    cap={'schema':1,'modrinth_url':URL,'project':{'id':'StartFixture1','project_type':'mod','slug':'autoport-start','title':'Synthetic phase-specific chat fixture','license':{'id':'MIT'},'source_url':REPO,'loaders':['fabric'],'game_versions':[game]},'version':{'id':'StartRelease1','project_id':'StartFixture1','version_number':'1.0.0','loaders':['fabric'],'game_versions':[game],'files':[{'filename':'start.jar','url':'https://cdn.modrinth.com/data/StartFixture1/start.jar','size':jar.stat().st_size,'hashes':{'sha512':sh(jar)},'primary':True}]},'source':{'repo':REPO,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
    capture=d/'capture.json';capture.write_text(json.dumps(cap,separators=(',',':')));q=ok([a.exporter,'--export-local',d,'analysis.zip',a.library,jar,sh(jar),src,sh(src),capture,sh(capture),target,date,game]);summary=json.loads(q.stdout);assert summary['basis']=='trusted_local_static_check' and not summary['remote_lookup'] and summary['source_files']==1
    return d/'analysis.zip',capture

def candidate(a,target,analysis,jar,src,base,front=False,producer=None):
    exe=a.cli if front else (producer or a.generator);return run([exe,'autoport-source',target,analysis,jar,sh(jar),URL,src,sh(src),REPO,base],os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())})

def rust_trace(a,d,code,start):
    typ='ClientTickPreEvent' if start else 'ClientTickPostEvent';body=code.split(typ+') {\n',1)[1].rsplit('    }\n}\n',1)[0]
    shim='''struct Host{present:bool} struct Text;
impl Text{fn literal(s:&'static str)->&'static str{s}}
impl Host{fn local_player(&self)->Option<()> {self.present.then_some(())} fn chat_line(&mut self,s:&str)->Result<(),()> {println!("message:{s}");Ok(())}}
fn callback(host:&mut Host){
'''+body+'}\nfn main(){let mut host=Host{present:false};println!("registrations:'+('1,0' if start else '0,1')+'");for i in 0..8 {host.present=i%3!=0;println!("pre:{i}");'+('callback(&mut host);' if start else '')+'println!("body:{i}");host.present=i%2==0;println!("post:{i}");'+('' if start else 'callback(&mut host);')+'println!("done:{i}");}}\n'
    r=d/'trace.rs';r.write_text(shim);bin=d/'trace';ok([a.rustc,'--edition=2024',r,'-o',bin]);return ok([bin]).stdout.splitlines()

def stock_guards(a,target,d,raw):
    ext=PINS[target][3];m=read_zip(raw);c=json.loads(m['NOTICE-AUTOPORT.json']);code=m['src/lib.rs'];marker=d/'compiler-called';tool=d/('cargo-'+target+'-mod');tool.write_text('#!/usr/bin/env python3\nimport pathlib\npathlib.Path('+repr(str(marker))+').write_text("called")\nraise SystemExit(77)\n');tool.chmod(0o700)
    def changed(old,new):
        assert old in code;return m|{'src/lib.rs':code.replace(old,new)}
    mut=[('end-label',m|{'NOTICE-AUTOPORT.json':json.dumps(c|{'certification':END_LABEL}).encode()}),('post-hook',changed(b'client_tick_pre',b'client_tick_post')),('post-event',changed(b'ClientTickPreEvent',b'ClientTickPostEvent')),('post-event-and-hook',m|{'src/lib.rs':code.replace(b'client_tick_pre',b'client_tick_post').replace(b'ClientTickPreEvent',b'ClientTickPostEvent')}),('wrong-guard',changed(b'is_none()',b'is_some()')),('extra-effect',changed(b'let _ = host.chat_line(Text::literal("first early"));',b'host.local_player(); let _ = host.chat_line(Text::literal("first early"));')),('changed-count',m|{'NOTICE-AUTOPORT.json':json.dumps(c|{'converter_statements':99,'converter_converted':99}).encode()}),('wrong-owner',m|{'NOTICE-AUTOPORT.json':json.dumps(c|{'source_class':'demo.Other'}).encode()}),('noncanonical-cargo',m|{'Cargo.toml':m['Cargo.toml'].replace(b'build = false',b'build = true')})];rows=[]
    for label,v in mut:
        bad=d/(label+ext);archive(bad,v);out=d/(label+'-result');r=run([a.cli,'autoport-build',target,bad,sh(bad,256),out,'--stock-tool',tool,sh(tool,256)]);assert r.returncode!=0 and not marker.exists() and not out.with_suffix(ext).exists(),(target,label,r.stdout,r.stderr);rows.append({'target':target,'case':label,'compiler_invoked':False,'no_output':True,'diagnostic':r.stderr.strip()})
    return rows

def proof(a):
    a.work.mkdir();report={'scope':'Authored actual JDK25 official Minecraft/Fabric classpaths; exact original JVM and native whole-source/callback phase; actual emitted Rust phase recording doubles, no gameplay/live publication; stock fit separate.','positive':[],'negative':[],'stock_precompiler_refusals':[]}
    for target,(_,_,pin,ext) in PINS.items():
        # Legacy END cases first for the exact event/scan-mismatch fixture.
        originals={}
        for case,(start,messages) in list(CASES.items())[-2:]+list(CASES.items())[:3]:
            jar,src,text,jvm,meta=fixture(a,target,case);originals[case]=(jar,src,text);d=a.work/(case+'-'+target);analysis,cap=export(a,d,target,jar,src);raw=d/'raw';r=candidate(a,target,analysis,jar,src,raw);assert r.returncode==0,(target,case,r.stdout,r.stderr);front=d/'front';r=candidate(a,target,analysis,jar,src,front,True);assert r.returncode==0,(target,case,r.stdout,r.stderr);x=raw.with_suffix(ext);y=front.with_suffix(ext);assert x.read_bytes()==y.read_bytes()
            m=read_zip(x);cert=json.loads(m['NOTICE-AUTOPORT.json']);code=m['src/lib.rs'].decode();hook='client_tick_pre' if start else 'client_tick_post';typ='ClientTickPreEvent' if start else 'ClientTickPostEvent';assert cert['certification']==(LABEL if start else END_LABEL) and cert['complete'] and cert['source_bytecode_verified'] and not cert['sdk_compilation_verified'] and cert['sdk']==pin and cert['converter_kept']==0 and not cert['missing'];assert cert['original_jar_sha512']==sh(jar) and cert['source_archive_sha512']==sh(src) and cert['source_files']==[SOURCE_PATH] and cert['converter_converted']==cert['converter_statements']==len(messages)+2;assert len(m)==9 and m['LICENSE']==m['NOTICE-Source-MIT.txt']==MIT.encode() and sh(cap) in m['NOTICE-Port.txt'].decode()
            ref=json.loads(subprocess.run([a.oracle],input=json.dumps([{'path':SOURCE_PATH,'text':text}]),text=True,capture_output=True,check=True).stdout);assert list(ref['hooks'])==[hook] and ref['statements']==ref['converted']==len(messages)+2 and ref['kept']==0;actual=code.split(typ+') {\n',1)[1].rsplit('    }\n}\n',1)[0].splitlines();assert [z[8:] for z in actual]==ref['hooks'][hook][0]['lines']
            trace=rust_trace(a,d,code,start);assert trace==jvm,(case,target,trace,jvm)
            again=candidate(a,target,analysis,jar,src,front,True);assert again.returncode!=0 and x.read_bytes()==y.read_bytes()
            old=d/'old';r=candidate(a,target,analysis,jar,src,old,producer=a.old_generator)
            if start:assert r.returncode!=0 and not old.with_suffix(ext).exists(),(case,target,r.stdout,r.stderr)
            else:assert r.returncode==0 and old.with_suffix(ext).read_bytes()==x.read_bytes(),(case,target,r.stdout,r.stderr)
            report['positive'].append(meta|{'hook':hook,'event_type':typ,'capture_sha512':sh(cap),'candidate_sha256':sh(x,256),'candidate_bytes':x.stat().st_size,'certificate':cert['certification'],'original_rust_oracle_exact':True,'native_frontend_and_generator_bytes_equal':True,'prior_producer_refused_start_or_legacy_exact':True,'phase_sensitive_trace':trace,'recording_trace_events':len(trace),'recording_double_runtime_match':True,'no_overwrite':True,'stock_verified':False})
            if case!='start-multi':continue
            L='lambda$onInitializeClient$0';guards=[('source-end-event',lambda b:b.replace(b'START_CLIENT_TICK',b'END_CLIENT_TICK'),None,None),('source-world-event',lambda b:b.replace(b'START_CLIENT_TICK',b'START_WORLD_TICK'),None,None),('source-inverted-guard',lambda b:b.replace(b'== null',b'!= null'),None,None),('source-extra-callback',lambda b:b.replace(b'        });\n    }',b'        });\n        ClientTickEvents.END_CLIENT_TICK.register(client -> {if(client.player==null)return;client.player.sendSystemMessage(Component.literal("extra"));});\n    }'),None,None),('source-message',lambda b:b.replace(b'first early',b'wrong early'),None,'Original class message differs'),('jvm-sam-name',None,lambda b:replace_once(b,b'onStartTick',b'onStarkTick'),'Unexpected callback bootstrap invocation'),('jvm-guard',None,lambda b:replace_method(b,L,b'\xc7\x00\x04\xb1',b'\xc6\x00\x04\xb1'),'Unexpected executable JVM instruction'),('jvm-message',None,lambda b:replace_once(b,b'first early',b'wrong early'),'Original class message differs')]
            # Real exporter with coherent rehashed synthetic JAR/source capture;
            # unknown static mapping may refuse before symbolic JVM certification.
            for label,smut,jmut,expect in guards:
                g=d/label;g.mkdir();j=jar;s=src
                if smut:v=read_zip(src);v[ROOT+'/'+SOURCE_PATH]=smut(v[ROOT+'/'+SOURCE_PATH]);s=g/'source.zip';archive(s,v)
                if jmut:v=read_zip(jar);v[CLASS]=jmut(v[CLASS]);j=g/'original.jar';archive(j,v)
                ex,_=export(a,g/'analysis',target,j,s);base=g/'refused';r=candidate(a,target,ex,j,s,base,True);assert r.returncode!=0 and not any(base.with_suffix(z).exists() for z in ('.hmod','.smod','.zip')),(label,target,r.stdout,r.stderr)
                if expect:assert expect in r.stderr,(label,target,r.stderr)
                report['negative'].append({'target':target,'case':label,'diagnostic':r.stderr[-600:].strip(),'no_output':True})
            # An END JAR has the same declared class, descriptor, messages and
            # guard as the START source. Even a crafted static mapping list cannot
            # bypass actual independent JVM getstatic/SAM/inner-class verification.
            wrongjar,_,_=originals['legacy-end-multi'];g=d/'forged-map-wrong-jvm';g.mkdir();real,_=export(a,g/'analysis',target,wrongjar,src);v=read_zip(real);assert b'events/client-tick-end' in v['report.json'];v['report.json']=v['report.json'].replace(b'events/client-tick-end',b'events/client-tick-start');forged=g/'forged-analysis.zip';archive(forged,v);out=g/'refused';r=candidate(a,target,forged,wrongjar,src,out,True);assert r.returncode!=0 and not out.with_suffix(ext).exists(),(target,r.stdout,r.stderr);assert 'Unexpected JVM member owner/name/descriptor' in r.stderr or 'Unexpected executable' in r.stderr,(target,r.stderr);report['negative'].append({'target':target,'case':'forged-static-start-mapping-original-END-JVM','diagnostic':r.stderr.strip(),'no_output':True})
            g=d/'stock-guards';g.mkdir();report['stock_precompiler_refusals'].extend(stock_guards(a,target,g,x))
    report['summary']={'raw_candidates':len(report['positive']),'new_start_candidates':sum(r['start'] for r in report['positive']),'legacy_exact':sum(not r['start'] for r in report['positive']),'source_jvm_refusals':len(report['negative']),'stock_precompiler_refusals':len(report['stock_precompiler_refusals']),'trace_events':sum(r['recording_trace_events'] for r in report['positive']),'stock_packages':0};a.report.write_text(json.dumps(report,indent=2)+'\n');print(report['summary'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--cli',required=True,type=pathlib.Path);p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--report',required=True,type=pathlib.Path);p.add_argument('--exporter',type=pathlib.Path);p.add_argument('--oracle',type=pathlib.Path);p.add_argument('--old-generator',type=pathlib.Path);p.add_argument('--jdk',type=pathlib.Path);p.add_argument('--api-root',type=pathlib.Path);p.add_argument('--rustc',default='rustc');p.add_argument('--target',choices=PINS);p.add_argument('--stock-tool',type=pathlib.Path);p.add_argument('--case',action='append',choices=CASES,default=[]);a=p.parse_args()
    if a.stock_tool:stock(a)
    else:proof(a)
if __name__=='__main__':main()
