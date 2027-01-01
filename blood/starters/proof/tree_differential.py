#!/usr/bin/env python3
"""Exact original starter output tree comparison (same-process Blood workflow)."""
import argparse,pathlib,json,hashlib
p=argparse.ArgumentParser();p.add_argument('--rust',type=pathlib.Path,required=True);p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--manifest',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['original-projection','native-converter'],required=True);p.add_argument('--require-exact',action='store_true');a=p.parse_args();sha=lambda b:hashlib.sha256(b).hexdigest();m=json.loads(a.manifest.read_text());rows=[]
for x in m['requests']:
 root=pathlib.Path(x['folder'])/x['id'];r=a.rust/root;b=a.blood/root
 data=lambda base:{p.relative_to(base).as_posix():p.read_bytes() for p in base.rglob('*') if p.is_file()}
 aa=data(r);bb=data(b);diff={k:{'rust_sha256':sha(aa[k]) if k in aa else None,'blood_sha256':sha(bb[k]) if k in bb else None} for k in sorted(aa.keys()|bb.keys()) if aa.get(k)!=bb.get(k)}
 rows.append({'folder':x['folder'],'id':x['id'],'rust_files':len(aa),'blood_files':len(bb),'exact':bool(aa) and not diff,'differences':diff})
report={'mode':a.mode,'scope':'raw source trees, not compiled or installed mods','all_exact':all(r['exact'] for r in rows),'rows':rows};a.out.write_text(json.dumps(report,indent=2)+'\n');print('exact project trees:',sum(r['exact'] for r in rows),'/',len(rows));print('members:',sum(r['rust_files'] for r in rows),'/',sum(r['blood_files'] for r in rows))
if a.require_exact:assert report['all_exact']
