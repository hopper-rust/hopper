#!/usr/bin/env python3
"""Replay the original drawing class and its balanced texture subset through
actual Blood/original Hopper, both original Graphics/Kept adapters, JVM and
pinned SDK source. Recording API doubles observe calls, not game assets.
"""
import argparse, ast, hashlib, json, pathlib, re, subprocess, tempfile
import hud_scalar_helpers_differential as h
import hud_scope_wave_proof as base

ROOT=pathlib.Path(__file__).resolve().parents[2]
RAW=h.RAW
SCOPED='\n'.join(line for line in RAW.splitlines() if not any(s in line for s in [
    'Matrix3x2fStack pose =','pose.rotate(','static void other(']))
ALL='''package demo;
import net.minecraft.client.Minecraft; import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor; import net.minecraft.client.renderer.RenderPipelines;
import net.minecraft.resources.Identifier; import net.minecraft.network.chat.Component;
class Demo {
 static final Identifier ICON=Identifier.fromNamespaceAndPath("demo","textures/gui/icon.png");
 static int line(GuiGraphicsExtractor g,Font font,String text,int y){g.text(font,text,2,y,-1);return y+font.lineHeight+1;}
 static void draw(GuiGraphicsExtractor graphics,Font font){
  graphics.blit(RenderPipelines.GUI_TEXTURED,ICON,line(graphics,font,"x",2),line(graphics,font,"y",3),0,0,4,5,32,32);
  graphics.blit(RenderPipelines.GUI_TEXTURED,Identifier.parse("minecraft:textures/gui/a.png"),2,3,0,0.5f,4,5,32,32,0x80FF0000);
  graphics.blit(RenderPipelines.GUI_TEXTURED,Identifier.withDefaultNamespace("textures/gui/a.png"),2,3,0,0,4,5,8,9,32,32);
  graphics.blit(RenderPipelines.GUI_TEXTURED,Demo.ICON,2,3,0,0,4,5,8,9,32,32,0xFF00FF00);
 }
}'''
# Source authority/geometry/refusal variants preserve actual Java shape
# otherwise. A still-supported independent line helper may remain.
GUARDS={
 'unknown_pipeline':SCOPED.replace('RenderPipelines.GUI_TEXTURED','RenderPipelines.GUI'),
 'unbound_static_pipeline':SCOPED.replace('RenderPipelines.GUI_TEXTURED','GUI_TEXTURED'),
 'shadow_pipeline_import':SCOPED.replace('net.minecraft.client.renderer.RenderPipelines','other.RenderPipelines'),
 'unknown_texture':SCOPED.replace('ICON, x, y','unknownTexture, x, y'),
 'dynamic_identifier':SCOPED.replace('ICON, x, y','Identifier.parse(name), x, y'),
 'invalid_resource':SCOPED.replace('"textures/gui/icon.png"','"../textures/gui/icon.png"'),
 'invalid_namespace':SCOPED.replace('"demo", "textures/gui/icon.png"','"InvalidDemo", "textures/gui/icon.png"'),
 'negative_extent':SCOPED.replace('16, 16, 16, 16','16, 16, -1, 16'),
 'unknown_extent':SCOPED.replace('16, 16, 16, 16','16, 16, x, 16'),
 'unscoped_pose':SCOPED.replace('graphics.pose().pushMatrix();',''),
 'unbalanced_clip':SCOPED.replace('graphics.disableScissor();',''),
 'unknown_sprite':SCOPED.replace('graphics.blit(RenderPipelines.GUI_TEXTURED, ICON, x, y, 0, 0, 16, 16, 16, 16);','graphics.blitSprite(RenderPipelines.GUI_TEXTURED, ICON, x, y, 16, 16);'),
 'field_write':SCOPED.replace('Font font = MC.font;','ICON=Identifier.parse("demo:changed");Font font=MC.font;'),
}
MOCK_IDENTIFIER=r'''
#[derive(Clone,Debug)] pub struct Identifier(String);
impl Identifier {
 pub fn from_parts(ns:&str,p:&str)->Result<Self,()>{Ok(Self(format!("{ns}:{p}")))}
 pub fn parse(s:&str)->Result<Self,()>{Ok(Self(if s.contains(':'){s.into()}else{format!("minecraft:{s}")}))}
}
'''
MOCK_REGION=r'''
pub struct GuiBlitRegion{uv:[f32;2],src:[i32;2],tex:[i32;2]}
impl GuiBlitRegion {pub fn new(uv:[f32;2],src:[i32;2],tex:[i32;2])->Self{Self{uv,src,tex}}}
'''
COMMON=base.COMMON.replace('#[derive(Clone,Debug)] pub struct Identifier;',MOCK_IDENTIFIER)
COMMON=COMMON.replace('pub struct GuiBlitRegion;\nimpl GuiBlitRegion {pub fn new(_: [f32;2],_:[i32;2],_:[i32;2])->Self{Self}}',MOCK_REGION)
HORIZON=base.HORIZON.replace('_=>panic!("unexpected drawing operation")','GuiDraw::Texture{id,x,y,w,h,uv,src,tex,color}=>self.record(format!("texture {} {:?} {:?} {:?} {:?} {}",id.0,[*x,*y,*w,*h],uv,src,tex,color)),\n_=>panic!("unexpected drawing operation")')
SUNRISE=base.SUNRISE.replace('fn texture(&mut self,_:&Identifier,_:[f32;4],_:GuiBlitRegion,_:u32)->Result<(),()>{panic!("unexpected texture")}', 'fn texture(&mut self,id:&Identifier,rect:[f32;4],uv:GuiBlitRegion,color:u32)->Result<(),()>{self.record(format!("texture {} {:?} {:?} {:?} {:?} {}",id.0,rect.map(|n|n as i32),uv.uv,uv.src,uv.tex,color));Ok(())}')
JVM=h.JVM_MOCK.replace('void enableScissor(int a,int b,int c,int d){}void disableScissor(){}',r'''
 void nextStratum(){}
 void blit(Object pipe,Identifier id,int x,int y,float u,float v,int w,int h,int tw,int th){
   blit(pipe,id,x,y,u,v,w,h,w,h,tw,th,-1);
 }
 void blit(Object pipe,Identifier id,int x,int y,float u,float v,int w,int h,int tw,int th,int color){
   blit(pipe,id,x,y,u,v,w,h,w,h,tw,th,color);
 }
 void blit(Object pipe,Identifier id,int x,int y,float u,float v,int w,int h,int sw,int sh,int tw,int th){
   blit(pipe,id,x,y,u,v,w,h,sw,sh,tw,th,-1);
 }
 void blit(Object pipe,Identifier id,int x,int y,float u,float v,int w,int h,int sw,int sh,int tw,int th,int color){
   if(pipe!=RenderPipelines.GUI_TEXTURED)throw new AssertionError();
   rows.add("texture "+id.key()+" "+java.util.Arrays.toString(new int[]{x,y,w,h})+" "+java.util.Arrays.toString(new float[]{u,v})+" "+java.util.Arrays.toString(new int[]{sw,sh})+" "+java.util.Arrays.toString(new int[]{tw,th})+" "+Integer.toUnsignedString(color));
 }
 void enableScissor(int a,int b,int c,int d){}void disableScissor(){}
''')+r'''
record Identifier(String key){
 static Identifier fromNamespaceAndPath(String n,String p){return new Identifier(n+":"+p);}
 static Identifier parse(String s){return new Identifier(s.contains(":")?s:"minecraft:"+s);}
 static Identifier withDefaultNamespace(String s){return fromNamespaceAndPath("minecraft",s);}
}
class RenderPipelines {static final Object GUI_TEXTURED=new Object();}
'''

def adapter(target):
    return h.adapter(target)+(ROOT/'core/src/convert/classes/kept.txt').read_text()

def java_rows(java,root,source,which):
    cls=re.sub(r'\bpackage\s+[\w.]+\s*;|\bimport\s+[\w.]+\s*;','',source)
    calls='Demo.draw(g,1.5f,"name",Component.literal("title"));' if which=='scoped' else 'Demo.draw(g,new Font());'
    code='class Main{public static void main(String[] args){GuiGraphicsExtractor g=new GuiGraphicsExtractor();'+calls+'for(String row:g.rows)System.out.println(row);}}'+cls+JVM
    path=root/('Main'+which+'.java');path.write_text(code)
    return h.run([java,'-XX:-UsePerfData',path]).splitlines()

def entry(tag,rows,target,which,real=False):
    calls='Demo::draw(&mut g,1.5,"name",&mod_api::Text::literal("title"));' if which=='scoped' else 'Demo::draw(&mut g,classes::Font);'
    prefix=f'mod {tag}{{'+('' if real else 'use super::*;')+f'pub mod classes{{\n{adapter(target)}\n{h.cls(rows)}\n}}'
    if real:return prefix+f'pub fn run(draw:&mut dyn mod_api::DrawContext,host:&dyn mod_api::ClientHost){{use classes::demo::Demo;let mut g=classes::Graphics::new(draw,host);{calls}}}}}'
    return prefix+f'pub fn run()->Vec<String>{{use classes::demo::Demo;let mut draw=Draw::default();{{let host=&Host;let mut g=classes::Graphics::new(&mut draw,host);{calls}}}assert!(draw.clips.is_empty());assert!(draw.poses.is_empty());draw.rows}}}}'

def digest(trace):
    return hashlib.sha256(json.dumps(trace,ensure_ascii=False).encode()).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('blood','prior','rust-hopper','rustc','java','cargo','sdk-horizon','sdk-sunrise'):
        p.add_argument('--'+arg,required=True,type=pathlib.Path)
    z=p.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-texture-wave-') as d:
        root=pathlib.Path(d);cases={'scoped':SCOPED,'all_overloads':ALL};native={};prior={};receipt={};jvm={};guards={};runtime={}
        raw=h.native(z.blood,RAW);raw_prior=h.native(z.prior,RAW)
        raw_module=dict(raw['files'])['demo']
        assert raw['methods']==1 and raw['left']==2 and raw['keeps'] and 'pub fn icon(' in raw_module and 'pub fn line(' in raw_module and 'pub fn draw(' not in raw_module and 'pub fn other(' not in raw_module,raw
        for name,source in cases.items():
            n=h.native(z.blood,source);p=h.native(z.prior,source)
            m=dict(n['files'])['demo']
            assert n['draws'] and n['keeps'] and n['left']==0 and n['methods']==2 and 'pub fn icon(' in m and 'pub fn draw(' in m,(name,n)
            native[name]=n;prior[name]=p;jvm[name]=java_rows(z.java,root,source,name)
            receipt[name]={'prior_methods':p['methods'],'native_methods':n['methods'],'prior_left':p['left'],'native_left':n['left'],'native_statements':n['statements']}
        for name,source in GUARDS.items():
            r=h.native(z.blood,source);m=dict(r['files']).get('demo','')
            assert 'pub fn draw(' not in m and '.blit(&' not in m,(name,r)
            guards[name]='draw kept as Java TODO'
        for target,mock in [('horizon',HORIZON),('sunrise',SUNRISE)]:
            entries=[];refs={}
            for i,(name,source) in enumerate(cases.items()):
                rows=h.original(z.rust_hopper,source,root/f'original-{name}-{target}',target)
                assert 'pub fn draw(' in dict(rows)['demo'],rows
                refs[name]=rows
                entries.append((f'native{i}',native[name]['files'],name));entries.append((f'old{i}',rows,name))
            rs=root/f'{target}.rs';exe=root/target
            rs.write_text(COMMON+'\n'+mock+'\n'+'\n'.join(entry(tag,rows,target,which) for tag,rows,which in entries)+'\nfn main(){'+''.join(f'println!("{{:?}}",{tag}::run());' for tag,_,_ in entries)+'}')
            h.run([z.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
            traces=[ast.literal_eval(l) for l in h.run([exe]).splitlines()]
            result={}
            for i,name in enumerate(cases):
                ours,old=traces[i*2:i*2+2]
                assert ours==old,(target,name,ours,old)
                assert [r.partition(' clip=')[0] for r in ours]==jvm[name],(target,name,ours,jvm[name])
                result[name]={'adapter_trace_exact_original':True,'java_draw_values_equal':True,'records':len(ours),
                              'texture_records':sum(r.startswith('texture ') for r in ours),'sha256':digest(ours)}
                receipt[name]['original_members']=sorted(re.findall(r'\bpub fn (\w+)',dict(refs[name])['demo']))
            crate=root/f'sdk-{target}';(crate/'src').mkdir(parents=True)
            package=getattr(z,'sdk_'+target).resolve()/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text('[package]\nname="hopper-texture-wave-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{package}"}}\n')
            (crate/'src/lib.rs').write_text('#![allow(dead_code,unused,unused_parens)]\n'+'\n'.join(entry(tag,rows,target,which,True) for tag,rows,which in entries))
            h.run([z.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            result['sdk_source_check']='passed native and original 2 fixtures each'
            runtime[target]=result
        out={'pinned_original':'1815469','raw_original_capture':{'prior_methods':raw_prior['methods'],'new_methods':raw['methods'],'left':raw['left'],'icon_accessor_retained':True,'unscoped_pose_and_sprite_retained':True},
             'fixtures':receipt,'guards':guards,'targets':runtime,
             'scope':'Actual original and native converter output, original Graphics and Kept adapters, independent JVM drawing recording doubles, both pinned SDK source checks; no resource existence, package admission, gameplay or pixel-rendering claim.'}
        print(json.dumps(out,indent=2))
if __name__=='__main__':main()
