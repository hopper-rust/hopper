#!/usr/bin/env python3
"""Cross-engine synthetic scope and eager/lazy Option-flow witnesses."""
import argparse
import itertools
import json
from pathlib import Path
import subprocess
p=argparse.ArgumentParser(description=__doc__)
for k in ('assistant','blood','rustc','out'):
    p.add_argument('--'+k,type=Path,required=True)
a=p.parse_args()
w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
src=r'''
fn eager(a:&str,b:&str)->Option<String>{
    let q=a.strip_prefix('a').or(Some(b.strip_prefix('b')?))?;
    Some(q.to_string())
}
fn lazy(a:&str,b:&str)->Option<String>{
    let q=a.strip_prefix('a').or_else(||b.strip_prefix('b'))?;
    Some(format!("result:{q}"))
}
fn decorate(s:&str)->Option<String>{Some(format!("owned:{s}"))}
fn chained(s:&str)->Option<String>{
    if let Some((left,right))=s.split_once('漢')
        && left.starts_with("x") && let Some(rest)=right.strip_suffix('!')
    {return decorate(rest)}
    None
}
fn remap(s:&str)->Option<String>{
    let x=s.strip_prefix("x");
    let x=match x{Some(v)=>v.to_string(),None=>s.to_owned()};
    Some(format!("[{x}]"))
}
fn choices(a:&str)->Option<String>{
    let first=["!", "漢", ":"] .iter().find_map(|mark|
        a.strip_prefix(mark).or_else(||a.strip_suffix(mark)).filter(|_|!a.is_empty()));
    first.filter(|n|!n.is_empty()).map(|n|format!("{{{n}}}"))
}
'''
(w/'input.rs').write_text(src)
def run(args,**kw):
    q=subprocess.run([str(x) for x in args],capture_output=True,text=True,timeout=180,**kw)
    if q.returncode:raise RuntimeError(q.stdout[-1500:]+'\n'+q.stderr[-4000:])
    return q
def lit(s,blood=False):
    out='"'
    for c in s:
        if c in ('"','\\'):out+='\\'+c
        elif ord(c)<32 or ord(c)>=127:out+='\\u{'+format(ord(c),'x')+'}'
        elif blood and c=='$':out+='$$'
        else:out+=c
    return out+'"'
cases={
    'eager':list(itertools.product(['','a','a!','aΩ','b','abc','漢','a$$'],['','b','bΩ','b!','a','x','b$$'])),
    'lazy':list(itertools.product(['','a','a!','aΩ','b','abc','漢','a$$'],['','b','bΩ','b!','a','x','b$$'])),
    'chained':[(x,) for x in ('','x','x漢','x漢!','x漢😀!','x漢$$!','xx漢!','漢x!','a漢b!','x漢!x!','x漢!漢!','x漢!\n','x漢\x00!')],
    'remap':[(x,) for x in ('','x','xx','x漢','x$','😀',' x','x\n','\x00','x\x00')],
    'choices':[(x,) for x in ('','!','漢',':','!abc','abc!','漢abc','abc漢',':abc','abc:','!漢','漢!','!:','漢:','!$$','漢Ω漢','x','!\x00')]
}
records={};rs=''
for name in cases:
    rec=json.loads(run([a.assistant.resolve(),'draft',w,'input.rs',name,'proof.'+name]).stdout)
    assert rec['draft']['status']=='draft',rec['draft']
    records[name]=rec
    (b/(name+'.blood')).write_text(rec['draft']['blood'])
    for helper,body in rec.get('supporting_function_sources',{}).items():
        assert helper=='decorate';rs+=body+'\n'
    rs+=rec['source']+'\n'
# Avoid relying on any handwritten Rust body: the exact span metadata above
# constructs the Rust oracle. Only inputs and result framing are generated.
rs+='fn main(){\n'
for name,rows in cases.items():
    for row in rows:rs+='match '+name+'('+','.join(lit(x) for x in row)+'){None=>println!("N"),Some(s)=>println!("S{}",s.bytes().map(|b|format!("{b:02x}")).collect::<String>())};\n'
rs+='}\n';(w/'oracle.rs').write_text(rs)
run([a.rustc.resolve(),'--edition=2024',w/'oracle.rs','-o',w/'oracle'])
actual=run([w/'oracle']).stdout.splitlines();it=iter(actual)
checks=[];tests=['namespace proof','pub fn main(){}'];receipt={}
for name,rows in cases.items():
    tests.append(f'test "{name} exact Option flow" {{')
    receipt[name]=[]
    for row in rows:
        v=next(it);want=None if v=='N' else bytes.fromhex(v[1:]).decode()
        tests.append('assert proof.'+name+'.'+name+'('+','.join(lit(x,True) for x in row)+')=='+('.None' if want is None else '.Some('+lit(want,True)+')'))
        receipt[name].append({'args':row,'rust_result':want})
    tests.append('}')
assert next(it,None) is None
(b/'main.blood').write_text('\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
for cmd in (['check'],['test','--engine','vm'],['test','--engine','native']):
    out=run([a.blood.resolve(),*cmd],cwd=b)
    checks.append({'command':cmd,'stdout':out.stdout,'stderr':out.stderr});print(out.stdout.strip(),flush=True)
(w/'results.json').write_text(json.dumps({'vectors':len(actual),'records':records,'checks':checks,'cases':receipt},separators=(',',':'))+'\n')
print('synthetic exact',len(actual))
