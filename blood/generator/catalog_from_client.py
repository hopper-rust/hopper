#!/usr/bin/env python3
"""Produce an identifier-only catalog from the SHA-1 verified vanilla 26.4.1 client.
No Minecraft models, textures, or tag contents are distributed.
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
import zipfile
PIN="c51ee711a01fe08367403248f57ab6be85b372ac"
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("client",type=Path);ap.add_argument("output",type=Path);a=ap.parse_args()
    digest=hashlib.file_digest(a.client.open("rb"),"sha1").hexdigest()
    if digest!=PIN:raise SystemExit("unexpected 26.4.1 client archive digest")
    with zipfile.ZipFile(a.client) as z:
        ns=set(z.namelist());models={f"minecraft:{p.removeprefix('assets/minecraft/items/').removesuffix('.json')}" for p in ns if p.startswith("assets/minecraft/items/") and p.endswith(".json")}
        models={m for m in models if re.fullmatch(r"minecraft:[a-z0-9_./-]+",m)}
        paths={f"minecraft:{p.removeprefix('data/minecraft/tags/item/').removesuffix('.json')}":p for p in ns if p.startswith("data/minecraft/tags/item/") and p.endswith(".json")}
        memo={}
        def resolve(tag, trail=()):
            if tag in memo:return memo[tag]
            if tag in trail or tag not in paths:return None
            values=json.loads(z.read(paths[tag])).get("values")
            if not isinstance(values,list):return None
            members=set()
            for value in values:
                required=True
                if isinstance(value,dict):
                    required=value.get("required",True);value=value.get("id")
                if not isinstance(value,str):return None
                if value.startswith("#"):
                    found=resolve(value[1:],trail+(tag,))
                    if found is None:
                        if required:return None
                    else:members.update(found)
                elif value in models:members.add(value)
                elif required:return None
            memo[tag]=members
            return members
        tags=["#"+t for t in paths if resolve(t)]
        def arr(name,ids):return "const "+name+": Vec<str> = [\n"+"\n".join("    "+json.dumps(i)+"," for i in sorted(ids))+"\n]\n"
        out="namespace generator\n\n// Identifier-only catalog generated from official vanilla client 26.4.1. SHA-1: "+PIN+"\n// Item-model presence and nonempty recursive tag membership are static evidence, not in-game registry verification.\n"+arr("VANILLA_MODEL_IDS",models)+arr("VANILLA_ITEM_TAGS",tags)+"""
priv fn sorted_has(values: [str], key: str) -> bool {
    let lo: u64 = 0
    let hi = values.len()
    while lo < hi {
        let mid = lo + (hi - lo) / 2
        if values[mid] < key { lo = mid + 1 } else { hi = mid }
    }
    lo < values.len() && values[lo] == key
}
pub fn target_vanilla_item(id: str) -> bool { sorted_has(VANILLA_MODEL_IDS,id) }
pub fn target_vanilla_tag(id: str) -> bool { sorted_has(VANILLA_ITEM_TAGS,id) }
"""
        a.output.write_text(out)
        print("model identifiers:",len(models),"validated tags:",len(tags))
if __name__=="__main__":main()
