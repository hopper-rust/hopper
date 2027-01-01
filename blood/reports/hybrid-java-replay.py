#!/usr/bin/env python3
"""Replay existing pinned original Hopper semantic fixture oracle outputs using a freshly built Blood semantic application."""
import argparse,json,pathlib,hashlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=pathlib.Path);p.add_argument('--output',required=True,type=pathlib.Path)
a=p.parse_args();source=pathlib.Path(__file__).resolve().parent.parent/'semantic/emit-differential-results.json';old=json.loads(source.read_text()); rows=[]
keys=('hooks','sunrise','converted','statements','kept')
for fixture in old['cases']:
 request={'mode':'emit','files':fixture['files'],'source_game':fixture.get('source_game','')}
 run=subprocess.run([str(a.binary.resolve())],input=json.dumps(request),capture_output=True,text=True,timeout=30)
 if run.returncode!=0:
  rows.append({'case':fixture['case'],'status':'execution-error','error':run.stderr});continue
 new=json.loads(run.stdout); prior=fixture['blood']; oracle=fixture.get('upstream',{})
 prior_exact=all(new.get(k)==prior.get(k) for k in (*keys,'emitted','recognized'))
 original_exact=all(new.get(k)==oracle.get(k) for k in keys) if fixture['status']=='exact' else None
 safe_refusal=(new.get('emitted')==0 and not new.get('hooks') and not new.get('sunrise')) if fixture['status']=='conservative_refusal' else None
 passed=prior_exact and (original_exact is not False) and (safe_refusal is not False)
 rows.append({'case':fixture['case'],'historic_status':fixture['status'],'passed':passed,'prior_exact':prior_exact,'stored_original_exact':original_exact,'safe_refusal_preserved':safe_refusal,
              'output_diff':{k:{'previous':prior.get(k),'actual':new.get(k)} for k in (*keys,'emitted','recognized') if new.get(k)!=prior.get(k)}})
report={'proof_scope':'Fresh Blood application execution against existing stored pinned upstream Rust oracle outputs; not fresh Rust oracle execution or real in-game mod run.',
'fixture_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'blood_binary_sha256':hashlib.sha256(a.binary.read_bytes()).hexdigest(),
'total':len(rows),'passed':sum(bool(r.get('passed')) for r in rows),'rows':rows}
a.output.write_text(json.dumps(report,indent=2)+'\n')
print({k:v for k,v in report.items() if k!='rows'})
for r in rows:
 if not r.get('passed'):print(r)
