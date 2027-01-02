#!/usr/bin/env python3
"""Pinned Rust Own/Translator behavior, exact byte budget and native helper converter entry."""
import argparse,hashlib,json,pathlib,re,subprocess,tempfile
p=argparse.ArgumentParser(description=__doc__)
for n in ("graph","converter","legacy","rust","rustc","jdk","ast-rust","upstream","output"):
    p.add_argument("--"+n,required=True)
a=p.parse_args()
def read(p):return pathlib.Path(p).read_bytes()
def sha(p):return hashlib.sha512(read(p)).hexdigest()
def runj(bin,data):return json.loads(subprocess.check_output([str(bin)],input=json.dumps(data).encode()))
def graph(fs):return runj(a.graph,{"mode":"emit","files":fs,"source_game":"26.3"})
def ast(fs):return runj(a.ast_rust,fs)
def compile_run(d,name,source):
    f=d/(name+".rs");b=d/name;f.write_text(source)
    c=subprocess.run([a.rustc,str(f),"-o",str(b)],text=True,capture_output=True)
    if c.returncode:raise RuntimeError(source+"\n"+c.stderr)
    r=subprocess.run([str(b)],text=True,capture_output=True,check=True)
    return {"trace":r.stdout.splitlines(),"source_sha512":hashlib.sha512(source.encode()).hexdigest()}
def java_run(d,name,source):
    p=d/(name+".java");p.write_text(source);jdk=pathlib.Path(a.jdk)
    subprocess.run([str(jdk/"javac"),"-d",str(d),str(p)],check=True,capture_output=True,text=True)
    return subprocess.check_output([str(jdk/"java"),"-cp",str(d),name]).decode().splitlines()
imports="package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component;"
def chat(body):
    return re.sub(r'say\(("(?:[^"\\]|\\.)*")\)',r'c.player.sendSystemMessage(Component.literal(\1))',body)
def main_source(members,body,extra=""):
    return [{"path":"demo/Main.java","text":imports+extra+' public final class Main{'+members+' void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{'+chat(body)+'});}}'}]
prelude='''use std::sync::atomic::{AtomicI32,Ordering::Relaxed};
struct Text<'a>(&'a str);
impl<'a> Text<'a>{fn literal(s:&'a str)->Self{Self(s)}}
struct Host{present:bool}
impl Host{fn local_player(&self)->Option<()>{self.present.then_some(())}fn chat_line(&mut self,t:Text<'_>)->Result<(),()>{println!("message:{}",t.0);Ok(())}}
'''
def rust_source(result,drive,graph_mode=False):
    classes="" if graph_mode else "\nmod classes {\n"+"\n".join("pub mod "+name+" {\n"+code+"\n}" for name,code in result["classes"]["files"])+"\n}\n"
    variables="\n".join(v for _,v in result["variables"])
    lines=(result["tick_dispatch"]["client_tick_post"] if graph_mode else [line for block in result["hooks"]["client_tick_post"] for line in block["lines"]])
    return prelude+classes+variables+"\nfn tick(host:&mut Host){\n"+"\n".join("    "+l for l in lines)+"\n}\nfn main(){let mut host=Host{present:true};\n"+drive+"\n}"
def java_source(name,members,body,state=False):
    pure=body.replace("c.player==null","!present").replace("c.player!=null","present").replace("Helper.","")
    driver='for(boolean present:new boolean[]{false,true,true,false,true}){tick(present);System.out.println("counter:"+ticks);}' if state else 'for(int i=0;i<3;i++)tick(true);'
    return 'public final class '+name+'{'+members+'static void say(String s){System.out.println("message:"+s);}static void tick(boolean present){'+pure+'}public static void main(String[]args){'+driver+'}}'
source=pathlib.Path(a.upstream)/"core/src/convert/own.rs"
orig=source.read_text()
def extract(start):
    i=orig.index(start);j=orig.index("\n    }",i)+6
    return orig[i:j]
key_fn=extract("pub fn key(&self)")
take_fn=extract("pub fn take(&self, code: Node)")
reset_fn=extract("pub fn start_again(&self)")
max_line=next(l for l in orig.splitlines() if "const MAX_OWN:" in l)
shim='''use std::{cell::Cell,io::{self,BufRead}};
#[derive(Clone,Copy)]struct Node{start:usize,len:usize}
impl Node{fn start_byte(&self)->usize{self.start}fn byte_range(&self)->std::ops::Range<usize>{self.start..self.start+self.len}}
struct Place{file:usize}
struct Method{place:Place,body:Node}
struct Own{left:Cell<usize>}
'''+max_line.replace("pub(super) ","")+"\nimpl Method{"+key_fn+"\n}\nimpl Own{"+take_fn+"\n"+reset_fn+'''\n}
fn main(){let own=Own{left:Cell::new(MAX_OWN)};for line in io::stdin().lock().lines(){
let line=line.unwrap();let v:Vec<_>=line.split_whitespace().collect();match v[0]{
"take"=>{let n=v[1].parse().unwrap();println!("take:{}:{}",own.take(Node{start:0,len:n}),own.left.get());},
"reset"=>{own.start_again();println!("reset:{}",own.left.get());},
"key"=>{let m=Method{place:Place{file:v[1].parse().unwrap()},body:Node{start:v[2].parse().unwrap(),len:0}};let k=m.key();println!("key:{}:{}",k.0,k.1);},
_=>panic!()}}}
'''
cases=[]
def add(name,members,body,expected=True,helper=None,state=False):
    if helper:
        fs=main_source(members,body," import demo.util.Helper;")
        fs.append({"path":"demo/util/Helper.java","text":"package demo.util; public final class Helper{"+helper+"}"})
    else:fs=main_source(members,body)
    cases.append((name,fs,members+(helper or ""),body,expected,state))
add("Literal","static int twice(int n){return n*2;}","if(twice(2)+1>3)say(\"Hi\");")
add("SameParam","static int twice(int n){return n*2;}","int n=2;if(twice(n)==4)say(\"Hi\");")
add("TwoLiterals","static int combine(int first,int second){return first*10+second;}","if(combine(2,3)==23)say(\"Hi\");")
add("Nested","static int add(int x,int y){return x+y;}static int inc(int n){return add(n,1);}","int n=2;if(inc(n)==3)say(\"Hi\");")
add("Branch","static boolean reached(int n){if(n<3)return false;return n<=5;}","int n=3;if(reached(n))say(\"Hi\");")
add("CrossLiteral","","if(Helper.twice(2)==4)say(\"Hi\");",True,"public static int twice(int n){return n*2;}")
add("ParamMutation","static int next(int n){n++;int x=n*2;return x;}","int n=2;int m=next(n++);if(m==6&&n==3)say(\"Hi\");",False)
add("ArgumentOrder","static int next(int n){n++;return n;}static int plus(int x,int y){return x+y;}","int n=2;int x=plus(next(n++),next(n++));if(x==7&&n==4)say(\"Hi\");",False)
add("CrossState","private static int ticks=0;","if(c.player==null)return;int next=Helper.advance(ticks);boolean reached=Helper.reached(next);if(reached){say(\"Hi\");ticks=0;}else{ticks=next;}",False,"public static int advance(int value){return value+1;}public static boolean reached(int value){if(value<3)return false;return value<=5;}",True)
report=[];budget_reports=[]
with tempfile.TemporaryDirectory(prefix="hopper-owned-proof-") as tmp:
    d=pathlib.Path(tmp);f=d/"budget.rs";f.write_text(shim);b=d/"budget"
    built=subprocess.run([a.rustc,str(f),"-o",str(b)],capture_output=True,text=True)
    if built.returncode:raise RuntimeError(shim+"\n"+built.stderr)
    def budget_run(ops):return subprocess.check_output([str(b)],input=("\n".join(ops)+"\n").encode()).decode().splitlines()
    boundary_ops=["take 1048575","take 1","take 0","take 1","reset","take 1048577","reset","take 1048576"]
    boundary=budget_run(boundary_ops)
    assert boundary==["take:true:1","take:true:0","take:true:0","take:false:0","reset:1048576","take:false:0","reset:1048576","take:true:0"]
    for name,fs,members,body,expected,state in cases:
        g=graph(fs);old=runj(a.rust,fs);legacy=runj(a.legacy,fs);new=runj(a.converter,fs)
        assert g["emitted"]==1 and not g["gaps"] and len(g["typed_callbacks"])==1 and g["typed_callbacks"][0]["helpers"],(name,g)
        assert new["hooks"]==g["hooks"] or new==legacy,(name,new,g)
        assert new["classes"]==legacy["classes"] and not new["complete"]
        # A successful original hook must stay runtime-equivalent. New cases
        # with old TODO are separately labeled, never counted as exact parity.
        original_complete=old["converted"]==old["statements"] and not any("TODO (Java)" in l for blocks in old["hooks"].values() for block in blocks for l in block["lines"])
        if expected:assert original_complete,(name,old)
        pure=java_source(name,members,body,state);j=java_run(d,name,pure)
        drive='for present in [false,true,true,false,true]{host.present=present;tick(&mut host);println!("counter:{}",TICKS.load(Relaxed));}' if state else 'for _ in 0..3{tick(&mut host);}'
        rr=compile_run(d,name+"-graph",rust_source(g,drive,True));assert rr["trace"]==j,(name,rr,j)
        assert new["hooks"]==g["hooks"],(name,new)
        native=compile_run(d,name+"-native",rust_source(new,drive))
        assert native["trace"]==j,(name,native,j)
        old_runtime=compile_run(d,name+"-old",rust_source(old,drive)) if original_complete else None
        if old_runtime:assert old_runtime["trace"]==j,(name,old_runtime,j)
        # Check actual original Rust Tree-sitter body coordinates and exact
        # extracted Method::key, then debit every expanded occurrence, including
        # helper calls nested in argument expressions and helper bodies.
        rust_ast=ast(fs)["files"]
        ir=g["typed_callbacks"][0];methods={x["method_id"]:x for x in ir["helpers"]}
        ops=[];keys=[]
        for m in methods.values():
            node=rust_ast[m["body"]["file"]]["nodes"][m["body"]["node"]]
            assert node["kind"]=="block" and m["key"]=={"file":m["body"]["file"],"start":node["start"]}
            keys.append(f'key {m["body"]["file"]} {node["start"]}')
        key_out=budget_run(keys)
        assert key_out==[f'key:{m["key"]["file"]}:{m["key"]["start"]}' for m in methods.values()]
        def expression(id):
            e=ir["expressions"][id]
            for child in e["args"]:expression(child)
            if e["op"]=="call":
                m=methods[e["method_id"]];n=rust_ast[m["body"]["file"]]["nodes"][m["body"]["node"]]
                ops.append(f'take {n["end"]-n["start"]}')
                for stmt in m["roots"]:statement(stmt)
        def statement(id):
            s=ir["statements"][id]
            if s["expr"] is not None:expression(s["expr"])
            for child in s["body"]+s["otherwise"]:statement(child)
        for root in ir["roots"]:statement(root)
        trace=budget_run(ops)
        assert trace[-1]=="take:true:"+str(g["owned_budget_left"]),(name,trace,g["owned_budget_left"])
        budget_reports.append({"name":name,"method_keys":key_out,"debits":ops,"upstream_take_trace":trace,"graph_left":g["owned_budget_left"]})
        report.append({"name":name,"original_supported":original_complete,"expected_original_supported":expected,"files":fs,"graph":g,"upstream":old,"legacy_native":legacy,"augmented_native":new,"jdk_trace":j,"graph_rust":rr,"native_rust":native,"original_rust":old_runtime})
    # Exact fallback: already converted, recursive, ambiguous, effectful.
    fallback=[]
    for name,members,body in [
        ("NoHelper","","say(\"Hi\");"),("Recursive","static int f(int n){return f(n);}","int x=f(1);if(x==1)say(\"Hi\");"),
        ("Overload","static int f(int n){return n;}static int f(boolean n){return 1;}","int x=f(1);if(x==1)say(\"Hi\");"),
        ("Effect","private static int x=0;static int f(int n){x++;return n;}","int n=f(1);if(n==1)say(\"Hi\");")
    ]:
        fs=main_source(members,body);old=runj(a.legacy,fs);new=runj(a.converter,fs)
        assert old==new,(name,old,new)
        fallback.append({"name":name,"same":True})
output={"summary":{"original_supported_runtime_exact":sum(x["original_supported"] for x in report),"graph_jdk_exact":len(report),"native_augmented_jdk_exact":len(report),"exact_fallback":len(fallback),"budget_exact_cases":len(budget_reports),"upstream_boundary_exact":True},"source_sha512":sha(source),"graph_sha512":sha(a.graph),"native_converter_sha512":sha(a.converter),"legacy_sha512":sha(a.legacy),"upstream_converter_sha512":sha(a.rust),"original_budget_functions_sha512":hashlib.sha512((key_fn+take_fn+reset_fn).encode()).hexdigest(),"boundary_ops":boundary_ops,"upstream_boundary_trace":boundary,"budget":budget_reports,"cases":report,"fallback":fallback}
pathlib.Path(a.output).write_text(json.dumps(output,indent=2)+"\n")
print(json.dumps(output["summary"]))
