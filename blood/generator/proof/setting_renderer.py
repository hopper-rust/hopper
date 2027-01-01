#!/usr/bin/env python3
"""Compare whole projects from Blood to the original Rust settings renderer."""
import argparse
import hashlib
import os
import json
import pathlib
import subprocess
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
PINS = [
    ("horizon", "c666da0"),
    ("horizon", "b7fad5b"),
    ("sunrise", "814d486"),
]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def jar(path, side, lang):
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        meta = {"schemaVersion": 1, "id": "settings_demo", "version": "1.0.0",
                "name": "Settings demo", "environment": side, "license": "MIT"}
        files = {"fabric.mod.json": json.dumps(meta).encode(), "LICENSE": (ROOT / "LICENSE").read_bytes()}
        if lang:
            # Insertion intentionally reversed; original serde_json orders keys.
            named = {"z.alpha": "Last", "actual.key": "Exact", "a.alpha": "First"}
            files["assets/settings_demo/lang/en_us.json"] = json.dumps(named).encode()
        for name, data in files.items():
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, data)

def invoke(args):
    p = subprocess.run([str(a) for a in args], capture_output=True, text=True, timeout=90)
    if p.returncode:
        raise RuntimeError(f"{args[0]} exited {p.returncode}: {p.stderr}")
    return p

def diff_counts(want, got):
    different = [p for p in sorted(want.keys() | got.keys()) if want.get(p) != got.get(p)]
    samples = []
    for p in different:
        if p == "src/lib.rs":
            a=want[p].decode().splitlines()
            b=got[p].decode().splitlines()
            # Focus on independently rendered registration text.
            a=[l for l in a if "r.register_setting" in l]
            b=[l for l in b if "r.register_setting" in l]
            samples=[{"index":i,"rust":x,"blood":y} for i,(x,y) in enumerate(zip(a,b)) if x!=y]
            return different,len(samples)+abs(len(a)-len(b)),samples[:5]
    return different,0,samples

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("generator", type=pathlib.Path)
    p.add_argument("oracle", type=pathlib.Path)
    p.add_argument("out", type=pathlib.Path)
    p.add_argument("--root", type=pathlib.Path, default=ROOT)
    a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    rows=[]
    for target,pin in PINS:
        for side,lang in [("client",True),("client",False),("server",True)]:
            case=a.out / f"{target}-{pin}-{side}-{'named' if lang else 'fallback'}"
            case.mkdir()
            original=case/"original.jar"
            jar(original,side,lang)
            oracle=case/"oracle"
            invoke([a.oracle.resolve(),a.root,target,pin,original,oracle])
            dest=case/"actual.zip"
            invoke([a.generator.resolve(),"upstream-project",a.root/"library",
                    a.root/"core/data",oracle/"request.json",original,dest])
            want={str(f.relative_to(oracle/"project")):f.read_bytes() for f in (oracle/"project").rglob("*") if f.is_file()}
            with zipfile.ZipFile(dest) as z:
                assert not z.testzip()
                got={n.split("/",1)[1]:z.read(n) for n in z.namelist()}
                assert len(got)==len(z.namelist())
            diffs,nregs,samples=diff_counts(want,got)
            registrations=want["src/lib.rs"].count(b"r.register_setting")
            lengths=json.loads((oracle/"count.json").read_text())
            assert registrations==(0 if side=="server" else lengths["settings"])
            rows.append({"target":target,"pin":pin,"side":side,"named":lang,
                         "registrations":registrations, "float_values":lengths["float_values"] if side=="client" else 0,
                         "project_members":len(want),"exact_members":sum(want[f]==got.get(f) for f in want),
                         "exact":not diffs,"different_paths":diffs,"registration_mismatches":nregs,
                         "mismatch_examples":samples,"rust_lib_sha256":sha(want["src/lib.rs"]),
                         "blood_lib_sha256":sha(got["src/lib.rs"])})
            print(case.name, len(diffs), nregs,flush=True)
    result={"rows":rows,"projects":len(rows),"exact_projects":sum(r["exact"] for r in rows),
            "members":sum(r["project_members"] for r in rows),"exact_members":sum(r["exact_members"] for r in rows),
            "registrations":sum(r["registrations"] for r in rows),"registration_mismatches":sum(r["registration_mismatches"] for r in rows),
            "float_values":sum(r["float_values"] for r in rows),
            "upstream_generate_rs_sha256":sha((a.root/"core/src/generate.rs").read_bytes())}
    # The valid-project matcher is not a general-input certificate. Explicitly
    # exercise malformed typed projections through the actual generator CLI.
    guard=a.out/"horizon-c666da0-client-named"
    request=guard/"oracle/request.json"
    refusal_rows=[]
    env=os.environ.copy()
    env.update(PATH="/no-external-tools-for-settings-regression",HOPPER_RUST_BIN="/nonexistent-rust-hopper")
    for name,invalid in [("null-bound",None),("quoted-NaN","NaN"),("overflow-bound","__OVERFLOW_NUMBER__"),("unknown-setting-kind",False)]:
        data=json.loads(request.read_text())
        setting=data["converted"]["settings"][5]
        if name=="unknown-setting-kind":
            setting["kind"]={"Unknown":True}
        else:
            setting["kind"]["Range"]["min"]=invalid
        payload=json.dumps(data).replace('"__OVERFLOW_NUMBER__"',"1e999")
        path=a.out/f"{name}.json"
        path.write_text(payload)
        dest=a.out/f"{name}.zip"
        args=[a.generator.resolve(),"upstream-project",a.root/"library",a.root/"core/data",path,guard/"original.jar",dest]
        run=subprocess.run([str(v) for v in args],env=env,capture_output=True,text=True,timeout=90)
        refusal_rows.append({"case":name,"returncode":run.returncode,
                             "no_output":not dest.exists(),"refused":run.returncode!=0 and not dest.exists()})
    result["invalid_projection_refusals"]=refusal_rows
    (a.out/"results.json").write_text(json.dumps(result,indent=2)+"\n")
    print({k:v for k,v in result.items() if k!="rows"})
    return 0 if all(r["exact"] for r in rows) and all(r["refused"] for r in refusal_rows) else 1

if __name__=="__main__":
    raise SystemExit(main())
