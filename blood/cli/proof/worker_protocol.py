"""Shared local-only comparisons for actual stdin/stdout worker binaries (see frontdoor.py)."""
import copy,hashlib,io,json,os,selectors,subprocess,tempfile,time,zipfile
from pathlib import Path

def compare_worker(work,rust,blood,files,projects,versions,version,project,log,run):
 # A corrupt outer .class still is evidence of the mod's *own code*, even though no class parsed.
 # Upstream derives bundled_maybe from that evidence, not from the numeric parsed-class count.
 inner=io.BytesIO()
 with zipfile.ZipFile(inner,'w') as z:z.writestr('note.txt','synthetic')
 payload=io.BytesIO()
 with zipfile.ZipFile(payload,'w') as z:
  z.writestr('fabric.mod.json',json.dumps({'id':'demo_dummy','name':'Demo Mod','license':'MIT','version':'1.0'}));z.writestr('demo/O.class',b'x');z.writestr('META-INF/jars/DemoMod-1.0-mod.jar',inner.getvalue())
 files['bundled']=payload.getvalue();projects['bundled']=project('bundled');versions['bundled']=[version('bundled')]
 store=tempfile.TemporaryDirectory(prefix='worker-artifacts-',dir=work);wd=Path(store.name)
 root=(wd/'worker-reports');root.mkdir(exist_ok=True,mode=0o700);root.chmod(0o700)
 rc=wd/'rust-worker-cache';bc=wd/'blood-worker-cache'
 rc.mkdir(exist_ok=True,mode=0o700);bc.mkdir(exist_ok=True,mode=0o700);rc.chmod(0o700);bc.chmod(0o700)
 # Remove only our own earlier synthetic outputs (never directory contents indiscriminately).
 for tag in ['data','code']:
  candidate=bc/'blood-full-v1'/(hashlib.sha512(files[tag]).hexdigest()+'.jar');candidate.unlink(missing_ok=True)
 for candidate in rc.glob('*/'+hashlib.sha512(files['data']).hexdigest()+'*'):candidate.unlink()
 rows=[];library=work/'library';env={k:v for k,v in os.environ.items() if k not in ('HOPPER_BLOOD_NATIVE_WORKER','HOPPER_RUST_BIN')};env['HOPPER_BLOOD_WORKER_REPORT_DIR']=str(root)
 def send(n,lic='MIT',vers=None,all=False):
  p=project(n,lic);p['game_versions']=['26.2','26.3']
  return {'slug':n,'project':p,'versions':vers,'all':all,'report':str(root/(n+'.json'))}
 old=version('data');old['game_versions']=['26.2']
 scenarios=[('no versions',send('data'),{'needs':'newest'}),('incomplete versions',send('data',vers=[old]),{'needs':'all'}),
   ('all versions none',send('data',vers=[],all=True),'error'),('type error as job answer',send('not-a-mod'), 'error'),
   ('closed before versions or cache',send('data','ARR',vers=versions['data']),{'done':'cant_port'}),
   ('fresh verified',send('data',vers=versions['data'],all=True),{'done':'fully_portable'}),
   ('verified cache hit',send('data',vers=versions['data'],all=True),{'done':'fully_portable'}),
   ('closed after cached',send('data','ARR',vers=versions['data']),{'done':'cant_port'}),
   ('class mapping',send('code',vers=versions['code'],all=True),'done'),('malformed outer and possibly owned bundled JAR',send('bundled',vers=versions['bundled'],all=True),'done'),
   ('missing file metadata',send('data',vers=[dict(versions['data'][0],files=[])],all=True),'error')]
 scenarios[3][1]['project']['project_type']='resourcepack'
 def call(exe,cache,j):
  path=Path(j['report']);path.unlink(missing_ok=True);log.clear()
  p=run([exe,'worker',cache,library],input=json.dumps(j)+'\n',cwd=work,env=env)
  return (p.returncode,p.stdout,p.stderr,path.read_bytes() if path.exists() else None,list(log))
 for key,j,expect in scenarios:
  a=call(rust,rc,j);b=call(blood,bc,j)
  parsed=json.loads(b[1]) if b[1] else {};out=(parsed==expect if isinstance(expect,dict) else expect in parsed)
  ok=out and a[:3]==b[:3] and a[3]==b[3] and a[4]==b[4] and a[0]==0
  row={'case':key,'pass':ok,'exit':b[0],'stdout_equal':a[1]==b[1],'stderr_equal':a[2]==b[2],'report_bytes_equal':a[3]==b[3],'requested':b[4],'written':bool(b[3]),'answer':parsed}
  if key=='malformed outer and possibly owned bundled JAR' and b[3]:
   scan=json.loads(b[3])['scan'];row['parsed_classes']=scan['classes'];row['bundled_maybe']=scan.get('bundled_maybe');row['pass'] &= row['bundled_maybe']==['DemoMod-1.0-mod.jar']
  if not row['pass']:row['details']={'rust':list(a[:3]),'blood':list(b[:3]),'rust_req':a[4],'rust_report':str(a[3])[:300],'blood_report':str(b[3])[:300]}
  rows.append(row)
 # Original startup creates a missing cache root. The native cache is
 # versioned separately, never reads the Rust slim+FNV cache, and only the
 # exact owner-controlled report root is authorized.
 missing=wd/'new-native/cache';p=run([blood,'worker',missing,library],input='',cwd=work,env=env)
 rows.append({'case':'ordinary worker startup creates missing cache tree','pass':p.returncode==0 and not p.stdout and (missing/'blood-full-v1').is_dir() and ((missing/'blood-full-v1').stat().st_mode&0o077)==0})
 root.chmod(0o755)
 j=send('data','ARR');a=call(rust,rc,j);b=call(blood,bc,j)
 rows.append({'case':'existing owner-controlled survey report dir','pass':a[:4]==b[:4] and b[0]==0 and json.loads(b[1])=={'done':'cant_port'}})
 root.chmod(0o700)
 cachefile=bc/'blood-full-v1'/(hashlib.sha512(files['data']).hexdigest()+'.jar')
 os.utime(cachefile,(1,1))
 j=send('data',vers=versions['data'],all=True);b=call(blood,bc,j)
 rows.append({'case':'verified cache touched at last use','pass':b[0]==0 and not b[4] and cachefile.stat().st_mtime>1})
 for tag,status in [('retry429',429),('retry503',503)]:
  files[tag]=files['data']+tag.encode();j=send(tag,vers=[version(tag)],all=True)
  a=call(rust,rc,j);b=call(blood,bc,j)
  rows.append({'case':f'retryable upstream status {status}','pass':a==b and json.loads(b[1])=={'error':f'Modrinth answered {status}'} and b[3] is None,'answer':json.loads(b[1]),'request_paths_equal':a[4]==b[4]})
 # A single long-lived process must flush each line before the sender submits the next.
 batch=[scenarios[0][1],scenarios[1][1],scenarios[4][1],scenarios[7][1]]
 observed=[]
 for exe,cache in [(rust,rc),(blood,bc)]:
  proc=subprocess.Popen([exe,'worker',cache,library],cwd=work,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
  sel=selectors.DefaultSelector();sel.register(proc.stdout,selectors.EVENT_READ);answers=[]
  try:
   for i,j in enumerate(batch):
    proc.stdin.write(json.dumps(j)+('\r\n' if i==1 else '\n'));proc.stdin.flush()
    if not sel.select(15):raise AssertionError('worker did not emit the answer before EOF')
    answers.append(proc.stdout.readline());time.sleep(.04)
   proc.stdin.close();code=proc.wait(timeout=15);observed.append([answers,code,proc.stderr.read()])
  finally:
   if proc.poll() is None:proc.kill()
   sel.close()
 rows.append({'case':'interactive streaming, CRLF, flush before EOF','pass':observed[0]==observed[1] and observed[0][1]==0,'answers':observed[1][0]})
 # Last correctly formed job with no trailing newline; malformed input is a process failure, not a bogus job answer.
 for label,body in [('unterminated final valid job',json.dumps(batch[0])),('bad JSON input','{}\n')]:
  a=run([rust,'worker',rc,library],input=body,cwd=work,env=env);b=run([blood,'worker',bc,library],input=body,cwd=work,env=env)
  if label=='bad JSON input':ok=a.returncode==b.returncode==1 and not a.stdout and not b.stdout and "a job that can't be read:" in a.stderr and "a job that can't be read:" in b.stderr
  else:ok=a.returncode==b.returncode==0 and a.stdout==b.stdout and not b.stderr
  rows.append({'case':label,'pass':ok,'native_exit':b.returncode,'stdout_equal':a.stdout==b.stdout,'stderr_byte_equal':a.stderr==b.stderr})
 # Do not let untrusted job contents choose an unrelated output; Rust's broader paths are intentionally not reproduced.
 outside=wd/'out-of-root.json';outside.write_text('untouched');j=send('data','ARR');j['report']=str(outside);p=run([blood,'worker',bc,library],input=json.dumps(j)+'\n',cwd=work,env=env)
 rows.append({'case':'outside-root guarded','pass':p.returncode==0 and 'error' in json.loads(p.stdout) and outside.read_text()=='untouched'})
 linked=root/'linked.json';linked.unlink(missing_ok=True);linked.symlink_to(outside);j['report']=str(linked);p=run([blood,'worker',bc,library],input=json.dumps(j)+'\n',cwd=work,env=env)
 rows.append({'case':'symlink guarded','pass':p.returncode==0 and 'error' in json.loads(p.stdout) and linked.is_symlink() and outside.read_text()=='untouched'})
 # Poison only our own verified full-file cache fixture, then check that it is not trusted.
 cachefile=bc/'blood-full-v1'/(hashlib.sha512(files['data']).hexdigest()+'.jar');cachefile.write_bytes(b'?'*len(files['data']));j=send('data',vers=versions['data'],all=True);b=call(blood,bc,j)
 rows.append({'case':'tampered native SHA-512 cache is not used','pass':b[0]==0 and json.loads(b[1])=={'done':'fully_portable'} and len(b[4])==1 and cachefile.read_bytes()==files['data'],'requests':b[4]})
 # Terminate a real worker while its HTTP request is in flight. Original
 # process semantics are not assumed to kill grandchildren; the strengthened
 # native design makes late final publication impossible without the supervisor.
 files['cancel-worker']=files['data']+b'cancel worker';j=send('cancel-worker',vers=[version('cancel-worker')],all=True)
 dest=Path(j['report']);dest.write_bytes(b'prior report');log.clear()
 proc=subprocess.Popen([blood,'worker',bc,library],cwd=work,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 proc.stdin.write(json.dumps(j)+'\n');proc.stdin.flush()
 started=time.monotonic()
 while not any('cancel-worker.jar' in req for req in log) and time.monotonic()-started<10:time.sleep(.02)
 reached=any('cancel-worker.jar' in req for req in log)
 proc.terminate();proc.wait(timeout=10);proc.stdin.close()
 time.sleep(2.4)
 rows.append({'case':'cancel in-flight job preserves prior final report','pass':reached and dest.read_bytes()==b'prior report' and not proc.stdout.read(),'reached_real_transport':reached,'prior_report_unmodified':dest.read_bytes()==b'prior report'})
 dest.unlink()
 # Scale only the supervisor deadline in another private proof build. The native child
 # blocks in a real allowed API/CDN response; the ORIGINAL production release budget is 300 s.
 # Neither stdin sitting between jobs nor the final valid next process is terminated.
 rs=work/'blood/cli/front_worker.blood';original=rs.read_text();needle='const MAX_JOB_NS:u64=300u64*1000000000u64'
 assert original.count(needle)==1
 slow=work/'worker-deadline-proof';rs.write_text(original.replace(needle,'const MAX_JOB_NS:u64=400u64*1000000u64'))
 try:
  pp=run(['blood','--frozen','build','hopper.cli.main','--release','-o',slow],cwd=work/'blood',timeout=300);assert pp.returncode==0,(pp.stdout,pp.stderr)
  # First verify that time spent waiting for a job does not trip its per-job deadline.
  proc=subprocess.Popen([slow,'worker',bc,library],cwd=work,env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True);time.sleep(.7)
  idle_ok=proc.poll() is None;proc.stdin.close();idle_ok &= proc.wait(timeout=5)==0
  # Our test HTTP dispatcher pauses for this single synthetic path. Nobody reaches the public network.
  files['slow-worker']=files['data'];j=send('slow-worker',vers=[version('slow-worker')],all=True)
  # Force a real miss in the full-file cache by using a different yet valid JAR body.
  files['slow-worker'] += b'padding';j['versions']=[version('slow-worker')]
  t=time.monotonic();p=run([slow,'worker',bc,library],input=json.dumps(j)+'\n',cwd=work,env=env,timeout=12);elapsed=time.monotonic()-t
  rows.append({'case':'real child deadline and idle worker','pass':idle_ok and p.returncode==124 and not p.stdout and not Path(j['report']).exists() and elapsed<10,'exit':p.returncode,'idle_no_timeout':idle_ok,'elapsed_below_10s':elapsed<10,'injected_test_deadline_ms':400,'production_seconds':300})
 finally:rs.write_text(original)
 store.cleanup()
 return {'pass':all(r['pass'] for r in rows),'cases':len(rows),'results':rows}
