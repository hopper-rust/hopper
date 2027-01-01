#!/usr/bin/env python3
"""Join authoritative Rust AST declarations with manually reviewed implementation evidence."""
import argparse, csv, collections, io, re, subprocess, sys
from pathlib import Path

root=Path(__file__).resolve().parents[2]
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--ast', type=Path, help='output of inventory-tool; otherwise invoke cargo')
p.add_argument('--check', action='store_true')
a=p.parse_args()
raw=a.ast.read_text() if a.ast else subprocess.check_output(
    ['cargo','run','--quiet','--locked','--offline','--manifest-path',str(here/'inventory-tool/Cargo.toml'),'--',str(root)],text=True)
definitions=list(csv.reader(io.StringIO(raw),delimiter='\t'))
with (here/'function-evidence.tsv').open() as f:
    facts={ (x['rust_file'],x['rust_symbol']):x for x in csv.DictReader(f,delimiter='\t') }
out=io.StringIO()
w=csv.writer(out,delimiter='\t',lineterminator='\n')
w.writerow('rust_file rust_line rust_symbol kind status blood_file blood_symbol evidence notes'.split())
seen=set()
for src,line,symbol,kind in definitions:
    key=(src,symbol)
    if key in seen: raise ValueError('ambiguous declaration '+str(key))
    seen.add(key)
    x=facts.get(key) or {'status':'unverified','blood_file':'','blood_symbol':'','evidence':'','notes':'No individually reviewed mapping yet; do not count as ported.'}
    if x['status'] not in ('implemented-tested','partial','not-ported','unverified'):raise ValueError(x)
    if x['blood_file'] and not (root/x['blood_file']).is_file():raise FileNotFoundError(x['blood_file'])
    if x['blood_file'] and not re.search(r'\bfn\s+'+re.escape(x['blood_symbol'])+r'(?:\s*<[^\n()]*>)?\s*\(', (root/x['blood_file']).read_text()):
        raise ValueError('missing native symbol: '+str(x))
    if x['evidence'] and not (root/x['evidence']).is_file():raise FileNotFoundError(x['evidence'])
    w.writerow([src,line,symbol,kind,*[x[k] for k in ('status','blood_file','blood_symbol','evidence','notes')]])
missing=set(facts)-seen
if missing:raise ValueError('evidence names absent from the pinned Rust tree: '+str(sorted(missing)))
dest=here/'function-inventory.tsv'
if a.check:
    if out.getvalue()!=dest.read_text():sys.exit('outdated function-inventory.tsv')
else: dest.write_text(out.getvalue())
print('declarations:',len(definitions),'; evidence:',len(facts),'; status:',dict(collections.Counter(
    facts.get((src,n),{}).get('status','unverified') for src,_,n,_ in definitions)))
