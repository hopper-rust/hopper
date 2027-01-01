#!/usr/bin/env python3
"""Replay all previous bounded stateful/class-hook source reports."""
import argparse,concurrent.futures,json
from pathlib import Path
from stateful_class_hook_differential import report,digest,cases as standalone
from nested_stateful_class_hook_differential import cases as nested
from cross_stateful_class_hook_differential import cases as cross
from linked_class_hook_differential import cases as linked

def cases():
    for n,text,*_ in standalone():yield "standalone",n,[{"path":"demo/Demo.java","text":text}]
    for n,text,*_ in nested():yield "nested",n,[{"path":"Main.java","text":text}]
    for n,text,*_ in cross():yield "cross",n,[{"path":"Main.java","text":text}]
    for n,files,*_ in linked():yield "linked",n,[{"path":k,"text":v} for k,v in files.items()]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("native","prior","rust","out"):p.add_argument("--"+key,required=True,type=Path)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2]);a=p.parse_args()
    def one(case):
        suite,name,fs=case
        n=report(a.native,a.root,fs);o=report(a.rust,a.root,fs);old=report(a.prior,a.root,fs)
        return {"suite":suite,"case":name,"unchanged_prior":n==old,"prior_exact_original":old==o,"native_exact_original":n==o}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(one,cases()))
    changes=[{"suite":r["suite"],"case":r["case"]} for r in rows if not r["unchanged_prior"]]
    lost=[{"suite":r["suite"],"case":r["case"]} for r in rows if r["prior_exact_original"] and not r["native_exact_original"]]
    proof={"scope":"Previous standalone, nested, cross-stateful and linked-class original/default folder reports","native_sha256":digest(a.native),
           "prior_sha256":digest(a.prior),"rust_sha256":digest(a.rust),"count":len(rows),"unchanged":sum(r["unchanged_prior"] for r in rows),
           "prior_exact_original":sum(r["prior_exact_original"] for r in rows),"native_exact_original":sum(r["native_exact_original"] for r in rows),
           "changed":changes,"lost_prior_exact":lost,"rows":rows}
    a.out.write_text(json.dumps(proof,indent=2)+"\n");print({k:v for k,v in proof.items() if k!="rows"},flush=True)
    assert not changes and not lost,"Prior source report changed"
if __name__=="__main__":main()
