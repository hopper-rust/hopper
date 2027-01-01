#!/usr/bin/env python3
"""Verify exact published MIT source via publisher API, actual javac, archive resource hashes and native local export. Never decompile or distribute publisher code."""
import sys,os,json,hashlib,pathlib,zipfile,subprocess,urllib.request
import argparse
p=argparse.ArgumentParser();p.add_argument('--wave2',type=pathlib.Path,required=True);p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--publication',type=pathlib.Path,required=True);p.add_argument('--network',type=pathlib.Path,required=True);p.add_argument('--library',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();sys.path.insert(0,str(args.wave2));from build_official_fixtures import verified_cp
A=args.api_root;D=args.publication;R=args.out;R.mkdir(parents=True,exist_ok=False);J=args.jdk/'bin';j=zipfile.ZipFile(D/'original.jar');z=zipfile.ZipFile(D/'source.zip');source=next(x for x in z.namelist() if x.endswith('.java'));sf=R/pathlib.Path(source).name;sf.write_bytes(z.read(source));original_name=next(x for x in j.namelist() if x.endswith('.class'));original=j.read(original_name);h=lambda b:hashlib.sha512(b).hexdigest()
project=json.loads((D/'project.json').read_bytes());version=json.loads((D/'version.json').read_bytes()); assert project['slug']=='hm-scoreboard-toggle' and version['id']=='OkZCQBVh' and version['version_number']=='26.4.1-1.1.0';
assert h((D/'source.zip').read_bytes())=='26d3b63172f69f313c919f59998b4ddb5e6367bca021e177b456e41585786f3f7028f88fd209468961af091955726e7e6208b8646464352298dc4e020d9f8658'
assert h((D/'original.jar').read_bytes())=='03a4e809184941febeaaa1a39f980e1a07d774a90a8411355782e9ce61657dda288237745205d608f0dd50b2bc180dac2b0e95ff667d0e3caa1d3cc3fecab0c5'
assert project['license']['id']=='MIT' and json.loads(j.read('fabric.mod.json'))['license']=='MIT'
tags=json.loads((D/'tags.json').read_bytes()); assert any(t['name']=='26.4.1-1.1.0' and t['commit']['sha']=='62b188999a6a3d2cf800d7844067022709298654' for t in tags)
jar_notice=j.read('LICENSE_hm-scoreboard-toggle'); source_notice=z.read(next(n for n in z.namelist() if n.count('/')==1 and n.endswith('/LICENSE'))); assert source_notice==jar_notice and b'Permission is hereby granted' in jar_notice
assert h((D/'original.jar').read_bytes())==version['files'][0]['hashes']['sha512'];report={'project':project['slug'],'version':version['version_number'],'target_source_game':'26.4.1','published_original_class':original_name,'published_original_class_sha512':h(original),'major':int.from_bytes(original[6:8],'big'),'source_archive_sha512':h((D/'source.zip').read_bytes()),'source_file_sha512':h(sf.read_bytes()),'compile_attempts':[]}
cp=verified_cp(A,'26.4.1')
for name,debug in [('default',[]),('full-debug',['-g']),('no-debug',['-g:none']),('source-lines',['-g:source,lines'])]:
    out=R/name;out.mkdir(exist_ok=True)
    p=subprocess.run([J/'javac','--release','25','-encoding','UTF-8','-proc:none',*debug,'-cp',os.pathsep.join(map(str,cp)),'-d',str(out),str(sf)],text=True,capture_output=True)
    b=(out/original_name).read_bytes() if p.returncode==0 else b''
    report['compile_attempts'].append({'mode':name,'exit':p.returncode,'stderr':p.stderr,'class_sha512':h(b),'bytes':len(b),'exact_published_class':b==original})
assert any(x['exact_published_class'] for x in report['compile_attempts']),report['compile_attempts']
# Original known source came from exact MIT tag; class inventory and ABI validation only, never decompile.
resources={}
for n in j.namelist():
    if n.endswith('/') or n.endswith('.class') or n.startswith('META-INF/'):continue
    suffix='/src/main/resources/'+n
    matches=[x for x in z.namelist() if x.endswith(suffix)]
    if n.upper().startswith('LICENSE'):matches=[x for x in z.namelist() if x.count('/')==1 and x.endswith('/LICENSE')]
    resources[n]={'jar_sha512':h(j.read(n)),'source_matches':matches,'source_equal':bool(matches and z.read(matches[0])==j.read(n))}
    if n=='fabric.mod.json' and matches:
        m1=json.loads(j.read(n));m2=json.loads(z.read(matches[0]));resources[n]['source_metadata_template_values']={k:(m2.get(k),m1.get(k)) for k in m1.keys()|m2.keys() if m1.get(k)!=m2.get(k)}
report['resources']=resources
req=urllib.request.Request('https://api.modrinth.com/v2/project/hm-scoreboard-toggle/version',headers={'User-Agent':'Hopper-compatibility-audit/1.0'});versions=json.load(urllib.request.urlopen(req,timeout=15));report['publication_versions']=[{'id':v['id'],'version':v['version_number'],'games':v['game_versions'],'loaders':v['loaders']} for v in versions];report['sunrise_exact_published_version']=any('26.3' in v['game_versions'] and 'fabric' in v['loaders'] for v in versions)
cap={'schema':1,'modrinth_url':'https://modrinth.com/mod/'+project['slug'],'project':project,'version':version,'source':{'repo':project['source_url'],'ref':{'name':'26.4.1-1.1.0','tag':True},'license':'MIT'}};c=R/'capture.json';c.write_text(json.dumps(cap,sort_keys=True,separators=(',',':')));report['observed_capture_sha512']=h(c.read_bytes());report['capture_is_not_independent_authorization']=True
# An internal QA run supplies verified publisher JAR bytes and independently pinned tag
# source capture, never asserts fresh remote lookup or signed installation.
exports=R/'analysis';exports.mkdir(mode=0o700,exist_ok=True)
network=args.network;lib=args.library
p=subprocess.run([str(network),'--export-local',str(exports),'hm-scoreboard-toggle.zip',str(lib),str(D/'original.jar'),h((D/'original.jar').read_bytes()),str(D/'source.zip'),h((D/'source.zip').read_bytes()),str(c),h(c.read_bytes()),'horizon','2026-12-31','26.4.1'],env=dict(os.environ,PATH='/no-network-tools'),text=True,capture_output=True,timeout=30)
report['native_export']={'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
if p.returncode==0:
    q=exports/'hm-scoreboard-toggle.zip';report['native_export']['analysis_sha512']=h(q.read_bytes());a=zipfile.ZipFile(q);report['native_export']['report']=json.loads(a.read('report.json'));report['native_export']['index']=json.loads(a.read('index.json'))
(R/'results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
