#!/usr/bin/env python3
"""Run actual native converter against pinned Hopper Core, then compile and execute outputs."""
import argparse,hashlib,json,pathlib,subprocess,tempfile,difflib
p=argparse.ArgumentParser()
p.add_argument("--native",required=True);p.add_argument("--rust",required=True);p.add_argument("--rustc",required=True)
p.add_argument("--jdk",type=pathlib.Path,required=True);p.add_argument("--upstream-fixture",type=pathlib.Path,required=True)
p.add_argument("--library",required=True);p.add_argument("--output",type=pathlib.Path,required=True)
a=p.parse_args();a.output=a.output.resolve();a.output.mkdir(exist_ok=True,parents=True)
def file(path,text):return {"path":path,"text":text}
cases=[
 ("side","enum Side { LEFT(-1), RIGHT(1); final int step; Side(int step){this.step=step;} Side other(){return this==LEFT?RIGHT:LEFT;} }",
  'for (Side s: Side.values()) {System.out.println(s.name()+":"+s.step+":"+s.other().name());}',
  'for s in Side::ALL { println!("{}:{}:{}",s.name(),s.step(),s.other().name());}'),
 ("group","enum E{A(1),B(1),C(2);final int x;E(int x){this.x=x;} boolean large(){return x>1;}}",
  'for(E s:E.values())System.out.println(s.name()+":"+s.x+":"+s.large());',
  'for s in E::ALL {println!("{}:{}:{}",s.name(),s.x(),s.large());}'),
 ("string","enum E{A(\"aa\"),B(\"bb\");final String s;E(String s){this.s=s;} boolean other(){return this==A;} String text(){return s;}}",
  'for(E s:E.values())System.out.println(s.s+":"+s.other()+":"+s.text());',
  'for s in E::ALL {println!("{}:{}:{}",s.s(),s.other(),s.text());}'),
 ("bare","enum E{A,B; E other(){return this==A?B:A;}}",
  'for(E s:E.values())System.out.println(s.other().name());','for s in E::ALL{println!("{}",s.other().name());}'),
 ("methods","enum E{A,B; boolean equal(E e){return this==e;} boolean test(boolean yes){return yes&&this==A;} E pick(boolean x,E y){return x?y:this;}}",
  'for(E s:E.values())for(E t:E.values())for(boolean x:new boolean[]{false,true})System.out.println(s.equal(t)+":"+s.test(x)+":"+s.pick(x,t).name());',
  'for s in E::ALL{for t in E::ALL{for x in [false,true]{println!("{}:{}:{}",s.equal(*t),s.test(x),s.pick(x,*t).name());}}}'),
 ("label","enum E{A(1),B(2);final int name;E(int name){this.name=name;} int name(int n){return name;} boolean test(){return name>0;}}",
  'for(E s:E.values())System.out.println(s.name()+":"+s.name+":"+s.name(8)+":"+s.test());',
  'for s in E::ALL{println!("{}:{}:{}:{}",s.name(),s.name_field(),s.name_2(8),s.test());}'),
 ("widen","enum E{A(1),B(2L);final long v;E(long v){this.v=v;} boolean test(){return v==1L;}}",
  'for(E s:E.values())System.out.println(s.v+":"+s.test());','for s in E::ALL{println!("{}:{}",s.v(),s.test());}'),
 ("boolfield","enum E{YES(true),NO(false); final boolean active; E(boolean active){this.active=active;} boolean either(boolean other){return active||other;}}",
  'for(E s:E.values())for(boolean x:new boolean[]{false,true})System.out.println(s.active+":"+s.either(x));',
  'for s in E::ALL{for x in [false,true]{println!("{}:{}",s.active(),s.either(x));}}'),
 ("minvalue","enum E{A(-2147483648),B(0);final int x;E(int x){this.x=x;} boolean less(){return x<0;}}",
  'for(E s:E.values())System.out.println(s.x+":"+s.less());','for s in E::ALL{println!("{}:{}",s.x(),s.less());}'),
 ("overload","enum E{A,B; boolean pick(E e){return this==e;} E pick(boolean b,E e){return b?e:this;}}",
  'for(E s:E.values())for(E t:E.values())System.out.println(s.pick(t)+":"+s.pick(true,t).name());',
  'for s in E::ALL{for t in E::ALL{println!("{}:{}",s.pick(*t),s.pick_2(true,*t).name());}}'),
 ("staticmethod","enum E{A,B; static E pick(boolean b){return b?A:B;}}",
  'for(boolean x:new boolean[]{false,true})System.out.println(E.pick(x).name());',
  'for x in [false,true]{println!("{}",E::pick(x).name());}'),
 ("doublefield","enum E{A(1),B(2);final double x;E(long n){this.x=n;} boolean test(){return this==A;}}",
  'for(E s:E.values())System.out.println(((long)s.x)+":"+s.test());',
  'for s in E::ALL{println!("{}:{}",s.x() as i64,s.test());}'),
 ("multi","enum E{A,B; E other(){return this==A?B:A;}} enum F { X,Y; F other(){return this==X?Y:X;} }",
  'System.out.println(E.A.other().name()+":"+F.X.other().name());','println!("{}:{}",E::A.other().name(),F::X.other().name());'),
 ("nested","class Outer { enum E{A,B; E other(){return this==A?B:A;}} }",
  'System.out.println(Outer.E.A.other().name());','println!("{}",E::A.other().name());'),
 ("large_long_compare","enum E{A,B; boolean wide(){return 3000000000L>2000000000L;} boolean mixed(int n){return n<3000000000L;}}",
  'System.out.println(E.A.wide()+":"+E.A.mixed(2147483647));','println!("{}:{}",E::A.wide(),E::A.mixed(2147483647));'),
 ("mixed_float_compare","enum E{A(1),B(2);final double x;E(long n){this.x=n;} boolean test(int n){return x==n;}}",
  'for(E s:E.values())System.out.println(s.test(1)+":"+s.test(2));','for s in E::ALL{println!("{}:{}",s.test(1),s.test(2));}'),
 ("escaped","", "", "")
]
# Actual Java source contains a legal escaped quote/newline; the Python fixture
# above is assigned explicitly to avoid accidental double escaping.
cases[-1]=("escaped",r'enum E{A("a\n\"b\""),B("z");final String s;E(String s){this.s=s;} boolean test(){return this!=A;}}',
 'for(E s:E.values())System.out.println(s.s.replace("\\n","|")+":"+s.test());',
 'for s in E::ALL{println!("{}:{}",s.s().replace("\\n","|"),s.test());}')
negative={
"constructor-side-effect":"enum E{A(1,side()),B(2,side());final int x;E(int x,int unused){this.x=x;} static int side(){return 3;} boolean test(){return x>0;}}",
"constructor-body-effect":"enum E{A(1);final int x;E(int x){System.out.println(x);this.x=x;} boolean test(){return x>0;}}",
"ambiguous-constructors":"enum E{A(1);final int x;E(int x){this.x=x;} E(long x){this.x=1;} boolean test(){return x>0;}}",
"extra-constructor":"enum E{A(1);final int x;E(int x){this.x=x;} E(){this.x=2;} boolean test(){return x>0;}}",
"instance-body":"enum E{A{void f(){}},B; boolean test(){return this==A;}}",
"mutable-field":"enum E{A;int x; boolean test(){return this==A;}}",
"static-field":"enum E{A;static int x; boolean test(){return this==A;}}",
"annotated":"@Deprecated enum E{A,B; boolean test(){return this==A;}}",
"annotated-constant":"enum E{@Deprecated A,B; boolean test(){return this==A;}}",
"annotated-method":"enum E{A,B; @Deprecated boolean test(){return this==A;}}",
"generic-method":"enum E{A,B; <T> T unknown(T a){return a;} boolean test(){return this==A;}}",
"native-method":"enum E{A; native int unknown(); boolean test(){return this==A;}}",
"unsupported-effect-method":"enum E{A; void unsupported(){System.out.println(this);} boolean test(){return this==A;}}",
"unsupported-branch-statement":"enum E{A,B; E test(){if(this==A)return B;return A;}}",
"unsupported-arithmetic":"enum E{A(1),B(2);final int x;E(int x){this.x=x;} int test(){return x+1;}}",
"unproved-reference":"enum E{A,B; E test(){return Other.pick(this);}}",
"malformed":"enum E{A,B; E test(){ return this==A ? B : ; }}",
"duplicate-field":"enum E{A(1);final int x;final int x;E(int x){this.x=x;} boolean test(){return x>0;}}",
"unused-nonworking":"enum E{A,B; int literal(){return 1;}}",
"enum-name-collision":"enum E{FOO_BAR,FooBar; boolean test(){return this==FOO_BAR;}}",
"non-ascii-identifier":"enum E{É, NORMAL; boolean test(){return this==NORMAL;}}",
}
def run(cmd,**kw):
    z=subprocess.run([str(x) for x in cmd],capture_output=True,text=True,timeout=120,**kw)
    if z.returncode:raise RuntimeError(f"{cmd[0]} ({z.returncode}): {z.stderr[:600]}")
    return z.stdout
def convert(exe,files,rust=False):return json.loads(run([exe]+([a.library]if rust else []),input=json.dumps(files,ensure_ascii=False)))
report=[]
for name,source,java,rust in cases:
    try:
        files=[file(name+".java",source)]
        expect=convert(a.rust,files,True);actual=convert(a.native,files)["classes"]
        result={"case":name,"exact":actual==expect,"classes":len(actual["files"]),"methods":actual["methods"],"statements":actual["statements"]}
        d=a.output/name;d.mkdir(exist_ok=True)
        (d/(name+".java")).write_text(source)
        (d/"Runner.java").write_text("class Runner {public static void main(String[] args){"+java+"}}")
        for mod,code in actual["files"]:(d/(mod+".rs")).write_text(code)
        imports="".join(f'#[path="{mod}.rs"] mod {mod}; use {mod}::*;\n' for mod,_ in actual["files"])
        (d/"run.rs").write_text(imports+"fn main(){"+rust+"}\n")
        if not result["exact"]:
            (d/"oracle.json").write_text(json.dumps(expect,indent=2));(d/"native.json").write_text(json.dumps(actual,indent=2))
            result["mismatch"]="whole classes report differs"
        java_path=a.jdk/"bin/java";javac=a.jdk/"bin/javac"
        run([javac,name+".java","Runner.java"],cwd=d)
        j=run([java_path,"-cp",".","Runner"],cwd=d)
        run([a.rustc,"--edition=2024","run.rs","-o","run"],cwd=d)
        r=run([d/"run"],cwd=d)
        result["runtime_exact"]=j==r;result["trace"]=j.splitlines()
        (d/"java-trace.txt").write_text(j);(d/"rust-trace.txt").write_text(r)
    except Exception as e:result={"case":name,"exact":False,"runtime_exact":False,"error":str(e)}
    report.append(result);print(name,result,flush=True)
bad=[]
for name,source in negative.items():
    try:
        actual=convert(a.native,[file(name.replace("-","_")+".java",source)])
        ok=not actual["classes"]["files"] and actual["complete"] is False
        item={"case":name,"refused":ok,"complete":actual["complete"]}
    except Exception as e:item={"case":name,"refused":False,"error":str(e)}
    bad.append(item);print(name,item,flush=True)
# Actual upstream fixture: independent Side component exact, not full output.
source=a.upstream_fixture.read_text()
files=[file("src/client/java/demo/Main.java",source)]
actual=convert(a.native,files)["classes"];expected=convert(a.rust,files,True)
needle=actual["files"][0][1].split("\n\n",1)[1] if actual["files"] else ""
# Original has the same Side body following three other classes in the same module.
upstream_side=bool(needle) and any(code.endswith(needle) for _,code in expected["files"])
real={"source_sha256":hashlib.sha256(source.encode()).hexdigest(),"side_body_exact":upstream_side,"actual_classes":actual,"expected_classes":expected}
summary={"native_sha256":hashlib.sha256(pathlib.Path(a.native).read_bytes()).hexdigest(),"rust_sha256":hashlib.sha256(pathlib.Path(a.rust).read_bytes()).hexdigest(),"positive":report,"negative":bad,"upstream_fixture":real,
"exact":sum(x["exact"] for x in report),"runtime_exact":sum(x.get("runtime_exact",False) for x in report),"refused":sum(x["refused"] for x in bad)}
(a.output/"results.json").write_text(json.dumps(summary,indent=2)+"\n")
if summary["exact"]!=len(report) or summary["runtime_exact"]!=len(report) or summary["refused"]!=len(bad) or not upstream_side:raise SystemExit(1)
