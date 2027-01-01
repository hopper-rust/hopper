#!/usr/bin/env python3
"""Replay original Rust class-test calls through two real Blood converters and the reference Rust CLI.

By default capture those calls by instrumenting only a disposable git archive,
never modifying the caller's checkout. --capture can reuse a JSONL file created
by that instrumentation. Use a built Rust CLI with matching original sources.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[2]
ap=argparse.ArgumentParser(description=__doc__)
for flag in ('previous','blood','rust','output'):
    ap.add_argument('--'+flag,type=Path,required=True)
ap.add_argument('--cargo',default='cargo')
ap.add_argument('--capture',type=Path)
a=ap.parse_args()
def execute(argv, *, cwd=ROOT, stdin=None):
    return subprocess.run([str(x) for x in argv],cwd=cwd,input=stdin,text=True,
                          check=True,capture_output=True,timeout=120).stdout
def capture_inputs(root):
    staging=root/'capture-src';staging.mkdir()
    with subprocess.Popen(['git','archive','HEAD'],cwd=ROOT,stdout=subprocess.PIPE) as archive:
        subprocess.run(['tar','-xf','-','-C',str(staging)],stdin=archive.stdout,check=True)
        archive.stdout.close()
        if archive.wait():raise RuntimeError('git archive failed')
    target=staging/'core/src/convert/classes/tests.rs'
    marker='    convert(&Library::default(), &files, &crate::generate::key_id).classes.files'
    source=target.read_text()
    if source.count(marker)!=1: raise ValueError('original class-test seam has changed')
    target.write_text(source.replace(marker,'''    if let Ok(path) = std::env::var("HOPPER_CLASS_CAPTURE") {
        use std::io::Write;
        let inputs: Vec<_> = files.iter().map(|f| serde_json::json!({"path":f.path,"text":f.text})).collect();
        writeln!(std::fs::OpenOptions::new().create(true).append(true).open(path).unwrap(), "{}", serde_json::to_string(&inputs).unwrap()).unwrap();
    }
'''+marker))
    captured=root/'inputs.jsonl'
    subprocess.run([a.cargo,'test','--locked','--offline','-p','hopper-core','--features','convert',
                    '--lib','convert::classes::tests::','--','--test-threads=1'],
                   cwd=staging,check=True,env={**os.environ,'HOPPER_CLASS_CAPTURE':str(captured)})
    return captured
def methods(rows):
    return {(k,m) for k,v in rows for m in re.findall(r'\bpub fn ([^\s(<]+)',v)}
with tempfile.TemporaryDirectory(prefix='hopper-class-regression-') as d:
    root=Path(d);capture=a.capture or capture_inputs(root);lines=capture.read_text().splitlines()
    seen=set();unchanged=0;gained=0;lost_exact=0;lost_methods=0;exact=[0,0];counts=[0,0];changes=[]
    for line in lines:
        files=json.loads(line)
        raw=json.dumps(files,sort_keys=True)
        key=hashlib.sha256(raw.encode()).hexdigest()
        if key in seen: continue
        seen.add(key)
        old=json.loads(execute([a.previous.resolve()],stdin=raw))['classes']
        new=json.loads(execute([a.blood.resolve()],stdin=raw))['classes']
        unchanged+=old==new
        with tempfile.TemporaryDirectory(dir=root) as td:
            folder=Path(td)
            for file in files:
                rel=Path(file['path'])
                if rel.is_absolute() or '..' in rel.parts: raise ValueError(rel)
                dest=folder/rel;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(file['text'])
            upstream=json.loads(execute([a.rust.resolve(),'convert',folder,'--json']))['classes']
        before,after=(c['files']==upstream for c in (old,new))
        exact[0]+=before;exact[1]+=after;counts[0]+=old['methods'];counts[1]+=new['methods']
        removed=methods(old['files'])-methods(new['files']);added=methods(new['files'])-methods(old['files'])
        lost_exact+=before and not after;lost_methods+=bool(removed);gained+=bool(added)
        if old!=new:changes.append(dict(input_sha256=key,old_methods=old['methods'],new_methods=new['methods'],
                                        previous_exact=before,current_exact=after,removed=sorted(removed),added=sorted(added)))
    outcome=dict(scope='Original core::convert::classes test inputs; exact class modules, reported method counts and named output retention. No universal behavioral-parity claim.',
                 helper_records=len(lines),unique_inputs=len(seen),unchanged_class_results=unchanged,
                 previously_exact_module_lists_lost=lost_exact,cases_with_lost_public_methods=lost_methods,
                 cases_with_added_public_methods=gained,original_exact_module_lists_before_and_after=exact,
                 sum_reported_methods_before_and_after=counts,changes=changes)
    a.output.write_text(json.dumps(outcome,indent=2)+'\n')
    print({k:v for k,v in outcome.items() if k not in ('scope','changes')})
    if lost_exact or lost_methods: raise SystemExit('regression: an earlier exact result or method was lost')
