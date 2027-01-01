#!/usr/bin/env python3
"""Real original and native screen-helper conversion, pinned Graphics adapters,
recording API doubles on both targets, and optional official SDK source checks.
No screen constructor or lifecycle is claimed converted.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile

from hud_scope_wave_proof import COMMON, HORIZON, SUNRISE

ROOT=Path(__file__).resolve().parents[2]
IMPORTS='import net.minecraft.client.gui.screens.Screen;import net.minecraft.client.gui.GuiGraphicsExtractor;import net.minecraft.network.chat.Component;'
DIRECT=IMPORTS+'''class Panel extends Screen {
 Panel(){super(Component.literal("Panel"));}
 int w(GuiGraphicsExtractor g){return width;}
 int h(GuiGraphicsExtractor g){return this.height;}
 int text(GuiGraphicsExtractor g,String label){return this.font.width(label)+minecraft.font.lineHeight;}
 int window(GuiGraphicsExtractor g){return this.minecraft.getWindow().getGuiScaledWidth()+minecraft.getWindow().getGuiScaledHeight();}
 void show(GuiGraphicsExtractor g){g.text(font,"hello",width/2,height/2,-1);g.fill(width/2,height/2,width,height,-1);g.centeredText(this.minecraft.font,"😀",width/2,height/2,-1);}
}'''
BASE='package base;import net.minecraft.client.gui.screens.Screen;import net.minecraft.network.chat.Component;public class Base extends Screen{public Base(){super(Component.literal("Base"));}}'
CHILD='package panel;import base.Base;import net.minecraft.client.gui.GuiGraphicsExtractor;class Panel extends Base{Panel(){super();}int sizes(GuiGraphicsExtractor g){return width*2+this.height;}void show(GuiGraphicsExtractor g){g.fill(1,2,width,height,7);}}'
CONTAINER='''import net.minecraft.client.gui.screens.inventory.AbstractContainerScreen;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.world.inventory.AbstractContainerMenu;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.network.chat.Component;
abstract class Panel extends AbstractContainerScreen{
Panel(AbstractContainerMenu m,Inventory i,Component title){super(m,i,title);}
int sizes(GuiGraphicsExtractor g){return font.width("xyz")+width+height;}
void show(GuiGraphicsExtractor g){g.text(font,"raw",width,height,7,false);}
}'''
CASES={
 'direct':({'Panel.java':DIRECT},['panel.w(&mut g)','panel.h(&mut g)','panel.text(&mut g,"Ω😀")','panel.window(&mut g)']),
 'local_ancestor':({'base/Base.java':BASE,'panel/Panel.java':CHILD},['panel.sizes(&mut g)']),
 'container':({'Panel.java':CONTAINER},['panel.sizes(&mut g)']),
}
REFUSE={
 'wrong_root':{'Panel.java':DIRECT.replace('net.minecraft.client.gui.screens.Screen','other.Screen')},
 'widget':{'Panel.java':DIRECT.replace('net.minecraft.client.gui.screens.Screen','net.minecraft.client.gui.components.AbstractWidget').replace('extends Screen','extends AbstractWidget')},
 'wrong_graphics':{'Panel.java':DIRECT.replace('net.minecraft.client.gui.GuiGraphicsExtractor','other.GuiGraphicsExtractor')},
 'same_name_screen':{'Panel.java':DIRECT,'Other.java':'class Screen{}'},
 'same_name_graphics':{'Panel.java':DIRECT,'Other.java':'class GuiGraphicsExtractor{}'},
 'shadow_field':{'Panel.java':DIRECT.replace('Panel(){','int width;Panel(){')},
 'shadow_generic_field':{'Panel.java':DIRECT.replace('Panel(){','Holder<Integer> font;Panel(){')},
 'shadow_ancestor':{'Panel.java':CHILD,'Base.java':BASE.replace('public Base(){','private int width;public Base(){')},
 'unknown_ancestor':{'Panel.java':CHILD},
 'cycle':{'Panel.java':CHILD.replace('package panel;import base.Base;','package base;'),'Base.java':'package base;class Base extends Panel{Base(){super();}}'},
 'mutating_inherited':{'Panel.java':DIRECT.replace('return width;','width=4;return width;')},
 'unsupported_constructor':{'Panel.java':DIRECT.replace('super(Component.literal("Panel"));','super(Component.literal("Panel"));init();')},
 'lack_draw_scope':{'Panel.java':IMPORTS+'class Panel extends Screen{Panel(){super(Component.literal("p"));}int f(){return width;}}'},
 'static_scope':{'Panel.java':IMPORTS+'class Panel extends Screen{Panel(){super(Component.literal("p"));}static int f(GuiGraphicsExtractor g){return width;}}'},
 'escaped_draw_scope':{'Panel.java':IMPORTS+'class Panel extends Screen{Panel(){super(Component.literal("p"));}int f(GuiGraphicsExtractor g){unknown(g);return width;}}'},
 'duplicate_draw_scope':{'Panel.java':IMPORTS+'class Panel extends Screen{Panel(){super(Component.literal("p"));}int f(GuiGraphicsExtractor g,GuiGraphicsExtractor h){return width;}}'},
}
def run(argv,*,data=None,cwd=ROOT,timeout=180):
    r=subprocess.run([str(a) for a in argv],input=data,capture_output=True,text=True,cwd=cwd,timeout=timeout)
    if r.returncode:raise RuntimeError(f'{argv[0]}: {r.stderr[-7000:]}')
    return r.stdout
def request(files):
    return json.dumps([{'path':name,'text':source} for name,source in files.items()])
def adapter(target):
    p=ROOT/'core/src/convert/classes'
    return (p/'graphics.txt').read_text()+(p/f'graphics_{target}.txt').read_text()
def render_entry(tag,rows,probes,target,real_sdk=False):
    classes='\n'.join('pub mod '+name+' {\n'+code+'\n}' for name,code in rows)
    calls='let sizes=vec!['+','.join(probes)+'];panel.show(&mut g);sizes'
    if real_sdk:
        return f'''mod {tag}{{pub mod classes{{{adapter(target)}\n{classes}\n}}
pub fn run(draw:&mut dyn mod_api::DrawContext,host:&dyn mod_api::ClientHost)->Vec<i32>{{
let panel=classes::panel::Panel{{}};let mut g=classes::Graphics::new(draw,host);{calls}}}}}'''
    return f'''mod {tag}{{use super::*;pub mod classes{{{adapter(target)}\n{classes}\n}}
pub fn run()->(Vec<i32>,Vec<String>){{
let mut draw=Draw::default();let host=&Host;
let values={{let panel=classes::panel::Panel{{}};let mut g=classes::Graphics::new(&mut draw,host);{calls}}};
(values,draw.rows)}}}}'''
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for flag in ('rust-hopper','blood','previous','rustc','output'):
        ap.add_argument('--'+flag,required=True,type=Path)
    ap.add_argument('--cargo',type=Path)
    for t in ('horizon','sunrise'):ap.add_argument('--sdk-'+t,type=Path)
    args=ap.parse_args()
    current=args.blood.resolve();previous=args.previous.resolve()
    record={'cases':{},'refusals':[],'targets':{}}
    with tempfile.TemporaryDirectory(prefix='hopper-screen-inherited-') as d:
        root=Path(d);entries=[]
        for name,(files,probes) in CASES.items():
            folder=root/name;folder.mkdir()
            for path,source in files.items():
                f=folder/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(source)
            new=json.loads(run([current],data=request(files)))['classes']
            before=json.loads(run([previous],data=request(files)))['classes']
            assert new['draws'] and not before['draws'] and new['methods']>before['methods'],(name,new,before)
            # A class helper gain is not a complete screen/constructor port.
            assert new['left']>=1 and 'TODO (Java): Panel' in dict(new['files'])['panel']
            refs={t:json.loads(run([args.rust_hopper.resolve(),'convert',folder,'--json','--target',t]))['classes'] for t in ('horizon','sunrise')}
            assert all('panel' in dict(rows) for rows in refs.values())
            entries.append((name,new['files'],refs,probes))
            record['cases'][name]={'previous_methods':before['methods'],'native_methods':new['methods'],'left':new['left'],'scalar_observations':len(probes)}
        for name,files in REFUSE.items():
            result=json.loads(run([current],data=request(files)))['classes']
            assert not result['draws'],(name,result)
            record['refusals'].append(name)
        for target in ('horizon','sunrise'):
            parts=[COMMON,HORIZON if target=='horizon' else SUNRISE];sdk_parts=['#![allow(dead_code,unused,unused_parens)]']
            for i,(name,new,refs,probes) in enumerate(entries):
                for side,rows in [('native',new),('original',refs[target])]:
                    tag=side+str(i)
                    parts.append(render_entry(tag,rows,probes,target))
                    sdk_parts.append(render_entry(tag,rows,probes,target,True))
            parts.append('fn main(){'+''.join(f'println!("{{:?}}",native{i}::run());println!("{{:?}}",original{i}::run());' for i in range(len(entries)))+'}')
            rs=root/(target+'.rs');binary=root/target
            rs.write_text('\n'.join(parts))
            run([args.rustc.resolve(),'--edition=2024','-C','overflow-checks=yes',rs,'-o',binary])
            outputs=run([binary]).splitlines()
            assert len(outputs)==len(entries)*2 and outputs[::2]==outputs[1::2],(target,outputs)
            record['targets'][target]={'matching_runtime_traces':{name:output for (name,*_),output in zip(entries,outputs[::2])}}
            sdk=getattr(args,'sdk_'+target)
            if sdk:
                assert args.cargo
                package=sdk.resolve()/'crates'/f'{target}-mod-api'
                crate=root/('sdk-'+target);(crate/'src').mkdir(parents=True)
                (crate/'Cargo.toml').write_text('[package]\nname="hopper-screen-inherited-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{package}"}}\n')
                (crate/'src/lib.rs').write_text('\n'.join(sdk_parts))
                run([args.cargo.resolve(),'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
                record['targets'][target]['sdk_source_check']='passed (original and Blood outputs)'
    record['scope']='Original and native class modules compiled with actual pinned Graphics adapter. Both targets executed on deterministic recording API doubles; optional source typechecks use actual SDK crates. No game lifecycle, .hmod admission or gameplay claim.'
    args.output.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(record,ensure_ascii=False))
if __name__=='__main__':main()
