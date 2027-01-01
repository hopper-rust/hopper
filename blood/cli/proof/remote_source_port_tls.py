#!/usr/bin/env python3
"""Actual native explicit remote source port; disposable authenticated TLS fixtures only."""
import argparse
import copy
import difflib
import http.server
import json
import os
import pathlib
import shutil
import ssl
import subprocess
import tempfile
import threading
import urllib.parse
import zipfile
from online_source_port_tls import make_cases, inventory, helper_runtime, sha, build_fit_oracle, build_generate_oracle


def build_version_oracle(repo,work,cargo):
    d=work/'version-oracle';(d/'src').mkdir(parents=True)
    shutil.copyfile(repo/'Cargo.lock',d/'Cargo.lock')
    (d/'Cargo.toml').write_text('[package]\nname="remote-source-version-oracle"\nversion="0.1.0"\nedition="2024"\n[dependencies]\nhopper-core={path='+json.dumps(str(repo/'core'))+',features=["convert","modrinth"]}\nserde_json="1"\n')
    (d/'src/main.rs').write_text('''use hopper_core::mod_page::{self,Resolved};
fn main(){
 let a:Vec<_>=std::env::args().collect();
 let q:serde_json::Value=serde_json::from_slice(&std::fs::read(&a[1]).unwrap()).unwrap();
 let p=mod_page::read_project(&q["project"],q["slug"].as_str().unwrap()).unwrap();
 let picked=mod_page::plan(&q["project"],p,&q["versions"],q["game"].as_str(),200u64<<20).unwrap();
 let Resolved::Ready(_,v)=picked else{panic!()};
 println!("{}",serde_json::json!({"id":v.id,"file_name":v.file_name,"file_url":v.file_url,"size":v.size,"sha512":v.sha512,"games":v.games}));
}
''')
    env=os.environ.copy();target=pathlib.Path(env.get('CARGO_TARGET_DIR',d/'target')).absolute();env['CARGO_TARGET_DIR']=str(target)
    subprocess.run([cargo,'build','--quiet','--manifest-path',d/'Cargo.toml'],check=True,env=env)
    return target/'debug/remote-source-version-oracle'


def remote_cases(work,notice):
    cases=make_cases(work,notice)
    base=next(c for c in cases if c['name']=='tag-full')
    extras=['version-project-mismatch','duplicate-version','ambiguous-primary','missing-sha','zero-size','remote-wrong-size',
            'project-redirect','versions-redirect','cdn-redirect','slug-mismatch','unexpected-primary','wrong-digest-after-download']
    for i,name in enumerate(extras):
        c=copy.deepcopy(base);c['name']=name;c['flags']={name:True};c['repo']='https://github.com/fixture/'+name
        c['pid']=f'remoteextra{i:02}';c['project'].update(id=c['pid'],slug=name,source_url=c['repo'])
        c['version'].update(id=f'remoteversion{i:02}',project_id=c['pid'])
        for suffix,b in [('tag.zip',c['tag_zip']),('head.zip',c['head_zip']),('refs',c['packets'])]:(work/(name+'.'+suffix)).write_bytes(b)
        cases.append(c)
    for c in cases:
        f=c['flags'];v=copy.deepcopy(c['version'])
        # Local path still uses a non-primary exact match. The remote fixture
        # has a different list with one original primary file.
        good=copy.deepcopy(v['files'][1]);good.update(filename='remote-primary.jar',primary=True,url=f"https://cdn.modrinth.com/data/{c['name']}/remote-primary.jar")
        decoy=copy.deepcopy(v['files'][0]);decoy.update(primary=False,url=f"https://cdn.modrinth.com/data/{c['name']}/wrong.jar")
        v['files']=[decoy,good];v['loaders']=['fabric']
        if f.get('version-project-mismatch'):v['project_id']='foreign'
        if f.get('ambiguous-primary'):decoy['primary']=True
        if f.get('missing-sha'):good['hashes']={}
        if f.get('zero-size'):good['size']=0
        if f.get('remote-wrong-size'):good['size']+=1
        if f.get('wrong-digest-after-download'):good['hashes']['sha512']='1'*128
        if f.get('unexpected-primary'):good['url']='https://evil.invalid/source.jar'
        # An earlier upload for the same release but NeoForge. The original
        # selector prefers Fabric, independently of its primary file index.
        other=copy.deepcopy(v);other['id']='other'+v['id'];other['loaders']=['neoforge'];other['files']=[decoy]
        c['remote_versions']=[other,v]+([v] if f.get('duplicate-version') else [])
        c['remote_file']=good
        c['remote_project']=copy.deepcopy(c['project'])
        if f.get('slug-mismatch'):c['remote_project']['slug']='unexpected'
    return cases


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',required=True,type=pathlib.Path);p.add_argument('--build-tree',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--cargo',default='cargo')
    a=p.parse_args();repo=a.repo.resolve();tree=a.build_tree.resolve();assert tree!=repo and tree not in repo.parents and repo not in tree.parents
    with tempfile.TemporaryDirectory(prefix='hopper-remote-source-port-') as tmp:
        work=pathlib.Path(tmp);notice=(repo/'LICENSE').read_text();cases=remote_cases(work,notice)
        byn={c['name']:c for c in cases};byid={c['pid']:c for c in cases};byhash={c['digest']:c for c in cases if not any(k in c['flags'] for k in ('version-project-mismatch','duplicate-version','ambiguous-primary','missing-sha','zero-size','remote-wrong-size','project-redirect','versions-redirect','cdn-redirect','slug-mismatch','unexpected-primary','wrong-digest-after-download'))}
        log=[]
        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def log_message(self,*_):pass
            def reply(self,status,data=b'',redirect=None):
                self.send_response(status);self.send_header('Content-Length',str(len(data)));self.send_header('Connection','close')
                if redirect:self.send_header('Location',redirect)
                self.end_headers()
                try:self.wfile.write(data)
                except (ssl.SSLError,ConnectionResetError,BrokenPipeError):pass
            def do_GET(self):
                host=self.headers.get('Host');parsed=urllib.parse.urlparse(self.path);path=parsed.path
                if host=='api.modrinth.com':
                    if path.startswith('/v2/version_file/'):
                        c=byhash.get(path.split('/')[-1])
                        if c:log.append((c['name'],'file_lookup',self.path));return self.reply(404 if c['flags'].get('unknown') else 200,json.dumps(c['version']).encode())
                    if path.startswith('/v2/project/'):
                        pieces=path.split('/')
                        if len(pieces)==4 and pieces[3] in byid:
                            c=byid[pieces[3]];log.append((c['name'],'project_id',self.path));return self.reply(200,json.dumps(c['project']).encode())
                        if len(pieces)==4 and pieces[3] in byn:
                            c=byn[pieces[3]];log.append((c['name'],'project',self.path))
                            if c['flags'].get('project-redirect'):return self.reply(302,redirect='https://api.modrinth.com/v2/project/elsewhere')
                            return self.reply(404 if c['flags'].get('unknown') else 200,json.dumps(c['remote_project']).encode())
                        if len(pieces)==5 and pieces[3] in byn and pieces[4]=='version':
                            c=byn[pieces[3]];log.append((c['name'],'versions',self.path))
                            if c['flags'].get('versions-redirect'):return self.reply(302,redirect='https://api.modrinth.com/v2/project/elsewhere/version')
                            return self.reply(200,json.dumps(c['remote_versions']).encode())
                if host=='cdn.modrinth.com':
                    pieces=path.split('/');c=byn.get(pieces[2] if len(pieces)>2 else '')
                    if c and path==f"/data/{c['name']}/remote-primary.jar":
                        log.append((c['name'],'jar',self.path))
                        if c['flags'].get('cdn-redirect'):return self.reply(302,redirect='https://cdn.modrinth.com/data/elsewhere/other.jar')
                        return self.reply(200,c['path'].read_bytes())
                if host=='codeload.github.com':
                    parts=path.split('/');c=byn.get(parts[2] if len(parts)>2 else '')
                    if c and path==f"/fixture/{c['name']}/zip/HEAD":
                        log.append((c['name'],'head',self.path));return self.reply(200,c['head_zip'])
                    if c and urllib.parse.unquote(path)==f"/fixture/{c['name']}/zip/refs/tags/{c['tag']}":
                        log.append((c['name'],'tag',self.path))
                        if c['flags'].get('tag_redirect'):return self.reply(302,redirect='https://codeload.github.com/elsewhere/different/zip/HEAD')
                        return self.reply(429 if c['flags'].get('rate') else 200,c['tag_zip'])
                log.append(('UNEXPECTED',host,self.path));return self.reply(404)
            def do_POST(self):
                host=self.headers.get('Host');parts=self.path.split('/');c=byn.get(parts[2].removesuffix('.git') if len(parts)>2 else '')
                n=int(self.headers.get('Content-Length','0'));body=self.rfile.read(n) if n<=4096 else b''
                if host=='github.com' and c and self.path==f"/fixture/{c['name']}.git/git-upload-pack" and self.headers.get('Git-Protocol')=='version=2' and b'command=ls-refs' in body:
                    log.append((c['name'],'refs',self.path))
                    if c['flags'].get('refs_redirect'):return self.reply(307,redirect='https://github.com/elsewhere/different.git/git-upload-pack')
                    return self.reply(200,c['packets'])
                log.append(('UNEXPECTED',host,self.path));return self.reply(404)
        cert=work/'cert.pem';key=work/'key.pem'
        subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=api.modrinth.com','-addext','subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com,DNS:github.com,DNS:codeload.github.com','-keyout',key,'-out',cert],capture_output=True,check=True)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.load_cert_chain(cert,key);server.socket=ctx.wrap_socket(server.socket,server_side=True)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        curl=tree/'blood/network/curl.blood';original=curl.read_text();marker='    args.push("--");args.push(request.url.clone())'
        assert original.count(marker)==1 and '--connect-to' not in original
        routes=''.join(f'    args.push("--connect-to");args.push("{host}:443:127.0.0.1:{server.server_port}")\n' for host in ('api.modrinth.com','cdn.modrinth.com','github.com','codeload.github.com'))
        patched=original.replace(marker,routes+f'    args.push("--cacert");args.push({json.dumps(str(cert))})\n'+marker)
        binary=work/'hopper-loopback-only'
        try:
            curl.write_text(patched)
            subprocess.run(['blood','--frozen','build','hopper.cli.main','--release','--offline','-o',binary],cwd=tree/'blood',check=True,timeout=900)
            curl.write_text(original)
            version_oracle=build_version_oracle(repo,work,a.cargo);fit_oracle,_=build_fit_oracle(repo,work,a.cargo);generate_oracle=build_generate_oracle(repo,work,a.cargo)
            env=dict(os.environ,HOPPER_BLOOD_CORE_DATA_DIR=str(repo/'core/data'))
            for k in ('HOPPER_BLOOD_NATIVE_PORT','HOPPER_RUST_BIN','HOPPER_BLOOD_GENERATOR_BIN'):env.pop(k,None)
            def run(c,target,out,extra=(),local=False,link=False):
                name=str(c['path']) if local else ('https://modrinth.com/mod/'+c['name'] if link else c['name'])
                argv=[binary,'port',name,'--fetch-source','--source-license','MIT','--source-url',c['repo'],'--target',target,'--library',repo/'library','--out',out,*extra]
                before=len(log);r=subprocess.run(argv,capture_output=True,text=True,env=env,cwd=repo,timeout=120)
                return r,log[before:]
            rows=[];guards=[];local_rows=[]
            for case in ('tag-full','head-better'):
                c=byn[case]
                fit=json.loads(subprocess.check_output([fit_oracle,c['path'],work/(case+'.refs'),work/(case+'.tag.zip'),work/(case+'.head.zip'),'26.3','["26.3"]',c['repo']],text=True))
                for target in ('horizon','sunrise'):
                    # Both slug and canonical Modrinth URL exercised; one
                    # explicit original game selection per fixture.
                    game='26.3' if target=='sunrise' else None
                    extra=['--game',game] if game else []
                    out=work/(case+'-'+target);proc,calls=run(c,target,out,extra,link=target=='sunrise')
                    assert proc.returncode==0,(case,target,proc.stdout,proc.stderr,calls)
                    want_calls=['project','versions','jar','refs','tag']+(['head'] if case=='head-better' else [])
                    assert [x[1] for x in calls]==want_calls,(case,target,calls)
                    query=urllib.parse.parse_qs(urllib.parse.urlparse(calls[1][2]).query)
                    assert query.get('game_versions')==(['["26.3"]'] if game else None)
                    assert query.get('loaders')==['["fabric","neoforge"]']
                    q=work/'version.json';q.write_text(json.dumps({'project':c['remote_project'],'versions':c['remote_versions'],'slug':case,'game':game}))
                    chosen=json.loads(subprocess.check_output([version_oracle,q],text=True))
                    got=inventory(out);receipt=json.loads(got['NOTICE-SOURCE-STARTER.json']);pub=receipt['publication']
                    assert receipt['schema']==3 and pub=={'project_slug':case,'version_id':chosen['id'],'file_name':chosen['file_name'],'file_url':chosen['file_url'],'byte_size':chosen['size'],'sha512':chosen['sha512'],'jar_digest_basis':'downloaded_bytes_matching_modrinth_sha512'},(pub,chosen)
                    assert receipt['original_jar_sha512']==sha(c['path'].read_bytes())==chosen['sha512']
                    assert receipt['source_url']==fit['source_url'] and receipt['source_game']==fit['game'] and receipt['jar_class_count']==fit['class_count']
                    assert receipt['selected_files']==[f['path'] for f in fit['files']]
                    assert receipt['source_archive_sha512']==sha(c['head_zip'] if case=='head-better' else c['tag_zip'])
                    assert receipt['source_archive_digest_basis']=='downloaded_bytes_not_independently_attested'
                    assert all(not receipt[k] for k in ('complete','source_bytecode_verified','sdk_compilation_verified','gameplay_verified'))
                    assert got['source-notices/LICENSE']==notice.encode() and got['LICENSE']==notice.encode()
                    assert not any(n.endswith(('.hmod','.smod','.wasm','.dll','.class')) for n in got)
                    req=work/'request.json';req.write_text(json.dumps({'target':target,'build':receipt['sdk'],'title':'Demo','url':'https://modrinth.com/mod/'+case,'license':'MIT','converted_from':fit['source_url'],'source_code':c['repo'],'sha512':chosen['sha512'],'java_files':fit['files']}))
                    ref=work/'original.zip';subprocess.run([generate_oracle,repo/'library',req,c['path'],ref],check=True,timeout=120)
                    with zipfile.ZipFile(ref) as z:want={n.split('/',1)[1]:z.read(n) for n in z.namelist()}
                    unchanged={n:b for n,b in got.items() if n not in ('NOTICE-SOURCE-STARTER.json','source-notices/LICENSE')}
                    suffix=b'\n## Native Blood linked-source starter (incomplete)\n'
                    assert b'was downloaded once' in unchanged['README.md']
                    unchanged['README.md']=unchanged['README.md'].split(suffix,1)[0]
                    differences=sorted(n for n in want.keys()|unchanged.keys() if want.get(n)!=unchanged.get(n))
                    assert set(differences)<={'src/classes/helper.rs'},(case,target,differences)
                    diff=None;runtime=None
                    if differences:
                        n='src/classes/helper.rs';diff=''.join(difflib.unified_diff(want[n].decode().splitlines(True),unchanged[n].decode().splitlines(True),fromfile='original',tofile='native'))
                        runtime=helper_runtime(work/(case+'-'+target+'-runtime'),want[n],unchanged[n]);assert runtime['exact'],runtime
                    rows.append({'case':case,'target':target,'requested_game':game,'exact_version_oracle':True,'exact_source_selection':True,'exact_original_members':len(want)-len(differences),'expected_members':len(want),'differences':differences,'helper_diff':diff,'helper_runtime':runtime,'receipt':receipt,'requests':[x[1] for x in calls]})
                    print(case,target,'remote source project',len(want)-len(differences),'/',len(want),'exact',flush=True)
            # Local route remains independently hash-resolved and uses the
            # previously proven secondary file; no new CDN request or schema change.
            c=byn['tag-full']
            for target in ('horizon','sunrise'):
                out=work/('local-'+target);proc,calls=run(c,target,out,local=True)
                assert proc.returncode==0,(proc.stdout,proc.stderr,calls)
                assert [x[1] for x in calls]==['file_lookup','project_id','refs','tag']
                receipt=json.loads((out/'NOTICE-SOURCE-STARTER.json').read_text())
                assert receipt['schema']==2 and receipt.get('publication') is None and receipt['original_jar_sha512']==c['digest'] and not receipt['complete']
                local_rows.append({'target':target,'receipt':receipt,'requests':[x[1] for x in calls]})
            def deny(label,c,want,extra=(),existing=False):
                out=work/('denied-'+label)
                if existing:out.mkdir();(out/'keep').write_text('keep')
                proc,calls=run(c,'horizon',out,extra)
                assert proc.returncode!=0,(label,proc.stdout,proc.stderr)
                assert [x[1] for x in calls]==want,(label,calls,want)
                if existing:assert inventory(out)=={'keep':b'keep'}
                else:assert not out.exists()
                guards.append({'case':label,'requests':want,'exit':proc.returncode,'diagnostic':proc.stderr.strip(),'output_untouched':True})
            base=byn['tag-full']
            deny('private',base,[],['--private'])
            deny('mixed-offline',base,[],['--source-archive','unused.zip'])
            deny('bad-source-SPDX',base,[],['--source-license','ARR'])
            deny('bad-build',base,[],['--build','invalid'])
            deny('existing',base,[],existing=True)
            deny('dot-segment-slug',dict(base,name='..'),[])
            deny('wrong-repository',base,['project'],['--source-url','https://github.com/other/repo'])
            for n in ('closed-project','missing-source','unknown','project-redirect','slug-mismatch'):
                deny(n,byn[n],['project'])
            for n in ('wrong-project','version-project-mismatch','duplicate-version','ambiguous-primary','missing-sha','zero-size','versions-redirect','unexpected-primary','wrong-file'):
                deny(n,byn[n],['project','versions'])
            for n in ('closed-jar','wrong-digest-after-download','remote-wrong-size','cdn-redirect'):
                deny(n,byn[n],['project','versions','jar'])
            for n in ('bad-source-license','case-collision','rate','tag-redirect'):
                deny(n,byn[n],['project','versions','jar','refs','tag'])
            deny('refs-redirect',byn['refs-redirect'],['project','versions','jar','refs'])
            # Existing ordinary source-linked remote path without opt-in still
            # refuses rather than requesting the repository automatically.
            out=work/'ordinary-no-fetch';before=len(log)
            proc=subprocess.run([binary,'port',base['name'],'--library',repo/'library','--out',out],capture_output=True,text=True,env=env,cwd=repo,timeout=120)
            calls=[x[1] for x in log[before:]]
            assert proc.returncode!=0 and not out.exists() and calls==['project','versions','jar'],(proc.stdout,proc.stderr,calls)
            guards.append({'case':'ordinary-no-opt-in','requests':calls,'exit':proc.returncode,'output_untouched':True})
            assert not any(x[0]=='UNEXPECTED' for x in log),log
            result={'scope':'Actual explicit native port command, disposable release checkout with only TLS socket/CA shim. Unchanged Rust version selection, source fitting and original project generation freshly compiled as oracles. Synthetic data only; no external requests, gameplay, SDK compile, or installable packages.',
                    'remote_projects':len(rows),'exact_version_and_source':len(rows),'local_regressions':local_rows,'rows':rows,'guards':guards,'guards_passed':len(guards),
                    'exact_original_members':sum(r['exact_original_members'] for r in rows),'expected_members':sum(r['expected_members'] for r in rows),
                    'total_requests':len(log),'selected_jar_downloads':sum(x[1]=='jar' for x in log),'success_jar_downloads':len(rows),'test_binary_sha512':sha(binary.read_bytes())}
            a.out.write_text(json.dumps(result,indent=2)+'\n')
            print('Remote source projects:',len(rows),'local regressions:',len(local_rows),'guards:',len(guards),'exact version/source:',len(rows),'members:',result['exact_original_members'],'/',result['expected_members'])
        finally:
            curl.write_text(original);server.shutdown();thread.join(timeout=10);server.server_close()
if __name__=='__main__':main()
