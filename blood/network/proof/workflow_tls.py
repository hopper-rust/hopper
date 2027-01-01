#!/usr/bin/env python3
"""Loopback-only end-to-end native Modrinth/GitHub workflow plus original Rust Checked oracle."""
import hashlib
import http.server
import io
import json
import os
import pathlib
import re
import ssl
import subprocess
import sys
import tempfile
import threading
import urllib.parse
import zipfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
requests = []

def jar(name, large):
    dst = io.BytesIO()
    with zipfile.ZipFile(dst, "w", compression=zipfile.ZIP_STORED) as z:
        z.writestr("fabric.mod.json", json.dumps({"id":name,"version":"1","license":"MIT","name":name}))
        z.writestr("assets/demo/lang/en_us.json", "{}")
        if large:
            z.writestr("assets/demo/textures/large.png", b"x" * ((16 << 20) + 1234))
    return dst.getvalue()

def source_archive():
    dst = io.BytesIO()
    with zipfile.ZipFile(dst, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("b-main/LICENSE", "Permission is hereby granted, free of charge, to any person obtaining a copy of this software")
        z.writestr("b-main/src/main/java/demo/Main.java", "class Main {}")
        z.writestr("b-main/src/test/java/demo/Test.java", "class Test {}")
        z.writestr("b-main/neoforge/src/main/java/demo/Neo.java", "class Neo {}")
    return dst.getvalue()

jars = {"small":jar("small",False),"big":jar("big",True)}
source = source_archive()
projects = {
    n:{"project_type":"mod","slug":n,"title":n.title(),"icon_url":"https://cdn.modrinth.com/icon.png",
       "license":{"id":"All-Rights-Reserved" if n=="closed" else "MIT"},"source_url":"https://github.com/a/b",
       "loaders":["fabric"],"game_versions":["26.3"]} for n in ["small","big","closed"]
}
versions = {n:[{"id":n+"v1","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[
    {"primary":True,"filename":n+".jar","url":"https://cdn.modrinth.com/data/"+n+".jar","size":len(body),
     "hashes":{"sha512":hashlib.sha512(body).hexdigest()}}]}] for n,body in jars.items()}

class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self,*_): pass
    def respond(self,code,body=b"",**headers):
        self.send_response(code)
        self.send_header("Content-Length",str(len(body)))
        self.send_header("Connection","close")
        for k,v in headers.items(): self.send_header(k.replace("_","-"),v)
        self.end_headers()
        try: self.wfile.write(body)
        except (BrokenPipeError,ConnectionResetError,ssl.SSLError): pass
    def do_POST(self):
        host=self.headers.get("Host")
        size=int(self.headers.get("Content-Length","0"))
        body=self.rfile.read(size) if size<=4096 else b""
        requests.append({"host":host,"path":self.path,"method":"POST","range":None,"git_packet_body":body.decode("ascii","replace")})
        if host=="github.com" and self.path=="/a/b.git/git-upload-pack":
            lines=["aa11 HEAD symref-target:refs/heads/main\n","aa11 refs/heads/main\n"]
            data=("".join(f"{len(x)+4:04x}{x}" for x in lines)+"0000").encode()
            self.respond(200,data)
        else:self.respond(404)
    def do_GET(self):
        host=self.headers.get("Host")
        range_header=self.headers.get("Range")
        requests.append({"host":host,"path":self.path,"method":"GET","range":range_header})
        path=urllib.parse.urlparse(self.path).path
        if host=="api.modrinth.com":
            parts=path.split("/")
            if len(parts)==4 and parts[3] in projects:
                self.respond(200,json.dumps(projects[parts[3]]).encode())
            elif len(parts)==5 and parts[4]=="version" and parts[3] in versions:
                self.respond(200,json.dumps(versions[parts[3]]).encode())
            else:self.respond(404)
        elif host=="cdn.modrinth.com" and path.startswith("/data/") and path.endswith(".jar"):
            name=path[6:-4]
            if name not in jars:self.respond(404);return
            body=jars[name]
            if range_header:
                match=re.fullmatch(r"bytes=(\d+)-(\d+)",range_header)
                if not match:self.respond(416);return
                start,last=map(int,match.groups())
                if not (0<=start<=last<len(body)):self.respond(416);return
                self.respond(206,body[start:last+1],Content_Range=f"bytes {start}-{last}/{len(body)}")
            else:self.respond(200,body)
        elif host=="codeload.github.com" and path=="/a/b/zip/HEAD":
            self.respond(200,source)
        else:self.respond(404)

if len(sys.argv)!=2:
    raise SystemExit("usage: workflow_tls.py RUST_NETWORK_ORACLE")

with tempfile.TemporaryDirectory(prefix="hopper-workflow-") as tmp:
    tmp=pathlib.Path(tmp); cert=tmp/"cert.pem";key=tmp/"key.pem";result=tmp/"blood.json"
    subprocess.run(["/usr/bin/openssl","req","-x509","-newkey","rsa:2048","-nodes","-days","1",
                    "-subj","/CN=api.modrinth.com","-addext","subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com,DNS:github.com,DNS:codeload.github.com",
                    "-keyout",str(key),"-out",str(cert)],check=True,capture_output=True)
    server=http.server.ThreadingHTTPServer(("127.0.0.1",0),Handler)
    context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.minimum_version=ssl.TLSVersion.TLSv1_2
    context.load_cert_chain(str(cert),str(key))
    server.socket=context.wrap_socket(server.socket,server_side=True)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    env=dict(os.environ,HOPPER_WORKFLOW_PORT=str(server.server_port),HOPPER_WORKFLOW_CERT=str(cert),HOPPER_WORKFLOW_RESULT=str(result))
    try:
        proc=subprocess.run(["blood","test","network","--engine","native","-k","complete remote workflow"],cwd=ROOT,env=env,capture_output=True,text=True,timeout=180)
    finally:
        server.shutdown();thread.join(timeout=10);server.server_close()
    print(proc.stdout)
    if proc.stderr:print(proc.stderr)
    if proc.returncode!=0 or not result.exists():
        print(json.dumps(requests,indent=2))
        raise SystemExit(proc.returncode or 1)
    actual=json.loads(result.read_text())
    fixture=[]
    for n in ["small","big","closed"]:
        path=tmp/(n+".jar")
        if n in jars:path.write_bytes(jars[n])
        fixture.append({"project":projects[n],"versions":versions.get(n,[]),"slug":n,"jar":str(path)})
    f=tmp/"fixture.json";f.write_text(json.dumps(fixture))
    expected=json.loads(subprocess.check_output([sys.argv[1],str(f)],text=True))
    comparisons=[]
    for n,a,e in zip(["small","big","closed"],actual,expected):
        comparisons.append({"fixture":n,"exact_checked_match":e.get("ok")==True and a["checked"]==e.get("value"),
                            "native_checked":a["checked"],"rust_checked":e,"native_evidence":a["evidence"]})
    big_requests=[x for x in requests if x["path"]=="/data/big.jar"]
    refused_requests=[x for x in requests if "/closed" in x["path"]]
    ok=(len(actual)==len(expected)==3 and all(c["exact_checked_match"] for c in comparisons)
        and len(big_requests)>1 and all(x["range"] for x in big_requests)
        and len(refused_requests)==1
        and any(x["method"]=="POST" and x["host"]=="github.com" for x in requests)
        and any(x["host"]=="codeload.github.com" for x in requests))
    result={"passed":ok,"external_network_requests":0,"http_requests":requests,
            "big_range_requests":len(big_requests),"closed_project_requests":len(refused_requests),
            "full_checked_comparisons":comparisons,"test_output":proc.stdout+proc.stderr,
            "fixture_jars":{n:{"bytes":len(b),"sha512":hashlib.sha512(b).hexdigest()}for n,b in jars.items()}}
    (HERE/"workflow-tls-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"passed":ok,"http_requests":len(requests),"big_range_requests":len(big_requests),
                      "exact_matches":sum(c["exact_checked_match"] for c in comparisons)}))
    if not ok:
        for c in comparisons:
            if not c["exact_checked_match"]: print(json.dumps(c,indent=2))
        raise SystemExit(1)
