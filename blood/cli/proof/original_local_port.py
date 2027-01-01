"""Exact original Rust CLI local-port result vs actual native frontend and native original project generator."""
import hashlib,io,json,os,tempfile,zipfile,pathlib

def compare_local_port(work,rust,blood,generator,files,projects,known,log,run):
 def source_jar(id,license):
  b=io.BytesIO()
  with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
   z.writestr('fabric.mod.json',json.dumps({'schemaVersion':1,'id':id,'name':'Local Example','version':'1.2.3','license':license,'authors':['Author Name'],'description':'Synthetic local fixture','environment':'client'}))
   z.writestr(f'assets/{id}/lang/en_us.json',json.dumps({f'key.{id}.open':'Open',f'key.category.{id}':'Fixture','a':'A'}))
   z.writestr('LICENSE','Synthetic license text; the declared license above controls.')
   z.writestr('LICENCE_more.txt','Additional notice.')
  return b.getvalue()
 files['local-rich']=source_jar('local-rich','MIT');files['local-private']=source_jar('local-private','LicenseRef-Custom')
 env=os.environ|{'HOPPER_BLOOD_NATIVE_PORT':'local','HOPPER_BLOOD_GENERATOR_BIN':str(generator.resolve()),'HOPPER_BLOOD_CORE_DATA_DIR':str(work/'core/data')}
 rows=[];actual=[]
 with tempfile.TemporaryDirectory(dir=work,prefix='original-local-port-') as td:
  w=pathlib.Path(td);jars=w/'jars';jars.mkdir()
  for name,body in files.items():(jars/(name+'.jar')).write_bytes(body)
  def inventory(root):return {str(p.relative_to(root)):p.read_bytes() for p in root.rglob('*') if p.is_file()} if root.is_dir() else {}
  def case(label,target,opts=(),answer='n\n',expected=0,same=None,prior=False):
   if same:projects['same-id']['license']['id']=same
   ro=w/('rust-'+label);bo=w/('blood-'+label)
   if prior:
    for p in (ro,bo):p.mkdir();(p/'preserve.txt').write_text('existing user file')
   options=['--library',str(work/'library'),*opts]
   log.clear();r=run([rust,'port',target,'--out',ro,*options],cwd=work,env=env,input=answer);rr=list(log)
   log.clear();b=run([blood,'port',target,'--out',bo,*options],cwd=work,env=env,input=answer);br=list(log)
   normalize=lambda text:text.replace(str(ro),'[OUTPUT]').replace(str(bo),'[OUTPUT]')
   rt,bt=normalize(r.stdout),normalize(b.stdout);re,be=normalize(r.stderr),normalize(b.stderr)
   ai,bi=inventory(ro),inventory(bo);same_files=ai==bi;matches=r.returncode==b.returncode==expected and rt==bt and re==be and rr==br and same_files and ((ro.is_dir() and bo.is_dir() and bool(bi)) if expected==0 else (prior or (not bo.exists() and not ro.exists())))
   row={'case':label,'pass':matches,'exit_equal':r.returncode==b.returncode,'stdout_bytes_equal':rt==bt,'stderr_bytes_equal':re==be,'request_paths_equal':rr==br,'project_member_bytes_equal':same_files,'files':len(bi),'native_status':b.returncode}
   if expected==0:
    actual.append((label,bo));row['source_project_not_package']=bool('README.md' in bi and 'Cargo.toml' in bi and 'src/lib.rs' in bi and not any(n.endswith(('.hmod','.smod')) for n in bi));row['pass'] &= row['source_project_not_package']
   if 'private' in label and expected==0:row['pass'] &= set(bi)=={'Cargo.toml','sunrise-mod.toml' if 'sunrise' in label else 'horizon-mod.toml','src/lib.rs','README.md','PORTING.md','AGENTS.md','CLAUDE.md','.gitignore'}
   if not row['pass']:
    row['details']={'rust':[r.returncode,rt[:3000],re[:800]],'native':[b.returncode,bt[:3000],be[:800]],'request_paths':[rr,br],'different_files':[n for n in sorted(set(ai)|set(bi)) if ai.get(n)!=bi.get(n)]}
    row['first_file_difference']=next(({'name':n,'rust':ai.get(n,b'').decode('utf8','replace')[:3000],'native':bi.get(n,b'').decode('utf8','replace')[:3000]} for n in sorted(set(ai)|set(bi)) if ai.get(n)!=bi.get(n)),None)
   rows.append(row)
  case('unknown-no',jars/'empty.jar',['--license','MIT'],expected=1)
  case('unknown-question-yes',jars/'empty.jar',['--license','MIT'],answer=' Y \n')
  case('unknown-yes-flag',jars/'empty.jar',['--license','MIT','--yes'])
  case('same-license-flag',jars/'warn.jar',['--license','MIT','--yes'],same='MIT')
  case('same-other-license-no',jars/'warn.jar',['--license','MIT','--yes'],same='ARR',expected=1)
  case('same-other-license-confirm',jars/'warn.jar',['--license','MIT','--yes'],same='ARR',answer='y\n')
  case('local-game-unused',jars/'empty.jar',['--license','MIT','--yes','--game','26.3'])
  case('rich-horizon',jars/'local-rich.jar',['--license','MIT','--yes'])
  case('rich-sunrise',jars/'local-rich.jar',['--license','MIT','--yes','--target','sunrise'])
  case('rich-historical-horizon',jars/'local-rich.jar',['--license','MIT','--yes','--build','c666da0'])
  case('private-horizon',jars/'local-private.jar',['--license','LicenseRef-Custom','--private','--yes'])
  case('private-sunrise',jars/'local-private.jar',['--license','LicenseRef-Custom','--private','--yes','--target','sunrise'])
  case('private-not-authorized',jars/'local-private.jar',['--license','LicenseRef-Custom','--yes'],expected=1)
  case('code-horizon',jars/'code.jar',['--license','MIT','--yes'])
  case('code-sunrise',jars/'code.jar',['--license','MIT','--yes','--target','sunrise','--json'])
  case('closed-embedded',jars/'closed.jar',['--license','MIT','--yes'],expected=1)
  case('closed-published',jars/'arr.jar',['--license','MIT','--yes'],expected=1)
  case('license-unknown',jars/'empty.jar',['--yes'],expected=1)
  case('existing-output',jars/'empty.jar',['--license','MIT','--yes'],prior=True,expected=1)
  case('bad-build',jars/'empty.jar',['--license','MIT','--yes','--build','not-a-build'],expected=1)
  case('missing-file',jars/'missing.jar',['--yes'],expected=1)
  for label,target in [('known-published-refused',jars/'data.jar'),('remote-outside-local-route','data')]:
   bo=w/label;log.clear();b=run([blood,'port',target,'--out',bo,'--library',str(work/'library'),'--license','MIT','--yes'],cwd=work,env=env,input='y\n')
   rows.append({'case':label,'pass':b.returncode==1 and not bo.exists() and 'explicit Rust compatibility' in b.stderr,'deliberate_scope_refusal':True,'native_status':b.returncode,'requests':list(log)})
  if actual:
   # Real previously emitted source project as base; mocks ONLY prove denial.
   ref=next((path for label,path in actual if label=='rich-horizon' and (path/'README.md').is_file()),None)
   if ref:
    good=inventory(ref);mods=[('no-artifact',None),('unsafe-path',dict(good)|{'../outside':b'no'}),('unexpected-build-script',dict(good)|{'build.rs':b'fn main() {}'}),('wrong-pin',dict(good)|{'horizon-mod.toml':good['horizon-mod.toml'].replace(b'b7fad5b4222906033b3a3621924169e9256b1eee',b'0'*40)}),('wrong-root',dict(good)),('altered-cargo',dict(good)|{'Cargo.toml':good['Cargo.toml']+b'\n[build-dependencies]\nevil=\"1\"\n'}),('empty-rust',dict(good)|{'src/lib.rs':b''})]
    for label,members in mods:
     fake=w/'fake-provider';candidate=w/(label+'.zip');bo=w/('guard-'+label)
     if members is None:fake.write_text('#!/bin/sh\nexit 0\n')
     else:
      with zipfile.ZipFile(candidate,'w') as z:
       root='wrong_id' if label=='wrong-root' else 'local_rich'
       for n,v in members.items():z.writestr(root+'/'+n,v)
      fake.write_text('#!/usr/bin/env python3\nimport shutil,sys\nshutil.copyfile('+repr(str(candidate))+',sys.argv[-1])\n')
     fake.chmod(0o700)
     x=run([blood,'port',jars/'local-rich.jar','--out',bo,'--library',str(work/'library'),'--license','MIT','--yes'],cwd=work,env=env|{'HOPPER_BLOOD_GENERATOR_BIN':str(fake)},input='y\n')
     rows.append({'case':label,'pass':x.returncode!=0 and not bo.exists() and 'Wrote ' not in x.stdout,'artifact_guard':True,'diagnostic':x.stderr[-250:]})
 return {'pass':all(row['pass'] for row in rows),'cases':len(rows),'exact_cases':sum(bool(r.get('pass') and 'project_member_bytes_equal' in r)for r in rows),'actual_project_generations':sum(bool(r.get('pass') and r.get('source_project_not_package'))for r in rows),'rows':rows,'boundary':'Actual original Rust port command and actual native upstream project generator; local unverified input only, no source repository lookup, .hmod/.smod, SDK compile, install or gameplay claim. Fake providers only test refusal.'}
