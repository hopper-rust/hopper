#!/usr/bin/env python3
"""Actual captured Cloth Config alias/nested-setting route and SDK/runtime proof."""
import argparse,json,tempfile,hashlib
from pathlib import Path
from stateful_class_hook_differential import invoke,report,digest,summary
from nested_stateful_class_hook_differential import REG

CONFIG="""package demo;
import me.shedaniel.autoconfig.AutoConfig;
import me.shedaniel.autoconfig.ConfigData;
import me.shedaniel.autoconfig.annotation.Config;
import me.shedaniel.autoconfig.annotation.ConfigEntry;
@Config(name="demo")
public class ModConfig implements ConfigData {
 public boolean hideCrosshair=true;
 @ConfigEntry.BoundedDiscrete(min=1,max=20) public int size=5;
 public int unbounded=3;
 public Mode mode=Mode.RIGHT;
 @ConfigEntry.Gui.Excluded public boolean secret;
 public transient boolean now;
 public static boolean shared;
 @ConfigEntry.Gui.CollapsibleObject public Hud hud=new Hud();
 public enum Mode {LEFT, RIGHT, IN_THE_MIDDLE;}
 public static class Hud {public boolean shown;private boolean big=false;public boolean isBig(){return big;}}
 public static ModConfig get(){return AutoConfig.getConfigHolder(ModConfig.class).getConfig();}
 public static void save(){AutoConfig.getConfigHolder(ModConfig.class).save();}
}
"""
DEFAULT="ModConfig c = ModConfig.get(); if (c.hideCrosshair) { c.hideCrosshair = false; } c.hud.shown = !c.hud.shown; ModConfig.save();"
def main_source(body=DEFAULT):
    return f"""package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import me.shedaniel.autoconfig.AutoConfig;
import me.shedaniel.autoconfig.serializer.GsonConfigSerializer;
import org.slf4j.Logger;
class Main implements ClientModInitializer {{
 static ModConfig config;
 static final Logger LOG=null;
 public void onInitializeClient(){{
  AutoConfig.register(ModConfig.class,GsonConfigSerializer::new);
  ClientTickEvents.END_CLIENT_TICK.register(client -> {{ {body} }});
 }}
}}
"""
def files(m=None,c=CONFIG):return {"Main.java":m or main_source(),"ModConfig.java":c}
def cases():
    yield "imported_registered_capture",files(),True
    yield "nested_negated_condition",files(main_source("ModConfig options=ModConfig.get(); if(!options.hud.shown){options.hideCrosshair=true;} options.hud.shown = !options.hud.shown; ModConfig.save();")),True
    yield "nested_condition_root_toggle",files(main_source("ModConfig c=ModConfig.get(); if(c.hud.shown){c.hud.shown=false;} c.hideCrosshair=!c.hideCrosshair; ModConfig.save();")),True
    m=main_source()
    for name,fs in [
        ("fake_autoconfig",files(m.replace("import me.shedaniel.autoconfig.AutoConfig;","import fake.AutoConfig;"))),
        ("unknown_serializer",files(m.replace("GsonConfigSerializer::new","CustomSerializer::new"))),
        ("fake_config_data",files(c=CONFIG.replace("import me.shedaniel.autoconfig.ConfigData;","import fake.ConfigData;"))),
        ("shadowed_holder_receiver",files(c=CONFIG.replace("public boolean hideCrosshair","public static AutoConfig AutoConfig; public boolean hideCrosshair"))),
        ("observable_save",files(c=CONFIG.replace("AutoConfig.getConfigHolder(ModConfig.class).save();","unknown();AutoConfig.getConfigHolder(ModConfig.class).save();"))),
        ("nested_alias_multiple_instances",files(c=CONFIG.replace("public Hud hud=new Hud();","public Hud hud=new Hud(); public Hud other=new Hud();"))),
        ("null_owned_field",files(c=CONFIG.replace("public Hud hud=new Hud();","public Hud hud=null;"))),
        ("excluded_owned",files(c=CONFIG.replace("Gui.CollapsibleObject","Gui.Excluded"))),
        ("transient_owned",files(c=CONFIG.replace("public Hud hud","public transient Hud hud"))),
        ("enum_initializer",files(c=CONFIG.replace("IN_THE_MIDDLE;","IN_THE_MIDDLE; static { unknown(); }"))),
        ("conditional_only_save",files(main_source("ModConfig c=ModConfig.get(); if(c.hideCrosshair){c.hud.shown=false;} ModConfig.save();"))),
        ("alias_reassigned",files(main_source("ModConfig c=ModConfig.get();c=other();c.hud.shown=false;ModConfig.save();"))),
        ("alias_escape",files(main_source("ModConfig c=ModConfig.get();foreign(c);c.hud.shown=false;ModConfig.save();"))),
        ("wrong_save_owner",files(main_source("ModConfig c=ModConfig.get();c.hud.shown=false;other.save();"))),
        ("side_effect_after_save",files(main_source("ModConfig c=ModConfig.get();c.hud.shown=false;ModConfig.save();foreign();"))),
        ("private_nested_access",files(c=CONFIG.replace("public boolean shown;","private boolean shown;"))),
        ("nested_inheritance",files(c=CONFIG.replace("static class Hud","static class Hud extends Unknown")))
    ]:yield name,fs,False
    # Exact original captured source remains a deliberately unresolved control.
    yield "raw_capture_6cc13d19_missing_imports",RAW,False

REG_AUTO="""package me.shedaniel.autoconfig;
import java.util.*;
import java.util.function.Function;
public final class AutoConfig {
 static final Map<Class<?>,Holder<?>> holders=new HashMap<>();
 public static <T extends ConfigData> void register(Class<T> cls,Function<Class<T>,?> factory){
  if(holders.containsKey(cls))throw new IllegalStateException("duplicate");
  factory.apply(cls);
  try{holders.put(cls,new Holder<T>(cls.getDeclaredConstructor().newInstance()));}
  catch(Exception e){throw new RuntimeException(e);}
 }
 @SuppressWarnings("unchecked") public static <T extends ConfigData> Holder<T> getConfigHolder(Class<T> cls){return (Holder<T>)holders.get(cls);}
 public static class Holder<T>{final T config;public int saves;Holder(T c){config=c;}
  public T getConfig(){return config;}public void save(){saves++;}
 }
}
"""
ENTRIES="""package me.shedaniel.autoconfig.annotation;
public final class ConfigEntry {
 public @interface BoundedDiscrete {int min() default 0;int max();}
 public static final class Gui {public @interface Excluded{} public @interface CollapsibleObject{}}
}
"""
def jvm(java,sources):
    runner="""package demo;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import me.shedaniel.autoconfig.AutoConfig;
class Runner {
 public static void main(String[] args){
  new Main().onInitializeClient();
  ModConfig c=ModConfig.get();
  for(int n=0;n<5001;n++){
   if(n%7==0)c.hideCrosshair=true;
   if(n%13==0)c.hud.shown=false;
   ClientTickEvents.END_CLIENT_TICK.fire(new ClientTickEvents.Client(false));
   System.out.println(n+"|"+c.hideCrosshair+"|"+c.hud.shown+"|"+c.size+"|"+c.mode+"|"+c.hud.isBig());
  }
  if(AutoConfig.getConfigHolder(ModConfig.class).saves!=5001)throw new AssertionError("unexpected Java save count");
 }
}
"""
    with tempfile.TemporaryDirectory() as d:
        root=Path(d); entries={**sources,"Runner.java":runner,
            "net/fabricmc/api/ClientModInitializer.java":"package net.fabricmc.api; public interface ClientModInitializer {void onInitializeClient();}",
            "net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java":REG,
            "org/slf4j/Logger.java":"package org.slf4j; public interface Logger{}",
            "me/shedaniel/autoconfig/ConfigData.java":"package me.shedaniel.autoconfig; public interface ConfigData{}",
            "me/shedaniel/autoconfig/AutoConfig.java":REG_AUTO,
            "me/shedaniel/autoconfig/serializer/GsonConfigSerializer.java":"package me.shedaniel.autoconfig.serializer;public class GsonConfigSerializer<T>{public GsonConfigSerializer(Class<T> cls){}}",
            "me/shedaniel/autoconfig/annotation/Config.java":"package me.shedaniel.autoconfig.annotation;public @interface Config{String name();}",
            "me/shedaniel/autoconfig/annotation/ConfigEntry.java":ENTRIES}
        paths=[]
        for name,text in entries.items():
            f=root/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text);paths.append(f)
        c=invoke([java,"-m","jdk.compiler/com.sun.tools.javac.Main","-d",root,*paths],root,90)
        if c.returncode:return summary(c)
        return summary(invoke([java,"-cp",root,"demo.Runner"],root,90))
def rust_run(rustc,raw):
    blocks=raw.get("hooks",{}).get("client_tick_post",[])
    if len(blocks)!=1 or raw["converted"]!=raw["statements"] or any("TODO" in l for l in blocks[0]["lines"]):
        return {"ok":False,"error":"Incomplete Horizon hook"}
    hook="\n".join(blocks[0]["lines"])
    with tempfile.TemporaryDirectory() as d:
        root=Path(d);p=root/"main.rs";binary=root/"run"
        p.write_text(f"""use std::cell::RefCell;
use std::collections::BTreeMap;
const ID:&str="demo";
struct Host{{settings:RefCell<BTreeMap<String,bool>>}}
impl Host {{
 fn setting_bool(&self,name:&str)->Option<bool>{{self.settings.borrow().get(name).copied()}}
 fn set_setting(&self,id:&str,name:&str,value:&str){{assert_eq!(id,ID);self.settings.borrow_mut().insert(name.to_string(),value.parse().unwrap());}}
}}
fn tick(host:&Host){{{hook}}}
fn main(){{
 let host=Host{{settings:RefCell::new(BTreeMap::new())}};
 for n in 0..5001{{
  if n%7==0{{host.set_setting(ID,"hide_crosshair","true");}}
  if n%13==0{{host.set_setting(ID,"shown","false");}}
  tick(&host);
  println!("{{n}}|{{}}|{{}}|5|RIGHT|false",host.setting_bool("hide_crosshair").unwrap_or(true),host.setting_bool("shown").unwrap_or(false));
 }}
}}
""")
        c=invoke([rustc,p,"--edition=2021","-o",binary],root,90)
        if c.returncode:return summary(c)
        return summary(invoke([binary],root,90))
PROJ=("hooks","sunrise","settings","classes","variables","converted","statements","kept","key_defaults")
def core(exe,repo,fs,original=False):
    import subprocess
    args=[str(exe)]+([str(repo/"library")] if original else [])
    r=subprocess.run(args,input=json.dumps(fs),text=True,capture_output=True,cwd=repo,timeout=90)
    if r.returncode:raise RuntimeError(r.stderr)
    v=json.loads(r.stdout)
    if not original:v["classes"]=v["classes"]["files"]
    return v
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("native","backend","prior","prior-backend","rust","oracle","rustc","out"):p.add_argument("--"+k,required=True,type=Path)
    p.add_argument("--java",default="/usr/bin/java");p.add_argument("--root",type=Path,default=Path(__file__).resolve().parents[2])
    a=p.parse_args();rows=[]
    for name,sources,positive in cases():
        fs=[{"path":k,"text":v} for k,v in sorted(sources.items())]
        native=report(a.native,a.root,fs);prior=report(a.prior,a.root,fs);orig=report(a.rust,a.root,fs)
        now=core(a.backend,a.root,fs);old=core(a.prior_backend,a.root,fs);reference=core(a.oracle,a.root,fs,True)
        row={"case":name,"positive":positive,"source":sources,"native_cli":native,"original_cli":orig,"prior_cli":prior,
             "native_core":now,"original_core":reference,"prior_core":old,"exact_cli":native==orig,
             "exact_original_core_projection":all(now[k]==reference[k] for k in PROJ),"unchanged_prior":native==prior and now==old}
        if positive:
            j=jvm(a.java,sources);n=rust_run(a.rustc,now);r=rust_run(a.rustc,reference)
            row.update(jvm=j,native_runtime=n,original_runtime=r,native_jvm_equal=j.get("ok") and n.get("ok") and j.get("stdout_sha256")==n.get("stdout_sha256"),
                original_jvm_equal=j.get("ok") and r.get("ok") and j.get("stdout_sha256")==r.get("stdout_sha256"))
        rows.append(row)
        print(name,native["converted"],row["exact_cli"],row["exact_original_core_projection"],row["unchanged_prior"],row.get("native_jvm_equal"),flush=True)
    proof={"scope":"Actual original/native core and default folder CLI; imported and registered config owner, actual JVM with minimal API stubs/generated Rust host state; Sunrise explicit TODO",
           "native_sha256":digest(a.native),"backend_sha256":digest(a.backend),"prior_sha256":digest(a.prior),"oracle_sha256":digest(a.oracle),"rows":rows}
    a.out.write_text(json.dumps(proof,indent=2)+"\n")
    assert all(r["exact_cli"] and r["exact_original_core_projection"] and r["native_jvm_equal"] and r["original_jvm_equal"] and not r["native_core"]["complete"] for r in rows if r["positive"])
    assert all(r["unchanged_prior"] for r in rows if not r["positive"])
RAW={'F0.java': 'package demo;\nimport net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;\nclass Main {\n    static ModConfig config;\n    static final Logger LOG = null;\n    void init() { ClientTickEvents.END_CLIENT_TICK.register(client -> { ModConfig c = ModConfig.get(); if (c.hideCrosshair) { c.hideCrosshair = false; } c.hud.shown = !c.hud.shown; ModConfig.save(); }); }\n}', 'F1.java': 'package demo;\n\n@Config(name = "demo")\npublic class ModConfig implements ConfigData {\n    public boolean hideCrosshair = true;\n    @ConfigEntry.BoundedDiscrete(min = 1, max = 20) public int size = 5;\n    public int unbounded = 3;\n    public Mode mode = Mode.RIGHT;\n    @ConfigEntry.Gui.Excluded public boolean secret;\n    public transient boolean now;\n    public static boolean shared;\n    @ConfigEntry.Gui.CollapsibleObject public Hud hud = new Hud();\n    public enum Mode { LEFT, RIGHT, IN_THE_MIDDLE; }\n    public static class Hud { public boolean shown; private boolean big = false; public boolean isBig() { return big; } }\n    public static ModConfig get() { return AutoConfig.getConfigHolder(ModConfig.class).getConfig(); }\n    public static void save() { AutoConfig.getConfigHolder(ModConfig.class).save(); }\n}'}
if __name__=="__main__":main()
