#!/usr/bin/env python3
"""Original Rust scalar builders and exact Unicode-property/expansion proof.

The assistant's Rust source spans are compiled unchanged. The same generated
Blood draft bytes are checked in VM and native engines. No Hopper production
code or fixture is rewritten.
"""
import argparse
import hashlib
import json
from pathlib import Path
import random
import subprocess

p=argparse.ArgumentParser(description=__doc__)
for k in ('assistant','upstream','blood','rustc','out'):
    p.add_argument('--'+k,type=Path,required=True)
a=p.parse_args();w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
def run(args,**kw):
    r=subprocess.run([str(x) for x in args],text=True,capture_output=True,timeout=180,**kw)
    if r.returncode:raise RuntimeError(r.stdout[-1000:]+'\n'+r.stderr[-6000:])
    return r
def lit(s,blood=False):
    out='"'
    for c in s:
        if c in ('"','\\'):out+='\\'+c
        elif ord(c)<32 or ord(c)>=127:out+='\\u{'+format(ord(c),'x')+'}'
        elif blood and c=='$':out+='$$'
        else:out+=c
    return out+'"'

cases=[('constant','core/src/convert/state.rs','constant_name'),
       ('words','core/src/convert/config.rs','words'),
       ('library','core/src/convert/mod.rs','library_name'),
       ('snake','core/src/convert/java.rs','snake'),
       ('slug','server/src/roadmap.rs','slug'),
       ('toml','core/src/generate.rs','toml_str')]
records={}
for mod,path,symbol in cases:
    rec=json.loads(run([a.assistant.resolve(),'draft',a.upstream.resolve(),path,symbol,'proof.'+mod]).stdout)
    assert rec['draft']['status']=='draft',rec['draft']
    records[mod]=rec
    (b/(mod+'.blood')).write_text(rec['draft']['blood'])
common=['','a','A','ABCDE','fooBar','foo$bar','foo_BAR','foo__bar','foo.bar','_a','-A','A.B.C','.A..X.','...','.','a.b.','a.β.Ω.x',
        'ß','ﬃ','İ','ı','ǅ','Ǆ','K','ᾀ','Σ','ς','𐐷','a𐐀Z','😀A','e\u0301','汉字','Ω_é','aςZ','x\\.quoted"','\n\r\t\x00',
        'a\u00a0b','x\u2003Y','a\u0345Z','A\ufe0fB','a1B','a١B','\x7f\x80\x9f','Old_A','$$ brackets {}']
common += [chr(i) for i in range(160)]
common += [''.join(chr(i) for i in range(160)), 'abc-'.join(' Ω ' for _ in range(80)), 'x'*150+'Œ'+'A', 'a.b.'+'x'*100+'.Ö.Inner']
rng=random.Random(0xCA5E)
alphabet="AbZz0._!$-αΩ汉😀éİKßﬃǅ𐐀𐐷\t\n"
for _ in range(100):common.append(''.join(rng.choice(alphabet) for _ in range(rng.randrange(0,22))))
src='\n'.join(records[mod]['source'] for mod,_,_ in cases)
src+='''
fn hex(s:String)->String{s.bytes().map(|b|format!("{b:02x}")).collect::<String>()}
fn main(){
let version=char::UNICODE_VERSION;
println!("{}:{}:{}",version.0,version.1,version.2);
'''
src+='let shared=['+','.join(lit(s) for s in common)+'];\n'
for mod,_,symbol in cases:src+='for s in shared{println!("{}",hex('+symbol+'(s)));}\n'
# Actual compiler data: every scalar whose full uppercase mapping differs,
# plus adjacent boundaries of both Unicode properties, including nonmembers.
src+='''
let mut boundaries=std::collections::BTreeSet::new();
let (mut up,mut down)=(false,false);
for n in 0..=0x10ffffu32{
  let c=char::from_u32(n);
  let now_up=c.is_some_and(char::is_uppercase);
  let now_down=c.is_some_and(char::is_lowercase);
  if now_up!=up||now_down!=down{
    for i in n.saturating_sub(1)..=n.saturating_add(1){
      if char::from_u32(i).is_some(){boundaries.insert(i);}
    }
  }
  up=now_up;down=now_down;
  if let Some(c)=c{
    if !c.to_uppercase().eq(std::iter::once(c)){
      println!("expand|{n}|{}|{}",hex(constant_name(&format!("a{c}Z"))),hex(words(&format!("{c}$"))));
    }
  }
}
for n in boundaries {
  let c=char::from_u32(n).unwrap();
  println!("boundary|{n}|{}|{}",hex(constant_name(&format!("a{c}Z"))),hex(library_name(&format!("a.{c}.Z"))));
}
}
'''
(w/'original.rs').write_text(src);run([a.rustc.resolve(),'--edition=2024','-O',w/'original.rs','-o',w/'oracle'])
raw=run([w/'oracle']).stdout.splitlines();version=raw[0];it=iter(raw[1:])
receipt={mod:[] for mod,_,_ in cases};receipt['expansion']=[];receipt['property_boundaries']=[]
tests=['namespace proof','pub fn main(){}']
for mod,_,symbol in cases:
    rows=[]
    for x in common:
        res=bytes.fromhex(next(it)).decode()
        receipt[mod].append({'input':x,'rust_result':res})
        rows.append('('+lit(x,True)+','+lit(res,True)+')')
    for i in range(0,len(rows),200):
        tests.append(f'test "{mod} string oracle batch {i}"{{let rows:Vec<(str,str)>=['+','.join(rows[i:i+200])+f'];for(s,want)in rows{{assert proof.{mod}.{symbol}(s)==want}}}}')
expand=[];bound=[]
for line in it:
    kind,cp,x,y=line.split('|');cp=int(cp);x=bytes.fromhex(x).decode();y=bytes.fromhex(y).decode()
    receipt['expansion' if kind=='expand' else 'property_boundaries'].append({'scalar':cp,'constant_result':x,'other_result':y})
    (expand if kind=='expand' else bound).append(f'({cp}u32,{lit(x,True)},{lit(y,True)})')
for kind,rows in [('expansion',expand),('boundary',bound)]:
    for i in range(0,len(rows),256):
        test=('let a="a";std.text.push_scalar(mut a,cp);std.text.push(mut a,"Z");'
              'assert proof.constant.constant_name(a)==x;')
        if kind=='expansion':test+='let z=std.text.from_scalar(cp);std.text.push(mut z,"$");assert proof.words.words(z)==y'
        else:test+='let z="a.";std.text.push_scalar(mut z,cp);std.text.push(mut z,".Z");assert proof.library.library_name(z)==y'
        tests.append(f'test "{kind} scalar oracle {i}"{{let rows:Vec<(u32,str,str)>=['+','.join(rows[i:i+256])+'];for(cp,x,y)in rows{'+test+'}}')
(b/'main.blood').write_text('\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in (['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']):
    r=run([a.blood.resolve(),*cmd],cwd=b);checks.append({'command':cmd,'stdout':r.stdout,'stderr':r.stderr});print(r.stdout.strip(),flush=True)
assert all((b/(mod+'.blood')).read_text()==record['draft']['blood'] for mod,record in records.items())
counts={k:(len(v)*2 if k in ('expansion','property_boundaries') else len(v)) for k,v in receipt.items()}
result={'scope':'Actual isolated scalar string helpers, unchanged generated source. No production parity promotion.',
        'records':records,'rust_unicode_version':version,'counts':counts,'cases':receipt,'checks':checks,
        'rust_output_sha256':hashlib.sha256('\n'.join(raw).encode()).hexdigest()}
(w/'results.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
print('exact original comparisons',sum(counts.values()),counts,flush=True)
