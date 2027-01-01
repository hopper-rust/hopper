#!/usr/bin/env python3
"""Native candidate's stock offline page mode versus unchanged original Rust HTTP."""
import argparse, contextlib, hashlib, http.client, json, pathlib, re, socket, subprocess, tempfile, time

p=argparse.ArgumentParser()
p.add_argument("blood",type=pathlib.Path);p.add_argument("rust",type=pathlib.Path)
p.add_argument("root",type=pathlib.Path);p.add_argument("--out",type=pathlib.Path,required=True)
a=p.parse_args();root=a.root.resolve()

def request(port,path,method="GET"):
    c=http.client.HTTPConnection("127.0.0.1",port,timeout=15)
    try:
        c.request(method,path);r=c.getresponse();body=r.read()
        headers={k.lower():v for k,v in r.getheaders()}
        return r.status,headers,body
    finally:c.close()

@contextlib.contextmanager
def running(binary,extra,cwd):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0));port=sock.getsockname()[1]
    with tempfile.TemporaryFile() as log:
        proc=subprocess.Popen([binary.resolve(),"--listen",f"127.0.0.1:{port}","--library",root/"library",*extra],cwd=cwd,stdout=log,stderr=log)
        try:
            for _ in range(300):
                if proc.poll() is not None:
                    log.seek(0);raise RuntimeError(log.read().decode(errors="replace"))
                try:
                    if request(port,"/api/builds")[0]==200:break
                except OSError:pass
                time.sleep(.05)
            else:raise RuntimeError("Server did not start")
            yield port
        finally:
            proc.terminate()
            try:proc.wait(timeout=10)
            except subprocess.TimeoutExpired:proc.kill();proc.wait(timeout=10)

rows=[]
with tempfile.TemporaryDirectory(prefix="hopper-stock-page-proof-") as temp:
    cwd=pathlib.Path(temp)
    # Candidate starts with the safe memory-only default; do not even create a cache.
    with running(a.blood,["--root",root,"--original-pages"],cwd) as b, running(a.rust,["--no-cache"],root) as r, running(a.blood,["--root",root],cwd) as preview:
        for route in ["/","/docs","/auto-porter","/library","/survey","/roadmap","/missing-page","/api/missing","/ports","/ports/old","/site.css","/logo.png","/og.png","/web/hopper_web.js","/web/hopper_web_bg.wasm","/web/check-worker.js"]:
            rb=request(r,route);bb=request(b,route)
            assert rb[0]==bb[0],(route,rb[0],bb[0])
            for key in ("content-type","cache-control","location","x-frame-options","content-security-policy"):
                assert rb[1].get(key)==bb[1].get(key),(route,key,rb[1].get(key),bb[1].get(key))
            exact=rb[2]==bb[2]
            # Only the home worker-version token can legitimately depend on
            # the exact library serialization. Preserve that distinction.
            worker_only=False
            if not exact and route=="/":
                norm=lambda body:re.sub(rb'(/web/check-worker\.js\?v=)[0-9a-f]+',rb'\1TOKEN',body)
                worker_only=norm(rb[2])==norm(bb[2])
            assert exact or worker_only,(route,len(rb[2]),len(bb[2]))
            if rb[1].get("content-type","").startswith("text/html"):
                assert b"Experimental local Blood server" not in bb[2]
                assert b"Experimental local Blood server" in request(preview,route)[2]
                # HEAD has original 200/404 status with no HTML body.
                assert request(b,route,"HEAD")[0]==request(r,route,"HEAD")[0] and request(b,route,"HEAD")[2]==b""
            rows.append({"route":route,"status":bb[0],"body_bytes":len(bb[2]),"blood_sha256":hashlib.sha256(bb[2]).hexdigest(),"rust_sha256":hashlib.sha256(rb[2]).hexdigest(),"exact_body":exact,"worker_token_only":worker_only})
        assert not (cwd/"cache").exists()
    rejected=[]
    for args in (["--live-modrinth"],["--blood-web-dir",str(cwd)],["--fixtures",str(cwd/"never-read.json")]):
        run=subprocess.run([a.blood.resolve(),"--original-pages",*args],cwd=cwd,capture_output=True,text=True,timeout=5)
        # Fixture mode may reject a missing fixture even earlier; all must fail
        # before starting a listener or using any external transport.
        assert run.returncode!=0
        rejected.append(args[0])
    assert not (cwd/"cache").exists()
result={"scope":"actual local native release vs original Rust HTTP, offline stock page mode","routes":rows,"exact_bodies":sum(x["exact_body"] for x in rows),"worker_token_only":sum(x["worker_token_only"] for x in rows),"memory_only_default":True,"incompatible_flags_refused":rejected}
a.out.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="routes"},indent=2))
