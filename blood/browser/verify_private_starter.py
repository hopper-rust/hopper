#!/usr/bin/env python3
"""Native WASM versus original web starter behavior including requested private ports."""
import argparse,hashlib,json,pathlib,subprocess,tempfile,zipfile,difflib
p=argparse.ArgumentParser();p.add_argument("wasm",type=pathlib.Path);p.add_argument("library_json",type=pathlib.Path);p.add_argument("library_dir",type=pathlib.Path);p.add_argument("oracle",type=pathlib.Path);p.add_argument("--out",type=pathlib.Path,required=True);p.add_argument("--full",action="store_true");a=p.parse_args()
here=pathlib.Path(__file__).resolve().parent
def files(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        return {n:z.read(n) for n in z.namelist()}
rows=[]
with tempfile.TemporaryDirectory(prefix="private-starter-") as td:
    d=pathlib.Path(td)
    for target in ("horizon","sunrise"):
      for case,license,private,assets,mode in [
                ("private_custom","LicenseRef-Custom",True,True,"private"),
                ("private_empty","LicenseRef-Custom",True,False,"private"),
                ("public_empty","MIT",False,False,"empty"),
                ("public_opt_in","MIT",True,True,"success"),
                ("public_comments","MIT",False,True,"success"),
                ("private_comments","LicenseRef-Custom",True,True,"private"),
                ("apache_no_notice","Apache-2.0",False,True,"open"),
                ("gpl_no_notice","GPL-3.0-only",False,True,"open"),
                ("custom_without_opt_in","LicenseRef-Custom",False,True,"refusal"),
                ("all_rights_reserved","LicenseRef-All-Rights-Reserved",True,True,"refusal")]:
        name=target+"-"+case;jar=d/(name+".jar")
        meta={"id":"demo","name":"Demo","version":"1.0","environment":"client","description":"Do not copy this private description","authors":["Fixture Author"]}
        with zipfile.ZipFile(jar,"w") as z:
            z.writestr("fabric.mod.json",json.dumps(meta))
            if assets:
                lang=json.dumps({"key.demo.go":"Do not copy this private string"})
                if case.endswith("_comments"): lang='\ufeff{\n// comment\n"key.demo.go": "Do not copy this private string\nagain" /* trailing */\n}'
                z.writestr("assets/demo/lang/en_us.json",lang)
                z.writestr("data/demo/recipe/test.json",json.dumps({"type":"minecraft:crafting_shapeless","ingredients":["minecraft:stone"],"result":{"id":"minecraft:stone"}}))
                if license.startswith("LicenseRef"):z.writestr("LICENSE","Custom license text: do not copy this private notice")
        raw=jar.read_bytes();capture={"slug":"demo","project":{"project_type":"mod","slug":"demo","title":"Demo","license":{"id":license},"loaders":["fabric"],"game_versions":["26.3"]},"versions":[{"id":"abc123","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[{"primary":True,"filename":jar.name,"url":"https://cdn.modrinth.com/data/x/"+jar.name,"size":len(raw),"hashes":{"sha512":hashlib.sha512(raw).hexdigest()}}]}],"target":target,"build":"","private":private}
        cap=d/(name+".json");cap.write_text(json.dumps(capture));native=d/(name+"-blood.zip");rust=d/(name+"-rust.zip")
        run=subprocess.run(["node",here/("verify_full_starter.mjs" if a.full else "verify_starter.mjs"),a.wasm.resolve(),a.library_json.resolve(),cap,jar,native,("refuse" if mode=="refusal" else "success") if a.full else mode],capture_output=True,text=True)
        ref=subprocess.run([a.oracle.resolve(),a.library_dir.resolve(),cap,jar,rust],capture_output=True,text=True)
        if mode=="refusal":
            assert run.returncode==0 and ref.returncode!=0 and not native.exists() and not rust.exists(),(name,run.stdout,run.stderr,ref.stdout,ref.stderr)
            rows.append({"case":name,"both_refused":True});continue
        if run.returncode!=0 or ref.returncode!=0:raise RuntimeError((name,run.stdout,run.stderr,ref.stdout,ref.stderr))
        nf,rf=files(native),files(rust);diff=[k for k in sorted(nf.keys()|rf.keys()) if nf.get(k)!=rf.get(k)]
        if diff:
          for k in diff:print("DIFF",k,"".join(difflib.unified_diff(rf.get(k,b"").decode(errors="replace").splitlines(True),nf.get(k,b"").decode(errors="replace").splitlines(True)))[:5000])
          raise AssertionError((name,diff))
        assert run.stdout.strip()==ref.stdout.strip()
        if mode=="private":
          assert not any("/assets/" in n or n.endswith("/LICENSE") or n.endswith(".class") for n in nf)
          assert all(b"Do not copy this private description" not in v and b"Do not copy this private string" not in v and b"do not copy this private notice" not in v for v in nf.values())
          assert b"[[jar]]" not in nf["demo/"+target+"-mod.toml"]
          assert b"Private port: for your own use only" in nf["demo/README.md"]
        rows.append({"case":name,"exact_entries_and_bytes":True,"entries":len(nf),"file_name":run.stdout.strip(),"private_no_copy":mode=="private"})
        print("PASS",name,len(nf))
result={"actual_wasm_vs_original_rust":True,"positive":sum("exact_entries_and_bytes" in r for r in rows),"negative":sum("both_refused" in r for r in rows),"cases":rows}
a.out.write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result,indent=2))
