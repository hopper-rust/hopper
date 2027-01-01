#!/usr/bin/env python3
"""Exercise the actual installed exporter through the new command, not a mock artifact generator."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,tempfile,zipfile
p=argparse.ArgumentParser();p.add_argument('--launcher',required=True,type=Path);p.add_argument('--generator',required=True,type=Path);p.add_argument('--fixtures',required=True,type=Path,help='directory with mixed.analysis.zip, mixed.jar, unknown.analysis.zip, unknown.jar from the generator proof');p.add_argument('--complete-analysis',required=True,type=Path,help='actual mixed-family network export including game 26.4.1');p.add_argument('--complete-source',required=True,help='canonical Modrinth URL from the verified producer fixture');p.add_argument('--out',required=True,type=Path);a=p.parse_args()
env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())}
with tempfile.TemporaryDirectory() as t:
 t=Path(t);rows=[]
 def call(n='mixed',name='output',yes=True,ans='',sha=None,url=None,provider=None,analysis=None):
  ar=a.complete_analysis if n=='mixed' else a.fixtures/(n+'.analysis.zip');url=url or (a.complete_source if n=='mixed' else 'https://modrinth.com/mod/mixed-fixture');jar=a.fixtures/(n+'.jar');base=t/name;digest=hashlib.sha512(jar.read_bytes()).hexdigest()
  r=subprocess.run([a.launcher,'port-verified',analysis or ar,jar,sha or digest,url,base,*(['--yes'] if yes else [])],input=ans,text=True,capture_output=True,env=env if not provider else env|{'HOPPER_BLOOD_GENERATOR_BIN':str(provider)})
  return r,base.with_suffix('.hmod'),base.with_suffix('.starter.zip')
 r,h,s=call();good=(r.returncode==0 and h.is_file() and not s.exists() and 'Result: data-only package' in r.stdout)
 assert good,(r.stdout,r.stderr)
 with zipfile.ZipFile(h) as z:good &= {'horizon-mod.toml','LICENSE.txt'}.issubset(z.namelist()) and any(x.startswith('data/') for x in z.namelist()) and z.testzip() is None
 direct=t/'direct.hmod';jar=a.fixtures/'mixed.jar';rr=subprocess.run([a.generator,'export-port',a.complete_analysis,jar,hashlib.sha512(jar.read_bytes()).hexdigest(),a.complete_source,t/'direct'],capture_output=True);assert rr.returncode==0 and direct.exists()
 rows.append({'case':'actual supported mixed data-only .hmod','pass':good and (not direct.is_file() or direct.read_bytes()==h.read_bytes()),'bytes':h.stat().st_size})
 old=h.read_bytes();r,_,_=call();rows.append({'case':'no overwrite / no ambiguous pair','pass':r.returncode==1 and h.read_bytes()==old and not s.exists()})
 r,h,s=call('unknown','unsupported',False,'y\n')
 with zipfile.ZipFile(s) as z:good=any(n.endswith('/PORTING.md') for n in z.namelist()) and any(n.endswith('/src/lib.rs') for n in z.namelist())
 rows.append({'case':'actual unsupported incomplete Rust source starter','pass':r.returncode==0 and 'incomplete Rust starter' in r.stdout and not h.exists() and good})
 r,h,s=call(name='denied',yes=False,ans='n\n');rows.append({'case':'decline before generator invocation','pass':r.returncode==1 and 'Nothing was written' in r.stderr and 'delegating' not in r.stderr and not h.exists() and not s.exists()})
 r,h,s=call(name='wrong',sha='0'*128);rows.append({'case':'trusted digest mismatch handled by real generator','pass':r.returncode!=0 and not h.exists() and not s.exists()})
 r,h,s=call(name='wrong-url',url='https://modrinth.com/mod/other');rows.append({'case':'mismatched canonical source and actual artifact','pass':r.returncode!=0 and not h.exists() and not s.exists()})
 r,h,s=call(name='no-url',url='https://example.org');rows.append({'case':'non-Modrinth URL rejected preflight','pass':r.returncode==1 and 'delegating' not in r.stderr and not h.exists() and not s.exists()})
 bad=t/'tampered.zip';bad.write_bytes(b'bad local input');r,h,s=call(name='bad-export',analysis=bad);rows.append({'case':'tampered analysis input','pass':r.returncode!=0 and not h.exists() and not s.exists()})
 r,h,s=call(name='no-result',provider=Path('/usr/bin/true'));rows.append({'case':'successful subprocess with no output is not success','pass':r.returncode==1 and 'without exactly one' in r.stderr})
 fake=t/'wrong-artifact';fake.write_text('#!/bin/sh\nprintf "not a zip" > "$6.hmod"\n');fake.chmod(0o700);r,h,s=call(name='invalid-output',provider=fake);rows.append({'case':'successful fake suffix with non-ZIP bytes not counted','pass':r.returncode==1 and 'ZIP structure' in r.stderr})
 result={'pass':all(x['pass'] for x in rows),'cases':len(rows),'results':rows};a.out.write_text(json.dumps(result,indent=2)+'\n');print(result['pass'],len(rows));raise SystemExit(0 if result['pass'] else 1)
