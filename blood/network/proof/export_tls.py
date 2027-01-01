#!/usr/bin/env python3
"""Loopback-only TLS export with actual upstream Rust generator/report/selection oracle.
No external service, repository, or copyrighted fixture is contacted or copied.
"""
import hashlib,http.server,io,json,os,pathlib,re,ssl,struct,subprocess,sys,tempfile,threading,urllib.parse,zipfile
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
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

if len(sys.argv)!=2:raise SystemExit('usage: export_tls.py RUST_EXPORT_ORACLE')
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
    fixtures=[]
    for n in NAMES:
        path=tmp/(n+'.jar');path.write_bytes(JARS[n]);f={'project':PROJECTS[n],'versions':VERSIONS[n],'slug':n,'jar':str(path),'target':'sunrise' if n=='sunrise' else 'horizon','date':'2026-11-23' if n=='old' else '2026-12-31'}
        if n=='code':f.update(source_files=SOURCE_FILES,classes=['demo/Main','demo/Other'])
        fixtures.append(f)
    fixture=tmp/'fixture.json';fixture.write_text(json.dumps(fixtures));expected=json.loads(subprocess.check_output([sys.argv[1],str(fixture)],text=True))
    comparisons=[]
    for n,e in zip(NAMES,expected):
        path=out/(n+'.zip');row={'fixture':n,'oracle_ok':e.get('ok',False),'archive_exists':path.is_file()}
        if path.is_file() and e.get('ok'):
            with zipfile.ZipFile(path) as z:
                report=json.loads(z.read('report.json'));index=json.loads(z.read('index.json'));names=z.namelist()
                native_manifest=z.read('original-jar.toml').decode() if 'original-jar.toml' in names else None
                native_readme=z.read('original-files.md').decode() if 'original-files.md' in names else None
                orig=e['value'];actual={p.removeprefix('resources/'):z.read(p) for p in names if p.startswith('resources/')}
                row.update(checked_exact=report['checked']==orig['checked'],manifest_exact=(native_manifest in orig['manifest'] if native_manifest is not None else '# The original\'s own files' not in orig['manifest']),
                    readme_exact=(native_readme in orig['readme'] if native_readme is not None else '## The original\'s files' not in orig['readme']),
                    resource_bytes_exact=actual==expected_resources[n],resource_paths=sorted(actual),
                    source_exact=not any(p.startswith('sources/') for p in names),notices_exact=z.read('licenses/jar/LICENSE')==LICENSE.encode() and z.read('licenses/jar/NOTICE')==NOTICE.encode(),
                    secure_mode=(path.stat().st_mode&0o077)==0,evidence=report['evidence'])
                if n=='code':
                    expected_src=orig['source'];native_src={p.removeprefix('sources/'):z.read(p).decode() for p in names if p.startswith('sources/')}
                    row['source_exact']=native_src=={f['path']:f['text'] for f in expected_src['files']} and index['source']['ref_value']==expected_src['ref_value'] and z.read('licenses/source/LICENSE')==LICENSE.encode() and z.read('licenses/source/NOTICE')==NOTICE.encode()
                if not row['checked_exact']:row.update(native_checked=report['checked'],rust_checked=orig['checked'])
                if not row['manifest_exact']:row.update(native_manifest=native_manifest,rust_manifest=orig['manifest'])
                if not row['readme_exact']:row.update(native_readme=native_readme,rust_readme=orig['readme'])
        else:row['error']=e.get('error')
        comparisons.append(row)
    cdn={n:[r for r in REQUESTS if r['host']=='cdn.modrinth.com' and r['path']=='/data/'+n+'.jar'] for n in NAMES}
    big=cdn['big-data'];closed=[r for r in REQUESTS if '/closed' in r['path']]
    good_requests=all(len(cdn[n])==1 and cdn[n][0]['range'] is None for n in NAMES if n!='big-data') and len(big)>1 and all(r['range'] for r in big) and len(closed)==1
    predicates=['oracle_ok','archive_exists','checked_exact','manifest_exact','readme_exact','resource_bytes_exact','source_exact','notices_exact','secure_mode']
    ok=all(all(row.get(k) is True for k in predicates) for row in comparisons) and good_requests and sorted(p.name for p in out.iterdir())==sorted(n+'.zip' for n in NAMES)
    result={'passed':ok,'external_network_requests':0,'single_jar_acquisition_per_export':good_requests,'requests':REQUESTS,'comparisons':comparisons,'native_test_output':proc.stdout+proc.stderr}
    (HERE/'export-tls-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'passed':ok,'cases':len(comparisons),'exact_cases':sum(all(row.get(k) is True for k in predicates) for row in comparisons),'requests':len(REQUESTS),'big_ranges':len(big)}))
    if not ok:
        for row in comparisons:
            bad=[k for k in predicates if not row.get(k)]
            if bad:print(row['fixture'],bad,row.get('error',''))
        raise SystemExit(1)
