#!/usr/bin/env python3
"""Adversarial process/atomic-publication checks, plus optional real verified generator route."""
import argparse, hashlib, json, os, pathlib, subprocess, tempfile, zipfile
p=argparse.ArgumentParser();p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--generator',type=pathlib.Path);p.add_argument('--case',type=pathlib.Path,action='append',default=[],help='JSON with target,analysis,jar,jar_sha512,modrinth_url,source,source_sha512,source_url');p.add_argument('--refusal-case',type=pathlib.Path,action='append',default=[],help='Actual generator fixture expected to be refused');a=p.parse_args()
suite=[];success=[];refusals=[]
def sha(path):return hashlib.sha512(path.read_bytes()).hexdigest()
def invoke(verb,target,analysis,jar,jar_sha,mod_url,source,source_sha,source_url,name,backend,env={}):
 return subprocess.run([str(a.blood.resolve()),verb,target,str(analysis),str(jar),jar_sha,mod_url,str(source),source_sha,source_url,str(name)],env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(backend.resolve())}|env,capture_output=True,text=True,timeout=180)
def artifacts(base):return [base.with_name(base.name+s) for s in ['.hmod','.smod','.starter.zip']]
with tempfile.TemporaryDirectory(prefix='hopper-autoport-front-') as t:
 w=pathlib.Path(t);jar=w/'original.jar';source=w/'source.zip';analysis=w/'analysis.zip'
 jar.write_bytes(b'local test input, not an actual published JAR')
 source.write_bytes(b'local test input, not authorized Java source')
 analysis.write_bytes(b'local test input, not a real analysis export')
 digest=sha(jar);srcdigest=sha(source);url='https://modrinth.com/mod/demo';srcurl='https://github.com/example/demo'
 mock=w/'mock-generator.py';marker=w/'backend-called'
 mock.write_text('''#!/usr/bin/env python3
import os,sys,pathlib,zipfile
marker=pathlib.Path(os.environ['MOCK_MARKER']);marker.write_text('called')
mode=os.environ['MOCK_MODE'];base=pathlib.Path(sys.argv[-1]);target=sys.argv[2];suffix='.hmod' if target=='horizon' else '.smod'
if mode=='false-success':sys.exit(0)
if mode=='bad-bytes':base.with_name(base.name+suffix).write_bytes(b'not a zip');sys.exit(0)
if mode=='starter':base.with_name(base.name+'.starter.zip').write_bytes(b'not a completed package');sys.exit(0)
if mode=='wrong-target':base.with_name(base.name+('.smod' if suffix=='.hmod' else '.hmod')).write_bytes(b'wrong suffix');sys.exit(0)
if mode=='nonzero-output':base.with_name(base.name+suffix).write_bytes(b'failed output');sys.exit(3)
if mode=='no-certificate':
 with zipfile.ZipFile(base.with_name(base.name+suffix),'w') as z:z.writestr('src/lib.rs','fn wrong(){}');z.writestr('Cargo.toml','[package]');z.writestr(target+'-mod.toml','[native]')
 sys.exit(0)
if mode=='symlink':base.with_name(base.name+suffix).symlink_to('/dev/null');sys.exit(0)
sys.exit(4)
''')
 mock.chmod(0o700)
 for name,mode,which,change in [('unknown target','false-success','other',None),('invalid digest','false-success','horizon',{'jar_sha':'x'}),('bad jar digest','false-success','horizon',{'jar_sha':'0'*128}),('bad source digest','false-success','horizon',{'source_sha':'0'*128}),('noncanonical modrinth URL','false-success','horizon',{'mod_url':'https://modrinth.com/mod/demo/'}),('noncanonical github URL','false-success','horizon',{'source_url':'https://github.com/example/demo/tree/main'}),('existing horizon output','false-success','horizon',{'existing':'.hmod'}),('existing other-target output','false-success','sunrise',{'existing':'.hmod'}),('success with no output','false-success','horizon',None),('invalid bytes','bad-bytes','horizon',None),('wrong target suffix','wrong-target','sunrise',None),('incomplete starter','starter','horizon',None),('backend nonzero with partial output','nonzero-output','sunrise',None),('missing certificate','no-certificate','horizon',None),('symlink output','symlink','horizon',None)]:
  opt=change or {};base=w/f'case{len(suite)}';marker.unlink(missing_ok=True);out=None
  if 'existing' in opt:out=base.with_name(base.name+opt['existing']);out.write_bytes(b'existing')
  ans=invoke('autoport-source',which,analysis,jar,opt.get('jar_sha',digest),opt.get('mod_url',url),source,opt.get('source_sha',srcdigest),opt.get('source_url',srcurl),base,mock,{'MOCK_MODE':mode,'MOCK_MARKER':str(marker)})
  paths=[x for x in artifacts(base) if x.exists() or x.is_symlink()];preflight=(change is not None or which=='other')
  pass_=ans.returncode!=0 and 'Verified supported' not in ans.stdout and 'Verified emitted' not in ans.stdout and marker.exists()!=preflight and (paths==[out] and out.read_bytes()==b'existing' if out else not paths)
  suite.append({'case':name,'pass':pass_,'backend_called':marker.exists(),'returncode':ans.returncode,'final_artifact':bool(paths),'stderr':ans.stderr.strip()[-300:]})
 if a.generator:
  assert a.case,'actual generator proof needs at least one certified fixture JSON'
  for case in a.case:
   q=json.loads(case.read_text());base=w/('verified-'+case.stem);src=case.parent
   f=lambda k: (src/q[k]).resolve()
   target=q['target'];suffix='.hmod' if target=='horizon' else '.smod'
   args=(target,f('analysis'),f('jar'),q['jar_sha512'],q['modrinth_url'],f('source'),q['source_sha512'],q['source_url'])
   res=invoke('autoport-source',*args,base,a.generator)
   out=base.with_name(base.name+suffix)
   direct=w/('direct-'+case.stem)
   d=subprocess.run([str(a.generator.resolve()),'autoport-source',*map(str,args),str(direct)],capture_output=True,text=True,timeout=180)
   original=direct.with_name(direct.name+suffix)
   cert={}
   if out.is_file():
    with zipfile.ZipFile(out) as z:cert=json.loads(z.read('NOTICE-AUTOPORT.json'))
   match=out.is_file() and original.is_file() and out.read_bytes()==original.read_bytes()
   passed=res.returncode==d.returncode==0 and match and cert.get('target')==target and cert.get('complete') is True and cert.get('sdk_compilation_verified') is False and 'official Rust launcher must still compile' in res.stdout
   before=out.read_bytes() if out.is_file() else None
   again=invoke('autoport',*args,base,a.generator)
   no_overwrite=again.returncode!=0 and before is not None and out.read_bytes()==before
   success.append({'case':case.stem,'target':target,'pass':passed and no_overwrite,'bytes_equal_to_actual_generator':match,'certificate':cert,'no_overwrite':no_overwrite,'native_stdout':res.stdout,'native_stderr':res.stderr,'generator_stderr':d.stderr})
  for qfile in a.refusal_case:
   q=json.loads(qfile.read_text());src=qfile.parent;f=lambda k:(src/q[k]).resolve()
   target=q['target'];base=w/('refused-'+qfile.stem)
   args=(target,f('analysis'),f('jar'),q['jar_sha512'],q['modrinth_url'],f('source'),q['source_sha512'],q['source_url'])
   x=invoke('autoport-source',*args,base,a.generator)
   ref=base.with_name(base.name+'-direct')
   y=subprocess.run([str(a.generator.resolve()),'autoport-source',*map(str,args),str(ref)],capture_output=True,text=True,timeout=180)
   absent=not any(p.exists() or p.is_symlink() for p in artifacts(base)+artifacts(ref))
   passed=x.returncode!=0 and y.returncode!=0 and absent and 'Verified supported' not in x.stdout and 'Verified emitted' not in x.stdout
   refusals.append({'case':qfile.stem,'target':target,'pass':passed,'no_artifact':absent,'native_stderr':x.stderr,'generator_stderr':y.stderr})
result={'pass':all(r['pass'] for r in suite) and all(r['pass'] for r in success) and all(r['pass'] for r in refusals),'actual_generator_refusals':len(refusals),'passed_actual_generator_refusals':sum(r['pass'] for r in refusals),'real_refusals':refusals,'guard_cases':len(suite),'passed_guards':sum(r['pass'] for r in suite),'actual_generator_cases':len(success),'actual_generator_passed':sum(r['pass'] for r in success),'guards':suite,'real_generator':success,'boundary':'Mock backends exercise refusal and atomic staging only. No mock is treated as a successful port; positive source packaging is checked with the actual separately pinned generator.'}
a.out.write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items()if k not in ('guards','real_generator','real_refusals')});assert result['pass']
