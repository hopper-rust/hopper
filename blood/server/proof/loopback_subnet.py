#!/usr/bin/env python3
"""Actual native/original IPv4 loopback-only server parity on two addresses."""
import argparse, hashlib, http.client, json, pathlib, socket, subprocess, time, tempfile
p=argparse.ArgumentParser();p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--rust',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[3]
routes=['/docs','/api/builds','/api/survey/find?q=sodium','/site.css']
def run(exe,host,native):
 with socket.socket() as s:s.bind((host,0));port=s.getsockname()[1]
 args=[str(exe.resolve()),'--listen',f'{host}:{port}','--library',str(root/'library'),'--no-cache']
 if native:args+=['--root',str(root),'--original-pages']
 with tempfile.TemporaryFile() as log:
  work=subprocess.Popen(args,cwd=root,stdout=log,stderr=log)
  try:
   for i in range(150):
    if work.poll() is not None:raise RuntimeError('early exit')
    try:
     c=http.client.HTTPConnection(host,port,timeout=1);c.request('GET','/api/builds');r=c.getresponse();assert r.status==200;r.read();c.close();break
    except OSError:time.sleep(.1)
   else:raise RuntimeError('startup timeout')
   results={}
   for path in routes:
    c=http.client.HTTPConnection(host,port,timeout=10);c.request('GET',path);r=c.getresponse();body=r.read();results[path]=(r.status,hashlib.sha256(body).hexdigest());c.close()
  finally:
   if work.poll() is None:work.terminate()
   work.wait(timeout=10)
  log.seek(0);logs=log.read().decode(errors='replace')
  if native: assert f'http://{host}:{port}' in logs and work.returncode==0
  return results
rows=[]
for host in ('127.0.0.1','127.0.0.2'):
 x=run(a.rust,host,False);y=run(a.blood,host,True)
 for path in routes:
  assert x[path]==y[path] and x[path][0]==200,(host,path,x[path],y[path])
  rows.append({'host':host,'route':path,'status':x[path][0],'body_sha256':x[path][1]})
a.out.write_text(json.dumps({'scope':'Actual original and native IPv4 loopback servers; no public bind, live Modrinth or external network','exact':len(rows),'rows':rows},indent=2)+'\n')
print(len(rows),'exact HTTP status/body comparisons')
