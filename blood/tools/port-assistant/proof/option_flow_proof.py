#!/usr/bin/env python3
"""Original same-module Option dependency and Unicode-name proof.

The Rust oracle contains the exact extracted functions and dependency source.
Assistant Blood bytes are not modified. Inputs and comparison glue only.
"""
import argparse
import hashlib
import json
from pathlib import Path
import random
import subprocess

p=argparse.ArgumentParser(description=__doc__)
for key in ('assistant','upstream','blood','rustc','out'):
    p.add_argument('--'+key,type=Path,required=True)
a=p.parse_args()
w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
rng=random.Random(0x701710)

def run(args,**kw):
    result=subprocess.run([str(x) for x in args],text=True,capture_output=True,timeout=180,**kw)
    if result.returncode:raise RuntimeError(f'{args[0]} failed: {result.stdout[-1500:]}\n{result.stderr[-4000:]}')
    return result

def literal(s,blood=False):
    out='"'
    for c in s:
        if c in ('"','\\'):out+='\\'+c
        elif ord(c)<32 or ord(c)>=127:out+='\\u{'+format(ord(c),'x')+'}'
        elif blood and c=='$':out+='$$'
        else:out+=c
    return out+'"'

records={}
for mod,path,symbol in [('keys','core/src/convert/mod.rs','glfw_key_name'),('names','core/src/convert/config.rs','current_name')]:
    rec=json.loads(run([a.assistant.resolve(),'draft',a.upstream.resolve(),path,symbol,'proof.'+mod]).stdout)
    assert rec['draft']['status']=='draft',rec['draft']
    records[mod]=rec
    (b/(mod+'.blood')).write_text(rec['draft']['blood'])
assert list(records['keys']['supporting_function_sources'])==['input_key_name']

key_names=("RETURN NUMPADENTER NUMPADCOMMA NUMPADEQUALS ADD MULTIPLY LSHIFT RSHIFT LCONTROL RCONTROL LALT RALT LGUI RGUI "
           "LBRACKET RBRACKET GRAVE EQUALS PAGEUP PAGEDOWN CAPSLOCK SCROLLLOCK NUMLOCK PRINTSCREEN ESCAPE SPACE TAB BACKSPACE DELETE "
           "INSERT HOME END PAUSE UP DOWN LEFT RIGHT MINUS COMMA PERIOD SLASH BACKSLASH SEMICOLON APOSTROPHE").split()
key_names += [chr(i) for i in range(128)]
key_names += ["KP_0","KP_ENTER","LEFT_SHIFT","UNKNOWN","Return","Ｆ１","F١","F1","F","F0","F005","F+1","F-1","f12","NUMPAD","NUMPAD9","NUMPAD10",
              "NUMPAD９","NUMPAD١","NUMPAD01","", "é","漢","😀","A_B_C","KP_", "_A","KP_A_B","F1\x00","foo.bar"]
keys=[prefix+x for prefix in ("InputConstants.KEY_","net.minecraft.client.InputConstants.KEY_","GLFW_KEY_","org.lwjgl.glfw.GLFW.GLFW_KEY_","other.KEY_") for x in key_names]
keys += ["", ".", "InputConstants.", "GLFW_KEY_", "InputConstants.KEY", "InputConstants.KEY_.", "GLFW.GLFW_KEY_.x",
         "x.GLFW_KEY_LEFT_SHIFT.","inputConstants.KEY_A","InputConstants .KEY_A","InputConstants.KEY_\n","InputConstants.KEY_😀"]
names=["", "Config", "ConfigV1", "ConfigV000", "ConfigV0", "ConfigV", "Config_V1", "Config__V2", "V1", "_V1",
       "Old", "Legacy", "OldThing", "ThingOld", "LegacyThing", "ThingLegacy", "Oldlegacy", "OldLegacyThing", "OldThingLegacy",
       "OldThingV1", "ThingLegacyV1", "LegacyV1", "Legacy__V09", "Oldé", "OldÉ", "Oldǅ", "Legacyİ", "旧Old", "Old漢字",
       "Legacy😀", "Old$X", "Old\x00", "Old\u00a0", "OldΣ", "Oldß", "OldK", "Oldǅ", "OldǄ", "AOldOld", "OLDThing",
       "X_V١", "X_V３", "X_V9999999999999999999999", "XOld\n", "\x00Old", " OldThing", "Thing\x00Old", "LegacyA_V01"]
alphabet="AbZz0V_!$-αΩ汉😀éİK"
for _ in range(160):
    stem=''.join(rng.choice(alphabet) for _ in range(rng.randrange(0,12)))
    names.append(rng.choice(['Old','Legacy',''])+stem+rng.choice(['','Old','Legacy','V','V01','__V1','V١','V9']))
# Sample every adjacent transition of Rust's compiler-pinned uppercase
# property; the actual current_name implementation produces the result.
src=records['keys']['supporting_function_sources']['input_key_name']+'\n'+records['keys']['source']+'\n'+records['names']['source']+'\n'
src+='''
fn result(s:Option<String>)->String{match s{None=>"N".into(),Some(s)=>format!("S{}",s.as_bytes().iter().map(|b|format!("{b:02x}")).collect::<String>())}}
fn main(){
    let version=char::UNICODE_VERSION;
    println!("{}:{}:{}",version.0,version.1,version.2);
'''
src+='for s in ['+','.join(literal(x) for x in keys)+']{println!("{}",result(glfw_key_name(s)))}\n'
src+='for s in ['+','.join(literal(x) for x in names)+']{println!("{}",result(current_name(s)))}\n'
src+='''
let mut points=std::collections::BTreeSet::new();
let mut old=false;
for n in 0..=0x10ffffu32{
    let now=char::from_u32(n).is_some_and(char::is_uppercase);
    if now!=old{for candidate in n.saturating_sub(1)..=n.saturating_add(1){if char::from_u32(candidate).is_some(){points.insert(candidate);}}}
    old=now;
}
for point in points{
    let code=char::from_u32(point).unwrap();
    println!("{point}|{}",result(current_name(&format!("Old{code}"))));
}
}
'''
(w/'original.rs').write_text(src)
run([a.rustc.resolve(),'--edition=2024','-O',w/'original.rs','-o',w/'oracle'])
raw=run([w/'oracle']).stdout.splitlines()
version=raw[0];it=iter(raw[1:])
receipt={'keys':[],'names':[],'unicode_boundaries':[]}
tests=['namespace proof','pub fn main() {}']
def value(raw):
    if raw=='N':return None
    assert raw.startswith('S'),raw
    return bytes.fromhex(raw[1:]).decode()
def wanted(v):
    return '.None' if v is None else '.Some('+literal(v,True)+')'
for mod,symbol,inputs in [('keys','glfw_key_name',keys),('names','current_name',names)]:
    rows=[]
    for s in inputs:
        v=value(next(it));receipt[mod].append({'input':s,'rust_result':v})
        rows.append('('+literal(s,True)+','+wanted(v)+')')
    for i in range(0,len(rows),120):
        tests.append(f'test "{mod} Rust oracle batch {i}" {{let rows:Vec<(str,Option<str>)>=['+','.join(rows[i:i+120])+f'];for (s,want) in rows{{assert proof.{mod}.{symbol}(s)==want}}}}')
rows=[]
for line in it:
    point,v=line.split('|',1);cp=int(point);res=value(v)
    receipt['unicode_boundaries'].append({'scalar':cp,'rust_result':res})
    rows.append('('+str(cp)+'u32,'+wanted(res)+')')
for i in range(0,len(rows),120):
    tests.append(f'test "Unicode uppercase boundary batch {i}" {{let rows:Vec<(u32,Option<str>)>=['+','.join(rows[i:i+120])+'];for (cp,want) in rows{let name="Old"; std.text.push_scalar(mut name,cp);assert proof.names.current_name(name)==want}}')
(b/'main.blood').write_text('\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in (['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']):
    r=run([a.blood.resolve(),*cmd],cwd=b)
    checks.append({'command':cmd,'stdout':r.stdout,'stderr':r.stderr});print(r.stdout.strip(),flush=True)
assert all((b/(mod+'.blood')).read_text()==r['draft']['blood'] for mod,r in records.items())
result={'actual':True,'scope':'Actual Rust bodies and local helper; unchanged Blood drafts. Oracle checks key/config strings, not production Hopper integration.',
        'records':records,'rust_unicode_version':version,'counts':{k:len(v) for k,v in receipt.items()},
        'cases':receipt,'checks':checks,'rust_output_sha256':hashlib.sha256('\n'.join(raw).encode()).hexdigest()}
(w/'results.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
print('exact Rust-derived vectors',result['counts'],flush=True)
