#!/usr/bin/env python3
"""Strict signed ordered-counter source/JVM/stock proof on actual JDK25 API classpaths.
The original fixture is compiled only against receipt-verified official game/Fabric
JARs. Separate descriptor-matched recording doubles run the exact produced mod
class. Exact emitted Rust is compared to original Hopper Rust conversion and
executed against recording doubles. No live game/publication claim.
"""
import argparse,hashlib,json,os,pathlib,subprocess,sys,zipfile
from autoport_stride_certified import PINS,ROOT,CLASS,SOURCE_PATH,RUNNER,MIT,archive,read_zip,sh,run,ok,rust_trace,make_source,replace_method
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]/'qa/autoport-wave2'))
from build_official_fixtures import compile as javac, verified_cp, write_sources, modern_stubs

URL='https://modrinth.com/mod/autoport-ordered';REPO='https://github.com/example/autoport-ordered';SLUG='autoport-ordered'
# Inclusive skips a missed equality threshold (4, 8 versus 6). Strict
# comparator does not fire at exact equality (3, 6, 9 versus 6).
CASES={'at-least-unit':(1,3,">=",['inclusive unit']), 'at-least-stride':(4,6,">=",['inclusive first','inclusive second']), 'greater-unit':(1,2,">",['strict unit']), 'greater-stride':(3,6,">",['strict first','strict second']), 'at-least-max':(2147483647,2147483647,">=",['max stride']), 'legacy-unit':(1,3,"==",['legacy unit']), 'legacy-stride':(4,6,"==",['legacy stride'])}
LABEL={'>=':'strict_fabric_static_i32_at_least_counter_guarded_literal_chat_v1','>':'strict_fabric_static_i32_greater_counter_guarded_literal_chat_v1'}

def source(case):
    step,threshold,comparison,messages=CASES[case]
    return make_source(step,threshold,messages).replace(f'ticks == {threshold}',f'ticks {comparison} {threshold}')
def fixture(a,out,target,case):
    step,threshold,comparison,messages=CASES[case];game=PINS[target][0];d=out/(case+'-'+target+'-inputs');d.mkdir()
    text=source(case);java=a.jdk/'bin/java';files=write_sources(d,{SOURCE_PATH:text});classes=d/'official-classes';classes.mkdir()
    cp=verified_cp(a.api_root,game);warnings=javac(java,files,classes,cp)
    assert [p.relative_to(classes).as_posix() for p in classes.rglob('*.class')]==[CLASS]
    cb=(classes/CLASS).read_bytes();assert int.from_bytes(cb[6:8],'big')==69
    meta=json.dumps({'schemaVersion':1,'id':'autoport_ordered','version':'1.0.0','name':'Synthetic ordered counter fixture','description':'Authored JDK25 fixture compiled against exact official API classpath; recording runtime doubles only.','authors':['Hopper QA'],'environment':'client','license':'MIT','entrypoints':{'client':['demo.Main']},'depends':{'fabricloader':'>=0.20.1','minecraft':'>=26.3','fabric-api':'*'}},separators=(',',':')).encode()
    jar=d/'original.jar';src=d/'source.zip'
    archive(jar,{'fabric.mod.json':meta,'LICENSE':MIT.encode(),CLASS:cb,'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'})
    archive(src,{ROOT+'/LICENSE':MIT.encode(),ROOT+'/'+SOURCE_PATH:text.encode(),ROOT+'/src/main/resources/fabric.mod.json':meta})
    stub_dir=d/'recording-classes';stub_dir.mkdir();stub_files=write_sources(d/'recording-inputs',modern_stubs()|{'src/probe/Runner.java':RUNNER})
    stub_warnings=javac(java,stub_files,stub_dir,[jar]);assert not (stub_dir/'demo').exists()
    trace=ok([java,'-cp',os.pathsep.join(map(str,[jar,stub_dir])),'probe.Runner',str(threshold),str(step)]).stdout.splitlines()
    assert (classes/CLASS).read_bytes()==read_zip(jar)[CLASS]==cb
    metadata={'target':target,'game':game,'fixture':case,'step':step,'threshold':threshold,'comparison':comparison,'official_classpath':[(p.name,sh(p,256)) for p in cp],'class_sha512':hashlib.sha512(cb).hexdigest(),'source_text_sha512':hashlib.sha512(text.encode()).hexdigest(),'jar_sha512':sh(jar),'source_sha512':sh(src),'java_compiler_version':subprocess.check_output([java,'-version'],stderr=subprocess.STDOUT,text=True).strip(),'class_major':69,'stub_warnings':stub_warnings,'javac_warnings':warnings,'runtime_recording_doubles_only':True}
    (d/'trace.json').write_text(json.dumps(trace,indent=2)+'\n');(d/'manifest.json').write_text(json.dumps(metadata,indent=2)+'\n')
    return jar,src,text,cb,trace,metadata

def export(a,d,target,jar,src):
    game,date,_,_=PINS[target];d.mkdir(mode=0o700)
    cap={'schema':1,'modrinth_url':URL,'project':{'id':'OrderedFixture1','project_type':'mod','slug':SLUG,'title':'Synthetic ordered counter fixture','license':{'id':'MIT'},'source_url':REPO,'loaders':['fabric'],'game_versions':[game]},'version':{'id':'OrderedRelease1','project_id':'OrderedFixture1','version_number':'1.0.0','loaders':['fabric'],'game_versions':[game],'files':[{'filename':'ordered.jar','url':'https://cdn.modrinth.com/data/OrderedFixture1/ordered.jar','size':jar.stat().st_size,'hashes':{'sha512':sh(jar)},'primary':True}]},'source':{'repo':REPO,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
    capture=d/'capture.json';capture.write_text(json.dumps(cap,separators=(',',':')))
    q=ok([a.exporter,'--export-local',d,'analysis.zip',a.library,jar,sh(jar),src,sh(src),capture,sh(capture),target,date,game]);summary=json.loads(q.stdout);assert summary['basis']=='trusted_local_static_check' and not summary['remote_lookup'] and summary['source_files']==1
    return d/'analysis.zip',capture

def candidate(a,target,analysis,jar,src,base,via_cli=False,producer=None):
    exe=a.cli if via_cli else (producer or a.generator);env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())}
    return run([exe,'autoport-source',target,analysis,jar,sh(jar),URL,src,sh(src),REPO,base],env)

def guard_stock(a,target,d,raw):
    _,_,_,ext=PINS[target];rows=[];original=read_zip(raw);code=original['src/lib.rs'];cert=json.loads(original['NOTICE-AUTOPORT.json']);marker=d/'compiler-called';tool=d/('cargo-'+target+'-mod')
    tool.write_text('#!/usr/bin/env python3\nimport pathlib\npathlib.Path('+repr(str(marker))+').write_text("called")\nraise SystemExit(77)\n');tool.chmod(0o700)
    def changed(old,new):
        assert code.count(old)==1,(old,code);return original|{'src/lib.rs':code.replace(old,new)}
    def recert(label):return original|{'NOTICE-AUTOPORT.json':json.dumps(cert|{'certification':label}).encode()}
    mutants=[('wrong-comparison-label',recert(LABEL['>'])),('equality-stride-label',recert('strict_fabric_static_i32_stride_counter_guarded_literal_chat_v1')),('wrong-comparison',changed(b'>= 6 {',b'> 6 {')),('lower-comparison',changed(b'>= 6 {',b'<= 6 {')),('equality-comparison',changed(b'>= 6 {',b'== 6 {')),('zero-threshold',changed(b'>= 6 {',b'>= 0 {')),('leading-zero-threshold',changed(b'>= 6 {',b'>= 06 {')),('negative-threshold',changed(b'>= 6 {',b'>= -6 {')),('invalid-step',changed(b'fetch_add(4,',b'fetch_add(-4,')),('noncanonical-step',changed(b'fetch_add(4,',b'fetch_add(04,')),('extra-operation',changed(b'TICKS.store(0, Relaxed);',b'TICKS.store(0, Relaxed);\n            TICKS.fetch_add(1, Relaxed);')),('incorrect-reset',changed(b'TICKS.store(0,',b'TICKS.store(1,')),('wrong-owner',original|{'NOTICE-AUTOPORT.json':json.dumps(cert|{'source_class':'demo.Other'}).encode()}),('cargo-build-script',original|{'Cargo.toml':original['Cargo.toml'].replace(b'build = false',b'build = true')})]
    for name,files in mutants:
        bad=d/(name+ext);archive(bad,files);final=d/(name+'-result');r=run([a.cli,'autoport-build',target,bad,sh(bad,256),final,'--stock-tool',tool,sh(tool,256)])
        assert r.returncode!=0 and not marker.exists() and not final.with_suffix(ext).exists(),(target,name,r.stdout,r.stderr)
        rows.append({'target':target,'case':name,'compiler_invoked':False,'no_output':True,'diagnostic':r.stderr.strip()})
    return rows

def proof(a):
    a.work.mkdir();report={'scope':'Actual JDK25 authored source compiled against both receipt-verified official Minecraft/Fabric classpaths. Actual whole-source/JVM proof, native Blood generator/front, unchanged original Rust converter, exact Java/Rust recording-double traces. Stock proof separate; no live publication/gameplay.', 'positive':[], 'negative':[], 'stock_precompiler_refusals':[]}
    for target,(game,date,pin,ext) in PINS.items():
        for case,(step,threshold,comparison,messages) in CASES.items():
            jar,src,text,cb,jvm,meta=fixture(a,a.work,target,case);d=a.work/(case+'-'+target);analysis,cap=export(a,d,target,jar,src)
            oracle=subprocess.run([a.oracle],input=json.dumps([{'path':SOURCE_PATH,'text':text}]),text=True,capture_output=True,check=True);ref=json.loads(oracle.stdout);assert ref['statements']==ref['converted']==len(messages)+5 and ref['kept']==0
            raw=d/'raw';q=candidate(a,target,analysis,jar,src,raw);assert q.returncode==0,(case,target,q.stdout,q.stderr)
            front=d/'front';q=candidate(a,target,analysis,jar,src,front,True);assert q.returncode==0,(case,target,q.stdout,q.stderr)
            x=raw.with_suffix(ext);y=front.with_suffix(ext);assert x.read_bytes()==y.read_bytes()
            m=read_zip(x);code=m['src/lib.rs'].decode();cert=json.loads(m['NOTICE-AUTOPORT.json']);name=LABEL.get(comparison, 'strict_fabric_static_i32_'+('counter' if step==1 else 'stride_counter')+'_guarded_literal_chat_v1')
            assert cert['certification']==name and cert['complete'] and cert['source_bytecode_verified'] and not cert['sdk_compilation_verified'] and cert['converter_kept']==0 and not cert['missing'] and cert['sdk']==pin
            assert cert['original_jar_sha512']==sh(jar) and cert['source_archive_sha512']==sh(src) and cert['source_files']==[SOURCE_PATH] and cert['converter_statements']==cert['converter_converted']==ref['statements']
            assert len(m)==9 and 'uses.json' not in m and m['LICENSE']==m['NOTICE-Source-MIT.txt']==MIT.encode() and sh(cap) in m['NOTICE-Port.txt'].decode()
            assert ref['variables'][0][1] in code
            hook=code.split('ClientTickPostEvent) {\n',1)[1].rsplit('    }\n}\n',1)[0].splitlines();assert [v[8:] for v in hook]==ref['hooks']['client_tick_post'][0]['lines']
            rtrace=rust_trace(a,d,code,step,threshold);assert rtrace==jvm,(case,target,rtrace,jvm)
            again=candidate(a,target,analysis,jar,src,front,True);assert again.returncode!=0 and x.read_bytes()==y.read_bytes()
            legacy_match=None
            if comparison=='==':
                old=d/'baseline';q=candidate(a,target,analysis,jar,src,old,producer=a.old_generator);assert q.returncode==0 and old.with_suffix(ext).read_bytes()==x.read_bytes();legacy_match=True
            report['positive'].append(meta|{'capture_sha512':sh(cap),'candidate_sha256':sh(x,256),'candidate_bytes':x.stat().st_size,'certificate':name,'source_statements':ref['statements'],'unchanged_rust_oracle_exact':True,'actual_frontend_candidate_bytes_equal':True,'legacy_baseline_bytes_equal':legacy_match,'trace_events':len(jvm),'trace':jvm,'recording_double_runtime_match':True,'stock_verified':False,'no_overwrite':True})
            if case!='at-least-stride':continue
            L='lambda$onInitializeClient$0'
            guards=[('source-switched-ordered-op',lambda b:b.replace(b'ticks >= 6',b'ticks > 6'),None,'Unexpected executable JVM instruction'),('source-switched-equality',lambda b:b.replace(b'ticks >= 6',b'ticks == 6'),None,'Unexpected executable JVM instruction'),('source-decreasing-threshold',lambda b:b.replace(b'ticks >= 6',b'ticks <= 6'),None,None),('source-threshold-changed',lambda b:b.replace(b'ticks >= 6',b'ticks >= 7'),None,'Original JVM counter integer differs'),('source-step-changed',lambda b:b.replace(b'ticks += 4;',b'ticks += 5;'),None,'Original JVM counter integer differs'),('source-reset-changed',lambda b:b.replace(b'                ticks = 0;',b'                ticks = 1;'),None,None),('jvm-comparison-switched',None,lambda b:replace_method(b,L,b'\xa1',b'\xa4'),'Unexpected executable JVM instruction'),('jvm-comparison-equality',None,lambda b:replace_method(b,L,b'\xa1',b'\xa0'),'Unexpected executable JVM instruction'),('jvm-increment-subtract',None,lambda b:replace_method(b,L,b'\x07\x60',b'\x07\x64'),'Unexpected executable JVM instruction'),('jvm-step-changed',None,lambda b:replace_method(b,L,b'\x07\x60',b'\x08\x60'),'Original JVM counter integer differs')]
            for label,smut,jmut,expect in guards:
                g=d/label;g.mkdir();j=jar;s=src
                if smut:
                    v=read_zip(src);v[ROOT+'/'+SOURCE_PATH]=smut(v[ROOT+'/'+SOURCE_PATH]);s=g/'source.zip';archive(s,v)
                if jmut:
                    v=read_zip(jar);v[CLASS]=jmut(v[CLASS]);j=g/'original.jar';archive(j,v)
                ex,_=export(a,g/'analysis',target,j,s);base=g/'refused';res=candidate(a,target,ex,j,s,base,True);assert res.returncode!=0 and not any(base.with_suffix(z).exists() for z in ('.hmod','.smod','.zip')),(label,target,res.stdout,res.stderr)
                if expect:assert expect in res.stderr,(label,target,res.stderr)
                report['negative'].append({'target':target,'case':label,'diagnostic':res.stderr[-600:].strip(),'no_output':True})
            g=d/'stock-guards';g.mkdir();report['stock_precompiler_refusals'].extend(guard_stock(a,target,g,x))
    report['summary']={'raw_candidates':len(report['positive']),'new_ordered_candidates':sum(r['comparison']!='==' for r in report['positive']),'legacy_candidate_exact':sum(r['legacy_baseline_bytes_equal'] is True for r in report['positive']),'source_or_jvm_refusals':len(report['negative']),'stock_precompiler_refusals':len(report['stock_precompiler_refusals']),'recording_trace_events':sum(i['trace_events'] for i in report['positive']),'stock_packages':0}
    a.report.write_text(json.dumps(report,indent=2)+'\n');print(report['summary'])

def stock(a):
    target=a.target;game,date,pin,ext=PINS[target];rows=[]
    for case in a.case:
        d=a.work/(case+'-'+target);source_dir=a.work/(case+'-'+target+'-inputs');jar=source_dir/'original.jar';src=source_dir/'source.zip';cap=d/'capture.json';raw=d/('raw'+ext);final=d/'stock';out=final.with_suffix(ext)
        env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())};args=[a.cli,'autoport-local-verified',target,a.library,jar,sh(jar),src,sh(src),cap,sh(cap),final,'--stock-tool',a.stock_tool,sh(a.stock_tool,256)]
        q=run(args,env);r={'target':target,'fixture':case,'tool_sha256':sh(a.stock_tool,256),'exit':q.returncode,'stdout':q.stdout.replace(str(a.work),'<FIXTURES>'),'stderr':q.stderr.replace(str(a.work),'<FIXTURES>'),'original_candidate_sha256':sh(raw,256)}
        if q.returncode==0:
            original=read_zip(raw);pkg=read_zip(out);extra={'uses.json'}|({'Cargo.lock'} if target=='horizon' else set());assert set(pkg)==set(original)|extra and all(pkg[k]==v for k,v in original.items());uses=json.loads(pkg['uses.json']);assert uses['made_for']==pin and uses['schema']==(1 if target=='horizon' else 3)
            fit=ok([a.stock_tool,target+'-mod','check' if target=='sunrise' else 'fits',out,'--build',pin],env);assert 'Stock-verified' in q.stdout and 'No live Modrinth or GitHub lookup' in q.stdout
            before=out.read_bytes();retry=run(args,env);assert retry.returncode!=0 and out.read_bytes()==before
            assert not any(p.name.startswith('.hopper-') for p in d.iterdir());r.update({'stock_package_verified':True,'bytes':out.stat().st_size,'sha256':sh(out,256),'exact_candidate_members':True,'added_entries':sorted(extra),'uses_schema':uses['schema'],'uses_api_items':len(uses['entries']),'actual_uses_ids':[u['id'] for u in uses['entries']],'embedded_binaries':0,'official_fit_exit':fit.returncode,'no_overwrite':True,'private_staging_cleanup_verified':True,'official_source_and_bytecode_classpath':True,'original_jar_sha512':sh(jar),'source_archive_sha512':sh(src),'capture_sha512':sh(cap)})
            if target=='horizon':r['cargo_lock_sha256']=hashlib.sha256(pkg['Cargo.lock']).hexdigest()
        else:
            assert not out.exists();r.update({'stock_package_verified':False,'no_output':True})
        rows.append(r);a.report.write_text(json.dumps({'scope':'Actual pinned official stock tool; source fixture compiled against exact official JDK25 classpath; normal player Rust launcher compiles resulting sources; no gameplay.', 'cases':rows},indent=2)+'\n');print(case,target,r['stock_package_verified'],flush=True)

def main():
    p=argparse.ArgumentParser();p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--cli',required=True,type=pathlib.Path);p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--report',required=True,type=pathlib.Path);p.add_argument('--exporter',type=pathlib.Path);p.add_argument('--oracle',type=pathlib.Path);p.add_argument('--old-generator',type=pathlib.Path);p.add_argument('--jdk',type=pathlib.Path);p.add_argument('--api-root',type=pathlib.Path);p.add_argument('--rustc',default='rustc');p.add_argument('--target',choices=PINS);p.add_argument('--stock-tool',type=pathlib.Path);p.add_argument('--case',action='append',choices=CASES,default=[]);a=p.parse_args()
    if a.stock_tool:stock(a)
    else:proof(a)
if __name__=='__main__':main()
