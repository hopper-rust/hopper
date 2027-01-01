#!/usr/bin/env python3
"""Compile full original retained Writer coercion graph and differential-test actual generated adapters."""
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
names=['is_changed_text','as_type','give','pair','fractions','numbers']
records={};sources={}
for name in names:
    path='core/src/convert/classes/'+('game.rs' if name in ('fractions','numbers') else 'writer.rs')
    r=json.loads(run([a.assistant,'draft',a.upstream,path,'Writer::'+name,'proof.m_'+name]).stdout)
    assert r['draft']['status']=='draft' and r['draft'].get('aggregate_evidence'),(name,r['draft']['issues'])
    records[name]=r;(b/('m_'+name+'.blood')).write_text(r['draft']['blood'])
    for ev in r['draft']['aggregate_evidence']:
        k=(ev['path'],ev['symbol']);assert k not in sources or sources[k]==ev['source'];sources[k]=ev['source']
        assert ev['source'] in (a.upstream/ev['path']).read_text(),k
rust=w/'rust';rust.mkdir()
for f in ('Cargo.toml','Cargo.lock'):shutil.copy2(a.upstream/f,rust/f)
for d in ('core','cli','server','web'):shutil.copytree(a.upstream/d,rust/d,ignore=shutil.ignore_patterns('target','.git'))
writer=rust/'core/src/convert/classes/writer.rs'
writer.write_text(writer.read_text()+'''
#[cfg(test)]
pub(super) fn wave12_make_ex(code:String,ty:Ty,tight:u8,form:Form,literal:bool)->Ex{Ex{code,ty,tight,form,literal}}
#[cfg(test)]
pub(super) fn wave12_tight(e:&Ex)->u8{e.tight}
#[cfg(test)]
pub(super) fn wave12_changed(w:&Writer<'_, '_, '_>,e:&Ex)->bool{w.is_changed_text(e)}
#[cfg(test)]
pub(super) fn wave12_pair(w:&Writer<'_, '_, '_>,a:&Ex,b:&Ex,t:&Ty)->Res<(Ex,Ex)>{w.pair(a,b,t)}
#[cfg(test)]
pub(super) fn wave12_context<'t>(w:&mut Writer<'_, '_, 't>,entries:&[(&'t str,&str)],changed:&[&'t str]){
    w.vars.clear();w.changed.clear();
    for (i,(n,rust)) in entries.iter().enumerate(){
        w.vars.insert(*n,Var{rust:(*rust).into(),ty:if i%2==0{Ty::Game(Game::Text)}else{Ty::Bool},form:if i%2==0{Form::Kept}else{Form::Read},there:i%2==1});
    }
    w.changed.extend(changed.iter().copied());
}
''')
game=rust/'core/src/convert/classes/game.rs'
fixture='''
#[cfg(test)]
mod wave12_coercion_proof {
use super::*;
use super::super::{All,Info,Shape};
use crate::convert::{parser,own::{Own,Source}};
use std::collections::BTreeSet;
use super::super::writer::{wave12_make_ex,wave12_tight,wave12_changed,wave12_pair,wave12_context};
fn enc(s:&str)->String {s.as_bytes().iter().map(|x|format!("{x:02x}")).collect()}
fn ty(t:&Ty)->String {
    use super::super::Ty::*;
    match t {
        Byte=>"Byte".into(),Short=>"Short".into(),Int=>"Int".into(),Long=>"Long".into(),Float=>"Float".into(),Double=>"Double".into(),Bool=>"Bool".into(),Str=>"Str".into(),Builder=>"Builder".into(),
        Enum(n)=>format!("Enum({n})"),Value(n)=>format!("Value({n})"),
        List(x)=>format!("List({})",ty(x)),Array(x)=>format!("Array({})",ty(x)),Set(x)=>format!("Set({})",ty(x)),Map(k,v)=>format!("Map({},{})",ty(k),ty(v)),Maybe(x)=>format!("Maybe({})",ty(x)),Game(g)=>format!("Game({g:?})")
    }
}
fn val(x:&Ex)->String{format!("{}\\t{}\\t{}\\t{:?}\\t{}",enc(&x.code),ty(&x.ty),wave12_tight(x),x.form,x.literal)}
fn rex(x:Res<Ex>)->String{match x{Ok(x)=>format!("E\\t{}",val(&x)),Err(e)=>format!("R\\t{}",enc(&e))}}
fn rtext(x:Res<String>)->String{match x{Ok(x)=>format!("S\\t{}",enc(&x)),Err(e)=>format!("R\\t{}",enc(&e))}}
fn pair(x:Res<(Ex,Ex)>)->String{match x{Ok((x,y))=>format!("P\\t{}\\t{}",val(&x),val(&y)),Err(e)=>format!("R\\t{}",enc(&e))}}
#[test]
fn wave12_coercion_oracle(){
    let data:serde_json::Value=serde_json::from_str(include_str!("wave12-inputs.json")).unwrap();
    let java="class Probe { int f; }";
    let files=[Source{path:"Probe.java",text:java,tree:parser().parse(java,None).unwrap()}];
    let own=Own::new(&files,vec![Default::default()],&BTreeSet::new());
    let all=All{own:&own,classes:vec![Info{shape:Shape::Object,record:false,whole:false,plain:true,fields:vec![],methods:vec![],values:vec![]}],methods:vec![]};
    let mut w=Writer::new(&all,0,&[]);
    let mut out=String::new();
'''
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
    if ns is None:return 'wave12_make_ex('+lit(c)+'.into(),'+ty_code(t)+','+str(tight)+',Form::'+form+','+str(literal).lower()+')'
    return q+'Ex{code:'+lit(c,True)+',ty:'+ty_code(t,ns)+',tight:'+str(tight)+'u8,form:'+q+'Form.'+form+',literal:'+str(literal).lower()+'}'

contexts=[
 ([],[]),
 ([("alpha","x"),("beta","different"),("ζ","shared")],["alpha","unknown"]),
 ([("alpha","x"),("beta","different"),("ζ","shared")],["beta","unknown"]),
 ([("a","shared"),("z","shared"),("m","different")],["z"]),
 ([("",""),("é","x"),("😀","$name")],["","😀"]),
]
text=['','x','shared','different','$name','!value','(a+b)','-1','+1','127','128','-128','-129','32768','-32769','2147483648','0xFF','1.5','1e2','\x00	β💛','"'+'\\'+'quote','a\nb',' 1','１','-','00000127']
rng=random.Random(0xA512)
ops=[]
def make(i,t=None,c=None):
    return (rng.choice(text) if c is None else c,rng.choice(types) if t is None else t,[0,1,14,15,19,20,21,255][i%8],forms[i%4],bool(i//4%2))
for j,t in enumerate(types):
    for i in range(8):
        c=(i+j)%len(contexts)
        e=make(i,t,['x','shared','different','','$name','!value','1','β'][i])
        ops.append(('is_changed_text',c,[e]))
        ops.append(('give',c,[e,types[(j*3+i)%len(types)]]))
for j,t in enumerate(types):
    for k,dest in enumerate(types):
        c=(j+k)%len(contexts);i=(j*5+k)%8
        e=make(i,t,text[(j*7+k)%len(text)])
        ops.append(('as_type',c,[e,dest]))
        if (j+k)%3==0:ops.append(('pair',c,[e,make(i+3),dest]))
for c,ctx in enumerate(contexts):
    for form in forms:
        for code in ('x','shared','different','','$name','β'):
            e=(code,'Game(Text)',20,form,False)
            ops.extend([('is_changed_text',c,[e]),('as_type',c,[e,'Game(Text)']),('give',c,[e,'Game(Text)']),('pair',c,[e,make(2,'Game(Text)',code),'Game(Text)'])])
    for i in range(56):
        values=[make(i+j,['Byte','Short','Int','Long','Float','Double','Bool','Str','Game(Text)','Maybe(Int)'][(i+j*3)%10]) for j in range(i%7)]
        if i%3==0:values=[make(j,'Int',str(j)) for j in range(i%7)]
        ops.extend([('fractions',c,[values]),('numbers',c,[values])])
def context_code(c):
    entries,changed=contexts[c]
    return 'wave12_context(&mut w,&['+','.join('('+lit(n)+','+lit(v)+')' for n,v in entries)+'],&['+','.join(lit(x) for x in changed)+']);'
def rc(name,args):
    ref=lambda e:'&'+ex(e)
    if name=='is_changed_text':return 'format!("B\\t{}",wave12_changed(&w,'+ref(args[0])+'))'
    if name=='as_type':return 'rex(w.as_type('+ref(args[0])+',&'+ty_code(args[1])+'))'
    if name=='give':return 'rtext(w.give('+ref(args[0])+',&'+ty_code(args[1])+'))'
    if name=='pair':return 'pair(wave12_pair(&w,'+ref(args[0])+','+ref(args[1])+',&'+ty_code(args[2])+'))'
    return 'rtext(w.'+name+'(&['+','.join(ex(e) for e in args[0])+']))'
# Use a data table, not thousands of expanded Rust expressions: compile
# the exact original full crate once with a small independent fixture driver.
def encoded_ex(e):
    code,t,tight,form,literal=e;return (code,parse_ty(t),tight,form,literal)
encoded=[]
for n,c,args in ops:
    if n=='is_changed_text':a1=[encoded_ex(args[0])]
    elif n in ('as_type','give'):a1=[encoded_ex(args[0]),parse_ty(args[1])]
    elif n=='pair':a1=[encoded_ex(args[0]),encoded_ex(args[1]),parse_ty(args[2])]
    else:a1=[[encoded_ex(e) for e in args[0]]]
    encoded.append([n,c,a1])
(game.parent/'wave12-inputs.json').write_text(json.dumps({'contexts':contexts,'ops':encoded},ensure_ascii=False))
fixture+=r"""
    fn decode_ty(v:&serde_json::Value)->Ty{
        let n=v[0].as_str().unwrap();let cs=v[1].as_array().unwrap();
        let b=|i:usize|Box::new(decode_ty(&cs[i]));
        match n{
            "Byte"=>Ty::Byte,"Short"=>Ty::Short,"Int"=>Ty::Int,"Long"=>Ty::Long,"Float"=>Ty::Float,"Double"=>Ty::Double,"Bool"=>Ty::Bool,"Str"=>Ty::Str,"Builder"=>Ty::Builder,
            "Enum"=>Ty::Enum(cs[0][0].as_str().unwrap().parse().unwrap()),"Value"=>Ty::Value(cs[0][0].as_str().unwrap().parse().unwrap()),
            "List"=>Ty::List(b(0)),"Array"=>Ty::Array(b(0)),"Set"=>Ty::Set(b(0)),"Map"=>Ty::Map(b(0),b(1)),"Maybe"=>Ty::Maybe(b(0)),
            "Game"=>Ty::Game(match cs[0][0].as_str().unwrap(){
                "Pos"=>Game::Pos,"Chunk"=>Game::Chunk,"Vec"=>Game::Vec,"Direction"=>Game::Direction,"Id"=>Game::Id,"Text"=>Game::Text,"Graphics"=>Game::Graphics,"Pose"=>Game::Pose,"Font"=>Game::Font,"Client"=>Game::Client,"Window"=>Game::Window,_=>panic!("unknown game")
            }),_=>panic!("unknown type")
        }
    }
    fn decode_ex(v:&serde_json::Value)->Ex{
        wave12_make_ex(v[0].as_str().unwrap().into(),decode_ty(&v[1]),v[2].as_u64().unwrap() as u8,match v[3].as_str().unwrap(){
            "New"=>Form::New,"Lent"=>Form::Lent,"Kept"=>Form::Kept,"Read"=>Form::Read,_=>panic!("unknown form")
        },v[4].as_bool().unwrap())
    }
    for op in data["ops"].as_array().unwrap(){
        let ctx=&data["contexts"][op[1].as_u64().unwrap() as usize];
        let entries=ctx[0].as_array().unwrap().iter().map(|v|(v[0].as_str().unwrap(),v[1].as_str().unwrap())).collect::<std::vec::Vec<_>>();
        let changed=ctx[1].as_array().unwrap().iter().map(|v|v.as_str().unwrap()).collect::<std::vec::Vec<_>>();
        wave12_context(&mut w,&entries,&changed);
        let args=op[2].as_array().unwrap();
        let got=match op[0].as_str().unwrap(){
            "is_changed_text"=>format!("B\t{}",wave12_changed(&w,&decode_ex(&args[0]))),
            "as_type"=>rex(w.as_type(&decode_ex(&args[0]),&decode_ty(&args[1]))),
            "give"=>rtext(w.give(&decode_ex(&args[0]),&decode_ty(&args[1]))),
            "pair"=>pair(wave12_pair(&w,&decode_ex(&args[0]),&decode_ex(&args[1]),&decode_ty(&args[2]))),
            "fractions"|"numbers"=>{
                let vals=args[0].as_array().unwrap().iter().map(decode_ex).collect::<std::vec::Vec<_>>();
                if op[0].as_str().unwrap()=="fractions"{rtext(w.fractions(&vals))}else{rtext(w.numbers(&vals))}
            },_=>panic!("unknown op")
        };
        out.push_str(&got);out.push('\n');
    }
    std::fs::write(std::env::var_os("HOPPER_CONTEXT_PROOF_OUT").unwrap(),out).unwrap();
}
}
"""
game.write_text(game.read_text()+fixture)
env=dict(os.environ,HOPPER_CONTEXT_PROOF_OUT=str(w/'oracle.tsv'))
argv=[a.cargo,'test','--offline','--locked','--manifest-path',rust/'Cargo.toml','-p','hopper-core','--features','convert','--lib','wave12_coercion_oracle','--','--nocapture']
if a.target:env['CARGO_TARGET_DIR']=str(a.target)
proof=run(argv,env=env);print('full original core coercion oracle passed',flush=True)
oracle=(w/'oracle.tsv').read_text().splitlines();assert len(oracle)==len(ops)
tests=[];cases=[];assertions=0
# Explicit original state fixture for each generated namespace; no borrowed
# payload or type is replaced with a fake scalar.
for name in names:
    ns='proof.m_'+name
    tests.append('priv fn context_'+name+'(c:u64)->(std.BTreeSet<str>,std.BTreeMap<str,'+ns+'.Var>){')
    tests.append('let changed=std.BTreeSet.new<str>();let vars=std.BTreeMap.new<str,'+ns+'.Var>()')
    for i,(entries,changed) in enumerate(contexts):
        tests.append('if c=='+str(i)+'u64{')
        for k in changed:tests.append('changed.insert('+lit(k,True)+')')
        for j,(k,v) in enumerate(entries):
            ty='Game(Text)' if j%2==0 else 'Bool'
            tests.append('vars.insert('+lit(k,True)+','+ns+'.Var{rust:'+lit(v,True)+',ty:'+ty_code(ty,ns)+',form:'+ns+'.Form.'+('Kept' if j%2==0 else 'Read')+',there:'+str(j%2==1).lower()+'})')
        tests.append('}')
    tests.append('(changed,vars)}')
def bc(name,c,args,var):
    ns='proof.m_'+name;q=ns+'.'+name
    base='    let (changed'+var+',vars'+var+')=context_'+name+'('+str(c)+'u64)'
    a=['changed'+var,'vars'+var]
    if name=='is_changed_text':a+=[ex(args[0],ns)]
    elif name in ('as_type','give'):a+=[ex(args[0],ns),ty_code(args[1],ns)]
    elif name=='pair':a+=[ex(args[0],ns),ex(args[1],ns),ty_code(args[2],ns)]
    else:
        seq='items'+var
        base+='\n    let '+seq+':Vec<'+ns+'.Ex>=['+','.join(ex(e,ns) for e in args[0])+']'
        a+=[seq]
    return base+'\n    let '+var+'='+q+'('+','.join(a)+')'
def val_assert(var,fields,ns):
    code,t,tight,form,literal=fields;code=bytes.fromhex(code).decode()
    return [['    assert '+var+'.code=='+lit(code,True),'    assert '+var+'.ty=='+ty_code(t,ns),'    assert '+var+'.tight=='+tight+'u8','    assert '+var+'.form=='+ns+'.Form.'+form,'    assert '+var+'.literal=='+literal],(code,t,int(tight),form,literal=='true')]
for idx,((name,c,args),out) in enumerate(zip(ops,oracle)):
    ns='proof.m_'+name;result=out.split('\t');tag=result[0]
    if idx%24==0:tests.append('test "coercion '+str(idx//24)+'" {')
    var='v'+str(idx%24);tests.append(bc(name,c,args,var))
    if tag=='E':
        tests.append('    let .Ok(e'+var+')='+var+' else {assert false;return}')
        add,expected=val_assert('e'+var,result[1:],ns);tests+=add;assertions+=6
    elif tag=='P':
        tests.append('    let .Ok(pair'+var+')='+var+' else {assert false;return}')
        tests.append('    let (left'+var+',right'+var+')=pair'+var)
        la,x=val_assert('left'+var,result[1:6],ns);ra,y=val_assert('right'+var,result[6:],ns);tests+=la+ra;expected=(x,y);assertions+=11
    elif tag in ('S','R'):
        expected=bytes.fromhex(result[1]).decode();v='.'+('Ok' if tag=='S' else 'Err')
        tests.append('    assert '+var+' is '+v+'(out'+var+') && out'+var+'=='+lit(expected,True));assertions+=1
    elif tag=='B':expected=result[1]=='true';tests.append('    assert '+var+'=='+result[1]);assertions+=1
    else:raise AssertionError(result)
    cases.append({'method':name,'context':c,'input':args,'tag':tag,'expected':expected})
    if idx%24==23 or idx==len(ops)-1:tests.append('}')
(b/'main.blood').write_text('namespace proof.main\npub fn main() {}\n'+'\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in [['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']]:
    res=run([a.blood,*cmd],cwd=b);print(cmd,res.stdout.strip(),flush=True);checks.append({'command':cmd,'stdout':res.stdout,'stderr':res.stderr})
(w/'results.json').write_text(json.dumps({'records':records,'original_sources':[{'path':f,'symbol':n,'source':s} for (f,n),s in sources.items()],'scope':'Full original core crate and Writer with actual typed Vars and changed context; only private test wrappers appended.','contexts':contexts,'oracle_cargo_stdout':proof.stdout,'cases':cases,'comparison_vectors':len(ops),'observed_assertions':assertions,'checks':checks,'oracle_sha256':hashlib.sha256((w/'oracle.tsv').read_bytes()).hexdigest()},ensure_ascii=False,separators=(',',':'))+'\n')
print('vectors',len(ops),'assertions',assertions)
