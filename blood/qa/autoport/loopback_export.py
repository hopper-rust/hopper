#!/usr/bin/env python3
"""Feed original compiled fixtures through the native Blood TLS/export path.

Synthetic Modrinth/GitHub-shaped responses bind to 127.0.0.1 with a disposable
test CA. The production curl policy has no override. No actual remote exists.
"""
import argparse,hashlib,http.server,json,os,pathlib,ssl,subprocess,tempfile,threading,urllib.parse,zipfile
from create_fixtures import SOURCE_PATH,source_url
GAMES=("26.4.1","26.3")
ROOT=pathlib.Path(__file__).resolve().parents[3]
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--blood',default='blood');a=p.parse_args()
    a.out.mkdir(mode=0o700,parents=True,exist_ok=False)
    jars={};sources={};projects={};versions={};requests=[];repos={}
    for name in ("guard","key"):
        slug="autoport-"+name;root=a.fixtures/name
        jars[slug]=(root/'original.jar').read_bytes();sources[slug]=(root/'source.zip').read_bytes();repos[source_url(name).removeprefix('https://github.com/')]=slug
        projects[slug]={'project_type':'mod','slug':slug,'title':'Synthetic '+name,'icon_url':None,'license':{'id':'MIT'},'source_url':source_url(name),'loaders':['fabric'],'game_versions':list(GAMES)}
        versions[slug]=[{'id':slug.replace('-','')+'v1','version_number':'1.0.0','loaders':['fabric'],'game_versions':list(GAMES),'files':[{'primary':True,'filename':slug+'.jar','url':'https://cdn.modrinth.com/data/'+slug+'.jar','size':len(jars[slug]),'hashes':{'sha512':hashlib.sha512(jars[slug]).hexdigest()}}]}]
    # Independent synthetic repositories avoid ambiguous mutable tag/source matching.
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
                if slug in jars:
                    return self.respond(200,jars[slug])
            if host=='codeload.github.com' and '/zip/' in path:
                repo,ref=path[1:].split('/zip/',1)
                if repo in repos and ref in ('refs/tags/v1.0.0','refs/heads/main'):return self.respond(200,sources[repos[repo]])
            self.respond(404)
    with tempfile.TemporaryDirectory(prefix='hopper-autoport-tls-') as t:
        tmp=pathlib.Path(t);cert=tmp/'cert.pem';key=tmp/'key.pem'
        subprocess.run(['/usr/bin/openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=api.modrinth.com','-addext','subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com,DNS:github.com,DNS:codeload.github.com','-keyout',str(key),'-out',str(cert)],check=True,capture_output=True)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);tls=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);tls.minimum_version=ssl.TLSVersion.TLSv1_2;tls.load_cert_chain(cert,key)
        server.socket=tls.wrap_socket(server.socket,server_side=True)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        try:
            env=dict(os.environ,HOPPER_AUTOPORT_PORT=str(server.server_port),HOPPER_AUTOPORT_CERT=str(cert),HOPPER_AUTOPORT_DIR=str(a.out.resolve()),HOPPER_AUTOPORT_LIBRARY=str(ROOT/'library'))
            proc=subprocess.run([a.blood,'--all-errors','test','network','--engine','native','-k','compiled Java autoport fixtures through actual native exporter'],cwd=ROOT/'blood',env=env,capture_output=True,text=True,timeout=300)
        finally:
            server.shutdown();thread.join(timeout=10);server.server_close()
    result={'synthetic':True,'external_network':False,'native_test_exit':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,'requests':requests,'fixtures':[]}
    if proc.returncode==0:
        for name in ('guard','key'):
            root=a.fixtures/name
            source=(root/'src/demo/Main.java').read_bytes()
            for game in GAMES:
                path=a.out/f'{name}-{game}.zip'
                with zipfile.ZipFile(path) as z:
                    i=json.loads(z.read('index.json'));r=json.loads(z.read('report.json'))
                    assert z.read('sources/'+SOURCE_PATH)==source
                    assert z.read('licenses/jar/LICENSE')==z.read('licenses/source/LICENSE')
                    assert i['source']['class_count']==1 and i['source']['paths']==[SOURCE_PATH]
                    assert i['source']['game']==game and i['source']['source_url']==source_url(name)+'/tree/v1.0.0'
                    assert i['sha512']==hashlib.sha512((root/'original.jar').read_bytes()).hexdigest()
                    result['fixtures'].append({'name':name,'game':game,'analysis':str(path),'index':i,'scan':r['checked']['report']['scan']})
    (a.out/'export-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(proc.stdout,proc.stderr)
    print(json.dumps([{'name':x['name'],'game':x['game'],'analysis':x['analysis'],'scan':x['scan']}for x in result['fixtures']],indent=2))
    if proc.returncode:raise SystemExit(proc.returncode)
if __name__=='__main__':main()
