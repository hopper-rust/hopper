#!/usr/bin/env python3
"""Actual local source-fitting workflow over authenticated loopback TLS; Rust selection oracle."""
import argparse
import hashlib
import http.server
import io
import json
import os
import pathlib
import re
import shutil
import ssl
import struct
import subprocess
import tempfile
import threading
import tomllib
import urllib.parse
import zipfile


def extract(text,name):
    # The selected original functions all close at column zero.
    start=text.index("fn "+name+"(")
    return text[start:text.index("\n}",start)+2]


def build_oracle(repo,work,cargo):
    core=repo/'core/src'
    port=(core/'port.rs').read_text()
    modrinth=(core/'modrinth.rs').read_text()
    # Exact source text for original decision, metadata, class-path and ZIP
    # policies. Only transport is replaced with paths to captured local bytes.
    units={n:extract(port,n) for n in ('in_jar','read_source')}
    p=port.index("fn source_game<")
    units['source_game']=port[p:port.index("\n}",p)+2]
    units.update({n:extract(modrinth,n) for n in ('read_refs','other_loader_folder','java_files')})
    units['metadata']=extract((core/'generate.rs').read_text(),'metadata')
    units['classes']=extract((core/'mod_page.rs').read_text(),'classes')
    imports='#![allow(dead_code)]\nuse std::collections::BTreeSet; use builds::Build; use convert::JavaFile; const MAX_SOURCE:u64=200<<20;\n'
    code=imports+f'#[path={json.dumps(str(core/"limits.rs"))}] mod limits;\n'
    code+=f'#[path={json.dumps(str(core/"branches.rs"))}] mod branches;\n'
    code+='mod meta{pub use hopper_core::meta::*;} mod builds{pub use hopper_core::builds::*;}\n'
    code+=f'mod convert{{pub use hopper_core::convert::JavaFile; #[path={json.dumps(str(core/"convert/copies.rs"))}] pub mod copies;pub use copies::one_of_each;}}\n'
    code+='mod generate{use crate::limits::Limits; use std::io::Cursor; pub '+units['metadata']+'}\n'
    code+='mod mod_page{use crate::limits::{Limits,entry_name};use std::collections::BTreeSet; pub '+units['classes']+'}\n'
    code+='mod modrinth{use std::io::Read;use crate::limits::Limits;pub use hopper_core::modrinth::{Ref,Refs,github_repo};const MAX_SOURCE:u64=1<<20;\n'
    code+='\n'.join(units[n] for n in ('read_refs','other_loader_folder','java_files'))
    code+='''
pub fn refs(_: &str)->Option<Refs>{let path=std::env::args().nth(2)?;Some(read_refs(&std::fs::read(path).ok()?))}
pub fn java_sources(_: &str,at:Option<&Ref>,loader:crate::meta::Loader,max:u64)->Result<Vec<(String,String)>,String>{
    let path=std::env::args().nth(if at.is_some(){3}else{4}).unwrap();
    java_files(std::fs::File::open(path).map_err(|e|e.to_string())?,loader,max)
}
}
'''
    code+='\n'.join(units[n] for n in ('in_jar','source_game','read_source'))
    code+='''
fn main(){
 let a:Vec<_>=std::env::args().collect();
 let full=std::fs::read(&a[1]).unwrap();
 let jar=hopper_core::mod_page::slim(std::io::Cursor::new(full)).unwrap();
 let mut build=builds::newest(builds::Target::Horizon).clone();build.game=a[5].clone();
 let games:Vec<String>=serde_json::from_str(&a[6]).unwrap();
 let class_count=mod_page::classes(&jar).unwrap().len();
 let game=source_game(&games,&build).to_string();
 let (files,source)=read_source(&a[7],&jar,&build,&games).unwrap();
 let result=serde_json::json!({"source_url":source,"game":game,"class_count":class_count,
   "files": files.into_iter().map(|f|serde_json::json!({"path":f.path,"text":f.text})).collect::<Vec<_>>()});
 println!("{}",result);
}
'''
    d=work/'rust-oracle';(d/'src').mkdir(parents=True)
    shutil.copyfile(repo/'Cargo.lock',d/'Cargo.lock')
    zip_version=next(x['version'] for x in tomllib.loads((repo/'Cargo.lock').read_text())['package'] if x['name']=='zip')
    (d/'Cargo.toml').write_text('[package]\nname="local-source-fit-oracle"\nversion="0.1.0"\nedition="2024"\n[dependencies]\nhopper-core={path='+json.dumps(str(repo/'core'))+',features=["convert","modrinth"]}\nserde_json="1"\nzip={version="='+zip_version+'",default-features=false,features=["deflate"]}\n')
    (d/'src/main.rs').write_text(code)
    env=os.environ.copy();target=pathlib.Path(env.get('CARGO_TARGET_DIR',d/'target')).absolute();env['CARGO_TARGET_DIR']=str(target)
    subprocess.run([cargo,'build','--quiet','--manifest-path',d/'Cargo.toml'],check=True,env=env)
    return target/'debug/local-source-fit-oracle',{n:hashlib.sha256(v.encode()).hexdigest() for n,v in units.items()}


def zipped(entries):
    m=io.BytesIO()
    with zipfile.ZipFile(m,'w',zipfile.ZIP_DEFLATED) as z:
        for n,v in entries:z.writestr(n,v)
    return m.getvalue()


def original_jar(name,classes,neo=False,closed=False):
    if neo:
        metadata=('META-INF/neoforge.mods.toml','modLoader="javafml"\nlicense="MIT"\n[[mods]]\nmodId="demo"\nversion="1.0.0"\ndisplayName="Demo"\n')
    else:
        metadata=('fabric.mod.json',json.dumps({'schemaVersion':1,'id':'demo','name':'Demo','version':'1.0.0','license':'MIT'}))
    def stub(cls):
        name='demo/'+cls
        utf=lambda s:b'\1'+struct.pack('>H',len(s.encode()))+s.encode()
        return bytes.fromhex('cafebabe00000041')+struct.pack('>H',5)+utf(name)+b'\7\x00\x01'+utf('java/lang/Object')+b'\7\x00\x03'+bytes.fromhex('0021000200040000000000000000')
    return zipped([metadata,('LICENSE','All rights reserved. No copying.' if closed else 'MIT synthetic fixture notice'),('fixture.txt',name)]+[('demo/'+c+'.class',stub(c)) for c in classes])


def source_zip(classes,game,neo=False,closed=False):
    root='fixture-main'
    good='neoforge' if neo else 'fabric';other='fabric' if neo else 'neoforge'
    entries=[(root+'/LICENSE','All rights reserved. No copying.' if closed else 'MIT synthetic fixture notice'),
             (root+'/tests/demo/Test.java','package demo; class Test {}'),(root+'/common/demo/Absent.java','package demo; class Absent {}')]
    for n in classes:
        entries += [(f'{root}/{other}/src/main/java/demo/{n}.java',f'package demo; class {n} {{ int wrong; }}'),
                    (f'{root}/versions/26.2/{good}/src/main/java/demo/{n}.java',f'package demo; class {n} {{ int wrong; }}'),
                    (f'{root}/versions/{game}/{good}/src/main/java/demo/{n}.java',f'package demo; class {n} {{ int exact; }}')]
    return zipped(entries)


def make_cases(work):
    descriptions=[
        ('tag-full',{},None),('tag-incomplete',{'tag_count':1},None),('tag-tie',{'tag_count':1,'head_count':1},None),
        ('tag-404',{'tag_status':404},None),('refs-404',{'refs_status':404},None),('coverage-95',{'count':20,'tag_count':19},None),
        ('neo-prerelease',{'neo':True,'game':'26.4.2','target':'26.4.1','games':['26.3','26.4.2-rc-1']},None),
        ('tag-rate',{'tag_status':429},'RateLimited'),('unknown',{'lookup_status':404},'InvalidRequest'),
        ('wrong-digest',{'wrong_digest':True},'Integrity'),('wrong-size',{'wrong_size':True},'Integrity'),
        ('duplicate',{'duplicate':True},'Integrity'),('wrong-project',{'wrong_project':True},'Integrity'),
        ('closed-project',{'project_license':'All-Rights-Reserved'},'License'),('closed-jar',{'closed_jar':True},'License'),
        ('closed-source',{'closed_source':True},'License'),('no-source',{'no_source':True},'InvalidRequest'),
        ('unverified-source-license',{'source_license':'All-Rights-Reserved'},'License'),
    ]
    result=[]
    for i,(name,opts,error) in enumerate(descriptions):
        n=opts.get('count',2);classes=[f'Class{k:02}' for k in range(n)]
        game=opts.get('game','26.3');neo=opts.get('neo',False)
        tag='v1.0.0+'+game+('-neoforge' if neo else '')
        full=original_jar(name,classes,neo,opts.get('closed_jar',False));digest=hashlib.sha512(full).hexdigest()
        j=work/(name+'.jar');j.write_bytes(full)
        tag_zip=source_zip(classes[:opts.get('tag_count',n)],game,neo,opts.get('closed_source',False))
        head_zip=source_zip(classes[:opts.get('head_count',n)],game,neo)
        refs="".join(f"{len(s)+4:04x}{s}" for s in ['abc HEAD symref-target:refs/heads/main\n','abc refs/heads/main\n',f'def refs/tags/{tag}\n']).encode()+b'0000'
        repo=f'https://github.com/a/{name}'
        pid=f'pid{i:03}';vid=f'vid{i:03}'
        actual={'filename':'exact-secondary.jar','url':f'https://cdn.modrinth.com/data/{name}/exact-secondary.jar','size':len(full)+(1 if opts.get('wrong_size') else 0),'hashes':{'sha512':('0'*128 if opts.get('wrong_digest') else digest)},'primary':False}
        first={'filename':'wrong-primary.jar','url':f'https://cdn.modrinth.com/data/{name}/wrong-primary.jar','size':1,'hashes':{'sha512':'0'*128},'primary':True}
        games=opts.get('games',[game])
        version={'id':vid,'project_id':pid,'version_number':'1.0.0','game_versions':games,'files':[first,actual]+([actual] if opts.get('duplicate') else [])}
        project={'id':('badid' if opts.get('wrong_project') else pid),'project_type':'mod','slug':name,'title':name,'license':{'id':opts.get('project_license','MIT')},'source_url':None if opts.get('no_source') else repo}
        for suffix,b in [('refs',refs),('tag.zip',tag_zip),('head.zip',head_zip)]: (work/(name+'.'+suffix)).write_bytes(b)
        result.append(dict(name=name,options=opts,error=error,jar=str(j),digest=digest,version=version,project=project,pid=pid,repo=repo,
                           refs=refs,tag=tag,tag_zip=tag_zip,head_zip=head_zip,game=game,target=opts.get('target',game),games=games,classes=classes,
                           spdx=opts.get('source_license','MIT')))
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True)
    p.add_argument('--cargo',default=os.environ.get('CARGO','cargo'));args=p.parse_args();repo=args.repo.resolve()
    with tempfile.TemporaryDirectory(prefix='hopper-local-fit-') as tmp:
        work=pathlib.Path(tmp);oracle,source_hashes=build_oracle(repo,work,args.cargo);cases=make_cases(work)
        by_hash={c['digest']:c for c in cases};by_id={c['pid']:c for c in cases};by_name={c['name']:c for c in cases}
        requests=[]
        class Handler(http.server.BaseHTTPRequestHandler):
            protocol_version='HTTP/1.1'
            def log_message(self,*_):pass
            def reply(self,code,body=b''):
                self.send_response(code);self.send_header('Content-Length',str(len(body)));self.send_header('Connection','close');self.end_headers()
                try:self.wfile.write(body)
                except (BrokenPipeError,ConnectionResetError,ssl.SSLError):pass
            def do_GET(self):
                host=self.headers.get('Host');path=urllib.parse.urlparse(self.path).path
                c=None
                if host=='api.modrinth.com':
                    if path.startswith('/v2/version_file/'):
                        c=by_hash.get(path.split('/')[-1])
                        if c:
                            requests.append((c['name'],'file_lookup',self.path))
                            if self.path!=f"/v2/version_file/{c['digest']}?algorithm=sha512":return self.reply(400)
                            status=c['options'].get('lookup_status',200)
                            return self.reply(status,json.dumps(c['version']).encode() if status==200 else b'')
                    if path.startswith('/v2/project/'):
                        c=by_id.get(path.split('/')[-1])
                        if c:
                            requests.append((c['name'],'project_lookup',self.path));return self.reply(200,json.dumps(c['project']).encode())
                if host=='codeload.github.com':
                    parts=path.split('/');c=by_name.get(parts[2] if len(parts)>2 else '')
                    if c:
                        if path==f"/a/{c['name']}/zip/HEAD":
                            requests.append((c['name'],'head',self.path));return self.reply(200,c['head_zip'])
                        if urllib.parse.unquote(path)==f"/a/{c['name']}/zip/refs/tags/{c['tag']}":
                            requests.append((c['name'],'tag',self.path));status=c['options'].get('tag_status',200)
                            return self.reply(status,c['tag_zip'] if status==200 else b'')
                requests.append(('UNEXPECTED',host,self.path));return self.reply(404)
            def do_POST(self):
                host=self.headers.get('Host');c=by_name.get(self.path.split('/')[2].removesuffix('.git')) if self.path.count('/')>=3 else None
                size=int(self.headers.get('Content-Length','0'));packet=self.rfile.read(size) if size<=4096 else b''
                if host=='github.com' and c and self.path==f"/a/{c['name']}.git/git-upload-pack" and self.headers.get('Git-Protocol')=='version=2' and b'command=ls-refs' in packet:
                    requests.append((c['name'],'refs',self.path));status=c['options'].get('refs_status',200);return self.reply(status,c['refs'] if status==200 else b'')
                requests.append(('UNEXPECTED',host,self.path));return self.reply(404)
        cert=work/'cert.pem';key=work/'key.pem'
        subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=api.modrinth.com',
                        '-addext','subjectAltName=DNS:api.modrinth.com,DNS:cdn.modrinth.com,DNS:github.com,DNS:codeload.github.com','-keyout',key,'-out',cert],check=True,capture_output=True)
        server=http.server.ThreadingHTTPServer(('127.0.0.1',0),Handler);context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);context.load_cert_chain(cert,key)
        server.socket=context.wrap_socket(server.socket,server_side=True);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        fixtures=work/'fixtures.json';report=work/'report.json';fixtures.write_text(json.dumps([{'name':c['name'],'jar':c['jar'],'game':c['target'],'spdx':c['spdx']} for c in cases]))
        env=dict(os.environ,HOPPER_LOCALFIT_PORT=str(server.server_port),HOPPER_LOCALFIT_CERT=str(cert),HOPPER_LOCALFIT_FIXTURES=str(fixtures),HOPPER_LOCALFIT_REPORT=str(report))
        try:
            proc=subprocess.run(['blood','--frozen','test','network/local_source_fit_tests.blood','--engine','native','--offline','-k','exact local publication source fitting'],cwd=repo/'blood',env=env,capture_output=True,text=True,timeout=600)
        finally:server.shutdown();thread.join(timeout=10);server.server_close()
        print(proc.stdout,proc.stderr,flush=True)
        assert proc.returncode==0 and report.exists(),(requests,proc.stderr)
        assert not any(x[0]=='UNEXPECTED' for x in requests),requests
        rows=[]
        for c,r in zip(cases,json.loads(report.read_text()),strict=True):
            name=c['name'];assert r['name']==name;calls=[x[1] for x in requests if x[0]==name]
            if c['error']:
                assert r['error_kind']==c['error'] and not r['source'] and not r['files'],(name,r)
                want=['file_lookup','project_lookup']
                if name=='unverified-source-license':want=[]
                elif name=='unknown':want=['file_lookup']
                elif name in ('tag-rate','closed-source'):want+=['refs','tag']
                assert calls==want,(name,calls,want)
                rows.append(dict(name=name,error=r['error_kind'],requests=calls))
            else:
                packet=work/(name+'.refs');tag=work/(name+'.tag.zip');head=work/(name+'.head.zip')
                ref=json.loads(subprocess.check_output([oracle,c['jar'],packet if c['options'].get('refs_status',200)==200 else '-',tag if c['options'].get('tag_status',200)==200 else '-',head,c['target'],json.dumps(c['games']),c['repo']],text=True))
                got=r['source'];assert got and r['error_kind'] is None
                assert all(got[k]==ref[k] for k in ('source_url','game','class_count')),(name,got,ref)
                want_files=[{'path':f['path'],'sha512':hashlib.sha512(f['text'].encode()).hexdigest()} for f in ref['files']]
                assert r['files']==want_files and got['paths']==[f['path'] for f in want_files],(name,r,ref)
                want=['file_lookup','project_lookup','refs']
                if name!='refs-404':want.append('tag')
                if name in ('tag-incomplete','tag-tie','tag-404','refs-404'):want.append('head')
                assert calls==want,(name,calls,want)
                assert got['ref_value']==({'name':c['tag'],'tag':True} if '/tree/' in ref['source_url'] else None)
                rows.append(dict(name=name,exact_original=True,source=got,selected_text_sha512=r['files'],requests=calls))
        args.out.write_text(json.dumps({'scope':'Actual native local-publication fitting with test-only authenticated loopback TLS; original unchanged read_source, source_game, in_jar, branch/copy policy, ZIP and metadata functions; Rust HTTP replaced by the same fixture packet/archive bytes. Synthetic scanner fixtures only, no source/bytecode/gameplay claim.',
          'original_source_sha256':source_hashes,'results':rows,'exact_original':sum(1 for r in rows if r.get('exact_original')),
          'guards':sum(1 for r in rows if r.get('error')),'total_requests':len(requests),'cdn_requests':0},indent=2)+'\n')
        print('Exact original fitting cases:',sum(1 for r in rows if r.get('exact_original')),'guards:',sum(1 for r in rows if r.get('error')),'CDN requests: 0')
if __name__=='__main__':main()
