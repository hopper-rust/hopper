#!/usr/bin/env python3
"""Re-emit previously certified stock source candidates using a new Blood binary.

This doesn't repeat stock compilation; each existing certified package's original
source member bytes are checked against the newly emitted native source package.
"""
import argparse, hashlib, json, os, pathlib, subprocess, zipfile

def digest(p, name):
    return hashlib.new(name, p.read_bytes()).hexdigest()

def members(p):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        return {n:z.read(n) for n in z.namelist()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("generator",type=pathlib.Path)
    p.add_argument("prior_candidates",type=pathlib.Path,help="Prior current-proof folder from qa/package-current/verify_candidates.py")
    p.add_argument("horizon_verified",type=pathlib.Path)
    p.add_argument("sunrise_verified",type=pathlib.Path)
    p.add_argument("out",type=pathlib.Path)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    env=os.environ.copy()
    env.update(PATH="/no-external-tools-for-stock-regression",HOPPER_RUST_BIN="/nonexistent-rust-hopper")
    old=a.prior_candidates
    guard=old/"java/guard"
    jar,source=guard/"original.jar",guard/"source.zip"
    results=[]
    for target,suffix,verified in [("horizon","hmod",a.horizon_verified),("sunrise","smod",a.sunrise_verified)]:
        record=old/target
        capture=json.loads((record/"capture.json").read_text())
        base=a.out/target
        args=[a.generator.resolve(),"autoport-source",target,record/"analysis.zip",jar,
              digest(jar,"sha512"),capture["modrinth_url"],source,digest(source,"sha512"),
              capture["source"]["repo"],base]
        run=subprocess.run([str(v) for v in args],env=env,capture_output=True,text=True,timeout=90)
        assert run.returncode==0,run.stderr
        candidate=base.with_suffix("."+suffix)
        previous=record/("candidate."+suffix)
        current=members(candidate); official=members(verified)
        extra={"uses.json"} | ({"Cargo.lock"} if target=="horizon" else set())
        assert candidate.read_bytes()==previous.read_bytes()
        assert set(official)==set(current)|extra
        assert all(official[n]==v for n,v in current.items())
        results.append({"target":target,"candidate_sha256":digest(candidate,"sha256"),
                        "prior_candidate_sha256":digest(previous,"sha256"),
                        "previous_stock_verified_sha256":digest(verified,"sha256"),
                        "all_nine_source_members_exact":len(current)==9,
                        "whole_candidate_archive_exact":True,"previous_metadata_members":sorted(extra),
                        "new_stock_build_performed":False})
    (a.out/"results.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results,indent=2))
if __name__=="__main__":
    main()
