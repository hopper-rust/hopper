#!/usr/bin/env python3
"""Compile real original Writer context and differential-test receiver-free typed adapters."""
import argparse, hashlib, json, os, random, shutil, subprocess
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
for k in ('assistant','upstream','blood','cargo','out'):p.add_argument('--'+k,type=Path,required=True)
p.add_argument('--target',type=Path)
a=p.parse_args();w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
def run(argv,**kw):
    r=subprocess.run([str(x) for x in argv],capture_output=True,text=True,timeout=360,**kw)
    if r.returncode:raise RuntimeError(r.stdout[-5000:]+'\n'+r.stderr[-10000:])
    return r
def lit(s,blood=False):
    return '"'+''.join('\\'+c if c in ('"','\\') else '\\u{'+format(ord(c),'x')+'}' if ord(c)<32 or ord(c)>=127 else '$$' if blood and c=='$' else c for c in s)+'"'
names=['is_id','id','place','same_game','game_field','cast','writer_path','class_place']
records={};sources={}
for name in names:
    path='core/src/convert/own.rs' if name=='class_place' else 'core/src/convert/classes/'+('writer.rs' if name in ('place','cast','writer_path') else 'game.rs')
    symbol='Class::place' if name=='class_place' else 'Writer::path' if name=='writer_path' else name if name=='is_id' else 'Writer::'+name
    r=json.loads(run([a.assistant,'draft',a.upstream,path,symbol,'proof.m_'+name]).stdout)
    assert r['draft']['status']=='draft' and r['draft'].get('aggregate_evidence'),(name,r['draft']['issues'])
    records[name]=r;(b/('m_'+name+'.blood')).write_text(r['draft']['blood'])
    for ev in r['draft']['aggregate_evidence']:
        k=(ev['path'],ev['symbol']);assert k not in sources or sources[k]==ev['source'];sources[k]=ev['source']
        assert ev['source'] in (a.upstream/ev['path']).read_text(),k
# Full original source workspace, not mocked owner records or copied method
# fragments. Append only test instrumentation in a private checkout.
rust=w/'rust';rust.mkdir()
for f in ('Cargo.toml','Cargo.lock'):shutil.copy2(a.upstream/f,rust/f)
for d in ('core','cli','server','web'):shutil.copytree(a.upstream/d,rust/d,ignore=shutil.ignore_patterns('target','.git'))
writer=rust/'core/src/convert/classes/writer.rs'
writer.write_text(writer.read_text()+'''
#[cfg(test)]
pub(super) fn wave11_private_place(w:&Writer<'_, '_, '_>,e:&Ex)->Res<String>{w.place(e)}
#[cfg(test)]
pub(super) fn wave11_make_ex(code:String,ty:Ty,tight:u8,form:Form,literal:bool)->Ex{Ex{code,ty,tight,form,literal}}
#[cfg(test)]
pub(super) fn wave11_tight(e:&Ex)->u8{e.tight}
#[cfg(test)]
pub(super) fn wave11_private_path(w:&mut Writer<'_, '_, '_>,owned:usize,outside:bool,class:usize)->String{
    let old=w.class;let flag=w.outside;w.class=owned;w.outside=outside;
    let s=w.path(class);w.class=old;w.outside=flag;s
}
''')
game=rust/'core/src/convert/classes/game.rs'
fixture='''
#[cfg(test)]
mod wave11_receiver_context_proof {
use super::*;
use super::super::{All,Info,Shape};
use crate::convert::{parser,own::{Own,Source}};
use std::collections::BTreeSet;
fn enc(s:&str)->String {s.as_bytes().iter().map(|x|format!("{x:02x}")).collect()}
fn ty(t:&Ty)->String {
    use super::super::super::Ty::*;
    match t {
        Byte=>"Byte".into(), Short=>"Short".into(), Int=>"Int".into(), Long=>"Long".into(), Float=>"Float".into(), Double=>"Double".into(), Bool=>"Bool".into(), Str=>"Str".into(), Builder=>"Builder".into(),
        Enum(n)=>format!("Enum({n})"), Value(n)=>format!("Value({n})"),
        List(x)=>format!("List({})",ty(x)),Array(x)=>format!("Array({})",ty(x)),Set(x)=>format!("Set({})",ty(x)),Map(k,v)=>format!("Map({},{})",ty(k),ty(v)),Maybe(x)=>format!("Maybe({})",ty(x)),Game(g)=>format!("Game({g:?})")
    }
}
fn val(x:&Ex)->String{format!("E\\t{}\\t{}\\t{}\\t{:?}\\t{}",enc(&x.code),ty(&x.ty),super::super::writer::wave11_tight(x),x.form,x.literal)}
fn text(x:&str)->String{format!("S\\t{}",enc(x))}
fn rex(x:Res<Ex>)->String{match x{Ok(x)=>val(&x),Err(e)=>format!("R\\t{}",enc(&e))}}
fn rtext(x:Res<String>)->String{match x{Ok(x)=>text(&x),Err(e)=>format!("R\\t{}",enc(&e))}}
fn op(x:Option<Ex>)->String{match x{Some(x)=>val(&x),None=>"N".into()}}
#[test]
fn wave11_context_oracle(){
    let java="class Probe { int value; class Inner {} }";
    let other="class Other {}";
    let files=[Source{path:"Probe.java",text:java,tree:parser().parse(java,None).unwrap()},Source{path:"Other.java",text:other,tree:parser().parse(other,None).unwrap()}];
    let own=Own::new(&files,vec![Default::default(),Default::default()],&BTreeSet::new());
    assert_eq!(own.classes().len(),3);
    let all=All{own:&own,classes:vec![Info{shape:Shape::Object,record:false,whole:false,plain:true,fields:vec![],methods:vec![],values:vec![]}],methods:vec![]};
    let mut w=Writer::new(&all,0,&[]);
    let mut out=String::new();
'''
# serializer's Ty path points to the actual parent classes::Ty.
fixture=fixture.replace('use super::super::super::Ty::*;','use super::super::Ty::*;')
forms=['New','Kept','Lent','Read'];games=['Pos','Chunk','Vec','Direction','Id','Text','Graphics','Pose','Font','Client','Window']
types=['Byte','Short','Int','Long','Float','Double','Bool','Str','Builder','Enum(0)','Value(42)','Enum(18446744073709551615)']+['Game('+g+')' for g in games]+['List(Str)','Array(Int)','Set(Game(Id))','Map(Str,List(Value(9)))','Maybe(Int)','Maybe(Str)','Maybe(Array(Bool))','Maybe(Game(Graphics))','Maybe(Maybe(Map(Enum(1),Set(Short))))']
def parse_ty(s):
    ix=0
    def read():
        nonlocal ix
        st=ix
        while ix<len(s) and s[ix].isalnum():ix+=1
        n=s[st:ix];assert n;children=[]
        if ix<len(s) and s[ix]=='(':
            ix+=1
            while True:
                children.append(read())
                if s[ix]==')':ix+=1;break
                assert s[ix]==',';ix+=1
        return n,children
    t=read();assert ix==len(s);return t
def ty_code(s,ns=None):
    def f(t):
        n,cs=t;q=ns+'.Ty.' if ns else 'Ty::'
        box=lambda k:('Box.new<'+ns+'.Ty>('+f(k)+')') if ns else ('Box::new('+f(k)+')')
        if n in ('Enum','Value'):return q+n+'('+cs[0][0]+('u64' if ns else 'usize')+')'
        if n=='Game':return q+n+'('+((ns+'.Game.') if ns else 'Game::')+cs[0][0]+')'
        if n in ('List','Array','Set','Maybe','Map'):return q+n+'('+','.join(box(k) for k in cs)+')'
        assert not cs;return q+n
    return f(parse_ty(s))
def ex(item,ns=None):
    c,t,tight,form,literal=item;q=ns+'.' if ns else ''
    if ns is None:return 'super::super::writer::wave11_make_ex('+lit(c)+'.into(),'+ty_code(t)+','+str(tight)+',Form::'+form+','+str(literal).lower()+')'
    return q+'Ex{code:'+lit(c,True)+',ty:'+ty_code(t,ns)+',tight:'+str(tight)+'u8,form:'+q+'Form.'+form+',literal:'+str(literal).lower()+'}'
text_values=['','x','!x','(a + b)','a b','(x','x)','\x00\t β💛$','"\\quote{}','a\nb','💛','$name','\r\n','-1','+1','0x7f','128','-128','127','-129','32767','32768','-32768','-32769','2147483647','2147483648','-2147483648','-2147483649','000000000000000000000127','+0001','-0000','+','-',' 1','1 ','1_0','１２','٣','9223372036854775807','9223372036854775808','-9223372036854775808','1.0','1e4','a'*100]
rng=random.Random(0xC07E);ops=[]
def make(i,t=None,c=None):
    return (rng.choice(text_values) if c is None else c,rng.choice(types) if t is None else t,[0,1,14,15,19,20,21,255][i%8],forms[i%4],bool(i//4%2))
for j,t in enumerate(types):
    for i in range(8):
        e=make(i,t,text_values[(j*7+i)%len(text_values)])
        ops.extend([('is_id',[e]),('place',[e]),('id',[e,make(i+3)]),('cast',[e,types[(j+i)%len(types)]])])
for j,g in enumerate(games):
    for i in range(16):
        e=make(i,types[(j+i)%len(types)]);ops.append(('same_game',[g,e,make(i+3)]))
        ops.append(('game_field',[g,e,['font','lineHeight','x','y','z','ZERO','','X','β','foo','position','width','x ','get','Y','id'][i]]))
# all signed width boundary checks and recursive float -> short/byte route
for j,c in enumerate(text_values):
    for t in ('Byte','Short','Int','Long','Float','Double','Str'):
        for dest in ('Byte','Short','Int','Long','Float','Double','Bool'):
            ops.append(('cast',[(c,t,13,forms[j%4],True),dest]))
for old in (0,1,2,127,18446744073709551615):
    for outside in (False,True):
        for desired in (0,1,2,127,18446744073709551615):
            ops.append(('writer_path',[old,outside,desired]))
for cls in range(3):
    for desired in (0,1,2,127,18446744073709551615):
        ops.append(('class_place',[cls,desired]))
def call(name,args,ns=None):
    q=ns+'.' if ns else 'w.'
    if name=='writer_path':
        return q+'path('+str(args[0])+'u64,'+str(args[1]).lower()+','+str(args[2])+'u64)' if ns else 'super::super::writer::wave11_private_path(&mut w,'+str(args[0])+','+str(args[1]).lower()+','+str(args[2])+')'
    if name=='class_place':
        assert ns is None
        return '{let c=&own.classes()['+str(args[0])+'];let x=c.place('+str(args[1])+');format!("P\\t{}\\t{:?}\\t{}\\t{:?}",c.place.file,c.place.class,x.file,x.class)}'

    if name=='is_id':return (ns+'.is_id('+ex(args[0],ns)+')') if ns else 'is_id(&'+ex(args[0])+')'
    ref=lambda e:ex(e,ns) if ns else '&'+ex(e)
    game=lambda g:(ns+'.Game.' if ns else 'Game::')+g
    if name=='place':return q+'place('+ref(args[0])+')' if ns else 'super::super::writer::wave11_private_place(&w,'+ref(args[0])+')'
    if name=='id':return q+'id('+','.join(ref(e) for e in args)+')'
    if name=='same_game':return q+'same_game('+game(args[0])+','+ref(args[1])+','+ref(args[2])+')'
    if name=='game_field':return q+'game_field('+game(args[0])+','+ref(args[1])+','+lit(args[2],bool(ns))+')'
    if name=='cast':return q+'cast('+ref(args[0])+','+('' if ns else '&')+ty_code(args[1],ns)+')'
    raise ValueError(name)
for name,args in ops:
    expr=call(name,args)
    out=expr if name=='class_place' else 'text(&'+expr+')' if name=='writer_path' else 'format!("B\\t{}",'+expr+')' if name=='is_id' else 'rtext('+expr+')' if name=='place' else 'op('+expr+')' if name=='same_game' else 'rex('+expr+')'
    fixture+='out.push_str(&'+out+');out.push(\'\\n\');\n'
fixture+='std::fs::write(std::env::var_os("HOPPER_CONTEXT_PROOF_OUT").unwrap(),out).unwrap();\n}\n}\n'
game.write_text(game.read_text()+fixture)
env=dict(os.environ,HOPPER_CONTEXT_PROOF_OUT=str(w/'oracle.tsv'))
argv=[a.cargo,'test','--offline','--locked','--manifest-path',rust/'Cargo.toml','-p','hopper-core','--features','convert','--lib','wave11_context_oracle','--','--nocapture']
if a.target:env['CARGO_TARGET_DIR']=str(a.target)
proof=run(argv,env=env);print('rust full core oracle passed',flush=True)
oracle=(w/'oracle.tsv').read_text().splitlines();assert len(oracle)==len(ops)
tests=[];cases=[];assertions=0
for idx,((name,args),out) in enumerate(zip(ops,oracle)):
    ns='proof.m_'+name;result=out.split('\t')
    if name=='class_place':
        _,file,old,got_file,new=result
        option=lambda t:'.None' if t=='None' else '.Some('+t.removeprefix('Some(').removesuffix(')')+'u64)'
        expr=ns+'.place('+ns+'.Place{file:'+file+'u64,class:'+option(old)+'},'+str(args[1])+'u64)'
    else:expr=call(name,args,ns)
    if idx%24==0:tests.append('test "writer context '+str(idx//24)+'" {')
    var='v'+str(idx%24);tests.append('    let '+var+'='+expr)
    tag=result[0];expected=out
    if tag=='E':
        _,code,t,tight,form,literal=result;code=bytes.fromhex(code).decode()
        expected=(code,t,int(tight),form,literal=='true')
        tests.append('    let .'+('Some' if name=='same_game' else 'Ok')+'(e'+var+')='+var+' else {assert false;return}')
        var='e'+var
        tests += ['    assert '+var+'.code=='+lit(code,True),'    assert '+var+'.ty=='+ty_code(t,ns),'    assert '+var+'.tight=='+tight+'u8','    assert '+var+'.form=='+ns+'.Form.'+form,'    assert '+var+'.literal=='+literal]
        assertions+=6
    elif tag=='P':
        expected={'actual_input_place':[result[1],result[2]],'result_place':[result[3],result[4]]}
        tests.append('    assert '+var+'.file=='+result[3]+'u64')
        tests.append('    assert '+var+'.class=='+option(result[4]));assertions+=2
    elif tag=='S' and name=='writer_path':
        expected=bytes.fromhex(result[1]).decode();tests.append('    assert '+var+'=='+lit(expected,True));assertions+=1
    elif tag in ('S','R'):
        expected=bytes.fromhex(result[1]).decode();v='.'+('Ok' if tag=='S' else 'Err')
        tests.append('    assert '+var+' is '+v+'(out'+var+') && out'+var+'=='+lit(expected,True));assertions+=1
    elif tag=='N':tests.append('    assert '+var+' is .None');assertions+=1
    elif tag=='B':tests.append('    assert '+var+'=='+result[1]);assertions+=1
    else:raise AssertionError(result)
    cases.append({'method':name,'input':args,'tag':tag,'expected':expected})
    if idx%24==23 or idx==len(ops)-1:tests.append('}')
(b/'main.blood').write_text('namespace proof.main\npub fn main() {}\n'+'\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in [['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']]:
    res=run([a.blood,*cmd],cwd=b);print(cmd,res.stdout.strip(),flush=True);checks.append({'command':cmd,'stdout':res.stdout,'stderr':res.stderr})
(w/'results.json').write_text(json.dumps({'records':records,'original_sources':[{'path':f,'symbol':n,'source':s} for (f,n),s in sources.items()],'scope':'Full original core crate compiled with exact original owner and dependencies; only private test fixture appended.','oracle_cargo_stdout':proof.stdout,'cases':cases,'comparison_vectors':len(ops),'observed_assertions':assertions,'checks':checks,'oracle_sha256':hashlib.sha256((w/'oracle.tsv').read_bytes()).hexdigest()},ensure_ascii=False,separators=(',',':'))+'\n')
print('vectors',len(ops),'assertions',assertions)
