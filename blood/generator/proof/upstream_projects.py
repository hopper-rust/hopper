#!/usr/bin/env python3
"""Differential oracle for original Rust generate::generate output member bytes.
Supply the original example oracle (not Blood-produced expected bytes).
"""
import argparse, difflib, hashlib, json, pathlib, subprocess, tempfile, zipfile

def digest(data): return hashlib.sha256(data).hexdigest()
def main():
    p=argparse.ArgumentParser()
    p.add_argument("binary",type=pathlib.Path)
    p.add_argument("original",type=pathlib.Path)
    p.add_argument("oracle",type=pathlib.Path)
    p.add_argument("output",type=pathlib.Path)
    p.add_argument("--java",action="store_true",help="Also compare actual Blood converter, independently of generator-isolation projection")
    p.add_argument("--select",default="")
    args=p.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows=[]; count=0; exact=0
    model=json.loads((args.oracle/"manifest.json").read_text())
    for b in model["builds"]:
        for fixture in model["fixtures"]:
            slug=fixture["id"]; label=f"{b['folder']}-{slug}"
            if args.select and args.select not in label: continue
            request=args.oracle/"requests"/f"{label}.json"
            expected=args.oracle/"projects"/b["folder"]/slug
            if not expected.exists(): raise RuntimeError(expected)
            want={str(i.relative_to(expected)):i.read_bytes() for i in expected.rglob("*") if i.is_file()}
            jar=args.oracle/"fixtures"/f"{slug}.jar"
            modes=["projection"]
            if args.java and fixture["java"]:modes+=["native-converter"]
            for mode in modes:
                with tempfile.TemporaryDirectory() as td:
                    temp=pathlib.Path(td)
                    spec=request
                    if mode!="projection":
                        req=json.loads(request.read_text()); req["converted"]=None
                        req["java_files"]=[{"path":"src/client/java/demo/Main.java","text":(args.oracle/"fixtures"/"converted.java").read_text()}]
                        spec=temp/"request.json"; spec.write_text(json.dumps(req))
                    dest=temp/"output.zip"
                    cmd=[str(args.binary.resolve()),"upstream-project",str(args.original/"library"),str(args.original/"core/data"),str(spec),str(jar),str(dest)]
                    run=subprocess.run(cmd,capture_output=True,text=True)
                    row={"build":b["commit"],"target":b["target"],"fixture":slug,"mode":mode,"returncode":run.returncode,
                         "stdout":run.stdout,"stderr":run.stderr,"members_expected":len(want),"jar_sha256":digest(jar.read_bytes()),"request_sha256":digest(spec.read_bytes())}
                    if run.returncode:
                        row["exact"]=False
                        rows.append(row);print(label,mode,"REFUSED",run.stderr[:300],flush=True);continue
                    with zipfile.ZipFile(dest) as z:
                        assert not z.testzip()
                        got={name.split("/",1)[1]:z.read(name) for name in z.namelist()}
                        assert len(got)==len(z.namelist())
                    differences=[]; count+=len(want)
                    for name in sorted(want.keys()|got.keys()):
                        a=want.get(name); v=got.get(name)
                        if a==v:exact+=1;continue
                        diff={"path":name,"expected_sha256":digest(a) if a is not None else None,"actual_sha256":digest(v) if v is not None else None}
                        if a is not None and v is not None:
                            try:diff["unified"]="".join(difflib.unified_diff(a.decode().splitlines(keepends=True),v.decode().splitlines(keepends=True),fromfile="Rust",tofile="Blood"))
                            except UnicodeDecodeError:pass
                        differences.append(diff)
                    row.update({"exact":not differences,"members_actual":len(got),"differences":differences,"zip_sha256":digest(dest.read_bytes())})
                    rows.append(row)
                    print(label,mode,"PASS" if not differences else f"DIFFER {len(differences)}",flush=True)
                    if differences:
                        for d in differences[:5]: print(" ",d["path"],flush=True)
                    (args.output/f"{label}-{mode}.zip").write_bytes(dest.read_bytes())
    result={"rows":rows,"projects":len(rows),"exact_projects":sum(r["exact"] for r in rows),"exact_members":exact,"compared_members":count}
    (args.output/"results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="rows"}))
    return 0 if all(r["exact"] for r in rows if r["mode"]=="projection") else 1
if __name__=="__main__": raise SystemExit(main())
