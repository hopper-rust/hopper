#!/usr/bin/env python3
"""Read-only exact upstream data delta inventory and independent proof comparison."""
import argparse, collections, hashlib, json, pathlib, subprocess, tomllib
p=argparse.ArgumentParser();p.add_argument('root',type=pathlib.Path);p.add_argument('repo',type=pathlib.Path);p.add_argument('output',type=pathlib.Path);a=p.parse_args()
d=a.root;proof=d/'proof'; old='188929e16228e38e2281a41d85bcfc52fd59d6f8';new='22eef5165614ed58448c5fc0aec937c3d77bcf0a'
def sha(data):return hashlib.sha256(data).hexdigest()
def fhash(p):return sha(p.read_bytes()) if p.exists() else None
def canonical(obj):return sha(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
def lib_digest(stage):
 h=hashlib.sha256();lib=d/stage/'library'
 for path in sorted(lib.rglob('*.toml')):
  h.update(path.relative_to(lib).as_posix().encode()+b'\0');h.update(hashlib.sha256(path.read_bytes()).digest())
 return h.hexdigest()
def status(e):return {t:e[t+'_on']['status'] for t in ('horizon','sunrise')}
def read(file):return json.loads(file.read_text())
def stats(projection):
 return {t:dict(collections.Counter(e[t+'_on']['status'] for e in projection['entries'])) for t in ('horizon','sunrise')}
reports={}
for stage in ('old','new'):
 rust=read(proof/f'rust-{stage}.json');blood=read(proof/f'blood-{stage}.json')
 assert rust==blood,stage
 reports[stage]=(rust,{'exact':True,'canonical_projection_sha256':canonical(rust),'sections':{k:len(v) for k,v in rust.items()},'rust_json_sha256':fhash(proof/f'rust-{stage}.json'),'blood_json_sha256':fhash(proof/f'blood-{stage}.json'),'library_tree_sha256':lib_digest(stage),'statuses':stats(rust)})
O,N=reports['old'][0],reports['new'][0]
od={e['id']:e for e in O['entries']};nd={e['id']:e for e in N['entries']}
def tree_blobs(ref):
 out={}
 for item in subprocess.check_output(['git','-C',str(a.repo),'ls-tree','-rz',ref]).split(b'\0'):
  if item:
   head,path=item.split(b'\t',1);mode,typ,blob=head.decode().split()
   if typ=='blob':out[path.decode()]=blob
 return out
trees={'old':tree_blobs(old),'new':tree_blobs(new)}
def git_blob(path):
 if not path.exists():return None
 raw=path.read_bytes();return hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()
files=[]
for line in subprocess.check_output(['git','-C',str(a.repo),'diff','--name-status','--no-renames',old,new],text=True).splitlines():
 kind,path=line.split('\t'); assert kind in ('A','M') and (path.startswith('library/') or path in ('core/data/builds.toml','core/data/sunrise/builds.toml','server/static/index.html'))
 row={'change':kind,'path':path,'old_sha256':fhash(d/'old'/path),'new_sha256':fhash(d/'new'/path)}
 for stage in ('old','new'):
  expected=trees[stage].get(path);actual=git_blob(d/stage/path);assert actual==expected,(stage,path)
  row[stage+'_git_blob']=actual
 if path.startswith('library/'):
  id=path[len('library/'):-5];r0=od.get(id);r1=nd[id];row.update({'id':id,'old_status':status(r0) if r0 else None,'new_status':status(r1),'old_entry_sha256':canonical(r0) if r0 else None,'new_entry_sha256':canonical(r1)})
 files.append(row)
assert len(files)==751
changes={}
for t in ('horizon','sunrise'):
 ob={x['commit']:x for x in O[t+'_builds']};nb={x['commit']:x for x in N[t+'_builds']}
 assert ob.keys()==nb.keys()
 changes[t]=[]
 for k,b in nb.items():
  a0=ob[k]
  assert {k:v for k,v in a0.items() if k!='lacks'}=={k:v for k,v in b.items() if k!='lacks'}
  added=sorted(set(b['lacks'])-set(a0['lacks']));removed=sorted(set(a0['lacks'])-set(b['lacks']))
  if added or removed:changes[t].append({'commit':k,'date':b['date'],'game':b['game'],'newly_missing':added,'no_longer_missing':removed})
 defn=d/'new/core/data'/('sunrise' if t=='sunrise' else '')/'hooks.txt'
 hooks={line.split('\t')[0] for line in defn.read_text().splitlines() if '\t' in line and not line.startswith('#')}
 for e in N['entries']:
  on=e[t+'_on'];assert on['hook'] is None or on['hook'] in hooks
  assert on['hook'] is None or on['status']=='missing' or on['hook'] not in N[t+'_builds'][-1]['lacks']
def keyed(xs):return {(x['class'],x['member']):x for x in xs}
ok,nk=keyed(O['keys']),keyed(N['keys'])
lookup_changes={k:sum(len(x[k])>1 and len(ok.get(key,{}).get(k,[]))<=1 for key,x in nk.items()) for k in ('calls','mixin_horizon','mixin_sunrise')}
new_av={x['symbol']:x for x in N['availability']};old_av={x['symbol']:x for x in O['availability']}
g=read(proof/'new-blood-starters/results.json')
assert g['projects']==g['exact_projects']==27 and g['exact_members']==g['compared_members']==228
catalog_files=['cli/catalog_data.blood','browser/starter_catalog.blood','server/catalog_data.blood']
catalogs={f:{'sha256':fhash(d/'blood-copy'/f),'unchanged':True} for f in catalog_files}
for f in ('full_catalog_data.blood','full-catalog-receipts.json'):
 catalogs['browser/'+f]={'sha256':fhash(d/'full-catalog'/f),'unchanged':False}
def event_rows(stage):
 hooks={l.split('\t')[0] for l in (d/stage/'core/data/hooks.txt').read_text().splitlines() if '\t' in l and not l.startswith('#')}
 result=set()
 for p in sorted((d/stage/'library').rglob('*.toml')):
  entry=tomllib.loads(p.read_text());fr=entry['from'];h=entry['to'].get('hook')
  if h not in hooks or h=='register':continue
  pairs=[(fr['class'],fr.get('member'))]
  for alias in fr.get('aliases',[]):
   c,sep,m=alias.partition('#');pairs.append((c,m if sep else None))
  result.update((c,m,h) for c,m in pairs if c.startswith(('net.fabricmc.','net.neoforged.')))
 return len(result)
status_moves=[{'id':k,'old':status(od[k]),'new':status(nd[k])} for k in sorted(od.keys()&nd.keys()) if status(od[k])!=status(nd[k])]
result={'old_commit':old,'new_commit':new,'patch_sha256':fhash(d/'upstream-data.patch'),'file_count':len(files),'files':files,'mapping_projections':{stage:rep[1] for stage,rep in reports.items()},'library_new_entries':len(nd.keys()-od.keys()),'library_removed_entries':len(od.keys()-nd.keys()),'library_modified_entries':sum(od[k]!=nd[k] for k in od.keys()&nd.keys()),'status_moves':status_moves,
 'new_sunrise_missing_ids':[k for k in sorted(nd.keys()-od.keys()) if nd[k]['sunrise_on']['status']=='missing'],
 'build_availability_delta':changes,'oldest_with_changed_existing_symbols':sum(new_av[k]!=old_av[k] for k in new_av.keys()&old_av.keys()),'oldest_with_added_symbols':sorted(new_av.keys()-old_av.keys()),'oldest_with_removed_symbols':sorted(old_av.keys()-new_av.keys()),
 'lookup_new_keys':len(nk.keys()-ok.keys()),'lookup_removed_keys':len(ok.keys()-nk.keys()),'lookup_changed_existing_keys':sum(ok[k]!=nk[k] for k in ok.keys()&nk.keys()),'lookup_changed_existing_details':[{'old':ok[k],'new':nk[k]} for k in sorted(ok.keys()&nk.keys(),key=lambda q:(q[0],q[1] or '')) if ok[k]!=nk[k]],'newly_multiple_lookup_keys':lookup_changes,
 'newest_target_missing_hook_references':0,'unknown_hook_references':0,'embedded_catalogs':catalogs,'event_hook_rows':{stage:event_rows(stage) for stage in ('old','new')},
 'native_generator_projects':{k:v for k,v in g.items() if k!='rows'},'native_generator_results_sha256':fhash(proof/'new-blood-starters/results.json'),
 'proof_logs':{f:fhash(proof/f) for f in ('rust-new-workspace-tests.log','native-focused.log','server-build-new.log','server-smoke-sync.log','browser-build-new.log','browser-worker-new.log','browser-starter-new.log')}}
if (proof/'browser-starter-new-results.json').exists():
 browser=read(proof/'browser-starter-new-results.json');assert browser['positive']==27
 result['browser_generator_projects']={k:v for k,v in browser.items() if k!='rows'}
 result['browser_generator_results_sha256']=fhash(proof/'browser-starter-new-results.json')
result['browser_wasm_sha256']=fhash(proof/'browser-new/hopper_web_bg.wasm')
result['served_full_library_sha256']=fhash(proof/'library-full-new.json')
a.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print({k:v for k,v in result.items() if k not in ('files','build_availability_delta','oldest_with_added_symbols','oldest_with_removed_symbols')})
