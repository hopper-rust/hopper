#!/usr/bin/env python3
"""Actual default worker NDJSON non-network paths vs pinned source-equivalent Rust oracle."""
import argparse,json,pathlib,os,subprocess
p=argparse.ArgumentParser();p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--rust',type=pathlib.Path,required=True);p.add_argument('--work',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
base=pathlib.Path(__file__).resolve().parents[3];a.work.mkdir(exist_ok=True,parents=True)
root=a.work/'reports';root.mkdir(mode=0o700);rc=a.work/'rust-cache';bc=a.work/'blood-cache'
env={k:v for k,v in os.environ.items() if k not in ['HOPPER_RUST_BIN','HOPPER_BLOOD_NATIVE_WORKER']}
env['HOPPER_BLOOD_WORKER_REPORT_DIR']=str(root)
for pkey in ['HTTP_PROXY','HTTPS_PROXY','ALL_PROXY']:env[pkey]='http://127.0.0.1:1'
def job(slug,license='MIT',versions=None,all=False,kind='mod'):
 return dict(slug=slug,project=dict(slug=slug,title='Synthetic '+slug,project_type=kind,license={'id':license},loaders=['fabric'],game_versions=['26.2','26.3']),versions=versions,all=all,report=str(root/(slug+'.json')))
jobs=[job('need-newest'),job('need-all',versions=[{'game_versions':['26.2'],'loaders':['fabric']}]),job('closed','ARR'),job('wrong-project',kind='resourcepack'),job('no-versions',versions=[],all=True)]
def run(exe,cache,body,environment):
 return subprocess.run([str(exe),'worker',str(cache),str(base/'library')],input=body,cwd=base,env=environment,capture_output=True,text=True,timeout=90)
body='\n'.join(json.dumps(j) for j in jobs)+'\n'
r=run(a.rust,rc,body,env);prior={f.name:f.read_bytes() for f in root.iterdir()};[f.unlink() for f in root.iterdir()]
b=run(a.blood,bc,body,env);after={f.name:f.read_bytes() for f in root.iterdir()}
rows=[]
for x,y in zip(r.stdout.splitlines(),b.stdout.splitlines()):
 rows.append(dict(equal=x==y,rust=json.loads(x),blood=json.loads(y)))
no={k:v for k,v in env.items() if k!='HOPPER_BLOOD_WORKER_REPORT_DIR'}
missing=run(a.blood,bc,'',no)
ret=dict(pass_=r.returncode==b.returncode==0 and r.stdout==b.stdout and r.stderr==b.stderr and prior==after and len(rows)==len(jobs) and missing.returncode!=0 and 'HOPPER_BLOOD_WORKER_REPORT_DIR' in missing.stderr,stdout_exact=r.stdout==b.stdout,stderr_exact=r.stderr==b.stderr,report_bytes_exact=prior==after,cases=rows,missing_root_refused=missing.returncode!=0,scope='No JAR download jobs, no external network activity, both actual worker processes; default Blood no Rust backend.')
a.out.write_text(json.dumps(ret,indent=2)+'\n');print(ret['pass_'],len(rows),ret['report_bytes_exact']);raise SystemExit(not ret['pass_'])
