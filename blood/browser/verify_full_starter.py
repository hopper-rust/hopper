#!/usr/bin/env python3
"""Actual pure Blood WASM generic original starter vs original Rust web flow."""
import argparse,hashlib,json,pathlib,subprocess,tempfile,zipfile,difflib
p=argparse.ArgumentParser()
for name in ("wasm","library_json","library_dir","oracle","fixtures","out"):p.add_argument("--"+name.replace("_","-"),type=pathlib.Path,required=True)
a=p.parse_args();here=pathlib.Path(__file__).resolve().parent
def files(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None;return {n:z.read(n) for n in z.namelist()}
mf=json.loads((a.fixtures/"manifest.json").read_text())
rows=[]
with tempfile.TemporaryDirectory(prefix="full-browser-") as td:
    d=pathlib.Path(td)
    for build in mf["builds"]:
      for fixture in mf["fixtures"]:
        id=fixture["id"];jar=a.fixtures/"fixtures"/(id+".jar");raw=jar.read_bytes();loader="neoforge" if id=="neoforge" else "fabric"
        game=build["game"];target=build["target"];name=build["folder"]+"-"+id
        q={"slug":id,"project":{"project_type":"mod","slug":id,"title":"Original "+id,"license":{"id":"MIT"},"loaders":[loader],"game_versions":[game]},"versions":[{"id":"fixture123","version_number":"1.0","loaders":[loader],"game_versions":[game],"files":[{"primary":True,"filename":jar.name,"url":"https://cdn.modrinth.com/data/x/"+jar.name,"size":len(raw),"hashes":{"sha512":hashlib.sha512(raw).hexdigest()}}]}],"target":target,"build":build["commit"],"private":False}
        capture=d/(name+".json");capture.write_text(json.dumps(q));wasm=d/(name+"-blood.zip");rust=d/(name+"-rust.zip")
        b=subprocess.run(["node",here/"verify_full_starter.mjs",a.wasm.resolve(),a.library_json.resolve(),capture,jar,wasm],capture_output=True,text=True,timeout=120)
        r=subprocess.run([a.oracle.resolve(),a.library_dir.resolve(),capture,jar,rust],capture_output=True,text=True,timeout=120)
        if b.returncode or r.returncode:raise RuntimeError((name,b.stdout,b.stderr,r.stdout,r.stderr))
        bf,rf=files(wasm),files(rust);diff=[n for n in sorted(bf.keys()|rf.keys()) if bf.get(n)!=rf.get(n)]
        if diff:
          for n in diff[:4]:print("DIFF",n,"".join(difflib.unified_diff(rf.get(n,b"").decode(errors="replace").splitlines(True),bf.get(n,b"").decode(errors="replace").splitlines(True)))[:2000])
          raise AssertionError((name,diff))
        assert b.stdout.strip()==r.stdout.strip(),(name,b.stdout,r.stdout)
        rows.append({"case":name,"member_count":len(bf),"exact":True,"jar_sha512":hashlib.sha512(raw).hexdigest(),"native_sha256":hashlib.sha256(wasm.read_bytes()).hexdigest()})
        print("PASS",name,len(bf),flush=True)
result={"scope":"actual generic pure browser WASM vs unchanged original web generator; synthetic authored test JARs, no converted source or game execution",
"positive":len(rows),"exact_members":sum(r["member_count"] for r in rows),"rows":rows}
a.out.write_text(json.dumps(result,indent=2)+"\n");print({k:v for k,v in result.items() if k!="rows"})
