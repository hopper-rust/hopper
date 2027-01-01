#!/usr/bin/env python3
"""Identifier-only block, texture and tag presence catalog from verified 26.4.1 client."""
import argparse,hashlib,json,re,zipfile
from pathlib import Path
PIN='c51ee711a01fe08367403248f57ab6be85b372ac'
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('client',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args()
    assert hashlib.file_digest(a.client.open('rb'),'sha1').hexdigest()==PIN
    with zipfile.ZipFile(a.client) as z:
        names=set(z.namelist())
        def ids(prefix,suffix):return {s for p in names if p.startswith(prefix) and p.endswith(suffix) if re.fullmatch(r'minecraft:[a-z0-9_./-]+',s:='minecraft:'+p[len(prefix):-len(suffix)])}
        blocks=ids('assets/minecraft/blockstates/','.json')
        tex=ids('assets/minecraft/textures/','.png')
        tagpaths={f'minecraft:{p.removeprefix("data/minecraft/tags/block/").removesuffix(".json")}':p for p in names if p.startswith('data/minecraft/tags/block/') and p.endswith('.json')}
        memo={}
        def resolve(tag,trail=()):
            if tag in memo:return memo[tag]
            if tag in trail or tag not in tagpaths:return None
            values=json.loads(z.read(tagpaths[tag])).get('values')
            if not isinstance(values,list):return None
            out=set()
            for v in values:
                required=True
                if isinstance(v,dict):required=v.get('required',True);v=v.get('id')
                if not isinstance(v,str):return None
                if v.startswith('#'):
                    found=resolve(v[1:],trail+(tag,))
                    if found is None:
                        if required:return None
                    else:out.update(found)
                elif v in blocks:out.add(v)
                elif required:return None
            memo[tag]=out;return out
        tags=['#'+k for k in tagpaths if resolve(k)]
        def arr(name,values):return 'const '+name+': Vec<str> = [\n'+'\n'.join('    '+json.dumps(v)+',' for v in sorted(values))+ '\n]\n'
        a.output.write_text('namespace generator\n\n// Static identifiers from SHA-1 verified official vanilla 26.4.1 client '+PIN+'. No resource assets copied.\n'+arr('VANILLA_BLOCK_IDS',blocks)+arr('VANILLA_BLOCK_TAGS',tags)+arr('VANILLA_TEXTURE_IDS',tex)+ '\npub fn target_vanilla_block(id:str)->bool {sorted_has(VANILLA_BLOCK_IDS,id)}\npub fn target_vanilla_block_tag(id:str)->bool {sorted_has(VANILLA_BLOCK_TAGS,id)}\npub fn target_vanilla_texture(id:str)->bool {sorted_has(VANILLA_TEXTURE_IDS,id)}\n')
        print('block-state identifiers',len(blocks),'nonempty block tags',len(tags),'texture identifiers',len(tex))
if __name__=='__main__':main()
