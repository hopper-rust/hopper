#!/usr/bin/env python3
"""Real native port command with a disposable test-only TLS socket redirect."""
import argparse
import hashlib
import difflib
import http.server
import io
import json
import os
import pathlib
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
import urllib.parse
import zipfile

HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'network/proof'))
from local_source_fit_tls import build_oracle as build_fit_oracle
sys.path.insert(0,str(HERE.parents[1]/'generator/proof'))
from native_upstream_source_differential import build_oracle as build_generate_oracle,class_stub


def sha(b):return hashlib.sha512(b).hexdigest()
def zipped(entries):
    data=io.BytesIO()
    with zipfile.ZipFile(data,'w',zipfile.ZIP_DEFLATED) as z:
        for path,body in entries:z.writestr(path,body)
    return data.getvalue()

def make_cases(work,license_):
    opts={
        'tag-full':{},'head-better':{'tag_short':True},
        'wrong-file':{'wrong_file':True},'wrong-project':{'wrong_project':True},
        'closed-project':{'closed_project':True},'closed-jar':{'closed_jar':True},
        'bad-source-license':{'bad_source_license':True},'case-collision':{'collision':True},
        'rate':{'rate':True},'tag-redirect':{'tag_redirect':True},'refs-redirect':{'refs_redirect':True},'unknown':{'unknown':True},'missing-source':{'missing_source':True},
    }
    files=[('Main.java','package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component; class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{c.player.sendSystemMessage(Component.literal("Linked source fixture"));});}}'),
           ('Helper.java','package demo; class Helper {int plus(int n){return n+1;}}')]
    result=[]
    for i,(name,flags) in enumerate(opts.items()):
        jar=zipped([('fabric.mod.json',json.dumps({'schemaVersion':1,'id':'demo','version':'1.0.0','name':'Demo','environment':'client','license':'MIT'})),
                    ('LICENSE','All rights reserved. No copying.' if flags.get('closed_jar') else license_),
                    ('demo/Main.class',class_stub('demo/Main',True)),('demo/Helper.class',class_stub('demo/Helper')),
                    ('assets/demo/lang/en_us.json','{"key.demo.go":"Go"}'),('data/demo/recipe/example.json','{}'),('fixture.txt',name)])
        p=work/(name+'.jar');p.write_bytes(jar);digest=sha(jar)
        repo='https://github.com/fixture/'+name;pid=f'project{i:02}';tag='v1.0.0+26.3'
        def archive(rows,bad=False,collision=False):
            entries=[('fixture-main/LICENSE','MIT synthetic, missing canonical grant' if bad else license_)]
            entries.extend(('fixture-main/src/main/java/demo/'+path,text) for path,text in rows)
            if collision:entries.append(('fixture-main/src/main/java/demo/main.java','class Collision {}'))
            return zipped(entries)
        t=archive(files[:1] if flags.get('tag_short') else files,flags.get('bad_source_license'),flags.get('collision'))
        h=archive(files)
        packets=''.join(f'{len(x)+4:04x}{x}' for x in ['abc HEAD symref-target:refs/heads/main\n','abc refs/heads/main\n',f'def refs/tags/{tag}\n']).encode()+b'0000'
        for suffix,body in [('tag.zip',t),('head.zip',h),('refs',packets)]:(work/(name+'.'+suffix)).write_bytes(body)
        wrong={'filename':'wrong-primary.jar','url':f'https://cdn.modrinth.com/data/{name}/wrong-primary.jar','size':1,'primary':True,'hashes':{'sha512':'0'*128}}
        correct={'filename':'secondary.jar','url':f'https://cdn.modrinth.com/data/{name}/secondary.jar','size':len(jar),'primary':False,'hashes':{'sha512':'0'*128 if flags.get('wrong_file') else digest}}
        version={'id':f'version{i:02}','project_id':pid,'version_number':'1.0.0','game_versions':['26.3'],'files':[wrong,correct]}
        project={'id':'wrongid' if flags.get('wrong_project') else pid,'slug':name,'title':'Demo','project_type':'mod','license':{'id':'All-Rights-Reserved' if flags.get('closed_project') else 'MIT'},'source_url':None if flags.get('missing_source') else repo}
        result.append(dict(name=name,path=p,repo=repo,pid=pid,digest=digest,tag=tag,version=version,project=project,tag_zip=t,head_zip=h,packets=packets,flags=flags))
    return result


def inventory(out):return {str(p.relative_to(out)):p.read_bytes() for p in out.rglob('*') if p.is_file()} if out.is_dir() else {}

def helper_runtime(work,expected,actual):
    results=[]
    for label,body in [('original',expected),('native',actual)]:
        d=work/label;d.mkdir(parents=True);(d/'helper.rs').write_bytes(body)
        method=body.decode().split('pub fn plus',1)[1].split(')',1)[0]
        call='helper::Helper::plus(n)' if 'self' not in method else 'h.plus(n)'
        (d/'main.rs').write_text('mod helper; fn main(){let mut h=helper::Helper{};for n in -200..=200{println!("{}",'+call+');}}')
        p=subprocess.run(['rustc','--edition=2024',d/'main.rs','-o',d/'helper-test'],capture_output=True,text=True)
        if p.returncode:return {'exact':False,'compiler_diagnostic':p.stderr[:3000]}
        results.append(subprocess.check_output([d/'helper-test']))
    return {'exact':results[0]==results[1],'inputs':401,'stdout_sha512':sha(results[0])}



def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--repo',required=True,type=pathlib.Path);ap.add_argument('--build-tree',required=True,type=pathlib.Path,help='disposable isolated source snapshot, never the production checkout')
    ap.add_argument('--out',required=True,type=pathlib.Path);ap.add_argument('--cargo',default='cargo')
    a=ap.parse_args();repo=a.repo.resolve();tree=a.build_tree.resolve()
    assert repo!=tree and repo not in tree.parents and tree not in repo.parents, 'use a separate disposable checkout'
    with tempfile.TemporaryDirectory(prefix='hopper-online-source-port-') as tmp:
        work=pathlib.Path(tmp);notice=(repo/'LICENSE').read_text()
        cases=make_cases(work,notice);byhash={c['digest']:c for c in cases};byid={c['pid']:c for c in cases};byn={c['name']:c for c in cases}
        requests=[]
        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def log_message(self,*_):pass
            def reply(self,status,body=b'',location=None):
                self.send_response(status);self.send_header('Content-Length',str(len(body)));self.send_header('Connection','close')
                if location:self.send_header('Location',location)
                self.end_headers()
                try:self.wfile.write(body)
                except (ssl.SSLError,ConnectionResetError,BrokenPipeError):pass
            def do_GET(self):
                host=self.headers.get('Host');path=urllib.parse.urlparse(self.path).path
                if host=='api.modrinth.com':
                    if path.startswith('/v2/version_file/'):
                        c=byhash.get(path.split('/')[-1])
                        if c:
                            requests.append((c['name'],'file'))
                            assert self.path==f"/v2/version_file/{c['digest']}?algorithm=sha512"
                            return self.reply(404 if c['flags'].get('unknown') else 200,json.dumps(c['version']).encode())
                    if path.startswith('/v2/project/'):
                        c=byid.get(path.split('/')[-1])
                        if c:requests.append((c['name'],'project'));return self.reply(200,json.dumps(c['project']).encode())
                if host=='codeload.github.com':
                    parts=path.split('/');c=byn.get(parts[2] if len(parts)>2 else '')
                    if c and path==f"/fixture/{c['name']}/zip/HEAD":
                        requests.append((c['name'],'head'));return self.reply(200,c['head_zip'])
                    if c and urllib.parse.unquote(path)==f"/fixture/{c['name']}/zip/refs/tags/{c['tag']}":
                        requests.append((c['name'],'tag'))
                        if c['flags'].get('tag_redirect'):return self.reply(302,location='https://codeload.github.com/elsewhere/different/zip/HEAD')
                        return self.reply(429 if c['flags'].get('rate') else 200,c['tag_zip'])
                requests.append(('UNEXPECTED',host,self.path));return self.reply(404)
            def do_POST(self):
                host=self.headers.get('Host');parts=self.path.split('/');c=byn.get(parts[2].removesuffix('.git') if len(parts)>2 else '')
                n=int(self.headers.get('Content-Length','0'));packet=self.rfile.read(n) if n<=4096 else b''
                if host=='github.com' and c and self.path==f"/fixture/{c['name']}.git/git-upload-pack" and self.headers.get('Git-Protocol')=='version=2' and b'command=ls-refs' in packet:
                    requests.append((c['name'],'refs'))
                    if c['flags'].get('refs_redirect'):return self.reply(307,location='https://github.com/elsewhere/different.git/git-upload-pack')
                    return self.reply(200,c['packets'])
                requests.append(('UNEXPECTED',host,self.path));return self.reply(404)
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
            fit_oracle,_=build_fit_oracle(repo,work,a.cargo);generate_oracle=build_generate_oracle(repo,work,a.cargo)
            env=dict(os.environ,HOPPER_BLOOD_CORE_DATA_DIR=str(repo/'core/data'))
            for k in ('HOPPER_BLOOD_NATIVE_PORT','HOPPER_RUST_BIN','HOPPER_BLOOD_GENERATOR_BIN'):env.pop(k,None)
            rows=[];guards=[]
            def run(c,target,output,extra=()):
                args=[str(binary),'port',str(c['path']),'--fetch-source','--source-license','MIT','--source-url',c['repo'],'--target',target,'--library',str(repo/'library'),'--out',str(output),*extra]
                begin=len(requests);proc=subprocess.run(args,capture_output=True,text=True,env=env,cwd=repo,timeout=120)
                return proc,[x[1] for x in requests[begin:]]
            for case in ('tag-full','head-better'):
                c=byn[case]
                fit=json.loads(subprocess.check_output([fit_oracle,c['path'],work/(case+'.refs'),work/(case+'.tag.zip'),work/(case+'.head.zip'),'26.3','["26.3"]',c['repo']],text=True))
                for target in ('horizon','sunrise'):
                    dest=work/(case+'-'+target);proc,calls=run(c,target,dest)
                    assert proc.returncode==0,(case,target,proc.stdout,proc.stderr)
                    got=inventory(dest);r=json.loads(got['NOTICE-SOURCE-STARTER.json'])
                    want_calls=['file','project','refs','tag']+(['head'] if case=='head-better' else [])
                    assert calls==want_calls,(case,target,calls,want_calls)
                    assert r['schema']==2 and r['target']==target and r['original_jar_sha512']==c['digest'] and r['source_url']==fit['source_url'] and r['source_game']==fit['game']
                    assert r['jar_class_count']==fit['class_count'] and r['selected_files']==[f['path'] for f in fit['files']]
                    assert all(not r[k] for k in ('complete','source_bytecode_verified','sdk_compilation_verified','gameplay_verified'))
                    assert r['source_archive_digest_basis']=='downloaded_bytes_not_independently_attested'
                    assert r['source_archive_sha512']==sha(c['head_zip'] if case=='head-better' else c['tag_zip'])
                    assert got['source-notices/LICENSE']==notice.encode() and got['LICENSE']==notice.encode()
                    assert not any(n.endswith(('.hmod','.smod','.wasm','.dll','.class')) for n in got)
                    # Same untouched original converter + generator, using
                    # the original read_source result, actual published digest
                    # and the exact SDK pinned by native starter.
                    q={'target':target,'build':r['sdk'],'title':'Demo','url':'https://modrinth.com/mod/'+case,'license':'MIT','converted_from':fit['source_url'],
                       'source_code':c['repo'],'sha512':c['digest'],'java_files':fit['files']}
                    req=work/'request.json';req.write_text(json.dumps(q));refer=work/'original.zip'
                    subprocess.run([generate_oracle,repo/'library',req,c['path'],refer],check=True,timeout=120)
                    with zipfile.ZipFile(refer) as z:want={x.split('/',1)[1]:z.read(x) for x in z.namelist()}
                    unchanged={n:b for n,b in got.items() if n not in ('NOTICE-SOURCE-STARTER.json','source-notices/LICENSE')}
                    native_readme=unchanged['README.md'];suffix=b'\n## Native Blood linked-source starter (incomplete)\n'
                    assert suffix in native_readme and native_readme.startswith(want['README.md'])
                    unchanged['README.md']=native_readme.split(suffix,1)[0]
                    differences=sorted(n for n in want.keys()|unchanged.keys() if want.get(n)!=unchanged.get(n))
                    assert set(differences)<= {'src/classes/helper.rs'},(case,target,differences)
                    runtime=None;diff=None
                    if differences:
                        k='src/classes/helper.rs'
                        diff=''.join(difflib.unified_diff(want[k].decode().splitlines(True),unchanged[k].decode().splitlines(True),fromfile='original',tofile='native'))
                        runtime=helper_runtime(work/(case+'-'+target+'-runtime'),want[k],unchanged[k])
                        print('Existing class writer difference:',diff,'runtime:',runtime,flush=True)
                    rows.append({'case':case,'target':target,'sdk':r['sdk'],'exact_original_members':len(want)-len(differences),'expected_members':len(want),'differences':differences,'helper_diff':diff,'helper_runtime':runtime,'requests':calls,'receipt':r})
                    print(case,target,len(want)-len(differences),'/',len(want),'exact original members',flush=True)
            def denied(label,c,extra=(),expected=None,existing=False):
                out=work/('denied-'+label)
                if existing:out.mkdir();(out/'keep').write_text('keep')
                proc,calls=run(c,'horizon',out,extra)
                assert proc.returncode!=0,(label,proc.stdout,proc.stderr)
                if expected is not None:assert calls==expected,(label,calls,expected)
                if existing:assert inventory(out)=={'keep':b'keep'}
                else:assert not out.exists(),(label,out)
                guards.append({'case':label,'requests':calls,'exit':proc.returncode,'diagnostic':proc.stderr.strip(),'output_untouched':True})
            ok=byn['tag-full']
            denied('private',ok,['--private'],[])
            denied('mixed-offline',ok,['--source-archive','unused.zip'],[])
            denied('wrong-repo',ok,['--source-url','https://github.com/wrong/repo'],['file','project'])
            denied('existing',ok,existing=True,expected=[])
            denied('wrong-source-spdx',ok,['--source-license','ARR'],[])
            denied('bad-build',ok,['--build','unknown'],[])
            # No final-component symlink reads or publication requests.
            alias=work/'alias.jar';alias.symlink_to(ok['path']);other=dict(ok,path=alias)
            denied('symlink',other,expected=[])
            for n in ('wrong-file','wrong-project','closed-project','closed-jar','bad-source-license','case-collision','rate','tag-redirect','refs-redirect','unknown','missing-source'):
                want=['file','project']
                if n=='unknown':want=['file']
                if n in ('bad-source-license','case-collision','rate','tag-redirect'):want+=['refs','tag']
                if n=='refs-redirect':want+=['refs']
                denied(n,byn[n],expected=want)
            default_out=work/'ordinary-linked-no-opt-in'
            before=len(requests)
            proc=subprocess.run([binary,'port',ok['path'],'--out',default_out,'--library',str(repo/'library')],capture_output=True,text=True,env=env,cwd=repo,timeout=120)
            calls=[x[1] for x in requests[before:]]
            assert proc.returncode!=0 and not default_out.exists() and calls and all(x in ('file','project') for x in calls),(proc.stdout,proc.stderr,calls)
            guards.append({'case':'ordinary-linked-no-opt-in','requests':calls,'exit':proc.returncode,'diagnostic':proc.stderr.strip(),'output_untouched':True})
            offline_out=work/'offline-unchanged'
            source=work/'tag-full.tag.zip'
            before=len(requests)
            proc=subprocess.run([binary,'port-source',ok['path'],'--license','MIT','--jar-sha512',ok['digest'],'--source-archive',source,'--source-sha512',sha(ok['tag_zip']),'--source-license','MIT','--source-url',ok['repo'],'--out',offline_out,'--library',str(repo/'library')],capture_output=True,text=True,env=env,cwd=repo,timeout=120)
            calls=[x[1] for x in requests[before:]]
            assert proc.returncode==0 and not calls,(proc.stdout,proc.stderr,calls)
            offline_receipt=json.loads((offline_out/'NOTICE-SOURCE-STARTER.json').read_text())
            assert offline_receipt['schema']==1 and not offline_receipt['complete'] and offline_receipt['source_archive_sha512']==sha(ok['tag_zip']) and (offline_out/'source-notices/LICENSE').read_bytes()==notice.encode()
            assert not any(r[0]=='UNEXPECTED' for r in requests),requests
            a.out.write_text(json.dumps({'scope':'Actual native CLI in disposable release checkout with only socket destinations and CA patched for authenticated loopback; original Rust source selection and generation oracles freshly compiled; no external service request, SDK compile, in-game behavior or complete package claim.',
                'rows':rows,'guards':guards,'source_backed_projects':len(rows),'exact_projects':sum(not x['differences'] for x in rows),'exact_original_members':sum(x['exact_original_members'] for x in rows),'expected_members':sum(x['expected_members'] for x in rows),'offline_regression':offline_receipt,
                'guards_passed':len(guards),'total_requests':len(requests),'cdn_jar_requests':0,'test_binary_sha512':sha(binary.read_bytes())},indent=2)+'\n')
            print('Projects',len(rows),'guards',len(guards),'requests',len(requests),'CDN JAR requests 0')
        finally:
            curl.write_text(original);server.shutdown();thread.join(timeout=10);server.server_close()
if __name__=='__main__':main()
