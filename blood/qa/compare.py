#!/usr/bin/env python3
import argparse, json, subprocess, concurrent.futures
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--rust',required=True);p.add_argument('--blood',required=True);p.add_argument('--library',required=True)
p.add_argument('--out',default='qa-results.json');p.add_argument('--jobs',type=int,default=4)
a=p.parse_args();here=Path(__file__).resolve().parent;fixtures=here/'fixtures';cases=json.loads((fixtures/'manifest.json').read_text())
def run(bin, args):
 try:
  r=subprocess.run([bin,*map(str,args)],capture_output=True,text=True,timeout=60)
 except subprocess.TimeoutExpired:return {'exit':124,'stderr':'timeout'}
 result={'exit':r.returncode,'stderr':r.stderr.strip()}
 if r.returncode==0:
  try:result['json']=json.loads(r.stdout)
  except ValueError:result['output']=r.stdout
 return result
def norm(report, blood):
 c=(report.get('classification') or {}) if blood else (report.get('scan') or {})
 license=report.get('license',{});scan=report.get('scan')
 result={'license':{k:license.get(k,False if k=='private' else '') for k in ('id','verdict','reason','private')},'verdict':report.get('verdict'),'summary':report.get('summary'),'private':report.get('private',False),'scan':None,'sunrise':(c.get('sunrise') if blood else report.get('sunrise'))}
 if scan is not None:
  result['scan']={k:scan.get(k,False if k=='only_files' else []) for k in ('loader','mod_id','name','version','environment','classes','mixins','obfuscated','only_files','bundled','bundled_read','other_files','requires','other_code','optional_code')}
  for k in ('mapped','unknown','unknown_mixins','compat_mixins'):
   result['scan'][k]=c.get(k,[])
 return result
def compare(name,spec):
 path=fixtures/spec['path']
 flags=['--private'] if spec['private'] else []
 r=run(a.rust,[a.library,path,spec['spdx'],*flags]); b=run(a.blood,[a.library,'--jar',path,spec['spdx'],*flags])
 d={}
 if r['exit']!=b['exit']:d['exit']=[r['exit'],b['exit']]
 if r['exit']!=0 and b['exit']!=0:
  if r['stderr']!=b['stderr']:d['error_text']=[r['stderr'],b['stderr']]
 if r.get('json') and b.get('json'):
  rn=norm(r['json'],False);bn=norm(b['json'],True)
  for k in rn:
   if k=='scan' and rn[k] is not None and bn[k] is not None:
    for x in rn[k]:
     if rn[k][x]!=bn[k][x]:d['scan.'+x]=[rn[k][x],bn[k][x]]
   elif rn[k]!=bn[k]:d[k]=[rn[k],bn[k]]
 return name,{'rust':r,'blood':b,'differences':d}
results={}
with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
 for name,result in pool.map(lambda kv:compare(*kv),cases.items()):
  results[name]=result;print(name, result['rust']['exit'],result['blood']['exit'],','.join(result['differences']) or 'MATCH',flush=True)
Path(a.out).write_text(json.dumps(results,indent=2,ensure_ascii=False))
print('total',len(results),'exact normalized',sum(not x['differences'] for x in results.values()),'exit parity',sum(x['rust']['exit']==x['blood']['exit'] for x in results.values()))
