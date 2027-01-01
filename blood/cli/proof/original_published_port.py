"""Actual original published/known-local port versus actual native starter generator, private loopback HTTP only."""
import hashlib,json,os,tempfile,zipfile,pathlib

def compare_published_port(work,rust,blood,generator,files,projects,versions,known,version,project,log,run):
 env=os.environ|{'HOPPER_BLOOD_NATIVE_PORT':'published','HOPPER_BLOOD_GENERATOR_BIN':str(generator.resolve()),'HOPPER_BLOOD_CORE_DATA_DIR':str(work/'core/data')}
 rows=[];actual=[]
 with tempfile.TemporaryDirectory(dir=work,prefix='original-published-port-') as td:
  w=pathlib.Path(td);jars=w/'jars';jars.mkdir()
  for name,body in files.items():(jars/(name+'.jar')).write_bytes(body)
  inventory=lambda root:{str(p.relative_to(root)):p.read_bytes() for p in root.rglob('*') if p.is_file()} if root.is_dir() else {}
  def case(label,target,opts=(),expected=0,prior=False):
   ro=w/('rust-'+label);bo=w/('blood-'+label)
   if prior:
    for p in (ro,bo):p.mkdir();(p/'preserve.txt').write_text('existing user file')
   options=['--library',str(work/'library'),*opts]
   log.clear();r=run([rust,'port',target,'--out',ro,*options],cwd=work,env=env,input='n\n');rr=list(log)
   log.clear();b=run([blood,'port',target,'--out',bo,*options],cwd=work,env=env,input='n\n');br=list(log)
   normalize=lambda text:text.replace(str(ro),'[OUTPUT]').replace(str(bo),'[OUTPUT]')
   rt,bt=normalize(r.stdout),normalize(b.stdout);re,be=normalize(r.stderr),normalize(b.stderr)
   ai,bi=inventory(ro),inventory(bo);match=r.returncode==b.returncode==expected and rt==bt and re==be and rr==br and ai==bi and ((ro.is_dir() and bo.is_dir() and bool(bi)) if expected==0 else (prior or (not bo.exists() and not ro.exists())))
   row={'case':label,'pass':match,'exit_equal':r.returncode==b.returncode,'stdout_bytes_equal':rt==bt,'stderr_bytes_equal':re==be,'request_paths_equal':rr==br,'project_member_bytes_equal':ai==bi,'files':len(bi),'native_status':b.returncode}
   if expected==0:
    actual.append((label,bo));target_name='sunrise' if '--target' in opts and opts[opts.index('--target')+1]=='sunrise' else 'horizon'
    manifest=bi.get(target_name+'-mod.toml',b'').decode('utf8','replace')
    row['published_external_jar_reference']='[[jar]]' in manifest
    row['source_project_not_package']=bool('README.md' in bi and 'Cargo.toml' in bi and 'src/lib.rs' in bi and not any(n.endswith(('.hmod','.smod')) for n in bi));row['pass'] &= row['source_project_not_package']
    if 'private' in label:
     row['private_no_copy']=set(bi)=={'Cargo.toml',target_name+'-mod.toml','src/lib.rs','README.md','PORTING.md','AGENTS.md','CLAUDE.md','.gitignore'} and '[[jar]]' not in manifest;row['pass'] &= row['private_no_copy']
   if not row['pass']:
    row['details']={'rust':[r.returncode,rt[:3000],re[:800]],'native':[b.returncode,bt[:3000],be[:800]],'request_paths':[rr,br],'different_files':[n for n in sorted(set(ai)|set(bi)) if ai.get(n)!=bi.get(n)]}
    row['first_file_difference']=next(({'name':n,'rust':ai.get(n,b'').decode('utf8','replace')[:3000],'native':bi.get(n,b'').decode('utf8','replace')[:3000]}for n in sorted(set(ai)|set(bi))if ai.get(n)!=bi.get(n)),None)
   rows.append(row)
  for name in ['data','code','empty']:
   for t in ['horizon','sunrise']:case(f'remote-{name}-{t}',name,['--target',t])
  case('remote-data-latest-mismatched','data',['--build','newest'])
  case('remote-data-explicit-game','data',['--game','26.3','--target','sunrise'])
  case('local-known-ignored-license',jars/'data.jar',['--license','ARR'])
  case('local-known-game-ignored-sunrise',jars/'data.jar',['--game','26.4.1','--target','sunrise'])
  case('local-known-private',jars/'private.jar',['--private','--license','ARR'])
  case('remote-private-horizon','private',['--private'])
  case('remote-private-sunrise','private',['--private','--target','sunrise'])
  case('remote-private-not-requested','private',expected=1)
  case('remote-closed','arr',expected=1)
  case('local-known-closed',jars/'arr.jar',['--license','MIT'],expected=1)
  case('bad-build','data',['--build','invalid'],expected=1)
  case('output-exists','data',prior=True,expected=1)
  case('remote-missing','not-found',expected=1)
  for label,target,opts in [('remote-embedded-closed','closed',[]),('remote-embedded-mismatch','mismatch',[]),('unknown-local-scope',jars/'warn.jar',['--license','MIT'])]:
   bo=w/label;log.clear();b=run([blood,'port',target,'--out',bo,'--library',str(work/'library'),*opts],cwd=work,env=env,input='y\n')
   rows.append({'case':label,'pass':b.returncode==1 and not bo.exists(),'deliberate_guard_or_scope_refusal':True,'diagnostic':b.stderr[-200:]})
  # Private published input with a linked source must still never fetch it.
  projects['private']['source_url']='https://github.com/example/private-source'
  case('remote-private-linked-source','private',['--private','--target','sunrise'])
  del projects['private']['source_url']
  projects['data']['source_url']='https://github.com/example/public-source'
  bo=w/'source-scope';log.clear();x=run([blood,'port','data','--out',bo,'--library',str(work/'library')],cwd=work,env=env,input='y\n')
  rows.append({'case':'public-source-linked-boundary','pass':x.returncode==1 and not bo.exists() and 'source-linked' in x.stderr and not any('github' in req for req in log),'deliberate_guard_or_scope_refusal':True,'diagnostic':x.stderr.strip()})
  del projects['data']['source_url']
  ref=next((path for label,path in actual if label=='remote-data-horizon' and (path/'README.md').is_file()),None)
  if ref:
   original=inventory(ref);manifest=original['horizon-mod.toml'];expected_sha=hashlib.sha512(files['data']).hexdigest().encode();assert expected_sha in manifest
   mutations=[('published-wrong-hash',manifest.replace(expected_sha,b'0'*128)),('published-extra-resource-selector',manifest+b'take = ["assets/evil"]\n'),('published-omitted-reference',manifest.split(b'\n# The original\'s own files')[0]+b'\n')]
   for label,m in mutations:
    bo=w/label;fake=w/'fake-published-provider';z=w/(label+'.zip');d=original|{'horizon-mod.toml':m}
    with zipfile.ZipFile(z,'w') as out:
     for n,b in d.items():out.writestr('demo/'+n,b)
    fake.write_text('#!/usr/bin/env python3\nimport shutil,sys\nshutil.copyfile('+repr(str(z))+',sys.argv[-1])\n');fake.chmod(0o700)
    x=run([blood,'port','data','--out',bo,'--library',str(work/'library')],cwd=work,env=env|{'HOPPER_BLOOD_GENERATOR_BIN':str(fake)},input='y\n')
    rows.append({'case':label,'pass':x.returncode!=0 and not bo.exists() and 'Wrote ' not in x.stdout,'artifact_guard':True,'diagnostic':x.stderr[-250:]})
 return {'pass':all(r['pass'] for r in rows),'cases':len(rows),'strict_original_cases':sum(bool(r['pass'] and 'project_member_bytes_equal'in r) for r in rows),'actual_projects':sum(bool(r['pass'] and r.get('source_project_not_package'))for r in rows),'exact_project_files':sum(r.get('files',0)for r in rows if r['pass'] and r.get('source_project_not_package')),'rows':rows,'boundary':'Actual source-less/private published and known local original starter routes; fully verified JAR bytes and external selection. Public source-linked conversion is explicitly held out, not silently omitted. No package/SDK/gameplay claim.'}
