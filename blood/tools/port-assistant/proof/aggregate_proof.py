#!/usr/bin/env python3
"""Differential proof of closed aggregate drafts against exact original Ex/Ty/Game."""
import argparse, hashlib, json, random, subprocess
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
for k in ('assistant','upstream','blood','rustc','out'):p.add_argument('--'+k,type=Path,required=True)
a=p.parse_args();w=a.out.resolve();w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir()
def run(argv,**kw):
    r=subprocess.run([str(x) for x in argv],capture_output=True,text=True,timeout=300,**kw)
    if r.returncode:raise RuntimeError(r.stdout[-5000:]+'\n'+r.stderr[-8000:])
    return r
def lit(s,blood=False):
    return '"'+''.join('\\'+c if c in ('"','\\') else '\\u{'+format(ord(c),'x')+'}' if ord(c)<32 or ord(c)>=127 else '$$' if blood and c=='$' else c for c in s)+'"'
names=['new','atom','number','form','known','at','typed','object','method','then','there','lent','key']
records={};sources={}
for name in names:
    r=json.loads(run([a.assistant,'draft',a.upstream,'core/src/convert/classes/writer.rs','Ex::'+name,'proof.m_'+name]).stdout)
    assert r['draft']['status']=='draft' and r['draft'].get('aggregate_evidence'),(name,r['draft']['issues'])
    records[name]=r
    (b/('m_'+name+'.blood')).write_text(r['draft']['blood'])
    for ev in r['draft']['aggregate_evidence']:
        k=(ev['path'],ev['symbol'])
        assert k not in sources or sources[k]==ev['source'];sources[k]=ev['source']
def src(path,symbol):return sources[('core/src/convert/'+path,symbol)]
def members(path,owner):return '\n'.join(s for (f,n),s in sources.items() if f=='core/src/convert/'+path and n.startswith(owner+'::'))
# These exact constant and import declarations are dependencies of the exact
# original method bodies; copy source lines verbatim from pinned file.
writer=(a.upstream/'core/src/convert/classes/writer.rs').read_text()
classes=(a.upstream/'core/src/convert/classes.rs').read_text()
game=(a.upstream/'core/src/convert/classes/game.rs').read_text()
constants='\n'.join(line for line in writer.splitlines() if line.startswith('const ATOM:') or line.startswith('const UNARY:') or line.startswith('const LOOSE:'))
ty_import=next(l for l in classes.splitlines() if l.startswith('use Ty::{'))
game_import=next(l for l in game.splitlines() if l.startswith('use Game::{'))
# Writer uses variants through its parent's explicit import. Include exactly
# the used imports from that namespace, not unrelated AST/compiler owners.
original='mod convert { pub mod classes {\nmod game {\n'+src('classes/game.rs','Game')+'\n'+game_import+'\nimpl Game {\n'+members('classes/game.rs','Game')+'\n}}\n'
original+='use game::Game;\n'+src('classes.rs','Ty')+'\n'+ty_import+'\nimpl Ty {\n'+members('classes.rs','Ty')+'\n}\n'+src('classes.rs','link')+'\n'
original+='pub mod writer {\nuse super::{Ty,Int,Double,Maybe,Str,List,Array};\n'+constants+'\n'+src('classes/writer.rs','Ex')+'\n'+src('classes/writer.rs','Form')+'\nimpl Ex {\n'+members('classes/writer.rs','Ex')+'\n}\n'
# Independent serialization of actual Rust type values. This only encodes
# enum/struct state for comparison and never computes expected Ex semantics.
original+='''
fn enc(s:&str)->String { s.as_bytes().iter().map(|x|format!("{x:02x}")).collect() }
fn ty(t:&Ty)->String {
    use super::Ty::*;
    match t {
        Byte=>"Byte".into(), Short=>"Short".into(), Int=>"Int".into(), Long=>"Long".into(), Float=>"Float".into(), Double=>"Double".into(), Bool=>"Bool".into(), Str=>"Str".into(), Builder=>"Builder".into(),
        Enum(n)=>format!("Enum({n})"), Value(n)=>format!("Value({n})"),
        List(x)=>format!("List({})",ty(x)),Array(x)=>format!("Array({})",ty(x)),Set(x)=>format!("Set({})",ty(x)),Map(k,v)=>format!("Map({},{})",ty(k),ty(v)),Maybe(x)=>format!("Maybe({})",ty(x)),Game(g)=>format!("Game({g:?})")
    }
}
fn val(x:&Ex) { println!("E\\t{}\\t{}\\t{}\\t{:?}\\t{}",enc(&x.code),ty(&x.ty),x.tight,x.form,x.literal); }
fn text(x:&str){println!("S\\t{}",enc(x));}
pub fn cases() {
'''
rng=random.Random(0xA66E)
types=['Byte','Short','Int','Long','Float','Double','Bool','Str','Builder','Enum(0)','Value(42)','Enum(18446744073709551615)']
types+=['Game('+k+')' for k in ['Pos','Chunk','Vec','Direction','Id','Text','Graphics','Pose','Font','Client','Window']]
types+=['List(Str)','Array(Int)','Set(Game(Id))','Map(Str,List(Value(9)))','Maybe(Int)','Maybe(Str)','Maybe(Array(Bool))','Maybe(Game(Graphics))','Maybe(Maybe(Map(Enum(1),Set(Short))))']
def parse_ty(s):
    # fixture encoding is closed, not arbitrary code evaluation.
    ix=0
    def read():
        nonlocal ix
        st=ix
        while ix<len(s) and s[ix].isalnum():ix+=1
        n=s[st:ix];assert n
        children=[]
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
        n,cs=t
        q=ns+'.Ty.' if ns else 'Ty::'
        box=lambda k:('Box.new<'+ns+'.Ty>('+f(k)+')') if ns else ('Box::new('+f(k)+')')
        if n in ('Enum','Value'):return q+n+'('+cs[0][0]+('u64' if ns else 'usize')+')'
        if n=='Game':return q+n+'('+((ns+'.Game.') if ns else 'super::game::Game::')+cs[0][0]+')'
        if n in ('List','Array','Set','Maybe','Map'):return q+n+'('+','.join(box(k) for k in cs)+')'
        assert not cs;return q+n
    return f(parse_ty(s))
forms=['New','Kept','Lent','Read']
text=['','x','!x','(a + b)','a b','(x','x)','( )','(x) suffix','(prefix (z))','\x00\t β💛$','"\\quote{}','a\nb','💛','x'*80,'$name','\r\n']
ops=[]
# Exercise every type variant and all form/literal combos, all binding cutoffs,
# nested recursive payloads, Unicode, embedded separators, empty/long strings.
for j,t in enumerate(types):
    for i in range(8):
        c=text[(j*3+i)%len(text)]
        tight=[0,1,14,15,19,20,21,255][(i+j)%8]
        form=forms[i%4];literal=bool(i//4%2)
        item=(c,t,tight,form,literal)
        operations=['new','atom','number','form','known','at','typed','object','method','then','there','lent','key']
        # Deterministic per-method coverage of every type/form/literal vector.
        for name in operations:
            param= rng.choice(text) if name=='then' else ([0,1,15,20,21,255][(j+i)%6] if name=='at' else forms[(i+j+1)%4] if name=='form' else [rng.choice(text), text[(i+j)%len(text)]] if name=='method' else None)
            ops.append((name,item,param))
def rex(item):
    c,t,tight,form,literal=item
    return 'Ex{code:'+lit(c)+'.into(),ty:'+ty_code(t)+',tight:'+str(tight)+',form:Form::'+form+',literal:'+str(literal).lower()+'}'
def bex(item,ns):
    c,t,tight,form,literal=item
    return ns+'.Ex{code:'+lit(c,True)+',ty:'+ty_code(t,ns)+',tight:'+str(tight)+'u8,form:'+ns+'.Form.'+form+',literal:'+str(literal).lower()+'}'
def args(name,item,param,ns=None):
    c,t,tight,form,literal=item;ex=bex(item,ns) if ns else rex(item);q=ns+'.' if ns else 'Ex::'
    st=lambda s:lit(s,bool(ns))
    tc=ty_code(t,ns)
    if name in ('new','atom','number','known'):
        return q+name+'('+st(c)+(('.to_string()') if not ns and name=='known' else '')+','+tc+(','+str(tight)+('u8' if ns else '') if name=='new' else '')+')'
    extra=''
    if name=='form':extra=','+(ns+'.Form.' if ns else 'Form::')+param
    if name=='at':extra=','+str(param)+('u8' if ns else '')
    if name=='method':extra=','+','.join(st(x) for x in param)
    if name=='then':extra=','+st(param)
    return q+name+'('+ex+extra+')' if ns else '('+ex+').'+name+'('+extra.lstrip(',')+')'
return_record={'new','atom','number','form','known','typed','then','there'}
for name,item,param in ops:
    exp=args(name,item,param)
    original+=('val(&'+exp+');\n') if name in return_record else ('text(&'+exp+');\n')
original+='}\n}}}\nfn main(){convert::classes::writer::cases();}\n'
(w/'oracle.rs').write_text(original)
run([a.rustc,'--edition=2024','-Awarnings','-C','opt-level=0',w/'oracle.rs','-o',w/'oracle'])
oracle=run([w/'oracle']).stdout.splitlines();assert len(oracle)==len(ops)
tests=[];cases=[];assertions=0
for idx,((name,item,param),out) in enumerate(zip(ops,oracle)):
    ns='proof.m_'+name;exp=args(name,item,param,ns);result=out.split('\t')
    if idx%32==0:tests.append('test "aggregate '+str(idx//32)+'" {')
    var='v'+str(idx%32);tests.append('    let '+var+'='+exp)
    if name in return_record:
        assert len(result)==6 and result[0]=='E',result
        _,code,t,tight,form,literal=result
        code=bytes.fromhex(code).decode();expected=(code,t,int(tight),form,literal=='true')
        tests += ['    assert '+var+'.code=='+lit(code,True),'    assert '+var+'.ty=='+ty_code(t,ns),'    assert '+var+'.tight=='+tight+'u8','    assert '+var+'.form=='+ns+'.Form.'+form,'    assert '+var+'.literal=='+literal]
        assertions+=5
    else:
        assert len(result)==2 and result[0]=='S',result
        expected=bytes.fromhex(result[1]).decode();tests.append('    assert '+var+'=='+lit(expected,True));assertions+=1
    cases.append({'method':name,'input':item,'argument':param,'expected':expected})
    if idx%32==31 or idx==len(ops)-1:tests.append('}')
(b/'main.blood').write_text('namespace proof.main\npub fn main() {}\n'+'\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in [['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']]:
    res=run([a.blood,*cmd],cwd=b);print(cmd,res.stdout.strip(),flush=True);checks.append({'command':cmd,'stdout':res.stdout,'stderr':res.stderr})
(w/'results.json').write_text(json.dumps({'records':records,'original_sources':[{'path':f,'symbol':n,'source':s} for (f,n),s in sources.items()],'original_constants':constants,'original_imports':[ty_import,game_import],'cases':cases,'comparison_vectors':len(ops),'observed_assertions':assertions,'checks':checks,'oracle_sha256':hashlib.sha256('\n'.join(oracle).encode()).hexdigest()},ensure_ascii=False,separators=(',',':'))+'\n')
print('vectors',len(ops),'assertions',assertions)
