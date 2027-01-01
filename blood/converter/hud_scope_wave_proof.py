#!/usr/bin/env python3
"""Compare native HUD conversion with original Hopper using the actual pinned
Graphics adapter for each target. A deterministic recording API double supplies
draw size, text width, clipping and drawing operations; no game is launched.
"""
import argparse, hashlib, json, pathlib, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
IMPORTS = """
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import com.mojang.blaze3d.platform.Window;
"""
def source(body, members=""):
    return IMPORTS+'''class Test implements ClientModInitializer {
 private static final Minecraft MC = Minecraft.getInstance();
 '''+members+'''
 public void onInitializeClient() { HudElementRegistry.addLast(Identifier.parse("a:b"), (graphics, delta) -> {
 '''+body+'''
 }); }
}
'''
METHODS = """
static class Panel {
 static void stroke(GuiGraphicsExtractor g, Font font, int x) {
   g.pose().pushMatrix(); g.pose().scale(2);
   g.enableScissor(0,0,100,100); g.horizontalLine(0,x,0,-1);
   g.text(font,"x",x,0,-1); g.disableScissor(); g.pose().popMatrix();
 }
 static void draw(GuiGraphicsExtractor g, Minecraft mc, Window w, int x) {
   int size=w.getGuiScaledWidth();
   stroke(g,mc.font,x); Panel.stroke(g,mc.font,size);
 }
}
"""
CASES = {
 'nested_clips': source('graphics.enableScissor(0,0,100,100); graphics.enableScissor(10,10,90,90); graphics.horizontalLine(10,30,20,-1); graphics.verticalLine(20,10,30,-1); graphics.outline(10,10,20,20,-1); graphics.disableScissor(); graphics.disableScissor();'),
 'clip_queries': source('graphics.enableScissor(0,0,100,100); graphics.enableScissor(10,10,90,90); if(graphics.containsPointInScissor(20,20)){graphics.horizontalLine(10,30,20,-1);} else {graphics.outline(10,10,20,20,-1);} if(graphics.containsPointInScissor(90,20)){graphics.horizontalLine(0,10,3,-1);} else {graphics.verticalLine(10,10,30,-1);} graphics.disableScissor(); graphics.disableScissor();'),
 'sizes': source('int width=MC.getWindow().getGuiScaledWidth(); int height=Minecraft.getInstance().getWindow().getGuiScaledHeight(); int text=Minecraft.getInstance().font.width("abc"); graphics.outline(text,0,width,height,-1);'),
 'direct_scale': source('graphics.pose().pushMatrix(); graphics.pose().scale(2); graphics.enableScissor(2,2,20,20); graphics.horizontalLine(1,10,3,-1); graphics.disableScissor(); graphics.pose().popMatrix();'),
 'nested_helpers': source('Panel.draw(graphics,MC,MC.getWindow(),4);',METHODS),
}
REFUSE = {
 'clip_leak':source('graphics.enableScissor(0,0,10,10); graphics.fill(0,0,1,1,-1);'),
 'clip_underflow':source('graphics.disableScissor(); graphics.fill(0,0,1,1,-1);'),
 'clip_unknown':source('graphics.enableScissor(0,0,10,10); other.run(); graphics.disableScissor();'),
 'branch_underflow':source('graphics.enableScissor(0,0,10,10); if(true){graphics.disableScissor();} graphics.disableScissor();'),
 'branch_leak':source('graphics.enableScissor(0,0,10,10); if(true){graphics.enableScissor(0,0,1,1);} graphics.disableScissor();'),
 'pose_underflow':source('graphics.pose().pushMatrix(); if(true){graphics.pose().popMatrix();} graphics.pose().popMatrix();'),
 'lookalike_window':source('graphics.enableScissor(0,0,10,10); int w=other.getWindow().getGuiScaledWidth(); graphics.outline(0,0,w,3,-1); graphics.disableScissor();'),
 'bad_helper':source('Panel.draw(graphics,MC,MC.getWindow(),4);',METHODS.replace('g.disableScissor();','')),
 'helper_cycle':source('Panel.draw(graphics,MC,MC.getWindow(),4);',METHODS.replace('g.pose().pushMatrix();','Panel.stroke(g,font,x);')),
}
# Actual upstream adapter types. These doubles deliberately record only the
# observable API operations the real adapter calls; no simulated SDK admission.
COMMON = r'''
#![allow(dead_code,unused_imports,unused_variables,unused_mut,unused_parens)]
extern crate self as mod_api;
pub mod client {pub mod hud_layout { #[derive(Debug,Clone)] pub enum PoseOp {Translate(f32,f32),Scale(f32,f32),Rotate(f32)} }}
use client::hud_layout::PoseOp;
#[derive(Clone,Debug)] pub struct Text(pub String);
impl Text { pub fn literal(x:impl Into<String>)->Self {Self(x.into())} }
#[derive(Clone,Debug)] pub struct Identifier;
#[derive(Clone,Debug)] pub enum GuiDraw {Push(Vec<PoseOp>),Pop,Fill{x0:i32,y0:i32,x1:i32,y1:i32,color:u32},FillGradient{x0:i32,y0:i32,x1:i32,y1:i32,top:u32,bottom:u32},Text{text:Text,x:i32,y:i32,color:u32,shadow:bool},Texture{id:Identifier,x:i32,y:i32,w:i32,h:i32,uv:[f32;2],src:[i32;2],tex:[i32;2],color:u32}}
pub type GuiDrawError=();
pub struct GuiBlitRegion;
impl GuiBlitRegion {pub fn new(_: [f32;2],_:[i32;2],_:[i32;2])->Self{Self}}
#[derive(Default)] struct Draw {rows:Vec<String>, clips:Vec<[f32;4]>, poses:Vec<PoseOp>}
struct Host;
pub struct Event<'a>{draw:&'a mut dyn DrawContext}
impl Draw {fn record(&mut self,action:String){self.rows.push(format!("{action} clip={:?} pose={:?}",self.clips.last(),self.poses));}}
'''
HORIZON = r'''
pub trait ClientHost{fn text_width(&self,t:&Text)->Result<i32,()>;}
impl ClientHost for Host{fn text_width(&self,t:&Text)->Result<i32,()>{Ok(t.0.encode_utf16().count() as i32*6)}}
pub trait DrawContext{fn size(&self)->[f32;2];fn gui_paint(&mut self,ops:&[GuiDraw])->Result<(),()>;fn push_clip(&mut self,c:[f32;4])->Result<(),()>;fn pop_clip(&mut self)->Result<(),()>;}
impl DrawContext for Draw {
 fn size(&self)->[f32;2]{[120.,80.]}
 fn push_clip(&mut self,c:[f32;4])->Result<(),()>{self.clips.push(c);Ok(())}
 fn pop_clip(&mut self)->Result<(),()>{assert!(self.clips.pop().is_some());Ok(())}
 fn gui_paint(&mut self,ops:&[GuiDraw])->Result<(),()>{
  for op in ops { match op {
    GuiDraw::Push(p)=>self.poses=p.clone(),GuiDraw::Pop=>self.poses.clear(),
    GuiDraw::Fill{x0,y0,x1,y1,color}=>self.record(format!("fill {:?} {}",[*x0,*y0,*x1-*x0,*y1-*y0],color)),
    GuiDraw::Text{text,x,y,color,shadow}=>self.record(format!("text {:?} {:?} {} {}",text.0,[*x,*y],color,shadow)),
    _=>panic!("unexpected drawing operation")
  }} Ok(())
 }
}
'''
SUNRISE = r'''
pub trait ClientHost{fn text_width(&self,t:&Text)->i32;}
impl ClientHost for Host{fn text_width(&self,t:&Text)->i32{t.0.encode_utf16().count() as i32*6}}
pub trait GuiCanvas {
 fn scope(&mut self,pose:&[PoseOp],clip:Option<[f32;4]>,f:&mut dyn FnMut(&mut dyn GuiCanvas)->Result<(),()>)->Result<(),()>;
 fn fill(&mut self,rect:[f32;4],color:u32)->Result<(),()>;
 fn fill_gradient(&mut self,rect:[f32;4],top:u32,bottom:u32)->Result<(),()>;
 fn text(&mut self,t:&Text,at:[f32;2],color:u32,shadow:bool)->Result<(),()>;
 fn texture(&mut self,id:&Identifier,rect:[f32;4],uv:GuiBlitRegion,color:u32)->Result<(),()>;
}
pub trait DrawContext{fn size(&self)->[f32;2];fn draw_gui(&mut self,f:&mut dyn FnMut(&mut dyn GuiCanvas)->Result<(),()>)->Result<(),()>;}
impl DrawContext for Draw {fn size(&self)->[f32;2]{[120.,80.]} fn draw_gui(&mut self,f:&mut dyn FnMut(&mut dyn GuiCanvas)->Result<(),()>)->Result<(),()>{f(self)}}
impl GuiCanvas for Draw {
 fn scope(&mut self,pose:&[PoseOp],clip:Option<[f32;4]>,f:&mut dyn FnMut(&mut dyn GuiCanvas)->Result<(),()>)->Result<(),()> {
   let n=self.poses.len(); self.poses.extend_from_slice(pose); if let Some(c)=clip{self.clips.push(c)}
   let r=f(self); self.poses.truncate(n);if clip.is_some(){self.clips.pop();}r
 }
 fn fill(&mut self,rect:[f32;4],color:u32)->Result<(),()>{self.record(format!("fill {:?} {}",rect.map(|n|n as i32),color));Ok(())}
 fn text(&mut self,t:&Text,at:[f32;2],color:u32,shadow:bool)->Result<(),()>{self.record(format!("text {:?} {:?} {} {}",t.0,at.map(|n|n as i32),color,shadow));Ok(())}
 fn fill_gradient(&mut self,_:[f32;4],_:u32,_:u32)->Result<(),()>{panic!("unexpected gradient")}
 fn texture(&mut self,_:&Identifier,_:[f32;4],_:GuiBlitRegion,_:u32)->Result<(),()>{panic!("unexpected texture")}
}
'''
def run(cmd, *, data=None, cwd=None, timeout=90):
    proc=subprocess.run(list(map(str,cmd)),input=data,cwd=cwd,text=True,capture_output=True,timeout=timeout)
    if proc.returncode: raise RuntimeError(f"{cmd[0]} failed: {proc.stderr[:6000]}")
    return proc.stdout

def flatten(report,target):
    chosen=report.get('sunrise',{}) if target=='sunrise' else {}
    return [l for b in chosen.get('render_gui_post',report['hooks']['render_gui_post']) for l in b['lines']]

def convert(exe,src):
    return json.loads(run([exe],data=json.dumps([{'path':'Test.java','text':src}])))

def classes(report):
    c=report['classes'];return c['files'] if isinstance(c,dict) else c

def compile_run(work,rustc,target,entries):
    adapter=ROOT/'core/src/convert/classes'
    exact=(adapter/'graphics.txt').read_text()+(adapter/f'graphics_{target}.txt').read_text()
    parts=[COMMON,HORIZON if target=='horizon' else SUNRISE]
    for i,(r,lines) in enumerate(entries):
        class_parts=[]
        for name,code in classes(r):
            # The module's inner //! comment belongs at the beginning.
            class_parts.append(f'pub mod {name} {{\n{code}\n}}')
        parts.append(f'mod entry{i} {{use super::*; pub mod classes {{\n{exact}\n'+
                     '\n'.join(class_parts)+'\n}\npub fn run()->Vec<String>{let mut draw=Draw::default();let host=&Host; {let event=Event{draw:&mut draw};\n'+
                     '\n'.join(lines)+'\n} assert!(draw.clips.is_empty());assert!(draw.poses.is_empty()); draw.rows}}')
    parts.append('fn main(){'+''.join(f'println!("CASE {i}:{{:?}}",entry{i}::run());' for i in range(len(entries)))+'}')
    rs=work/'main.rs'; rs.write_text('\n'.join(parts))
    binary=work/'run'
    run([rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',binary])
    return run([binary]).splitlines()

def sdk_check(work,cargo,sdk,target,reports):
    adapter=ROOT/'core/src/convert/classes'
    exact=(adapter/'graphics.txt').read_text()+(adapter/f'graphics_{target}.txt').read_text()
    crate=work/f'sdk-{target}'
    crate.mkdir();(crate/'src').mkdir()
    path=sdk.resolve()/'crates'/f'{target}-mod-api'
    assert (path/'Cargo.toml').is_file(),path
    (crate/'Cargo.toml').write_text('[package]\nname="hopper-hud-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{path}"}}\n')
    parts=['#![allow(dead_code,unused_imports,unused_variables,unused_mut,unused_parens)]']
    for i,r in enumerate(reports):
        modules='\n'.join(f'pub mod {name} {{\n{code}\n}}' for name,code in classes(r))
        parts.append(f"mod entry{i}{{pub mod classes {{\n{exact}\n{modules}\n}}\nstruct Event<'a>{{draw:&'a mut dyn mod_api::DrawContext}}\npub fn run(draw:&mut dyn mod_api::DrawContext,host:&dyn mod_api::ClientHost){{let event=Event{{draw}};\n"+'\n'.join(flatten(r,target))+'\n}}')
    (crate/'src/lib.rs').write_text('\n'.join(parts))
    # Stand-alone crate references the actual pinned SDK source and emitted
    # source; this is a typecheck, not a package admission or game run.
    run([cargo,'check','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
    return {'cases':len(reports),'cargo_check':'passed'}

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--blood',required=True,type=pathlib.Path);a.add_argument('--rust-hopper',required=True,type=pathlib.Path);a.add_argument('--rustc',default='rustc')
    a.add_argument('--sdk-horizon',type=pathlib.Path);a.add_argument('--sdk-sunrise',type=pathlib.Path);a.add_argument('--cargo',default='cargo')
    z=a.parse_args(); exe=z.blood.resolve(); orig=z.rust_hopper.resolve()
    out={}; refs={}; guards={}; runtime={}
    with tempfile.TemporaryDirectory(prefix='hud-wave6-') as tmp:
        work=pathlib.Path(tmp);src=work/'src';src.mkdir()
        for name,java in CASES.items():
            (src/'Test.java').write_text(java)
            r=convert(exe,java)
            assert r['converted']==r['statements'] and r['converted']>0 and not r['complete'],(name,r)
            assert not any('TODO' in l for l in flatten(r,'horizon')), (name,r)
            refs[name]={}
            for target in ['horizon','sunrise']:
                b=json.loads(run([orig,'convert',src,'--json','--target',target],cwd=ROOT))
                refs[name][target]=b
            b=refs[name]['horizon']
            out[name]={'blood':[r['converted'],r['statements']], 'rust':[b['converted'],b['statements']], 'exact_horizon_hook':b['hooks']==r['hooks'], 'blood_class_methods':r['classes']['methods']}
            refs[name]['blood']=r
        for name,java in REFUSE.items():
            r=convert(exe,java)
            assert r['converted']==0 and not any('Graphics::new' in l for l in flatten(r,'horizon')),(name,r)
            guards[name]='inert TODO'
        for target in ['horizon','sunrise']:
            entries=[];links={}
            for name,v in refs.items():
                r=v['blood']; b=v[target]
                i=len(entries);entries.append((r,flatten(r,target)))
                old=flatten(b,target)
                j=None
                if b['converted']==b['statements'] and b['converted']>0 and not any('TODO' in l for l in old) and any('Graphics::new' in l for l in old):
                    j=len(entries);entries.append((b,old))
                links[name]=(i,j)
            traces=compile_run(work,z.rustc,target,entries)
            result={}
            for name,(i,j) in links.items():
                ours=traces[i].split(':',1)[1]
                assert ours!='[]',(name,target)
                if j is not None:
                    assert ours==traces[j].split(':',1)[1], (name,target,ours,traces[j])
                result[name]={'trace_sha256':hashlib.sha256(ours.encode()).hexdigest(),'old_rust_executed_and_equal':j is not None}
            runtime[target]=result
            sdk=getattr(z,'sdk_'+target)
            if sdk:
                runtime[target]['actual_sdk_typecheck']=sdk_check(work,z.cargo,sdk,target,[v['blood'] for v in refs.values()])
    print(json.dumps({'original':'c3d1454 pinned Rust tree','cases':out,'guards':guards,
         'runtime':runtime,'scope':'Actual upstream Graphics adapters against API doubles with overflow checks; optional SDK source check reported when requested; no SDK admission/game test.'},indent=2))
if __name__=='__main__':main()
