#!/usr/bin/env python3
"""Differential original private Rust helpers and production Blood helpers, with a test-only CLI in private copies."""
from pathlib import Path
import argparse,collections,hashlib,io,itertools,json,os,random,shutil,subprocess,tempfile,tomllib,zipfile
from probe_workspace import install_probe
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--work',type=Path);p.add_argument('--inspector',type=Path);p.add_argument('--require-network',action='store_true',help='Fail unless the later network package is present and tested');a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[2]
def run(cmd,**kw):return subprocess.run(list(map(str,cmd)),capture_output=True,text=True,timeout=300,**kw)
def ok(cmd,**kw):
 r=run(cmd,**kw)
 if r.returncode:raise RuntimeError(f'{cmd}: {r.stdout}\n{r.stderr}')
 return r.stdout
def makezip(entries):
 out=io.BytesIO()
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for n,b in entries:z.writestr(n,b)
 return out.getvalue()
def meta(**kw):return json.dumps({'id':'demo','name':'Demo','version':'1.0','license':'MIT',**kw},ensure_ascii=False)
def nz(name,toml,version='Implementation-Version: demo-7.1\n'):return [(name,toml),('META-INF/MANIFEST.MF',version)]
with tempfile.TemporaryDirectory(prefix='hopper-project-helper-proof-') as temp:
 w=a.work.resolve() if a.work else Path(temp);w.mkdir(exist_ok=True,parents=True);r=w/'original';r.mkdir(exist_ok=True);case=w/'cases';case.mkdir(exist_ok=True)
 for n in ['core','cli','server','web','blood','library']:shutil.copytree(root/n,r/n,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','.blood','target','__pycache__','*.log'))
 for n in ['Cargo.toml','Cargo.lock']:shutil.copy2(root/n,r/n)
 for mod,name in [('generate','project_generate_oracle.rs.in'),('port','project_port_oracle.rs.in')]:
  with (r/'core/src'/f'{mod}.rs').open('a') as f:f.write('\n'+(here/name).read_text())
 shutil.copy2(here/'project_probe_checker.blood.in',r/'blood/checker/private_probe.blood')
 # Stage 1 contains checker but neither apps nor network. Later stages bring
 # network helpers; add a dependency to the root proof app when available.
 # Never count deferred network cases as successful comparisons.
 network_present=(root/'blood/network/package.blood').is_file()
 if a.require_network and not network_present:
  raise SystemExit('Network project helper proof requires the later network package')
 entry=(here/'project_probe_entry.blood.in').read_text(encoding='utf-8')
 if network_present:
  entry=entry.replace(
   'let item=hopper.checker.private_query(q,dir)',
   'let item=if q.op=="in-jar"{std.json.encode(hopper.network.in_jar(q.classes,q.path))}else if q.op=="source-game"{std.json.encode(hopper.network.source_game(q.games,q.target_game))}else{hopper.checker.private_query(q,dir)}')
 entrypoint=install_probe(r/'blood',entry,with_network=network_present)
 rng=random.Random(441917);qs=[];jars={};tags={}
 def add(op,**x):qs.append(dict(op=op,**x))
 def archive(n,entries):jars[n]=makezip(entries);(case/n).write_bytes(jars[n])
 for raw in [b'',b'hello',b'\xef\xbb\xbfhello',bytes(range(256)),b'\xff\xfe',b'\xfe\xff',b'\xfe',b'\xff',b'\xff\xfe\x00',b'\xed\xa0\x80',b'\xe2\x82']:
  add('text',hex=raw.hex())
 for mode in ['', 'fffe','feff']:
  for _ in range(1200):add('text',hex=mode+rng.randbytes(rng.randint(0,28)).hex())
 for s in ['hello','©','𝄞','á','\n\t','\uFEFF BOM','\udfff','\udc00\ud800','a\ud800z','\ud834\udd1e']:
  for enc,bom in [('utf-16-le',b'\xff\xfe'),('utf-16-be',b'\xfe\xff')]:add('text',hex=(bom+s.encode(enc,errors='surrogatepass')).hex())
 names=['LICENSE','license','LICENSE.txt','Licence.md','COPYING','copying.md','LICENSE A','LICENCE.+','LICENSEä','LICENSEø','LICENSE∆','LICENSE..','LICENSE𝄞','License(A)','LICENSE_'+('A'*90), 'LICENSE_'+('A'*89)+'x','LICENSE.class','nested/LICENSE','NOTICE','LICENSE_assets.txt','COPYING.', 'LICENSE-1']
 for i in range(26):
  ns=rng.sample(names,rng.randint(0,len(names)))
  archive('names-%02d.jar'%i,[('fabric.mod.json',meta()),*((n,b'raw\xff'+bytes([k,i])) for k,n in enumerate(ns))])
 archive('complex.jar',[('fabric.mod.json',meta(id='real_mod',name='A\nTitle',description='Multiline\ndescription.',authors=[{'name':'Ada'},'Ray','  ',42],environment='client',depends={'real_mod':'*','fabricloader':'*','one':'*','zebra':'*'})),('LICENSE','MIT'),('license.txt','extra'),('docs/LICENSE','not used')])
 for name,objs in {'missing':[], 'invalid-fabric':[('fabric.mod.json','not json')], 'legacy-forge':[('META-INF/mods.toml','[[mods]]\nmodId="foo"')],'neo':nz('META-INF/neoforge.mods.toml','modLoader="javafml"\nlicense="MIT"\n[[mods]]\nmodId="neo_demo"\nversion="${file.jarVersion}"\ndisplayName="Neo demo"\nauthors="Ada, Ray"\n'), 'both':[('fabric.mod.json',meta(name='Fabric takes precedence')), *nz('META-INF/neoforge.mods.toml','invalid')], 'invalid-primary':[('fabric.mod.json','{broken'),*nz('META-INF/neoforge.mods.toml','[[mods]]\nmodId="n"')], 'root-closed':[('fabric.mod.json',meta()),('LICENSE','All rights reserved.')], 'second-closed':[('fabric.mod.json',meta()),('LICENSE','Permission to use'),('COPYING.txt',b'\xff\xfe'+'All rights reserved.'.encode('utf-16le'))]}.items():archive(name+'.jar',objs)
 inner=lambda id,license:makezip([('fabric.mod.json',meta(id=id)),('LICENSE.txt',license)])
 for desc,id,lic in [('own','demo-core','All rights reserved.'),('foreign','unrelated','All rights reserved.'),('open','demo-core','MIT')]:
  archive('nested-'+desc+'.jar',[('fabric.mod.json',meta(jars=[{'file':'META-INF/jars/demo-core.jar'}])),('META-INF/jars/demo-core.jar',inner(id,lic))])
 for n in sorted(jars):
  for op in ['metadata','notices','closed-in','closed-owned']:add(op,file=n)
 for classes in [[],[''],['C'],['a/B','C','xx/X$Y'],['Foo','foo','a/C$Inner'],['a/b/C','Z'],['при/мер','Δ'],['x//Y']]:
  for path in ['C.java','a/B.java','foo/src/a/B.java','FalseC.java','a/X.java','a/C$Inner.java','xx/X$Y.java','back\\xx\\X$Y.java','C.JAVA','.java','/abc/.java','x/y/при/мер.java','ROOT/Δ.java','x//Y.java','a/b/C.jav','src/xxSrc.java','']:
   add('in-jar',classes=classes,path=path)
 dates=['snapshot','26.2','26.3','26.3-pre1','26.4.1','26.4.2','26.4.1-rc-1','1.21.8','26.4-ABC','009.03.0002','27w12a','1.2.3.4','26.3.0','26.3.000','26.3.00','4294967297.34','-1.21']
 for target,cat in [('horizon',root/'core/data/builds.toml'),('sunrise',root/'core/data/sunrise/builds.toml')]:
  for b in tomllib.loads(cat.read_text())['build']:
   commit=b.get(target) or b.get('commit') or b.get('sdk')
   assert commit,b
   for games in [[],[b['game']],*[[d] for d in dates],*[rng.choices(dates,k=rng.randint(1,7)) for _ in range(65)]]:
    add('source-game',target=target,build=commit,games=games,target_game=b['game'])
 deferred=collections.Counter(q['op'] for q in qs if not network_present and q['op'] in ('in-jar','source-game'))
 if deferred:
  qs=[q for q in qs if q['op'] not in deferred]
  print(f'Checker-only proof: deferred network cases (not tested): {dict(deferred)}')
 qpath=case/'queries.json';qpath.write_text(json.dumps(qs));expect=case/'rust.json';expect.unlink(missing_ok=True)
 ok(['cargo','test','--offline','--locked','--target-dir',w/'rust-target','-p','hopper-core','--lib','--features','modrinth,convert','port::project_private_oracle::port_project_original_private_functions','--','--exact','--test-threads=1'],cwd=r,env=os.environ|{'HOPPER_HELPER_INPUT':str(qpath),'HOPPER_HELPER_OUTPUT':str(expect)})
 if not expect.is_file():raise SystemExit('The exact Rust oracle test did not produce its output')
 binary=w/'blood-private-probe';ok(['blood','--frozen','build',entrypoint,'--release','-o',binary],cwd=r/'blood')
 actual=json.loads(ok([binary,qpath,case]));gold=json.loads(expect.read_text())
 if not isinstance(actual,list) or not isinstance(gold,list) or len(actual)!=len(qs) or len(gold)!=len(qs):
  raise SystemExit('Each oracle must return exactly one row per executed query')
 counts={};diffs=[];known_diagnostics=[]
 for i,(q,g,v) in enumerate(zip(qs,gold,actual,strict=True)):
  c=counts.setdefault(q['op'],dict(cases=0,exact=0));c['cases']+=1
  if v==g:c['exact']+=1
  elif q['op'] in ['metadata','closed-owned'] and q.get('file') in ['invalid-fabric.jar','invalid-primary.jar'] and isinstance(g,dict) and isinstance(v,dict) and g.get('error','').startswith('fabric.mod.json:') and v.get('error','').startswith('fabric.mod.json:'):
   c['matching_refusal_different_text']=c.get('matching_refusal_different_text',0)+1;known_diagnostics.append({'query':q,'rust':g,'blood':v})
  else:diffs.append(dict(query=q,expected=g,actual=v))
 production=[]
 if a.inspector:
  for n,x,st in [('complex.jar','MIT',0),('root-closed.jar','MIT',0),('missing-should-not-exist.jar','ARR',0),('neo.jar','MIT',0)]:
   p=run([a.inspector.resolve(),'--project-inputs',case/n,x]);row={'file':n,'spdx':x,'exit':p.returncode}
   if p.returncode==0 and p.stdout:
    result=json.loads(p.stdout);row['refused']=result['refused'];row['no_copy']=not result['copied'];is_blocked=n in ['root-closed.jar','missing-should-not-exist.jar'];row['pass']=p.returncode==st and result['refused']==is_blocked and row['no_copy']
    if not is_blocked:row['pass'] &= result['meta']['id'] in ['real_mod','neo_demo']
   else:row['pass']=False;row['why']=p.stderr
   production.append(row)
 result={'pass':not diffs and all(x['pass'] for x in production),'scope_complete':not deferred,'deferred_network_cases':dict(deferred),'comparisons':len(qs),'counts':counts,'inspector':production,'matching_refusals_different_diagnostics':known_diagnostics,'unexpected':len(diffs),'differences':diffs[:16]}
 a.out.write_text(json.dumps(result,indent=2,ensure_ascii=True)+'\n');print(result['pass'],counts,'diffs',len(diffs),production)
 if not result['pass']:raise SystemExit(1)
