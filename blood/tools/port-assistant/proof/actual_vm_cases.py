#!/usr/bin/env python3
"""Add independent exact Rust output assertions for string-argument drafts.

The Blood function sources are never modified. This generates only test glue
from the compiled Rust oracle's JSON outputs, to run all selected vectors on
both Blood VM and native engines as well as the native JSON protocol.
"""
import argparse,json,pathlib,subprocess,collections
p=argparse.ArgumentParser()
p.add_argument('--proof',type=pathlib.Path,required=True)
p.add_argument('--rust-oracle',type=pathlib.Path,required=True)
p.add_argument('--min-id',type=int,default=24)
a=p.parse_args()
w=a.proof
cases=json.loads((w/'cases.json').read_text())
drafts=json.loads((w/'drafts.json').read_text())
r=subprocess.run([str(a.rust_oracle)],input=json.dumps(cases,ensure_ascii=True),text=True,check=True,capture_output=True,timeout=60)
results=json.loads(r.stdout)
assert len(results)==len(cases)
def bstr(s):
 out='"'
 for c in s:
  if c in ('"','\\'):out+='\\'+c
  elif c=='$':out+='$$'
  elif ord(c)<32 or ord(c)>=127:out+='\\u{'+format(ord(c),'x')+'}'
  else:out+=c
 return out+'"'
groups=collections.defaultdict(list)
for case,result in zip(cases,results):
 i=case['id']
 if i<a.min_id:continue
 assert all(isinstance(x,str) for x in case['args']),case
 sig=drafts[i]['signature']
 symbol=drafts[i]['rust_symbol'].split('::')[-1]
 if isinstance(result,bool):
  want=str(result).lower()
 elif result is None:
  assert 'Option' in sig,(sig,result)
  want='.None'
 elif isinstance(result,str):
  want=bstr(result)
  if 'Option' in sig:want='.Some('+want+')'
 else:raise AssertionError((sig,result))
 call='proof.f'+str(i)+'.'+symbol+'('+', '.join(bstr(x) for x in case['args'])+')'
 groups[i].append('    assert '+call+' == '+want)
testfile=w/'blood'/'rust_oracle_vectors.blood'
assert not testfile.exists(),testfile
testfile.write_text('namespace proof\n'+''.join('test "actual Rust oracle f'+str(i)+' ('+str(len(rows))+' vectors)" {\n'+'\n'.join(rows)+'\n}\n' for i,rows in groups.items()))
print('actual assertions',sum(map(len,groups.values())),dict((i,len(rows)) for i,rows in groups.items()))
