#!/usr/bin/env python3
"""Compile the actual HTTP entry with an explicitly synthetic, delayed worker transport.

The generated proof executable is for loopback tests only; never deploy it.
No actual remote address is contacted. Every synthetic JAR transfer writes a
unique start/end event in an explicitly selected audit directory.
"""
import os,json,subprocess,sys,shutil,tempfile
from pathlib import Path
if len(sys.argv)!=3:raise SystemExit("usage: build_concurrency_proof.py OUTPUT AUDIT_DIR")
output=Path(sys.argv[1]).resolve();audit=Path(sys.argv[2]).resolve()
audit.mkdir(parents=True,exist_ok=True)
workspace=Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory(prefix='hopper-concurrent-proof-') as tmp:
    root=Path(tmp)/'blood';shutil.copytree(workspace,root,ignore=shutil.ignore_patterns('target','.blood','artifacts','__pycache__','proof'))
    server=root/'server';p=server/'server.blood';s=p.read_text()
    needle='http.SseHub.None,hopper.network.SystemCurl,CheckWorker('
    assert s.count(needle)==1
    p.write_text(s.replace(needle,'http.SseHub.None,LiveTestTransport('+json.dumps(str(audit))+'),CheckWorker('))
    s=(server/'server_tests.blood').read_text();fixture=s[s.index('// Synthetic resource-only JAR'):s.index('test "live check compatibility')]
    fixture=fixture.replace('priv layer LiveTestTransport:hopper.network.Transport','layer LiveTestTransport(audit:str):hopper.network.Transport needs {std.sys.Fs,std.sys.Clock,std.tasks.Tasks}')
    needle='if request.url=="https://cdn.modrinth.com/data/small.jar"{'
    assert fixture.count(needle)==1
    fixture=fixture.replace(needle,needle+'''
            let (pid,n)=std.sys.Fs.temp_seed("hopper-concurrency-proof")
            let id="$pid-$n"
            let start=std.sys.Clock.now()
            let start_path=std.path.join(audit,"$id.start")
            let end_path=std.path.join(audit,"$id.end")
            std.sys.Fs.write_atomic(start_path,"$start") catch {_=>{fail hopper.network.NetworkError{kind:.Transport,message:"Cannot write proof start"}}}
            defer {std.sys.Fs.write_atomic(end_path,"${std.sys.Clock.now()}")??()}
            std.tasks.sleep(std.time.millis(350)) catch {_=>{fail hopper.network.NetworkError{kind:.Transport,message:"Proof worker cancelled"}}}
    ''')
    (server/'live_proof_transport.blood').write_text('namespace hopper.server\n\n'+fixture)
    subprocess.run([os.environ.get('BLOOD','blood'),'build','hopper.server.main','--release','-o',str(output)],cwd=root,check=True)
print('Built isolated delayed synthetic worker transport; never deploy.')
