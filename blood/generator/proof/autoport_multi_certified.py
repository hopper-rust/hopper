#!/usr/bin/env python3
"""Exact ordered multiple END listeners, JDK25 official-classpath source/JVM.
Recording doubles independently vary player availability per callback to
exercise local early return vs suppression of later listeners; not gameplay.
"""
import argparse,hashlib,json,os,pathlib,subprocess,sys,zipfile
from autoport_stride_certified import PINS,ROOT,CLASS,SOURCE_PATH,MIT,archive,read_zip,sh,run,ok,replace_method
from autoport_ordered_certified import javac,verified_cp,write_sources,modern_stubs,stock
from autoport_certified import replace_once
URL='https://modrinth.com/mod/autoport-multi';REPO='https://github.com/example/autoport-multi';LABEL='strict_fabric_ordered_multi_end_guarded_literal_chat_v1'
CASES={'multi-two':[['first listener'],['second listener']], 'multi-three':[['early one'],['middle one','middle two'],['late one']], 'multi-four':[['A'],['B'],['C'],[f'final {i}' for i in range(15)]+['']],'multi-duplicate':[['same'],['same']]}
EVENTS='''package net.fabricmc.fabric.api.client.event.lifecycle.v1;
import net.fabricmc.fabric.api.event.Event;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import java.util.*;
public final class ClientTickEvents {
    public interface EndTick { void onEndTick(Minecraft client); }
    private static final class Recorded extends Event<EndTick> {
        final List<EndTick> callbacks=new ArrayList<>();
        public void register(EndTick callback){callbacks.add(callback);}
    }
    private static final Recorded end=new Recorded();
    public static final Event<EndTick> END_CLIENT_TICK=end;
    public static int count(){return end.callbacks.size();}
    public static void fire(Minecraft client, boolean[] present){
        if(present.length!=end.callbacks.size())throw new IllegalStateException("count");
        for(int i=0;i<present.length;i++){
            client.player=present[i]?new LocalPlayer():null;
            System.out.println("listener:"+i+":"+present[i]);
            end.callbacks.get(i).onEndTick(client);
        }
    }
}
'''
RUNNER='''package probe;
import demo.Main;
import net.minecraft.client.Minecraft;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public final class Runner {
  public static void main(String[] args){
    new Main().onInitializeClient();int n=ClientTickEvents.count();System.out.println("registrations:"+n);
    Minecraft c=new Minecraft();
    for(int t=0;t<6;t++){
      boolean[] present=new boolean[n];
      for(int i=0;i<n;i++)present[i]=switch(t){case 0->true;case 1->i!=0;case 2->i%2==1;case 3->false;case 4->i!=n-1;default->i==n-1;};
      System.out.println("tick:"+t);ClientTickEvents.fire(c,present);System.out.println("done:"+t);
    }
  }
}
'''

def source(callbacks):
    text='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
'''
    for i,messages in enumerate(callbacks):
        c=f'client{i}';text+=f'        ClientTickEvents.END_CLIENT_TICK.register({c} -> {{\n            if ({c}.player == null) return;\n'+''.join(f'            {c}.player.sendSystemMessage(Component.literal("{m}"));\n' for m in messages)+'        });\n'
    return text+'    }\n}\n'

def fixture(a,target,case):
    callbacks=CASES[case];game=PINS[target][0];d=a.work/(case+'-'+target+'-inputs');d.mkdir();text=source(callbacks);java=a.jdk/'bin/java';files=write_sources(d,{SOURCE_PATH:text});classes=d/'official-classes';classes.mkdir();cp=verified_cp(a.api_root,game);warnings=javac(java,files,classes,cp);assert [p.relative_to(classes).as_posix() for p in classes.rglob('*.class')]==[CLASS];cb=(classes/CLASS).read_bytes();assert int.from_bytes(cb[6:8],'big')==69
    meta=json.dumps({'schemaVersion':1,'id':'autoport_multi','version':'1.0.0','name':'Synthetic multi END fixture','description':'Authored JDK25 fixture compiled against exact official API classpath; recording runtime doubles only.','authors':['Hopper QA'],'environment':'client','license':'MIT','entrypoints':{'client':['demo.Main']},'depends':{'fabricloader':'>=0.20.1','minecraft':'>=26.3','fabric-api':'*'}},separators=(',',':')).encode();jar=d/'original.jar';src=d/'source.zip'
    archive(jar,{'fabric.mod.json':meta,'LICENSE':MIT.encode(),CLASS:cb,'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'});archive(src,{ROOT+'/LICENSE':MIT.encode(),ROOT+'/'+SOURCE_PATH:text.encode(),ROOT+'/src/main/resources/fabric.mod.json':meta})
    stub_dir=d/'recording-classes';stub_dir.mkdir();stubs=modern_stubs()|{'src/probe/Runner.java':RUNNER,'src/net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java':EVENTS};sw=javac(java,write_sources(d/'recording-inputs',stubs),stub_dir,[jar]);assert not (stub_dir/'demo').exists()
    trace=ok([java,'-cp',os.pathsep.join(map(str,[jar,stub_dir])),'probe.Runner']).stdout.splitlines();assert trace[0]==f'registrations:{len(callbacks)}';assert (classes/CLASS).read_bytes()==read_zip(jar)[CLASS]==cb
    m={'target':target,'game':game,'fixture':case,'listeners':len(callbacks),'messages':callbacks,'official_classpath':[(p.name,sh(p,256)) for p in cp],'class_sha512':hashlib.sha512(cb).hexdigest(),'source_text_sha512':hashlib.sha512(text.encode()).hexdigest(),'jar_sha512':sh(jar),'source_sha512':sh(src),'class_major':69,'java_version':subprocess.check_output([java,'-version'],stderr=subprocess.STDOUT,text=True).strip(),'javac_warnings':warnings,'stub_warnings':sw,'runtime_recording_doubles_only':True}
    return jar,src,text,trace,m

def export(a,d,target,jar,src):
    game,date,_,_=PINS[target];d.mkdir(mode=0o700)
    cap={'schema':1,'modrinth_url':URL,'project':{'id':'MultiFixture1','project_type':'mod','slug':'autoport-multi','title':'Synthetic multi END fixture','license':{'id':'MIT'},'source_url':REPO,'loaders':['fabric'],'game_versions':[game]},'version':{'id':'MultiRelease1','project_id':'MultiFixture1','version_number':'1.0.0','loaders':['fabric'],'game_versions':[game],'files':[{'filename':'multi.jar','url':'https://cdn.modrinth.com/data/MultiFixture1/multi.jar','size':jar.stat().st_size,'hashes':{'sha512':sh(jar)},'primary':True}]},'source':{'repo':REPO,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
    capture=d/'capture.json';capture.write_text(json.dumps(cap,separators=(',',':')));q=ok([a.exporter,'--export-local',d,'analysis.zip',a.library,jar,sh(jar),src,sh(src),capture,sh(capture),target,date,game]);summary=json.loads(q.stdout);assert summary['basis']=='trusted_local_static_check' and not summary['remote_lookup'] and summary['source_files']==1;return d/'analysis.zip',capture

def candidate(a,target,analysis,jar,src,base,front=False,producer=None):
    exe=a.cli if front else (producer or a.generator);return run([exe,'autoport-source',target,analysis,jar,sh(jar),URL,src,sh(src),REPO,base],os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())})

def expected_dispatch(blocks):
    out=[]
    for i,b in enumerate(blocks):
        if i+1==len(blocks):out+=b['lines'];continue
        out.append(f"'listener{i}: {{")
        for line in b['lines']:
            if line.strip()=='return;':out.append('    '+line[:-7]+f"break 'listener{i};")
            else:out.append('    '+line)
        out.append('}')
    return out

def rust_trace(a,d,code,n):
    body=code.split('ClientTickPostEvent) {\n',1)[1].rsplit('    }\n}\n',1)[0]
    shim='''struct Host{present:Vec<bool>,at:usize} struct Text;
impl Text{fn literal(s:&'static str)->&'static str{s}}
impl Host{fn local_player(&mut self)->Option<()> {let i=self.at;self.at+=1;let b=self.present[i];println!("listener:{i}:{b}");b.then_some(())} fn chat_line(&mut self,s:&str)->Result<(),()> {println!("message:{s}");Ok(())}}
fn hook(host:&mut Host){
'''+body+'}\nfn main(){let n='+str(n)+'usize;println!("registrations:{n}");for t in 0..6 {let present=(0..n).map(|i|match t{0=>true,1=>i!=0,2=>i%2==1,3=>false,4=>i!=n-1,_=>i==n-1}).collect();let mut host=Host{present,at:0};println!("tick:{t}");hook(&mut host);assert_eq!(host.at,n);println!("done:{t}");}}\n'
    r=d/'trace.rs';r.write_text(shim);bin=d/'trace';ok([a.rustc,'--edition=2024',r,'-o',bin]);return ok([bin]).stdout.splitlines()

def stock_guards(a,target,d,raw):
    ext=PINS[target][3];m=read_zip(raw);c=json.loads(m['NOTICE-AUTOPORT.json']);code=m['src/lib.rs'];marker=d/'compiler-called';tool=d/('cargo-'+target+'-mod');tool.write_text('#!/usr/bin/env python3\nimport pathlib\npathlib.Path('+repr(str(marker))+').write_text("called")\nraise SystemExit(77)\n');tool.chmod(0o700)
    def changed(old,new):assert old in code;return m|{'src/lib.rs':code.replace(old,new)}
    mutants=[('single-end-label',m|{'NOTICE-AUTOPORT.json':json.dumps(c|{'certification':'strict_fabric_guarded_literal_chat_v1'}).encode()}),('early-global-return',changed(b"break 'listener0;",b'return;')),('wrong-break-label',changed(b"break 'listener0;",b"break 'listener1;")),('wrong-listener-label',changed(b"'listener0: {",b"'listener1: {")),('wrong-hook',changed(b'client_tick_post',b'client_tick_pre')),('wrong-event',changed(b'ClientTickPostEvent',b'ClientTickPreEvent')),('inverted-guard',changed(b'is_none()',b'is_some()')),('invalid-effect',changed(b'let _ = host.chat_line(Text::literal("first listener"));',b'host.local_player();')),('wrong-count',m|{'NOTICE-AUTOPORT.json':json.dumps(c|{'converter_statements':100,'converter_converted':100}).encode()}),('wrong-owner',m|{'NOTICE-AUTOPORT.json':json.dumps(c|{'source_class':'demo.Other'}).encode()})];rows=[]
    for label,v in mutants:
        bad=d/(label+ext);archive(bad,v);out=d/(label+'-result');r=run([a.cli,'autoport-build',target,bad,sh(bad,256),out,'--stock-tool',tool,sh(tool,256)]);assert r.returncode!=0 and not marker.exists() and not out.with_suffix(ext).exists(),(target,label,r.stdout,r.stderr);rows.append({'target':target,'case':label,'compiler_invoked':False,'no_output':True,'diagnostic':r.stderr.strip()})
    return rows


def class_pool(data):
    import struct
    n=int.from_bytes(data[8:10],'big');at=10;i=1;utf={};indys=[]
    while i<n:
        tag=data[at];at+=1
        if tag==1:
            size=int.from_bytes(data[at:at+2],'big');at+=2;utf[i]=data[at:at+size].decode();at+=size
        else:
            if tag==18:indys.append(at)
            at+={3:4,4:4,5:8,6:8,7:2,8:2,9:4,10:4,11:4,12:4,15:3,16:2,17:4,18:4,19:2,20:2}[tag]
            if tag in (5,6):i+=1
        i+=1
    return at,utf,indys

def duplicate_indy_bootstrap(data):
    _,_,inds=class_pool(data);assert len(inds)==2
    at=next(p for p in inds if data[p:p+2]==b'\x00\x00');assert any(data[p:p+2]==b'\x00\x01' for p in inds)
    return data[:at]+b'\x00\x01'+data[at+2:]

def swapped_bootstrap_handle(data):
    at,utf,_=class_pool(data)
    def n2():
        nonlocal at
        n=int.from_bytes(data[at:at+2],'big');at+=2;return n
    def n4():
        nonlocal at
        n=int.from_bytes(data[at:at+4],'big');at+=4;return n
    at+=6;interfaces=n2();at+=2*interfaces
    for _ in range(2):
        for _ in range(n2()):
            at+=6
            for _ in range(n2()):n2();size=n4();at+=size
    for _ in range(n2()):
        name=utf[n2()];size=n4();pos=at
        if name=='BootstrapMethods':
            assert n2()==2
            a=[]
            for _ in range(2):
                n2();assert n2()==3;n2();a.append(at);n2();n2()
            x,y=a;assert data[x:x+2]!=data[y:y+2]
            return data[:x]+data[y:y+2]+data[x+2:y]+data[x:x+2]+data[y+2:]
        at=pos+size
    raise AssertionError('missing bootstrap')

def proof(a):
    a.work.mkdir();report={'scope':'Authored actual JDK25 official Minecraft/Fabric classpaths. Whole-source/JVM exact multiple END bootstrap and listener order; actual emitted Rust exact early-return-isolated phase recording doubles, no gameplay/publication claim. Stock proof separate.','positive':[],'negative':[],'stock_precompiler_refusals':[]}
    for target,(_,_,pin,ext) in PINS.items():
        for case,callbacks in CASES.items():
            jar,src,text,jvm,meta=fixture(a,target,case);d=a.work/(case+'-'+target);analysis,cap=export(a,d,target,jar,src);raw=d/'raw'
            if case=='multi-duplicate':
                # Real JDK25 folds identical bodies to one synthetic lambda and bootstrap;
                # the current distinct-method profile deliberately does not infer aliases.
                javap=ok([a.jdk/'bin/javap','-p','-c','-classpath',jar,'demo.Main']).stdout
                assert javap.count('InvokeDynamic #0:onEndTick:')==2 and javap.count('private static void lambda$onInitializeClient$')==1
                r=candidate(a,target,analysis,jar,src,raw,True)
                assert r.returncode!=0 and 'Independent class inventory differs' in r.stderr and not raw.with_suffix(ext).exists(),(target,case,r.stderr)
                report['negative'].append(meta|{'case':'jdk25-identical-lambda-deduplication','diagnostic':r.stderr.strip(),'no_output':True,'original_jdk25_reused_bootstrap':True,'original_jdk25_executable_lambdas':1,'original_java_recording_trace':jvm})
                continue
            r=candidate(a,target,analysis,jar,src,raw);assert r.returncode==0,(target,case,r.stdout,r.stderr);front=d/'front';r=candidate(a,target,analysis,jar,src,front,True);assert r.returncode==0,(target,case,r.stdout,r.stderr);x=raw.with_suffix(ext);y=front.with_suffix(ext);assert x.read_bytes()==y.read_bytes()
            m=read_zip(x);cert=json.loads(m['NOTICE-AUTOPORT.json']);code=m['src/lib.rs'].decode();count=sum(len(c)+2 for c in callbacks);assert cert['certification']==LABEL and cert['complete'] and cert['source_bytecode_verified'] and not cert['sdk_compilation_verified'] and cert['sdk']==pin and cert['converter_kept']==0 and not cert['missing'] and cert['converter_statements']==cert['converter_converted']==count and cert['source_files']==[SOURCE_PATH];assert cert['original_jar_sha512']==sh(jar) and cert['source_archive_sha512']==sh(src) and len(m)==9 and m['LICENSE']==m['NOTICE-Source-MIT.txt']==MIT.encode() and sh(cap) in m['NOTICE-Port.txt'].decode()
            ref=json.loads(subprocess.run([a.oracle],input=json.dumps([{'path':SOURCE_PATH,'text':text}]),text=True,capture_output=True,check=True).stdout);assert list(ref['hooks'])==['client_tick_post'] and ref['statements']==ref['converted']==count and ref['kept']==0 and len(ref['hooks']['client_tick_post'])==len(callbacks);actual=code.split('ClientTickPostEvent) {\n',1)[1].rsplit('    }\n}\n',1)[0].splitlines();assert [z[8:] for z in actual]==expected_dispatch(ref['hooks']['client_tick_post']),(target,case,actual,ref)
            trace=rust_trace(a,d,code,len(callbacks));assert trace==jvm,(case,target,trace,jvm);again=candidate(a,target,analysis,jar,src,front,True);assert again.returncode!=0 and x.read_bytes()==y.read_bytes();old=d/'old';rr=candidate(a,target,analysis,jar,src,old,producer=a.old_generator);assert rr.returncode!=0 and not old.with_suffix(ext).exists(),(case,target,rr.stdout,rr.stderr)
            with zipfile.ZipFile(analysis) as z:
                checked=json.loads(z.read('report.json'))['checked'];scan=checked['report']['scan'];mapping=scan['mapped']
                assert len(mapping)==6 and not any(scan[k] for k in ('unknown','unknown_mixins','bundled'))
                meta['exact_scan_mapping_rows']=[{'entry':m['entry'],'status':m['status']} for m in mapping]
                meta['static_scan_zero_unknown_or_bundled']=True
                if 'sunrise' in checked:meta['sunrise_projected_scan_mapping_rows']=[{'entry':m['entry'],'status':m['status']} for m in checked['sunrise']['mapped']]
            report['positive'].append(meta|{'capture_sha512':sh(cap),'candidate_sha256':sh(x,256),'candidate_bytes':x.stat().st_size,'certificate':cert['certification'],'original_rust_dispatch_exact':True,'native_frontend_and_generator_bytes_equal':True,'prior_producer_refused':True,'listener_local_trace':trace,'recording_trace_events':len(trace),'recording_double_runtime_match':True,'no_overwrite':True,'stock_verified':False})
            if case!='multi-two':continue
            guards=[('source-mixed-start',lambda b:replace_once(b,b'END_CLIENT_TICK',b'START_CLIENT_TICK',) if b.count(b'END_CLIENT_TICK')==1 else b.replace(b'END_CLIENT_TICK',b'START_CLIENT_TICK',1),None,None),('source-order-swapped',lambda b:b.replace(b'first listener',b'TEMPORARY_ALPHA').replace(b'second listener',b'first listener').replace(b'TEMPORARY_ALPHA',b'second listener'),None,'Original class message differs'),('source-inverted-guard',lambda b:b.replace(b'client0.player == null',b'client0.player != null'),None,None),('source-extra-effect',lambda b:b.replace(b'return;\n',b'return;\n            System.out.println("extra");\n',1),None,None),('jvm-first-message',None,lambda b:replace_once(b,b'first listener',b'wrong listener'),'Original class message differs'),('jvm-first-guard',None,lambda b:replace_method(b,'lambda$onInitializeClient$0',b'\xc7\x00\x04\xb1',b'\xc6\x00\x04\xb1'),'Unexpected executable JVM instruction'),('jvm-second-guard',None,lambda b:replace_method(b,'lambda$onInitializeClient$1',b'\xc7\x00\x04\xb1',b'\xc6\x00\x04\xb1'),'Unexpected executable JVM instruction'),('jvm-duplicate-method-name',None,lambda b:replace_once(b,b'lambda$onInitializeClient$1',b'lambda$onInitializeClient$0'),None),('jvm-duplicated-invokedynamic-bootstrap',None,duplicate_indy_bootstrap,'Unexpected multiple-END registration bootstrap order'),('jvm-swapped-bootstrap-implementation',None,swapped_bootstrap_handle,'Unexpected JVM member owner/name/descriptor')]
            for label,smut,jmut,expect in guards:
                g=d/label;g.mkdir();j=jar;s=src
                if smut:v=read_zip(src);v[ROOT+'/'+SOURCE_PATH]=smut(v[ROOT+'/'+SOURCE_PATH]);s=g/'source.zip';archive(s,v)
                if jmut:v=read_zip(jar);v[CLASS]=jmut(v[CLASS]);j=g/'original.jar';archive(j,v)
                ex,_=export(a,g/'analysis',target,j,s);base=g/'refused';r=candidate(a,target,ex,j,s,base,True);assert r.returncode!=0 and not any(base.with_suffix(z).exists() for z in ('.hmod','.smod','.zip')),(label,target,r.stdout,r.stderr)
                if expect:assert expect in r.stderr,(label,target,r.stderr)
                report['negative'].append({'target':target,'case':label,'diagnostic':r.stderr[-600:].strip(),'no_output':True})
            g=d/'stock-guards';g.mkdir();report['stock_precompiler_refusals'].extend(stock_guards(a,target,g,x))
    report['summary']={'raw_candidates':len(report['positive']),'source_jvm_refusals':len(report['negative']),'stock_precompiler_refusals':len(report['stock_precompiler_refusals']),'prior_producer_refusals':len(report['positive']),'trace_events':sum(r['recording_trace_events'] for r in report['positive']),'stock_packages':0}
    if a.legacy_root:
        report['legacy_candidate_regression']=legacy_replay(a)
        report['summary']['legacy_candidate_exact']=len(report['legacy_candidate_regression'])
    a.report.write_text(json.dumps(report,indent=2)+'\n');print(report['summary'])

def legacy_replay(a):
    # Optional prior proof work dirs: no prior worktree or stock files modified.
    import autoport_start_certified as start,autoport_ordered_certified as ordered,autoport_stride_certified as stride
    out=a.work/'legacy-replay';out.mkdir();rows=[]
    for wave,name,module in [(12,'start',start),(11,'ordered',ordered),(10,'stride',stride)]:
        root=a.legacy_root/f'hopper-wave{wave}-{name}-fixtures'
        for case in module.CASES:
            for target,(_,_,_,ext) in PINS.items():
                d=root/(case+'-'+target);srcdir=root/(case+'-'+target+'-inputs') if wave!=10 else root/case
                base=out/(f'{wave}-{case}-{target}');r=module.candidate(a,target,d/'analysis.zip',srcdir/'original.jar',srcdir/'source.zip',base,True)
                assert r.returncode==0,(target,case,r.stderr)
                current=base.with_suffix(ext);prior=d/('raw'+ext);assert prior.read_bytes()==current.read_bytes(),(target,case)
                rows.append({'fixture':case,'target':target,'prior_wave':wave,'candidate_sha256':sh(current,256),'bytes':current.stat().st_size,'exact_bytes':True})
    return rows

def main():
    p=argparse.ArgumentParser();p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--cli',required=True,type=pathlib.Path);p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--report',required=True,type=pathlib.Path);p.add_argument('--exporter',type=pathlib.Path);p.add_argument('--oracle',type=pathlib.Path);p.add_argument('--old-generator',type=pathlib.Path);p.add_argument('--jdk',type=pathlib.Path);p.add_argument('--api-root',type=pathlib.Path);p.add_argument('--rustc',default='rustc');p.add_argument('--target',choices=PINS);p.add_argument('--stock-tool',type=pathlib.Path);p.add_argument('--case',action='append',choices=CASES,default=[]);p.add_argument('--legacy-root',type=pathlib.Path);a=p.parse_args()
    if a.stock_tool:stock(a)
    else:proof(a)
if __name__=='__main__':main()
