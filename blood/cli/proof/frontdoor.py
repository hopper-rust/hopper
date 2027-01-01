#!/usr/bin/env python3
"""Compare real CLI binaries with only their transport destination pointed at local synthetic fixtures.
No public requests. Rust argument, check, port, worker, report, and rendering logic is unmodified.
Production sources do not accept a TLS override, custom CA, or proof server environment variable.
"""
from pathlib import Path
import argparse,hashlib,http.server,io,json,os,shutil,socket,ssl,struct,subprocess,tempfile,threading,time,urllib.parse as url,zipfile
A=argparse.ArgumentParser(description=__doc__);A.add_argument('--out',type=Path,required=True);A.add_argument('--work',type=Path);A.add_argument('--worker-only',action='store_true');A.add_argument('--worker-out',type=Path);A.add_argument('--survey-out',type=Path);A.add_argument('--port-review-only',action='store_true');A.add_argument('--native-local-port-only',action='store_true');A.add_argument('--native-published-port-only',action='store_true');A.add_argument('--generator',type=Path);args=A.parse_args()
ROOT=Path(__file__).resolve().parents[3]
def run(cmd,**kw):return subprocess.run(list(map(str,cmd)),text=True,capture_output=True,timeout=kw.pop('timeout',240),**kw)
def ok(cmd,**kw):
 p=run(cmd,**kw)
 if p.returncode:raise RuntimeError(f'{cmd}: {p.stdout}\n{p.stderr}')
 return p
def cls(n):
 u=lambda i:struct.pack('>H',i)
 def t(s):b=s.encode();return b'\1'+u(len(b))+b
 return bytes.fromhex('cafebabe000000410009')+t('demo/Class'+str(n))+b'\7\0\1'+t('net/minecraft/Unknown'+str(n))+b'\7\0\3'+t('tick')+t('()V')+b'\x0c\0\5\0\6\x0a\0\4\0\7'+u(33)+u(2)+u(0)*5
def jar(name,id='demo',lic='MIT',resources=(),code=0,notice=False):
 z=io.BytesIO()
 with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED) as a:
  a.writestr('fabric.mod.json',json.dumps(dict(schemaVersion=1,id=id,name=name,version='1.0',license=lic,depends={'minecraft':'*','test-other':'1'} if code else {})))
  for n in resources:a.writestr(n,b'')
  for i in range(code):a.writestr('demo/Class%d.class'%i,cls(i))
  if notice:a.writestr('LICENSE','All rights reserved. No permission is granted.')
 return z.getvalue()
FILES={'data':jar('Data fixture',resources=['assets/demo/textures/pixel.png']),'empty':jar('Empty folder',resources=['assets/demo/textures/']),'code':jar('Twenty classes',code=22),'warn':jar('Unpublished file','same_id'),'closed':jar('Declared MIT',notice=True),'mismatch':jar('Declared GPL','demo','GPL-3.0-only'),'arr':jar('ARR','demo','ARR'),'private':jar('Private','demo','LicenseRef-Custom'),'bad':b'invalid jar'}
def project(slug,license='MIT',title=None):return {'slug':slug,'id':slug,'title':title or 'Published '+slug,'project_type':'mod','license':{'id':license},'loaders':['fabric'],'game_versions':['26.3']}
PROJECTS={n:project(n) for n in ['data','empty','code','closed','mismatch']};PROJECTS.update(arr=project('arr','ARR'),private=project('private','LicenseRef-Custom'),**{'same-id':project('same-id','ARR','Other mod')})
def version(n):
 raw=FILES[n];return {'id':'a1B2C3d4','project_id':n,'version_number':'1.0','date_published':'2025-02-02T00:00:00Z','loaders':['fabric'],'game_versions':['26.3'],'files':[{'primary':True,'filename':n+'.jar','size':len(raw),'url':'https://cdn.modrinth.com/'+n+'.jar','hashes':{'sha512':hashlib.sha512(raw).hexdigest()}}]}
VERS={n:[version(n)] for n in PROJECTS if n in FILES}
known={hashlib.sha512(FILES[n]).hexdigest():n for n in ['data','arr','private']}
lookup_status=404
LOG=[]
class Site(http.server.BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  global LOG
  host,path=self.headers.get('Host','').split(':')[0],url.urlsplit(self.path).path
  if host=='127.0.0.1':_,host,path=self.path.split('/',2);path=url.urlsplit('/'+path).path
  LOG.append(f'{host} {path}')
  if path in ('/slow-worker.jar','/cancel-worker.jar'):time.sleep(2.0)
  code=200;data=None
  if host=='api.modrinth.com':
   if path.startswith('/v2/version_file/'):
    n=known.get(path.split('/')[-1]);data=version(n) if n else None;code=200 if n else lookup_status
   elif path.startswith('/v2/project/'):
    seg=path.split('/');n=seg[3]
    if len(seg)>4 and seg[4]=='version':data=VERS.get(n,[])
    else:data=PROJECTS.get(n)
    if data is None:code=404
   else:code=404
  elif host=='cdn.modrinth.com':
   data=FILES.get(path[1:-4]);code=200 if data else 404
   if path=='/retry429.jar':code=429;data=None
   if path=='/retry503.jar':code=503;data=None
  else:code=404
  b=data if isinstance(data,bytes) else json.dumps(data).encode()
  self.send_response(code);self.send_header('Content-Length',str(len(b)));self.end_headers();
  try:self.wfile.write(b)
  except (BrokenPipeError,ConnectionResetError,ssl.SSLError):pass
def serve(tls=False):
 s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Site)
 if tls:
  ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.load_cert_chain(cert,key);s.socket=ctx.wrap_socket(s.socket,server_side=True)
 th=threading.Thread(target=s.serve_forever,daemon=True);th.start();return s
with tempfile.TemporaryDirectory(prefix='hopper-cli-proof-') as td:
 work=args.work.resolve() if args.work else Path(td);work.mkdir(parents=True,exist_ok=True);private=work/'oracle'
 cert=work/'loopback.pem';key=work/'key.pem'
 ok(['/usr/bin/openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=api.modrinth.com','-addext','subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com','-keyout',key,'-out',cert])
 plain=serve();https=serve(True)
 try:
  for n in ['Cargo.toml','Cargo.lock']:shutil.copy2(ROOT/n,work/n)
  for n in ['core','cli','server','web','library','blood','scripts']:
   shutil.copytree(ROOT/n,work/n,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','.blood','target','__pycache__','*.log'))
  def edit(rel,fn):p=work/rel;p.write_text(fn(p.read_text()))
  # Instrument exactly the Rust HTTP call factory, not the URL builders, status handling, license checks or CLI.
  def localrs(s):
   anchor='fn get(url: &str) -> Result<ureq::Response, String> {'
   s=s.replace('AGENT.get(','proof_get(')
   return s.replace(anchor,'''fn proof_get(x: &str) -> ureq::Request {
       let rest=x.strip_prefix("https://").unwrap(); let (host,path)=rest.split_once('/').unwrap();
       assert!(["api.modrinth.com","cdn.modrinth.com"].contains(&host));
       AGENT.get(&format!("http://127.0.0.1:%d/{host}/{path}"))
   }\n'''%plain.server_port+anchor)
  edit('core/src/modrinth.rs',localrs);edit('cli/Cargo.toml',lambda s:s.replace('name = "hopper"','name = "hopper-frontdoor-oracle"'))
  # In the Blood proof build only, route the original TLS names to the local fixture and trust only its dedicated certificate.
  def localblood(s):
   k='    args.push("--");args.push(request.url.clone())'
   assert s.count(k)==1
   routing=''.join(f'    args.push("--connect-to");args.push("{h}:443:127.0.0.1:{https.server_port}")\n' for h in ['api.modrinth.com','cdn.modrinth.com'])
   return s.replace(k,routing+'    args.push("--cacert");args.push('+json.dumps(str(cert))+')\n'+k)
  edit('blood/network/curl.blood',localblood)
  ok(['cargo','build','--manifest-path',work/'Cargo.toml','-p','hopper-cli','--bin','hopper-frontdoor-oracle','--offline','--locked'],cwd=work)
  rust=Path(os.environ.get('CARGO_TARGET_DIR',work/'target'))/'debug/hopper-frontdoor-oracle';blood=work/'hopper-native-proof'
  ok(['blood','--frozen','build','hopper.cli.main','--release','-o',blood],cwd=work/'blood',timeout=300)
  if args.native_published_port_only:
   import runpy
   assert args.generator,'actual native upstream-project generator required'
   comp=runpy.run_path(str(Path(__file__).with_name('original_published_port.py')))['compare_published_port']
   result=comp(work,rust,blood,args.generator,FILES,PROJECTS,VERS,known,version,project,LOG,run)
   args.out.write_text(json.dumps(result,indent=2)+'\n');print({'native_published_port_pass':result['pass'],'cases':result['cases']});raise SystemExit(0 if result['pass'] else 1)
  if args.native_local_port_only:
   import runpy
   assert args.generator,'actual native upstream-project generator required'
   comp=runpy.run_path(str(Path(__file__).with_name('original_local_port.py')))['compare_local_port']
   result=comp(work,rust,blood,args.generator,FILES,PROJECTS,known,LOG,run)
   args.out.write_text(json.dumps(result,indent=2)+'\n');print({'native_local_port_pass':result['pass'],'cases':result['cases']});raise SystemExit(0 if result['pass'] else 1)
  if args.port_review_only:
   import runpy
   comp=runpy.run_path(str(Path(__file__).with_name('port_review.py')))['compare_port']
   result=comp(work,rust,blood,FILES,PROJECTS,LOG,run)
   args.out.write_text(json.dumps(result,indent=2)+'\n');print({'review_pass':result['pass'],'cases':result['cases']});raise SystemExit(0 if result['pass'] else 1)
  if args.worker_only or args.worker_out:
   import runpy
   compare=runpy.run_path(str(Path(__file__).with_name('worker_protocol.py')))['compare_worker']
   result=compare(work,rust,blood,FILES,PROJECTS,VERS,version,project,LOG,run)
   output=args.out if args.worker_only else args.worker_out
   output.write_text(json.dumps(result,indent=2)+'\n');print({'worker_pass':result['pass'],'cases':result['cases']},flush=True)
   if args.worker_only:raise SystemExit(0 if result['pass'] else 1)
  if args.survey_out:
   import runpy
   compare_survey=runpy.run_path(str(Path(__file__).with_name('survey_native.py')))['compare_survey']
   surveyed=compare_survey(work,rust,blood,FILES,PROJECTS,version,project,LOG)
   args.survey_out.write_text(json.dumps(surveyed,indent=2)+'\n');print({'survey_pass':surveyed['pass'],'cases':len(surveyed['cases'])},flush=True)
  # Compare exact rendering branches with independently generated scanner fixtures.
  ok(['python3',work/'blood/qa/fixtures.py'],cwd=work)
  branch_names=['fabric_optional_code','fabric_foreign_code','mixin_game','mixin_foreign','bundle_same_mod','bundle_bad','obfuscated','data_requires_other','neoforge_client']
  for n in branch_names:
   FILES[n]=(work/'blood/qa/fixtures'/(n+'.jar')).read_bytes();PROJECTS[n]=project(n);v=version(n)
   if n=='neoforge_client':PROJECTS[n]['loaders']=['neoforge'];v['loaders']=['neoforge']
   VERS[n]=[v]
  inner=io.BytesIO()
  with zipfile.ZipFile(inner,'w') as z:z.writestr('note.txt','synthetic')
  payload=io.BytesIO()
  with zipfile.ZipFile(payload,'w') as z:
   z.writestr('fabric.mod.json',json.dumps({'id':'demo_dummy','name':'Demo Mod','license':'MIT','version':'1.0'}));z.writestr('demo/O.class',b'x');z.writestr('META-INF/jars/DemoMod-1.0-mod.jar',inner.getvalue())
  FILES['bundled_maybe']=payload.getvalue();PROJECTS['bundled_maybe']=project('bundled_maybe');VERS['bundled_maybe']=[version('bundled_maybe')];branch_names.append('bundled_maybe')
  inputs=work/'jars';inputs.mkdir(exist_ok=True)
  for n,v in FILES.items():(inputs/(n+'.jar')).write_bytes(v)
  l=str(work/'library');rows=[]
  def compare(label,argv,guard=False,cwd=None,rust_exe=None,blood_exe=None):
   LOG.clear();r=run([rust_exe or rust,*argv],cwd=cwd or work);rr=list(LOG);LOG.clear()
   env={k:v for k,v in os.environ.items() if k not in ('HOPPER_BLOOD_NATIVE_CHECK','HOPPER_RUST_BIN')}
   b=run([blood_exe or blood,*argv],cwd=cwd or work,env=env);br=list(LOG)
   out=r.stdout==b.stdout;err=r.stderr==b.stderr;status=r.returncode==b.returncode
   js=False
   if '--json' in argv and r.stdout and b.stdout:
    try:js=json.loads(r.stdout)==json.loads(b.stdout)
    except ValueError:pass
   expect=1 if label.startswith(('local-bad-','remote-not-found-')) or label in ['unknown-file-no-fallback-license','bad-target','missing-value','missing-file','unknown-option','local-429-not-a-hash-miss'] else 0
   passed=out and err and status and r.returncode==expect and rr==br
   record=dict(case=label,rust_exit=r.returncode,native_exit=b.returncode,exit_equal=status,stdout_bytes_equal=out,stderr_bytes_equal=err,request_paths_equal=rr==br,fixture_requests=len(br),guard=guard)
   if not guard and expect==0 and '--json' in argv:
    p=json.loads(b.stdout);passed &= bool(p['verdict'] and p['license']['verdict']);record['verdict']=p['verdict']
   if label=='local-code-text':passed &= '... and 7 more' in b.stdout
   if label=='local-code-all':passed &= 'Unknown21' in b.stdout and '--all lists them' not in b.stdout
   if label=='local-warn-json':passed &= 'same id' in b.stderr and bool(json.loads(b.stdout)['verdict'])
   if label in ('local-429-not-a-hash-miss','unknown-file-no-fallback-license'):passed &= len(br)==1 and 'version_file' in br[0]
   if label.startswith('remote-arr-'):passed &= len(br)==1 and '/v2/project/arr' in br[0]
   if label.startswith('local-arr-'):passed &= len(br)==2 and '/v2/version_file/' in br[0] and '/v2/project/arr' in br[1]
   if guard:passed=(b.returncode==1 and not b.stdout and bool(b.stderr));record['native_refused']=passed
   if label.startswith('branch-'):
    prefixes=['read from bundled jars:','bundles (not checked):','part of this mod may not have been read:','obfuscated','requires other mods:','optional support for',"uses code Hopper didn't read",'Mixins into other mods','Mixin targets not in the library yet','[direct ','[partial]','[MISSING]']
    record['rendered_branches']=[prefix for prefix in prefixes if prefix in b.stdout]
   if not passed:record['details']={'rust':[r.returncode,r.stdout[:2000],r.stderr[:2000]],'blood':[b.returncode,b.stdout[:2000],b.stderr[:2000]],'json_equal':js}
   if not rr==br:record['requests']=[rr,br]
   record['pass']=passed;rows.append(record)
  for name in ['data','empty','code','warn','closed','mismatch','arr','private','bad']:
   opts=['--license',{'arr':'MIT','private':'ARR','mismatch':'MIT'}.get(name,'MIT')]
   for mode,flags in [('text',[]),('json',['--json']),('sunrise',['--target','sunrise','--json'])]+([('all',['--all'])] if name=='code' else []):
    compare('local-'+name+'-'+mode,['check',inputs/(name+'.jar'),'--library',l,*opts,*flags])
  for name in ['data','empty','code','arr','private','closed','mismatch','not-found']:
   for mode,flags in [('json',['--json']),('text',[]),('sunrise',['--target','sunrise','--all'])]:
    compare('remote-'+name+'-'+mode,['check',name,'--library',l,*flags],guard=name in ['closed','mismatch'])
  for name in branch_names:
   for target in ('horizon','sunrise'):
    compare(f'branch-{name}-{target}-local',['check',inputs/(name+'.jar'),'--license','MIT','--library',l,'--target',target,'--all'])
    compare(f'branch-{name}-{target}-remote',['check',name,'--library',l,'--target',target,'--all'])
  # Test exact current-executable ancestor discovery from a cwd with no ./library.
  bindir=work/'bin';bindir.mkdir(exist_ok=True);outside=work/'without-library';outside.mkdir(exist_ok=True)
  rust_copy=bindir/'rust-proof';blood_copy=bindir/'blood-proof';shutil.copy2(rust,rust_copy);shutil.copy2(blood,blood_copy)
  compare('library-current-exe-ancestry',['check',inputs/'data.jar','--json'],cwd=outside,rust_exe=rust_copy,blood_exe=blood_copy)
  compare('unknown-file-no-fallback-license',['check',inputs/'warn.jar','--json','--library',l])
  compare('private-local-opt-in',['check',inputs/'private.jar','--private','--library',l,'--json'])
  compare('private-remote-opt-in',['check','private','--private','--library',l,'--json'])
  compare('game-ignored-local',['check',inputs/'data.jar','--game','not-a-version','--library',l,'--json'])
  compare('bad-target',['check','any','--target','xxx','--library',l])
  compare('missing-value',['check','--license'])
  compare('missing-file',['check',inputs/'missing.JAR','--library',l])
  compare('unknown-option',['check','demo','--something'])
  lookup_status=429;compare('local-429-not-a-hash-miss',['check',inputs/'warn.jar','--license','MIT','--library',l])
  # Explicit Rust compatibility escape hatch, not an automatic retry.
  env=os.environ|{'HOPPER_RUST_BIN':str(rust),'HOPPER_BLOOD_NATIVE_CHECK':'rust'}
  r=run([rust,'check',inputs/'data.jar','--library',l,'--json'],cwd=work)
  b=run([blood,'check',inputs/'data.jar','--library',l,'--json'],cwd=work,env=env)
  rows.append({'case':'explicit-rust-check-escape-hatch','pass':r.returncode==b.returncode==0 and r.stdout==b.stdout and 'explicitly delegating via HOPPER_RUST_BIN' in b.stderr,'guard':False,'stdout_bytes_equal':r.stdout==b.stdout})
  result={'pass':all(x['pass'] for x in rows),'cases':len(rows),'exact_cli':sum(x['pass'] and not x['guard'] and x.get('exit_equal') and x.get('stdout_bytes_equal') and x.get('stderr_bytes_equal') and x.get('request_paths_equal') for x in rows if x.get('exit_equal') is not None),'explicit_rust_escape_hatch_passed':rows[-1]['pass'],'deliberate_stronger_license_guards':sum(x['pass'] and x['guard'] for x in rows),'comparisons':rows}
  args.out.write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items() if k!='comparisons'})
  if not result['pass']:raise SystemExit(1)
 finally:plain.shutdown();https.shutdown();plain.server_close();https.server_close()
