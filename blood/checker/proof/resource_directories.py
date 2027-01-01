#!/usr/bin/env python3
"""Native published-byte reports vs Rust slim→check, and prepared reports vs the exact real Rust slim bytes."""
from pathlib import Path
import argparse,tempfile,shutil,runpy,json,subprocess
root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--rust',type=Path,required=True);p.add_argument('--blood',type=Path,required=True);p.add_argument('--out',type=Path);a=p.parse_args();rb=a.rust.resolve();bb=a.blood.resolve()
def run(*args):return subprocess.run(list(map(str,args)),text=True,capture_output=True,check=True,timeout=120)
with tempfile.TemporaryDirectory() as d:
 t=Path(d);src=t/'fixtures.py';shutil.copy2(root/'blood/qa/fixtures.py',src);g=runpy.run_path(str(src));m=t/'mapping.json';m.write_text('[]');spec=t/'queries.json'
 meta=g['meta'](id='demo',name='Demo');rows={}
 samples={'only_empty_texture':[('assets/demo/textures/',b'')],'only_empty_custom':[('data/demo/custom/',b'')],'actual_texture':[('assets/demo/textures/pixel.png',b'x')],'empty_folder_beside_real':[('assets/demo/textures/pixel.png',b'x'),('data/demo/custom/',b'')],'actual_unknown':[('data/demo/custom/payload.json',b'{}')],'known_and_unknown':[('assets/demo/textures/pixel.png',b'x'),('data/demo/custom/payload.json',b'{}')],'sound_metadata':[('assets/demo/sounds.json',b'{}')],'no_resources':[],'empty_file_is_real':[('data/demo/recipe/blank.json',b'')]}
 for name,contents in samples.items():
    raw=t/(name+'.jar');slim=t/(name+'-slim.jar');raw.write_bytes(g['jar']([('fabric.mod.json',meta),('LICENSE',b'MIT'),('NOTICE',b'Demo'),*contents]))
    run(rb,'--slim',raw,slim)
    q=lambda path,flag:[{'file':path.name,'spdx':'MIT','slim_first':flag}]
    spec.write_text(json.dumps(q(raw,True)));ref=json.loads(run(rb,m,t,spec).stdout)[0]['report']
    value=json.loads(run(bb,m,'--jar-report',raw,'MIT').stdout)
    assert value==ref,(name,'raw',ref,value)
    spec.write_text(json.dumps(q(slim,False)));prepared_ref=json.loads(run(rb,m,t,spec).stdout)[0]['report']
    prepared=json.loads(run(bb,m,'--jar-report',slim,'MIT','--already-slimmed').stdout)
    assert prepared==prepared_ref==ref,(name,'slim')
    spec.write_text(json.dumps([{'file':raw.name,'spdx':'MIT'},{'file':slim.name,'spdx':'MIT','already_slimmed':True}]))
    batch=json.loads(run(bb,m,'--jar-batch',t,spec).stdout);assert [r['report'] for r in batch]==[ref,ref]
    rows[name]={'raw_equals_rust_slim_check':True,'prepared_equals_rust_direct_check':True,'both_batch_rows_exact':True,'only_files':value['scan'].get('only_files',False),'verdict':value['verdict']}
 out={'jar_cases':len(rows),'raw_exact':len(rows),'rust_produced_slim_exact':len(rows),'mixed_batch_rows_exact':2*len(rows),'cases':rows}
 if a.out:a.out.write_text(json.dumps(out,indent=2)+'\n')
 print(f"{len(rows)} raw pipeline reports, {len(rows)} real prepared reports, {2*len(rows)} mixed batch rows all exact vs Rust.")
