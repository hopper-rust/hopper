#!/usr/bin/env python3
"""Compare native, read-only general generation policies against the original private Rust functions."""
from pathlib import Path
import argparse,json,subprocess,tempfile,os,collections,tomllib
root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--out',type=Path);p.add_argument('--differences',type=Path);p.add_argument('--oracle-cache',type=Path,help='reusable oracle JSON while iterating; input hash enforced');a=p.parse_args();bb=a.blood.resolve()
cases=[]
def add(op,**kw):cases.append(dict(op=op,**kw))
notes=[]
for f in sorted((root/'library').glob('**/*.toml')):
    m=tomllib.loads(f.read_text());i=m.get('info',{});other=m.get('sunrise',{})
    for v in [i.get('notes'),other.get('notes'),*m.get('to',{}).values()]:
        if isinstance(v,str) and v not in notes:notes.append(v)
for target in ('horizon','sunrise'):
    d=root/'core/data'/('sunrise' if target=='sunrise' else '');hooks=[l.split('\t') for l in (d/'hooks.txt').read_text().splitlines() if '\t' in l and not l.startswith('#')]
    for fields in hooks:
        name,sig=fields[:2]
        for op in ['params','default']:add(op,target=target,text=sig)
        add('imports',target=target,strings=[sig],extra=['Hooks'] if len(fields)>2 else [])
        for env in ('client','server'):add('side-fits',target=target,environment=env,name=name,text=sig)
    for part in sorted(set(v[2] for v in hooks if len(v)>2)|{'','UnknownPart','XMLCodec','éName_V2'}):
        for op in ['owner','part-call']:add(op,text=part,target=target)
    for row in tomllib.loads((d/'builds.toml').read_text())['build']:
        commit=row.get('commit',row.get(target));assert commit
        for name in (['get','Mod','工具 Beta']):
            for priv,src,url in [(False,'https://example.test/project','https://example.test'),(False,None,''),(False,None,'https://example.test'),(True,None,'https://example.test')]:
                add('agent-notes',target=target,build=commit,source_code=src,url=url,private=priv,name=name,license='LicenseRef-Demo' if priv else 'MIT',id='demo_fixture')
        for n in notes[::83]:add('note-for',target=target,build=commit,text=n)
        for key in ['player_swap_hands','text_component','r.item','host.test','PlayerRef::swap_hands','Command::new("A")','draw.solid(']:
            add('too-new',target=target,build=commit,strings=[key,'host.close_screen()',key])
        add('build-steps',target=target,build=commit,id='tested_mod');add('install',target=target,build=commit)
    for n in ['x','foo"bar','a\nb','x\\y','ää','\tno\0','literal.++']:add('key-read',text=n,target=target)
for n in notes:
    add('apis',text=n);add('calls',text=n)
for n in notes[::61]:add('for-target',text=n,target='sunrise')
for n in ['', 'host.consume_click(ID, "x") && host.is_down(ID, "x")','host.is_down(ID, ', 'if host.consume_click(ID, action()) {', 'host.consume_click(ID, host.consume_click(ID, "x"))', 'é host.is_down(ID, "ç")','two host.is_down(ID, id) then host.is_down(ID, "XX")']:
    add('sunrise-keys',text=n)
for a1 in ['','EntityRef','BlockEntityRef','ThingKey','MyTicket','Foo Ref','Color','Outer::PlayerRef','é XYZRef']:
    for b in ['','x','get2_more(host)', 'No', '_', 'a::b','unsafe(foo)']:add('handle-method',text=a1,other=b)
for n in ['','x*y','_3-d','ABC123','x.y','é.a','ßName','1_2::']:add('leading-name',text=n)
for n in ['','hello','[a]','русский']:
    for url in ('','https://example.test/a'):add('link',name=n,url=url)
for n in ['','no paren','fn f(&self, f: Result<(A, B), C>, q: &[T; 2]) -> Vec<C>', 'fn f(x: Option<Fn(A, B)>, x2: [f32; 3])','fn z() -> bool','name -> Flow<Event>']:
    add('params',text=n);add('default',text=n);add('imports',strings=[n,n],extra=['Alpha','Alpha','Beta'])
def run(argv,cwd=None,env=None,timeout=360):
    return subprocess.run(list(map(str,argv)),cwd=cwd,env=env,text=True,capture_output=True,timeout=timeout)
with tempfile.TemporaryDirectory() as temp:
    tmp=Path(temp);overlay=tmp/'upstream';oracle=tmp/'reference.json';inp=tmp/'all.json';inp.write_text(json.dumps(cases,sort_keys=True))
    import hashlib
    digest=hashlib.sha256(inp.read_bytes()).hexdigest()
    if a.oracle_cache and a.oracle_cache.is_file() and (old:=json.loads(a.oracle_cache.read_text()))['inputs_sha256']==digest:
        expected=old['answers']
    else:
        overlay.mkdir();(overlay/'core').mkdir();(overlay/'core/src').mkdir()
        for olddir,newdir,exclude in [(root,overlay,'core'),(root/'core',overlay/'core','src'),(root/'core/src',overlay/'core/src','generate.rs')]:
            for c in olddir.iterdir():
                if c.name!=exclude:(newdir/c.name).symlink_to(c,target_is_directory=c.is_dir())
        (overlay/'core/src/generate.rs').write_text((root/'core/src/generate.rs').read_text()+'\n'+Path(__file__).with_name('generation_policy_oracle.rs.in').read_text())
        env=dict(os.environ,HOPPER_POLICY_INPUT=str(inp),HOPPER_POLICY_OUTPUT=str(oracle))
        r=run(['cargo','test','--locked','--offline','-p','hopper-core','--lib','generate::external_policy_proof::actual_original_private_helpers','--','--exact','--test-threads=1'],overlay,env,600)
        assert r.returncode==0 and oracle.exists(),r.stdout[-1200:]+r.stderr[-2400:]
        expected=json.loads(oracle.read_text())
        if a.oracle_cache:a.oracle_cache.write_text(json.dumps({'inputs_sha256':digest,'answers':expected}))
    actual=[]
    for i in range(0,len(cases),240):
        batch=tmp/'batch.json';batch.write_text(json.dumps(cases[i:i+240]))
        g=run([bb,root/'core/data','--generation-policy',batch])
        assert g.returncode==0,(i,g.stderr);actual+=json.loads(g.stdout)
    assert len(expected)==len(cases)==len(actual)
    diffs=[{'query':q,'rust':e,'blood':v} for q,e,v in zip(cases,expected,actual) if e!=v]
    guard={}
    for label,q in [('unknown-target',{'op':'install','target':'bad'}),('unknown-build',{'op':'build-steps','build':'no-such-pin'}),('unknown-op',{'op':'fake'}),('closed-license',{'op':'agent-notes','license':'All rights reserved'}),('false-private',{'op':'agent-notes','license':'MIT','private':True})]:
        f=tmp/'guard.json';f.write_text(json.dumps([q]));z=run([bb,root/'core/data','--generation-policy',f]);assert z.returncode and not z.stdout;guard[label]=z.stderr.strip()
    stats={'total':len(cases),'exact':len(cases)-len(diffs),'differing':len(diffs),'individual_ops':dict(collections.Counter(q['op'] for q in cases)),'mapping_texts':len(notes),'guarded':guard,'measurement':'Direct return values from 19 actual pinned Rust functions/behaviors vs native Blood; documentation values compared byte for byte.'}
    if a.out:a.out.write_text(json.dumps(stats,indent=2)+'\n')
    if a.differences:a.differences.write_text(json.dumps(diffs[:100],indent=2)+'\n')
    print(stats)
    if diffs:raise SystemExit('first difference: '+str(diffs[0])[:1800])
