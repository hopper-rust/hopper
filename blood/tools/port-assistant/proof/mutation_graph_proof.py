#!/usr/bin/env python3
"""Full actual original Writer mutation graph differential, including persistent state after errors."""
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
names=['changing','there','declare','param']
records={};sources={}
for name in names:
    r=json.loads(run([a.assistant,'draft',a.upstream,'core/src/convert/classes/writer.rs','Writer::'+name,'proof.m_'+name]).stdout)
    assert r['draft']['status']=='draft' and r['draft'].get('aggregate_evidence'),(name,r['draft']['issues'])
    records[name]=r;(b/('m_'+name+'.blood')).write_text(r['draft']['blood'])
    for ev in r['draft']['aggregate_evidence']:
        k=(ev['path'],ev['symbol']);assert k not in sources or sources[k]==ev['source'];sources[k]=ev['source']
        assert ev['source'] in (a.upstream/ev['path']).read_text(),k
rust=w/'rust';rust.mkdir()
for f in ('Cargo.toml','Cargo.lock'):shutil.copy2(a.upstream/f,rust/f)
for d in ('core','cli','server','web'):shutil.copytree(a.upstream/d,rust/d,ignore=shutil.ignore_patterns('target','.git'))
writer=rust/'core/src/convert/classes/writer.rs'
fixture=r'''
#[cfg(test)]
mod wave13_mutation_proof{
use super::*;
use crate::convert::{parser,own::{Own,Source}};
use super::super::{All,Info,Shape};
use serde_json::{Value as Json,json};
fn ty(t:&Ty)->String {
    use super::super::Ty::*;
    match t {
        Byte=>"Byte".into(),Short=>"Short".into(),Int=>"Int".into(),Long=>"Long".into(),Float=>"Float".into(),Double=>"Double".into(),Bool=>"Bool".into(),Str=>"Str".into(),Builder=>"Builder".into(),
        Enum(n)=>format!("Enum({n})"),Value(n)=>format!("Value({n})"),
        List(x)=>format!("List({})",ty(x)),Array(x)=>format!("Array({})",ty(x)),Set(x)=>format!("Set({})",ty(x)),Map(k,v)=>format!("Map({},{})",ty(k),ty(v)),Maybe(x)=>format!("Maybe({})",ty(x)),Game(g)=>format!("Game({g:?})")
    }
}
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
fn form(s:&str)->Form{match s{"New"=>Form::New,"Kept"=>Form::Kept,"Lent"=>Form::Lent,"Read"=>Form::Read,_=>panic!("unknown form")}}
fn save(w:&Writer<'_,'_,'_>,lines:&[String],result:Json)->Json{
    let vars=w.vars.iter().map(|(n,v)|json!([n,v.rust,ty(&v.ty),format!("{:?}",v.form),v.there])).collect::<Vec<_>>();
    let assigned=w.assigned.iter().copied().collect::<Vec<_>>();
    json!({"vars":vars,"assigned":assigned,"lines":lines,"result":result})
}
#[test]
fn wave13_mutation_oracle(){
    let inputs:Json=serde_json::from_str(include_str!("wave13-inputs.json")).unwrap();
    let java="class Probe { int f; }";
    let files=[Source{path:"Probe.java",text:java,tree:parser().parse(java,None).unwrap()}];
    let own=Own::new(&files,vec![Default::default()],&BTreeSet::new());
    let all=All{own:&own,classes:vec![Info{shape:Shape::Object,record:false,whole:false,plain:true,fields:vec![],methods:vec![],values:vec![]}],methods:vec![]};
    let mut output=Vec::new();
    for scenario in inputs.as_array().unwrap(){
        let mut w=Writer::new(&all,0,&[]);
        for v in scenario["vars"].as_array().unwrap(){
            w.vars.insert(v[0].as_str().unwrap(),Var{rust:v[1].as_str().unwrap().into(),ty:decode_ty(&v[2]),form:form(v[3].as_str().unwrap()),there:v[4].as_bool().unwrap()});
        }
        w.assigned.extend(scenario["assigned"].as_array().unwrap().iter().map(|v|v.as_str().unwrap()));
        let mut lines=scenario["lines"].as_array().unwrap().iter().map(|v|v.as_str().unwrap().to_string()).collect::<Vec<_>>();
        let mut seq=Vec::new();
        for args in scenario["ops"].as_array().unwrap(){
            let result=match scenario["method"].as_str().unwrap(){
                "changing"=>{let ns=args.as_array().unwrap().iter().map(|v|v.as_str().unwrap()).collect::<BTreeSet<_>>();w.changing(&ns);json!({"unit":true})},
                "there"=>{let ns=args.as_array().unwrap().iter().map(|v|v.as_str().unwrap()).collect::<Vec<_>>();json!({"some":w.there(&ns)})},
                "declare"=>match w.declare(args[0].as_str().unwrap(),decode_ty(&args[1]),form(args[2].as_str().unwrap())){Ok(x)=>json!({"ok":x}),Err(e)=>json!({"err":e})},
                "param"=>match w.param(args[0].as_str().unwrap(),&decode_ty(&args[1]),&mut lines){Ok(x)=>json!({"ok":x}),Err(e)=>json!({"err":e})},
                _=>panic!("unknown operation")
            };
            seq.push(save(&w,&lines,result));
        }
        output.push(seq);
    }
    std::fs::write(std::env::var_os("HOPPER_MUTATION_PROOF_OUT").unwrap(),serde_json::to_vec(&output).unwrap()).unwrap();
}
}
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

rng=random.Random(0x5A713)
text=['foo','fooBar','foo_bar','maxFPS','max_fps','max_f_p_s','HUD_LINE','HUDLine','drawHUDLine','draw_hud_line','x$Y','x_y','_','__','a__b','123ID','ABCd','ABCD','abcd','host','event','invocation','self','type','struct','gen','async','crate','let','','β','éA','AβB','💛','ßA','ÁC','\x00','	','$','foo$bar','_foo','foo_','MAX','Max','max','a1B','Z9X','你好']
contexts=[
 [],
 [('fooBar','foo_bar','Maybe(Int)','Kept',False),('foo_bar','collision','Int','Kept',True),('β','beta','Maybe(Str)','Lent',False),('','empty','Str','Kept',False),('x','x','Maybe(Game(Text))','Read',True)],
 [('maxFPS','max_fps','Str','Lent',False),('drawHUDLine','draw_hud_line','Maybe(Array(Int))','Kept',False),('host','host_','Game(Text)','Lent',False),('z','z','Maybe(Maybe(Int))','New',False)]
]
scenarios=[]
def initial(i):
    return [list(v) for v in contexts[i%len(contexts)]]
def scenario(method,i,ops,assigned=None):
    return {'method':method,'vars':initial(i),'assigned':sorted(set(assigned if assigned is not None else text[i%len(text):i%len(text)+5])),'lines':['sentinel '+str(i),'β'], 'ops':ops}
for i in range(8):
    scenarios.append(scenario('changing',i,[[rng.choice(text) for _ in range(j%6)] for j in range(10)]))
for i in range(12):
    keys=[v[0] for v in initial(i)]
    pairs=keys+text
    ops=[keys+keys[:1],list(reversed(keys)),[],keys]+[[rng.choice(pairs) for _ in range(j%7)] for j in range(8)]
    scenarios.append(scenario('there',i,ops))
for i in range(14):
    ops=[['fooBar','Int','Kept'],['foo_bar','Str','Lent'],['fooBar','Maybe(Int)','Read']]
    ops += [[text[(i*7+j)%len(text)],types[(i*3+j)%len(types)],forms[j%4]] for j in range(12)]
    scenarios.append(scenario('declare',i,ops))
for i in range(18):
    ns=[text[(i*5+j)%len(text)] for j in range(12)]
    ops=[['fooBar','Int'],['foo_bar','Str'],['fooBar','List(Str)'],['host','Str']]
    ops += [[n,types[(i*4+j)%len(types)]] for j,n in enumerate(ns)]
    scenarios.append(scenario('param',i,ops,assigned=['fooBar','host','maxFPS']+[n for j,n in enumerate(ns) if j%2==i%2]))
encoded=[]
for sc in scenarios:
    copy={**sc,'vars':[[k,r,parse_ty(t),f,b] for k,r,t,f,b in sc['vars']]}
    if sc['method']=='declare':copy['ops']=[[n,parse_ty(t),f]for n,t,f in sc['ops']]
    elif sc['method']=='param':copy['ops']=[[n,parse_ty(t)]for n,t in sc['ops']]
    encoded.append(copy)
(writer.parent/'wave13-inputs.json').write_text(json.dumps(encoded,ensure_ascii=False))
writer.write_text(writer.read_text()+fixture)
env=dict(os.environ,HOPPER_MUTATION_PROOF_OUT=str(w/'oracle.json'))
if a.target:env['CARGO_TARGET_DIR']=str(a.target)
proof=run([a.cargo,'test','--offline','--locked','--manifest-path',rust/'Cargo.toml','-p','hopper-core','--features','convert','--lib','wave13_mutation_oracle','--','--nocapture'],env=env);print('full original core persistent oracle passed',flush=True)
oracle=json.load(open(w/'oracle.json'));assert len(oracle)==len(scenarios)
def var_code(v,ns):
    key,r,t,f,b=v;return ns+'.Var{rust:'+lit(r,True)+',ty:'+ty_code(t,ns)+',form:'+ns+'.Form.'+f+',there:'+str(b).lower()+'}'
def array(xs):return '['+','.join(lit(x,True) for x in xs)+']'
tests=[];cases=[];assertions=0;ordinal=0
for i,(sc,seq) in enumerate(zip(scenarios,oracle)):
    method=sc['method'];ns='proof.m_'+method if method!='changing' else 'proof.m_param'
    tests.append('test "persistent '+str(i)+'" {')
    tests.append('    let vars=std.BTreeMap.new<str,'+ns+'.Var>()')
    tests.append('    let assigned=std.BTreeSet.new<str>()')
    tests.append('    let lines:Vec<str>='+array(sc['lines']))
    for v in sc['vars']:tests.append('    vars.insert('+lit(v[0],True)+','+var_code(v,ns)+')')
    for n in sc['assigned']:tests.append('    assigned.insert('+lit(n,True)+')')
    assert len(seq)==len(sc['ops'])
    for j,(args,expected) in enumerate(zip(sc['ops'],seq)):
        h='v'+str(j)
        if method=='changing':
            tests.append('    let names'+h+'=std.BTreeSet.new<str>()')
            for n in args:tests.append('    names'+h+'.insert('+lit(n,True)+')')
            tests.append('    proof.m_changing.changing(mut assigned,names'+h+')')
        elif method=='there':
            tests.append('    let names'+h+':Vec<str>='+array(args))
            tests.append('    let '+h+'='+ns+'.there(mut vars,names'+h+')')
        elif method=='declare':
            tests.append('    let '+h+'='+ns+'.declare(mut vars,'+lit(args[0],True)+','+ty_code(args[1],ns)+','+ns+'.Form.'+args[2]+')')
        else:
            tests.append('    let '+h+'='+ns+'.param(assigned,mut vars,'+lit(args[0],True)+','+ty_code(args[1],ns)+',mut lines)')
        result=expected['result']
        if 'some' in result:
            tests.append('    assert '+h+'.len()=='+str(len(result['some']))+'u64');assertions+=1
            for k,v in enumerate(result['some']):tests.append('    assert '+h+'['+str(k)+'u64]=='+lit(v,True));assertions+=1
        elif 'unit' not in result:
            tag='ok' if 'ok' in result else 'err'
            tests.append('    assert '+h+' is .'+tag.capitalize()+'(res'+h+') && res'+h+'=='+lit(result[tag],True));assertions+=1
        tests.append('    assert vars.len()=='+str(len(expected['vars']))+'u64')
        tests.append('    assert assigned.len()=='+str(len(expected['assigned']))+'u64')
        tests.append('    assert lines.len()=='+str(len(expected['lines']))+'u64')
        assertions+=3
        for k,(key,r,t,f,bv) in enumerate(expected['vars']):
            v='s'+str(j)+'_'+str(k)
            tests.append('    let .Some('+v+')=vars.get_view('+lit(key,True)+') else {assert false;return}')
            tests += ['    assert '+v+'.rust=='+lit(r,True),'    assert '+v+'.ty=='+ty_code(t,ns),'    assert '+v+'.form=='+ns+'.Form.'+f,'    assert '+v+'.there=='+str(bv).lower()]
            assertions+=5
        for n in expected['assigned']:tests.append('    assert assigned.contains('+lit(n,True)+')');assertions+=1
        for k,line in enumerate(expected['lines']):tests.append('    assert lines['+str(k)+'u64]=='+lit(line,True));assertions+=1
        cases.append({'scenario':i,'step':j,'method':method,'input':args,'expected':expected});ordinal+=1
    tests.append('}')
(b/'main.blood').write_text('namespace proof.main\npub fn main() {}\n'+'\n'.join(tests)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks=[]
for cmd in [['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']]:
    res=run([a.blood,*cmd],cwd=b);print(cmd,res.stdout.strip(),flush=True);checks.append({'command':cmd,'stdout':res.stdout,'stderr':res.stderr})
(w/'results.json').write_text(json.dumps({'records':records,'original_sources':[{'path':f,'symbol':n,'source':s} for (f,n),s in sources.items()],'scope':'Full original core crate, real Writer + per-sequence complete retained Var/assigned/lines snapshots, original error side effects.','scenarios':scenarios,'oracle_cargo_stdout':proof.stdout,'cases':cases,'comparison_vectors':ordinal,'observed_assertions':assertions,'checks':checks,'oracle_sha256':hashlib.sha256((w/'oracle.json').read_bytes()).hexdigest()},ensure_ascii=False,separators=(',',':'))+'\n')
print('vectors',ordinal,'assertions',assertions)
