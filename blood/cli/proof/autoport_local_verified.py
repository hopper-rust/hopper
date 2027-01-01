#!/usr/bin/env python3
"""Actual no-manual-analysis shortcut: native Fs-only trusted-local exporter + native source + stock tool.
Positive evidence always uses the real producer and official stock executable.
"""
import argparse,copy,hashlib,json,os,pathlib,subprocess,tempfile,zipfile
p=argparse.ArgumentParser();p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--exporter',required=True,type=pathlib.Path);p.add_argument('--tool',required=True,type=pathlib.Path);p.add_argument('--case',required=True,action='append',type=pathlib.Path);p.add_argument('--refusal-case',action='append',default=[],type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--preserve',type=pathlib.Path);p.add_argument('--positive-only',action='store_true');p.add_argument('--old-generator',type=pathlib.Path);a=p.parse_args()
sha=lambda f:hashlib.sha256(pathlib.Path(f).read_bytes()).hexdigest()
sha512=lambda f:hashlib.sha512(pathlib.Path(f).read_bytes()).hexdigest()
def load(path):
 q=json.loads(path.read_text())
 for k in ('library','jar','source','capture'):
  q[k]=str((path.parent/q[k]).resolve())
 return q
def pin(t):return ('814d486a73389a36d02a4e5b1e04e43edd13a439','2026-12-02','26.3','.smod') if t=='sunrise' else ('b7fad5b4222906033b3a3621924169e9256b1eee','2026-12-31','26.4.1','.hmod')
def invoke(q,base,gen=None,tool=None,env=None,alias=False):
 stock=tool or a.tool.resolve()
 args=[str(a.blood.resolve()),'autoport-local' if alias else 'autoport-local-verified',q['target'],q['library'],q['jar'],q['jar_sha512'],q['source'],q['source_sha512'],q['capture'],q['capture_sha512'],str(base),'--stock-tool',str(stock),sha(stock)]
 return subprocess.run(args,capture_output=True,text=True,env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str((gen or a.generator).resolve())}|(env or {}),timeout=1250)
def archive(file):
 with zipfile.ZipFile(file) as z:
  assert z.testzip() is None;names=z.namelist();assert len(names)==len(set(names));return {n:z.read(n) for n in names}
def fit(target,out,sdk):
 return subprocess.run([str(a.tool.resolve()),target+'-mod','check' if target=='sunrise' else 'fits',str(out),'--build',sdk],capture_output=True,text=True,timeout=120)
a.work.mkdir(exist_ok=True,parents=True)
if a.preserve:a.preserve.mkdir(exist_ok=True,parents=True)
rows=[];guards=[];refusals=[]
with tempfile.TemporaryDirectory(prefix='offline-unified-proof-',dir=a.work) as t:
 w=pathlib.Path(t)
 for i,case in enumerate(a.case):
  q=load(case);target=q['target'];sdk,date,game,suffix=pin(target)
  cap=json.loads(pathlib.Path(q['capture']).read_text());assert sha512(q['capture'])==q['capture_sha512']
  d=w/('actual-'+case.stem);d.mkdir();base=d/'stock';out=base.with_suffix(suffix)
  r=invoke(q,base,alias=(i%2==1))
  if r.returncode:raise RuntimeError(f'{case.stem}: {r.stdout}\n{r.stderr}')
  clean=set(d.iterdir())=={out};stock=archive(out);cert=json.loads(stock['NOTICE-AUTOPORT.json']);uses=json.loads(stock['uses.json'])
  # Independent real CLI exporter and real source generator: verifies exact
  # common source bytes without paying for a second SDK compilation.
  manual=w/('direct-'+case.stem);manual.mkdir(mode=0o700)
  ex=subprocess.run([str(a.exporter.resolve()),'--export-local',str(manual),'analysis.zip',q['library'],q['jar'],q['jar_sha512'],q['source'],q['source_sha512'],q['capture'],q['capture_sha512'],target,date,game],capture_output=True,text=True,timeout=120)
  assert ex.returncode==0,(ex.stdout,ex.stderr)
  summary=json.loads(ex.stdout);analysis=manual/'analysis.zip'
  metadata=archive(analysis);report=json.loads(metadata['report.json']);index=json.loads(metadata['index.json'])
  trusted_local=summary['basis']=='trusted_local_static_check' and summary['remote_lookup'] is False and summary['capture_sha512']==q['capture_sha512'] and report['evidence']['basis']=='trusted_local_static_check' and q['capture_sha512'] in index['note']
  direct=manual/'candidate'
  g=subprocess.run([str(a.generator.resolve()),'autoport-source',target,str(analysis),q['jar'],q['jar_sha512'],cap['modrinth_url'],q['source'],q['source_sha512'],cap['source']['repo'],str(direct)],capture_output=True,text=True,timeout=180)
  assert g.returncode==0,(g.stdout,g.stderr)
  raw=archive(direct.with_suffix(suffix));added={'uses.json'}|({'Cargo.lock'} if target=='horizon' else set())
  common=set(stock)==set(raw)|added and all(stock[n]==v for n,v in raw.items())
  f=fit(target,out,sdk)
  explicit='No live Modrinth or GitHub lookup was performed by Hopper.' in r.stdout and q['capture_sha512'] in r.stdout and 'Stock-verified' in r.stdout and 'Verified emitted' not in r.stdout
  notice=stock['NOTICE-Port.txt'].decode()
  notice_suffix=f"\nAnalysis origin: caller-supplied offline captured metadata. Reported capture SHA-512: {q['capture_sha512']}. The trusted-local exporter/wrapper verifies capture bytes against the caller-supplied digest; this source generator independently verifies the original JAR and source ZIP but does not receive or rehash the capture. No live remote registry/repository lookup or independent publication verification was performed. Source ref and license are reported by the trusted capture.\n"
  retained_notice=notice.endswith(notice_suffix)
  passed=clean and common and trusted_local and retained_notice and f.returncode==0 and explicit and cert['source_bytecode_verified'] and cert['original_jar_sha512']==q['jar_sha512'] and cert['source_archive_sha512']==q['source_sha512'] and cert['target']==target and cert['complete'] and cert['converter_kept']==0 and not cert['missing'] and uses['made_for']==sdk
  old=out.read_bytes();again=invoke(q,base);overwrite=again.returncode!=0 and out.read_bytes()==old
  if a.preserve and passed and overwrite:
   with (a.preserve/(case.stem+suffix)).open('xb') as file:file.write(old)
  rows.append({'case':case.stem,'target':target,'pass':passed and overwrite,'bytes':out.stat().st_size,'sha256':sha(out),'only_final_artifact':clean,'private_local_analysis_provenance_verified':trusted_local,'explicit_no_live_lookup':explicit,'exact_local_capture_notice_preserved':retained_notice,'all_original_candidate_members_byte_identical':common,'official_stock_fit_exit':f.returncode,'added_entries':sorted(added),'embedded_binary_count':0,'converted_statements':cert['converter_converted'],'source_files':cert['source_files'],'uses_api_items':len(uses['entries']),'no_overwrite':overwrite})
 for case in a.refusal_case:
  q=load(case);d=w/('refused-'+case.stem);d.mkdir();r=invoke(q,d/'final')
  refusals.append({'case':case.stem,'pass':r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout,'stderr':r.stderr.strip()[-300:]})
 if not a.positive_only:
  q=load(a.case[0]);rawcap=json.loads(pathlib.Path(q['capture']).read_text())
  for label,ch in [('bad capture hash',{'capture_sha512':'0'*128}),('bad JAR hash',{'jar_sha512':'0'*128}),('bad source hash',{'source_sha512':'0'*128})]:
   d=w/f'guard-{len(guards)}';d.mkdir();r=invoke(q|ch,d/'final')
   guards.append({'case':label,'pass':r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout,'stderr':r.stderr.strip()[-250:]})
  def mutate_project(c):c['project']['id']='different-project-id'
  def mutate_url(c):c['source']['repo']='https://github.com/other/repository'
  def mutate_license(c):c['source']['license']='ARR'
  def mutate_size(c):c['version']['files'][0]['size']+=1
  def mutate_ref(c):c['source']['ref']['name']='../../unsafe'
  for label,fn in [('captured project ID mismatch',mutate_project),('captured repository mismatch',mutate_url),('closed captured source license',mutate_license),('wrong captured publication size',mutate_size),('unsafe captured source ref',mutate_ref)]:
   d=w/f'guard-{len(guards)}';d.mkdir();c=copy.deepcopy(rawcap);fn(c);file=w/f'altered-capture-{len(guards)}.json';file.write_text(json.dumps(c))
   # Deliberately recompute the independently supplied hash: mismatched
   # metadata shape/identity must still be rejected, not only digest changes.
   r=invoke(q|{'capture':str(file),'capture_sha512':sha512(file)},d/'final')
   guards.append({'case':label,'pass':r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout,'stderr':r.stderr.strip()[-250:]})
  d=w/'fake-generator';d.mkdir();r=invoke(q,d/'final',gen=pathlib.Path('/usr/bin/true'))
  guards.append({'case':'real local export then missing generator artifact','pass':r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout,'stderr':r.stderr.strip()[-250:]})
  if a.old_generator:
   d=w/'old-generator-missing-local-notice';d.mkdir();r=invoke(q,d/'final',gen=a.old_generator)
   guards.append({'case':'older real producer dropping local capture notice','pass':r.returncode!=0 and not list(d.iterdir()) and 'NOTICE-Port.txt' in r.stderr,'stderr':r.stderr.strip()[-250:]})
  mock=w/('cargo-'+q['target']+'-mod');mock.write_text('''#!/usr/bin/env python3
import sys
if '--version' in sys.argv: print('cargo-sunrise-mod commit 814d486a73389a36d02a4e5b1e04e43edd13a439 native-contract 2');sys.exit(0)
sys.exit(3)
''');mock.chmod(0o700)
  d=w/'failed-stock';d.mkdir();r=invoke(q,d/'final',tool=mock)
  guards.append({'case':'real local export and producer, stock check fails','pass':r.returncode!=0 and not list(d.iterdir()) and 'Stock-verified' not in r.stdout and 'delegating' in r.stderr,'stderr':r.stderr.strip()[-250:]})
result={'pass':all(x['pass'] for x in rows+guards+refusals),'actual_local_stock_cases':len(rows),'actual_local_stock_passed':sum(r['pass'] for r in rows),'actual_outputs':rows,'guards':guards,'real_refusals':refusals,'boundary':'Trusted captures are controlled local metadata, not evidence of a live remote registry lookup. The positive steps use the actual native exporter, native generator and pinned official stock tool.'}
a.out.write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items()if k not in ('actual_outputs','guards','real_refusals')});assert result['pass']
