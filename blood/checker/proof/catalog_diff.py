#!/usr/bin/env python3
"""Exhaustively visit the checked-in build/ABI catalog; compare original APIs."""
from pathlib import Path
import argparse, json, tempfile, subprocess,tomllib
root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--rust',type=Path,required=True);p.add_argument('--out',type=Path);a=p.parse_args()
by_target={}
all_sizes={}
for target in ('horizon','sunrise'):
    base=root/'core/data'/('sunrise' if target=='sunrise' else '')
    rows=tomllib.loads((base/'builds.toml').read_text())['build']
    hooks=[l.split('\t') for l in (base/'hooks.txt').read_text().splitlines() if not l.startswith('#') and '\t' in l]
    qs=by_target[target]=[]
    def add(op,**kw): qs.append(dict(target=target,op=op,**kw))
    for op in ('all','newest','parts','hooks'):add(op)
    for data in ([],['26.3'],['26.4.1'],['26.4'],['26'],['26.40'],['1.21'],['26.3','26.4.1']):add('newest-for',games=data)
    for n in ('',' newest ', 'abc','0000000','ＮＥＷＥＳＴ'):add('find',name=n)
    for words in ('Horizon! Horizon_Color, Horizontal, #[mod_api::horizon_mod]', 'éHorizon X Horizon', '🚀Horizon/other'):
        add('words',name=words)
    for name,sig,*rest in hooks:
        add('client-hook',symbol=name,signature=sig)
        add('client-hook',symbol=name,signature='no host')
    all_lacks=set()
    for row in rows:
        commit=row[target]; prefix=commit[:7]
        add('find',name=prefix.upper());add('short',name=commit);add('label',name=prefix)
        for versions in ([],[row['game']],[row['game']+'.9'],['26.40'],['26'],['not-a-version']):add('fits',name=prefix,games=versions)
        for n in row.get('lacks',[]):add('has',name=prefix,symbol=n);all_lacks.add(n)
        for n in row.get('was',{}):add('was',name=prefix,symbol=n)
        for n in ('client_tick_post','consume_click','__not_a_hook__'):
            add('has',name=prefix,symbol=n);add('was',name=prefix,symbol=n)
    # Every known missing symbol is fed to the chronological "oldest with" selector.
    for n in sorted(all_lacks):add('oldest-with',symbols=[n])
    for names in ([],['command','consume_click'],['__not_a_hook__']):add('oldest-with',symbols=names)
    all_sizes[target]={'builds':len(rows),'hooks':len(hooks),'queries':len(qs)}
with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/'cases.json'
    for target,qs in by_target.items():
        # Trim large serialized Build objects by comparing each batch immediately.
        for offset in range(0,len(qs),300):
            chunk=qs[offset:offset+300];path.write_text(json.dumps(chunk))
            def out(argv):return json.loads(subprocess.check_output(list(map(str,argv)),timeout=120))
            left=out([a.rust,path]);right=out([a.blood,root/'core/data','--build-policy',path])
            if left!=right:
                for i,(x,y) in enumerate(zip(left,right)):
                    if x!=y:raise AssertionError((chunk[i],x,y))
                raise AssertionError('response count differs')
summary={'status':'pass','total':sum(v['queries'] for v in all_sizes.values()),'targets':all_sizes,'oracle':'hopper_core::builds (unmodified)'}
if a.out:a.out.write_text(json.dumps(summary,indent=2)+'\n')
print(summary)
