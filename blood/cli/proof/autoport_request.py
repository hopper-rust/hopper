#!/usr/bin/env python3
"""Actual offline capture preparation + two-target doctor, optional actual official request build."""
import argparse,copy,hashlib,json,os,pathlib,subprocess,tempfile,zipfile
p=argparse.ArgumentParser()
for k in ['blood','generator','library','sunrise-tool','horizon-tool','sunrise-case','horizon-case','out','work']:
 p.add_argument('--'+k,type=pathlib.Path,required=True)
p.add_argument('--stock-targets',choices=['none','sunrise','horizon','both'],default='none')
p.add_argument('--preserve',type=pathlib.Path)
a=p.parse_args();sha=lambda f,kind:hashlib.new(kind,pathlib.Path(f).read_bytes()).hexdigest()
env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())}
def invoke(*words,env_override=None):
 return subprocess.run([str(a.blood.resolve()),*map(str,words)],capture_output=True,text=True,env=env if env_override is None else env_override,timeout=2400)
def case(file,tool):
 q=json.loads(file.read_text());return {'target':q['target'],'jar':q['jar'],'jar_sha512':q['jar_sha512'],'source':q['source'],'source_sha512':q['source_sha512'],'capture':q['capture'],'capture_sha512':q['capture_sha512'],'stock_tool':str(tool.resolve()),'stock_tool_sha256':sha(tool,'sha256'),'output_base':'output/'+q['target']}
a.work.mkdir(exist_ok=True,parents=True)
with tempfile.TemporaryDirectory(prefix='request-proof-',dir=a.work) as td:
 w=pathlib.Path(td);(w/'output').mkdir();jobs=[case(a.horizon_case,a.horizon_tool),case(a.sunrise_case,a.sunrise_tool)]
 capture=[];guards=[];stock=[]
 for job in jobs:
  c=json.loads(pathlib.Path(job['capture']).read_text());target=job['target'];project=w/(target+'-project.json');version=w/(target+'-version.json');dest=w/(target+'-capture.json')
  project.write_text(json.dumps(c['project']));version.write_text(json.dumps(c['version']))
  args=['prepare-capture',project,version,c['source']['repo'],'tag' if c['source']['ref']['tag'] else 'branch',c['source']['ref']['name'],dest,'--source-mit']
  r=invoke(*args);dig=sha(dest,'sha512');equal=json.loads(dest.read_text())==c
  before=dest.read_bytes();again=invoke(*args);no_overwrite=again.returncode!=0 and dest.read_bytes()==before
  passed=r.returncode==0 and equal and dig in r.stdout and 'Observed SHA-512' in r.stdout and 'No live lookup' in r.stdout and no_overwrite
  capture.append({'target':target,'pass':passed,'parsed_capture_identical':equal,'observed_digest_not_trust_claim':dig in r.stdout and 'Independently establish' in r.stdout,'no_overwrite':no_overwrite})
  assert passed,(r.stdout,r.stderr)
  # Controlled fixtures: independent digest calculation with known authorized
  # source metadata; production preparation does not auto-authorize digest.
  job['capture']=dest.name;job['capture_sha512']=dig
  dest2=w/(target+'-would-overwrite.json')
  bad=invoke(*args[:-2],dest2);guards.append({'case':target+' capture missing source assertion','pass':bad.returncode!=0 and not dest2.exists()})
  bad=invoke('prepare-capture',project,version,'https://github.com/other/repo','tag','v1',dest2,'--source-mit')
  guards.append({'case':target+' capture foreign source','pass':bad.returncode!=0 and not dest2.exists()})
  raw=version.read_text();version.write_text(raw.replace('{','{"project_id":"foreign",',1));bad=invoke('prepare-capture',project,version,c['source']['repo'],'tag','v1',dest2,'--source-mit')
  guards.append({'case':target+' duplicate capture metadata field','pass':bad.returncode!=0 and not dest2.exists()})
  version.write_text(raw)
 req={'schema':1,'library':str(a.library.resolve()),'jobs':jobs};request=w/'request.json';request.write_text(json.dumps(req,indent=2))
 marker=w/'ran-generator';fake=w/'never-call';fake.write_text(f'#!/bin/sh\ntouch "{marker}"\nexit 3\n');fake.chmod(0o700)
 # Real exporter preflight for both game-specific inputs. A sentinel regular
 # generator makes an accidental process invocation independently detectable.
 r=invoke('autoport-doctor',request,env_override=env|{'HOPPER_BLOOD_GENERATOR_BIN':str(fake)})
 if r.returncode:raise RuntimeError(r.stderr)
 doc=json.loads(r.stdout)
 doctor=(doc['ready_for_attempt'] and doc['doctor_only'] and not doc['stock_tool_executed'] and not doc['publication_verified'] and not doc['gameplay_verified'] and len(doc['jobs'])==2 and all(x['input_preflight'] and not x['remote_lookup'] and x['source_files']>0 for x in doc['jobs']) and not marker.exists() and not list((w/'output').iterdir()))
 assert doctor,r.stdout
 def denied(label,edited,mode='autoport-request',override=None):
  q=w/'mutated.json';q.write_text(edited if isinstance(edited,str) else json.dumps(edited));x=invoke(mode,q,env_override=override or env|{'HOPPER_BLOOD_GENERATOR_BIN':str(fake)})
  guards.append({'case':label,'pass':x.returncode!=0 and not marker.exists() and not list((w/'output').iterdir()) and 'Stock-verified' not in x.stdout,'diagnostic':x.stderr.strip()[-250:]})
 changed=lambda field,val,index=1:{**req,'jobs':[job|({field:val} if i==index else {}) for i,job in enumerate(jobs)]}
 denied('unknown job field',changed('unknown',1))
 denied('wrong schema',req|{'schema':2})
 denied('duplicate schema field',json.dumps(req).replace('"schema": 1','"schema":1,"schema":1'))
 denied('trailing document',json.dumps(req)+' null')
 denied('duplicate target',changed('target','horizon'))
 denied('duplicate output base',changed('output_base',jobs[0]['output_base']))
 denied('second target corrupt JAR digest stops before first build',changed('jar_sha512','0'*128))
 denied('second target corrupt source digest stops before first build',changed('source_sha512','0'*128))
 denied('second target corrupt capture digest stops before first build',changed('capture_sha512','0'*128))
 denied('second target corrupt tool digest stops before first build',changed('stock_tool_sha256','0'*64))
 denied('missing output parent',changed('output_base','missing/sunrise'))
 denied('missing generator env',req,override={k:v for k,v in env.items() if k!='HOPPER_BLOOD_GENERATOR_BIN'})
 denied('self as generator',req,override=env|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.blood.resolve())})
 symlink=w/'capture-link.json';symlink.symlink_to(w/jobs[1]['capture']);denied('final-component capture symlink',changed('capture',symlink.name))
 prior=w/'output'/'sunrise.smod';prior.write_bytes(b'existing')
 x=invoke('autoport-request',request,env_override=env|{'HOPPER_BLOOD_GENERATOR_BIN':str(fake)})
 guards.append({'case':'existing target artifact retained and other target not built','pass':x.returncode!=0 and prior.read_bytes()==b'existing' and list((w/'output').iterdir())==[prior] and not marker.exists()});prior.unlink()
 # Only real requested stock jobs constitute positive package evidence.
 if a.stock_targets!='none':
  run=[job for job in jobs if a.stock_targets=='both' or job['target']==a.stock_targets];request.write_text(json.dumps(req|{'jobs':run}))
  x=invoke('autoport-request',request)
  if x.returncode:raise RuntimeError(x.stdout+'\n'+x.stderr)
  for job in run:
   target=job['target'];suffix='.hmod' if target=='horizon' else '.smod';out=w/(job['output_base']+suffix)
   with zipfile.ZipFile(out) as z:
    names=set(z.namelist());cert=json.loads(z.read('NOTICE-AUTOPORT.json'));uses=json.loads(z.read('uses.json'));notice=z.read('NOTICE-Port.txt').decode()
   extra={'uses.json'}|({'Cargo.lock'} if target=='horizon' else set());expected={target+'-mod.toml','Cargo.toml','src/lib.rs','LICENSE','NOTICE-Source-MIT.txt','NOTICE-Hopper.txt','NOTICE-Port.txt','NOTICE-AUTOPORT.json','README.md'}|extra
   pin='b7fad5b4222906033b3a3621924169e9256b1eee' if target=='horizon' else '814d486a73389a36d02a4e5b1e04e43edd13a439'
   tool=job['stock_tool'];fit=subprocess.run([tool,target+'-mod','fits' if target=='horizon' else 'check',str(out),'--build',pin],capture_output=True,text=True,timeout=180)
   passed=names==expected and cert['target']==target and cert['complete'] and uses['made_for']==pin and job['capture_sha512'] in notice and fit.returncode==0 and f'Stock-verified {target}' in x.stdout
   stock.append({'target':target,'pass':passed,'stock_package_sha256':sha(out,'sha256'),'stock_fit_exit':fit.returncode,'embedded_binary_count':0,'member_count':len(names),'official_metadata':sorted(extra),'certificate':cert['certification'],'gameplay_verified':False})
   if a.preserve and passed:
    a.preserve.mkdir(exist_ok=True,parents=True);(a.preserve/(target+suffix)).write_bytes(out.read_bytes())
  expected={w/(j['output_base']+('.hmod' if j['target']=='horizon' else '.smod'))for j in run}
  assert set((w/'output').iterdir())==expected
  assert f'Request complete: {len(run)}' in x.stdout
  before={path:path.read_bytes() for path in expected};repeat=invoke('autoport-request',request)
  guards.append({'case':'successful request no-overwrite','pass':repeat.returncode!=0 and all(path.read_bytes()==data for path,data in before.items())})
 result={'pass':doctor and all(q['pass'] for q in capture+guards+stock),'actual_capture_cases':capture,'doctor_both_targets_without_generator_or_stock_execution':doctor,'doctor_report':doc,'guards':guards,'actual_official_package_cases':stock,'boundary':'Local captured fixture metadata; no live lookup, user trust is not inferred from a hash, doctor does not certify source completeness or tool readiness. Multi-target publication is not one transaction.'}
 a.out.write_text(json.dumps(result,indent=2)+'\n');print({'pass':result['pass'],'capture':len(capture),'guards':len(guards),'stock':len(stock)});assert result['pass']
