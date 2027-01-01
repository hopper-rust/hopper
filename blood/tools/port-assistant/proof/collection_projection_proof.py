#!/usr/bin/env python3
"""Compile exact original owners/methods and generated field-projection adapters."""
import argparse
import hashlib
import json
from pathlib import Path
import random
import subprocess
import tomllib

p=argparse.ArgumentParser(description=__doc__)
for k in ('assistant','upstream','blood','cargo','out'):
    p.add_argument('--'+k,type=Path,required=True)
p.add_argument('--rust-target',type=Path)
a=p.parse_args();w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
def run(args,**kw):
    r=subprocess.run([str(x) for x in args],text=True,capture_output=True,timeout=240,**kw)
    if r.returncode:raise RuntimeError(r.stdout[-1200:]+'\n'+r.stderr[-6000:])
    return r
def lit(s,blood=False):
    out='"'
    for c in s:
        if c in ('"','\\'):out+='\\'+c
        elif ord(c)<32 or ord(c)>=127:out+='\\u{'+format(ord(c),'x')+'}'
        elif blood and c=='$':out+='$$'
        else:out+=c
    return out+'"'
def opt(v):return '.None' if v is None else '.Some('+v+')'
def sv(v):return lit(v,True)
def optstr(v):return opt(None if v is None else sv(v))
def u(v):return str(v)+'u64'
def bools(v):return str(v).lower()

cases=[
 ('forget','java.rs','Frame::forget'),('declare','java.rs','Frame::declare'),
 ('cfg_any','config.rs','Config::any'),('cfg_has','config.rs','Config::has'),('cfg_option','config.rs','Config::option'),
 ('constant','state.rs','State::constant'),('giveup','state.rs','State::give_up'),('variable','state.rs','State::variable'),('cast','state.rs','State::cast'),
 ('method','own.rs','Class::has_method'),('length','state.rs','Written::len'),('cut','state.rs','Written::cut')]
records={}
for mod,path,symbol in cases:
    r=json.loads(run([a.assistant.resolve(),'draft',a.upstream.resolve(),'core/src/convert/'+path,symbol,'proof.'+mod]).stdout)
    assert r['draft']['status']=='draft' and r['draft']['field_projection'],r['draft']
    records[mod]=r
    (b/(mod+'.blood')).write_text(r['draft']['blood'])
types=[
 ('convert/own.rs','Place'),('convert/own.rs','Class'),('convert/mod.rs','Role'),
 ('convert/java/kinds.rs','Kind'),('convert/classes.rs','Ty'),('convert/classes/game.rs','Game'),
 ('convert/classes/writer.rs','Form'),('convert/classes/writer.rs','Var'),('convert/classes/writer.rs','Vars'),
 ('convert/java.rs','Frame'),('convert/state.rs','Field'),('convert/state.rs','At'),('convert/state.rs','Variable'),
 ('convert/state.rs','State'),('convert/state.rs','Written'),('convert/classes.rs','Item'),('convert/classes.rs','Used'),
 ('convert/config.rs','Config'),('convert/config.rs','Entry'),('generate.rs','Setting'),('generate.rs','SettingKind')]
type_records={}
for path,name in types:
    r=json.loads(run([a.assistant.resolve(),'type-source',a.upstream.resolve(),'core/src/'+path,name]).stdout)
    type_records[name]=r
    assert r['source'],r
# Compile ALL exact original owner structs (not reduced fake models), real
# upstream tree-sitter Node and actual dependent value declarations.
src='mod convert { pub mod fixture {\nuse std::{collections::{BTreeMap,BTreeSet},rc::Rc};use tree_sitter::Node;\nuse serde_json::json;\n'
src+='\n'.join(type_records[n]['source'] for _,n in types)
for owner in ('Frame','Config','State','Class','Written'):
    lifetime="<'a>" if owner=='Frame' else "<'t>" if owner in ('Config','State','Class') else ""
    src+='\nimpl'+lifetime+' '+owner+lifetime+'{\n'+'\n'.join(r['source'] for r in records.values() if r['rust_symbol'].startswith(owner+'::'))+'\n}'
keys=['alpha','β','$x','','😀','unused']
rng=random.Random(0xC011)
ops=[('declare',0,'new0',None,False),('declare',1,'new1','Text',True),('forget',0),('declare',1,'overwritten',None,False),
     ('forget',1),('forget',1),('declare',0,'again','Fraction',False),('forget',2)]
for _ in range(40):
    i=rng.randrange(6)
    ops.append(('forget',i) if rng.randrange(3)==0 else ('declare',i,'v'+str(rng.randrange(9)),rng.choice([None,'String','Text','Fraction']),bool(rng.randrange(2))))
src+='''\nfn names(kind:Kind)->String { format!("{kind:?}") }
fn snapshot(frame:&Frame<'_>,keys:&[&str])->serde_json::Value {
 json!(keys.iter().map(|k|json!([
   frame.configs.get(*k), frame.keys.get(*k),frame.kinds.get(*k).copied().map(names),
   frame.locals.get(*k),frame.moved.contains(*k),frame.roles.get(*k).map(|r|format!("{r:?}")),
   frame.types.get(*k).map(|v|v.rust.as_str()),frame.wide.get(*k)
 ])).collect::<Vec<_>>())
}
fn run_frame(keys:&'static [&'static str]){
 let mut f=Frame{place:Place{file:3,class:Some(1)},src:"source",variables:Rc::new(BTreeSet::from(["sentinel"])),
  declared:Rc::new(BTreeSet::new()),roles:BTreeMap::new(),shadowed:BTreeMap::new(),keys:BTreeMap::new(),
  configs:BTreeMap::new(),locals:BTreeMap::new(),reassigned:BTreeSet::from(["sentinel"]),
  kinds:BTreeMap::new(),moved:BTreeSet::new(),read_again:BTreeSet::new(),wide:BTreeMap::new(),
  lets:vec![("sentinel".into(),None)],types:BTreeMap::new(),lost:BTreeSet::from(["sentinel".into()]),body:9,most:77};
 for (i,k) in keys.iter().enumerate().take(5) {
  let k=*k;
  f.configs.insert(k.into(),i); f.keys.insert(k.into(),format!("key{i}"));
  f.kinds.insert(k.into(),Kind::String);f.locals.insert(k.into(),format!("local{i}"));
  if i%2==0 {f.moved.insert(k.into());}
  f.roles.insert(k.into(),Role::Client);
  f.types.insert(k,Var{rust:format!("type{i}"),ty:Ty::Int,form:Form::New,there:false});
  f.wide.insert(k.into(),i%2==0);
 }
 let stable=|| json!([9,77,true,true,1,"source"]);
 let _=stable;
 println!("{}",snapshot(&f,keys));
'''
for op in ops:
    if op[0]=='forget':
        call=f'f.forget(keys[{op[1]}]);'
    else:
        _,i,v,k,m=op
        call=f'f.declare(keys[{i}],{lit(v)}.into(),'+('None' if k is None else f'Some(Kind::{k})')+','+bools(m)+');'
    src+=call+'\nassert_eq!((f.body,f.most,f.lets.len(),f.src),(9,77,1,"source"));assert!(f.variables.contains("sentinel")&&f.lost.contains("sentinel"));println!("{}",snapshot(&f,keys));\n'
src+='''}
fn entry(i:usize)->Entry{Entry{at:i,setting:Setting{key:format!("k{i}"),label:format!("label{i}"),lang:vec![],
 kind:SettingKind::Toggle(i%2==0),java:format!("Java.{i}")},values:None,holder:false,fraction:false}}
fn run_config(keys:&[&str]){
 for mask in 0..32usize{
  let mut c=Config::default();
  for (i,k) in keys.iter().enumerate().take(5){if (mask>>i)&1==1{
    c.options.insert((i,*k),entry(i));
    c.classes.insert(i);
  }}
  println!("{}",json!([c.any(),(0..6).map(|i|c.has(i)).collect::<Vec<_>>(),
   keys.iter().enumerate().map(|(i,k)|c.option((i,*k)).map(|e|json!([e.at,e.setting.label,e.setting.java]))).collect::<Vec<_>>()]));
 }
}
fn run_state(keys:&[&str]){
 let mut s=State::default();
 for (i,k) in keys.iter().enumerate().take(5){
  s.variables.insert((i,*k),Variable{rust:format!("R{i}"),ty:["AtomicI32","AtomicI64","AtomicBool"][i%3],initial:format!("{i}"),java:format!("J.{i}")});
  s.constants.insert((i,*k),(format!("C{i}"),if i%2==0{Some(Kind::Fraction)}else{None}));
 }
 for clear in [false,true] {
  if clear{s.give_up();}
  println!("{}",json!([s.variables.len(),s.constants.len(),keys.iter().enumerate().map(|(i,k)|json!([
    s.variable((i,*k)),s.cast((i,*k)),s.constant((i,*k)).map(|(v,k)|json!([v,k.map(names)]))
   ])).collect::<Vec<_>>()]));
 }
}
fn run_class(keys:&'static [&'static str]){
 let mut parser=tree_sitter::Parser::new();parser.set_language(&tree_sitter_java::LANGUAGE.into()).unwrap();
 let tree=parser.parse("class Demo {}",None).unwrap();let node=tree.root_node();
 for mask in 0..32usize{
  let mut c=Class{name:"Demo".into(),written:"Demo",node,place:Place{file:0,class:Some(0)},interface:false,main:false,
   mixin:false,extends:false,open:false,methods:BTreeMap::new(),fields:BTreeMap::new(),declared:BTreeMap::new(),constants:vec![]};
  for (i,k) in keys.iter().enumerate().take(5){if (mask>>i)&1==1{c.methods.insert(*k,if i%2==0{vec![node]}else{vec![]});}}
  println!("{}",json!(keys.iter().map(|k|c.has_method(k)).collect::<Vec<_>>()));
 }
}
fn run_written(){
'''
cuts=[(0,0,0),(1,2,3),(5,5,5),(9,0,2),(0,9,1),(2,1,9),(4,4,4),(7,7,7),(1,0,6),(0,5,4),(3,0,3)]
for cut in cuts:
    src+='''{let mut w=Written{converted:(0..5).map(|i|(i,i+10)).collect(),kept:(0..4).map(|i|(i,i..i+1)).collect(),
      used:(0..3).map(|i|Used(Item::Method(i))).collect(),listeners:vec![(99,99)],given:vec![(88,88)]};
      let before=w.len();w.cut('''+str(cut).replace(' ','')+''');println!("{}",json!([before,w.len(),w.converted,w.kept.iter().map(|(i,r)|(*i,r.start,r.end)).collect::<Vec<_>>(),w.used.iter().map(|v|match v.0{Item::Method(i)=>i,_=>panic!()}).collect::<Vec<_>>()]));assert_eq!(w.listeners,vec![(99,99)]);assert_eq!(w.given,vec![(88,88)]);}\n'''
src+='''}
pub fn run(){
 static KEYS:&[&str]=&['''+','.join(lit(k) for k in keys)+'''];
 run_frame(KEYS);run_config(KEYS);run_state(KEYS);run_class(KEYS);run_written();
}
}}\nfn main(){convert::fixture::run()}\n'''
r=w/'rust';(r/'src').mkdir(parents=True);(r/'src/main.rs').write_text(src)
lock=a.upstream.resolve()/'Cargo.lock';(r/'Cargo.lock').write_bytes(lock.read_bytes())
pkg={v['name']:v['version'] for v in tomllib.loads(lock.read_text())['package']}
(r/'Cargo.toml').write_text('[package]\nname="projection-proof"\nversion="0.1.0"\nedition="2024"\n[dependencies]\n'+'\n'.join(f'{n}="={pkg[n]}"' for n in ('tree-sitter','tree-sitter-java','serde_json'))+'\n')
# New standalone root package requires lock normalization, but every actual
# dependency version is pinned to the original lock and offline.
target=(a.rust_target or (w/'rust-target')).resolve()
run([a.cargo.resolve(),'build','--offline','--quiet','--target-dir',target],cwd=r)
raw=run([target/'debug/projection-proof']).stdout.splitlines()
oracle=iter(map(json.loads,raw));checks=0;tests=['namespace proof','pub fn main(){}'];receipt={}
# Frame adapters: fields in emitted function ordering, persistent map state
# across actual operations and exact relative row checks after every call.
tests.append('test "actual Frame projection state" {')
fields={'configs':'u64','keys':'str','kinds':'str','locals':'str','roles':'str','types':'str','wide':'bool'}
for f,t in fields.items():tests.append(f'let {f}=std.BTreeMap.new<str,{t}>()')
tests.append('let moved=std.BTreeSet.new<str>()')
for i,k in enumerate(keys[:5]):
    for f,v in {'configs':u(i),'keys':sv(f'key{i}'),'kinds':sv('String'),'locals':sv(f'local{i}'),'roles':sv('Client'),'types':sv(f'type{i}'),'wide':bools(i%2==0)}.items():
        tests.append(f'{f}.insert({sv(k)},{v})')
    if i%2==0:tests.append(f'let _=moved.insert({sv(k)})')
def frame_snapshot(got):
    global checks
    for key,row in zip(keys,got):
        for f,v in zip(('configs','keys','kinds','locals','moved','roles','types','wide'),row):
            if f=='moved':tests.append(f'assert moved.contains({sv(key)})=={bools(v)}')
            else:
                exp=opt(None if v is None else u(v) if f=='configs' else bools(v) if f=='wide' else sv(v))
                tests.append(f'assert {f}.get_cloned({sv(key)})=={exp}')
            checks+=1
first=next(oracle);frame_snapshot(first);receipt['frame']=[{'initial':first}]
for op in ops:
    if op[0]=='forget':
        tests.append('proof.forget.forget(mut configs,mut keys,mut kinds,mut locals,mut moved,mut roles,mut types,mut wide,'+sv(keys[op[1]])+')')
    else:
        _,i,v,k,m=op;tests.append('proof.declare.declare(mut kinds,mut locals,mut moved,'+sv(keys[i])+','+sv(v)+','+optstr(k)+','+bools(m)+')')
    got=next(oracle);frame_snapshot(got);receipt['frame'].append({'operation':op,'rust_snapshot':got})
tests.append('}')
# Config entries' generic test payload has precisely the observed original
# fixture fields; the real original Rust Entry was fully compiled above.
tests.append('struct EntryProbe {at:u64,label:str,java:str}')
receipt['config']=[]
for mask in range(32):
    got=next(oracle);receipt['config'].append(got)
    tests.append(f'test "Config projection {mask}" {{let options=std.BTreeMap.new<(u64,str),EntryProbe>();let classes=std.BTreeSet.new<u64>()')
    for i,k in enumerate(keys[:5]):
        if mask>>i&1:
            tests.append(f'options.insert(({u(i)},{sv(k)}),EntryProbe{{at:{u(i)},label:{sv(f"label{i}")},java:{sv(f"Java.{i}")}}});let _=classes.insert({u(i)})')
    tests.append(f'assert proof.cfg_any.any(options)=={bools(got[0])}');checks+=1
    for i,v in enumerate(got[1]):
        tests.append(f'assert proof.cfg_has.has(classes,{u(i)})=={bools(v)}');checks+=1
    for i,v in enumerate(got[2]):
        call=f'proof.cfg_option.option(options,({u(i)},{sv(keys[i])}))'
        if v is None:tests.append(f'assert {call} is .None');checks+=1
        else:
            tests.append(f'let .Some(entry{i})={call} else{{assert false;return}}')
            tests.append(f'assert entry{i}.at=={u(v[0])}&&entry{i}.label=={sv(v[1])}&&entry{i}.java=={sv(v[2])}');checks+=3
    tests.append('}')
# State's concrete Variable layout is generated from the real struct;
# namespaces intentionally isolate the three standalone draft types.
tests.append('test "State projection views and clear" {')
for mod in ('variable','cast','giveup'):
    tests.append(f'let map_{mod}=std.BTreeMap.new<(u64,str),proof.{mod}.Variable>()')
tests.append('let constants=std.BTreeMap.new<(u64,str),(str,Option<str>)>()')
for i,k in enumerate(keys[:5]):
    for mod in ('variable','cast','giveup'):
        ty=['AtomicI32','AtomicI64','AtomicBool'][i%3]
        tests.append(f'map_{mod}.insert(({u(i)},{sv(k)}),proof.{mod}.Variable{{rust:{sv(f"R{i}")},ty:{sv(ty)},initial:{sv(str(i))},java:{sv(f"J.{i}")}}})')
    tests.append(f'constants.insert(({u(i)},{sv(k)}),({sv(f"C{i}")},{optstr("Fraction" if i%2==0 else None)}))')
receipt['state']=[]
for phase in (0,1):
    got=next(oracle);receipt['state'].append(got)
    if phase:
        tests.append('proof.giveup.give_up(mut map_giveup)')
        tests.append('assert map_giveup.is_empty()');checks+=1
    tests.append(f'assert constants.len()=={u(got[1])}');checks+=1
    for i,row in enumerate(got[2]):
        key=f'({u(i)},{sv(keys[i])})';v,cast,const=row
        if not phase:
            if v is None:tests.append(f'assert proof.variable.variable(map_variable,{key}) is .None')
            else:tests.append(f'let .Some(v{i})=proof.variable.variable(map_variable,{key}) else{{assert false;return}};assert v{i}=={sv(v)}')
            tests.append(f'assert proof.cast.cast(map_cast,{key})=={optstr(cast)}');checks+=2
        if const is None:tests.append(f'assert proof.constant.constant(constants,{key}) is .None');checks+=1
        else:
            tests.append(f'let .Some(c{phase}_{i})=proof.constant.constant(constants,{key}) else{{assert false;return}};assert c{phase}_{i}.0=={sv(const[0])}&&c{phase}_{i}.1=={optstr(const[1])}');checks+=2
tests.append('}')
# Real tree-sitter Node payload is opaque; fixture payload ID suffices because
# has_method only observes key presence. Even empty method vectors count.
receipt['class']=[]
for mask in range(32):
    got=next(oracle);receipt['class'].append(got)
    tests.append(f'test "Class map membership {mask}"{{let methods=std.BTreeMap.new<str,Vec<u64>>()')
    for i,k in enumerate(keys[:5]):
        if mask>>i&1:tests.append(f'methods.insert({sv(k)},'+('[7u64]' if i%2==0 else '[]')+')')
    for i,v in enumerate(got):tests.append(f'assert proof.method.has_method(methods,{sv(keys[i])})=={bools(v)}');checks+=1
    tests.append('}')
receipt['written']=[]
for i,cut in enumerate(cuts):
    got=next(oracle);receipt['written'].append({'cut':cut,'rust_result':got})
    tests.append(f'test "Written rollback {i}"{{let converted:Vec<(u64,u64)>=[(0u64,10u64),(1u64,11u64),(2u64,12u64),(3u64,13u64),(4u64,14u64)];let kept:Vec<(u64,(u64,u64))>=[(0u64,(0u64,1u64)),(1u64,(1u64,2u64)),(2u64,(2u64,3u64)),(3u64,(3u64,4u64))];let used:Vec<u64>=[0u64,1u64,2u64]')
    tests.append('assert proof.length.len(converted,kept,used)==('+','.join(map(u,got[0]))+')')
    tests.append('proof.cut.cut(mut converted,mut kept,mut used,('+','.join(map(u,cut))+'))')
    tests.append('assert proof.length.len(converted,kept,used)==('+','.join(map(u,got[1]))+')');checks+=2
    tests.append('assert converted==['+','.join(f'({u(x)},{u(y)})' for x,y in got[2])+']')
    tests.append('assert kept==['+','.join(f'({u(x)},({u(y)},{u(z)}))' for x,y,z in got[3])+']')
    tests.append('assert used==['+','.join(map(u,got[4]))+']');checks+=3
    tests.append('}')
assert next(oracle,None) is None
(b/'main.blood').write_text('\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
receipts=[]
for cmd in (['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']):
    result=run([a.blood.resolve(),*cmd],cwd=b);receipts.append({'command':cmd,'stdout':result.stdout,'stderr':result.stderr});print(result.stdout.strip(),flush=True)
assert all((b/(mod+'.blood')).read_text()==record['draft']['blood'] for mod,record in records.items())
out={'scope':'Exact original owner structs and methods compiled with original tree-sitter; Blood field-projection adapters preserve observed field state and borrowed values. Opaque test payloads represent corresponding fixture values, not arbitrary production type implementations.',
     'records':records,'original_type_declarations':type_records,'cases':receipt,'observed_assertions':checks,
     'checks':receipts,'rust_output_sha256':hashlib.sha256('\n'.join(raw).encode()).hexdigest()}
(w/'results.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
print('exact original-derived comparison assertions',checks,'across',len(records),'projection adapters')
