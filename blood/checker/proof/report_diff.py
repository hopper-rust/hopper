#!/usr/bin/env python3
"""Compare complete JSON values; do not drop optional fields or normalize schemas."""
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[3]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--blood",required=True,type=Path)
p.add_argument("--rust",required=True,type=Path)
p.add_argument("--out",type=Path)
p.add_argument("--library",type=Path,help="Use all mappings from this real upstream library (slower)")
args=p.parse_args()
blood,rust=args.blood.resolve(),args.rust.resolve()
results=[]
def run(binary,argv):
    proc=subprocess.run([str(binary),*map(str,argv)],capture_output=True,text=True,timeout=180)
    if proc.returncode not in (0,1):
        raise AssertionError((proc.args,proc.returncode,proc.stderr))
    return proc.returncode, json.loads(proc.stdout) if not proc.returncode else proc.stderr.strip()
def note(name, left, right):
    if left!=right:
        raise AssertionError(f"{name}:\nRust: {left}\nBlood: {right}")
    results.append(name)
with tempfile.TemporaryDirectory() as temp:
    tmp=Path(temp)
    # Reuse the suite without writing fixtures into the project checkout.
    source=tmp/"fixtures.py"
    shutil.copy2(root/"blood/qa/fixtures.py",source)
    gen=runpy.run_path(str(source))
    cases=gen["fixtures"]
    mod,jar,meta,good=map(gen.get,["mod","jar","meta","good"])
    def add(name,blob,**opts):
        f=tmp/"fixtures"/f"{name}.jar"; f.write_bytes(blob)
        cases[name]={"path":f.name,"spdx":"MIT","private":False,**opts}
    read_part=mod([good],id="demo_dummy-core")
    other=mod([],id="other")
    def declared(parts, own=True, **extra):
        return mod(([good] if own else [])+[(f"META-INF/jars/{name}",data) for name,data in parts],
                   id="demo_dummy",name="Demo Mod",jars=[{"file":f"META-INF/jars/{name}"} for name,data in parts],**extra)
    add("bundle_name_like_mod",declared([("DemoMod-1.0-mod.jar",other),("battery.jar",other)]))
    add("bundle_part_suppresses_guess",declared([("demo-dummy-core.jar",read_part),("DemoMod-legacy.jar",other)]))
    add("bundle_without_own_code",declared([("DemoMod-1.0-mod.jar",other)],False))
    add("bundle_unread_does_not_invent_dependencies",declared([("totally_unknown.jar",other)]))
    add("control_character_dependency",mod([good],depends={"addon\ncontinued":"*"}))
    add("private_only_one_game_owns_files",mod([("data/demo/loot_modifiers/x.json","{}")]),spdx="LicenseRef-Demo",private=True)
    if args.library:
        lib=args.library.resolve()
    else:
        # A real mapping, not an invented model of Minecraft or its SDK.
        lib=tmp/"library"; (lib/"types").mkdir(parents=True)
        shutil.copy2(root/"library/types/minecraft-get-instance.toml",lib/"types")
    diag=[]
    gated=[]
    for key,spec in cases.items():
        path=tmp/"fixtures"/spec["path"]
        base=[path,spec["spdx"]]; priv=["--private"] if spec["private"] else []
        for mode in ([],["--target","horizon"],["--target","sunrise"]):
            r=run(rust,[lib,*base,*priv,*mode])
            b=run(blood,[lib,"--jar-report",*base,*priv,*mode])
            name=f"{key}:{mode[-1] if mode else 'both'}"
            if key in {'license_conflict_metadata','license_conflict_file'}:
                assert r[0]==b[0]==0 and r[1]['scan'] is not None
                assert b[1]['scan'] is None and b[1]['verdict']=='cant_port' and 'sunrise' not in b[1]
                gated.append(name)
            elif r[0] and b[0] and r[1]!=b[1]:
                # Only historical, documented diagnostic differences are expected.
                assert key in {'bad_fabric_json','bad_neoforge_toml','metadata_nested','metadata_size','broken_zip','zip_corrupt_entry'}, (name,r,b)
                diag.append(name)
            else:
                note(name,r,b)
    # Selected cases additionally exercise the explicit no-original operation against
    # Rust's real check_for(...private=true), which calls without_original_files.
    for key in ("data_recipe","data_loot_modifiers","data_unknown_folder","fabric_known_api"):
        path=tmp/"fixtures"/cases[key]["path"]
        for mode in ([],["--target","horizon"],["--target","sunrise"]):
            # Here both licenses are custom and private to keep every field comparable.
            extra=["--private",*mode]
            r=run(rust,[lib,path,"LicenseRef-Demo",*extra])
            b=run(blood,[lib,"--jar-report",path,"LicenseRef-Demo","--without-original",*extra])
            note(f"private_without_original:{key}:{mode[-1] if mode else 'both'}",r,b)
    result={"schema_comparison":"entire JSON value; no normalization","rust":"unmodified hopper_core::check_for and Report::for_game",
            "fixture_count":len(cases),"exact_reports_or_diagnostics":len(results),"documented_diagnostic_text_differences":len(diag),
            "deliberate_stronger_local_license_blocks":len(gated),"exact":results,"different_messages":diag,"extra_license_blocks":gated}
    if args.out: args.out.write_text(json.dumps(result,indent=2)+'\n')
    print(f"PASS: {len(results)} exact JSON reports or diagnostic strings; {len(diag)} equal refusals with different diagnostics; {len(gated)} explicit local license blocks.")
