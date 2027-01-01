#!/usr/bin/env python3
"""Embed exact original Hopper's pinned build/hook/client tables for pure WASM."""
import hashlib,json,pathlib,sys
root=pathlib.Path(sys.argv[1]);out=pathlib.Path(__file__).with_name("full_catalog_data.blood")
lines=["namespace hopper.browser","","// Generated from pinned original core/data. Do not guess SDK hook signatures."]
receipts={}
for game,folder in (("horizon","core/data"),("sunrise","core/data/sunrise")):
    for key,file in (("builds","builds.toml"),("hooks","hooks.txt"),("clients","client_hooks.txt")):
        p=root/folder/file;raw=p.read_bytes();receipts[f"{folder}/{file}"]=hashlib.sha256(raw).hexdigest()
        literal=json.dumps(raw.decode("utf-8"),ensure_ascii=False).replace("$","$$")
        lines.append(f"const {game.upper()}_{key.upper()}:str={literal}")
lines.append("pub fn full_catalog(target:hopper.checker.Target)->hopper.checker.BuildCatalog fails {hopper.checker.LibraryError} {")
lines.append("    if target is .Horizon {hopper.checker.BuildCatalog.new(target,HORIZON_BUILDS,HORIZON_HOOKS,HORIZON_CLIENTS)?}")
lines.append("    else{hopper.checker.BuildCatalog.new(target,SUNRISE_BUILDS,SUNRISE_HOOKS,SUNRISE_CLIENTS)?}")
lines.append("}")
out.write_text("\n".join(lines)+"\n")
out.with_name("full-catalog-receipts.json").write_text(json.dumps(receipts,indent=2)+"\n")
