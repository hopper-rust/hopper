#!/usr/bin/env python3
"""Validate the offline batch surface; optional warm, prebuilt scanner timing (not compilation)."""
from pathlib import Path
import argparse, json, tempfile, subprocess, statistics, time, shutil, runpy
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--rust',type=Path,required=True);p.add_argument('--benchmark-library',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
bb,rb=a.blood.resolve(),a.rust.resolve();root=Path(__file__).resolve().parents[3]
def run(*args):return subprocess.run(list(map(str,args)),text=True,capture_output=True,timeout=240)
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d);cpp=tmp/'fixtures.py';shutil.copy2(root/'blood/qa/fixtures.py',cpp);g=runpy.run_path(str(cpp));jars=tmp/'fixtures';lib=tmp/'mapping.json';lib.write_text('[]');spec=tmp/'batch.json'
    q=[{'file':f+'.jar','spdx':l,'target':t,'private':priv} for f in ('data_recipe','data_loot_modifiers','fabric_known_api','neoforge_client','no_metadata','broken_zip') for l,priv in [('MIT',False),('All rights reserved',False),('LicenseRef-Demo',True)] for t in [None,'horizon','sunrise']]
    spec.write_text(json.dumps(q));r=run(rb,lib,jars,spec);b=run(bb,lib,'--jar-batch',jars,spec);assert r.returncode==b.returncode==0,(r.stderr,b.stderr);assert json.loads(r.stdout)==json.loads(b.stdout)
    guarded=[]
    def batch(rows,library=lib,folder=jars):
        spec.write_text(json.dumps(rows));return run(bb,library,'--jar-batch',folder,spec)
    assert json.loads(batch([],tmp/'absent',tmp/'absent').stdout)==[];guarded.append('empty-needs-no-mappings-or-directory')
    refused=batch([{'file':'absent.jar','spdx':'All rights reserved'}],tmp/'absent',tmp/'absent');assert refused.returncode==0 and json.loads(refused.stdout)[0]['report']['verdict']=='cant_port';guarded.append('license-before-mapping-and-file')
    for n in ('../x.jar','nested/x.jar','C:\\x.jar','.hidden.jar','not.txt'):
        bad=batch([{'file':n,'spdx':'MIT'}]);assert bad.returncode and not bad.stdout;guarded.append('reject:'+n)
    assert batch([{'file':'demo.jar','spdx':'MIT','target':'mars'}]).returncode;guarded.append('reject:unknown-target')
    assert batch([{'file':'demo.jar','spdx':'MIT'}]*4097).returncode;guarded.append('reject:case-bound')
    (jars/'link.jar').symlink_to(jars/'plain_fabric.jar')
    x=json.loads(batch([{'file':'missing.jar','spdx':'MIT'},{'file':'link.jar','spdx':'MIT'},{'file':'plain_fabric.jar','spdx':'MIT'}]).stdout)
    assert x[0]['error'] and x[1]['error'] and x[2]['report']['scan'];guarded.append('continue-after-missing-and-symlink')
    report={'exact_mixed_license_target_reports_or_errors':len(q),'guarded':guarded,'timing':None}
    if a.benchmark_library:
        mapping=a.benchmark_library.resolve();qs=[{'file':f+'.jar','spdx':'MIT'} for f in ('data_recipe','data_translation','mixin_game','mixin_foreign','neoforge_client','fabric_known_api','fabric_unknown_api','fabric_optional_code')]
        spec.write_text(json.dumps(qs))
        def measure(f):start=time.perf_counter();result=f();return time.perf_counter()-start,result
        def batch_mode():r=run(bb,mapping,'--jar-batch',jars,spec);assert r.returncode==0,r.stderr;return [x['report'] or x['error'] for x in json.loads(r.stdout)]
        def ones():
            out=[]
            for q in qs:
                r=run(bb,mapping,'--jar-report',jars/q['file'],'MIT');assert r.returncode in (0,1);out.append(json.loads(r.stdout) if r.returncode==0 else r.stderr.strip())
            return out
        assert batch_mode()==ones()
        one=[];bat=[]
        for _ in range(3):
            t,x=measure(ones);one.append(t);t,y=measure(batch_mode);bat.append(t);assert x==y
        report['timing']={'task':'eight prebuilt native Blood scans; compiler is NOT invoked','mappings_bytes':mapping.stat().st_size,
            'standalone_seconds':one,'batch_seconds':bat,'median_ratio':round(statistics.median(one)/statistics.median(bat),2),
            'limits':'warm OS cache, one Linux machine, concurrent development, one small corpus; no inference about .hmod builds, Horizon or Rust speed'}
    if a.out:a.out.write_text(json.dumps(report,indent=2)+'\n')
    print(f"{len(q)} exact mixed rows; {len(guarded)} safeguards; timing={report['timing']}")
