#!/usr/bin/env python3
"""Actual original hook receiver/annotated Screen helper differential.
Real Java source runs with API doubles; Rust uses the unchanged original
Graphics bridges on both targets and optionally the actual official SDK
event types in independent compile-only crates."""
import argparse
import ast
import json
import pathlib
import re
import subprocess
import tempfile
from hud_scope_wave_proof import COMMON,HORIZON,SUNRISE

P=pathlib.Path
ROOT=P(__file__).resolve().parents[2]
BASE='''import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.Minecraft;import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;import net.minecraft.resources.Identifier;
class Main implements ClientModInitializer{
private static final Minecraft MC=Minecraft.getInstance();
static class Panel{static void draw(GuiGraphicsExtractor g,Font font,int x){g.text(font,"hi",x,2,-1);}}
public void onInitializeClient(){REGISTRATION}
}'''
def source(reg):return BASE.replace('REGISTRATION',reg)
HOOKS={
 'modern_alias':source('HudElementRegistry.addLast(Identifier.parse("a:b"),(g,d)->{Panel.draw(g,MC.font,3);});'),
 'legacy_alias':source('HudRenderCallback.EVENT.register((g,d)->{Panel.draw(g,MC.font,3);});'),
 'modern_collision':source('HudElementRegistry.addLast(Identifier.parse("a:b"),(g,d)->{int graphics=3;Panel.draw(g,MC.font,graphics);});'),
 'case_collision':source('HudElementRegistry.addLast(Identifier.parse("a:b"),(g,d)->{int Graphics=3;Panel.draw(g,MC.font,Graphics);});'),
 'legacy_collision':source('HudRenderCallback.EVENT.register((g,d)->{int graphics=3;Panel.draw(g,MC.font,graphics);});'),
 'non_draw_role_named_graphics':source('HudElementRegistry.addLast(Identifier.parse("a:b"),(g,graphics)->{Panel.draw(g,MC.font,3);});'),
 'unused_outer_binding':source('int graphics=3;HudElementRegistry.addLast(Identifier.parse("a:b"),(g,d)->{Panel.draw(g,MC.font,3);});'),
}
SCREEN='''import net.minecraft.client.gui.screens.Screen;import net.minecraft.client.gui.GuiGraphicsExtractor;import net.minecraft.network.chat.Component;
class Panel extends Screen{Panel(){super(Component.literal("Panel"));}
@Override public void extractRenderState(GuiGraphicsExtractor graphics,int mouseX,int mouseY,float partialTick){
graphics.fill(0,0,width,height,-1);graphics.text(font,"panel",mouseX,mouseY,-1);}}'''
BAD_HOOKS={
 'unverified_legacy_type':HOOKS['legacy_alias'].replace('net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback','other.HudRenderCallback'),
 'reassigned_draw':HOOKS['legacy_alias'].replace('Panel.draw(g,MC.font,3);','g=other;Panel.draw(g,MC.font,3);'),
 'unknown_registration':HOOKS['legacy_alias'].replace('HudRenderCallback.EVENT.register','unknown.EVENT.register'),
 'no_distinct_borrower':source('HudElementRegistry.addLast(Identifier.parse("a:b"),(graphics,d)->{int Graphics=3;Panel.draw(graphics,MC.font,Graphics);});'),
}
BAD_SCREENS={
 'annotation_lookalike':'import other.Override;'+SCREEN,
 'unknown_override':SCREEN.replace('extractRenderState(','other('),
 'incorrect_override_signature':SCREEN.replace('int mouseX','float mouseX'),
 'super_lifecycle':SCREEN.replace('graphics.fill(0,0,width,height,-1);','super.extractRenderState(graphics,mouseX,mouseY,partialTick);graphics.fill(0,0,width,height,-1);'),
}
# Add the original fallback's direct text method to the earlier recording
# DrawContext doubles; the original adapters still perform typed drawing.
HORIZON=HORIZON.replace('pub trait DrawContext{','''pub trait DrawContext{
fn text(&mut self,t:&str,at:[f32;2],color:u32,shadow:bool){
let _=self.gui_paint(&[GuiDraw::Text{text:Text::literal(t),x:at[0] as i32,y:at[1] as i32,color,shadow}]);}
''',1)
SUNRISE=SUNRISE.replace('pub trait DrawContext{','''pub trait DrawContext{
fn text(&mut self,t:&str,at:[f32;2],color:u32,shadow:bool){
let _=self.draw_gui(&mut |canvas|canvas.text(&Text::literal(t),at,color,shadow));}
''',1)
JVM_COMMON=r'''
class Font {final int lineHeight=9;int width(String s){return s.length()*6;}}
class Component {static Component literal(String s){return new Component();}}
class Minecraft {final Font font=new Font();static Minecraft getInstance(){return new Minecraft();}}
class Identifier {static Identifier parse(String x){return new Identifier();}}
interface ClientModInitializer {void onInitializeClient();}
interface DrawListener {void run(GuiGraphicsExtractor g,Object delta);}
class HudRenderCallback {static final HudRenderCallback EVENT=new HudRenderCallback();void register(DrawListener l){l.run(new GuiGraphicsExtractor(),new Object());}}
class HudElementRegistry{static void addLast(Identifier id,DrawListener l){l.run(new GuiGraphicsExtractor(),new Object());}}
class GuiGraphicsExtractor{
 static final java.util.ArrayList<String> rows=new java.util.ArrayList<>();
 void text(Font f,String s,int x,int y,int c){rows.add("text \""+s+"\" ["+x+", "+y+"] "+Integer.toUnsignedString(c)+" true");}
 void fill(int x,int y,int x1,int y1,int c){rows.add("fill ["+x+", "+y+", "+(x1-x)+", "+(y1-y)+"] "+Integer.toUnsignedString(c));}
}
class Screen{final int width=120,height=80;final Font font=new Font();Screen(Component c){}public void extractRenderState(GuiGraphicsExtractor g,int x,int y,float delta){}}
'''
def run(args,*,data=None,cwd=ROOT,timeout=180):
    p=subprocess.run([str(x) for x in args],cwd=cwd,input=data,text=True,capture_output=True,timeout=timeout)
    if p.returncode:raise RuntimeError(f'{args[0]}: {p.stderr[-8000:]}')
    return p.stdout
def native(exe,source,name='Main.java'):
    return json.loads(run([exe],data=json.dumps([{'path':name,'text':source}])))
def orig(exe,source,work,target,name='Main.java'):
    work.mkdir(exist_ok=True);(work/name).write_text(source)
    return json.loads(run([exe,'convert',work,'--json','--target',target]))
def class_files(report):
    rows=report['classes'];return rows['files'] if isinstance(rows,dict) else rows
def hook(report,target='horizon'):
    hooks=report.get('sunrise',{}) if target=='sunrise' else {}
    return [l for block in hooks.get('render_gui_post',report['hooks'].get('render_gui_post',[])) for l in block['lines']]
def adapter(target):
    p=ROOT/'core/src/convert/classes'
    return (p/'graphics.txt').read_text()+(p/f'graphics_{target}.txt').read_text()
def rust_entry(tag,report,target,screen=False,actual_sdk=False):
    modules='\n'.join('pub mod '+n+' {\n'+code+'\n}' for n,code in class_files(report))
    lines='let mut g=classes::Graphics::new(event.draw,host);classes::panel::Panel{}.extract_render_state(&mut g,5,6,0.5);' if screen else '\n'.join(hook(report,target))
    prefix=f'mod {tag}{{'+('' if actual_sdk else 'use super::*;')+f'pub mod classes{{\n{adapter(target)}\n{modules}\n}}'
    if actual_sdk:
        event='ScreenRenderPostEvent' if screen else 'RenderGuiPostEvent'
        return prefix+f"pub fn run(host:&dyn mod_api::ClientHost,event:&mut mod_api::{event}<'_>){{\n{lines}\n}}}}"
    return prefix+'pub fn run()->Vec<String>{let mut draw=Draw::default();let host=&Host;{let event=Event{draw:&mut draw};\n'+lines+'\n} draw.rows}}'
def jvm(java,source,work,screen=False):
    stripped=re.sub(r'\bimport\s+[\w.]+\s*;','',source)
    code='new Panel().extractRenderState(new GuiGraphicsExtractor(),5,6,0.5f);' if screen else 'new Main().onInitializeClient();'
    path=work/'Proof.java'
    path.write_text('class Proof{public static void main(String[] args){'+code+'for(String row:GuiGraphicsExtractor.rows)System.out.println(row);}}'+stripped+JVM_COMMON)
    return run([java,'-XX:-UsePerfData',path]).splitlines()
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for x in ('blood','previous','rust-hopper','rustc','java','output'):parser.add_argument('--'+x,required=True,type=P)
    parser.add_argument('--cargo',type=P)
    parser.add_argument('--cli',type=P)
    for target in ('horizon','sunrise'):parser.add_argument('--sdk-'+target,type=P)
    a=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-graphics-receiver-proof-') as td:
        root=P(td);new={};prior={};expect={};sources={**HOOKS,'screen_override_helper':SCREEN}
        result={'hook_cases':{},'refusals':{},'targets':{}}
        for name,src in sources.items():
            screen=name=='screen_override_helper';filename='Panel.java' if screen else 'Main.java'
            new[name]=native(a.blood.resolve(),src,filename)
            prior[name]=native(a.previous.resolve(),src,filename)
            if screen:
                assert new[name]['classes']['methods']==1 and new[name]['classes']['left']==1 and not new[name]['hooks']
                assert prior[name]['classes']['methods']==0
            else:
                after=hook(new[name]);before=hook(prior[name])
                if 'collision' in name:
                    assert any('let g = &mut classes::Graphics::new' in x for x in after)
                    assert not any('let graphics = &mut classes::Graphics::new' in x for x in after)
                else:assert any('let graphics = &mut classes::Graphics::new' in x for x in after)
                assert not any('TODO' in x for x in after)
                result['hook_cases'][name]={'previous_hook':before,'new_hook':after}
            expect[name]=jvm(a.java.resolve(),src,root,screen)
        for name,src in BAD_HOOKS.items():
            report=native(a.blood.resolve(),src)
            assert not any('classes::Graphics::new' in x for x in hook(report)),(name,report)
            result['refusals'][name]='no typed Graphics hook'
        for name,src in BAD_SCREENS.items():
            report=native(a.blood.resolve(),src,'Panel.java')
            assert report['classes']['methods']==0 and not report['hooks'],(name,report)
            result['refusals'][name]='no scoped override or lifecycle hook'
        result['screen_override_helper']={'methods':new['screen_override_helper']['classes']['methods'],'constructor_todo':True,'lifecycle_hook_registered':False}
        for target,base in [('horizon',HORIZON),('sunrise',SUNRISE)]:
            parts=[COMMON,base];sdk_parts=['#![allow(unused,unused_parens)]']
            for i,(name,src) in enumerate(sources.items()):
                screen=name=='screen_override_helper';filename='Panel.java' if screen else 'Main.java'
                ref=orig(a.rust_hopper.resolve(),src,root/f'reference-{target}-{name}',target,filename)
                assert class_files(ref),name
                if not screen:
                    assert hook(ref,target),name
                    result['hook_cases'][name]['exact_original_'+target]=hook(ref,target)==hook(new[name],target)
                    if 'collision' not in name:assert hook(ref,target)==hook(new[name],target),(name,hook(ref,target),hook(new[name],target))
                for variant,report in [('native',new[name]),('reference',ref)]:
                    key=variant+str(i)
                    parts.append(rust_entry(key,report,target,screen))
                    sdk_parts.append(rust_entry(key,report,target,screen,True))
            parts.append('fn main(){'+''.join(f'println!("{{:?}}",native{i}::run());println!("{{:?}}",reference{i}::run());' for i in range(len(sources)))+'}')
            rs=root/(target+'.rs');exe=root/target;rs.write_text('\n'.join(parts))
            run([a.rustc.resolve(),'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
            observed=run([exe]).splitlines()
            assert len(observed)==2*len(sources) and observed[::2]==observed[1::2],(target,observed)
            traces={}
            for name,trace in zip(sources,observed[::2]):
                clean=[x.partition(' clip=')[0] for x in ast.literal_eval(trace)]
                assert clean==expect[name],(target,name,clean,expect[name])
                traces[name]=trace
            result['targets'][target]={'original_and_native_and_jvm_matching_draw_traces':traces}
            sdk=getattr(a,'sdk_'+target)
            if sdk:
                assert a.cargo
                crate=root/('sdk-'+target);(crate/'src').mkdir(parents=True)
                path=sdk.resolve()/'crates'/f'{target}-mod-api'
                (crate/'Cargo.toml').write_text('[package]\nname="hopper-graphics-receiver-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{path}"}}\n')
                (crate/'src/lib.rs').write_text('\n'.join(sdk_parts))
                run([a.cargo.resolve(),'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
                result['targets'][target]['sdk_source_check']='passed using actual RenderGuiPostEvent and ScreenRenderPostEvent; helper only, no registration inferred'
        if a.cli:
            for name,src in sources.items():
                screen=name=='screen_override_helper'
                cli=orig(a.cli.resolve(),src,root/('native-folder-'+name),'horizon','Panel.java' if screen else 'Main.java')
                assert class_files(cli)==class_files(new[name]) and hook(cli)==hook(new[name]),name
            result['actual_native_folder_entry']='all proved cases match app converter class modules and hooks'
    result['scope']='Typed original canonical Hook::graphics where free, preserved distinct alias on collision, exact Fabric legacy registration, scoped annotated screen render helper only. Real Java execution with recording API doubles; actual SDK typechecks and same pinned Graphics adapters. No Minecraft screen identity, constructor, registration, gameplay or hmod admission.'
    a.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'hook_cases':len(HOOKS),'refusals':len(result['refusals']),'screen':result['screen_override_helper'],'targets':{t:{'matching_traces':len(v['original_and_native_and_jvm_matching_draw_traces']),'sdk_source_check':v.get('sdk_source_check')} for t,v in result['targets'].items()}}))
if __name__=='__main__':main()
