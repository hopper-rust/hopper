#!/usr/bin/env python3
"""Exercise the packaged native server/WASM from an extracted standalone archive."""
import argparse,contextlib,hashlib,http.client,json,os,pathlib,shutil,signal,socket,subprocess,sys,tarfile,tempfile,time
from pathlib import Path,PurePosixPath
from smoke_concurrency import request,server

def sha(b):return hashlib.sha256(b).hexdigest()
def extract(archive,where):
    with tarfile.open(archive,'r:gz') as t:
        seen=set()
        for m in t.getmembers():
            p=PurePosixPath(m.name)
            assert not p.is_absolute() and '..' not in p.parts and p.parts[0]=='hopper-server' and m.name not in seen
            assert m.isfile() or m.isdir()
            seen.add(m.name)
        t.extractall(where,filter='data')
    return where/'hopper-server'

@contextlib.contextmanager
def packaged(root,pathenv,with_browser,via_cli=False):
    with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
    args=[root/'hopper-server','--listen',f'127.0.0.1:{port}','--no-cache'] if with_browser else [root/'bin/hopper-server-blood','--root',root,'--listen',f'127.0.0.1:{port}','--no-cache']
    if via_cli:args=[root/'hopper','server','--listen',f'127.0.0.1:{port}','--no-cache']
    env={**os.environ,'PATH':str(pathenv)}
    for name in ('HOPPER_RUST_BIN','HOPPER_RUST_SERVER_BIN','CARGO_HOME','RUSTUP_HOME'):env.pop(name,None)
    with tempfile.TemporaryFile() as log:
        p=subprocess.Popen(list(map(str,args)),cwd=root.parent,env=env,stdout=log,stderr=log,start_new_session=True)
        try:
            for _ in range(600):
                if p.poll() is not None:log.seek(0);raise RuntimeError(log.read().decode(errors='replace'))
                try:
                    if request(port,'/api/builds',timeout=.5)[0]==200:break
                except (OSError,http.client.HTTPException):pass
                time.sleep(.05)
            else:raise AssertionError('packaged server startup timeout')
            yield port
        finally:
            if p.poll() is None:os.killpg(p.pid,signal.SIGTERM)
            try:p.wait(10)
            except subprocess.TimeoutExpired:os.killpg(p.pid,signal.SIGKILL);p.wait()
            if p.returncode!=0:log.seek(0);raise RuntimeError(log.read().decode(errors='replace'))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('bundle','archive','rust','source','out'):ap.add_argument('--'+name,required=True,type=Path)
    ap.add_argument('--no-browser-bundle',type=Path);a=ap.parse_args()
    source=a.source.resolve();bundle=a.bundle.resolve()
    verified=subprocess.check_output([sys.executable,bundle/'verify-bundle.py','verify',bundle],text=True).strip()
    evidence={'archive_verify':verified,'bundle_manifest_sha256':sha((bundle/'BUNDLE.json').read_bytes()),'archive_sha256':sha(a.archive.read_bytes())}
    with tempfile.TemporaryDirectory(prefix='hopper-deploy-proof-') as tmp:
        t=Path(tmp);root=extract(a.archive,t)
        assert (root/'BUNDLE.json').read_bytes()==(bundle/'BUNDLE.json').read_bytes()
        assert subprocess.check_output([sys.executable,root/'verify-bundle.py','verify',root],text=True).strip()==verified
        pathenv=t/'native-only-path';pathenv.mkdir();(pathenv/'dirname').symlink_to('/usr/bin/dirname')
        assert shutil.which('cargo',path=str(pathenv)) is None and shutil.which('rustc',path=str(pathenv)) is None
        assert shutil.which('blood',path=str(pathenv)) is None and shutil.which('wasm-bindgen',path=str(pathenv)) is None
        manifest=json.loads((root/'BUNDLE.json').read_text())
        with packaged(root,pathenv,True,via_cli=manifest['with_cli']) as bp,server(a.rust.resolve(),['--listen','127.0.0.1:{PORT}','--library',source/'library','--no-cache'],source) as (rp,_):
            paths=['/api/library/full','/api/library/entries','/api/builds','/api/survey','/api/library','/api/survey/find?q=Sodium','/api/survey/find?q=%C3%A9','/api/survey/find?q=%F0%9F%98%80','/site.css','/logo.png','/favicon.ico','/og.png','/.well-known/security.txt','/sitemap.xml']
            exact=[]
            for x in paths:
                b=request(bp,x);r=request(rp,x)
                assert b[0]==r[0]==200 and b[2]==r[2],(x,b[2][:150],r[2][:150],len(b[2]),len(r[2]))
                exact.append({'route':x,'bytes':len(b[2]),'sha256':sha(b[2])})
            evidence['raw_original_responses']=exact
            if manifest['with_cli']:
                cli_env={k:v for k,v in os.environ.items() if not k.startswith('HOPPER_') and k not in ('CARGO_HOME','RUSTUP_HOME')}
                cli_env['PATH']=str(pathenv)
                def cli(*args):
                    proc=subprocess.run([str(root/'hopper'),*map(str,args)],cwd=t,env=cli_env,capture_output=True,text=True,timeout=60)
                    assert proc.returncode==0,(args,proc.returncode,proc.stderr)
                    return proc.stdout,proc.stderr
                original=subprocess.run([str(a.rust.resolve().parent/'hopper'),'builds'],cwd=t,capture_output=True,text=True,check=True)
                got,error=cli('builds');assert got==original.stdout and not error
                got,error=cli('api-builds');assert json.loads(got)==json.loads(request(bp,'/api/builds')[2]) and not error
                got,error=cli('--help');assert 'Usage: hopper check' in got+error
                got,_=cli('server-data','survey-find',root/'survey/all/survey.json','Sodium')
                assert json.loads(got)==json.loads(request(bp,'/api/survey/find?q=Sodium')[2])
                source_folder=t/'local-java';source_folder.mkdir();(source_folder/'Example.java').write_text('public class Example { public static int one() { return 1; } }')
                got,_=cli('convert-native',source_folder,'--json')
                assert isinstance(json.loads(got),dict)
                proof=subprocess.run([sys.executable,root/'scripts/survey.py','--help'],cwd=t,env=cli_env,capture_output=True,text=True,check=True)
                assert '--hopper' in proof.stdout and '--summary-only' in proof.stdout
                evidence['full_cli']={'original_builds_text_exact':True,'api_builds_json_exact':True,'help':True,
                                     'delegated_survey_find_exact':True,'real_local_folder_conversion_json':True,
                                     'original_survey_script_help':True,'server_started_through_cli_wrapper':True}
            route_cases=[]
            for path,m in [('/ports/','GET'),('/ports/foo/bar','GET'),('/ports/foo','POST'),('/api','GET'),('/api/missing','POST'),('/x','POST'),('/api/builds','POST'),('/api/builds','OPTIONS'),('/docs/','GET'),('/%64ocs','GET')]:
                b=request(bp,path,m);r=request(rp,path,m)
                assert b[0]==r[0] and b[1].get('allow')==r[1].get('allow') and b[1].get('location')==r[1].get('location'),(path,m,b[:2],r[:2])
                if r[1].get('content-type','').startswith('text/html'):
                    assert b[1]['content-type']==r[1]['content-type'] and b'Resource not found' not in b[2]
                    assert b'<html' in b[2] and b'<html' in r[2]
                else:assert b[2]==r[2],(path,m,b,r)
                route_cases.append({'route':path,'method':m,'status':b[0],'body_exact_except_preview_html':not r[1].get('content-type','').startswith('text/html')})
            evidence['route_edges']=route_cases
            # Parser retains encoded-slash fail-closed; don't disguise this as exact original programming parity.
            assert request(bp,'/ports%2Ffoo')[0]==400;assert request(rp,'/ports%2Ffoo')[0]==404
            evidence['encoded_slash_boundary']='400 native, 404 original; intentional pinned parser refusal'
            for name in ('hopper_web.js','hopper_web_bg.wasm'):
                b=request(bp,'/web/'+name);assert b[0]==200 and b[2]==(root/'web/pkg'/name).read_bytes()
            browser=source/'blood/browser'
            jar=t/'small.jar';code=t/'code.jar'
            subprocess.run([sys.executable,browser/'make_fixture.py',jar],check=True)
            subprocess.run([sys.executable,browser/'code_fixture.py',code,'flow-keys'],check=True)
            node=shutil.which('node');assert node
            node_output=subprocess.check_output([node,browser/'verify_worker_bridge.mjs',f'http://127.0.0.1:{bp}',jar,code],text=True).strip()
            evidence['wasm_worker']=node_output
            before={x:request(bp,x)[2] for x in ('/site.css','/logo.png','/docs')}
            # Edit only the disposable extracted clone after startup.
            with (root/'server/static/site.css').open('ab') as f:f.write(b'\n/* startup snapshot test */\n')
            with (root/'server/static/docs.html').open('ab') as f:f.write(b'\n<!-- startup snapshot test -->\n')
            (root/'assets/logo.png').write_bytes(b'changed disposable bytes')
            after={x:request(bp,x)[2] for x in before}
            assert before==after
            tamper=subprocess.run([sys.executable,root/'verify-bundle.py','verify',root],capture_output=True,text=True)
            assert tamper.returncode!=0
            evidence['immutable_after_start']={'unchanged_routes':list(before),'tampered_manifest_refused':True}
        # A restart intentionally loads the updated public files from this trusted test clone.
        with packaged(root,pathenv,False) as bp:
            assert request(bp,'/site.css')[2].endswith(b'/* startup snapshot test */\n')
            assert b'startup snapshot test' in request(bp,'/docs')[2]
            assert request(bp,'/logo.png')[2]==b'changed disposable bytes'
            for x in ('/web/check-worker.js','/web/hopper_web.js','/web/hopper_web_bg.wasm'):
                r=request(bp,x);assert r[0]==404 and not r[2] and r[1].get('content-type') is None
            evidence['restart_adopts_changed_files']=True
            evidence['missing_browser_exact_empty_404']=3
        if a.no_browser_bundle:
            n=a.no_browser_bundle.resolve()
            subprocess.check_call([sys.executable,n/'verify-bundle.py','verify',n])
            assert not (n/'web/pkg').exists()
            with packaged(n,pathenv,True) as bp:
                assert all(request(bp,x)[0]==404 and not request(bp,x)[2] for x in ('/web/check-worker.js','/web/hopper_web.js','/web/hopper_web_bg.wasm'))
            evidence['actual_no_browser_bundle']=True
    evidence['native_only_runtime_path']=True
    evidence['boundary']='Actual native Blood executable plus import-free WASM over local loopback, verified fresh archive/extraction; original optimized Rust local oracle; no deployed or live-remote traffic.'
    evidence['pass']=True
    with a.out.open('x') as f:json.dump(evidence,f,indent=2);f.write('\n')
    print(json.dumps(evidence,indent=2))
if __name__=='__main__':main()
