#!/usr/bin/env python3
"""Original Hopper drawing capture, scalar-returning scoped subset, JVM and
both actual pinned Graphics adapters/SDK source checks."""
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
ORIGINAL=(ROOT/'core/src/convert/classes/tests.rs').read_text()
RAW='package demo; '+ORIGINAL.split('fn drawing() {',1)[1].split('one(r#"',1)[1].split('"#)',1)[0]
SCOPED='\n'.join(l for l in RAW.splitlines() if not any(s in l for s in [
    'static final Identifier ICON','graphics.blit(','Matrix3x2fStack pose =','pose.rotate(','graphics.nextStratum()',
    'static void other(',
]))
# Add a nested effect in an immutable getter. The original writer admits
# this shape but Rust may reject its nested mutable borrow; independently
# verify the Blood lowering against the JVM instead of claiming byte parity.
WIDTH='''package demo; import net.minecraft.client.gui.Font; import net.minecraft.client.gui.GuiGraphicsExtractor;
class Demo {static int line(GuiGraphicsExtractor g,Font f,String text,int y){
g.text(f,text,2,y,-1);return y+f.lineHeight+1;}
static int width(GuiGraphicsExtractor g,Font f){return f.width("number"+line(g,f,"a",2));}}'''
REFUSE={
 'unscoped_pose':SCOPED.replace('graphics.pose().pushMatrix();','').replace('graphics.pose().popMatrix();',''),
 'bad_font_alias':SCOPED.replace('Font font = MC.font;','Font font = unknown.font;'),
 'wrong_font_import':SCOPED.replace('net.minecraft.client.gui.Font','other.Font'),
 'missing_graphics_import':SCOPED.replace('import net.minecraft.client.gui.GuiGraphicsExtractor;',''),
 'unproved_texture':SCOPED.replace('graphics.pose().popMatrix();','graphics.pose().popMatrix();graphics.blitSprite(RenderPipelines.GUI_TEXTURED,ICON,1,2,3,4);'),
 'recursive_line':SCOPED.replace('return y + font.lineHeight + 1;','return line(g,font,text,y);'),
 'unbalanced_clip':SCOPED.replace('graphics.disableScissor();',''),
 'escaped_draw':SCOPED.replace('int y = line(graphics, font, name, font.width(name));','unknown(graphics);int y = line(graphics, font, name, font.width(name));'),
 'lookalike_component':SCOPED.replace('net.minecraft.network.chat.Component','other.Component'),
}
JVM_MOCK=r'''
class Font {final int lineHeight=9;int width(String s){return 6*s.length();}int width(Component c){return width(c.text);}}
class Component {final String text;Component(String text){this.text=text;}static Component literal(String s){return new Component(s);}}
class Minecraft {final Font font=new Font();static Minecraft getInstance(){return new Minecraft();}Window getWindow(){return new Window();}}
class Window {int getGuiScaledWidth(){return 120;}int getGuiScaledHeight(){return 80;}}
class Pose {void pushMatrix(){}void popMatrix(){}void translate(float x,float y){}void scale(float x,float y){}}
class GuiGraphicsExtractor {
 final java.util.ArrayList<String> rows=new java.util.ArrayList<>(); final Pose pose=new Pose();
 int guiWidth(){return 120;}int guiHeight(){return 80;}Pose pose(){return pose;}
 void text(Font f,String s,int x,int y,int c){text(f,Component.literal(s),x,y,c,true);}
 void text(Font f,Component s,int x,int y,int c,boolean shadow){
 rows.add("text \""+s.text+"\" ["+x+", "+y+"] "+Integer.toUnsignedString(c)+" "+shadow);
 }
 void centeredText(Font f,String s,int x,int y,int c){text(f,s,x-f.width(s)/2,y,c);}
 void fill(int x,int y,int x1,int y1,int c){rows.add("fill ["+x+", "+y+", "+(x1-x)+", "+(y1-y)+"] "+Integer.toUnsignedString(c));}
 void enableScissor(int a,int b,int c,int d){}void disableScissor(){}
}
'''
def run(argv,*,data=None,cwd=ROOT,timeout=180):
    r=subprocess.run([str(x) for x in argv],input=data,text=True,capture_output=True,cwd=cwd,timeout=timeout)
    if r.returncode:raise RuntimeError(f'{argv[0]}: {r.stderr[-6000:]}')
    return r.stdout
def native(exe,source):return json.loads(run([exe],data=json.dumps([{'path':'demo/Demo.java','text':source}])))['classes']
def original(exe,source,folder,target):
    folder.mkdir(exist_ok=True);(folder/'demo').mkdir(exist_ok=True);(folder/'demo/Demo.java').write_text(source)
    return json.loads(run([exe,'convert',folder,'--json','--target',target]))['classes']
def adapter(target):
    path=ROOT/'core/src/convert/classes'
    return (path/'graphics.txt').read_text()+(path/f'graphics_{target}.txt').read_text()
def cls(rows):
    return '\n'.join('pub mod '+name+' {\n'+code+'\n}' for name,code in rows)
def rust_entry(tag,rows,target,which,real_sdk=False):
    calls='let answer=Demo::line(&mut g,classes::Font,"first",7);Demo::draw(&mut g,1.5,"name",&mod_api::Text::literal("title"));answer' if which=='scope' else 'Demo::width(&mut g,classes::Font)'
    prefix=f'mod {tag}{{'+('' if real_sdk else 'use super::*;')+f'pub mod classes{{\n{adapter(target)}\n{cls(rows)}\n}}'
    if real_sdk:
        return prefix+f'pub fn run(draw:&mut dyn mod_api::DrawContext,host:&dyn mod_api::ClientHost)->i32{{use classes::demo::Demo;let mut g=classes::Graphics::new(draw,host);{calls}}}}}'
    return prefix+f'pub fn run()->(i32,Vec<String>){{use classes::demo::Demo;let mut draw=Draw::default();let answer={{let host=&Host;let mut g=classes::Graphics::new(&mut draw,host);{calls}}};(answer,draw.rows)}}}}'
def jvm_trace(java,root,source,which):
    src=re.sub(r'\bpackage\s+[\w.]+\s*;|\bimport\s+[\w.]+\s*;','',source)
    calls='int a=Demo.line(g,new Font(),"first",7);Demo.draw(g,1.5f,"name",Component.literal("title"));' if which=='scope' else 'int a=Demo.width(g,new Font());'
    program='class Main{public static void main(String[] args){GuiGraphicsExtractor g=new GuiGraphicsExtractor();'+calls+'System.out.println(a);for(String row:g.rows)System.out.println(row);}}'+src+JVM_MOCK
    path=root/('Main'+which+'.java');path.write_text(program)
    trace=run([java,'-XX:-UsePerfData',path]).splitlines()
    return int(trace[0]),trace[1:]
def view(text,target):
    value,rows=ast.literal_eval(text)
    return value,[row.partition(' clip=')[0] for row in rows]
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for x in ('blood','previous','rust-hopper','rustc','java','output'):ap.add_argument('--'+x,required=True,type=P)
    ap.add_argument('--cargo',type=P)
    ap.add_argument('--cli',type=P,help='optional integrated Hopper Blood native folder entry')
    for t in ('horizon','sunrise'):ap.add_argument('--sdk-'+t,type=P)
    a=ap.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-scalar-draw-proof-') as tmp:
        root=P(tmp);n=native(a.blood.resolve(),SCOPED);prev=native(a.previous.resolve(),SCOPED)
        raw=native(a.blood.resolve(),RAW);raw_prev=native(a.previous.resolve(),RAW)
        raw_class=dict(raw['files'])['demo']
        assert raw['methods']==1 and raw_prev['methods']==0 and raw['left']>=3
        assert 'pub fn line(' in raw_class and 'pub fn draw(' not in raw_class and 'pub fn other(' not in raw_class
        assert n['methods']==2 and n['left']==0 and prev['methods']==0
        width=native(a.blood.resolve(),WIDTH);assert width['methods']==2 and width['left']==0
        jvm_scope=jvm_trace(a.java.resolve(),root,SCOPED,'scope')
        jvm_width=jvm_trace(a.java.resolve(),root,WIDTH,'width')
        result={'raw_capture':{'previous_methods':raw_prev['methods'],'new_methods':raw['methods'],'left':raw['left'],'unscoped_draw_and_texture_refused':True},
                'scope':{'previous_methods':prev['methods'],'new_methods':n['methods'],'left':n['left']},
                'refusals':{},'targets':{}}
        if a.cli:
            folder=root/'native-folder'
            result['native_folder_entry']={}
            for case,source in [('raw_capture',RAW),('scope',SCOPED)]:
                rows=original(a.cli.resolve(),source,folder,'horizon')
                module=dict(rows)['demo']
                count=module.count('pub fn ');todo=module.count('TODO (Java):')
                assert count==result[case]['new_methods'] and todo==result[case]['left']
                result['native_folder_entry'][case]={'methods':count,'todo':todo}
        for name,source in REFUSE.items():
            c=native(a.blood.resolve(),source);module=dict(c['files']).get('demo','')
            assert 'pub fn draw(' not in module,(name,module)
            result['refusals'][name]='draw method not emitted'
        for target,mock in [('horizon',HORIZON),('sunrise',SUNRISE)]:
            old_raw=original(a.rust_hopper.resolve(),RAW,root/('original-raw-'+target),target)
            assert 'pub fn line(' in dict(old_raw)['demo']
            old=original(a.rust_hopper.resolve(),SCOPED,root/('original-scope-'+target),target)
            assert 'pub fn line(' in dict(old)['demo'] and 'pub fn draw(' in dict(old)['demo']
            entries=[('native',n['files'],'scope'),('original',old,'scope'),('width_case',width['files'],'width')]
            parts=[COMMON,mock]+[rust_entry(k,rows,target,which) for k,rows,which in entries]
            parts.append('fn main(){'+''.join('println!("{:?}",'+k+'::run());' for k,_,_ in entries)+'}')
            rs=root/(target+'.rs');bin=root/target;rs.write_text('\n'.join(parts))
            run([a.rustc.resolve(),'--edition=2024','-C','overflow-checks=yes',rs,'-o',bin])
            native_trace,old_trace,width_trace=run([bin]).splitlines()
            assert native_trace==old_trace,(target,native_trace,old_trace)
            expected=jvm_scope
            assert view(native_trace,target)==expected,(target,view(native_trace,target),expected)
            assert view(width_trace,target)==jvm_width,(target,view(width_trace,target),jvm_width)
            result['targets'][target]={'original_and_native_adapter_trace':native_trace,'actual_jvm_draw_values_match':True,'nested_width_native_jvm_trace':width_trace}
            sdk=getattr(a,'sdk_'+target)
            if sdk:
                assert a.cargo
                crate=root/('sdk-'+target);(crate/'src').mkdir(parents=True)
                package=sdk.resolve()/'crates'/f'{target}-mod-api'
                (crate/'Cargo.toml').write_text('[package]\nname="hopper-scalar-draw-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{package}"}}\n')
                (crate/'src/lib.rs').write_text('#![allow(dead_code,unused,unused_parens)]\n'+'\n'.join(rust_entry(k,rows,target,which,True) for k,rows,which in entries))
                run([a.cargo.resolve(),'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
                result['targets'][target]['sdk_source_check']='passed (original scoped output, Blood scoped and width output)'
    result['scope_note']='Actual original drawing fixture, plus scoped subset excluding unsupported texture, unscoped pose alias and nextStratum. Original and Blood emitted Rust execute against pinned recording adapters; actual JVM runs same scoped Java with recording API doubles and nonzero-alpha colors. Actual SDK source typechecks are not gameplay or package admission.'
    a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
