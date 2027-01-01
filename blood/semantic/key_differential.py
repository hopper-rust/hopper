#!/usr/bin/env python3
"""Actual official-API compiled Java -> semantic graph -> pinned Rust differential."""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile
import zipfile

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--blood-bin",required=True)
p.add_argument("--rust-bin",required=True)
p.add_argument("--rustc",required=True)
p.add_argument("--upstream",required=True)
p.add_argument("--official",required=True,help="Effects QA official key fixture root")
p.add_argument("--cross-tick",required=True,help="Effects QA official cross-file fixture root")
p.add_argument("--output",required=True)
a=p.parse_args()
def sha(b):
    return hashlib.sha512(b).hexdigest()
def readb(p):
    return pathlib.Path(p).read_bytes()
def run_json(bin,value):
    return json.loads(subprocess.check_output([str(bin)],input=json.dumps(value).encode()))
def checked_fixture(base,version):
    d=pathlib.Path(base)/version
    m=json.loads((d/"manifest.json").read_text())
    assert m["real_compile_classpath"] and m["runtime_doubles_only"]
    assert m["game_compiled"]==version and m["class_major"]==69
    assert sha(readb(d/"original.jar"))==m["jar_sha512"]
    assert sha(readb(d/"source.zip"))==m["source_sha512"]
    files=[]
    with zipfile.ZipFile(d/"source.zip") as archive:
        for path,h in sorted(m["sources"].items()):
            raw=(d/path).read_bytes()
            assert sha(raw)==h
            names=[n for n in archive.namelist() if n.endswith("/"+path)]
            assert len(names)==1 and archive.read(names[0])==raw
            files.append({"path":path,"text":raw.decode()})
    with zipfile.ZipFile(d/"original.jar") as archive:
        for path,h in m["classes"].items():
            data=archive.read(path)
            assert sha(data)==h and int.from_bytes(data[6:8],"big")==69
    return files,m
def sem(files,version):
    return run_json(a.blood_bin,{"mode":"emit","source_game":version,"files":files})
keys=("hooks","statements","converted","kept","keys","key_defaults","key_ids")
source=pathlib.Path(a.upstream)/"core/src/generate.rs"
text=source.read_text()
start=text.index("fn sunrise_keys(")
end=text.index("\n}\n",start)+3
function=text[start:end]
# Compile the literal current upstream function directly; no reimplemented adapter.
rows=[]
with tempfile.TemporaryDirectory(prefix="hopper-sunrise-keys-oracle-") as tmp:
    d=pathlib.Path(tmp)
    (d/"oracle.rs").write_text(function+'\nuse std::io::{self,BufRead};\nfn main(){for line in io::stdin().lock().lines(){println!("{}",sunrise_keys(&line.unwrap()));}}\n')
    subprocess.run([a.rustc,str(d/"oracle.rs"),"-o",str(d/"oracle")],check=True)
    def sunrise(lines):
        return subprocess.check_output([str(d/"oracle")],input=("\n".join(lines)+"\n").encode()).decode().splitlines()
    for name in ("key","key-multi","cross-tick"):
        for version in ("26.3","26.4.1"):
            base=pathlib.Path(a.cross_tick if name=="cross-tick" else a.official)/name
            files,m=checked_fixture(base,version)
            graph=sem(files,version)
            original=run_json(a.rust_bin,files)
            assert all(graph[k]==original[k] for k in keys),(name,version,graph,original)
            assert graph["emitted"]==1 and graph["recognized"]==1 and graph["gaps"]==[] and not graph["complete"]
            cb=graph["callback_bindings"]
            assert len(cb)==1 and cb[0]["installer_owner"]=="demo.Main" and cb[0]["installer_name"]=="onInitializeClient" and cb[0]["roles"]==["client"] and cb[0]["hook"]=="client_tick_post"
            if name!="cross-tick":
                assert len(graph["key_bindings"])==1 and cb[0]["callback_method"] is None
                key=graph["key_bindings"][0]
                assert key["sdl_scancode"]==18 and key["owner"]=="demo.Main" and key["field_name"]=="OPEN"
                expected={h:[{"file":b["file"],"lines":sunrise(b["lines"])} for b in blocks] for h,blocks in original["hooks"].items()}
                assert graph["sunrise"]==expected,(graph,expected)
                assert "key:key.autoport_fixture.open:18" in m["trace"]
            else:
                assert not graph["key_bindings"] and graph["sunrise"]==original["sunrise"]=={}
                hook=graph["hooks"]["client_tick_post"][0]
                assert hook["file"].endswith("demo/util/Helper.java") and graph["converted"]==3
                assert cb[0]["callback_owner"]=="demo.util.Helper" and cb[0]["callback_name"]=="tick" and cb[0]["callback_method"] is not None and cb[0]["callback_file"]==hook["file"]
            rows.append({"name":name,"source_game":version,"manifest":m,"files":files,"graph":graph,"original":{k:original[k] for k in (*keys,"sunrise")}})
report={"exact_official_cases":len(rows),"scancode_verification":"actual JDK25 fixture traces and graph symbolic modern constants; SDL O=18","target_adaptation_source_sha512":sha(function.encode()),"blood_bin_sha512":sha(readb(a.blood_bin)),"rust_oracle_sha512":sha(readb(a.rust_bin)),"rows":rows}
pathlib.Path(a.output).write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({"exact_official_cases":len(rows)}))
