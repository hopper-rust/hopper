#!/usr/bin/env python3
import argparse,json,os,pathlib,socket,subprocess,time,urllib.request
p=argparse.ArgumentParser();p.add_argument('root',type=pathlib.Path);p.add_argument('proof',type=pathlib.Path);a=p.parse_args()
with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
base=f'http://127.0.0.1:{port}'
proc=subprocess.Popen([str(a.proof/'hopper-server-sync'),str(a.root),str(port),'--blood-web-starter-dir',str(a.proof/'browser-new')],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
try:
 for _ in range(240):
  if proc.poll() is not None:raise RuntimeError(proc.communicate())
  try:
   with urllib.request.urlopen(base+'/health',timeout=2) as f:
    assert f.headers['X-Hopper-Snapshot']=='22eef5165614ed58448c5fc0aec937c3d77bcf0a'
   break
  except OSError:time.sleep(.05)
 else:raise RuntimeError('localhost server failed to start')
 with urllib.request.urlopen(base+'/api/library/full',timeout=20) as f: raw=f.read()
 lib=json.loads(raw);assert len(lib)==6343
 (a.proof/'library-full-new.json').write_bytes(raw)
 env=dict(os.environ,HOPPER_EXPECTED_LIBRARY_ENTRIES='6343')
 cmd=['node',str(a.root/'blood/browser/verify_worker_bridge.mjs'),base,str(a.proof/'browser-fixture.jar'),str(a.proof/'browser-code-fixture.jar')]
 run=subprocess.run(cmd,env=env,capture_output=True,text=True,timeout=120)
 print(run.stdout);print(run.stderr)
 assert run.returncode==0
finally:
 proc.terminate()
 try:proc.communicate(timeout=5)
 except subprocess.TimeoutExpired:proc.kill();proc.communicate()
