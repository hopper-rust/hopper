#!/usr/bin/env python3
"""Original Java compiled using actual checksum-pinned APIs → native Blood TLS export.

Only synthetic registry metadata and Git replies are served over loopback; original
JAR/class/source bytes are the actual results of the official ABI compilation.
"""
import argparse,hashlib,http.server,json,os,pathlib,ssl,subprocess,tempfile,threading,urllib.parse,zipfile
ROOT=pathlib.Path(__file__).resolve().parents[3]
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--blood',default='blood');p.add_argument('--test-name',default='official ABI modern Java fixtures through native exporter');a=p.parse_args()
    a.out.mkdir(mode=0o700,parents=True,exist_ok=False)
    manifests=json.loads((a.fixtures/'manifest.json').read_text())
    jars={};sources={};projects={};versions={};repos={};requests=[]
    for m in manifests:
        name=m['name'];slug=m['modrinth_slug'];root=a.fixtures/name/m['game_compiled']
        j=(root/'original.jar').read_bytes();s=(root/'source.zip').read_bytes()
        assert hashlib.sha512(j).hexdigest()==m['jar_sha512'] and hashlib.sha512(s).hexdigest()==m['source_sha512']
        if slug in jars:assert j==jars[slug] and s==sources[slug];continue
        jars[slug]=j;sources[slug]=s;repos[m['source_url'].removeprefix('https://github.com/')]=slug
        projects[slug]={'project_type':'mod','slug':slug,'title':'Synthetic '+name+' official ABI','icon_url':None,'license':{'id':'MIT'},'source_url':m['source_url'],'loaders':['fabric'],'game_versions':m['games']}
        versions[slug]=[{'id':slug.replace('-','')+'v1','version_number':'1.0.0','loaders':['fabric'],'game_versions':m['games'],'files':[{'primary':True,'filename':slug+'.jar','url':'https://cdn.modrinth.com/data/'+slug+'.jar','size':len(j),'hashes':{'sha512':m['jar_sha512']}}]}]
    class Handler(http.server.BaseHTTPRequestHandler):
        protocol_version='HTTP/1.1'
        def log_message(self,*args):pass
        def respond(self,status,body=b'',**headers):
            self.send_response(status);self.send_header('Content-Length',str(len(body)));self.send_header('Connection','close')
            for k,v in headers.items():self.send_header(k.replace('_','-'),v)
            self.end_headers();self.wfile.write(body)
        def do_POST(self):
            host=self.headers.get('Host');num=int(self.headers.get('Content-Length','0'));self.rfile.read(num)
            requests.append({'method':'POST','host':host,'path':self.path})
            if host=='github.com' and self.path.endswith('.git/git-upload-pack') and self.path[1:-len('.git/git-upload-pack')] in repos:
                lines=['aa11 HEAD symref-target:refs/heads/main\n','aa11 refs/heads/main\n','bb11 refs/tags/v1.0.0\n']
                return self.respond(200,(''.join(f'{len(x)+4:04x}{x}' for x in lines)+'0000').encode())
            self.respond(404)
        def do_GET(self):
            host=self.headers.get('Host');path=urllib.parse.urlparse(self.path).path;parts=path.split('/')
            requests.append({'method':'GET','host':host,'path':self.path,'range':self.headers.get('Range')})
            if host=='api.modrinth.com':
                if len(parts)==4 and parts[3] in projects:return self.respond(200,json.dumps(projects[parts[3]]).encode())
                if len(parts)==5 and parts[3] in versions and parts[4]=='version':return self.respond(200,json.dumps(versions[parts[3]]).encode())
            if host=='cdn.modrinth.com' and path.startswith('/data/') and path.endswith('.jar'):
                slug=path[6:-4]
                if slug in jars:return self.respond(200,jars[slug])
            if host=='codeload.github.com' and '/zip/' in path:
                repo,ref=path[1:].split('/zip/',1)
                if repo in repos and ref in ('refs/tags/v1.0.0','refs/heads/main'):return self.respond(200,sources[repos[repo]])
            self.respond(404)
    with tempfile.TemporaryDirectory(prefix='hopper-modern-export-') as t:
        tmp=pathlib.Path(t);cert=tmp/'cert.pem';key=tmp/'key.pem'
        subprocess.run(['/usr/bin/openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=api.modrinth.com','-addext','subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com,DNS:github.com,DNS:codeload.github.com','-keyout',str(key),'-out',str(cert)],check=True,capture_output=True)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);tls=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);tls.minimum_version=ssl.TLSVersion.TLSv1_2;tls.load_cert_chain(cert,key);server.socket=tls.wrap_socket(server.socket,server_side=True)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            env=dict(os.environ,HOPPER_AUTOPORT_MODERN_PORT=str(server.server_port),HOPPER_AUTOPORT_MODERN_CERT=str(cert),HOPPER_AUTOPORT_MODERN_DIR=str(a.out.resolve()),HOPPER_AUTOPORT_MODERN_LIBRARY=str(ROOT/'library'))
            proc=subprocess.run([a.blood,'--all-errors','test','network','--engine','native','-k',a.test_name],cwd=ROOT/'blood',env=env,capture_output=True,text=True,timeout=300)
        finally:
            server.shutdown();thread.join(timeout=10);server.server_close()
    result={'synthetic_registry':True,'original_classes_compiled_against_real_official_apis':True,'external_network_during_export':False,'native_test_exit':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,'requests':requests,'fixtures':[]}
    if proc.returncode==0:
        for m in manifests:
            name=m['name'];game=m['game_compiled'];root=a.fixtures/name/game;path=a.out/f'{name}-{game}.zip'
            with zipfile.ZipFile(path) as z:
                i=json.loads(z.read('index.json'));r=json.loads(z.read('report.json'));scan=r['checked']['report']['scan']
                assert i['source']['class_count']==len(m['classes']) and set(i['source']['paths'])==set(m['sources'])
                assert i['source']['game']==game and i['source']['source_url']==m['source_url']+'/tree/v1.0.0'
                assert i['sha512']==m['jar_sha512']
                for rel,sha in m['sources'].items():assert hashlib.sha512(z.read('sources/'+rel)).hexdigest()==sha
                assert z.read('licenses/jar/LICENSE')==z.read('licenses/source/LICENSE')
                result['fixtures'].append({'name':name,'game':game,'analysis':str(path),'index':i,'scan':scan})
    (a.out/'export-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(proc.stdout,proc.stderr)
    print(json.dumps([{'name':x['name'],'game':x['game'],'analysis':x['analysis'],'unknown':x['scan']['unknown'],'mapped':[(m['entry'],m['status']) for m in x['scan']['mapped']]} for x in result['fixtures']],indent=2))
    if proc.returncode:raise SystemExit(proc.returncode)
if __name__=='__main__':main()
