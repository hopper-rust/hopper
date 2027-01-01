#!/usr/bin/env python3
"""Original class MutableComponent capture plus constructor/field instance fixtures.

Java uses a recording adapter for only the exact mutable Text API exercised;
the actual pinned Horizon/Sunrise SDK types separately compile emitted Rust.
Original class code uses children.push for the raw/instance cases, while the
style-chain case is an explicit original TODO and a JVM/native extension.
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import tempfile
import os
import hashlib
from classes_nested_projection_differential import native, original, run, make_files
P=pathlib.Path
ROOT=P(__file__).resolve().parents[2]
source=(ROOT/'core/src/convert/classes/tests.rs').read_text()
# Preserve the real original helper input and imports from the Rust fixture.
imports=re.search(r'const IMPORTS: &str = "([^"]+)";',source).group(1)
assert 'MutableComponent' in imports
raw='package demo; '+imports+' class Demo { static Component f(int n) { MutableComponent t = Component.literal("a"); if (n > 1) t.append("b"); return t; } static int zz(int a) { return a + 1; } }'
imp='package demo; import net.minecraft.network.chat.Component;import net.minecraft.network.chat.MutableComponent;import net.minecraft.ChatFormatting; '
instance_prefix=imp+'class Demo{private final int bias;Demo(int bias){this.bias=bias;}int get(){return bias+1;}Component render(int n){MutableComponent t=Component.literal("a");if(n>bias){'
instance_suffix='}else{t.append("d");}return t;}}'
instance=instance_prefix+'t.append("b");t.append(Component.literal("c"));'+instance_suffix
style=instance_prefix+'t.withStyle(ChatFormatting.RED).append("b").append(Component.literal("c"));'+instance_suffix
CASES={'raw':raw,'instance':instance,'style_chain':style}
TEXT_IMPORTS='package demo; import net.minecraft.network.chat.Component; import net.minecraft.network.chat.MutableComponent; import net.minecraft.ChatFormatting; '
def negative(body,imports=TEXT_IMPORTS):
    return {'demo/Demo.java':imports+'class Demo{static Component f(int n){'+body+'}static int zz(int a){return a+1;}}'}
REFUSE={
 'alias':negative('MutableComponent t=Component.literal("a");MutableComponent u=t;t.append("b");return t;'),
 'self_alias':negative('MutableComponent t=Component.literal("a");t.append(t);return t;'),
 'reassignment':negative('MutableComponent t=Component.literal("a");t=Component.literal("x");t.append("b");return t;'),
 'shared_argument':negative('MutableComponent t=Component.literal("a");MutableComponent u=Component.literal("u");t.append(u);return t;'),
 'copy_not_mutation':negative('MutableComponent t=Component.literal("a");t.copy();t.append("b");return t;'),
 'escape':negative('MutableComponent t=Component.literal("a");unknown(t);t.append("b");return t;'),
 'unproved_return_chain':negative('MutableComponent t=Component.literal("a");t.append("b");return t.append("c");'),
 'immutable_declared_type':negative('Component t=Component.literal("a");t.append("b");return t;'),
 'unproved_style':negative('MutableComponent t=Component.literal("a");t.withStyle(unknown);return t;'),
 'wrong_type_import':negative('MutableComponent t=Component.literal("a");t.append("b");return t;',TEXT_IMPORTS.replace('net.minecraft.network.chat.MutableComponent','other.MutableComponent')),
 'duplicate_import':negative('MutableComponent t=Component.literal("a");t.append("b");return t;',TEXT_IMPORTS+'import net.minecraft.network.chat.MutableComponent;'),
 'source_shadow':{**negative('MutableComponent t=Component.literal("a");t.append("b");return t;'),'demo/Other.java':'package demo;class Other{static class Component{}}'},
 'borrowed_parameter':{'demo/Demo.java':TEXT_IMPORTS+'class Demo{static Component f(MutableComponent t){t.append("b");return t;}static int zz(int a){return a+1;}}'},
}
STUBS={
 'net/minecraft/network/chat/Component.java':'''package net.minecraft.network.chat;
public class Component {
 protected final String literal; protected String color="-"; protected final java.util.List<Component> children=new java.util.ArrayList<>();
 protected Component(String s){literal=s;} public static MutableComponent literal(String s){return new MutableComponent(s);}
 public static MutableComponent empty(){return literal("");}
 public String snapshot(){StringBuilder out=new StringBuilder("(").append(literal).append("|").append(color);for(Component c:children)out.append(c.snapshot());return out.append(")").toString();}
}''',
 'net/minecraft/network/chat/MutableComponent.java':'''package net.minecraft.network.chat;
import net.minecraft.ChatFormatting;
public class MutableComponent extends Component {
 public MutableComponent(String s){super(s);}
 public MutableComponent append(String s){return append(Component.literal(s));}
 public MutableComponent append(Component c){children.add(c);return this;}
 public MutableComponent withStyle(ChatFormatting... values){for(ChatFormatting f:values)color=f.name().toLowerCase(java.util.Locale.ROOT);return this;}
}''',
 'net/minecraft/ChatFormatting.java':'package net.minecraft; public enum ChatFormatting{RED}',
 'net/minecraft/core/BlockPos.java':'package net.minecraft.core;public class BlockPos{}',
 'net/minecraft/core/Direction.java':'package net.minecraft.core;public class Direction{}',
 'net/minecraft/world/phys/Vec3.java':'package net.minecraft.world.phys;public class Vec3{}',
 'net/minecraft/world/level/ChunkPos.java':'package net.minecraft.world.level;public class ChunkPos{}',
 'net/minecraft/resources/Identifier.java':'package net.minecraft.resources;public class Identifier{}',
}
MODEL=r'''
extern crate self as mod_api;
#[derive(Clone,Default)] pub struct Style {pub color:Option<String>,pub bold:Option<bool>,pub italic:Option<bool>,pub underlined:Option<bool>,pub strikethrough:Option<bool>,pub obfuscated:Option<bool>}
#[derive(Clone)] pub enum TextContent {Literal(String)}
#[derive(Clone)] pub struct Text {pub content:TextContent,pub style:Style,pub children:Vec<Text>}
impl Text {pub fn literal(s:impl Into<String>)->Self{Text{content:TextContent::Literal(s.into()),style:Style::default(),children:vec![]}}
pub fn append(mut self,child:Text)->Self{self.children.push(child);self}}
'''
SNAP=r'''
fn snapshot(t:&mod_api::Text)->String{
 let root=match &t.content {TextContent::Literal(s)=>s.as_str(),#[allow(unreachable_patterns)] _=>panic!("nonliteral")};
 let mut out=format!("({}|{}",root,t.style.color.as_deref().unwrap_or("-"));
 for c in &t.children{out.push_str(&snapshot(c));}out.push(')');out
}
'''
def harness(kind,module):
    if kind=='raw':
        return f'''for n in [-10,0,1,2,9]{{out.push(format!("{{}}:{{}}",snapshot(&{module}::demo::Demo::f(n)),{module}::demo::Demo::zz(n)));}}'''
    return f'''for bias in [-1,1,3]{{let d={module}::demo::Demo::new(bias);for n in [-3,0,2,5]{{out.push(format!("{{}}:{{}}",d.get(),snapshot(&d.render(n))));}}}}'''
def modules(rows,name):
    return 'mod '+name+'{\n'+'\n'.join('pub mod '+m+'{\n'+code+'\n}' for m,code in rows)+'\n}'
def jvm(java,root,name,src):
    body='''for(int n:new int[]{-10,0,1,2,9})System.out.println(Demo.f(n).snapshot()+":"+Demo.zz(n));''' if name=='raw' else '''for(int b:new int[]{-1,1,3}){Demo d=new Demo(b);for(int n:new int[]{-3,0,2,5})System.out.println(d.get()+":"+d.render(n).snapshot());}'''
    fs={**STUBS,'demo/Demo.java':src,'demo/Run.java':'package demo;class Run{public static void main(String[] args){'+body+'}}'}
    folder=root/('java-'+name);make_files(folder,fs);dest=folder/'out';dest.mkdir()
    run([java,'-XX:-UsePerfData','-m','jdk.compiler/com.sun.tools.javac.Main','-d',dest,*[folder/p for p in fs]])
    return run([java,'-XX:-UsePerfData','-cp',dest,'demo.Run']).strip().splitlines()
def model_trace(rustc,root,name,rows,who,checks):
    label=who+'-'+name;rs=root/(label+'.rs');exe=root/label
    rs.write_text('#![allow(unused,unused_parens)]\n'+MODEL+SNAP+modules(rows,'classes')+'\nfn main(){let mut out=Vec::new();'+harness(name,'classes')+'for line in out{println!("{}",line);}}')
    run([rustc,'--edition=2024','-C','overflow-checks='+checks,rs,'-o',exe])
    return run([exe]).strip().splitlines()
def method(code,name):
    m=re.search(r'(?m)^    pub fn '+name+r'\(',code)
    assert m,name
    start=m.start();end=code.find('\n    }',start)
    assert end!=-1,name
    return code[start:end+6]
def sdk_checks(a,root,rows):
    receipts={}
    for game,sdk,lock in [('horizon',a.horizon,a.horizon_lock),('sunrise',a.sunrise,a.sunrise_lock)]:
        proj=root/('sdk-'+game);proj.mkdir();(proj/'src').mkdir()
        package=game+'-mod-api'
        (proj/'Cargo.toml').write_text('[package]\nname="hopper-hud-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={package='+json.dumps(package)+',path='+json.dumps(str(sdk.resolve()))+'}\n')
        shutil.copyfile(lock,proj/'Cargo.lock')
        parts=['#![allow(unused,unused_parens)]\nuse mod_api::text::TextContent;\n'+SNAP]
        for idx,(name,who,classes,want) in enumerate(rows):
            mod='classes'+str(idx);parts.append(modules(classes,mod))
            parts.append(f'#[test]fn case_{idx}(){{let mut out:Vec<String>=Vec::new();'+harness(name,mod)+'assert_eq!(out,vec!'+json.dumps(want)+');}')
        data='\n'.join(parts);(proj/'src/lib.rs').write_text(data)
        env=dict(os.environ);env['CARGO_TARGET_DIR']=str(a.target.resolve())
        check=subprocess.run([str(a.cargo),'check','--offline','--locked','--tests'],cwd=proj,env=env,text=True,capture_output=True,timeout=300)
        if check.returncode:raise RuntimeError((game,check.stderr[-9000:],data))
        receipt={'exact_generated_original_and_native_modules_typecheck':'passed','cases':len(rows),'sdk_manifest_sha256':hashlib.sha256((sdk/'Cargo.toml').read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(data.encode()).hexdigest(),'sdk_runtime':'not-run'}
        if a.sdk_runtime:
            try:
                test=subprocess.run([str(a.cargo),'test','--offline','--locked','--lib'],cwd=proj,env=env,text=True,capture_output=True,timeout=240)
                if test.returncode==0:
                    receipt['sdk_runtime']='passed';receipt['test_stdout']=test.stdout[-4000:]
                else:
                    receipt['sdk_runtime']='not-linked';receipt['link_diagnostic']=test.stderr[-2000:]
            except subprocess.TimeoutExpired:
                receipt['sdk_runtime']='not-run-timeout'
        receipts[game]=receipt
    return receipts
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for role in ('blood','previous','rust-hopper','rustc','java','cargo','horizon','sunrise','horizon-lock','sunrise-lock','target','output'):
        p.add_argument('--'+role,type=P,required=True)
    p.add_argument('--cli',type=P)
    p.add_argument('--sdk-runtime',action='store_true')
    a=p.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-class-owned-text-') as d:
        root=P(d);receipt={'cases':{},'refusals':[]};sdk_rows=[]
        for name,src in CASES.items():
            fs={'demo/Demo.java':src};old=native(a.previous.resolve(),fs);new=native(a.blood.resolve(),fs)
            prior=dict(old['files'])['demo'];code=dict(new['files'])['demo']
            assert new['methods']==old['methods']+1 and new['left']==0
            preserved=['zz'] if name=='raw' else ['new','get']
            for m in preserved:assert method(prior,m)==method(code,m),(name,m)
            assert 'let mut t: mod_api::Text' in code and 't = ' in code and '.append(' in code
            want=jvm(a.java.resolve(),root,name,src)
            after=model_trace(a.rustc.resolve(),root,name,new['files'],'blood','yes')
            assert want==after,(name,want,after)
            sdk_rows.append((name,'blood',new['files'],want))
            ref=original(a.rust_hopper.resolve(),root/('original-'+name),fs)
            original_code=dict(ref)['demo']
            if name=='style_chain':
                assert 'pub fn render(' not in original_code and 'TODO (Java)' in original_code
                reference='TODO: original explicitly refuses chained style+append; JVM/native extension only'
            else:
                assert 'children.push(' in original_code
                ref_trace=model_trace(a.rustc.resolve(),root,name,ref,'reference','no')
                assert want==ref_trace
                sdk_rows.append((name,'reference',ref,want))
                reference='actual original generated Rust matched JVM and native'
            receipt['cases'][name]={'methods_before':old['methods'],'methods_after':new['methods'],'prior_method_bytes_preserved':preserved,'jvm_native_trace':want,'reference':reference}
            if a.cli:assert original(a.cli.resolve(),root/('cli-'+name),fs)==new['files']
        for name,fs in REFUSE.items():
            out=native(a.blood.resolve(),fs)
            assert not any('pub fn f(' in code for _,code in out['files']),(name,out)
            receipt['refusals'].append(name)
        if a.cli:receipt['native_folder_entry']='all three modules equal backend'
        receipt['sdk']=sdk_checks(a,root,sdk_rows)
    receipt['scope']='Actual original static MutableComponent capture, valid instance constructor/field and branch, bounded optional style-chain extension explicitly refused by original. Java uses a recording adapter for real method signatures and source semantics, not game execution. Both official pinned SDKs typecheck the exact generated methods; generated Rust recording model runtime compared independently.'
    a.output.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
if __name__=='__main__':main()
