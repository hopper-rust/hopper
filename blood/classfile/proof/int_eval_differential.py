#!/usr/bin/env python3
"""Bounded pure JVM evaluator vs real OpenJDK25 execution of authored code."""
import argparse, hashlib, json, pathlib, random, subprocess, tempfile
p=argparse.ArgumentParser()
p.add_argument("--binary",required=True,type=pathlib.Path)
p.add_argument("--jdk",required=True,type=pathlib.Path)
p.add_argument("--out",required=True,type=pathlib.Path)
a=p.parse_args()
a.binary=a.binary.resolve(strict=True)
if not __debug__:
    raise RuntimeError("differential requires Python assertions (do not use -O)")
with tempfile.TemporaryDirectory(prefix="hopper-jvm-int-") as td:
    root=pathlib.Path(td)
    fields="".join(f"int n{i}=x+{i};" for i in range(270))
    use="+".join(f"n{i}" for i in range(270))
    fixture=root/"PureIntFixture.java"
    fixture.write_text("""
public final class PureIntFixture {
    static int mix(int a,int b,int c) {int x=(a+b)*c; int y=(a >>> b) ^ (b<<c);
        if ((x<0 && c!=0) || b==1) return x-y; return (x+y) & (a|c);}
    static int divide(int a,int b) {return (a/b) ^ (a%b);}
    static int dense(int a) {switch(a){case -1:return 3;case 0:return 5;case 1:return 7;default:return -9;}}
    static int sparse(int a) {switch(a){case -1234567:return 3;case 1234567:return 9;default:return a;}}
    static int loopSum(int a) {int n=a&31;int x=0;while(n>0){x+=n--;};return x;}
    static int constants(int a) {return a+2147483647-32768;}
    static int shortEffects(int a,int b,int c) {if(a++>b && b++<c){return a-b+c;}return a+b-c;}
    static int wide(int x) {"""+fields+"n269++;return "+use+""";}
    static int blocked(int a) {return Math.abs(a);}
    static int exception(int a) {try{return 1/a;}catch(ArithmeticException e){return 0;}}
}
""")
    driver=root/"RunIntFixture.java"
    driver.write_text("""
import java.io.*;
public final class RunIntFixture {
  public static void main(String[] args) throws Exception {
    var r=new BufferedReader(new InputStreamReader(System.in)); String line;
    while((line=r.readLine())!=null) {
      String[] q=line.split(" "); int a=Integer.parseInt(q[1]);
      int b=q.length>2?Integer.parseInt(q[2]):0, c=q.length>3?Integer.parseInt(q[3]):0;
      try {
        int v=switch(q[0]) {
          case "mix" -> PureIntFixture.mix(a,b,c);
          case "divide" -> PureIntFixture.divide(a,b);
          case "dense" -> PureIntFixture.dense(a);
          case "sparse" -> PureIntFixture.sparse(a);
          case "loopSum" -> PureIntFixture.loopSum(a);
          case "constants" -> PureIntFixture.constants(a);
          case "shortEffects" -> PureIntFixture.shortEffects(a,b,c);
          case "wide" -> PureIntFixture.wide(a);
          default -> throw new IllegalArgumentException();
        }; System.out.println(v);
      } catch(ArithmeticException e) {System.out.println("ArithmeticException");}
    }
  }
}
""")
    subprocess.run([a.jdk/"bin/javac","--release","25","-g:none","-d",root,fixture,driver],check=True)
    raw=(root/"PureIntFixture.class").read_bytes()
    rng=random.Random(0xB100D); bounds=[-2147483648,-2147483647,-32768,-1,0,1,31,32,33,32767,2147483646,2147483647]
    def i32():return rng.randint(-2147483648,2147483647)
    queries=[]
    def add(name,args,budget=300):queries.append({"name":name,"args":args,"budget":budget})
    for n in bounds:
        add("mix",[n,1,n]);add("mix",[n,-1,0]);add("divide",[n,-1]);add("divide",[n,0])
        add("constants",[n]);add("loopSum",[n]);add("shortEffects",[n,n,0])
    for _ in range(200):
        add("mix",[i32(),i32(),i32()]);add("divide",[i32(),i32()])
        add("shortEffects",[i32(),i32(),i32()]);add("loopSum",[i32()])
    for n in [-1234567,-2,-1,0,1,2,1234567,2147483647]:
        add("dense",[n]);add("sparse",[n])
    for n in bounds:add("wide",[n],4096)
    # Native evaluator receives only the authored class bytes and query values.
    r=subprocess.run([a.binary],input=json.dumps({"class_hex":raw.hex(),"queries":queries}),text=True,capture_output=True,check=True,timeout=60)
    actual=json.loads(r.stdout)
    original=subprocess.check_output([a.jdk/"bin/java","-cp",root,"RunIntFixture"],input="".join(q["name"]+" "+" ".join(map(str,q["args"]))+"\n" for q in queries),text=True,timeout=30).splitlines()
    assert len(actual)==len(original)==len(queries)
    counts={};steps=0;traps=0
    for q,v,want in zip(queries,actual,original):
        counts[q["name"]]=counts.get(q["name"],0)+1
        if want=="ArithmeticException":
            assert not v["ok"] and ("zero" in v["error"]),(q,v,want)
            traps+=1
        else:
            assert v["ok"] and v["result"]["result"]==int(want),(q,v,want)
            steps+=v["result"]["steps"]
    negative=[{"name":"blocked","args":[0],"budget":100},{"name":"exception","args":[0],"budget":100},
              {"name":"mix","args":[0,1,2],"budget":1},{"name":"mix","args":[0,1,2],"budget":0},
              {"name":"mix","args":[0,1,2147483648],"budget":100},{"name":"missing","args":[0],"budget":100}]
    res=subprocess.check_output([a.binary],input=json.dumps({"class_hex":raw.hex(),"queries":negative}),text=True,timeout=30)
    refused=json.loads(res)
    assert isinstance(refused,list),refused
    assert len(refused)==len(negative),(len(refused),len(negative))
    assert all(isinstance(x,dict) and x.get("ok") is False and
               isinstance(x.get("error"),str) and x["error"] for x in refused),refused
    result={"class_sha256":hashlib.sha256(raw).hexdigest(),"source_sha256":hashlib.sha256(fixture.read_bytes()).hexdigest(),
            "jdk":subprocess.check_output([a.jdk/"bin/javac","-version"],text=True).strip(),
            "scope":"authored pure static int methods; bounded differential, not whole-program verification",
            "vectors":len(queries),"exact_return_values":len(queries)-traps,"matching_arithmetic_traps":traps,
            "total_instruction_steps":steps,"per_method":counts,
            "negative_cases":[{"method":q["name"],"error":x["error"]} for q,x in zip(negative,refused)]}
    a.out.write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result,indent=2))
