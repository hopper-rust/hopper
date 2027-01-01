#!/usr/bin/env python3
"""Loopback-only TLS export with actual upstream Rust generator/report/selection oracle.
No external service is contacted; supplied, independently verified fixture JARs are read locally.
"""
import argparse,hashlib,http.server,io,json,os,pathlib,re,ssl,struct,subprocess,sys,tempfile,threading,urllib.parse,zipfile
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument("mixed_jar",type=pathlib.Path)
ap.add_argument("craftable_jar",type=pathlib.Path)
ap.add_argument("output_dir",type=pathlib.Path)
args=ap.parse_args()
args.output_dir.mkdir(mode=0o700,parents=True,exist_ok=False)
u2=lambda i:struct.pack('>H',i)
def cls(name):
    def text(v):
        raw=v.encode();return b'\1'+u2(len(raw))+raw
    return bytes.fromhex('cafebabe000000410009')+text(name)+b'\7\0\1'+text('net/minecraft/client/Minecraft')+b'\7\0\3'+text('getInstance')+text('()V')+b'\x0c\0\5\0\6\x0a\0\4\0\7'+u2(33)+u2(2)+u2(0)*5
resources={
    'assets/demo/textures/a.png':b'\x00\x11\x22 texture',
    'assets/demo/sounds.json':b'{"ding":{}}',
    'assets/demo/lang/en_us.json':b'{"name":"Demo"}',
    'assets/minecraft/atlases/a.json':b'{}',
    'assets/minecraft/fonts/a.json':b'{}',
    'data/demo/recipe/a.json':b'{}',
    'data/demo/tags/item/a.json':b'{}',
    'data/minecraft/tags/item/a.json':b'{}',
}
code_resources={k:v for k,v in resources.items() if k.startswith('assets/demo/') or k.startswith('assets/minecraft/atlases/') or k.startswith('data/demo/recipe/')}
NAMES=['data','code','only-inner','sunrise','old','left-only','big-data','bad-id','empty-dir']
NOTICE='Synthetic fixture; not a third-party mod.'
LICENSE='Permission is hereby granted, free of charge, to any person obtaining a copy of this software.'
expected_resources={}
def jar(name):
    code=name in {'code','only-inner','sunrise','old','left-only'}
    items={'fabric.mod.json':json.dumps({'id':'x' if name=='bad-id' else 'demo','name':'Fixture','version':'1.0.0','license':'MIT',**({'entrypoints':{'main':['demo.Main$Inner' if name=='only-inner' else 'demo.Main']}} if code else {})}).encode(),
           'LICENSE':LICENSE.encode(),'NOTICE':NOTICE.encode()}
    if code:
        if name=='only-inner':items['demo/Main$Inner.class']=cls('demo/Main$Inner')
        else:
            items['demo/Main.class']=cls('demo/Main');items['demo/Other.class']=cls('demo/Other')
    selected=resources.copy()
    if name=='left-only':selected={k:v for k,v in selected.items() if k.startswith('data/') and '/tags/' in k}
    if name=='empty-dir':selected={};items['assets/demo/textures/']=b''
    items.update(selected)
    if name=='big-data':items['padding.bin']=b'x'*((16<<20)+1234)
    expected_resources[name]=selected if name in {'data','only-inner','big-data','bad-id'} else code_resources if name=='code' else {}
    dst=io.BytesIO()
    with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for p,b in items.items():z.writestr(p,b,compress_type=zipfile.ZIP_STORED if p=='padding.bin' else zipfile.ZIP_DEFLATED)
    return dst.getvalue()
JARS={n:jar(n) for n in NAMES}
JARS["data"]=args.mixed_jar.read_bytes()
JARS["big-data"]=args.craftable_jar.read_bytes()
SOURCE_FILES=[
    {'path':'26.2/src/main/java/demo/Main.java','text':'package demo; class Main { int release=262; }'},
    {'path':'26.3/src/main/java/demo/Main.java','text':'package demo; class Main { int release=263; }'},
    {'path':'src/main/java/demo/Other.java','text':'package demo; class Other {}'},
    {'path':'src/main/java/demo/Absent.java','text':'package demo; class Absent {}'},
]
def source_archive():
    dst=io.BytesIO()
    with zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr('repo-tag/LICENSE',LICENSE);z.writestr('repo-tag/NOTICE',NOTICE)
        for f in SOURCE_FILES:z.writestr('repo-tag/'+f['path'],f['text'])
        z.writestr('repo-tag/src/test/java/demo/Main.java','not a production source')
        z.writestr('repo-tag/neoforge/src/main/java/demo/Other.java','not a Fabric source')
    return dst.getvalue()
SOURCE=source_archive()
PROJECTS={n:{'project_type':'mod','slug':n,'title':n.title(),'icon_url':None,'license':{'id':'All-Rights-Reserved' if n=='closed' else 'MIT'},
              'source_url':'https://github.com/a/b','loaders':['fabric'],'game_versions':['26.3']} for n in NAMES+['closed']}
VERSIONS={n:[{'id':n.replace('-','')+'v1','version_number':'1.0.0','loaders':['fabric'],'game_versions':['26.3'],'files':[
    {'primary':True,'filename':n+'.jar','url':'https://cdn.modrinth.com/data/'+n+'.jar','size':len(body),'hashes':{'sha512':hashlib.sha512(body).hexdigest()}}]}] for n,body in JARS.items()}
PROJECTS["data"]["game_versions"]=["26.4.1"]
VERSIONS["data"][0]["game_versions"]=["26.4.1"]
PROJECTS["big-data"].update(slug="craftable-items-mod",title="Craftable Items",game_versions=["26.4.1"])
VERSIONS["big-data"][0].update(version_number="1.9.0",game_versions=["26.4.1"])
VERSIONS["big-data"][0]["files"][0]["filename"]="craftable-items-1.9.0.jar"
VERSIONS["craftable-items-mod"]=VERSIONS["big-data"]
REQUESTS=[]
class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(self,*_):pass
    def respond(self,status,body=b'',**headers):
        self.send_response(status);self.send_header('Content-Length',str(len(body)));self.send_header('Connection','close')
        for key,val in headers.items():self.send_header(key.replace('_','-'),val)
        self.end_headers()
        try:self.wfile.write(body)
        except (BrokenPipeError,ConnectionResetError,ssl.SSLError):pass
    def do_POST(self):
        host=self.headers.get('Host');size=int(self.headers.get('Content-Length','0'));body=self.rfile.read(size) if size<=4096 else b''
        REQUESTS.append({'host':host,'path':self.path,'method':'POST','range':None})
        if host=='github.com' and self.path=='/a/b.git/git-upload-pack':
            lines=['aa11 HEAD symref-target:refs/heads/main\n','aa11 refs/heads/main\n','bb11 refs/tags/v1.0.0+26.3\n']
            self.respond(200,(''.join(f'{len(x)+4:04x}{x}' for x in lines)+'0000').encode())
        else:self.respond(404)
    def do_GET(self):
        host=self.headers.get('Host');span=self.headers.get('Range');path=urllib.parse.urlparse(self.path).path
        REQUESTS.append({'host':host,'path':self.path,'method':'GET','range':span})
        if host=='api.modrinth.com':
            parts=path.split('/')
            if len(parts)==4 and parts[3] in PROJECTS:self.respond(200,json.dumps(PROJECTS[parts[3]]).encode())
            elif len(parts)==5 and parts[4]=='version' and parts[3] in VERSIONS:self.respond(200,json.dumps(VERSIONS[parts[3]]).encode())
            else:self.respond(404)
        elif host=='cdn.modrinth.com' and path.startswith('/data/') and path.endswith('.jar'):
            name=path[6:-4];body=JARS.get(name)
            if body is None:self.respond(404);return
            if span:
                m=re.fullmatch(r'bytes=(\d+)-(\d+)',span)
                if not m:self.respond(416);return
                start,end=map(int,m.groups())
                if not 0<=start<=end<len(body):self.respond(416);return
                self.respond(206,body[start:end+1],Content_Range=f'bytes {start}-{end}/{len(body)}')
            else:self.respond(200,body)
        elif host=='codeload.github.com' and path=='/a/b/zip/refs/tags/v1.0.0%2B26.3':self.respond(200,SOURCE)
        else:self.respond(404)

assert hashlib.sha512(JARS["big-data"]).hexdigest()=="1c42ff7e69cfa7b589b0a5bb6a0591cb2e94929fb40d6bc5b250b23bb03a73a3b12a2161b88e06102cb671359a739a5b4b5e54953fe7c78a497904896e68e2f3"
with tempfile.TemporaryDirectory(prefix='hopper-export-proof-') as tmp:
    tmp=pathlib.Path(tmp);cert=tmp/'cert.pem';key=tmp/'key.pem';out=tmp/'exports';out.mkdir(mode=0o700)
    subprocess.run(['/usr/bin/openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=api.modrinth.com','-addext','subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com,DNS:github.com,DNS:codeload.github.com','-keyout',str(key),'-out',str(cert)],check=True,capture_output=True)
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler)
    tls=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);tls.minimum_version=ssl.TLSVersion.TLSv1_2;tls.load_cert_chain(cert,key)
    server.socket=tls.wrap_socket(server.socket,server_side=True)
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    env=dict(os.environ,HOPPER_EXPORT_PORT=str(server.server_port),HOPPER_EXPORT_CERT=str(cert),HOPPER_EXPORT_DIR=str(out))
    try:
        proc=subprocess.run(['blood','--all-errors','test','network','--engine','native','-k','atomic source and resource export with loopback HTTPS'],cwd=ROOT,env=env,capture_output=True,text=True,timeout=240)
    finally:
        server.shutdown();thread.join(timeout=10);server.server_close()
    print(proc.stdout,proc.stderr)
    if proc.returncode!=0:
        print(json.dumps(REQUESTS,indent=2));raise SystemExit(proc.returncode)
    for n,directory in [("data","mixed"),("big-data","craftable")]:
        save=args.output_dir/directory;save.mkdir(mode=0o700);(save/"data.zip").write_bytes((out/(n+".zip")).read_bytes());(save/"data.zip").chmod(0o600)
        with zipfile.ZipFile(out/(n+".zip")) as copied:
            for name in ("report.json","index.json","original-jar.toml","original-files.md"):
                if name in copied.namelist():(save/name).write_bytes(copied.read(name))
        print("native loopback fixture",n,hashlib.sha512(JARS[n]).hexdigest(),directory)
    # The actual exporter has completed; the consumer/selection oracle is separate.
