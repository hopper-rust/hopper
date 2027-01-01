#!/usr/bin/env python3
"""Capture actual Rust converter unit-test inputs and replay real CLI binaries.

Capture instruments only a disposable git-archive copy of the original code.
No original test is changed or skipped; the original CLI oracle uses the same
current mapping tree as the native CLI. Hashes identify individual inputs.
"""
import argparse, hashlib, json, os, pathlib, subprocess, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser();p.add_argument('--rust',type=pathlib.Path,required=True);p.add_argument('--previous',type=pathlib.Path,required=True);p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--capture',type=pathlib.Path,required=True);p.add_argument('--cargo',default='cargo');p.add_argument('--capture-if-missing',action='store_true');a=p.parse_args()
def capture():
 with tempfile.TemporaryDirectory(prefix='hopper-original-capture-') as tmp:
  root=pathlib.Path(tmp)
  with subprocess.Popen(['git','archive','HEAD'],cwd=ROOT,stdout=subprocess.PIPE) as arch:
   subprocess.run(['tar','-xf','-','-C',str(root)],stdin=arch.stdout,check=True)
   arch.stdout.close()
   if arch.wait():raise RuntimeError("archive failed")
  path=root/'core/src/convert/mod.rs';text=path.read_text()
  seam='pub fn convert(library: &Library, files: &[JavaFile], key_id: &dyn Fn(&str) -> String) -> Converted {'
  assert text.count(seam)==1
  hook=r'''
    if let Ok(path) = std::env::var("HOPPER_CAPTURE_CONVERTER_CORPUS") {
        use std::io::Write;
        let inputs: Vec<_> = files.iter().map(|f| serde_json::json!({"path":f.path,"text":f.text})).collect();
        writeln!(std::fs::OpenOptions::new().create(true).append(true).open(path).unwrap(), "{}", serde_json::to_string(&inputs).unwrap()).unwrap();
    }
'''
  path.write_text(text.replace(seam,seam+hook))
  captured=root/'inputs.jsonl'
  subprocess.run([a.cargo,'test','--locked','--offline','-p','hopper-core','--features','convert','--lib','convert::','--','--test-threads=1'],cwd=root,env=os.environ|{'HOPPER_CAPTURE_CONVERTER_CORPUS':str(captured)},check=True,timeout=600)
  a.capture.write_bytes(captured.read_bytes())
if not a.capture.exists():
 if not a.capture_if_missing:raise SystemExit('Supply prior capture or explicitly --capture-if-missing')
 capture()
seen=set();records=[];timeouts=[];duplicate_paths=[]
env={k:v for k,v in os.environ.items() if not k.startswith('HOPPER_')}
with tempfile.TemporaryDirectory(prefix='hopper-original-corpus-') as tmp:
 for line in a.capture.read_text().splitlines():
  files=json.loads(line);key=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest()
  if key in seen:continue
  seen.add(key)
  if len({f["path"] for f in files})!=len(files):
   duplicate_paths.append(key);continue
  with tempfile.TemporaryDirectory(dir=tmp) as work:
   folder=pathlib.Path(work)
   for f in files:
    rel=pathlib.PurePosixPath(f['path'])
    if rel.is_absolute() or '..' in rel.parts or not rel.parts:raise RuntimeError('unsafe captured path')
    dst=folder/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_text(f['text'])
   vals=[]
   for role,exe in [('rust',a.rust),('previous',a.previous),('blood',a.blood)]:
    try:
     r=subprocess.run([str(exe.resolve()),'convert',str(folder),'--json','--library',str(ROOT/'library')],cwd=ROOT,env=env,capture_output=True,text=True,timeout=60)
    except subprocess.TimeoutExpired:
     timeouts.append({'input_sha256':key,'engine':role});vals.append(None);continue
    if r.returncode==0:
     try: decoded=json.loads(r.stdout)
     except json.JSONDecodeError:decoded=None
    else: decoded=None
    vals.append((r.returncode,r.stdout,decoded))
   if any(v is None for v in vals):continue
   original,prev,new=vals
   if original[2] is None or prev[2] is None or new[2] is None:
    records.append({'input_sha256':key,'files':len(files),'status': [v[0] for v in vals],'previous_exact':False,'current_exact':False,'previous_equals_current':prev[:2]==new[:2],'non_json_or_failure':True});continue
   records.append({'input_sha256':key,'files':len(files),'status':[v[0] for v in vals],
                   'previous_exact':original[:2]==prev[:2],'current_exact':original[:2]==new[:2],
                   'previous_equals_current':prev[:2]==new[:2],
                   'original_converted':original[2]['converted'],'previous_converted':prev[2]['converted'],'current_converted':new[2]['converted'],
                   'original_class_files':len(original[2]['classes']),'previous_class_files':len(prev[2]['classes']),'current_class_files':len(new[2]['classes'])})
receipt={'scope':'Fresh actual original/default native CLI using identical pinned mapping tree; actual original Rust unit-test inputs; raw test inputs may intentionally omit imports or violate supported ownership. Exact JSON and counts are not a universal Java or gameplay claim.',
         'capture_sha256':hashlib.sha256(a.capture.read_bytes()).hexdigest(),'input_count':len(seen),'replayed':len(records),'timeouts':timeouts,'duplicate_paths':duplicate_paths,
         'previous_exact':sum(r['previous_exact'] for r in records),'current_exact':sum(r['current_exact'] for r in records),'unchanged_current':sum(r['previous_equals_current'] for r in records),
         'prior_exact_lost':[r['input_sha256'] for r in records if r['previous_exact'] and not r['current_exact']],
         'converted_count_lower':[r['input_sha256'] for r in records if r.get('current_converted',0)<r.get('previous_converted',0)],
         'binary_sha256':{k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in [('rust',a.rust),('previous',a.previous),('blood',a.blood)]},'rows':records}
a.out.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({k:v for k,v in receipt.items() if k!='rows'},indent=2))
