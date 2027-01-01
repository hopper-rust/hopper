#!/usr/bin/env python3
"""Differentially compile and execute retained collection and game-value mappings.

Both real Hopper executables read identical Java sources. Their emitted class
modules run with the exact original Kept helper; game cases use the real SDK.
"""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for flag in ("rust","blood","upstream","rustc"):
    p.add_argument("--"+flag,type=pathlib.Path,required=True)
p.add_argument("--sdk",type=pathlib.Path,required=True)
p.add_argument("--cargo",type=pathlib.Path,required=True)
a=p.parse_args()
rust,blood,upstream,rustc,sdk,cargo=(getattr(a,x).resolve() for x in ("rust","blood","upstream","rustc","sdk","cargo"))
LIST="import java.util.List; import java.util.ArrayList;"
GAME="import net.minecraft.core.BlockPos; import net.minecraft.core.Direction; import net.minecraft.world.phys.Vec3; import net.minecraft.ChatFormatting; import net.minecraft.network.chat.Component;"
PURE=[
    ("list_reentrant_read",LIST+" class Demo {private static final List<Integer> SEEN=new ArrayList<>(); static void f(int n){SEEN.add(n);SEEN.add(SEEN.size());} static int run(){return SEEN.size()+SEEN.get(1);} }","{Demo::f(5); let a=Demo::run(); Demo::f(9); (a, Demo::run())}"),
    ("list_string",LIST+' class Demo {private static final List<String> SEEN=new ArrayList<>(); static void f(String s){SEEN.add(s);SEEN.set(0,s+"!");} static boolean run(String s){return SEEN.contains(s)||SEEN.isEmpty();} static String first(){return SEEN.get(0);} }','{let empty=Demo::run("foo"); Demo::f("hello"); (empty,Demo::run("hello!"),Demo::run("hello"),Demo::first())}'),
    ("list_positional",LIST+" class Demo {private static final List<Integer> SEEN=new ArrayList<>(); static void f(int n){SEEN.add(n);SEEN.add(0,n+1);SEEN.remove(0);} static int value(){return SEEN.get(0);} static void reset(){SEEN.clear();} static int size(){return SEEN.size();} }","{Demo::f(17); let a=Demo::value(); Demo::f(30); let b=Demo::size(); Demo::reset(); (a,b,Demo::size())}"),
    ("list_self_get",LIST+" class Demo {private static final List<Integer> SEEN=new ArrayList<>(); static void f(int n){SEEN.add(n);SEEN.add(SEEN.get(0));} static int read(){return SEEN.get(1)+SEEN.size();} }","{Demo::f(41); Demo::read()}"),
    ("state_string",'class Demo {private static String last=""; static void put(String s){last=s;} static String show(){return last+"!";} }','{let pre=Demo::show(); Demo::put("🔥"); (pre,Demo::show())}'),
]
GAME_CASES=[
    ("vec_chain",GAME+" class Demo {static double f(Vec3 a,Vec3 b){return a.add(b).subtract(a).distanceTo(b);} }","Demo::f([1.0,2.0,3.0],[-1.0,0.5,9.0])"),
    ("vec_dot",GAME+" class Demo {static double f(Vec3 a,Vec3 b){return a.multiply(b).dot(a)+b.lengthSqr();} }","Demo::f([1.0,2.0,3.0],[2.0,3.0,-1.0])"),
    ("vec_length",GAME+" class Demo {static double f(Vec3 v){return v.length()+v.horizontalDistance();} }","Demo::f([3.0,4.0,0.0])"),
    ("vec_corner",GAME+" class Demo {static BlockPos f(BlockPos p){return BlockPos.containing(Vec3.atCenterOf(p));} }","Demo::f(mod_api::BlockPos::new(-3,10,5))"),
    ("pos_offset",GAME+" class Demo {static BlockPos f(BlockPos p,BlockPos q){return p.offset(q).subtract(q);} }","Demo::f(mod_api::BlockPos::new(-1,2,3),mod_api::BlockPos::new(4,5,-9))"),
    ("pos_negative",GAME+" class Demo {static BlockPos f(BlockPos p){return p.below(-2);} }","Demo::f(mod_api::BlockPos::new(3,5,-2))"),
    ("pos_relative",GAME+" class Demo {static BlockPos f(BlockPos p,Direction d,int n){return p.relative(d,n).atY(5);} }","Demo::f(mod_api::BlockPos::new(3,4,7),mod_api::Direction::West,2)"),
    ("pos_distance",GAME+" class Demo {static double f(BlockPos p,BlockPos q){return p.distManhattan(q)+p.distSqr(q);} }","Demo::f(mod_api::BlockPos::new(1,2,3),mod_api::BlockPos::new(-3,2,7))"),
    ("pos_string",GAME+" class Demo {static String f(BlockPos p){return p.toShortString();} }","Demo::f(mod_api::BlockPos::new(1,-2,3))"),
    ("direction_ordinal",GAME+" class Demo {static int f(Direction d){return d.ordinal()+d.getOpposite().get3DDataValue();} }","Demo::f(mod_api::Direction::South)"),
    ("fresh_text_style",GAME+' class Demo {static Component f(int n){return Component.literal("a").withStyle(ChatFormatting.RED,ChatFormatting.BOLD).append("b");} }',"Demo::f(7)"),
]
REFUSALS=[
    ("escaped_list",LIST+" class Demo {private static final List<Integer> S=new ArrayList<>(); static void lost(int a){S.add(a);unknown(S);} static int f(){return S.size()+1;} static int safe(int a){return a+1;} }","pub fn f("),
    ("public_list",LIST+" class Demo {public static final List<Integer> S=new ArrayList<>(); static int f(){return S.size()+1;} static int safe(int a){return a+1;} }","pub fn f("),
    ("wrong_import","import x.List; import java.util.ArrayList; class Demo {private static final List<Integer> S=new ArrayList<>(); static int f(){return S.size()+1;} static int safe(int a){return a+1;} }","pub fn f("),
    ("null_state",'class Demo {private static String s=""; static void lost(){s=null;} static String f(){return s+"!";} static int safe(int a){return a+1;} }',"pub fn f("),
    ("shared_text",GAME+' class Demo {static Component f(Component c){return c.append("x");} static int safe(int a){return a+1;} }',"pub fn f("),
]
def call(cmd,**kw):
    r=subprocess.run([str(x) for x in cmd],text=True,capture_output=True,timeout=120,**kw)
    if r.returncode: raise RuntimeError((cmd,r.stderr))
    return r.stdout
def harness(cases,kept):
    parts=[]; invocations=[]
    for name,code,invocation in cases:
        parts.append("mod "+name+" {\n"+kept+"\n mod demo {\n"+code+"\n}\npub fn run(){ use demo::Demo; println!(\""+name+": {:?}\","+invocation+");}\n}")
        invocations.append(name+"::run();")
    return "#![allow(dead_code,unused_variables,unused_mut,unused_parens)]\n"+"\n".join(parts)+"\nfn main(){\n"+"\n".join(invocations)+"\n}\n"
with tempfile.TemporaryDirectory(prefix="hopper-classes-state-") as d:
    d=pathlib.Path(d); kept=(upstream/"core/src/convert/classes/kept.txt").read_text()
    def convert(n,java):
        folder=d/(n+"-java");folder.mkdir()
        source="package demo; "+java
        (folder/"Demo.java").write_text(source)
        old=json.loads(call([rust,"convert",folder,"--json"],cwd=upstream))["classes"]
        new=json.loads(call([blood],input=json.dumps([{"path":"Demo.java","text":source}]),cwd=upstream))["classes"]["files"]
        return dict(old).get("demo",""),dict(new).get("demo","")
    report={}
    for group,cases in (("state",PURE),("game",GAME_CASES)):
        modules=[[],[]]
        for n,java,invoke in cases:
            pair=convert(n,java)
            assert all(pair),n
            for variant,code in zip(modules,pair):variant.append((n,code,invoke))
        values=[]
        for i,parts in enumerate(modules):
            code=harness(parts,kept)
            if group=="state":
                path=d/f"state-{i}.rs";path.write_text(code); exe=d/f"state-{i}"
                call([rustc,"--edition=2024","-O",path,"-o",exe]);values.append(call([exe]))
            else:
                crate=d/f"game-{i}"; (crate/"src").mkdir(parents=True)
                (crate/"src"/"main.rs").write_text(code)
                (crate/"Cargo.toml").write_text('[package]\nname="hopper-classes-state-differential"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path="'+str(sdk/"crates/horizon-mod-api")+'"}\n')
                values.append(call([cargo,"run","--offline","--quiet","--manifest-path",crate/"Cargo.toml"],cwd=crate))
        assert values[0]==values[1], (group,values)
        report[group]={"matched":True,"cases":len(cases),"values":values[0].splitlines()}
    report["refusals"]={}
    for n,java,method in REFUSALS:
        old,new=convert(n,java)
        assert "pub fn safe(" in new and method not in new,n
        report["refusals"][n]={"blood_refused":True,"upstream_refused":method not in old}
    print(json.dumps(report,indent=2))
