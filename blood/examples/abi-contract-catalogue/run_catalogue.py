#!/usr/bin/env python3
"""Read-only exact official Java declaration and signed SDK surface audit.

No decompilation, `javap -c/-v`, execution of Java/mods, downloads, or inferred
mapping equivalence. All Java verification uses `javap -p -s` declarations only.
"""
from __future__ import annotations
import argparse,hashlib,json,pathlib,re,subprocess,zipfile,time,sys
if not __debug__:
    raise SystemExit("ABI catalogue verification requires Python assertions; remove -O/PYTHONOPTIMIZE")

PINS={'horizon':('b7fad5b4222906033b3a3621924169e9256b1eee','26.4.1','85d471d8cb2225ef2cd1c7060df68a46eec96bed87d315d2fb0e12fb069027f5','bde3ccc4bf2d7320d183d7718fd5423215991eba0bd3ff19833a258233479250'), 'sunrise':('814d486a73389a36d02a4e5b1e04e43edd13a439','26.3','08589a4272d520da0ab78333d6b05504b0ac7e711e4d08aadc4996544ad13bff','438c2a0a9854b2709828aa4f9b9265520c5ef6233a8777544ab7292dff896e6f')}
FAMILIES={'fabric-base':'fabric-api-base-', 'fabric-lifecycle':'fabric-lifecycle-events-v1-', 'fabric-key':'fabric-key-mapping-api-v1-', 'fabric-rendering':'fabric-rendering-v1-', 'fabric-loader':'fabric-loader-', 'fabric-networking':'fabric-networking-api-v1-', 'fabric-message':'fabric-message-api-v1-', 'minecraft-client':None}

def hash_file(p,alg='sha256'):
    with p.open('rb') as f:return hashlib.file_digest(f,alg).hexdigest()
def jdump(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def jload(p):return json.loads(p.read_text())
def exact_jar(base,version,family,fabric,mojang):
    if family=='minecraft-client':
        m=mojang[version]; path=base/version/'minecraft-client.jar'; receipt={'name':path.name,'url':m['client_url'],'sha1':m['client_sha1'],'sha256':m['client_sha256']};
        # Check version's exact publisher metadata and client digest as well as saved receipt.
        meta=base/version/'mojang-version.json';assert hash_file(meta,'sha1')==m['version_metadata_sha1']; md=jload(meta); assert md['id']==version and md['downloads']['client']['sha1']==receipt['sha1'] and md['downloads']['client']['url']==receipt['url']
    else:
        matches=[row for row in fabric[version] if row['name'].startswith(FAMILIES[family]) and not row['name'].endswith('-sources.jar')]
        if not matches:return None,None
        assert len(matches)==1,(version,family,matches);receipt=matches[0];path=base/version/receipt['name']
        sha=path.with_name(path.name+'.sha1'); assert sha.read_text().strip().split()[0]==receipt['sha1'],path
    assert path.is_file() and hash_file(path)==receipt['sha256'] and hash_file(path,'sha1')==receipt['sha1'],path
    return path,receipt

def parse_javap(text,owner,requested):
    """Parse declaration line preceding `descriptor:`; no instruction body requested."""
    members={};last=''; dotted=owner.replace('/','.')
    flags={'public':1,'private':2,'protected':4,'static':8,'abstract':1024}
    for line in text.splitlines():
        s=line.strip()
        if s.startswith('descriptor:'):
            desc=s.split(':',1)[1].strip(); declaration=last
            if declaration=='static {};':kind,name='method','<clinit>'
            elif desc.startswith('('):
                kind='method'; name=declaration.split('(',1)[0].split()[-1];name='<init>' if name==dotted else name
            else:kind,name='field',declaration.rstrip(';').split()[-1]
            if requested and name not in requested:continue
            mask=sum(bit for word,bit in flags.items() if word in declaration.split())
            key=(kind,name,desc);assert key not in members,(owner,key)
            members[key]=mask
        elif s: last=s
    return members

def oracle(path,query,report,javap):
    outcomes=[]
    with zipfile.ZipFile(path) as z:
        entries=z.namelist()
        for q,row in zip(query,report['classes'],strict=True):
            owner=q['owner'];name=owner+'.class';assert owner==row['owner'] and q.get('members',[])==row['requested_members'];assert entries.count(name)<=1
            present=name in entries; assert present==(row['declared'] is not None),(path.name,name)
            if not present:outcomes.append({'owner':owner,'present':False,'exact':True,'basis':'exact queried archive entry inventory'});continue
            cls=row['declared'];raw=z.read(name);assert hashlib.sha256(raw).hexdigest()==row['class_sha256'] and cls['owner']==owner and cls['major']==int.from_bytes(raw[6:8],'big')
            # Deliberately request signatures not code. No Java execution or disassembly.
            cp=subprocess.run([str(javap),'-classpath',str(path),'-p','-s',owner.replace('/','.')],capture_output=True,text=True);assert cp.returncode==0,(path.name,name,cp.stderr)
            expected=parse_javap(cp.stdout,owner,q.get('members',[])); actual={}
            for kind,rows in [('field',cls['fields']),('method',cls['methods'])]:
                for r in rows:actual[(kind,r['name'],r['descriptor'])]=r['access']&(1|2|4|8|1024)
            assert expected==actual,(path.name,owner,{'missing_in_native':list(expected.keys()-actual.keys()),'extra_in_native':list(actual.keys()-expected.keys()),'different_flags':[(k,expected[k],actual[k]) for k in expected.keys()&actual.keys() if expected[k]!=actual[k]]})
            outcomes.append({'owner':owner,'present':True,'exact':True,'signatures':len(actual),'compared_access_bits':'public/private/protected/static/abstract','oracle':'javap -p -s, no code'})
    return outcomes

def checked_surface(path,sdk_index,target):
    pin,game,surface_sha,index_sha=PINS[target];assert hash_file(path)==surface_sha and hash_file(sdk_index)==index_sha
    data=jload(sdk_index);assert data['build']['commit']==pin and data['build']['game']==game and data['toolchain']['rust']=='1.99.1'; return {'sdk':pin,'game':game,'surface_sha256':surface_sha,'sdk_index_sha256':index_sha,'source':'signed official SDK release verified by prior independent stock SDK signature/list proof'}

def surface_oracle(path,ids,native):
    root=jload(path); found={}
    def visit(node):
        if not isinstance(node,dict):return
        ident=node.get('id')
        if ident in ids:
            assert ident not in found,ident;found[ident]=node
        for group in ['methods','fields','variants']:
            for item in node.get(group,[]):visit(item)
    for group in ['hooks','traits','handles','functions','macros','types','parts','capabilities','behaviours']:
        for item in root[group]:visit(item)
    assert root['schema']==native['schema'] and root['hash']==native['surface_hash']
    for ident,row in zip(ids,native['observations'],strict=True):
        assert row['id']==ident and row['present']==(ident in found)
        expected=found.get(ident,{})
        for k in ['hash','signature','side','contract','version','cancellable']:assert row[k]==expected.get(k),(ident,k,row[k],expected.get(k))
        assert row['args']==[{'name':a['name'],'ty':a['type']} for a in expected.get('arguments',[])],ident
    return {'exact':True,'queried':len(ids),'present':len(found),'oracle':'independent exact JSON declaration-ID scan, not fuzzy matching'}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--binary',required=True,type=pathlib.Path);ap.add_argument('--official',required=True,type=pathlib.Path);ap.add_argument('--javap',required=True,type=pathlib.Path);ap.add_argument('--horizon-sdk-dir',required=True,type=pathlib.Path);ap.add_argument('--sunrise-sdk-dir',required=True,type=pathlib.Path);ap.add_argument('--fixture-dir',action='append',default=[],type=pathlib.Path);ap.add_argument('--out',required=True,type=pathlib.Path);a=ap.parse_args()
    here=pathlib.Path(__file__).resolve().parent;queries=here/'queries';out=a.out.resolve();assert not out.exists(),'new evidence directory required';out.mkdir(parents=True)
    base=a.official.resolve();exe=a.binary.resolve();javap=a.javap.resolve();fabric=jload(base/'fabric-api-receipts.json');mojang=jload(base/'mojang-receipts.json')
    extra=base/'additional-fabric-receipts.json'
    if extra.is_file():
        for v,rows in jload(extra).items():fabric[v].extend(rows)
    report={'schema':1,'basis':'read-only native Blood declared JVM signatures and exact signed SDK surface IDs; no method bodies, decompile, execution, or implied runtime equivalence','input_versions':['26.3','26.4.1'],'native_binary_sha256':hash_file(exe),'java_inputs':[],'target_inputs':[],'fixture_checks':[],'differences':[],'not_inspected':[]}
    def native(args,dest):
        cp=subprocess.run([str(exe),*map(str,args)],capture_output=True);assert cp.returncode==0,(args,cp.stderr)
        # Compare the exact bounded observation bytes produced by the native CLI.
        # Pretty-printing could make an otherwise permitted report exceed its read limit.
        x=json.loads(cp.stdout);dest.write_bytes(cp.stdout);return x
    for family in FAMILIES:
        query_file=queries/(family+'.json');query=jload(query_file);paths={}
        for version in ['26.3','26.4.1']:
            path,receipt=exact_jar(base,version,family,fabric,mojang)
            if path is None:report['not_inspected'].append({'version':version,'family':family,'meaning':'module not in verified inputs, no statement about API absence'});continue
            dest=out/f'{version}-{family}.json';obs=native(['jar',path,receipt['sha256'],query_file],dest);assert obs['jar_sha256']==receipt['sha256'] and len(obs['classes'])==len(query)
            checks=oracle(path,query,obs,javap);report['java_inputs'].append({'version':version,'family':family,'input':receipt,'native_report':dest.name,'declaration_checks':checks,'oracle_all_exact':all(x['exact'] for x in checks),'class_queries':len(checks),'observed_classes':sum(x['present'] for x in checks),'exact_members':sum(x.get('signatures',0) for x in checks)})
            paths[version]=dest
        if len(paths)==2:
            old=paths['26.3'];new=paths['26.4.1'];dest=out/f'drift-{family}.json';diff=native(['jar-diff',old,hash_file(old),new,hash_file(new)],dest);report['differences'].append({'family':family,'native_report':dest.name,'states':{s:sum(r['state']==s for r in diff['classes']) for s in sorted({r['state'] for r in diff['classes']})}})
    ids=jload(queries/'target-surface.json');paths={}
    for target,folder in [('horizon',a.horizon_sdk_dir.resolve()),('sunrise',a.sunrise_sdk_dir.resolve())]:
        path=folder/'surface.json';input=checked_surface(path,folder/'sdk.json',target);dest=out/f'{target}-surface.json';obs=native(['surface',path,input['surface_sha256'],queries/'target-surface.json'],dest);assert obs['input_sha256']==input['surface_sha256'];check=surface_oracle(path,ids,obs);report['target_inputs'].append({'target':target,'input':input,'native_report':dest.name,'schema':obs['schema'],'surface_hash':obs['surface_hash'],'oracle':check});paths[target]=dest
    old=paths['horizon'];new=paths['sunrise'];dest=out/'drift-target-surface.json';diff=native(['surface-diff',old,hash_file(old),new,hash_file(new)],dest);report['differences'].append({'family':'target-exact-ids','native_report':dest.name,'states':{s:sum(r['state']==s for r in diff['rows']) for s in sorted({r['state'] for r in diff['rows']})}})
    # The synthetic fixture declaration inventory is independently tied to the QA manifest's original JAR and each class SHA-512.
    for folder in a.fixture_dir:
        folder=folder.resolve();manifest=jload(folder/'manifest.json')
        for row in manifest:
            assert row['synthetic'] and row['real_compile_classpath'];name=row['name'];v=row['game_compiled'];path=folder/name/v/'original.jar';assert hash_file(path,'sha512')==row['jar_sha512'];q=[]
            with zipfile.ZipFile(path) as z:
                for c,h in sorted(row['classes'].items()):
                    assert c.endswith('.class') and hashlib.sha512(z.read(c)).hexdigest()==h;q.append({'owner':c[:-6],'members':[]})
            query=out/f'fixture-{name}-{v}-query.json';jdump(query,q);dest=out/f'fixture-{name}-{v}.json';h=hash_file(path);obs=native(['jar',path,h,query],dest);checks=oracle(path,q,obs,javap);report['fixture_checks'].append({'name':name,'version':v,'jar_sha512':row['jar_sha512'],'jar_sha256':h,'native_report':dest.name,'source_sha512':row['source_sha512'],'declared_signatures_exact':True,'class_checks':checks,'classes':len(checks),'members':sum(x.get('signatures',0) for x in checks),'scope':'declarations only; previous independent JDK25 compile and runtime trace evidence not repeated here'})
    report['summary']={'java_bins':len(report['java_inputs']),'class_queries':sum(x['class_queries'] for x in report['java_inputs']),'observed_classes':sum(x['observed_classes'] for x in report['java_inputs']),'javap_exact_members':sum(x['exact_members'] for x in report['java_inputs']),'target_exact_id_checks':sum(x['oracle']['queried'] for x in report['target_inputs']),'target_present':sum(x['oracle']['present'] for x in report['target_inputs']),'fixture_jars':len(report['fixture_checks']),'fixture_classes':sum(x['classes'] for x in report['fixture_checks']),'fixture_members':sum(x['members'] for x in report['fixture_checks']),'no_bytecode_instruction_analysis':True,'not_inspected_modules':len(report['not_inspected'])}
    jdump(out/'catalogue-index.json',report);print(json.dumps(report['summary'],indent=2))
if __name__=='__main__':main()
