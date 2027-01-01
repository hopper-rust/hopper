#!/usr/bin/env python3
"""End-to-end local producer → actual complete generator, no remote operation.

Requires the earlier original synthetic JDK fixtures and actual remote-loopback
analysis exports to compare static projection. This script builds independently
hashed synthetic capture descriptors (not real registry evidence), runs the real
offline Blood CLI with PATH deliberately unusable for curl/sha512sum, then runs
the actual native generator on its output. No published artifact is written.
"""
import argparse,copy,hashlib,json,os,pathlib,shutil,subprocess,zipfile,warnings
def sha(b):return hashlib.sha512(b).hexdigest()
def data(p):return p.read_bytes()
def dump(p,obj):p.write_bytes(json.dumps(obj,sort_keys=True,separators=(',',':')).encode());return sha(data(p))
def zip_entries(p):
    with zipfile.ZipFile(p) as z:return {n:z.read(n) for n in z.namelist()}
def put_zip(p,entries):
    with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
        for n,b in entries.items():z.writestr(n,b)
def capture(m,jar,name,game):
    slug='autoport-'+name
    games=m.get('games',['26.4.1','26.3'])
    repo=m['source_url']
    title='Synthetic guard' if name=='guard' else 'Synthetic '+name+' official ABI'
    pid='Synthetic'+name.replace('-','')+'1'
    return {'schema':1,'modrinth_url':'https://modrinth.com/mod/'+slug,
      'project':{'project_type':'mod','id':pid,'slug':slug,'title':title,'icon_url':None,'license':{'id':'MIT'},'source_url':repo,'loaders':['fabric'],'game_versions':games},
      'version':{'id':'Release'+name.replace('-','')+'1','project_id':pid,'version_number':'1.0.0','loaders':['fabric'],'game_versions':games,'files':[{'primary':True,'filename':slug+'.jar','url':'https://cdn.modrinth.com/data/'+slug+'.jar','size':jar.stat().st_size,'hashes':{'sha512':sha(data(jar))}}]},
      'source':{'repo':repo,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
def main():
    p=argparse.ArgumentParser();p.add_argument('--network',type=pathlib.Path,required=True);p.add_argument('--generator',type=pathlib.Path,required=True);p.add_argument('--library',type=pathlib.Path,required=True);p.add_argument('--guard',type=pathlib.Path,required=True);p.add_argument('--key-fixtures',type=pathlib.Path,required=True);p.add_argument('--cross-fixtures',type=pathlib.Path,required=True);p.add_argument('--guard-remote',type=pathlib.Path,required=True);p.add_argument('--key-remote',type=pathlib.Path,required=True);p.add_argument('--cross-remote',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
    out=a.out.resolve();out.mkdir(mode=0o700,parents=True,exist_ok=False)
    captures=out/'captures';captures.mkdir(mode=0o700);exports=out/'exports';exports.mkdir(mode=0o700);ports=out/'ports';ports.mkdir(mode=0o700);mutations=out/'tamper';mutations.mkdir(mode=0o700)
    env=dict(os.environ,PATH='/no-tools-allowed-for-local-export')
    def export(label,jar,jar_sha,source,source_sha,cap,cap_sha,target,game,dir=exports,filename=None):
        filename=filename or label+'.zip'
        return subprocess.run([str(a.network.resolve()),'--export-local',str(dir),filename,str(a.library.resolve()),str(jar),jar_sha,str(source),source_sha,str(cap),cap_sha,target,'2026-12-31',game],env=env,capture_output=True,text=True,timeout=40)
    results=[];references={}
    for name in ('guard','key','key-multi','cross-tick'):
        for target,game,ext in [('horizon','26.4.1','hmod'),('sunrise','26.3','smod')]:
            root=a.guard if name=='guard' else a.cross_fixtures/name/game if name=='cross-tick' else a.key_fixtures/name/game
            m=json.loads((root/'manifest.json').read_text())
            jar=root/'original.jar';source=root/'source.zip'
            jar_hash=sha(data(jar));source_hash=sha(data(source))
            assert jar_hash==m['jar_sha512'] and source_hash==m['source_sha512']
            cap=capture(m,jar,name,game);label=name+'-'+target;cp=captures/(label+'.json');ch=dump(cp,cap)
            proc=export(label,jar,jar_hash,source,source_hash,cp,ch,target,game)
            assert proc.returncode==0,(label,proc.stdout,proc.stderr)
            summary=json.loads(proc.stdout);ex=exports/(label+'.zip')
            assert pathlib.Path(summary['path'])==ex and ex.is_file() and ex.stat().st_mode&0o077==0
            assert summary['basis']=='trusted_local_static_check' and not summary['remote_lookup'] and not summary['port_verified']
            assert summary['original_jar_sha512']==jar_hash and summary['source_archive_sha512']==source_hash and summary['capture_sha512']==ch and summary['modrinth_url']==cap['modrinth_url'] and summary['source_url']==cap['source']['repo']
            remote=(a.guard_remote if name=='guard' else a.cross_remote if name=='cross-tick' else a.key_remote)/(name+'-'+game+'.zip')
            with zipfile.ZipFile(ex) as e,zipfile.ZipFile(remote) as r:
                idx=json.loads(e.read('index.json'));ri=json.loads(r.read('index.json'));report=json.loads(e.read('report.json'));rr=json.loads(r.read('report.json'))
                assert {k:v for k,v in idx.items() if k!='note'}=={k:v for k,v in ri.items() if k!='note'},(label,idx,ri)
                assert report['checked']==rr['checked'],label
                assert report['evidence']['basis']=='trusted_local_static_check' and report['evidence']['download_mode']=='local_verified' and report['evidence']['sha512_verified'] and not report['evidence']['port_verified']
                assert report['evidence']['successful_range_bytes']==0 and report['evidence']['successful_range_requests']==0
                # Explicit provenance differs. Actual selected sources and notices match exactly.
                assert 'No network' in e.read('README.txt').decode() and ch in e.read('README.txt').decode() and source_hash in idx['note']
                assert not any(n in e.namelist() for n in ('original-jar.toml','original-files.md'))
                assert {n:e.read(n) for n in e.namelist() if n.startswith(('sources/','licenses/','resources/'))}=={n:r.read(n) for n in r.namelist() if n.startswith(('sources/','licenses/','resources/'))}
            output=ports/label
            g=subprocess.run([str(a.generator.resolve()),'autoport-source',target,str(ex),str(jar),jar_hash,cap['modrinth_url'],str(source),source_hash,cap['source']['repo'],str(output)],capture_output=True,text=True,timeout=90)
            package=ports/(label+'.'+ext)
            assert g.returncode==0 and package.is_file(),(label,g.stdout,g.stderr)
            with zipfile.ZipFile(package) as z:
                cert=json.loads(z.read('NOTICE-AUTOPORT.json'));assert cert['complete'] and cert['source_bytecode_verified'] and not cert['sdk_compilation_verified']
            results.append({'fixture':name,'target':target,'sha512_verified':True,'capture_sha512':ch,'analysis_sha256':hashlib.sha256(data(ex)).hexdigest(),'actual_remote_static_projection_exact':True,'selected_bytes_exact':True,'actual_generator_exit':g.returncode,'candidate_sha256':hashlib.sha256(data(package)).hexdigest(),'candidate_complete_certificate':cert['certification'],'candidate_sdk_compilation_verified':cert['sdk_compilation_verified'],'cli_without_curl_or_sha512sum':True})
            references[label]=(jar,jar_hash,source,source_hash,cp,ch,cap,target,game)
    jar,jh,src,sh,cp,ch,base,target,game=references['cross-tick-horizon']
    refused=[]
    def deny(label,j=jar,jhash=jh,s=src,shash=sh,c=cp,chash=ch,t=target,g=game,dir=exports,filename=None,needle=None):
        filename=filename or label+'.zip'
        r=export(label,j,jhash,s,shash,c,chash,t,g,dir,filename)
        assert r.returncode!=0,(label,r.stdout,r.stderr)
        if needle:assert needle.lower() in r.stderr.lower(),(label,r.stderr)
        if '/' not in filename and not filename.startswith('..'):assert not (dir/filename).exists() and not (dir/(filename+'.hopper-partial')).exists(),label
        refused.append({'case':label,'exit':r.returncode,'error':r.stderr.strip()})
    deny('wrong-jar-digest',jhash='0'*128)
    deny('wrong-source-digest',shash='0'*128)
    deny('wrong-capture-digest',chash='0'*128)
    deny('uppercase-digest',jhash=jh.upper())
    deny('wrong-game',g='26.3')
    deny('wrong-target',t='sunrise')
    for label,mutate in [
        ('unknown-capture-field',lambda x:x.update(extra=True)),
        ('wrong-schema',lambda x:x.update(schema=2)),
        ('wrong-project-id',lambda x:x['version'].update(project_id='Other')),
        ('wrong-url',lambda x:x.update(modrinth_url='https://modrinth.com/mod/other')),
        ('wrong-source-repo',lambda x:x['source'].update(repo='https://github.com/example/other')),
        ('tree-url-not-root',lambda x:(x['source'].update(repo=x['source']['repo']+'/tree/main'),x['project'].update(source_url=x['project']['source_url']+'/tree/main'))),
        ('ref-path',lambda x:x['source']['ref'].update(name='../other')),
        ('bad-ref-tag',lambda x:x['source']['ref'].update(tag='yes')),
        ('source-closed',lambda x:x['source'].update(license='All-Rights-Reserved')),
        ('project-closed',lambda x:x['project'].update(license={'id':'All-Rights-Reserved'})),
        ('project-license-other',lambda x:x['project'].update(license={'id':'CC0-1.0'})),
        ('missing-game',lambda x:x['version'].update(game_versions=['26.3'])),
        ('wrong-loader',lambda x:(x['project'].update(loaders=['neoforge']),x['version'].update(loaders=['neoforge']))),
        ('wrong-version-string',lambda x:x['version'].update(version_number='9.9.9')),
        ('wrong-file-size',lambda x:x['version']['files'][0].update(size=1)),
        ('wrong-file-digest',lambda x:x['version']['files'][0]['hashes'].update(sha512='f'*128)),
        ('wrong-file-url',lambda x:x['version']['files'][0].update(url='https://evil.invalid/file.jar')),
        ('two-primary-files',lambda x:x['version']['files'].append(copy.deepcopy(x['version']['files'][0]))),
    ]:
        v=copy.deepcopy(base);mutate(v);file=mutations/(label+'.json');h=dump(file,v)
        deny(label,c=file,chash=h)
    for label,raw in [('duplicate-top',data(cp).replace(b'"schema":1',b'"schema":1,"schema":1')),('duplicate-nested',data(cp).replace(b'"id":"MIT"',b'"id":"MIT","id":"MIT"')),('trailing-json',data(cp)+b'{}'),('bad-surrogate',data(cp).replace(b'"Synthetic cross-tick official ABI"',b'"\\ud800"'))]:
        f=mutations/(label+'.json');f.write_bytes(raw);deny(label,c=f,chash=sha(raw))
    entries=zip_entries(src);root_prefix=next(iter(entries)).split('/')[0]
    def source_mut(label,edit):
        z=dict(entries);edit(z);p=mutations/(label+'.zip');put_zip(p,z);deny(label,s=p,shash=sha(data(p)))
    source_mut('source-no-license',lambda z:z.pop(root_prefix+'/LICENSE'))
    source_mut('source-restrictive-license',lambda z:z.update({root_prefix+'/LICENSE':z[root_prefix+'/LICENSE']+b'\nAll rights reserved.'}))
    source_mut('source-multiple-roots',lambda z:z.update({'other/root.txt':b'ignored'}))
    source_mut('source-traversal',lambda z:z.update({root_prefix+'/../danger':b'ignored'}))
    source_mut('source-case-collision',lambda z:z.update({root_prefix+'/Src/main/java/demo/Main.java':b'ignored'}))
    source_mut('source-parent-file-collision',lambda z:z.update({root_prefix+'/src/main/java/demo':b'ignored'}))
    source_mut('no-matching-source',lambda z:[z.pop(n) for n in list(z) if n.endswith('.java')])
    sym=mutations/'source-symlink.zip'
    with zipfile.ZipFile(sym,'w') as z:
        for n,b in entries.items():z.writestr(n,b)
        i=zipfile.ZipInfo(root_prefix+'/link');i.create_system=3;i.external_attr=0o120777<<16;z.writestr(i,'/etc/passwd')
    deny('source-zip-symlink',s=sym,shash=sha(data(sym)))
    for label,path in [('jar-symlink',jar),('source-symlink',src),('metadata-symlink',cp)]:
        linked=mutations/(label+'.link');linked.symlink_to(path.resolve())
        if label=='jar-symlink':deny(label,j=linked)
        elif label=='source-symlink':deny(label,s=linked)
        else:deny(label,c=linked)
    original=zip_entries(jar);badjar=mutations/'bad-metadata.jar'
    altered=dict(original);meta=json.loads(altered['fabric.mod.json']);meta['license']='CC0-1.0';altered['fabric.mod.json']=json.dumps(meta).encode();put_zip(badjar,altered)
    badcap=copy.deepcopy(base);badcap['version']['files'][0].update(size=badjar.stat().st_size,hashes={'sha512':sha(data(badjar))});bcp=mutations/'bad-metadata.json';bch=dump(bcp,badcap)
    deny('jar-license-conflict-before-source-read',j=badjar,jhash=sha(data(badjar)),s=mutations/'missing-source.zip',c=bcp,chash=bch,needle='license')
    # Existing destination is never modified, unsafe leaf and shared directories refuse.
    sentinel=exports/'existing.zip';sentinel.write_bytes(b'no overwrite')
    r=export('existing',jar,jh,src,sh,cp,ch,target,game,filename='existing.zip')
    assert r.returncode!=0 and sentinel.read_bytes()==b'no overwrite';refused.append({'case':'existing-no-overwrite','exit':r.returncode,'error':r.stderr.strip()})
    deny('unsafe-filename',filename='../escape.zip');assert not (out/'escape.zip').exists()
    shared=out/'shared';shared.mkdir(mode=0o755);deny('shared-directory',dir=shared)
    (out/'results.json').write_text(json.dumps({'synthetic_capture':True,'real_native_cli':True,'remote_lookup':False,'results':results,'refused':refused},indent=2)+'\n')
    print(json.dumps({'complete_source_candidates':len(results),'refusals':len(refused),'all_remote_static_projection_exact':True,'network_tool_path_unusable':True},indent=2))
if __name__=='__main__':main()
