#!/usr/bin/env python3
"""End-to-end one-command proof with actual native producer and official stock tool.
Negative mock providers/tool failures are strictly refusal tests, never positive evidence.
"""
import argparse,hashlib,json,os,pathlib,shutil,subprocess,tempfile,zipfile
p=argparse.ArgumentParser();p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--tool',required=True,type=pathlib.Path);p.add_argument('--case',type=pathlib.Path,action='append',required=True);p.add_argument('--refusal-case',type=pathlib.Path,action='append',default=[]);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--preserve',type=pathlib.Path);p.add_argument('--positive-only',action='store_true');a=p.parse_args()
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
def read_case(path):
 q=json.loads(path.read_text())
 for k in ('analysis','jar','source','stock_reference'):
  if k in q:q[k]=str((path.parent/q[k]).resolve())
 return q
def invoke(q,base,tool=None,tool_hash=None,generator=None,verb='autoport-verified',env=None):
 path=tool or a.tool.resolve()
 args=[str(a.blood.resolve()),verb,q['target'],q['analysis'],q['jar'],q['jar_sha512'],q['modrinth_url'],q['source'],q['source_sha512'],q['source_url'],str(base),'--stock-tool',str(path),tool_hash or sha(path)]
 return subprocess.run(args,env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str((generator or a.generator).resolve())}|(env or {}),capture_output=True,text=True,timeout=1250)
def suffix(target):return '.hmod' if target=='horizon' else '.smod'
def archive(file):
 with zipfile.ZipFile(file) as z:
  assert z.testzip() is None
  names=z.namelist();assert len(names)==len(set(names))
  cert=json.loads(z.read('NOTICE-AUTOPORT.json'));uses=json.loads(z.read('uses.json'))
 return names,cert,uses
a.work.mkdir(parents=True,exist_ok=True)
if a.preserve:a.preserve.mkdir(parents=True,exist_ok=True)
success=[];guards=[];real_refusals=[];explicit_debug_regression=None
with tempfile.TemporaryDirectory(prefix='actual-unified-autoport-',dir=a.work) as t:
 w=pathlib.Path(t)
 for i,path in enumerate(a.case):
  q=read_case(path); d=w/path.stem;d.mkdir();base=d/'final';target=q['target'];out=base.with_suffix(suffix(target));ref=pathlib.Path(q['stock_reference'])
  # Exercise the compatible explicit alias on one real profile.
  r=invoke(q,base,verb='autoport' if i%2 else 'autoport-verified')
  if r.returncode:raise RuntimeError(f'actual unified {path.stem}: {r.stdout}\n{r.stderr}')
  names,cert,uses=archive(out);expected=set(['Cargo.toml','LICENSE','NOTICE-AUTOPORT.json','NOTICE-Hopper.txt','NOTICE-Port.txt','NOTICE-Source-MIT.txt','README.md','src/lib.rs',target+'-mod.toml','uses.json'])|({'Cargo.lock'} if target=='horizon' else set())
  same=out.read_bytes()==ref.read_bytes();clean=set(d.iterdir())=={out}
  passed=same and clean and set(names)==expected and cert['target']==target and cert['original_jar_sha512']==q['jar_sha512'] and cert['source_archive_sha512']==q['source_sha512'] and cert['complete'] and cert['converter_kept']==0 and not cert['missing'] and uses['made_for']==cert['sdk'] and uses['schema']==(1 if target=='horizon' else 3) and r.stdout.count('Stock-verified')==1 and 'Verified emitted' not in r.stdout
  before=out.read_bytes();again=invoke(q,base);no_overwrite=again.returncode!=0 and out.read_bytes()==before and 'delegating' not in again.stderr
  if a.preserve and passed and no_overwrite:
   dest=a.preserve/(path.stem+suffix(target))
   with dest.open('xb') as handle:handle.write(before)
  success.append({'case':path.stem,'target':target,'pass':passed and no_overwrite,'sha256':sha(out),'bytes':out.stat().st_size,'byte_identical_to_independent_stock_package':same,'only_final_artifact':clean,'intermediate_announcement_suppressed':('Verified emitted' not in r.stdout),'no_overwrite':no_overwrite,'converted':cert['converter_converted'],'kept':cert['converter_kept'],'uses_schema':uses['schema'],'uses_api_items':len(uses['entries']),'embedded_binary_count':0,'stdout':r.stdout.replace(str(d),'<PROOF>')})
 for path in a.refusal_case:
  q=read_case(path);d=w/('refused-'+path.stem);d.mkdir();r=invoke(q,d/'final')
  real_refusals.append({'case':path.stem,'pass':r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout and 'Verified emitted' not in r.stdout,'stderr':r.stderr.strip()[-350:]})
 if not a.positive_only:
  q=read_case(a.case[0]);target=q['target'];original_sha=q['jar_sha512'];reference=pathlib.Path(q['stock_reference'])
  for label,change,th in [('wrong trusted JAR digest',{'jar_sha512':'0'*128},None),('wrong trusted source digest',{'source_sha512':'0'*128},None),('wrong stock executable digest',{},'0'*64)]:
   d=w/f'proof-{len(guards)}';d.mkdir();r=invoke(q|change,d/'final',tool_hash=th)
   guards.append({'case':label,'pass':r.returncode!=0 and not list(d.iterdir()) and 'delegating' not in r.stderr,'stderr':r.stderr.strip()[-250:]})
  # Real source candidate stage must not be exposed when stock is denied.
  mock=w/('cargo-'+target+'-mod');marker=w/'mock-events'
  mock.write_text('''#!/usr/bin/env python3
import os,sys,pathlib,shutil
events=pathlib.Path(os.environ['UNIFIED_MARKER']);mode=os.environ['UNIFIED_MODE']
def log(s):
 with events.open('a') as f:f.write(s+'\\n')
args=sys.argv[1:];target=args[0].replace('-mod','')
if args[1]=='--version':
 log('version');print('cargo-sunrise-mod commit 814d486a73389a36d02a4e5b1e04e43edd13a439 native-contract 2');sys.exit(0)
if args[1:]==['check','--uses']:
 log('source-check');sys.exit(3 if mode=='failed-check' else 0)
if args[1:]==['build']:
 log('build');out=pathlib.Path('target/'+target+'-mod/autoport_fixture'+('.smod' if target=='sunrise' else '.hmod'));out.parent.mkdir(parents=True,exist_ok=True)
 if mode=='failed-build':out.write_bytes(b'not verified');sys.exit(3)
 shutil.copyfile(os.environ['UNIFIED_KNOWN_STOCK'],out)
 sys.exit(0)
if args[1] in ['check','fits']:
 log('final-fit');sys.exit(2)
sys.exit(9)
''');mock.chmod(0o700)
  for mode in ['failed-check','failed-build','failed-fit']:
   if mode=='failed-fit' and target!='sunrise':continue # mock does not invent Horizon Cargo.lock
   marker.unlink(missing_ok=True);d=w/('mock-'+mode);d.mkdir()
   r=invoke(q,d/'final',tool=mock,env={'UNIFIED_MARKER':str(marker),'UNIFIED_MODE':mode,'UNIFIED_KNOWN_STOCK':str(reference)})
   steps=marker.read_text().splitlines() if marker.exists() else []
   expected=(['version'] if target=='sunrise' else [])+['source-check']+(['build'] if mode!='failed-check' else [])+(['final-fit'] if mode=='failed-fit' else [])
   ok=r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout and 'Verified emitted' not in r.stdout and steps==expected and 'delegating' in r.stderr
   guards.append({'case':'actual source stage + stock '+mode,'pass':ok,'steps':steps,'private_candidate_cleaned':not list(d.iterdir()),'stderr':r.stderr.strip()[-300:]})
  # No subsequent stock invocation after the producer fails to make a candidate.
  marker.unlink(missing_ok=True);d=w/'no-producer-artifact';d.mkdir();r=invoke(q,d/'final',tool=mock,generator=pathlib.Path('/usr/bin/true'),env={'UNIFIED_MARKER':str(marker),'UNIFIED_MODE':'failed-check','UNIFIED_KNOWN_STOCK':str(reference)})
  guards.append({'case':'producer exits success without candidate; stock never invoked','pass':r.returncode!=0 and not marker.exists() and not list(d.iterdir()),'stderr':r.stderr.strip()[-300:]})
  # Existing explicit operations remain usable for diagnosis, independent of
  # the shortcut. Re-run one actual known source/stock case in a private folder.
  d=w/'two-explicit-commands';d.mkdir();rawbase=d/'candidate';stockbase=d/'stock'
  gen_args=[str(a.blood.resolve()),'autoport-source',q['target'],q['analysis'],q['jar'],q['jar_sha512'],q['modrinth_url'],q['source'],q['source_sha512'],q['source_url'],str(rawbase)]
  r=subprocess.run(gen_args,env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())},capture_output=True,text=True,timeout=120)
  raw=rawbase.with_suffix(suffix(q['target']));f=stockbase.with_suffix(suffix(q['target']))
  if r.returncode==0 and raw.is_file():
   z=subprocess.run([str(a.blood.resolve()),'autoport-build',q['target'],str(raw),sha(raw),str(stockbase),'--stock-tool',str(a.tool.resolve()),sha(a.tool.resolve())],capture_output=True,text=True,timeout=1250)
   passed=z.returncode==0 and f.is_file() and f.read_bytes()==reference.read_bytes() and 'Verified emitted' in r.stdout and 'Stock-verified' in z.stdout
  else:passed=False
  explicit_debug_regression={'pass':passed,'case':'actual explicit source candidate and stock build still work','candidate_retained':raw.is_file(),'final_byte_identity':f.is_file() and f.read_bytes()==reference.read_bytes()}
result={'pass':all(x['pass'] for x in success+guards+real_refusals) and (explicit_debug_regression is None or explicit_debug_regression['pass']),'explicit_two_step_regression':explicit_debug_regression,'actual_stock_cases':len(success),'actual_stock_passed':sum(x['pass'] for x in success),'real_refusals':real_refusals,'negative_guards':guards,'real_outputs':success,'boundary':'Only actual native generator and official stock tool produced positive packages. Mock tools deliberately fail; no mock success or fabricated uses table.'}
a.out.write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items()if k not in ('negative_guards','real_refusals','real_outputs')});assert result['pass']
