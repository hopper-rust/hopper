#!/usr/bin/env python3
"""Real localhost HTTP differential and explicitly offline fixture-cache regression."""
import argparse
import contextlib
import json
import os
import re
import statistics
from pathlib import Path
import signal
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

p=argparse.ArgumentParser()
p.add_argument("blood_server",type=Path)
p.add_argument("checkout",type=Path)
p.add_argument("--rust-server",type=Path)
p.add_argument("--benchmark",action="store_true",help="Measure repeated warm local GET responses after parity checks")
a=p.parse_args(); blood=a.blood_server.resolve();root=a.checkout.resolve()

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
client=urllib.request.build_opener(NoRedirect)

def request(port,path,method="GET",headers=None):
    req=urllib.request.Request(f"http://127.0.0.1:{port}{path}",method=method,headers=headers or {})
    try: r=client.open(req,timeout=15)
    except urllib.error.HTTPError as e:r=e
    with r:return r.status,{k.lower():v for k,v in r.headers.items()},r.read()

@contextlib.contextmanager
def running(binary,opts,health):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1",0));port=sock.getsockname()[1]
    cmd=[binary,*[str(x).replace("{PORT}",str(port)) for x in opts]]
    worker=subprocess.Popen(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
    try:
        for _ in range(200):
            if worker.poll() is not None: raise RuntimeError((cmd,worker.communicate()))
            try:
                if request(port,health)[0]==200:break
            except OSError:pass
            time.sleep(.05)
        else:raise RuntimeError(f"Listener did not start: {cmd}")
        yield port
    finally:
        if worker.poll() is None:os.killpg(worker.pid,signal.SIGTERM)
        try:worker.communicate(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(worker.pid,signal.SIGKILL);worker.communicate()

def equal_json(b,r,path):
    first,second=json.loads(b),json.loads(r)
    if first!=second:
        if isinstance(first,list) and isinstance(second,list):
            for i,(x,y) in enumerate(zip(first,second)):
                if x!=y: raise AssertionError((path,i,x,y))
            raise AssertionError((path,len(first),len(second)))
        if isinstance(first,dict) and isinstance(second,dict):
            for k in first.keys()|second.keys():
                if first.get(k)!=second.get(k):
                    x=first.get(k);y=second.get(k)
                    if isinstance(x,list) and isinstance(y,list):
                        for i,(a1,a2) in enumerate(zip(x,y)):
                            if a1!=a2: raise AssertionError((path,k,i,a1,a2))
                        raise AssertionError((path,k,len(x),len(y)))
                    raise AssertionError((path,k,x,y))
        raise AssertionError(path)

with running(blood,[root,"{PORT}"],"/health") as bp:
    assert request(bp,"/api/check?mod=sodium")[0]==501
    assert request(bp,"/api/check")[0]==400
    assert request(bp,"/api/check?mod=https://example.invalid/x")[0]==400
    assert request(bp,"/api/survey/find")[0]==400
    assert request(bp,"/api/survey/find?q=x&q=y")[0]==400
    assert request(bp,"/api/missing")[0]==404
    assert json.loads(request(bp,"/api/missing")[2])=={"error":"there is nothing at this address"}
    assert request(bp,"/ports/old")[0]==308
    assert request(bp,"/api/library/full","HEAD")[2]==b""
    assert request(bp,"/api/builds","POST")[0]==405
    assert request(bp,"/../../etc/passwd")[0]==404
    assert request(bp,"/%2e%2e/%2e%2e/etc/passwd")[0] in (400,404)
    for path in ("/web/check-worker.js","/web/hopper_web.js","/web/hopper_web_bg.wasm"):
        assert request(bp,path)[0]==404
    assert b"<!--RM-BODY-->" not in request(bp,"/roadmap")[2]
    if a.rust_server:
        with running(a.rust_server.resolve(),["--listen","127.0.0.1:{PORT}","--library",root/"library","--no-cache"],"/api/builds") as rp:
            for path in ["/api/builds","/api/library","/api/library/full","/api/library/entries","/api/survey","/api/survey/find?q=Sodium","/api/survey/find?q=mining+NO+cooldown","/api/survey/find?q=%C3%A9","/api/survey/find?q=%F0%9F%98%80","/api/survey/find?q=%20","/api/missing"]:
                bs,bh,bb=request(bp,path);rs,rh,rb=request(rp,path)
                assert bs==rs,(path,bs,rs)
                equal_json(bb,rb,path)
                if "cache-control" in rh:assert bh.get("cache-control")==rh["cache-control"],(path,bh,rh)
                print("PASS Rust HTTP JSON",path,flush=True)
            for path in ["/site.css","/logo.png","/og.png","/.well-known/security.txt","/sitemap.xml"]:
                bs,bh,bb=request(bp,path);rs,rh,rb=request(rp,path)
                assert (bs,bb)==(rs,rb),path
                assert bh["cache-control"]==rh["cache-control"],path
                print("PASS Rust HTTP bytes",path,flush=True)
            # Ignore only the intentional preview banner and the browser token (which
            # depends on actual served JSON serialization, not merely equivalent values).
            def layout(s):
                s=re.sub(r'<div style="background:#f7e6c8;[^>]*>Experimental local Blood server:.*?</div>','',s,count=1)
                s=re.sub(r'(/web/check-worker\.js)\?v=[0-9a-f]+',r'\1?v=VERSION',s)
                return s
            for path in ("/","/docs","/auto-porter","/library","/survey","/roadmap","/does-not-exist"):
                bs,bh,bb=request(bp,path);rs,rh,rb=request(rp,path)
                assert bs==rs,(path,bs,rs)
                b=layout(bb.decode());r=layout(rb.decode())
                if b!=r:
                    import difflib
                    delta='\n'.join(list(difflib.unified_diff(r.splitlines(),b.splitlines(),fromfile='Rust',tofile='Blood'))[:20])
                    raise AssertionError((path,delta))
                print("PASS Rust HTTP page layout",path,flush=True)
            b=request(bp,"/roadmap")[2].decode();r=request(rp,"/roadmap")[2].decode()
            def roadmap_sections(s):
                a=s.index('<section id="done" class="rm-sec');end=s.index('</section>',s.index('<section id="not-planned" class="rm-sec'))+len('</section>')
                return s[a:end]
            assert roadmap_sections(b)==roadmap_sections(r)
            print("PASS Rust rendered roadmap sections",flush=True)
            if a.benchmark:
                for path in ("/api/builds","/api/library","/api/library/full","/api/library/entries","/api/survey","/api/survey/find?q=Sodium","/docs"):
                    timings={"Blood":[],"Rust":[]}
                    for _ in range(21):
                        for label,port in (("Blood",bp),("Rust",rp)):
                            start=time.perf_counter_ns();result=request(port,path);elapsed=(time.perf_counter_ns()-start)/1e6
                            assert result[0]==200
                            timings[label].append(elapsed)
                    print("BENCH warm 21 GET",path," ".join(f"{label} p50={statistics.median(values):.3f}ms p95={sorted(values)[19]:.3f}ms" for label,values in timings.items()),flush=True)

with tempfile.TemporaryDirectory(prefix="hopper-phase3-fixtures-") as tmp:
    work=Path(tmp);path=work/"fixtures.json";cache=work/"cache"
    # Byte-serving contract only; these synthetic artifacts are not a browser checker.
    web=work/"web";web.mkdir()
    js=b"export default function init() {}"
    wasm=b"\x00asm\x01\x00\x00\x00"
    (web/"hopper_web.js").write_bytes(js)
    (web/"hopper_web_bg.wasm").write_bytes(wasm)
    with running(blood,[root,"{PORT}","--web-dir",web],"/health") as bp:
        status,headers,page=request(bp,"/")
        version=re.search(rb'/web/check-worker\.js\?v=([0-9a-f]+)',page)[1].decode()
        assert status==200
        status,headers,worker=request(bp,"/web/check-worker.js?v="+version)
        assert status==200 and headers["cache-control"]=="public, max-age=600"
        assert f'/web/hopper_web.js?v={version}'.encode() in worker
        assert f'/web/hopper_web_bg.wasm?v={version}'.encode() in worker
        assert f'/api/library/full?v={version}'.encode() in worker
        assert request(bp,"/web/hopper_web.js")[2]==js
        status,headers,body=request(bp,"/web/hopper_web_bg.wasm")
        assert status==200 and headers["content-type"]=="application/wasm" and body==wasm
    print("PASS real HTTP explicitly supplied synthetic browser fixture bytes and versioned worker",flush=True)
    rows=[]
    for i in range(17):
        slug=f"fixture{i}"
        rows.append({
            "lookup":slug,"project":{"slug":slug,"title":f"Fixture {i}","icon_url":None,"license":"MIT","source_url":None},
            "version":{"id":"v1","number":"1","file_name":"fixture.jar","file_url":"https://cdn.modrinth.com/data/x/v1/fixture.jar","size":1,"sha512":None,"games":["26.3"]},
            "report":{"fixture":i,"note":"offline fixture"}
        })
    path.write_text(json.dumps(rows))
    with running(blood,[root,"{PORT}","--cache",cache,"--fixtures",path],"/health") as bp:
        first=request(bp,"/api/check?mod=fixture0")
        assert first[0]==200 and first[1]["x-hopper-cache"]=="miss" and first[1]["x-hopper-fixture"]=="true"
        assert request(bp,"/api/check?mod=FIXTURE0")[1]["x-hopper-cache"]=="hit"
        for i in range(1,15):assert request(bp,f"/api/check?mod=fixture{i}")[0]==200
        # Arbitrary forwarded identity from a visitor does not bypass the local limit.
        assert request(bp,"/api/check?mod=fixture15",headers={"CF-Connecting-IP":"203.0.113.7"})[0]==429
        assert request(bp,"/api/check?mod=fixture0")[1]["x-hopper-cache"]=="hit"
    with running(blood,[root,"{PORT}","--cache",cache,"--fixtures",path],"/health") as bp:
        assert request(bp,"/api/check?mod=fixture0")[1]["x-hopper-cache"]=="hit"
    # Changing the fixture source changes generation, including its report body.
    rows[0]["report"]["note"]="updated"
    path.write_text(json.dumps(rows))
    with running(blood,[root,"{PORT}","--cache",cache,"--fixtures",path],"/health") as bp:
        res=request(bp,"/api/check?mod=fixture0")
        assert res[1]["x-hopper-cache"]=="miss" and json.loads(res[2])["note"]=="updated"
    print("PASS real HTTP fixture miss/hit, 30-work limit, header spoof resistance, disk restart hit, generation invalidation",flush=True)
print("All phase-three HTTP checks passed")
