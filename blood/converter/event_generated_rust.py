#!/usr/bin/env python3
"""Compile and execute emitted event fragments with explicit local Rust host stubs.

This checks generated Rust syntax, ownership, state, and observable stub traces only,
not HMod ABI, actual Minecraft execution, or library-hook implementations.
"""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--rustc',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('event-differential-results.json'));a=p.parse_args()
cases=json.loads(a.report.read_text())['cases']
prefix=r'''
#![allow(dead_code,unused_variables,unused_imports)]
use std::sync::atomic::{AtomicI32,Ordering::Relaxed};
#[derive(Clone)] struct Text(String);
impl Text { fn literal(v:impl Into<String>)->Self{Self(v.into())} }
struct Host{last:String,command:String,present:bool,paused:bool}
impl Host{
 fn chat_line(&mut self,text:Text){self.last=text.0}
 fn send_chat(&mut self,text:&str){self.command=text.to_owned()}
 fn local_player(&self)->Option<()>{if self.present{Some(())}else{None}}
 fn is_paused(&self)->bool{self.paused}
}
struct Event{system:bool,message:Text,command:String}
#[derive(PartialEq,Debug)] enum Flow{Cancel,Continue}
'''
factory='let mut host=Host{last:String::new(),command:String::new(),present:true,paused:false}; let mut event=Event{system:true,message:Text::literal("echo"),command:"hello".to_string()};'
cases_checks={
 'instance_ref':('client_tick_post','hook(&mut host,&event); assert_eq!(host.last,"Hi");'),
 'same_class_static_ref':('client_tick_post','hook(&mut host,&event); assert_eq!(host.last,"Hi");'),
 'cross_file_static_ref':('client_tick_post','hook(&mut host,&event); assert_eq!(host.last,"Hi");'),
 'cross_file_same_package_ref':('client_tick_post','hook(&mut host,&event);'),
 'duplicate_body_ref':('client_tick_post','hook(&mut host,&event);'),
 'state_in_private_ref':('client_tick_post','for _ in 0..4 {hook(&mut host,&event);} assert_eq!(TICKS.load(Relaxed),0);hook(&mut host,&event);assert_eq!(TICKS.load(Relaxed),1);'),
 'neo_ref_and_annotation_once':('client_tick_post','hook(&mut host,&event);'),
 'neo_cross_file_static_ref':('client_tick_post','hook(&mut host,&event);'),
 'neo_typed_lambda':('client_tick_post','hook(&mut host,&event);'),
 'neo_explicit_class_arg':('client_tick_post','hook(&mut host,&event);'),
 'qualified_fabric_class':('client_tick_post','hook(&mut host,&event);'),
 'explicit_static_fabric_field':('client_tick_post','hook(&mut host,&event);'),
 'player_level_alias':('client_tick_post','hook(&mut host,&event);assert_eq!(host.last,"Hi");assert_eq!(host.command,"/spawn");host.present=false;host.last.clear();host.command.clear();hook(&mut host,&event);assert!(host.last.is_empty());assert!(host.command.is_empty());'),
 'client_presence_simplification':('client_tick_post','hook(&mut host,&event);assert_eq!(host.last,"a");host.present=false;host.last.clear();hook(&mut host,&event);assert!(host.last.is_empty());'),
 'received_message_again':('client_chat_received','assert_eq!(hook(&mut host,&event),Flow::Continue);assert_eq!(host.last,"echo");event.system=false;host.last.clear();hook(&mut host,&event);assert!(host.last.is_empty());'),
 'command_ref':('command','assert_eq!(hook(&mut host,&event),Flow::Cancel);event.command="other".into();assert_eq!(hook(&mut host,&event),Flow::Continue);'),
}
def compile_run(code):
 with tempfile.TemporaryDirectory(prefix='event-generated-rust-') as td:
  src=pathlib.Path(td)/'test.rs';exe=pathlib.Path(td)/'test';src.write_text(code)
  build=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(src),'-o',str(exe)],text=True,capture_output=True,timeout=30)
  if build.returncode:return {'compiled':False,'ran':False,'error':build.stderr}
  run=subprocess.run([str(exe)],text=True,capture_output=True,timeout=5)
  return {'compiled':True,'ran':run.returncode==0,'error':run.stderr}
result={}
for name,(hook,checks) in cases_checks.items():
 case=cases[name]['blood']
 lines='\n'.join(case['hooks'][hook][0]['lines'])
 if any(l.strip().startswith('// TODO') for l in lines.splitlines()):
  result[name]={'compiled':False,'ran':False,'error':'unexpected TODO in positive fixture'};continue
 variables='\n'.join(decl for _,decl in case['variables'])
 flow=hook in ('client_chat_received','command')
 signature='->Flow' if flow else ''
 suffix='\nFlow::Continue' if flow else ''
 code=prefix+'\n'+variables+'\nfn hook(host:&mut Host,event:&Event)'+signature+'{\n'+lines+suffix+'\n}\nfn main(){'+factory+checks+'}'
 result[name]=compile_run(code)
summary={'rustc':subprocess.run([str(a.rustc.resolve()),'--version'],text=True,capture_output=True,check=True).stdout.strip(),'passed':sum(v['compiled'] and v['ran'] for v in result.values()),'total':len(result),'cases':result}
print(json.dumps(summary,indent=2))
if summary['passed']!=summary['total']:raise SystemExit(1)
