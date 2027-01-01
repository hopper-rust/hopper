#!/usr/bin/env python3
"""Negative-only stock process staging checks using known real package bytes.
No mock is a successful stock tool. The official positive proof lives separately.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile,zipfile
p=argparse.ArgumentParser();p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--candidate',required=True,type=pathlib.Path);p.add_argument('--known-official-package',required=True,type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
pin='814d486a73389a36d02a4e5b1e04e43edd13a439'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
a.work.mkdir(parents=True,exist_ok=True);results=[]
with tempfile.TemporaryDirectory(prefix='mock-stock-denials-',dir=a.work) as t:
 w=pathlib.Path(t);tool=w/'cargo-sunrise-mod';marker=w/'tool-events'
 tool.write_text('''#!/usr/bin/env python3
import os,sys,pathlib,shutil,zipfile
mode=os.environ['STOCK_NEG_MODE'];known=pathlib.Path(os.environ['STOCK_NEG_PACKAGE'])
events=pathlib.Path(os.environ['STOCK_NEG_MARKER']);args=sys.argv[1:]
def log(s):
 with events.open('a') as f:f.write(s+'\\n')
assert args[0]=='sunrise-mod'
if args[1]=='--version':
 log('version');print('WRONG' if mode=='bad-version' else 'cargo-sunrise-mod commit 814d486a73389a36d02a4e5b1e04e43edd13a439 native-contract 2');sys.exit(0)
if args[1:] == ['check','--uses']:
 log('source-check');sys.exit(3 if mode=='failed-check' else 0)
if args[1:] == ['build']:
 log('build');out=pathlib.Path('target/sunrise-mod/autoport_fixture.smod');out.parent.mkdir(parents=True,exist_ok=True)
 if mode=='empty-build':sys.exit(0)
 if mode=='failed-build':out.write_bytes(b'incomplete');sys.exit(3)
 shutil.copyfile(known,out)
 if mode=='extra-binary':
  with zipfile.ZipFile(out,'a') as z:z.writestr('target/unexpected.so',b'not a compiled binary; negative test')
 sys.exit(0)
if args[1]=='check' and args[-2:]==['--build','814d486a73389a36d02a4e5b1e04e43edd13a439']:
 log('fit')
 if mode=='mutated-after-fit':
  with pathlib.Path(args[2]).open('ab') as f:f.write(b'changed after check')
  sys.exit(0)
 sys.exit(2)
sys.exit(9)
''')
 tool.chmod(0o700)
 tests={'bad-version':['version'],'failed-check':['version','source-check'],'failed-build':['version','source-check','build'],'empty-build':['version','source-check','build'],'extra-binary':['version','source-check','build'],'fit-failure':['version','source-check','build','fit'],'mutated-after-fit':['version','source-check','build','fit']}
 for mode,expected in tests.items():
  marker.unlink(missing_ok=True);base=w/mode
  cmd=[str(a.blood.resolve()),'autoport-build','sunrise',str(a.candidate.resolve()),sha(a.candidate),str(base),'--stock-tool',str(tool.resolve()),sha(tool)]
  env=os.environ|{'STOCK_NEG_MODE':mode,'STOCK_NEG_PACKAGE':str(a.known_official_package.resolve()),'STOCK_NEG_MARKER':str(marker)}
  q=subprocess.run(cmd,env=env,capture_output=True,text=True,timeout=90)
  got=marker.read_text().splitlines() if marker.exists() else []
  final=base.with_suffix('.smod');absent=not final.exists() and not final.is_symlink()
  ok=q.returncode!=0 and absent and not ('Stock-verified' in q.stdout) and got==expected
  results.append({'case':mode,'pass':ok,'actual_steps':got,'expected_steps':expected,'final_artifact_absent':absent,'stderr':q.stderr.strip()})
result={'pass':all(r['pass'] for r in results),'guard_cases':len(results),'passed_guards':sum(r['pass'] for r in results),'results':results,'boundary':'Mocks exercise rejection only. Existing real official package bytes are used for failure-after-build tests; no successful mock stock build or generated uses.json claim.'}
a.out.write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items()if k!='results'});assert result['pass']
