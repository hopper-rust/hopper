#!/usr/bin/env python3
"""Actual WASM starter vs original Rust web generate::generate file-content comparison."""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile,zipfile
P=pathlib.Path
p=argparse.ArgumentParser()
p.add_argument("wasm",type=P);p.add_argument("library_json",type=P)
p.add_argument("library_dir",type=P);p.add_argument("rust_oracle",type=P)
p.add_argument("--out",type=P);a=p.parse_args()
here=P(__file__).resolve().parent
MIT_NOTICE='MIT License\n\nCopyright (c) 2026 Example Fixture Author\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\nof this software and associated documentation files (the "Software"), to deal\nin the Software without restriction, including without limitation the rights\nto use, copy, modify, merge, publish, distribute, sublicense, and/or sell\ncopies of the Software, and to permit persons to whom the Software is\nfurnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all\ncopies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR\nIMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,\nFITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE\nAUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER\nLIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,\nOUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE\nSOFTWARE.\n'
def jar(path,meta,lang,lic=False,code=False):
    with zipfile.ZipFile(path,"w",compression=zipfile.ZIP_STORED) as z:
        z.writestr("fabric.mod.json",json.dumps(meta))
        z.writestr(f"assets/{meta['id']}/lang/en_us.json",json.dumps(lang))
        z.writestr(f"data/{meta['id']}/recipe/test.json",json.dumps({"type":"minecraft:crafting_shapeless","ingredients":["minecraft:stone"],"result":{"id":"minecraft:stone"}}))
        if lic:z.writestr("LICENSE.txt",MIT_NOTICE if lic is True else "Permission is hereby granted, free of charge. Incomplete license text.")
        if code:z.writestr("demo/Main.class",b"not a valid class")
def capture(path,meta,target,build="",license="MIT"):
    data=path.read_bytes()
    return {"slug":"small","project":{"project_type":"mod","slug":"small","title":"Small Project","icon_url":None,"license":{"id":license},"source_url":"https://github.com/example/small","loaders":["fabric"],"game_versions":["26.3"]},
            "versions":[{"id":"smallv1","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[{"primary":True,"filename":path.name,"url":"https://cdn.modrinth.com/data/small.jar","size":len(data),"hashes":{"sha512":hashlib.sha512(data).hexdigest()}}]}],
            "target":target,"build":build}
def files(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        return {name:z.read(name) for name in z.namelist()}
results=[]
with tempfile.TemporaryDirectory(prefix="hopper-browser-starter-") as td:
    d=P(td)
    cases=[
      ("horizon_no_license",{"id":"small","name":"Small Mod","version":"1","license":"MIT"},"horizon","",False),
      ("horizon_explicit_pin",{"id":"small-demo","name":"Small Mod","version":"1.2","license":"MIT","description":"A test recipe","authors":["Example Author"],"environment":"client"},"horizon","b7fad5b",True),
      ("sunrise_license",{"id":"small","name":"Small Mod","version":"1","license":"MIT","description":"Test data","environment":"server"},"sunrise","",True),
    ]
    key_lang={"key.small.open":"Open","key.other.open":"Other open","key.small.open_2":"Reserved","key.categories.small":"Category","key.category.small":"Another category","key.small.main.edit":"Nested","key.small.main_edit":"Collision"}
    for t in ("horizon","sunrise"):
        cases.append((t+"_keys",{"id":"small","name":"Small Mod","version":"1","license":"MIT","environment":"client"},t,"",False))
    for tag,meta,target,build,lic in cases:
        j=d/(tag+".jar");jar(j,meta,key_lang if tag.endswith("_keys") else {"item.small.example":"Example"},lic)
        v=capture(j,meta,target,build);cap=d/(tag+".json");cap.write_text(json.dumps(v))
        native=d/(tag+"-blood.zip");rust=d/(tag+"-rust.zip")
        node=subprocess.check_output(["node",here/"verify_starter.mjs",a.wasm.resolve(),a.library_json.resolve(),cap,j,native],text=True).strip()
        original=subprocess.check_output([a.rust_oracle.resolve(),a.library_dir.resolve(),cap,j,rust],text=True).strip()
        n,r=files(native),files(rust);diff=[path for path in sorted(n.keys()|r.keys()) if n.get(path)!=r.get(path)]
        if tag.endswith("_keys"):
            code=n["small/src/lib.rs"]
            assert b"KeyRegistration::new(\"open_3\", \"key.keyboard.unknown\")" in code
            assert b"key.categories.small" not in code
            assert b"TODO: pick a default key" in code
            assert (b"host.consume_click(ID" if target=="horizon" else b"host.mod_key_mapping(ID") in code
        if diff:
            import difflib
            for path in diff:
                print("DIFFERENCE",path)
                print("".join(difflib.unified_diff(r.get(path,b"").decode(errors="replace").splitlines(True),n.get(path,b"").decode(errors="replace").splitlines(True),fromfile="Rust",tofile="Blood"))[:4000])
        results.append({"case":tag,"matched_name":node==original,"same_extracted_files":not diff,"differences":diff,"files":len(n),"native_zip_bytes":native.stat().st_size,"rust_zip_bytes":rust.stat().st_size})
        print("PASS" if node==original and not diff else "FAIL",tag,len(n),"files",flush=True)
    meta={"id":"small","name":"Small Mod","version":"1","license":"MIT"}
    for tag,lang,code,lic in (("invalid_key",{"key.small.":"Empty ID"},False,"MIT"),("code",{},True,"MIT"),("closed",{},False,"All-Rights-Reserved"),("wrong_digest",{},False,"MIT"),("invalid_notice",{},False,"MIT"),("server_keys",{"key.small.open":"Open"},False,"MIT")):
        j=d/f"{tag}.jar";chosen_meta={**meta,"environment":"server"} if tag=="server_keys" else meta;jar(j,chosen_meta,lang,"invalid" if tag=="invalid_notice" else False,code)
        v=capture(j,chosen_meta,"horizon","",lic)
        if tag=="wrong_digest":v["versions"][0]["files"][0]["hashes"]["sha512"]="0"*128
        cap=d/f"{tag}.json";cap.write_text(json.dumps(v))
        subprocess.run(["node",here/"verify_starter.mjs",a.wasm.resolve(),a.library_json.resolve(),cap,j,d/"refused.zip","refusal"],check=True)
        assert not (d/"refused.zip").exists()
        results.append({"case":tag,"refused":True})
passed=all(x.get("refused") or x["matched_name"] and x["same_extracted_files"] for x in results)
report={"passed":passed,"external_network_requests":0,"semantic_zip_comparison":"exact archive entry names and extracted bytes, compression container bytes may differ","cases":results}
if a.out:a.out.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
if not passed:raise SystemExit(1)
