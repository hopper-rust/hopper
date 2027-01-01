#!/usr/bin/env python3
"""Exact prior stateful, multifile and config persistence source replays."""
import argparse,concurrent.futures,json
from pathlib import Path
from stateful_class_hook_differential import report,digest
from multifile_stateful_hook_regression import cases as stateful_cases
from multifile_stateful_hook_differential import cases as multifile_cases
from config_persistence_replay import CASES as previous_configs
from config_alias_hook_differential import core,PROJ
def cases():
    yield from stateful_cases()
    for name,sources,_ in multifile_cases():yield "multifile",name,[{"path":k,"text":v} for k,v in sources.items()]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("native","backend","prior","prior-backend","rust","oracle","out"):p.add_argument("--"+key,required=True,type=Path)
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2]);a=p.parse_args()
    def one(case):
        suite,name,fs=case
        new=report(a.native,a.root,fs);old=report(a.prior,a.root,fs);ref=report(a.rust,a.root,fs)
        return {"suite":suite,"case":name,"unchanged_prior":new==old,"prior_exact_original":old==ref,"native_exact_original":new==ref}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: rows=list(pool.map(one,cases()))
    cfg=[]
    for name,(sources,pos) in previous_configs.items():
        fs=[{"path":k,"text":v} for k,v in sorted(sources.items())]
        new=report(a.native,a.root,fs);old=report(a.prior,a.root,fs)
        nc=core(a.backend,a.root,fs);oc=core(a.prior_backend,a.root,fs);r=core(a.oracle,a.root,fs,True)
        cfg.append({"case":name,"positive":pos,"unchanged_prior":new==old and nc==oc,"exact_original_core_projection":all(nc[k]==r[k] for k in PROJ)})
    changes=[(r["suite"],r["case"]) for r in rows if not r["unchanged_prior"]]
    lost=[(r["suite"],r["case"]) for r in rows if r["prior_exact_original"] and not r["native_exact_original"]]
    proof={"native_sha256":digest(a.native),"backend_sha256":digest(a.backend),"prior_sha256":digest(a.prior),
           "prior_stateful_count":len(rows),"prior_stateful_unchanged":sum(x["unchanged_prior"] for x in rows),
           "prior_exact_original":sum(x["prior_exact_original"] for x in rows),"native_exact_original":sum(x["native_exact_original"] for x in rows),
           "changed":changes,"lost_prior_exact":lost,"rows":rows,"previous_config_persistence":cfg}
    a.out.write_text(json.dumps(proof,indent=2)+"\n")
    print({k:v for k,v in proof.items() if k not in ("rows","previous_config_persistence")})
    print("config_persistence",len(cfg),sum(r["unchanged_prior"] for r in cfg))
    assert not changes and not lost
    assert all(r["unchanged_prior"] and (not r["positive"] or r["exact_original_core_projection"]) for r in cfg)
if __name__=="__main__":main()
