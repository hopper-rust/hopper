#!/usr/bin/env python3
"""Compare actual native record/enum class output to original Core, then JVM/Rust traces."""
import argparse,hashlib,json,pathlib,subprocess
p=argparse.ArgumentParser()
for name in ["native","rust","rustc","jdk","upstream-fixture","library","output","enum-native"]:p.add_argument("--"+name,required=True)
a=p.parse_args();out=pathlib.Path(a.output).resolve();out.mkdir(parents=True,exist_ok=True);jdk=pathlib.Path(a.jdk)
def file(path,source):return {"path":path,"text":source}
def run(args,**kw):
    r=subprocess.run([str(x) for x in args],capture_output=True,text=True,timeout=120,**kw)
    if r.returncode:raise RuntimeError(f"{args[0]} ({r.returncode}): {r.stderr[:800]}")
    return r.stdout
def convert(exe,files,rust=False):return json.loads(run([exe]+([a.library]if rust else []),input=json.dumps(files)))
cases=[
("standalone","record R(int x,int y){int sum(){return x+y;}}",
"System.out.println(new R(2147483647,1).sum());",
"println!(\"{}\",R{x:i32::MAX,y:1}.sum());"),
("nested","class Outer{record R(int x,int y){int sum(){return x+y;}}}",
"for(int x:new int[]{-1,0,2147483647})System.out.println(new Outer.R(x,1).sum());",
"for x in [-1,0,i32::MAX]{println!(\"{}\",R{x,y:1}.sum());}"),
("mark","class Main{enum Side{LEFT(-1),RIGHT(1);final int step;Side(int step){this.step=step;}Side other(){return this==LEFT?RIGHT:LEFT;}} record Mark(Side side,String name){int steps(int count){return side.step*count;}} }",
"for(Main.Side s:Main.Side.values())for(int n:new int[]{-2147483648,-1,0,3,2147483647})System.out.println(s.name()+\":\"+new Main.Mark(s,\"mark\").steps(n));",
"for s in Side::ALL{for n in [i32::MIN,-1,0,3,i32::MAX]{println!(\"{}:{}\",s.name(),Mark{side:*s,name:\"mark\".to_string()}.steps(n));}}"),
("string","class Main{record Label(String name){String shown(boolean yes){return yes?name:\"none\";} boolean eq(int x){return x>0;} String echo(String text){return text;} }}",
"Main.Label r=new Main.Label(\"hi\");System.out.println(r.shown(true)+\":\"+r.shown(false)+\":\"+r.eq(0)+\":\"+r.echo(\"yes\"));",
"let r=Label{name:\"hi\".to_string()};println!(\"{}:{}:{}:{}\",r.shown(true),r.shown(false),r.eq(0),r.echo(\"yes\"));"),
("primitive_get","class Main { record R(int x){int get(){return x;} boolean test(int n){return x==n;}} }",
"Main.R r=new Main.R(4);System.out.println(r.get()+\":\"+r.test(4)+\":\"+r.test(3));",
"let r=R{x:4};println!(\"{}:{}:{}\",r.get(),r.test(4),r.test(3));"),
("enumexpr","class Main{enum Side{A,B; Side other(){return this==A?B:A;}} record R(Side s){ boolean isA(){return s==Side.A;} Side other(boolean b){return b?s:Side.B;}}}",
"for(Main.Side s:Main.Side.values())for(boolean b:new boolean[]{true,false}){Main.R r=new Main.R(s);System.out.println(r.isA()+\":\"+r.other(b).name());}",
"for s in Side::ALL{for b in [true,false]{let r=R{s:*s};println!(\"{}:{}\",r.is_a(),r.other(b).name());}}"),
("promotion","class Main{record R(int a,long b){long sum(int n){return a+b+n;} boolean less(){return a<b;} long select(boolean yes){return yes?a:b;}}}",
"Main.R r=new Main.R(2147483647,3000000000L);System.out.println(r.sum(1)+\":\"+r.less()+\":\"+r.select(true)+\":\"+r.select(false));",
"let r=R{a:i32::MAX,b:3000000000};println!(\"{}:{}:{}:{}\",r.sum(1),r.less(),r.select(true),r.select(false));"),
("boolean","class Main{record R(boolean a,boolean b){boolean and(){return a&&b;} boolean or(){return a||b;} boolean xor(){return a^b;} boolean not(){return !a;} boolean mix(){return a&&(!b||a);}}}",
"for(boolean a:new boolean[]{false,true})for(boolean b:new boolean[]{false,true}){Main.R r=new Main.R(a,b);System.out.println(r.and()+\":\"+r.or()+\":\"+r.xor()+\":\"+r.not()+\":\"+r.mix());}",
"for a in [false,true]{for b in [false,true]{let r=R{a,b};println!(\"{}:{}:{}:{}:{}\",r.and(),r.or(),r.xor(),r.not(),r.mix());}}"),
("bits","class Main{record R(int a,int b){int and(){return a&b;} int or(){return a|b;} int xor(){return a^b;} int calc(int c){return a*(b-c);}}}",
"Main.R r=new Main.R(7,3);System.out.println(r.and()+\":\"+r.or()+\":\"+r.xor()+\":\"+r.calc(1));",
"let r=R{a:7,b:3};println!(\"{}:{}:{}:{}\",r.and(),r.or(),r.xor(),r.calc(1));"),
("enum_param","class Main{enum E{A(1),B(2);final int n;E(int n){this.n=n;} boolean test(){return this==A;}} record R(E e){int x(E p){return e.n*p.n;} static E pick(boolean b,E x){return b?x:E.B;}}}",
"for(Main.E x:Main.E.values())for(Main.E y:Main.E.values())System.out.println(new Main.R(x).x(y)+\":\"+Main.R.pick(true,x).name());",
"for x in E::ALL{for y in E::ALL{println!(\"{}:{}\",R{e:*x}.x(*y),R::pick(true,*x).name());}}"),
("overloads","class Main{record R(int x){int value(){return x;} int value(int y){return x+y;} long big(long v){return x+v;}}}",
"Main.R r=new Main.R(3);System.out.println(r.value()+\":\"+r.value(4)+\":\"+r.big(3000000000L));",
"let r=R{x:3};println!(\"{}:{}:{}\",r.value(),r.value_2(4),r.big(3000000000));"),
("multi","class Outer {record A(int x){int plus(int y){return x+y;}} record B(int x){boolean eq(int y){return x==y;}}}",
"System.out.println(new Outer.A(2).plus(3)+\":\"+new Outer.B(7).eq(7));",
"println!(\"{}:{}\",A{x:2}.plus(3),B{x:7}.eq(7));"),
("enum_string_field","class Main{enum E{A(\"a\"),B(\"b\");final String label;E(String label){this.label=label;} boolean isA(){return this==A;}} record R(E e,String own){String shown(boolean b){return b?e.label:own;} boolean test(){return e==E.A;}}}",
"for(Main.E e:Main.E.values()){Main.R r=new Main.R(e,\"x\");System.out.println(r.shown(true)+\":\"+r.shown(false)+\":\"+r.test());}",
"for e in E::ALL{let r=R{e:*e,own:\"x\".to_string()};println!(\"{}:{}:{}\",r.shown(true),r.shown(false),r.test());}"),
("qualified_field","class Main{record R(int x){int inc(int n){return this.x+n;} boolean cmp(int x){return this.x==x;}}}",
"Main.R r=new Main.R(5);System.out.println(r.inc(3)+\":\"+r.cmp(5));",
"let r=R{x:5};println!(\"{}:{}\",r.inc(3),r.cmp(5));"),
("wide_literals","class Main{record R(long v){boolean wide(){return v>3000000000L;} boolean constant(){return 5L<3000000000L;}}}",
"Main.R r=new Main.R(3000000001L);System.out.println(r.wide()+\":\"+r.constant());",
"let r=R{v:3000000001};println!(\"{}:{}\",r.wide(),r.constant());"),
]
negative={
"compact":"class Main{record R(int x){R {if(x<0)throw new IllegalArgumentException();} int f(){return x+1;}}}",
"explicit_constructor":"class Main{record R(int x){R(int x){this.x=x;} int f(){return x+1;}}}",
"static_field":"class Main{record R(int x){static int n; int f(){return x+1;}}}",
"mutable_object":"class Main{record R(StringBuilder x){int f(){return 1+2;}}}",
"annotated_component":"class Main{record R(@Deprecated int x){int f(){return x+1;}}}",
"annotated_method":"class Main{record R(int x){@Deprecated int f(){return x+1;}}}",
"generic":"class Main{record R<T>(T x){boolean f(boolean b){return b&&true;}}}",
"synchronized":"class Main{record R(int x){synchronized int f(){return x+1;}}}",
"unsupported_method":"class Main{record R(int x){int f(){return x+1;} int other(){return call();}}}",
"control_flow":"class Main{record R(int x){int f(){if(x>0)return x;return 0;}}}",
"division_risk":"class Main{record R(int x){int f(){return x/-1;}}}",
"constant_overflow":"class Main{record R(int x){int f(){return (100000*100000)+x;}}}",
"unused_record":"class Main{record R(int x){int f(){return x;}}}",
"literal_only":"class Main{record R(int x){int f(){return 1+2;}}}",
"unknown_enum":"class Main{enum E{A,B;} record R(E e){boolean f(){return e==E.A;}}}",
"foreign_record":"class Main{record A(int x){int f(){return x+1;}} record R(A a){boolean f(){return a.x>0;}}}",
"bad_type":"class Main{record R(Unknown x){boolean f(int n){return n>0;}}}",
"malformed":"class Main{record R(int x){int f(){return x+;}}}",
"side_effect":"class Main{record R(int x){int f(){return ++x;}}}",
"method_reference":"class Main{record R(int x){Object f(){return this::f;}}}",
}
def runtime(name,source,java,rust,files):
    d=out/name;d.mkdir(exist_ok=True)
    (d/(name+".java")).write_text(source)
    (d/"Runner.java").write_text("class Runner{public static void main(String[] args){"+java+"}}")
    for mod,code in files:(d/(mod+".rs")).write_text(code)
    imports="".join(f'#[path="{mod}.rs"] mod {mod}; use {mod}::*;\n' for mod,_ in files)
    (d/"run.rs").write_text(imports+"fn main(){"+rust+"}\n")
    run([jdk/"bin/javac",name+".java","Runner.java"],cwd=d)
    j=run([jdk/"bin/java","-cp",".","Runner"],cwd=d)
    # Original generated methods use ordinary arithmetic in optimized mod builds.
    run([a.rustc,"--edition=2024","-O","run.rs","-o","run"],cwd=d)
    r=run([d/"run"],cwd=d)
    (d/"java-trace.txt").write_text(j);(d/"rust-trace.txt").write_text(r)
    return j==r,j.splitlines()
report=[]
for name,source,java,rust in cases:
    try:
        files=[file(name+".java",source)]
        expected=convert(a.rust,files,True);actual=convert(a.native,files)["classes"]
        same=actual==expected
        result={"case":name,"exact":same,"methods":actual["methods"],"statements":actual["statements"]}
        if not same:
            d=out/name;d.mkdir(exist_ok=True);(d/"oracle.json").write_text(json.dumps(expected,indent=2));(d/"native.json").write_text(json.dumps(actual,indent=2))
        result["runtime_exact"],result["trace"]=runtime(name,source,java,rust,actual["files"])
    except Exception as e:result={"case":name,"exact":False,"runtime_exact":False,"error":str(e)}
    report.append(result);print(name,result,flush=True)
bad=[]
for name,source in negative.items():
    files=[file(name.replace("-","_")+".java",source)]
    try:
        before=convert(a.enum_native,files);after=convert(a.native,files)
        # Existing independently supported enum/value modules must not be lost;
        # a refused record must add no class output or changed counters.
        same=before==after
        if name=="foreign_record":
            # Independently supported record A can be added; R with a
            # non-primitive/non-enum dependency must remain absent.
            code="".join(code for _,code in after["classes"]["files"])
            same="pub struct A" in code and "pub struct R " not in code
        row={"case":name,"refused":same,"complete":after["complete"]}
    except Exception as e:row={"case":name,"refused":False,"error":str(e)}
    bad.append(row);print(name,row,flush=True)
collision_source="record R(int x,int y){int sum(){return x+y;}}"
files=[file("standalone.java",collision_source)]
before=convert(a.enum_native,files);after=convert(a.native,files);original=convert(a.rust,files,True)
collision={"legacy_preserved":before==after,"original_class_exact":after["classes"]==original,"legacy_class_methods":before["classes"]["methods"],"native_class_methods":after["classes"]["methods"]}
source=pathlib.Path(a.upstream_fixture).read_text()
files=[file("src/client/java/demo/Main.java",source)]
actual=convert(a.native,files)["classes"];expected=convert(a.rust,files,True)
needle=actual["files"][0][1].split("\n\n",1)[1] if actual["files"] else ""
component_exact=bool(needle) and "pub struct Mark" in needle and "pub enum Side" in needle and any(code.endswith(needle) for _,code in expected["files"])
# Compile the exact original nested Side and Mark source fragment from the
# real 203-line starter, not an invented full-mod/game simulation.
start=source.index("    enum Side {")
end=source.index("    static class Panel {",start)
original_java="class Main {\n"+source[start:end]+"}\n"
j='for(Main.Side s:Main.Side.values())for(int n:new int[]{-2147483648,-1,0,3,2147483647})System.out.println(s.name()+":"+new Main.Mark(s,"mark").steps(n));'
r='for s in Side::ALL{for n in [i32::MIN,-1,0,3,i32::MAX]{println!("{}:{}",s.name(),Mark{side:*s,name:"mark".to_string()}.steps(n));}}'
component_runtime,trace=runtime("real_keys_mark_side",original_java,j,r,actual["files"])
summary={"native_sha256":hashlib.sha256(pathlib.Path(a.native).read_bytes()).hexdigest(),"oracle_sha256":hashlib.sha256(pathlib.Path(a.rust).read_bytes()).hexdigest(),
"positive":report,"negative":bad,"standalone_collision":collision,"exact":sum(x["exact"] for x in report),"runtime_exact":sum(x.get("runtime_exact",False) for x in report),"refused":sum(x["refused"] for x in bad),
"upstream_fixture":{"source_sha256":hashlib.sha256(source.encode()).hexdigest(),"mark_side_body_exact":component_exact,"runtime_exact":component_runtime,"trace":trace,"actual_classes":actual,"expected_classes":expected}}
(out/"results.json").write_text(json.dumps(summary,indent=2)+"\n")
if summary["exact"]!=len(report) or summary["runtime_exact"]!=len(report) or sum(x["refused"] for x in bad)!=len(bad) or not collision["original_class_exact"] or not component_exact or not component_runtime:raise SystemExit(1)
