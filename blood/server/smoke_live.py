#!/usr/bin/env python3
"""Real loopback HTTP live path proof and production opt-in configuration checks."""
from pathlib import Path
import contextlib,hashlib,json,os,re,signal,socket,subprocess,sys,tempfile,time,urllib.request,urllib.error

if len(sys.argv) not in (4,5,6):
    raise SystemExit("usage: smoke_live.py PROD_SERVER PROOF_SERVER CHECKOUT [BROWSER_DIR [RUST_NETWORK_ORACLE]]")
prod,proof,root=map(lambda p:Path(p).resolve(),sys.argv[1:4])
web=Path(sys.argv[4]).resolve() if len(sys.argv)>=5 else None
oracle=Path(sys.argv[5]).resolve() if len(sys.argv)==6 else None

def request(port,path,headers=None):
    rq=urllib.request.Request(f"http://127.0.0.1:{port}{path}",headers=headers or {})
    try: resp=urllib.request.urlopen(rq,timeout=30)
    except urllib.error.HTTPError as exc:resp=exc
    with resp:return resp.status,{k.lower():v for k,v in resp.headers.items()},resp.read()

@contextlib.contextmanager
def server(binary,*extra):
    with socket.socket() as sock:sock.bind(("127.0.0.1",0));port=sock.getsockname()[1]
    p=subprocess.Popen([binary,root,str(port),*extra],stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
    try:
        for _ in range(200):
            if p.poll() is not None:raise RuntimeError(p.communicate())
            try:
                if request(port,"/health")[0]==200:break
            except OSError:pass
            time.sleep(.05)
        else:raise RuntimeError("Server startup timed out")
        yield port
    finally:
        if p.poll() is None:os.killpg(p.pid,signal.SIGTERM)
        try:p.communicate(timeout=5)
        except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.communicate()

with server(prod) as port:
    assert request(port,"/api/check?mod=small")[0]==501
    assert request(port,"/api/check-native?mod=small")[0]==501
with server(prod,"--live-modrinth") as port:
    # Never trigger an outside network request from this regression.
    assert request(port,"/api/check")[0]==400
    assert request(port,"/api/check?mod=https://evil.invalid/a")[0]==400
    assert request(port,"/api/check?mod=small&game=bad+value")[0]==422
print("PASS production explicit opt-in and fail-closed invalid input, zero upstream requests")

with tempfile.TemporaryDirectory(prefix="hopper-live-smoke-") as d:
    work=Path(d);cache=work/"cache"
    if web:
        with server(prod,"--blood-web-dir",str(web)) as port:
            status,headers,page=request(port,"/")
            assert status==200 and b"Experimental Blood browser WASM is enabled for checks only" in page
            status,headers,js=request(port,"/web/hopper_web.js")
            assert status==200 and js==(web/"hopper_web.js").read_bytes()
            status,headers,wasm=request(port,"/web/hopper_web_bg.wasm")
            assert status==200 and headers["content-type"]=="application/wasm" and wasm==(web/"hopper_web_bg.wasm").read_bytes()
        print("PASS real Blood WASM artifact pair over actual HTTP")
    with server(proof,"--live-modrinth","--cache",str(cache)) as port:
        status,headers,body=request(port,"/api/check?mod=small")
        assert status==200 and headers["x-hopper-cache"]=="miss" and headers["x-hopper-sha512"]=="verified"
        checked=json.loads(body);assert checked["report"]["verdict"]=="fully_portable"
        status,headers,body=request(port,"/api/check-native?mod=small")
        envelope=json.loads(body)
        assert status==200 and headers["x-hopper-cache"]=="hit" and envelope["checked"]==checked and envelope["evidence"]["sha512_verified"] and not envelope["evidence"]["port_verified"]
        status,headers,body=request(port,"/api/check-native?mod=closed")
        closed=json.loads(body)
        assert status==200 and closed["checked"]["report"]["verdict"]=="cant_port" and not closed["evidence"]["sha512_verified"]
        assert request(port,"/api/check?mod=tampered")[0]==422
        assert request(port,"/api/check?mod=missing")[0]==422
        for i in range(12):assert request(port,f"/api/check?mod=unique{i}")[0]==200
        assert request(port,"/api/check?mod=extra",headers={"CF-Connecting-IP":"203.0.113.45"})[0]==429
        assert request(port,"/api/check?mod=small")[1]["x-hopper-cache"]=="hit"
    with server(proof,"--live-modrinth","--cache",str(cache)) as port:
        status,headers,body=request(port,"/api/check-native?mod=small")
        assert status==200 and headers["x-hopper-cache"]=="hit" and json.loads(body)==envelope
    print("PASS injected live HTTP ready/stopped/tamper/missing, compat+evidence, 30-unit limit, header spoof refusal and persistent cache")
    if oracle:
        # Recover the exact generated fixture bytes from the checked-in test source.
        source=Path(__file__).with_name("server_tests.blood").read_text()
        jar=bytes.fromhex(re.search(r'const LIVE_TEST_JAR:str="([a-f0-9]+)"',source)[1])
        f=work/"small.jar";f.write_bytes(jar)
        project={"project_type":"mod","slug":"small","title":"Small","icon_url":"https://cdn.modrinth.com/icon.png","license":{"id":"MIT"},"source_url":"https://github.com/a/b","loaders":["fabric"],"game_versions":["26.3"]}
        versions=[{"id":"smallv1","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[{"primary":True,"filename":"small.jar","url":"https://cdn.modrinth.com/data/small.jar","size":len(jar),"hashes":{"sha512":hashlib.sha512(jar).hexdigest()}}]}]
        stopped={**project,"slug":"closed","license":{"id":"All-Rights-Reserved"}}
        inp=work/"oracle.json";inp.write_text(json.dumps([{"project":project,"versions":versions,"slug":"small","jar":str(f)},{"project":stopped,"versions":[],"slug":"closed","jar":str(f)}]))
        expected=json.loads(subprocess.check_output([oracle,inp],text=True))
        assert len(expected)==2 and expected[0]["ok"] and expected[1]["ok"]
        assert envelope["checked"]==expected[0]["value"]
        assert closed["checked"]==expected[1]["value"]
        print("PASS exact original Rust Checked wire JSON for ready and stopped")
print("OK full live HTTP regression; no external networking")
