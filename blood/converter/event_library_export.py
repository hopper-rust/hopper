#!/usr/bin/env python3
"""Project exact pinned Hopper event hook data into converter EventHook JSON.

Read existing local TOML source only; no parsing or execution of source Java and no
network. Both class/member originals and aliases are exported. Ambiguous mappings
remain visible so the native converter can reject them. Hook-only mapping output
is always comment retention, never an executable fallback.
"""
import argparse,json,pathlib,tomllib
def export(root,hook_names):
    result=set()
    for path in sorted(root.rglob('*.toml')):
        data=tomllib.loads(path.read_text())
        source=data.get('from',{})
        hook=data.get('to',{}).get('hook')
        if hook not in hook_names or hook=='register':continue
        pairs=[(source.get('class'),source.get('member'))]
        for alias in source.get('aliases',[]):
            c,sep,m=alias.partition('#');pairs.append((c,m if sep else None))
        for c,m in pairs:
            if isinstance(c,str) and (c.startswith('net.fabricmc.') or c.startswith('net.neoforged.')):
                result.add((c,m,hook))
    return [{'class':c,'member':m,'hook':h} for c,m,h in sorted(result,key=lambda x:(x[0],x[1] or "",x[2]))]
def names(path):
    return {l.split('\t',1)[0] for l in path.read_text().splitlines() if '\t' in l and not l.startswith('#')}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--hook-signatures',required=True,type=pathlib.Path);a=p.parse_args()
    print(json.dumps(export(a.library,names(a.hook_signatures)),indent=2))
