#!/usr/bin/env python3
"""Compile and execute actual positive Blood-emitted flow fragments using local host stubs.
No actual Horizon/Sunrise ABI or game launch is involved."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--rustc',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('flow-differential-results.json'));a=p.parse_args()
cases=json.loads(a.report.read_text())['cases']
prefix=r'''
#![allow(dead_code,unused_variables,unused_mut,unused_parens)]
const ID:&str="demo";
struct Text(String);
impl Text { fn literal(s:impl Into<String>)->Self{Self(s.into())} }
struct Host{chats:Vec<String>,closed:bool,clicks:u32}
impl Host {
 fn chat_line(&mut self,t:Text){self.chats.push(t.0)}
 fn close_screen(&mut self){self.closed=true}
 fn consume_click(&mut self,_:&str,_:&str)->bool{if self.clicks>0{self.clicks-=1;true}else{false}}
}
struct Event{system:bool,overlay:bool}
#[derive(PartialEq,Debug)] enum Flow {Continue,Cancel}
'''
factory='let mut host=Host{chats:vec![],closed:false,clicks:3};let mut event=Event{system:true,overlay:false};'
checks={
 'for_pure':('assert_eq!(n,3);','hook(&mut host,&event);assert_eq!(host.chats,["x3"]);'),
 'for_desc':('assert_eq!(n,3);','hook(&mut host,&event);'),
 'for_inclusive':('assert_eq!(n,4);','hook(&mut host,&event);'),
 'for_local_bound':('assert_eq!(limit,3);assert_eq!(n,3);','hook(&mut host,&event);'),
 'for_break_continue':('assert_eq!(n,3);','hook(&mut host,&event);assert_eq!(host.chats,["x3"]);'),
 'for_host_effect':('','hook(&mut host,&event);assert_eq!(host.chats,["x0","x1","x2"]);'),
 'for_return':('','hook(&mut host,&event);assert!(!host.closed);'),
 'while_progress':('assert_eq!(n,0);','hook(&mut host,&event);assert_eq!(host.chats,["x3","x2","x1"]);'),
 'while_true_break':('assert_eq!(n,1);','hook(&mut host,&event);'),
 'while_key_break':('','hook(&mut host,&event);assert_eq!(host.clicks,2);'),
 'do_counted':('assert_eq!(n,3);','hook(&mut host,&event);'),
 'do_false':('assert_eq!(n,1);','hook(&mut host,&event);assert!(host.closed);'),
 'enhanced_pure':('assert_eq!(n,1);','hook(&mut host,&event);'),
 'enhanced_host':('','hook(&mut host,&event);assert_eq!(host.chats,["x0","x2","x0"]);'),
 'integer_switch_arrow':('assert_eq!(count,1);','hook(&mut host,&event);'),
 'integer_switch_colon':('assert_eq!(count,1);','hook(&mut host,&event);'),
 'integer_switch_host':('','hook(&mut host,&event);assert_eq!(host.chats,["a"]);'),
 'flattened_else_if':('','hook(&mut host,&event);assert!(host.closed);'),
 'scope_blocks':('','hook(&mut host,&event);assert_eq!(host.chats,["x1","x2"]);'),
 'literal_assert':('','hook(&mut host,&event);assert!(host.closed);'),
 'allow_expression':('','assert_eq!(hook(&mut host,&event),Flow::Continue);event.overlay=true;assert_eq!(hook(&mut host,&event),Flow::Cancel);event.system=false;assert_eq!(hook(&mut host,&event),Flow::Continue);'),
 'allow_return':('','assert_eq!(hook(&mut host,&event),Flow::Continue);event.overlay=true;assert_eq!(hook(&mut host,&event),Flow::Cancel);event.system=false;assert_eq!(hook(&mut host,&event),Flow::Continue);'),
}
def compile_run(code):
 with tempfile.TemporaryDirectory(prefix='flow-generated-rust-') as td:
  src=pathlib.Path(td)/'test.rs';exe=pathlib.Path(td)/'test';src.write_text(code)
  b=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(src),'-o',str(exe)],text=True,capture_output=True,timeout=30)
  if b.returncode:return {'compiled':False,'ran':False,'error':b.stderr}
  r=subprocess.run([str(exe)],text=True,capture_output=True,timeout=5)
  return {'compiled':True,'ran':r.returncode==0,'error':r.stderr}
result={}
for name,(inside,after) in checks.items():
 c=cases[name]['blood'];flow=name.startswith('allow_');hook='client_chat_received' if flow else 'client_tick_post'
 lines='\n'.join(c['hooks'][hook][0]['lines'])
 if any(x.strip().startswith('// TODO') for x in lines.splitlines()):
  result[name]={'compiled':False,'ran':False,'error':'unexpected TODO in positive fixture'};continue
 signature='->Flow' if flow else ''
 suffix='\nFlow::Continue' if flow else ''
 code=prefix+'\nfn hook(host:&mut Host,event:&Event)'+signature+'{\n'+lines+'\n'+inside+suffix+'\n}\nfn main(){'+factory+after+'}'
 result[name]=compile_run(code)
summary={'rustc':subprocess.run([str(a.rustc.resolve()),'--version'],text=True,capture_output=True,check=True).stdout.strip(),'passed':sum(v['compiled'] and v['ran'] for v in result.values()),'total':len(result),'cases':result}
print(json.dumps(summary,indent=2))
if summary['passed']!=summary['total']:raise SystemExit(1)
