#!/usr/bin/env python3
"""Exact structured comparison against original pinned Rust AST/class rules."""
import argparse,hashlib,json,pathlib,random,subprocess
p=argparse.ArgumentParser();p.add_argument("--native",required=True);p.add_argument("--rust",required=True);p.add_argument("--report",type=pathlib.Path,required=True);a=p.parse_args()
def file(text,path="src/demo/Test.java"):return {"path":path,"text":text}
cases=[]
def add(label,files,skip=False,probes=True,lines=(),names=()):
    cases.append((label,{"files":[file(f) if isinstance(f,str) else f for f in files],"skip":skip,"probes":probes,"lines":list(lines),"names":list(names),"most":[0,1,2,3,63,64,65,149,150,151,1024]}))
add("comments-and-expressions",["package demo; // top\n/* class */ class C { int x=0; void f(){ /* first */ f(/* argument */((x++)), a -> a+1, C::new); if(x==1){x=2;} Object k=new Object(){}; } }"])
add("class-shapes",["package p; class A {final int x=1;} class B {int x;} class C { {f();} } class D extends A {} abstract class E {} interface F {int N=2; void x();} record R(int n,String label){} record S(int n){ S { if(n<0) throw new Error(); }} class G<T>{ final T x=null; }"])
add("class-shapes-skip",["package p; class A {final int x=1;} enum E { A, B; } record R(int n){} class B { void f(){} }"],skip=True)
add("nested-reverse-order",["package p; class A { class I{} static class S{} class I2 {class Deep{} } } interface T{class Impl{final int x=0;}} enum E { X; class Hidden{} final int n=0; } @interface Ignore { class Nested{} } class B {}"])
add("cross-file-inheritance",[
 file("package a; class Base{ final int x=1;} class Abstract extends b.Other{}","a/Base.java"),
 file("package b; class Other{} class Base{final int y=2;} class Uses{ Object x=new a.Base(){};}","b/Other.java"),
 file("package c; class Z extends Foo<Bar>{} class Foo<T>{}","c/Z.java")])
add("interface-mixin-main",["package p; @Mod class Main{} @org.foo.Mod class Other{} @Mixin(Minecraft.class) abstract class M1 {} @Mixin(Hud.class) abstract class M2 {} @Mixin(value=Hud.class) abstract class M3 {} @x.Mixin(Other.class) abstract class M4 {} class Init implements SomeModInitializer {} interface I {}"])
add("field-name-collisions",["class C { final int foo_Bar=1; final int fooBar=2; static final int SOME__KEY=3; static final int SOME_KEY=4; } record R(int fooBar,int foo_Bar){} interface I{ int a=1,b=2; }"])
add("duplicate-field-malformed-java",["class C { int a=2,b; static final int a=3; final int c,d; }"])
add("enum-values",["enum E{ ONE, two, FOO_BAR(1), FooBar(2), Self, X {void m(){}}, Á; E(){} E(int x){} final int q=0; } enum Blank{} enum Good{ GREEN, BLUE; } enum Mut{ONE;int y;}"])
add("record-components",["package demo; record Reco(@Ann int i, /*x*/String name, java.util.List<String> stuff) { private static final int N=7; Reco {foo();} } record V(int n, String... labels){}"])
add("unicode-identifiers",["package café; class Éclair { final String naïve=\"你好\"; int μField=2; static int ÉX; void méthode(){int 東京=1; 東京++;} } enum État { É, NIÑO, NORMAL }"],names=["ÅB","éHTTP", "HTTPÉThing","foo_$Bar","__É__","a\u0301B","名A","A名B","éÉ","$Hello","__A___B_","as","host","invocation","x.y. Z <Q>","   x.y<z>  ","a.b.  ", "  .b.<c>", "", "\u00a0p.\u2003x\u00a0"])
add("lexical-typographical-names",[],names=["snake_case","camelCase","drawHUDLine","HUD_LINE","FOO2Bar","XMLHttpRequest","HTTP","one__two","__","_a","A$B","$","A","B","I","self","Self","Host","event","gen","yield","crate","abstract","break","p.A.B<Z>","p.A<B<C>>","a..b","p. x"])
add("malformed-error-recovery",["package p; public class C { public void f( { Object a = new ; int x = ((2; client. ; x = ; lambda -> ; } class D { final int ; }"])
add("malformed-leading-error",["@public class Foo { void f() { return; } } public class Bar { public int x = ; void g(){foo((});} }"])
add("malformed-comments-and-fields",["package /* p */ x.y /* q */; class A { /** doc */ private /* m*/ static final int a =1; void f(/*c*/ int x, /*z*/ int y){ x.foo(/*a*/ y); } }"])
add("height-64-boundary",["class A {void f(){int x="+("("*65)+"1"+(")"*65)+";}}"])
add("height-150-boundary",["class A {void f(){int x="+("("*151)+"1"+(")"*151)+";}}"])
add("lambda-method-reference-code",["class A { void m(){ int a=3; Object none=A.class; F f=A::m; F g=(x)->x; F h=new F(){int x;}; Object eq=a==3; } }"])
add("empty-input",[])
add("empty-source",[""])
add("code-size-utf8",[],lines=["","abc","é","日本語","🙂\n","a\r\nb","\0"])
add("code-boundary-exact",[],lines=["x"*((4<<20)-1)])
add("code-boundary-overrun",[],lines=["x"*(4<<20)])
add("code-boundary-one",[],lines=[""])
add("code-boundary-multiple",[],lines=["x"*(2<<20),"y"*((2<<20)-2)])
add("code-boundary-empty",[],lines=[])
add("primitive-array-type-grammar",["class A { final byte b=0; final short s=0; final int i=0; final long l=0; final float f=0; final double d=0; final boolean z=false; final char c='a'; final String x=null; final int[][] aa=null; final String[] ss=null; final int odd[] = null; final java.lang.String fq=null; }"])
add("generic-nested-typed-collections",["import java.util.*; class G { final List<Integer> i=null; final ArrayList<Long> l=null; final List<Float> f=null; final List<Double> d=null; final List<Boolean> b=null; final Set<String> s=null; final HashSet<Float> no=null; final Map<Integer,List<String>> m=null; final Map<Boolean, HashMap<String,Long>> mm=null; final Set<List<Integer>> sl=null; final List<int[]> la=null; final Set<int[]> sa=null; final List<?> w=null; final List<Character> ch=null; final java.util.List<Boolean> fq=null; final List<List<List<Boolean>>> nested=null; final List<Byte> bb=null; }"])
add("all-game-types",["import net.minecraft.core.BlockPos; import net.minecraft.world.level.ChunkPos; import net.minecraft.world.phys.Vec3; import net.minecraft.core.Direction; import net.minecraft.resources.Identifier; import net.minecraft.network.chat.Component; import net.minecraft.client.gui.GuiGraphicsExtractor; import org.joml.Matrix3x2fStack; import net.minecraft.client.gui.Font; import net.minecraft.client.Minecraft; import com.mojang.blaze3d.platform.Window; class Games { static BlockPos p; static ChunkPos c; static Vec3 v; static Direction dir; static Identifier id; static Component text; static GuiGraphicsExtractor g; static Matrix3x2fStack pose; static Font font; static Minecraft cli; static Window window; static net.minecraft.resources.ResourceLocation old; static net.minecraft.network.chat.MutableComponent mutable; static Set<BlockPos> kp; static Set<Vec3> no; static List<GuiGraphicsExtractor> gs; static Map<Identifier,Component> m; }"])
add("shape-fixed-point-dependency",["class Bad {final Unknown x=null;} class Middle {final Bad y=null;} class Top {final Middle z=null;} class Own {final Own self=null;} class MutualA {final MutualB b=null;} class MutualB {final MutualA a=null;} class Good{final int n=1;} class GoodParent{final Good g=null;} enum E{A,B;} class EnumUse{final E e=null;final Map<E,String> items=null;}"])
add("type-shadow-and-inner",[
 file("package p; class String { final int n=0;} class List<T>{} class Main {static String a; static List<Integer> b; final Inner i=null; static final class Inner{final int n=1;} static Inner ij;}","p/Main.java"),
 file("package q; import p.String; class Use {static String s; static p.Main.Inner nested; static Main.Inner no;}","q/Use.java")])
add("type-ambiguity-stops-search",[
 file("package p; class Name{} class X{ static Name x; }","p/A.java"),
 file("package p; class Name{}","p/B.java"),
 file("package q; import p.Name; class Name{} class Use{static Name x;}","q/Name.java")])
add("type-whitespace-and-package-quirks",[
 file("package p /* tail */; import net.minecraft.core . BlockPos; class C{ static BlockPos no; static net.minecraft.core.BlockPos yes; static java.util.List< /* comment */ Integer > list; }","p/C.java"),
 file("package p; class D {static C val; }","p/D.java")])
rng=random.Random(157)
for i in range(32):
    package=rng.choice(["","package p;","package test;"])
    values=rng.sample(["red","BLUE","X_Y","XY","Y","Self","é","mX","M_X"],rng.randrange(1,6))
    mod=rng.choice(["","final ","abstract "])
    m=rng.choice(["","static ","final ","static final "])
    body=rng.choice(["{}","{ class Inner{ } }","{static class Inner{ } }","{ int x; {x=0;} }","{int a=1,b=2; void x(){ Object y = new A(){};}}"])
    strings=package+" "+mod+"class A "+body+" class B extends A{"+m+"int n=2,l; } enum E{"+",".join(values)+";} record R(int a,long b){}"
    add("deterministic-grammar-"+str(i),[strings],skip=(i%7==0))
def execute(path,req):
    raw=json.dumps(req,ensure_ascii=False).encode()
    r=subprocess.run([path],input=raw,capture_output=True,timeout=120)
    if r.returncode:raise RuntimeError(f"{path} exit {r.returncode}: "+r.stderr.decode(errors="replace")[:500])
    return json.loads(r.stdout)
def diff(a,b,path="$"):
    if a==b:return None
    if type(a)!=type(b):return (path,a,b)
    if isinstance(a,dict):
        if a.keys()!=b.keys():return(path,a.keys(),b.keys())
        for k in a:
            d=diff(a[k],b[k],path+"."+k)
            if d:return d
    if isinstance(a,list):
        if len(a)!=len(b):return(path+".len",len(a),len(b))
        for i,(x,y) in enumerate(zip(a,b)):
            d=diff(x,y,path+f"[{i}]")
            if d:return d
    return(path,a,b)
report=[]
for label,req in cases:
    try:
        b=execute(a.native,req);r=execute(a.rust,req);d=diff(b,r)
        result={"case":label,"exact":d is None,"classes":len(r["classes"]),"nodes":sum(len(x) for x in r["nodes"]),"names":len(r["names"]),"code_size":r["code_size"]}
        if d:result["first_mismatch"]=[repr(v)[:500] for v in d]
    except Exception as e:result={"case":label,"exact":False,"error":str(e)}
    report.append(result)
    print(label,"exact" if result["exact"] else result,flush=True)
data={"native_sha256":hashlib.sha256(pathlib.Path(a.native).read_bytes()).hexdigest(),"rust_sha256":hashlib.sha256(pathlib.Path(a.rust).read_bytes()).hexdigest(),"cases":report,"exact":sum(x["exact"] for x in report),"total":len(report),"nodes":sum(x.get("nodes",0) for x in report),"classes":sum(x.get("classes",0) for x in report)}
a.report.write_text(json.dumps(data,indent=2)+"\n")
if data["exact"]!=data["total"]:raise SystemExit(1)
