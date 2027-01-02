#!/usr/bin/env python3
"""All original mapping IDs, actual pinned builds and real JAR application of generate::needed/said; no public network."""
from pathlib import Path
import argparse,collections,io,json,os,random,shutil,struct,subprocess,tempfile,tomllib,zipfile
from probe_workspace import install_probe
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--work',type=Path);p.add_argument('--checker',required=True,type=Path);p.add_argument('--reuse-rust-test-binary',type=Path);p.add_argument('--reuse-blood-probe',type=Path);a=p.parse_args();here=Path(__file__).resolve().parent;root=here.parents[2]
def run(c,**kw):return subprocess.run(list(map(str,c)),capture_output=True,text=True,timeout=kw.pop('timeout',420),**kw)
def ok(c,**kw):
 p=run(c,**kw)
 if p.returncode:raise RuntimeError(f'{c}: {p.stdout[:1000]}\n{p.stderr}')
 return p.stdout
def cls(i,owner,member):
 u=lambda x:struct.pack('>H',x)
 def t(s):b=s.encode();return b'\1'+u(len(b))+b
 n='demo/FixtureClass'+str(i);return bytes.fromhex('cafebabe000000410009')+t(n)+b'\7\0\1'+t(owner)+b'\7\0\3'+t(member)+t('()V')+b'\x0c\0\5\0\6\x0a\0\4\0\7'+u(33)+u(2)+u(0)*5
with tempfile.TemporaryDirectory(prefix='hopper-api-needs-') as t:
 w=a.work.resolve() if a.work else Path(t);w.mkdir(exist_ok=True,parents=True);r=w/'original';r.mkdir(exist_ok=True)
 for n in ['core','cli','server','web','blood','library']:shutil.copytree(root/n,r/n,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.git','.blood','target','__pycache__','*.log'))
 for n in ['Cargo.toml','Cargo.lock']:shutil.copy2(root/n,r/n)
 with (r/'core/src/generate.rs').open('a') as f:f.write('\n'+(here/'generation_needs_oracle.rs.in').read_text())
 shutil.copy2(here/'generation_needs_probe.blood.in',r/'blood/checker/needs_probe.blood')
 entry=install_probe(r/'blood','namespace hopper.checker_proof\npub fn main()->u8 needs {std.sys.Env,std.sys.Fs,std.sys.Stdio}{hopper.checker.run_needs_probe()}\n')
 lib=r/'library';data=r/'core/data';entries={}
 for f in sorted(lib.rglob('*.toml')):entries[f.relative_to(lib).as_posix()[:-5]]=tomllib.loads(f.read_text())
 all_ids=list(entries);cats={}
 for t,folder in [('horizon',data),('sunrise',data/'sunrise')]:
  cats[t]=[(x.get(t) or x.get('commit') or x.get('sdk'),x.get('lacks',[])) for x in tomllib.loads((folder/'builds.toml').read_text())['build']]
 testpins=[('horizon',cats['horizon'][0][0]),('horizon',cats['horizon'][-1][0]),('sunrise',cats['sunrise'][-1][0])]
 q=[];rng=random.Random(417537)
 # Groups cap output and copy cost without removing any mapped expression or status row.
 for t,b in testpins:
  for i in range(0,len(all_ids),40):q.append({'target':t,'build':b,'ids':all_ids[i:i+40]})
 for t,builds in cats.items():
  for b,lacks in builds:
   for _ in range(24):
    selected=rng.sample(all_ids,1+rng.randrange(6))+['missing/from/library']
    blocks=[{'hook':rng.choice(lacks or ['tick_server']),'lines':['host.close_screen(); draw.fill_rect();','EntityRef::is_alive(host); host.set_setting(ID, x);']},{'hook':'client_tick_post','lines':[]}]
    q.append({'target':t,'build':b,'ids':selected,'converted_for_target':blocks})
 # The same real local published ZIP reaches both each original mapping status and unrecognized code.
 choice={};
 for e in entries.values():
  src=e.get('from',{});o=src.get('class','').replace('.','/');m=src.get('member','');st=e.get('info',{}).get('status')
  if not(o.startswith(('net/minecraft/','net/fabricmc/','net/neoforged/')) and m and st):continue
  k=(st,src.get('loader',''));v=choice.setdefault(k,[])
  if len(v)<3:v.append((o,m))
 refs=[v for ls in choice.values() for v in ls]+[('net/minecraft/a/NotInTheLibrary','missing')]
 def jar(file,used):
  with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED) as z:
   z.writestr('fabric.mod.json',json.dumps({'id':'demo','name':'Demo','version':'1.0','license':'MIT'}))
   for i,(o,m) in enumerate(used):z.writestr(f'demo/FixtureClass{i}.class',cls(i,o,m))
   if not used:z.writestr('assets/demo/lang/en_us.json','{}')
 jar(w/'refs.jar',refs);jar(w/'data.jar',[])
 application=[]
 for t,builds in cats.items():
  for b,lacks in [builds[0],builds[-1]]:
   for n in ['refs.jar','data.jar']:
    h=[{'hook':(lacks or ['client_tick_post'])[0],'lines':['host.close_screen(); host.set_setting(ID, x);']}]
    application.append(len(q));q.append({'target':t,'build':b,'file':n,'converted_for_target':h})
 spec=w/'requests.json';expect=w/'expected.json';spec.write_text(json.dumps(q));expect.unlink(missing_ok=True)
 rust_test=([a.reuse_rust_test_binary.resolve(),'generate::requirement_oracle::original_needed_and_said','--exact','--test-threads=1'] if a.reuse_rust_test_binary else ['cargo','test','--offline','--locked','--target-dir',w/'rust-target','-p','hopper-core','--lib','--features','modrinth,convert','generate::requirement_oracle::original_needed_and_said','--','--exact','--test-threads=1']);ok(rust_test,cwd=r,env=os.environ|{'HOPPER_NEEDS_INPUT':str(spec),'HOPPER_NEEDS_OUTPUT':str(expect),'HOPPER_NEEDS_LIBRARY':str(lib)})
 if not expect.is_file():raise SystemExit('The exact Rust oracle test did not produce its output')
 probe=a.reuse_blood_probe.resolve() if a.reuse_blood_probe else w/'requirements-native'
 if not a.reuse_blood_probe:ok(['blood','--frozen','build',entry,'--release','-o',probe],cwd=r/'blood')
 exp=json.loads(expect.read_text());got=json.loads(ok([probe,lib,data,w,spec],timeout=420))
 if not isinstance(got,list) or not isinstance(exp,list) or len(got)!=len(q) or len(exp)!=len(q):
  raise SystemExit('Each oracle must return exactly one row per query')
 differences=[(i,k) for i,(x,y) in enumerate(zip(exp,got,strict=True)) for k in sorted(x.keys()|y.keys()) if k not in x or k not in y or x[k]!=y[k]]
 production=[]
 for i in application:
  j=q[i];conf=w/'config.json';conf.write_text(json.dumps(j));z=json.loads(ok([a.checker.resolve(),lib,'--api-gaps',data,w/j['file'],'MIT',conf]));x=exp[i]
  agreed=z['required']==x['required'] and z['absent_on_selected_build']==x['absent'] and z['missing_mappings']==[v for v in x['rows'] if v['status']=='missing'] and z['partial_mappings']==[v for v in x['rows'] if v['status']=='partial'] and z['unmapped_java_classes']==x['unknown'] and z['unmapped_mixin_targets']==x['unknown_mixins'] and z['optional_other_mod_mixins']==x['compat_mixins'] and not(z['compiled'] or z['game_tested'] or z['refused'])
  production.append({'file':j['file'],'target':j['target'],'pin':j['build'][:7],'required':len(z['required']),'missing_api_mappings':len(z['missing_mappings']),'partial_mappings':len(z['partial_mappings']),'unmapped_classes':len(z['unmapped_java_classes']),'absent_on_this_pin':len(z['absent_on_selected_build']),'exact':agreed})
 if not any(r['missing_api_mappings'] and r['partial_mappings'] and r['unmapped_classes'] for r in production):
  raise SystemExit(f'Expected mapping coverage absent: {production!r}')
 errors=[];conf=w/'config.json'
 for label,config,license,blocked in [('unsupported target',{'target':'other'},'MIT',False),('unknown build',{'build':'nonsense'},'MIT',False),('closed license',{},'ARR',True),('private cannot include converted source',{'private':True,'converted_for_target':[{'hook':'demo','lines':['host.foo();']}]},'LicenseRef-Custom',False)]:
  conf.write_text(json.dumps(config));p=run([a.checker.resolve(),lib,'--api-gaps',data,w/'nonexistent.jar',license,conf]);success=(p.returncode==0 and json.loads(p.stdout)['refused']) if blocked else p.returncode==1 and not p.stdout
  errors.append({'case':label,'pass':success})
 out={'pass':not differences and all(x['exact'] for x in production) and all(e['pass'] for e in errors),'mapping_ids':len(entries),'actual_build_pins':sum(map(len,cats.values())),'distinct_targets_and_pin_full_sweeps':len(testpins),'requirement_set_comparisons':len(q),'mapped_row_descriptions_compared':sum(len(x['rows']) for x in exp),'unexpected_field_differences':len(differences),'difference_examples':[{'query':q[i],'field':k,'rust':str(exp[i].get(k))[:600],'blood':str(got[i].get(k))[:600]}for i,k in differences[:2]],'real_cli_jar_rows':production,'guards':errors}
 a.out.write_text(json.dumps(out,indent=2)+'\n');print({k:v for k,v in out.items() if k not in ('real_cli_jar_rows','difference_examples','guards')})
 if not out['pass']:raise SystemExit(1)
