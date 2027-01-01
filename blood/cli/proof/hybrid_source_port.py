#!/usr/bin/env python3
"""Real locally compiled Blood CLI and pinned synthetic fixture. No network."""
import argparse, hashlib, json, os, pathlib, subprocess, zipfile, shutil
p=argparse.ArgumentParser()
p.add_argument('--blood',type=pathlib.Path,required=True)
p.add_argument('--fixture',type=pathlib.Path,required=True)
p.add_argument('--out',type=pathlib.Path,required=True)
p.add_argument('--work',type=pathlib.Path,required=True)
a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[3]
a.work.mkdir(exist_ok=True,parents=True)
jar=a.fixture/'original.jar';src=a.fixture/'source.zip'
manifest=json.loads((a.fixture/'manifest.json').read_text())
sha=lambda f:hashlib.sha512(f.read_bytes()).hexdigest()
assert manifest['synthetic'] and sha(jar)==manifest['jar_sha512'] and sha(src)==manifest['source_sha512']
env={k:v for k,v in os.environ.items() if k not in ('HOPPER_RUST_BIN','HOPPER_BLOOD_GENERATOR_BIN','HOPPER_BLOOD_NATIVE_PORT','HOPPER_BLOOD_NATIVE_CONVERT')}
env['HOPPER_BLOOD_CORE_DATA_DIR']=str(root/'core/data')
env['HTTP_PROXY']='http://127.0.0.1:1';env['HTTPS_PROXY']='http://127.0.0.1:1';env['ALL_PROXY']='http://127.0.0.1:1'
base=[str(a.blood.resolve()),'port-source',str(jar),'--license','MIT','--jar-sha512',sha(jar),'--source-archive',str(src),'--source-sha512',sha(src),'--source-license','MIT','--source-url',manifest['source_url'],'--library',str(root/'library')]
def run(args):
 return subprocess.run(args,cwd=root,env=env,capture_output=True,text=True,timeout=120)
results=[];guards=[]
for target,commit,game in [('horizon','b7fad5b4222906033b3a3621924169e9256b1eee','26.4.1'),('sunrise','814d486a73389a36d02a4e5b1e04e43edd13a439','26.3')]:
 out=a.work/target
 if out.exists():raise RuntimeError('work output already exists')
 q=run(base+['--target',target,'--build',commit,'--out',str(out)])
 row={'target':target,'returncode':q.returncode,'stdout':q.stdout,'stderr':q.stderr}
 if q.returncode==0:
  code=(out/'src/lib.rs').read_text()
  receipt=json.loads((out/'NOTICE-SOURCE-STARTER.json').read_text())
  with zipfile.ZipFile(src) as z:
   license=z.read(next(n for n in z.namelist() if n.endswith('/LICENSE')))
  row.update(files=sorted(str(f.relative_to(out)) for f in out.rglob('*') if f.is_file()),source_receipt=receipt,license_preserved=(out/'source-notices/LICENSE').read_bytes()==license,actual_converted_hook='client_tick_post' in code and 'Autoport fixture' in code,source_only=not any(f.suffix in ('.so','.dll','.dylib','.hmod','.smod','.wasm','.class') for f in out.rglob('*') if f.is_file()),expected_build=commit in (out/(target+'-mod.toml')).read_text() and game in (out/(target+'-mod.toml')).read_text())
  row['pass']=row['license_preserved'] and row['actual_converted_hook'] and row['source_only'] and row['expected_build'] and receipt['complete'] is False and receipt['sdk_compilation_verified'] is False and receipt['source_bytecode_verified'] is False
 else:row['pass']=False
 results.append(row)
for name,changes in [('bad source digest',{'--source-sha512':'0'*128}),('bad jar digest',{'--jar-sha512':'0'*128}),('non MIT source',{'--source-license':'ARR'}),('non canonical URL',{'--source-url':'https://evil.invalid/repo'})]:
 args=base.copy()
 for k,v in changes.items():args[args.index(k)+1]=v
 out=a.work/('denied-'+name.replace(' ','-'))
 q=run(args+['--out',str(out)])
 guards.append(dict(case=name,pass_=q.returncode!=0 and not out.exists(),stderr=q.stderr))
out=a.work/'denied-existing';out.mkdir();(out/'keep.txt').write_text('keep')
q=run(base+['--out',str(out)])
guards.append(dict(case='existing output',pass_=q.returncode!=0 and list(out.iterdir())==[out/'keep.txt'] and (out/'keep.txt').read_text()=='keep',stderr=q.stderr))
report=dict(pass_=all(r['pass'] for r in results) and all(r['pass_'] for r in guards),targets=results,guards=guards,boundary='Generated original Hopper source project directories, no SDK/game execution, caller-asserted independently supplied provenance, no Java bytecode equivalence claim. Earlier strict stock .hmod/.smod fixture tests separate.')
a.out.write_text(json.dumps(report,indent=2)+'\n')
print('Targets:',[(r['target'],r['returncode'],r['pass']) for r in results],'guards:',sum(r['pass_'] for r in guards),'/',len(guards))
raise SystemExit(0 if report['pass_'] else 1)
