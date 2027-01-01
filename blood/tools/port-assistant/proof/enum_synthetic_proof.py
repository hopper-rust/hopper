#!/usr/bin/env python3
"""Cross-engine proof of renamed enum, guards, and map-walk shape."""
import argparse
import itertools
import json
from pathlib import Path
import subprocess

parser=argparse.ArgumentParser(description=__doc__)
for key in ('assistant','blood','rustc','out'):
    parser.add_argument('--'+key,type=Path,required=True)
a=parser.parse_args()
w=a.out.resolve();w.mkdir(parents=True,exist_ok=False)
b=w/'blood';b.mkdir()
src='''use std::collections::BTreeMap;
#[derive(Clone)] enum Token{Number{value:u64,flag:bool},Word(String),Stop}
fn all_safe(tokens:&[Token])->bool{
    tokens.iter().all(|t|matches!(t,Token::Number{value,flag:true} if value==&4) || matches!(t,Token::Word(v) if v=="ok"))
}
fn paired(tokens:&[Token],others:&[Token])->bool {
    for (a,b) in tokens.iter().zip(others) {
        match (a,b) {
            (Token::Word(x),Token::Word(y)) if x==y=>{},
            (Token::Number{value:a,flag:x},Token::Number{value:b,flag:y}) if a==b&&x==y=>{},
            (Token::Stop,Token::Stop)=>{},
            _=>return false,
        }
    }
    tokens.len()==others.len()
}
#[derive(Clone)] enum Key{Plain(String),Other{label:String,kind:bool}}
#[derive(Default)] struct Index{entries:BTreeMap<(usize,String),usize>}
impl Index{
fn add(&mut self,keys:&[Key])->Vec<usize>{
    let mut parent=0;
    let mut ids=Vec::with_capacity(keys.len());
    for key in keys{
        let (Key::Plain(label)|Key::Other{label,..})=key;
        let next=self.entries.len()+1;
        parent=*self.entries.entry((parent,label.clone())).or_insert(next);
        ids.push(if matches!(key,Key::Plain(_)){0}else{parent});
    }
    ids
}}
'''
(w/'input.rs').write_text(src)
def run(args,**kw):
    return subprocess.run([str(x) for x in args],check=True,text=True,capture_output=True,timeout=120,**kw)
records={}
for mod,symbol in [('all','all_safe'),('pair','paired'),('walk','Index::add')]:
    rec=json.loads(run([a.assistant.resolve(),'draft',w,'input.rs',symbol,'proof.'+mod]).stdout)
    assert rec['draft']['status']=='draft',rec['draft']
    records[mod]=rec
    (b/(mod+'.blood')).write_text(rec['draft']['blood'])
# Compile the original syntax and evaluate an exhaustive two-step cohort,
# including all combinations of different enum variants and payloads.
rust_pool=['Token::Number{value:4,flag:true}','Token::Number{value:1,flag:true}','Token::Number{value:4,flag:false}',
           'Token::Word("ok".into())','Token::Word("other".into())','Token::Stop']
blood_patterns=['Number{value:4u64,flag:true}','Number{value:1u64,flag:true}','Number{value:4u64,flag:false}',
                'Word("ok")','Word("other")','Stop']
seq=[()] +[(i,) for i in range(len(rust_pool))]+list(itertools.product(range(len(rust_pool)),repeat=2))
pairs=list(itertools.product(seq[:7],repeat=2))+[(s,s) for s in seq]+[(s,s[:1]) for s in seq[7:]]
def fmt(s,blood=False):
    return '['+','.join(str(i)+('u64' if blood else '') for i in s)+']'
rust=src+'''
fn pick(pool:&[Token],q:&[usize])->Vec<Token>{q.iter().map(|i|pool[*i].clone()).collect()}
fn main(){let pool=['''+','.join(rust_pool)+'];\n'
rust+='let cases:&[&[usize]]=&['+','.join('&'+fmt(s) for s in seq)+'];for s in cases{println!("{}",all_safe(&pick(&pool,s)))}\n'
rust+='let pairs:&[(&[usize],&[usize])]=&['+','.join('(&'+fmt(x)+',&'+fmt(y)+')' for x,y in pairs)+'];for (x,y) in pairs{println!("{}",paired(&pick(&pool,x),&pick(&pool,y)))}\n'
rust+='''
let mut idx=Index::default();
let key=|name:&str,kind|Key::Other{label:name.into(),kind};
for p in [vec![Key::Plain("x".into()),key("汉",true)],vec![key("x",false),key("汉",false)],vec![]] {
   println!("{:?}|{}",idx.add(&p),idx.entries.len());
}
}
'''
(w/'oracle.rs').write_text(rust);run([a.rustc.resolve(),'--edition=2024',w/'oracle.rs','-o',w/'oracle'])
actual=run([w/'oracle']).stdout.splitlines();it=iter(actual)
rows=['namespace proof','pub fn main(){}']
for mod,symbol,qs in [('all','all_safe',[(s,) for s in seq]),('pair','paired',pairs)]:
    ty='proof.'+mod+'.Token'
    rows.append(f'fn pick_{mod}(pool:[{ty}],ids:[u64])->Vec<{ty}>{{let out:Vec<{ty}>=[];for i in ids{{out.push(pool[i].clone())}};out}}')
    rows.append(f'test "{mod} synthetic exact" {{let pool=['+','.join(ty+'.'+p for p in blood_patterns)+']')
    for item in qs:
        want=next(it)
        rows.append(f'assert proof.{mod}.{symbol}('+','.join(f'pick_{mod}(pool,{fmt(x,True)})' for x in item)+')=='+want)
    rows.append('}')
rows.append('test "renamed mutable index" {let idx=proof.walk.Index{entries:std.BTreeMap.new<(u64,str),u64>()}')
inputs=['[proof.walk.Key.Plain("x"),proof.walk.Key.Other{label:"汉",kind:true}]',
        '[proof.walk.Key.Other{label:"x",kind:false},proof.walk.Key.Other{label:"汉",kind:false}]','[]']
for expr in inputs:
    values,size=next(it).split('|')
    rows.append('assert proof.walk.add(mut idx,'+expr+')==['+','.join(str(n)+'u64' for n in json.loads(values))+']')
    rows.append('assert idx.entries.len()=='+size+'u64')
assert next(it,None) is None
rows.append('}')
(b/'main.blood').write_text('\n'.join(rows)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in (['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']):
    out=run([a.blood.resolve(),*cmd],cwd=b)
    checks.append({'command':cmd,'output':out.stdout,'stderr':out.stderr})
    print(out.stdout.strip(),flush=True)
(w/'results.json').write_text(json.dumps({'vectors':len(actual),'checks':checks,'records':records,'rust_results':actual},indent=2)+'\n')
print('synthetic exact vectors',len(actual))
