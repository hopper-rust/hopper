#!/usr/bin/env python3
"""Source-resolved class key helpers: actual original capture + JVM/Rust host traces."""
import argparse
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import tempfile
from classes_nested_projection_differential import run, make_files
P=pathlib.Path
ROOT=P(__file__).resolve().parents[2]
IMPORTS='import net.minecraft.client.KeyMapping;import org.lwjgl.glfw.GLFW;import net.minecraft.client.Minecraft;import net.minecraft.network.chat.Component;'
CAPTURES={119:'static_helper',120:'qualified_static_helper',121:'consume_loop_helper',139:'key_parameter_consume',141:'key_parameter_shadow_read',142:'local_key_alias',147:'imported_public_helper',148:'qualified_public_helper'}
CROSS={
 'Main.java':'package demo;import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;import demo.util.Helper;import demo.keys.Keys;'+IMPORTS+'class Main{void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{Helper.check(Keys.OPEN,client);});}}',
 'util/Helper.java':'package demo.util;'+IMPORTS+'public class Helper{public static void check(KeyMapping k,Minecraft mc){while(k.consumeClick()){mc.player.sendSystemMessage(Component.literal("Hi"));}}}',
 'keys/Keys.java':'package demo.keys;'+IMPORTS+'public class Keys{public static final KeyMapping OPEN=new KeyMapping("key.demo.open",GLFW.GLFW_KEY_O,"demo");}',
}
MAIN='package demo;import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;import demo.util.Helper;'+IMPORTS+'class Main{static final KeyMapping KEY=new KeyMapping("key.demo.go",GLFW.GLFW_KEY_G,"demo");static final KeyMapping other=new KeyMapping("key.demo.other",GLFW.GLFW_KEY_H,"demo");void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{check(KEY, client);});}void check(KeyMapping key,Minecraft client){while(key.consumeClick()){client.player.sendSystemMessage(Component.literal("Hi"));}}void read(KeyMapping other){if(other.isDown()){}}}'
EMPTY='package demo.util;public class Helper{}'
def bad(before,after):
    assert before in MAIN,before
    return {'Main.java':MAIN.replace(before,after),'util/Helper.java':EMPTY}
REFUSE={
 'missing_type_import':bad('import net.minecraft.client.KeyMapping;',''),
 'wrong_type_import':bad('import net.minecraft.client.KeyMapping;','import other.KeyMapping;'),
 'mutable_key':bad('static final KeyMapping KEY','static KeyMapping KEY'),
 'duplicate_language_key':bad('key.demo.other','key.demo.go'),
 'dynamic_key_argument':bad('check(KEY, client);','check(pick(),client);'),
 'shadow_key_in_callback':bad('check(KEY, client);','KeyMapping KEY=pick();check(KEY,client);'),
 'key_parameter_reassigned':bad('while(key.consumeClick())','key=other;while(key.consumeClick())'),
 'recursive_helper':bad('while(key.consumeClick())','check(key,client);while(key.consumeClick())'),
 'unknown_key_method':bad('while(key.consumeClick())','while(key.unknown())'),
 'overloaded_helper':bad('void read(KeyMapping other)','void check(KeyMapping other)'),
 'public_virtual_receiver':bad('class Main{','public class Main{'),
 'known_subclass':bad('void init(){','static class Child extends Main{}void init(){'),
 'key_escape':bad('client.player.sendSystemMessage(Component.literal("Hi"));','unknown(key);'),
}
cross_main=MAIN.replace('check(KEY, client);','Helper.greet(client);')
for name,decl in {
 'package_private_provider':'class Helper{public static void greet(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));}}',
 'private_static_method':'public class Helper{private static void greet(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));}}',
 'static_initializer':'public class Helper{static{unknown();}public static void greet(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));}}',
 'constructor_side_effect':'public class Helper{public static final Helper INSTANCE=new Helper();Helper(){unknown();}public static void greet(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));}}',
}.items():REFUSE[name]={'Main.java':cross_main,'util/Helper.java':'package demo.util;'+IMPORTS+decl}
alias_main=MAIN.replace('check(KEY, client);','KeyMapping k=Main.KEY;while(k.consumeClick()){client.player.sendSystemMessage(Component.literal("Hi"));}')
for name,old,new in [
 ('dynamic_alias','Main.KEY','pick()'),('alias_reassigned','while(k.consumeClick())','k=other;while(k.consumeClick())'),
 ('alias_escape','while(k.consumeClick())','unknown(k);while(k.consumeClick())'),('alias_unknown_method','while(k.consumeClick())','while(k.unknown())'),
 ('alias_value_escape','Component.literal("Hi")','Component.literal(k.toString())'),
]:
    REFUSE[name]={'Main.java':alias_main.replace(old,new),'util/Helper.java':EMPTY}
STUBS={
 'net/minecraft/client/KeyMapping.java':'''package net.minecraft.client;
public final class KeyMapping {
 private static final java.util.Map<String,KeyMapping> KEYS=new java.util.HashMap<>();
 private final String id; private int clicks; private boolean down;
 public KeyMapping(String lang,int button,String category){id=lang.substring(lang.lastIndexOf('.')+1);KEYS.put(id,this);}
 public static void prepare(int n){for(KeyMapping m:KEYS.values()){m.clicks=m.id.equals("other")?9:n;m.down=m.id.equals("other")||n%2!=0;}}
 public boolean consumeClick(){boolean yes=clicks>0;if(yes)clicks--;System.out.println("click:"+id+":"+yes);return yes;}
 public boolean isDown(){System.out.println("down:"+id+":"+down);return down;}
}''',
 'org/lwjgl/glfw/GLFW.java':'package org.lwjgl.glfw;public class GLFW{public static final int GLFW_KEY_G=71,GLFW_KEY_H=72,GLFW_KEY_O=79;}',
 'net/minecraft/client/Minecraft.java':'''package net.minecraft.client;
public class Minecraft{public final Player player=new Player();public static class Player{public void sendSystemMessage(net.minecraft.network.chat.Component c){System.out.println("chat:"+c.value);}}}''',
 'net/minecraft/network/chat/Component.java':'package net.minecraft.network.chat;public class Component{public final String value;private Component(String s){value=s;}public static Component literal(String s){return new Component(s);}public static Component empty(){return literal("");}}',
 'net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java':'''package net.fabricmc.fabric.api.client.event.lifecycle.v1;
import net.minecraft.client.Minecraft;
public class ClientTickEvents{public static final Tick END_CLIENT_TICK=new Tick();public static final Tick START_CLIENT_TICK=new Tick();
 public static class Tick{private java.util.function.Consumer<Minecraft> fn;public void register(java.util.function.Consumer<Minecraft> f){fn=f;}public void fire(){fn.accept(new Minecraft());}}}''',
}
MODEL=r'''
#![allow(unused,unused_parens)]
struct Text(String);impl Text{fn literal(s:impl Into<String>)->Self{Self(s.into())}}
const ID:&str="demomod";
struct Host{clicks:std::collections::HashMap<String,i32>,downs:std::collections::HashMap<String,bool>}
struct Mapping(String);
impl Mapping{
 fn consume_click(self,host:&mut Host)->Option<bool>{Some(host.consume_click(ID,&self.0))}
 fn is_down(self,host:&mut Host)->Option<bool>{Some(host.is_down(ID,&self.0))}
}
impl Host{
 fn new()->Self{Self{clicks:std::collections::HashMap::new(),downs:std::collections::HashMap::new()}}
 fn prepare(&mut self,n:i32,ids:&[&str]){for id in ids{self.clicks.insert(id.to_string(),if *id=="other"{9}else{n});self.downs.insert(id.to_string(),*id=="other"||n%2!=0);}}
 fn consume_click(&mut self,_:&str,id:&str)->bool{let count=self.clicks.get_mut(id).expect("unregistered key");let yes=*count>0;if yes{*count-=1;}println!("click:{id}:{yes}");yes}
 fn is_down(&mut self,_:&str,id:&str)->bool{let yes=self.downs[id];println!("down:{id}:{yes}");yes}
 fn mod_key_mapping(&self,_:&str,id:&str)->Option<Mapping>{self.clicks.contains_key(id).then(||Mapping(id.to_string()))}
 fn chat_line(&mut self,t:Text)->Result<(),()>{println!("chat:{}",t.0);Ok(())}
}
'''
def convert(exe,fs):
    return json.loads(run([exe],data=json.dumps([{'path':p,'text':s} for p,s in fs.items()])))
def original(exe,folder,fs):
    make_files(folder,fs);return json.loads(run([exe,'convert',folder,'--json']))
def block(out,game='horizon'):
    blocks=out.get('sunrise',{}).get('client_tick_post',[]) if game=='sunrise' else []
    blocks=blocks or out['hooks']['client_tick_post']
    assert len(blocks)==1,blocks
    return blocks[0]['lines']
def metadata(out):
    return {k:out[k] for k in ('keys','key_ids','key_defaults','warnings','settings','variables','classes','kept','resource_fragments')}
def valid(fs):
    out={}
    for p,s in fs.items():
        s=re.sub(r'(package [\w.]+;)',lambda m:m[0]+'\n'+IMPORTS,s,count=1)
        if 'count++' in s and 'int count;' not in s:
            s=s.replace('public class Helper {','public class Helper { int count;')
        out[p]=s
    return out
def jvm(java,root,name,fs):
    data={**STUBS,**fs,'demo/Probe.java':'''package demo;
import net.minecraft.client.KeyMapping;import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public class Probe{public static void main(String[] args)throws Exception{
 new Main().init();try{Class.forName("demo.keys.Keys");}catch(ClassNotFoundException ignored){}
 for(int n:new int[]{0,1,2,3}){KeyMapping.prepare(n);System.out.println("tick:"+n);ClientTickEvents.END_CLIENT_TICK.fire();}
}}'''}
    folder=root/('java-'+name);make_files(folder,data);dest=folder/'out';dest.mkdir()
    run([java,'-XX:-UsePerfData','-m','jdk.compiler/com.sun.tools.javac.Main','-d',dest,*[folder/p for p in data]])
    return run([java,'-XX:-UsePerfData','-cp',dest,'demo.Probe']).strip().splitlines()
def rust(rustc,root,name,lines,ids):
    rs=root/(name+'.rs');exe=root/name
    rs.write_text(MODEL+'\nfn event(host:&mut Host){\n'+'\n'.join(lines)+'\n}\nfn main(){let mut host=Host::new();for n in [0,1,2,3]{host.prepare(n,&'+json.dumps(ids)+');println!("tick:{n}");event(&mut host);}}')
    run([rustc,'--edition=2024',rs,'-o',exe])
    return run([exe]).strip().splitlines()
def sunrise_generated(a,root,cases):
    # These are the canonical hook lines that project generation actually
    # adapts. Invoke the production policy through its read-only CLI seam.
    policy=a.policy_cli or a.cli
    if policy is None and a.policy_checker is None:raise ValueError('Sunrise proof requires actual generation policy CLI/checker')
    queries=[];ranges=[]
    for name,ref,blood in cases:
        for who,out in [('reference',ref),('native',blood)]:
            lines=block(out,'sunrise')
            start=len(queries)
            queries.extend({'op':'sunrise-keys','target':'sunrise','text':line} for line in lines)
            ranges.append((name,who,start,len(queries)))
    path=root/'sunrise-generator-queries.json';path.write_text(json.dumps(queries))
    command=[a.policy_checker.resolve(),ROOT/'core/data','--generation-policy',path] if a.policy_checker else [policy.resolve(),'check-blood',ROOT/'core/data','--generation-policy',path]
    result=json.loads(run(command))
    assert len(result)==len(queries)
    return {(name,who):result[start:end] for name,who,start,end in ranges}
def sdk(a,root,cases,adapted):
    reports={}
    for game,project,lock in [('horizon',a.horizon,a.horizon_lock),('sunrise',a.sunrise,a.sunrise_lock)]:
        folder=root/('sdk-'+game);folder.mkdir();(folder/'src').mkdir()
        (folder/'Cargo.toml').write_text('[package]\nname="hopper-hud-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(game+'-mod-api')+',path='+json.dumps(str(project.resolve()))+'}\n')
        shutil.copyfile(lock,folder/'Cargo.lock')
        parts=['#![allow(unused)]\nuse mod_api::Text;\nconst ID:&str="demomod";']
        for i,(label,orig,blood) in enumerate(cases):
            for name,out in [('reference',orig),('native',blood)]:
                lines=adapted[(label,name)] if game=='sunrise' else block(out,game)
                parts.append(f'fn {name}_{i}(host:&mut dyn mod_api::ClientHost){{\n'+'\n'.join(lines)+'\n}')
        data='\n'.join(parts);(folder/'src/lib.rs').write_text(data)
        env=dict(os.environ);env['CARGO_TARGET_DIR']=str(a.target.resolve())
        check=subprocess.run([str(a.cargo),'check','--offline','--locked','--tests'],cwd=folder,env=env,capture_output=True,text=True,timeout=300)
        if check.returncode:raise RuntimeError((game,check.stderr[-9000:],data))
        reports[game]={'actual_sdk_typecheck':'passed','original_and_native_hooks':len(cases)*2,'sdk_manifest_sha256':hashlib.sha256((project/'Cargo.toml').read_bytes()).hexdigest(),'generated_source_sha256':hashlib.sha256(data.encode()).hexdigest(),'sdk_runtime':'not-run'}
    return reports
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for flag in ('blood','previous','rust-hopper','rustc','java','capture','cargo','horizon','sunrise','horizon-lock','sunrise-lock','target','output'):
        p.add_argument('--'+flag,type=P,required=True)
    p.add_argument('--cli',type=P)
    p.add_argument('--policy-cli',type=P,help='Actual production CLI with checker backend configured (defaults to --cli)')
    p.add_argument('--policy-checker',type=P,help='Actual standalone checker backend for Sunrise post-generation policy')
    a=p.parse_args()
    captured=list(map(json.loads,a.capture.read_text().splitlines()))
    with tempfile.TemporaryDirectory(prefix='hopper-key-class-helper-') as d:
        root=P(d);receipt={'raw_captures_unchanged':[],'cases':{},'refusals':[]};sdk_cases=[]
        cases={}
        for i,name in CAPTURES.items():
            row=captured[i];fs={x['path']:x['text'] for x in row}
            sha=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()
            old=convert(a.previous.resolve(),fs);new=convert(a.blood.resolve(),fs)
            assert block(old)==block(new) and metadata(old)==metadata(new),(i,old,new)
            receipt['raw_captures_unchanged'].append({'row':i,'sha256':sha})
            cases[name]=valid(fs)
        cases['public_static_key_provider']=CROSS
        # The cited recursive capture is deliberately not rewritten.
        raw=captured[145]
        assert hashlib.sha256(json.dumps(raw,sort_keys=True).encode()).hexdigest().startswith('d8ee6d84')
        fs={x['path']:x['text'] for x in raw}
        old=convert(a.previous.resolve(),fs);new=convert(a.blood.resolve(),fs)
        assert block(old)==block(new) and metadata(old)==metadata(new) and any('TODO (Java)' in s for s in block(new))
        receipt['recursive_original_capture_refused']=True
        for name,fs in cases.items():
            ref=original(a.rust_hopper.resolve(),root/('original-'+name),fs)
            old=convert(a.previous.resolve(),fs);new=convert(a.blood.resolve(),fs)
            assert any('TODO (Java)' in s for s in block(old)),name
            assert not any('TODO' in s for s in block(new)+block(new,'sunrise')), (name,new)
            assert not any('TODO' in s for s in block(ref)+block(ref,'sunrise')), (name,ref)
            assert metadata(old)==metadata(new),(name,old,new)
            assert ref.get('key_defaults',{})==new['key_defaults'],(name,ref,new)
            ids=sorted(new['key_ids'].values())
            want=jvm(a.java.resolve(),root,name,fs)
            assert want==rust(a.rustc.resolve(),root,name+'-original-horizon',block(ref),ids)==rust(a.rustc.resolve(),root,name+'-blood-horizon',block(new),ids),name
            sdk_cases.append((name,ref,new))
            receipt['cases'][name]={'previous_converted':old['converted'],'native_converted':new['converted'],'exact_original_hooks':block(ref)==block(new) and block(ref,'sunrise')==block(new,'sunrise'),'key_metadata_unchanged':True,'key_ids':new['key_ids'],'key_defaults':new['key_defaults'],'jvm_original_native_both_target_trace':want}
            if a.cli:
                cli=original(a.cli.resolve(),root/('cli-'+name),fs)
                for game in ('horizon','sunrise'):assert block(cli,game)==block(new,game)
                assert cli['classes']==new['classes']['files']
        for name,fs in REFUSE.items():
            old=convert(a.previous.resolve(),fs);new=convert(a.blood.resolve(),fs)
            assert block(old)==block(new) and metadata(old)==metadata(new) and any('TODO (Java)' in s for s in block(new)),(name,old,new)
            receipt['refusals'].append(name)
        if a.cli:receipt['native_default_folder_entry']='all cases exact hook/module output'
        adapted=sunrise_generated(a,root,sdk_cases)
        for name,ref,new in sdk_cases:
            ids=sorted(new['key_ids'].values())
            want=receipt['cases'][name]['jvm_original_native_both_target_trace']
            assert want==rust(a.rustc.resolve(),root,name+'-original-sunrise',adapted[(name,'reference')],ids)==rust(a.rustc.resolve(),root,name+'-blood-sunrise',adapted[(name,'native')],ids),name
            assert adapted[(name,'reference')]==adapted[(name,'native')],name
        receipt['sunrise_generation_policy']='actual production checker upstream_sunrise_keys applied to original/native canonical hook lines before runtime and SDK checks'
        receipt['sdk']=sdk(a,root,sdk_cases,adapted)
    receipt['scope']='Actual original captured source cases with legitimate Minecraft/GLFW imports added, and unused undeclared count fixed in cross-file singleton fixture. Java recording adapter exercises genuine key identity, click depletion, held reads and client chat. Exact canonical original and Blood hooks execute the Horizon model; the actual production Sunrise generation policy adapts both to the Sunrise model and SDK typecheck. Both target SDKs check their applicable generated hooks. No gameplay, recursive/unknown helpers or dynamic key mapping claim.'
    a.output.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
if __name__=='__main__':main()
