#!/usr/bin/env python3
"""Verify the real upstream Rust backend through the Blood CLI without external network access."""
import json, pathlib, os, socket, subprocess, sys, tempfile, time, urllib.request, signal
blood,rust,server,upstream=map(lambda p:pathlib.Path(p).resolve(),sys.argv[1:5])
def run(cmd,env=None):
    return subprocess.run(cmd,env=env,cwd=upstream,capture_output=True,text=True,timeout=20)
reference=run([rust,"builds"])
got=run([blood,"builds"])
assert reference.returncode==got.returncode==0 and reference.stdout==got.stdout
with tempfile.TemporaryDirectory() as folder:
    path=pathlib.Path(folder)
    (path/"Hello.java").write_text("package demo; public class Hello { int twice(int x) { return x + x; } }")
    args=["convert",str(path),"--json","--library",str(upstream/"library")]
    a=run([rust,*args])
    b=run([blood,*args],os.environ|{"HOPPER_RUST_BIN":str(rust)})
    assert a.returncode==b.returncode==0,(a,b)
    assert json.loads(a.stdout)==json.loads(b.stdout),(a,b)
    print("Real Rust convert and Blood launcher: identical JSON")
with socket.socket() as s:
    s.bind(("127.0.0.1",0));port=s.getsockname()[1]
cmd=[blood,"server","--listen",f"127.0.0.1:{port}","--library",str(upstream/"library"),"--no-cache"]
p=subprocess.Popen(cmd,env=os.environ|{"HOPPER_RUST_SERVER_BIN":str(server)},cwd=upstream,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
try:
    for i in range(120):
        if p.poll() is not None: raise RuntimeError(p.communicate())
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/builds",timeout=2) as response:
                result=json.load(response)
            break
        except OSError: time.sleep(.1)
    else: raise RuntimeError("Rust server did not start")
    assert result==json.loads(run([blood,"api-builds"]).stdout)
    print("Real Rust server through Blood launcher: builds JSON matches")
finally:
    if p.poll() is None: os.killpg(p.pid,signal.SIGTERM)
    try:p.communicate(timeout=3)
    except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.communicate()
