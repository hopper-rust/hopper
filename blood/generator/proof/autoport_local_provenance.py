#!/usr/bin/env python3
"""Act on actual trusted-local and authentic native remote proof exports.

Only the offline candidate NOTICE-Port.txt is changed, not certificate/Rust/
original MIT bytes. Reported capture hash is checked against independent
fixture capture bytes by this proof; production source generator intentionally
does not have the capture. The production local wrapper independently
validates that digest before stock compilation.
"""
import argparse, hashlib, json, pathlib, subprocess, tempfile
from autoport_certified import read_zip, write_zip, sha, rewrite_json

def main():
    p=argparse.ArgumentParser()
    p.add_argument("generator",type=pathlib.Path)
    p.add_argument("guard_qa",type=pathlib.Path)
    p.add_argument("modern_qa",type=pathlib.Path)
    p.add_argument("local_proof",type=pathlib.Path)
    p.add_argument("out",type=pathlib.Path)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    rows=[]; refused=[]
    for target,game,ext in [("horizon","26.4.1",".hmod"),("sunrise","26.3",".smod")]:
        for fixture in ("guard","key","key-multi","cross-tick"):
            if fixture=="guard":
                folder=a.guard_qa/"fixtures-final"/"guard";remote=a.guard_qa/"analyses-final"/f"guard-{game}.zip"
            elif fixture=="cross-tick":
                folder=a.modern_qa/"fixtures-cross-tick"/fixture/game;remote=a.modern_qa/"analyses-cross"/f"{fixture}-{game}.zip"
            else:
                folder=a.modern_qa/"fixtures-official"/fixture/game;remote=a.modern_qa/"analyses-official"/f"{fixture}-{game}.zip"
            name=f"{fixture}-{target}";jar=folder/"original.jar";source=folder/"source.zip"
            mf=json.loads((folder/"manifest.json").read_text())
            slug=mf.get("modrinth_slug") or "autoport-guard";repo=mf["source_url"]
            capture=a.local_proof/"captures"/f"{name}.json"
            digest=sha(capture)
            local=a.local_proof/"exports"/f"{name}.zip"
            historical=a.local_proof/"ports"/f"{name}{ext}"
            def run(analysis,base):
                return subprocess.run([str(a.generator.resolve()),"autoport-source",target,str(analysis),str(jar),sha(jar),"https://modrinth.com/mod/"+slug,str(source),sha(source),repo,str(base)],capture_output=True,text=True,timeout=120)
            remote_base=a.out/f"{name}-remote";local_base=a.out/f"{name}-local"
            rp=run(remote,remote_base);lp=run(local,local_base)
            assert rp.returncode==lp.returncode==0,(name,rp.stderr,lp.stderr)
            rem=remote_base.with_suffix(ext);loc=local_base.with_suffix(ext)
            assert historical.read_bytes()==rem.read_bytes(),name
            old=read_zip(rem);new=read_zip(loc)
            assert old.keys()==new.keys() and len(new)==9
            assert all(new[k]==old[k] for k in old if k!="NOTICE-Port.txt")
            suffix=(f"\nAnalysis origin: caller-supplied offline captured metadata. Reported capture SHA-512: {digest}. "
                "The trusted-local exporter/wrapper verifies capture bytes against the caller-supplied digest; "
                "this source generator independently verifies the original JAR and source ZIP but does not receive or rehash the capture. "
                "No live remote registry/repository lookup or independent publication verification was performed. Source ref and license are reported by the trusted capture.\n").encode()
            assert new["NOTICE-Port.txt"]==old["NOTICE-Port.txt"]+suffix
            rows.append({"case":name,"reported_capture_sha512":digest,"remote_candidate_sha256":hashlib.sha256(rem.read_bytes()).hexdigest(),"remote_byte_identical":True,"local_candidate_sha256":hashlib.sha256(loc.read_bytes()).hexdigest(),"only_notice_changed":True,"local_no_live_claim":True})
            if fixture!="guard":continue
            with tempfile.TemporaryDirectory(prefix="local-proof-negative-") as tmp:
                d=pathlib.Path(tmp)
                entries=read_zip(local)
                def negative(label,mut):
                    files=dict(entries); idx=json.loads(files["index.json"]);report=json.loads(files["report.json"])
                    mut(idx,report)
                    files["index.json"]=rewrite_json(idx);files["report.json"]=rewrite_json(report)
                    ex=d/(label+".zip");write_zip(ex,files)
                    q=run(ex,d/label)
                    assert q.returncode!=0 and not any((d/(label+suffix)).exists() for suffix in (".hmod",".smod",".starter.zip")),(label,q.stdout,q.stderr)
                    refused.append({"target":target,"test":label,"diagnostic":q.stderr.strip(),"no_output":True})
                negative("source-digest-note-mismatch",lambda idx,r:idx.__setitem__("note",idx["note"].replace(sha(source),"0"*128)))
                negative("capture-digest-malformed",lambda idx,r:idx.__setitem__("note",idx["note"].replace(digest,"g"*128)))
                negative("capture-note-omitted",lambda idx,r:idx.__setitem__("note","Claimed no provenance"))
                negative("basis-mismatch",lambda idx,r:r["evidence"].__setitem__("basis","native_full_file_static_check"))
                negative("mode-mismatch",lambda idx,r:r["evidence"].__setitem__("download_mode","whole_verified"))
                negative("range-inconsistent",lambda idx,r:r["evidence"].__setitem__("successful_range_requests",1))
                negative("report-claim-altered",lambda idx,r:r["evidence"].__setitem__("note","Verified live publication"))
    result={"scope":"actual local and actual remote controlled fixture exports; native complete generator, no stock compile/gameplay claim", "positive":rows,"negative":refused,"summary":{"local":len(rows),"remote_byte_identical":len(rows),"refused":len(refused)}}
    (a.out/"local-provenance-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result["summary"]))

if __name__=="__main__":main()
