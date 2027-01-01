#!/usr/bin/env python3
"""Execute actual emitted shared-state event fragments in minimal local Rust host stubs."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--rustc',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('hardening-differential-results.json'));a=p.parse_args()
cases=json.loads(a.report.read_text())['cases']
prefix=r'''
#![allow(dead_code,unused_variables,unused_imports,unused_parens)]
use std::sync::atomic::{AtomicI32,AtomicI64,AtomicBool,Ordering::Relaxed};
struct Host;
struct Draw {count:u32}
impl Draw {fn fill(&mut self,_:[f32;4],_:u32){self.count+=1;}}
struct Event{draw:Draw,layer:String,system:bool}
#[derive(PartialEq,Debug)] enum Flow{Continue,Cancel}
'''
factory='let mut host=Host;let mut event=Event{draw:Draw{count:0},layer:"player_health".into(),system:true};'
checks={
 'shared_tick_hud':'render_gui_post(&mut host,&mut event);assert_eq!(event.draw.count,1);client_tick_post(&mut host,&mut event);render_gui_post(&mut host,&mut event);assert_eq!(event.draw.count,1);client_tick_post(&mut host,&mut event);render_gui_post(&mut host,&mut event);assert_eq!(event.draw.count,2);',
 'shared_lifecycle_tick':'client_setup(&mut host,&mut event);assert_eq!(N.load(Relaxed),4);client_tick_post(&mut host,&mut event);assert_eq!(N.load(Relaxed),5);client_stopping(&mut host,&mut event);assert_eq!(N.load(Relaxed),0);',
 'shared_hud_registry_sunrise_layer':'client_tick_post(&mut host,&mut event);gui_layer_post(&mut host,&mut event);assert_eq!(event.draw.count,1);event.layer="armor_level".into();gui_layer_post(&mut host,&mut event);assert_eq!(event.draw.count,1);sun_gui_layer_post(&mut host,&mut event);assert_eq!(event.draw.count,2);event.layer="player_health".into();sun_gui_layer_post(&mut host,&mut event);assert_eq!(event.draw.count,2);',
 'shared_neo_tick_render':'render_gui_post(&mut host,&mut event);assert_eq!(event.draw.count,0);client_tick_post(&mut host,&mut event);render_gui_post(&mut host,&mut event);assert_eq!(event.draw.count,1);',
 'private_neo_annotation_state':'client_tick_post(&mut host,&mut event);assert_eq!(N.load(Relaxed),1);',
 'shared_chat_allow_state':'assert_eq!(client_chat_received(&mut host,&mut event),Flow::Cancel);client_tick_post(&mut host,&mut event);assert_eq!(client_chat_received(&mut host,&mut event),Flow::Continue);event.system=false;assert_eq!(client_chat_received(&mut host,&mut event),Flow::Continue);',
 'private_neo_ref_state':'client_tick_post(&mut host,&mut event);assert_eq!(N.load(Relaxed),1);'
}
def compile_run(code):
 with tempfile.TemporaryDirectory(prefix='hardening-state-generated-') as td:
  path=pathlib.Path(td);src=path/'test.rs';exe=path/'test';src.write_text(code)
  b=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(src),'-o',str(exe)],capture_output=True,text=True,timeout=30)
  if b.returncode:return {'compiled':False,'ran':False,'error':b.stderr}
  r=subprocess.run([str(exe)],capture_output=True,text=True,timeout=5)
  return {'compiled':True,'ran':r.returncode==0,'error':r.stderr}
results={}
for name,assertions in checks.items():
 c=cases[name]['blood'];variables='\n'.join(v for _,v in c['variables']);functions=[]
 for target in ('hooks','sunrise'):
  for hook,blocks in c[target].items():
   body='\n'.join(line for b in blocks for line in b['lines'])
   if any(l.strip().startswith('// TODO') for l in body.splitlines()):raise RuntimeError('unexpected TODO '+name)
   name_rust=('sun_' if target=='sunrise' else '')+hook
   flow=hook=='client_chat_received'
   functions.append('fn '+name_rust+'(host:&mut Host,event:&mut Event)'+('->Flow' if flow else '')+'{\n'+body+('Flow::Continue' if flow else '')+'\n}')
 code=prefix+'\n'+variables+'\n'+'\n'.join(functions)+'\nfn main(){'+factory+assertions+'}'
 results[name]=compile_run(code)
summary={'rustc':subprocess.run([str(a.rustc.resolve()),'--version'],capture_output=True,text=True,check=True).stdout.strip(),'passed':sum(v['compiled'] and v['ran'] for v in results.values()),'total':len(results),'cases':results}
print(json.dumps(summary,indent=2))
if summary['passed']!=summary['total']:raise SystemExit(1)
