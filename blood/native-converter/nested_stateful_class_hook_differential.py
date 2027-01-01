#!/usr/bin/env python3
"""Original/default folder conversion plus actual JVM registration and native Rust hooks.

The JVM test uses two minimal Fabric API stubs for registration and pause state;
no game runtime, loader ABI, threading or .hmod behavior is asserted.
"""
import argparse
import json
from pathlib import Path
import tempfile

from stateful_class_hook_differential import invoke, report, digest, summary

IMPORTS = "import java.util.List; import java.util.ArrayList; "
FABRIC = """import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
"""
MIXED = """private static int ticks;
private static String last=null;
private static final List<Integer> SEEN=new ArrayList<>();
private static final int[] SLOTS={1,2};
static void add(int n){ticks+=n;SEEN.add(n);SEEN.add(SEEN.size());last="a"+n;}
static void tick(int n){add(n);SLOTS[0]+=n;}
static int size(){return ticks+SEEN.size()+SLOTS[0];}
static String shown(){if(last==null)return "none";return last;}
"""
RESET = """private static int ticks; private static boolean on=true;
private static String last=null; private static final List<Integer> SEEN=new ArrayList<>();
private static final int[] SLOTS={1,2};
static void tick(int n){if(n>0){on=!on;last="yes"+n;}else{last=null;}ticks+=n;SEEN.add(n);}
static int size(){return ticks+SLOTS[1]+SEEN.size();}
static boolean ready(){return on;}
static String shown(){if(last==null)return "none";return last;}
"""
DEFAULT = "if (client.isPaused()) return; State.tick(2); int n=State.size(); if(n>4) State.tick(n);"

def source(callback=DEFAULT, members=MIXED, outer="", prefix="", imports=IMPORTS, event="END_CLIENT_TICK"):
    return FABRIC+imports+f"""class Main implements ClientModInitializer {{
{outer}
static class State {{
{members}
}}
@Override public void onInitializeClient() {{
{prefix}
ClientTickEvents.{event}.register(client -> {{ {callback} }});
}}
}}
"""

def cases():
    yield "mixed_retained_end_tick", source(), True, True, False, "client_tick_post"
    yield "nullable_bool_const_array_start_tick", source(
        "int n=State.size(); if(State.ready() && client.isPaused()) return; State.tick(n);",
        RESET,event="START_CLIENT_TICK"), True, False, True, "client_tick_pre"
    transit=MIXED.replace("SEEN.add(n);SEEN.add(SEEN.size());","record(n);").replace(
        "static void tick(int n)", "static void record(int n){SEEN.add(n);SEEN.add(SEEN.size());} static void tick(int n)")
    yield "nested_static_arguments_order", source(
        "State.tick(State.size()); State.tick(1); if(client.isPaused()) return; State.tick(-3);",
        transit), True, True, False, "client_tick_post"
    for name,s in [
        ("direct_outer_field",source("State.ticks++; State.tick(2);")),
        ("unknown_callback",source("State.tick(2); unknown(State.size());")),
        ("instance_qualified_static",source("State state=null; state.tick(2);")),
        ("list_alias",source("State.tick(2);",MIXED+"static void alias(){List<Integer> copy=SEEN;copy.add(2);}")),
        ("external_escape",source("State.tick(2);",MIXED+"static void escape(){foreign(SEEN);}")),
        ("uncertain_array_index",source("State.tick(2);",MIXED+"static void uncertain(int n){SLOTS[n]=n;}")),
        ("unproved_local_array",source("State.tick(2);",MIXED+"static void local(int n){int[] a={1,2};a[n]=n;}")),
        ("string_reference_identity",source("State.tick(2);",MIXED+'static boolean eq(){return last=="a2";}')),
        ("wrong_generic_constructor",source("State.tick(2);",MIXED.replace("new ArrayList<>()","new ArrayList<String>()"))),
        ("outer_initializer",source("State.tick(2);",outer="int x=State.size();")),
        ("outer_static_initializer",source("State.tick(2);",outer="static {State.tick(1);}")),
        ("alternate_method",source("State.tick(2);",outer="void other(){State.tick(1);}")),
        ("pre_registration_state_write",source("State.tick(2);",prefix="State.tick(1);")),
        ("unresolved_imports",source("State.tick(2);",imports="")),
        ("unchecked_division",source("State.tick(2); int n=State.size()/2; State.tick(n);")),
        ("synchronized_method",source("State.tick(2);",MIXED.replace("static void tick(int n)","static synchronized void tick(int n)"))),
    ]:
        yield name,s,False,False,False,""

REG = """package net.fabricmc.fabric.api.client.event.lifecycle.v1;
import java.util.function.Consumer;
public final class ClientTickEvents {
 public static class Client {
  private final boolean paused;
  public int calls;
  public Client(boolean paused){this.paused=paused;}
  public boolean isPaused(){calls++;return paused;}
 }
 public static class Event {
  public Consumer<Client> listener;
  public void register(Consumer<Client> callback){
   if(listener!=null)throw new IllegalStateException("duplicate");listener=callback;
  }
  public void fire(Client client){if(listener==null)throw new IllegalStateException("missing");listener.accept(client);}
 }
 public static final Event END_CLIENT_TICK=new Event(), START_CLIENT_TICK=new Event();
}
"""
def java_runtime(java,text,array_mutable,has_bool,hook,ledger=False):
    event="START_CLIENT_TICK" if hook=="client_tick_pre" else "END_CLIENT_TICK"
    bool_read='+"|"+Main.State.ready()' if has_bool else ""
    ledger_read='+"|"+Main.Ledger.value()' if ledger else ""
    with tempfile.TemporaryDirectory() as d:
        root=Path(d)
        inputs={"Main.java":text,
            "net/fabricmc/api/ClientModInitializer.java":"package net.fabricmc.api; public interface ClientModInitializer {void onInitializeClient();}",
            "net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java":REG,
            "Runner.java":f"""import java.util.List;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Runner {{
 static Object field(String name)throws Exception {{
  var f=Main.State.class.getDeclaredField(name);f.setAccessible(true);return f.get(null);
 }}
 static void observe(int index,boolean paused,int calls)throws Exception {{
  List<?> seen=(List<?>)field("SEEN");
  int[] a=(int[])field("SLOTS");
  String latest=seen.isEmpty()?"empty":String.valueOf(seen.get(seen.size()-1));
  System.out.println(index+"|"+paused+"|"+calls+"|"+field("ticks")+"|"+Main.State.size()+"|"+Main.State.shown()+"|"+seen.size()+"|"+latest+"|"+a[0]+","+a[1]{bool_read}{ledger_read});
 }}
 public static void main(String[] args)throws Exception {{
  new Main().onInitializeClient();
  observe(-1,false,0);
  for(int n=0;n<5001;n++){{
   boolean paused=(n%7==0)||(n%13==0);
   var c=new ClientTickEvents.Client(paused);
   ClientTickEvents.{event}.fire(c);
   observe(n,paused,c.calls);
  }}
 }}
}}
"""}
        paths=[]
        for fname,data in inputs.items():
            p=root/fname;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data);paths.append(p)
        built=invoke([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",root,*paths],root,90)
        if built.returncode:return summary(built)
        return summary(invoke([java,"-cp",root,"Runner"],root,90))

def rust_runtime(rustc,repo,raw,array_mutable,has_bool,hook,release=False,ledger=False):
    classes=raw.get("classes",[])
    blocks=raw.get("hooks",{}).get(hook,[])
    if len(classes)!=1 or len(blocks)!=1 or raw["converted"]!=raw["statements"] or any("TODO (Java)" in x for x in blocks[0]["lines"]):
        return {"ok":False,"error":"Incomplete class/hook output"}
    module,code=classes[0]
    arr="State::slots().read()" if array_mutable else "State::SLOTS"
    bool_read='out.push_str(&format!("|{}",State::ready()));' if has_bool else ""
    ledger_read=f'out.push_str(&format!("|{{}}",classes::{module}::Ledger::value()));' if ledger else ""
    kept=(repo/"core/src/convert/classes/kept.txt").read_text()
    hook_text="\n".join(blocks[0]["lines"])
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);sub=root/"classes";sub.mkdir();(sub/f"{module}.rs").write_text(code)
        p=root/"main.rs";bin=root/"run"
        p.write_text(f"""mod classes {{
{kept}
pub mod {module};
}}
use classes::{module}::State;
use std::cell::Cell;
struct Host {{ paused:bool,calls:Cell<i32> }}
impl Host {{ fn is_paused(&self)->bool {{self.calls.set(self.calls.get()+1);self.paused}} }}
fn tick(host:&Host){{
{hook_text}
}}
fn observe(index:i32,paused:bool,calls:i32){{
 let seen=State::seen().read();
 let latest=seen.last().map(|n|n.to_string()).unwrap_or_else(||"empty".to_string());
 let a={arr};
 let mut out=format!("{{}}|{{}}|{{}}|{{}}|{{}}|{{}}|{{}}|{{}}|{{}},{{}}",index,paused,calls,State::ticks().get(),State::size(),State::shown().unwrap_or_else(||"null".to_string()),seen.len(),latest,a[0],a[1]);
 {bool_read}
 {ledger_read}
 println!("{{out}}");
}}
fn main(){{
 observe(-1,false,0);
 for n in 0..5001 {{
  let paused=n%7==0||n%13==0;
  let host=Host{{paused,calls:Cell::new(0)}};
  tick(&host);observe(n,paused,host.calls.get());
 }}
}}
""")
        built=invoke([rustc,p,"--edition=2021","-o",bin]+(["-O"] if release else []),root,90)
        if built.returncode:return summary(built)
        return summary(invoke([bin],root,90))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("native","prior","rust","rustc","out"):p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--java",default="/usr/bin/java")
    p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    a=p.parse_args();rows=[]
    for name,text,pos,mut,has_bool,hook in cases():
        fs=[{"path":"Main.java","text":text}]
        old=report(a.prior,a.root,fs);native=report(a.native,a.root,fs);original=report(a.rust,a.root,fs)
        row={"case":name,"source":text,"positive":pos,"prior_converted":old["converted"],"native_converted":native["converted"],
             "original_converted":original["converted"],"prior_classes":len(old.get("classes",[])),"native_classes":len(native.get("classes",[])),
             "original_classes":len(original.get("classes",[])),"exact_original_report":native==original,
             "unchanged_prior":native==old,"native_class_files":native.get("classes",[]),"native_hooks":native.get("hooks",{}),
             "original_class_files":original.get("classes",[]),"original_hooks":original.get("hooks",{})}
        if pos:
            j=java_runtime(a.java,text,mut,has_bool,hook)
            n=rust_runtime(a.rustc,a.root,native,mut,has_bool,hook)
            r=rust_runtime(a.rustc,a.root,original,mut,has_bool,hook,True)
            orig_debug=rust_runtime(a.rustc,a.root,original,mut,has_bool,hook)
            row.update(jvm=j,native_debug=n,original_release=r,original_debug=orig_debug,
                native_jvm_equal=j.get("ok") and n.get("ok") and j.get("stdout_sha256")==n.get("stdout_sha256"),
                original_release_jvm_equal=j.get("ok") and r.get("ok") and j.get("stdout_sha256")==r.get("stdout_sha256"))
        rows.append(row)
        print(name,row["native_converted"],row["native_classes"],row["unchanged_prior"],row.get("native_jvm_equal"),row.get("original_release_jvm_equal"),flush=True)
    proof={"scope":"Actual native/default and unchanged original folder CLI; compiled JVM Fabric API registration stubs and stock Kept generated Rust callback, repeated state and host call order",
        "native_sha256":digest(a.native),"prior_sha256":digest(a.prior),"rust_sha256":digest(a.rust),
        "kept_source_sha256":digest(a.root/"core/src/convert/classes/kept.txt"),"rows":rows}
    a.out.write_text(json.dumps(proof,indent=2)+"\n")
    if not all(r.get("native_jvm_equal") and r.get("original_release_jvm_equal") and r["native_converted"]>r["prior_converted"] for r in rows if r["positive"]):
        raise SystemExit("Admitted callback/runtime mismatch")
    if not all(r["unchanged_prior"] for r in rows if not r["positive"]):
        raise SystemExit("Negative/control report changed")

if __name__=="__main__":main()
