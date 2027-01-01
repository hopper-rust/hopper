#!/usr/bin/env python3
"""Separate source-file retained identities, actual original/native and JVM."""
import argparse,json,tempfile
from pathlib import Path
from stateful_class_hook_differential import report,digest,invoke,summary
from nested_stateful_class_hook_differential import REG,DEFAULT
from cross_stateful_class_hook_differential import CROSS

SUPPORT="""package support;
import util.Utilities.Calc;
public final class Support {
 public static class Ledger {
  private static int tally=5;
  public static int bump(int n){tally+=Calc.adjust(n);return tally;}
  public static int value(){return tally;}
 }
}
"""
UTIL="""package util;
public final class Utilities {
 public static class Calc {public static int adjust(int n){return n*3+1;}}
}
"""
def main_source(cb=DEFAULT,members=CROSS,imp="import support.Support.Ledger;"):
    return f"""package demo; {imp}
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import java.util.List; import java.util.ArrayList;
public final class Main implements ClientModInitializer {{
 static class State {{{members}}}
 public void onInitializeClient(){{ClientTickEvents.END_CLIENT_TICK.register(client -> {{{cb}}});}}
}}
"""
def files(main=None,support=SUPPORT,util=UTIL,util_path="util/Utilities.java"):
    out={"demo/Main.java":main or main_source(),"support/Support.java":support}
    if util is not None:out[util_path]=util
    return out
def cases():
    yield "three_files_transitive_retained_ledger_pure_calc",files(),True
    yield "three_files_callback_public_ledger",files(main_source(
        "State.tick(Ledger.bump(2)); int n=State.size(); if(n>4) State.tick(n);")),True
    yield "two_files_cross_retained",files(main_source("State.tick(State.size()); if(client.isPaused()) return; State.tick(-3);"),
        SUPPORT.replace("import util.Utilities.Calc;","").replace("Calc.adjust(n)","n*2+1"),None),True
    m=main_source()
    for name,fs in [
        ("missing_explicit_import",files(main_source(imp=""))),
        ("wildcard_import",files(main_source(imp="import support.Support.*;"))),
        ("nonpublic_nested_class",files(support=SUPPORT.replace("public static class Ledger","static class Ledger"))),
        ("nonpublic_carrier",files(support=SUPPORT.replace("public final class Support","final class Support"))),
        ("nonpublic_foreign_method",files(support=SUPPORT.replace("public static int bump","static int bump"))),
        ("wrong_utility_import",files(support=SUPPORT.replace("import util.Utilities.Calc;","import fake.Utilities.Calc;"))),
        ("private_foreign_method",files(util=UTIL.replace("public static int adjust","private static int adjust"))),
        ("direct_cross_file_field",files(m.replace("Ledger.value()","Ledger.tally"),support=SUPPORT.replace("private static int tally","public static int tally"))),
        ("cross_initializer_dependency",files(support=SUPPORT.replace("tally=5","tally=Calc.adjust(5)"))),
        ("carrier_initializer",files(support=SUPPORT.replace("public static class Ledger","static { Calc.adjust(1); } public static class Ledger"))),
        ("module_name_collision",files(support=SUPPORT.replace("util.Utilities.Calc","util.Support.Calc"),util=UTIL.replace("class Utilities","class Support"),util_path="util/Support.java")),
        ("wrong_public_filename",files(util_path="util/Other.java")),
        ("instance_qualifier",files(m.replace("int m=Ledger.bump(n);","Ledger alias=null; int m=alias.bump(n);"))),
        ("partial_callback",files(main_source("State.tick(2); foreign(State.size());")))
    ]:yield name,fs,False

def jvm(java,sources):
    runner="""package demo;
import support.Support.Ledger;
import java.util.List;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Runner {
 static Object field(String name)throws Exception {
  var f=Main.State.class.getDeclaredField(name);f.setAccessible(true);return f.get(null);
 }
 static void observe(int i,boolean paused,int calls)throws Exception {
  List<?> seen=(List<?>)field("SEEN");int[] a=(int[])field("SLOTS");
  String last=seen.isEmpty()?"empty":String.valueOf(seen.get(seen.size()-1));
  System.out.println(i+"|"+paused+"|"+calls+"|"+field("ticks")+"|"+Main.State.size()+"|"+Main.State.shown()+"|"+seen.size()+"|"+last+"|"+a[0]+","+a[1]+"|"+Ledger.value());
 }
 public static void main(String[] args)throws Exception {
  new Main().onInitializeClient();observe(-1,false,0);
  for(int n=0;n<5001;n++){
   boolean paused=n%7==0||n%13==0;
   var c=new ClientTickEvents.Client(paused);ClientTickEvents.END_CLIENT_TICK.fire(c);observe(n,paused,c.calls);
  }
 }
}
"""
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        all_files={**sources,"demo/Runner.java":runner,"net/fabricmc/api/ClientModInitializer.java":"package net.fabricmc.api; public interface ClientModInitializer {void onInitializeClient();}",
                   "net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java":REG}
        paths=[]
        for name,text in all_files.items():
            f=root/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text);paths.append(f)
        b=invoke([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",root,*paths],root,90)
        if b.returncode:return summary(b)
        return summary(invoke([java,"-cp",root,"demo.Runner"],root,90))

def rust_run(rustc,repo,raw,release=False):
    classes=raw.get("classes",[]);blocks=raw.get("hooks",{}).get("client_tick_post",[])
    if len(classes)<2 or len(blocks)!=1 or raw["converted"]!=raw["statements"] or any("TODO (Java)" in l for l in blocks[0]["lines"]):
        return {"ok":False,"error":"Incomplete emitted modules or callback"}
    hook="\n".join(blocks[0]["lines"])
    kept=(repo/"core/src/convert/classes/kept.txt").read_text()
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);sub=root/"classes";sub.mkdir()
        mods=[]
        for n,code in classes:(sub/f"{n}.rs").write_text(code);mods.append(f"pub mod {n};")
        p=root/"main.rs";binary=root/"run"
        p.write_text(f"""mod classes {{
{kept}
{chr(10).join(mods)}
}}
use classes::main::State;
use classes::support::Ledger;
use std::cell::Cell;
struct Host{{paused:bool,calls:Cell<i32>}}
impl Host{{fn is_paused(&self)->bool{{self.calls.set(self.calls.get()+1);self.paused}}}}
fn tick(host:&Host){{{hook}}}
fn observe(i:i32,paused:bool,calls:i32){{
 let seen=State::seen().read();let latest=seen.last().map(|n|n.to_string()).unwrap_or_else(||"empty".to_string());let a=State::slots().read();
 println!("{{i}}|{{paused}}|{{calls}}|{{}}|{{}}|{{}}|{{}}|{{}}|{{}},{{}}|{{}}",State::ticks().get(),State::size(),State::shown().unwrap_or_else(||"null".to_string()),seen.len(),latest,a[0],a[1],Ledger::value());
}}
fn main(){{
 observe(-1,false,0);
 for n in 0..5001{{let paused=n%7==0||n%13==0;let host=Host{{paused,calls:Cell::new(0)}};tick(&host);observe(n,paused,host.calls.get());}}
}}
""")
        b=invoke([rustc,p,"--edition=2021","-o",binary]+(["-O"] if release else []),root,90)
        if b.returncode:return summary(b)
        return summary(invoke([binary],root,90))

def projection(raw):
    # The original and native complete reports are retained verbatim. This
    # compares the full non-code report projection and exact public module
    # identities/imports/class signatures, rather than requiring byte
    # equality for intentionally wrapping native method bodies or calls.
    modules=[]
    for name,body in raw.get("classes",[]):
        lines=body.splitlines()
        modules.append({"module":name,"imports":[l.strip() for l in lines if l.startswith("use super::")],
                        "classes":[l.strip() for l in lines if l.startswith("pub struct ")],
                        "public_signatures":[l.strip() for l in lines if l.lstrip().startswith("pub fn ") or l.lstrip().startswith("pub const ")]})
    rest={k:v for k,v in raw.items() if k not in ("classes","hooks")}
    return {"modules":modules,"hooks":{k:[b.get("file") for b in v] for k,v in raw.get("hooks",{}).items()},"other":rest}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("native","prior","rust","rustc","out"):p.add_argument("--"+key,required=True,type=Path)
    p.add_argument("--java",default="/usr/bin/java");p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    a=p.parse_args();rows=[]
    for name,sources,pos in cases():
        fs=[{"path":k,"text":v} for k,v in sources.items()]
        n=report(a.native,a.root,fs);o=report(a.rust,a.root,fs);old=report(a.prior,a.root,fs)
        row={"case":name,"positive":pos,"source":sources,"native_report":n,"original_report":o,"prior_report":old,
             "exact_original_report":n==o,"unchanged_prior":n==old}
        if pos:
            j=jvm(a.java,sources);nr=rust_run(a.rustc,a.root,n);orr=rust_run(a.rustc,a.root,o,True)
            row.update(jvm=j,native_debug=nr,original_release=orr,original_debug=rust_run(a.rustc,a.root,o),
                native_jvm_equal=j.get("ok") and nr.get("ok") and j.get("stdout_sha256")==nr.get("stdout_sha256"),
                original_release_jvm_equal=j.get("ok") and orr.get("ok") and j.get("stdout_sha256")==orr.get("stdout_sha256"))
            row["module_names_match_original"]=[m for m,_ in n["classes"]]==[m for m,_ in o["classes"]]
            row["native_projection"]=projection(n);row["original_projection"]=projection(o)
            row["projection_match_original"]=row["native_projection"]==row["original_projection"]
        rows.append(row);print(name,n["converted"],len(n.get("classes",[])),row["unchanged_prior"],row.get("native_jvm_equal"),row.get("original_release_jvm_equal"),flush=True)
    proof={"scope":"Actual source-file explicit public nested identities, original and native folder CLIs, stock Kept runtime, real JVM Fabric registration stub",
           "native_sha256":digest(a.native),"prior_sha256":digest(a.prior),"rust_sha256":digest(a.rust),"kept_source_sha256":digest(a.root/"core/src/convert/classes/kept.txt"),"rows":rows}
    a.out.write_text(json.dumps(proof,indent=2)+"\n")
    assert all(r.get("native_jvm_equal") and r.get("original_release_jvm_equal") and r.get("module_names_match_original") and r.get("projection_match_original") and r["native_report"]["converted"]>r["prior_report"]["converted"] for r in rows if r["positive"])
    assert all(r["unchanged_prior"] for r in rows if not r["positive"])
if __name__=="__main__":main()
