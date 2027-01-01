#!/usr/bin/env python3
"""Renamed AST scalar loops, head expansion, and split prefix differential."""
import argparse
import json
from pathlib import Path
import random
import subprocess

p=argparse.ArgumentParser(description=__doc__)
for k in ('assistant','blood','rustc','out'):
    p.add_argument('--'+k,type=Path,required=True)
a=p.parse_args();w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
src=r'''
fn accumulate(text:&str)->String {
    let mut made=String::from("<");
    let mut previous=false;
    for (n,c) in text.replace(['#','!'],"_").chars().enumerate() {
        if c.is_uppercase()&&previous {made.push('_');}
        if n>0 {made.push(':');}
        previous=c.is_lowercase();
        made.extend(c.to_uppercase());
    }
    made.push('>');
    made
}
fn one(s:&str)->String {
    let word=s.replace(['a','b'],"ab");
    let mut scalars=word.chars();
    scalars.next().map(|c|c.to_uppercase().collect::<String>()+scalars.as_str()).unwrap_or_default()
}
fn remap(s:&str)->String {
    let parts=s.split('/').take_while(|p|!p.starts_with(char::is_lowercase));
    let (a,b)=s.split_at(parts.map(|p|p.len()+1).sum::<usize>().min(s.len()));
    a.to_string()+&b.replace('/',"-")
}
fn encode(s:&str)->String {
    let mut t=String::new();
    for c in s.chars() {
        match c {
            '$'=>t.push_str("$$"),
            c if c.is_ascii_digit()=>t.push(c),
            c if c.is_control()=>{},
            c=>t.push(c.to_ascii_uppercase()),
        }
    }
    t
}
'''
(w/'input.rs').write_text(src)
def run(args,**kw):
    r=subprocess.run([str(x) for x in args],text=True,capture_output=True,timeout=180,**kw)
    if r.returncode:raise RuntimeError(r.stdout[-1000:]+'\n'+r.stderr[-5000:])
    return r
def lit(s,blood=False):
    out='"'
    for c in s:
        if c in ('"','\\'):out+='\\'+c
        elif ord(c)<32 or ord(c)>=127:out+='\\u{'+format(ord(c),'x')+'}'
        elif blood and c=='$':out+='$$'
        else:out+=c
    return out+'"'
cases=['','a','b','ab','ba','ABA','💛aB','aß','𐐷3É','x#y!','$$','é','Ǆ/ǅ/ǆ','A/Ω/a/β','/A//B/a/','///','a/','A/','😀/ß/',
       'a\x00A','\n a','\x7f\x80a','a/b/c','0١','ßA','ﬃ/İ','\u0345A']
rng=random.Random(0x808)
for _ in range(70):cases.append(''.join(rng.choice('aAbB#.!💛Ωé/$ß\t\x00') for _ in range(rng.randrange(0,25))))
names=['accumulate','one','remap','encode'];records={}
for name in names:
    r=json.loads(run([a.assistant.resolve(),'draft',w,'input.rs',name,'proof.'+name]).stdout)
    assert r['draft']['status']=='draft',r['draft']
    records[name]=r;(b/(name+'.blood')).write_text(r['draft']['blood'])
rs='\n'.join(r['source'] for r in records.values())+'\nfn main(){let inputs=['+','.join(lit(s) for s in cases)+'];\n'
rs+='\n'.join('for s in inputs{println!("{}",'+name+'(s).as_bytes().iter().map(|x|format!("{x:02x}")).collect::<String>());}' for name in names)+'\n}\n'
(w/'oracle.rs').write_text(rs);run([a.rustc.resolve(),'--edition=2024',w/'oracle.rs','-o',w/'oracle'])
actual=run([w/'oracle']).stdout.splitlines();it=iter(actual);receipt={};tests=['namespace proof','pub fn main(){}']
for name in names:
    rows=[];receipt[name]=[]
    for s in cases:
        v=bytes.fromhex(next(it)).decode();rows.append('('+lit(s,True)+','+lit(v,True)+')');receipt[name].append({'input':s,'rust_result':v})
    tests.append(f'test "{name} exact synthetic"{{let rows:Vec<(str,str)>=['+','.join(rows)+f'];for(s,want)in rows{{assert proof.{name}.{name}(s)==want}}}}')
assert next(it,None) is None
(b/'main.blood').write_text('\n'.join(tests)+'\n');(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in (['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']):
    r=run([a.blood.resolve(),*cmd],cwd=b);checks.append({'command':cmd,'stdout':r.stdout,'stderr':r.stderr});print(r.stdout.strip(),flush=True)
(w/'results.json').write_text(json.dumps({'vectors':len(actual),'checks':checks,'records':records,'cases':receipt},separators=(',',':'))+'\n');print('synthetic exact vectors',len(actual))
