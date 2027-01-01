#!/usr/bin/env python3
"""Run actual native/original converters, original Graphics adapters,
Blood's generated sprite extension, independent JVM call/pose recorder,
and actual pinned Horizon/Sunrise SDK source checks."""
import argparse, ast, hashlib, json, pathlib, re, tempfile
import hud_scalar_helpers_differential as h
import hud_texture_values_proof as tex

ROOT=pathlib.Path(__file__).resolve().parents[2]
TESTS=(ROOT/'blood/converter/hud_proxy_sprite_tests.blood').read_text()
IMPORTS='package demo; '+TESTS.split('priv fn hps_source(methods:str)->str{\n    "')[1].split('class Demo {')[0]
BASE=IMPORTS+'class Demo { private static final Minecraft MC=Minecraft.getInstance(); '
def fixture(name):
    return TESTS.split(f'priv fn hps_{name}()->str{{\n    r#"')[1].split('"#\n}')[0]
POSE=BASE+fixture('pose')+'}'
SPRITE=BASE+fixture('sprite')+'}'
# Actual original capture row12 with a balanced second alias pose section.
# The raw row still has an unbounded rotate and a raw texture-file sprite ID.
RAW=tex.RAW
ALIAS=RAW.replace('pose.rotate(0.5f);','pose.pushMatrix(); pose.rotate(0.5f);').replace('graphics.disableScissor();','graphics.disableScissor(); pose.popMatrix();')
ALIAS='\n'.join(l for l in ALIAS.splitlines() if 'static void other(' not in l)
EFFECT=BASE+'''static int line(GuiGraphicsExtractor g, Font f, String s, int y){g.text(f,s,2,y,-1);return y+f.lineHeight+1;}
static void draw(GuiGraphicsExtractor graphics, Font font){
Matrix3x2fStack pose=graphics.pose();pose.pushMatrix();
pose.translate(line(graphics,font,"left",1),line(graphics,font,"right",2));
graphics.blitSprite(RenderPipelines.GUI_TEXTURED,Identifier.parse("demo:panel/icon"),
line(graphics,font,"x",3),line(graphics,font,"y",4),4,5,-1);
pose.popMatrix();
}}'''
CASES={'pose_alias':POSE,'raw_balanced':ALIAS,'sprite_overloads':SPRITE,'effectful_pose_and_sprite':EFFECT}
ORIGINAL_CASES={'pose_alias','raw_balanced'}
GUARDS={
 'matrix_import':POSE.replace('org.joml.Matrix3x2fStack','other.Matrix3x2fStack'),
 'matrix_escape':POSE.replace('pose.pushMatrix();','unknown(pose); pose.pushMatrix();'),
 'matrix_underflow':POSE.replace('pose.pushMatrix();',''),
 'matrix_leak':POSE.replace('pose.popMatrix();',''),
 'matrix_rebind':POSE.replace('pose.pushMatrix();','pose=unknown.pose(); pose.pushMatrix();'),
 'matrix_shadow':POSE.replace('pose.pushMatrix();','Matrix3x2fStack pose=graphics.pose(); pose.pushMatrix();'),
 'window_unknown':POSE.replace('client.getWindow()','unknown.getWindow()'),
 'sprite_texture_id':SPRITE.replace('demo:panel/icon','demo:textures/panel/icon.png'),
 'sprite_pipeline':SPRITE.replace('RenderPipelines.GUI_TEXTURED','RenderPipelines.GUI'),
 'sprite_pipeline_shadow':SPRITE.replace('net.minecraft.client.renderer.RenderPipelines','other.RenderPipelines'),
 'sprite_source_bounds':SPRITE.replace('16,16,2,3,4,5,6,7','4,4,2,3,4,5,6,7'),
 'sprite_negative_offset':SPRITE.replace('16,16,2,3,4,5,6,7','16,16,-1,3,4,5,6,7'),
 'sprite_unproved_extent':SPRITE.replace('16,16,2,3,4,5,6,7','16,16,2,3,4,5,unknown,7'),
 'sprite_dynamic_id':SPRITE.replace('Identifier.parse("demo:panel/icon")','Identifier.parse(unknown)'),
}
EXTENSIONS=re.findall(r'r#"(.*?)"#',(ROOT/'blood/projectgen/hud_sprite_adapter.blood').read_text(),re.S)
assert len(EXTENSIONS)==2
COMMON=tex.COMMON.replace('pub enum PoseOp {Translate(f32,f32),Scale(f32,f32),Rotate(f32)}','pub enum PoseOp {Translate(f32,f32),Scale(f32,f32),Rotate(f32)} #[derive(Clone,Copy,Debug)] pub enum Blend{Textured}')
COMMON=COMMON.replace('pub enum GuiDraw {','pub enum GuiDraw {Sprite{sprite:std::borrow::Cow<\'static,str>,x:i32,y:i32,w:i32,h:i32,region:Option<[i32;4]>,color:u32,blend:client::hud_layout::Blend},')
COMMON+=r'''
#[derive(Clone,Copy,Debug)] pub struct GuiSpriteRegion {size:[i32;2],offset:[i32;2]}
impl GuiSpriteRegion {pub fn new(size:[i32;2],offset:[i32;2])->Self{Self{size,offset}}}
fn sprite_row(id:&str,at:[i32;4],region:Option<[i32;4]>,color:u32)->String{
    format!("sprite {} {:?} {:?} {}",id,at,region,color)
}
'''
HORIZON=tex.HORIZON.replace('_=>panic!("unexpected drawing operation")','GuiDraw::Sprite{sprite,x,y,w,h,region,color,blend:_}=>self.record(sprite_row(sprite,[*x,*y,*w,*h],*region,*color)),\n_=>panic!("unexpected drawing operation")')
SUNRISE=tex.SUNRISE.replace('pub trait GuiCanvas {','pub trait GuiCanvas {\n fn blit_sprite(&mut self,id:&str,dst:[f32;4],region:Option<GuiSpriteRegion>,color:u32,blend:client::hud_layout::Blend)->Result<(),()>;')
SUNRISE=SUNRISE.replace('impl GuiCanvas for Draw {','impl GuiCanvas for Draw {\n fn blit_sprite(&mut self,id:&str,dst:[f32;4],region:Option<GuiSpriteRegion>,color:u32,_:client::hud_layout::Blend)->Result<(),()>{self.record(sprite_row(id,dst.map(|n|n as i32),region.map(|r|[r.size[0],r.size[1],r.offset[0],r.offset[1]]),color));Ok(())}')
# A JVM type-shaped recorder with independent mutable stack aliases. Commands
# are recorded with the exact pose list active at the moment of drawing.
JVM=tex.JVM.replace('class Pose {void pushMatrix(){}void popMatrix(){}void translate(float x,float y){}void scale(float x,float y){}}',r'''
class Matrix3x2fStack {
 final java.util.ArrayList<String> ops = new java.util.ArrayList<>();
 final java.util.ArrayList<Integer> marks = new java.util.ArrayList<>();
 void pushMatrix(){marks.add(ops.size());}
 void popMatrix(){int n=marks.remove(marks.size()-1);while(ops.size()>n)ops.remove(ops.size()-1);}
 void translate(float x,float y){ops.add("Translate("+x+", "+y+")");}
 void rotate(float angle){ops.add("Rotate("+angle+")");}
 void scale(float x,float y){ops.add("Scale("+x+", "+y+")");}
 void scale(float s){scale(s,s);}
}
''').replace('final Pose pose=new Pose();','final Matrix3x2fStack pose=new Matrix3x2fStack();').replace('Pose pose(){','Matrix3x2fStack pose(){')
JVM=JVM.replace('rows.add(', 'record(').replace(' int guiWidth()',r'''
 void record(String row){rows.add(row+" pose="+pose.ops);}
 void blitSprite(Object pipe,Identifier id,int x,int y,int w,int h){blitSprite(pipe,id,x,y,w,h,-1);}
 void blitSprite(Object pipe,Identifier id,int x,int y,int w,int h,int color){sprite(pipe,id,x,y,w,h,"None",color);}
 void blitSprite(Object pipe,Identifier id,int sw,int sh,int u,int v,int x,int y,int w,int h){blitSprite(pipe,id,sw,sh,u,v,x,y,w,h,-1);}
 void blitSprite(Object pipe,Identifier id,int sw,int sh,int u,int v,int x,int y,int w,int h,int color){
   sprite(pipe,id,x,y,w,h,"Some("+java.util.Arrays.toString(new int[]{sw,sh,u,v})+")",color);
 }
 void sprite(Object pipe,Identifier id,int x,int y,int w,int h,String region,int color){
   if(pipe!=RenderPipelines.GUI_TEXTURED)throw new AssertionError();
   record("sprite "+id.key()+" "+java.util.Arrays.toString(new int[]{x,y,w,h})+" "+region+" "+Integer.toUnsignedString(color));
 }
 int guiWidth()''')
def java_rows(java,root,source,name):
    cls=re.sub(r'\bpackage\s+[\w.]+\s*;|\bimport\s+[\w.]+\s*;','',source)
    calls='Demo.draw(g,1.5f,"name",Component.literal("title"));' if name=='raw_balanced' else 'Demo.draw(g,new Font());'
    program='class Main{public static void main(String[] args){GuiGraphicsExtractor g=new GuiGraphicsExtractor();'+calls+'if(!g.pose.ops.isEmpty()||!g.pose.marks.isEmpty())throw new AssertionError();for(String row:g.rows)System.out.println(row);}}'+cls+JVM
    path=root/('Main'+name+'.java');path.write_text(program)
    return h.run([java,'-XX:-UsePerfData',path]).splitlines()
def entry(tag,rows,target,name,real=False):
    calls='Demo::draw(&mut g,1.5,"name",&mod_api::Text::literal("title"));' if name=='raw_balanced' else 'Demo::draw(&mut g,classes::Font);'
    extension=EXTENSIONS[0 if target=='horizon' else 1] if '.__hopper_blit_sprite(' in str(rows) else ''
    prefix=f'mod {tag}{{'+('' if real else 'use super::*;')+f'pub mod classes{{\n{tex.adapter(target)}\n{extension}\n{h.cls(rows)}\n}}'
    if real:return prefix+f'pub fn run(draw:&mut dyn mod_api::DrawContext,host:&dyn mod_api::ClientHost){{use classes::demo::Demo;let mut g=classes::Graphics::new(draw,host);{calls}}}}}'
    return prefix+f'pub fn run()->Vec<String>{{use classes::demo::Demo;let mut draw=Draw::default();{{let host=&Host;let mut g=classes::Graphics::new(&mut draw,host);{calls}}}assert!(draw.clips.is_empty());assert!(draw.poses.is_empty());draw.rows}}}}'
def normalized(rows):
    return [r.partition(' clip=')[0]+' pose='+r.partition(' pose=')[2] for r in rows]
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('blood','prior','rust-hopper','rustc','java','cargo','sdk-horizon','sdk-sunrise'):p.add_argument('--'+a,required=True,type=pathlib.Path)
    a=p.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-hud-proxy-sprite-') as tmp:
        root=pathlib.Path(tmp);raw=h.native(a.blood,RAW);raw_old=h.native(a.prior,RAW)
        code=dict(raw['files'])['demo']
        assert raw['methods']==raw_old['methods']==1 and raw['left']==raw_old['left']==2 and 'pub fn draw(' not in code and 'pub fn other(' not in code
        native={};jvm={};cases={};guards={};targets={}
        for name,source in CASES.items():
            n=h.native(a.blood,source);old=h.native(a.prior,source)
            assert n['draws'] and n['left']==0 and 'pub fn draw(' in dict(n['files'])['demo'],(name,n)
            assert 'pub fn draw(' not in dict(old['files']).get('demo',''),(name,old)
            native[name]=n;jvm[name]=java_rows(a.java,root,source,name)
            cases[name]={'prior_methods':old['methods'],'native_methods':n['methods'],'prior_left':old['left'],'native_left':n['left'],'statements':n['statements']}
        for name,source in GUARDS.items():
            c=h.native(a.blood,source);m=dict(c['files']).get('demo','')
            assert 'pub fn draw(' not in m and '.__hopper_blit_sprite(' not in m,(name,c)
            guards[name]='whole draw method not emitted'
        for target,mock in [('horizon',HORIZON),('sunrise',SUNRISE)]:
            entries=[]
            for idx,(name,source) in enumerate(CASES.items()):
                entries.append((f'native{idx}',native[name]['files'],name))
                old=h.original(a.rust_hopper,source,root/f'original-{target}-{name}',target)
                if name in ORIGINAL_CASES:
                    assert 'pub fn draw(' in dict(old)['demo'],(name,old)
                    entries.append((f'old{idx}',old,name))
                else:
                    assert '.__hopper_blit_sprite(' not in str(old),old
            code=COMMON+'\n'+mock+'\n'+'\n'.join(entry(tag,rows,target,name) for tag,rows,name in entries)+'\nfn main(){'+''.join(f'println!("{{:?}}",{tag}::run());' for tag,_,_ in entries)+'}'
            rs=root/f'{target}.rs';exe=root/target;rs.write_text(code)
            h.run([a.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
            traces={tag:ast.literal_eval(line) for (tag,_,_),line in zip(entries,h.run([exe]).splitlines(),strict=True)}
            result={}
            for idx,name in enumerate(CASES):
                trace=traces[f'native{idx}']
                assert normalized(trace)==jvm[name],(target,name,normalized(trace),jvm[name])
                if name in ORIGINAL_CASES:assert trace==traces[f'old{idx}'],(target,name,trace,traces[f'old{idx}'])
                result[name]={'jvm_draw_and_pose_match':True,'adapter_trace_exact_original':True if name in ORIGINAL_CASES else 'upstream blitSprite explicitly unsupported','records':len(trace),'sprite_records':sum(r.startswith('sprite ') for r in trace),'trace_sha256':hashlib.sha256(json.dumps(trace).encode()).hexdigest()}
            crate=root/f'sdk-{target}';(crate/'src').mkdir(parents=True)
            sdk=getattr(a,'sdk_'+target).resolve()/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text(f'[package]\nname="hopper-proxy-sprite-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={{package="{target}-mod-api",path="{sdk}"}}\n')
            (crate/'src/lib.rs').write_text('#![allow(dead_code,unused,unused_parens)]\n'+'\n'.join(entry(tag,rows,target,name,True) for tag,rows,name in entries))
            h.run([a.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            result['sdk_source_check']='passed 4 native and 2 original outputs';targets[target]=result
        receipt={'baseline':'507b170','raw_original_capture':{'prior_methods':raw_old['methods'],'native_methods':raw['methods'],'left':raw['left'],'unscoped_pose_and_raw_file_sprite_refused':True},'fixtures':cases,'guards':guards,'targets':targets,
                 'scope':'Actual native/original converter output, original Graphics and Kept adapters plus Blood-native target extension, JVM recording doubles and both pinned SDK source checks. Sprite API beyond original is only proved at call/pose level for valid logical IDs; no resource presence, pixel, package-admission or gameplay claim.'}
        print(json.dumps(receipt,indent=2))
if __name__=='__main__':main()
