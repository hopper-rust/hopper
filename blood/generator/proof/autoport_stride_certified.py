#!/usr/bin/env python3
"""Actual JDK21 authored source, whole-JVM proof, unchanged Rust oracle,
native Blood candidate/CLI, optional exact official stock build.
Recording Java/Rust hosts are test doubles, not game/SDK behavior evidence.
No synthetic publication is asserted to be a live Modrinth release.
"""
import argparse, hashlib, json, os, pathlib, subprocess, sys, zipfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]/'qa/autoport'))
from create_fixtures import GUARD, SOURCE_PATH, MIT, STUBS, archive
from autoport_counter_certified import replace_method

CLASS='demo/Main.class'; ROOT='fixture-v1.0.0'; REPO='https://github.com/example/autoport-stride'; URL='https://modrinth.com/mod/autoport-stride'
PINS={'horizon':('26.4.1','2026-12-31','b7fad5b4222906033b3a3621924169e9256b1eee','.hmod'), 'sunrise':('26.3','2026-12-02','814d486a73389a36d02a4e5b1e04e43edd13a439','.smod')}
CASES={'stride-two':(2,6,['step two']), 'stride-128':(128,256,['step first','step second']), 'stride-32768':(32768,65536,['wide stride']), 'stride-max':(2147483647,2147483647,['max stride']), 'legacy':(1,3,['legacy'])}
RUNNER='''package probe;
import demo.Main;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public final class Runner {
    public static void main(String[] args) throws Exception {
        new Main().onInitializeClient();
        if (ClientTickEvents.count()!=1) throw new IllegalStateException("registration count");
        var field=Main.class.getDeclaredField("ticks");field.setAccessible(true);
        Minecraft c=new Minecraft();
        for(int i=0;i<18;i++) {
            // Test-only boundary injection, not part of the source or mod JAR.
            if(i==10)field.setInt(null,Integer.MAX_VALUE);
            if(i==13)field.setInt(null,Integer.MIN_VALUE);
            if(i==16)field.setInt(null,Integer.parseInt(args[0])-Integer.parseInt(args[1]));
            c.player=(i%4==0)?null:new LocalPlayer();
            System.out.println("tick:"+i);
            ClientTickEvents.fire(c);
            System.out.println("state:"+field.getInt(null));
        }
    }
}
'''

def sh(path,bits=512):return hashlib.new('sha'+str(bits),path.read_bytes()).hexdigest()
def read_zip(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        return {n:z.read(n) for n in z.namelist()}
def run(args,env=None):return subprocess.run([str(x) for x in args],text=True,capture_output=True,env=env,timeout=900)
def ok(args,env=None):
    p=run(args,env);assert p.returncode==0,(args,p.stdout,p.stderr);return p

def make_source(step,threshold,messages):
    line='            client.player.sendSystemMessage(Component.literal("Autoport fixture"));'
    update='ticks++;' if step==1 else f'ticks += {step};'
    body=f'            {update}\n            if (ticks == {threshold}) {{\n'+''.join(f'                client.player.sendSystemMessage(Component.literal("{x}"));\n' for x in messages)+'                ticks = 0;\n            }'
    return GUARD.replace('    @Override','    private static int ticks = 0;\n    @Override').replace(line,body)
def fixture(out,java,case):
    step,threshold,messages=CASES[case];d=out/case;d.mkdir()
    text=make_source(step,threshold,messages);s=d/'src/demo/Main.java';s.parent.mkdir(parents=True);s.write_text(text)
    sources=[s];stubs=STUBS|{'src/probe/Runner.java':RUNNER}
    for rel,body in stubs.items():
        f=d/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(body);sources.append(f)
    classes=d/'classes';classes.mkdir()
    ok([java,'-m','jdk.compiler/com.sun.tools.javac.Main','-source','21','-target','21','-encoding','UTF-8','-g:none','-d',classes,*sources])
    trace=ok([java,'-cp',classes,'probe.Runner',str(threshold),str(step)]).stdout.splitlines()
    cb=(classes/CLASS).read_bytes();assert int.from_bytes(cb[6:8],'big')==65
    meta=json.dumps({'schemaVersion':1,'id':'autoport_stride','version':'1.0.0','name':'Synthetic stride fixture','description':'Authored synthetic regression fixture; not a published mod.','authors':['Hopper QA'],'environment':'client','license':'MIT','entrypoints':{'client':['demo.Main']},'depends':{'fabricloader':'>=0.18.0','minecraft':'>=26.3','fabric-api':'*'}},separators=(',',':')).encode()
    jar=d/'original.jar';src=d/'source.zip'
    archive(jar,{'fabric.mod.json':meta,'LICENSE':MIT.encode(),CLASS:cb,'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'})
    archive(src,{ROOT+'/LICENSE':MIT.encode(),ROOT+'/'+SOURCE_PATH:text.encode(),ROOT+'/src/main/resources/fabric.mod.json':meta})
    return jar,src,text,cb,trace

def export(a,d,target,jar,src):
    game,date,_,_=PINS[target];d.mkdir(mode=0o700)
    cap={'schema':1,'modrinth_url':URL,'project':{'id':'StrideFixture1','project_type':'mod','slug':'autoport-stride','title':'Synthetic stride fixture','license':{'id':'MIT'},'source_url':REPO,'loaders':['fabric'],'game_versions':[game]},'version':{'id':'StrideRelease1','project_id':'StrideFixture1','version_number':'1.0.0','loaders':['fabric'],'game_versions':[game],'files':[{'filename':'stride.jar','url':'https://cdn.modrinth.com/data/StrideFixture1/stride.jar','size':jar.stat().st_size,'hashes':{'sha512':sh(jar)},'primary':True}]},'source':{'repo':REPO,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
    capture=d/'capture.json';capture.write_text(json.dumps(cap,separators=(',',':')))
    q=ok([a.exporter,'--export-local',d,'analysis.zip',a.library,jar,sh(jar),src,sh(src),capture,sh(capture),target,date,game]);summary=json.loads(q.stdout)
    assert summary['basis']=='trusted_local_static_check' and not summary['remote_lookup'] and summary['source_files']==1
    return d/'analysis.zip',capture

def candidate(a,target,analysis,jar,src,base,via_cli):
    exe=a.cli if via_cli else a.generator
    env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())}
    return run([exe,'autoport-source',target,analysis,jar,sh(jar),URL,src,sh(src),REPO,base],env)

def rust_trace(a,d,code,step,threshold):
    # The exact emitted lines and declaration are executed, not a separately
    # reimplemented algorithm. Shim has no SDK claims; reflection and direct Rust
    # field writes are test-only boundary injection.
    decl=code[code.index('static TICKS:'):code.index('\n\n#[derive(Default)]')]
    hook=code.split('ClientTickPostEvent) {\n',1)[1].rsplit('    }\n}\n',1)[0]
    shim='''use std::sync::atomic::{AtomicI32,Ordering::Relaxed};
struct Host{present:bool} struct Text;
impl Text{fn literal(s:&'static str)->&'static str{s}}
impl Host{fn local_player(&self)->Option<()> {self.present.then_some(())} fn chat_line(&mut self,s:&str)->Result<(),()> {println!("message:{s}");Ok(())}}
'''+decl+'\nfn tick(host:&mut Host){\n'+hook+'}\n'+f'''fn main(){{let mut host=Host{{present:false}};for i in 0..18 {{
if i==10{{TICKS.store(i32::MAX,Relaxed);}} if i==13{{TICKS.store(i32::MIN,Relaxed);}}
if i==16{{TICKS.store({threshold}i32-{step}i32,Relaxed);}}
host.present=i%4!=0;println!("tick:{{i}}");tick(&mut host);println!("state:{{}}",TICKS.load(Relaxed));}}}}
'''
    r=d/'trace.rs';r.write_text(shim);bin=d/'trace';ok([a.rustc,'--edition=2024',r,'-o',bin]);return ok([bin]).stdout.splitlines()

def proof(a):
    a.work.mkdir();report={'scope':'Authored Java compiled against JDK21 descriptor-matched recording doubles, actual source/JVM certification, native Blood and unchanged Rust oracle; no Minecraft gameplay/live publication; raw artifacts are not stock verified.', 'positive':[], 'negative':[]}
    fixtures={case:fixture(a.work,a.java,case) for case in CASES}
    for target,(game,date,pin,ext) in PINS.items():
        for case,(jar,src,text,cb,jvm) in fixtures.items():
            step,threshold,messages=CASES[case];d=a.work/(case+'-'+target);analysis,cap=export(a,d,target,jar,src)
            oracle=subprocess.run([a.oracle],input=json.dumps([{'path':SOURCE_PATH,'text':text}]),text=True,capture_output=True,check=True);ref=json.loads(oracle.stdout)
            assert ref['statements']==ref['converted']==len(messages)+5 and ref['kept']==0
            raw=d/'raw';generated=candidate(a,target,analysis,jar,src,raw,False);assert generated.returncode==0,(case,target,generated.stdout,generated.stderr)
            front=d/'front';fronted=candidate(a,target,analysis,jar,src,front,True);assert fronted.returncode==0,(case,target,fronted.stdout,fronted.stderr)
            x=raw.with_suffix(ext);y=front.with_suffix(ext);assert x.read_bytes()==y.read_bytes()
            members=read_zip(x);cert=json.loads(members['NOTICE-AUTOPORT.json']);code=members['src/lib.rs'].decode();name='strict_fabric_static_i32_'+('counter' if step==1 else 'stride_counter')+'_guarded_literal_chat_v1'
            assert cert['certification']==name and cert['complete'] and cert['source_bytecode_verified'] and not cert['sdk_compilation_verified'] and cert['converter_kept']==0 and not cert['missing']
            assert cert['original_jar_sha512']==sh(jar) and cert['source_archive_sha512']==sh(src) and cert['sdk']==pin and cert['game']==game
            assert cert['converter_statements']==cert['converter_converted']==ref['statements'] and cert['source_files']==[SOURCE_PATH]
            assert len(members)==9 and 'uses.json' not in members and 'Cargo.lock' not in members
            assert members['LICENSE']==members['NOTICE-Source-MIT.txt']==MIT.encode()
            assert sh(cap) in members['NOTICE-Port.txt'].decode()
            assert ref['variables'][0][1] in code
            hook=code.split('ClientTickPostEvent) {\n',1)[1].rsplit('    }\n}\n',1)[0].splitlines()
            assert [v[8:] for v in hook]==ref['hooks']['client_tick_post'][0]['lines']
            rtrace=rust_trace(a,d,code,step,threshold);assert rtrace==jvm,(case,target,rtrace,jvm)
            again=candidate(a,target,analysis,jar,src,front,True);assert again.returncode!=0 and x.read_bytes()==y.read_bytes()
            report['positive'].append({'target':target,'fixture':case,'step':step,'threshold':threshold,'messages':messages,'class_major':65,'jar_sha512':sh(jar),'source_sha512':sh(src),'capture_sha512':sh(cap),'candidate_sha256':sh(x,256),'candidate_bytes':x.stat().st_size,'certificate':cert['certification'],'source_statements':ref['statements'],'unchanged_rust_oracle_exact':True,'actual_frontend_candidate_bytes_equal':True,'trace_events':len(jvm),'trace':jvm,'recording_double_runtime_match':True,'stock_verified':False,'no_overwrite':True})
            if case!='stride-two':continue
            for label,src_mut,jar_mut in [('source-stride-changed',lambda b:b.replace(b'ticks += 2;',b'ticks += 3;'),None),('source-zero-stride',lambda b:b.replace(b'ticks += 2;',b'ticks += 0;'),None),('source-negative-stride',lambda b:b.replace(b'ticks += 2;',b'ticks += -2;'),None),('source-subtract-stride',lambda b:b.replace(b'ticks += 2;',b'ticks -= 2;'),None),('source-initial-and-reset-changed',lambda b:b.replace(b'ticks = 0;\n',b'ticks = 1;\n'),None),('jvm-add-constant',None,lambda b:replace_method(b,'lambda$onInitializeClient$0',b'\x05\x60',b'\x06\x60')),('jvm-subtract',None,lambda b:replace_method(b,'lambda$onInitializeClient$0',b'\x05\x60',b'\x05\x64'))]:
                g=d/label;g.mkdir();j=jar;s=src
                if src_mut:
                    sf=read_zip(src);sf[ROOT+'/'+SOURCE_PATH]=src_mut(sf[ROOT+'/'+SOURCE_PATH]);s=g/'source.zip';archive(s,sf)
                if jar_mut:
                    jf=read_zip(jar);jf[CLASS]=jar_mut(jf[CLASS]);j=g/'original.jar';archive(j,jf)
                ex,_=export(a,g/'analysis',target,j,s);dest=g/'refused';res=candidate(a,target,ex,j,s,dest,True)
                assert res.returncode!=0 and not any(dest.with_suffix(z).exists() for z in ['.hmod','.smod','.zip']), (label,target,res.stdout,res.stderr)
                report['negative'].append({'target':target,'case':label,'diagnostic':res.stderr[-500:].strip(),'no_output':True})
    report['stock_precompiler_refusals']=[]
    for target,(_,_,_,ext) in PINS.items():
        d=a.work/('stock-guards-'+target);d.mkdir();raw=a.work/('stride-two-'+target)/('raw'+ext);original=read_zip(raw)
        marker=d/'compiler-called';tool=d/('cargo-'+target+'-mod')
        tool.write_text('#!/usr/bin/env python3\nimport pathlib\npathlib.Path('+repr(str(marker))+').write_text(\"called\")\nraise SystemExit(77)\n');tool.chmod(0o700)
        code=original['src/lib.rs']
        def changed(old,new):
            assert code.count(old)==1;return original|{'src/lib.rs':code.replace(old,new)}
        cert=json.loads(original['NOTICE-AUTOPORT.json']);legacy=cert|{'certification':'strict_fabric_static_i32_counter_guarded_literal_chat_v1'};wrong=cert|{'source_class':'demo.Other'}
        mutations=[('legacy-label-stride-body',original|{'NOTICE-AUTOPORT.json':json.dumps(legacy).encode()}),('wrong-source-owner',original|{'NOTICE-AUTOPORT.json':json.dumps(wrong).encode()}),('zero-add',changed(b'fetch_add(2,',b'fetch_add(0,')),('unit-add',changed(b'fetch_add(2,',b'fetch_add(1,')),('negative-add',changed(b'fetch_add(2,',b'fetch_add(-2,')),('leading-zero-add',changed(b'fetch_add(2,',b'fetch_add(02,')),('overflow-literal',changed(b'fetch_add(2,',b'fetch_add(2147483648,')),('compound-expression',changed(b'fetch_add(2,',b'fetch_add(1 + 1,')),('different-op',changed(b'fetch_add(2,',b'fetch_sub(2,')),('changed-reset',changed(b'store(0,',b'store(1,')),('changed-ordering',changed(b'fetch_add(2, Relaxed)',b'fetch_add(2, std::sync::atomic::Ordering::SeqCst)')),('extra-cargo-build',original|{'Cargo.toml':original['Cargo.toml'].replace(b'build = false',b'build = true')})]
        for label,data in mutations:
            bad=d/(label+ext);archive(bad,data);final=d/(label+'-result')
            q=run([a.cli,'autoport-build',target,bad,sh(bad,256),final,'--stock-tool',tool,sh(tool,256)])
            assert q.returncode!=0 and not marker.exists() and not final.with_suffix(ext).exists(),(target,label,q.stdout,q.stderr)
            report['stock_precompiler_refusals'].append({'target':target,'case':label,'compiler_invoked':False,'no_output':True,'diagnostic':q.stderr.strip()})
    report['summary']={'raw_candidates':len(report['positive']),'source_or_jvm_refusals':len(report['negative']),'recording_trace_events':sum(i['trace_events'] for i in report['positive']),'stock_packages':0,'stock_precompiler_refusals':len(report['stock_precompiler_refusals'])}
    a.report.write_text(json.dumps(report,indent=2)+'\n');print(report['summary'])

def stock(a):
    target=a.target;game,date,pin,ext=PINS[target];proof=[]
    for case in a.case:
        d=a.work/(case+'-'+target);fixture_dir=a.work/case;jar=fixture_dir/'original.jar';src=fixture_dir/'source.zip';cap=d/'capture.json';raw=d/('raw'+ext);final=d/'stock';out=final.with_suffix(ext)
        env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())};args=[a.cli,'autoport-local-verified',target,a.library,jar,sh(jar),src,sh(src),cap,sh(cap),final,'--stock-tool',a.stock_tool,sh(a.stock_tool,256)]
        q=run(args,env);row={'target':target,'fixture':case,'tool_sha256':sh(a.stock_tool,256),'exit':q.returncode,'stdout':q.stdout,'stderr':q.stderr,'original_candidate_sha256':sh(raw,256)}
        if q.returncode==0:
            original=read_zip(raw);pkg=read_zip(out);extra={'uses.json'}|({'Cargo.lock'} if target=='horizon' else set());assert set(pkg)==set(original)|extra and all(pkg[k]==v for k,v in original.items());uses=json.loads(pkg['uses.json']);assert uses['made_for']==pin
            fit=ok([a.stock_tool,target+'-mod','check' if target=='sunrise' else 'fits',out,'--build',pin],env);assert 'Stock-verified' in q.stdout and 'No live Modrinth or GitHub lookup' in q.stdout
            before=out.read_bytes();r=run(args,env);assert r.returncode!=0 and out.read_bytes()==before
            row.update({'stock_package_verified':True,'bytes':out.stat().st_size,'sha256':sh(out,256),'exact_candidate_members':True,'added_entries':sorted(extra),'uses_schema':uses['schema'],'uses_api_items':len(uses['entries']),'embedded_binaries':0,'official_fit_exit':fit.returncode,'no_overwrite':True})
        else:
            assert not out.exists();row.update({'stock_package_verified':False,'no_output':True})
        proof.append(row);a.report.write_text(json.dumps({'scope':'Actual pinned official stock tool only; player launcher remains Rust-source compilation; no gameplay.', 'cases':proof},indent=2)+'\n');print(case,target,row['stock_package_verified'],flush=True)

def main():
    p=argparse.ArgumentParser();p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--cli',required=True,type=pathlib.Path);p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--report',required=True,type=pathlib.Path);p.add_argument('--exporter',type=pathlib.Path);p.add_argument('--oracle',type=pathlib.Path);p.add_argument('--java',default='/usr/bin/java');p.add_argument('--rustc',default='rustc');p.add_argument('--target',choices=PINS);p.add_argument('--stock-tool',type=pathlib.Path);p.add_argument('--case',action='append',choices=CASES,default=[]);a=p.parse_args()
    if a.stock_tool: stock(a)
    else:proof(a)
if __name__=='__main__':main()
