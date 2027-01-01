#!/usr/bin/env python3
"""Compile/run emitted positive hook bodies in tiny, local Rust test harnesses.

This checks generated Rust syntax, ownership and selected state traces. It is not a
Horizon/Sunrise ABI or Minecraft game test. Input is the actual CLI differential report.
"""
import argparse, json, pathlib, subprocess, tempfile
p=argparse.ArgumentParser()
p.add_argument('--rustc',required=True,type=pathlib.Path)
p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('state-differential-results.json'))
a=p.parse_args()
cases=json.loads(a.report.read_text())['cases']
prefix=r'''
#![allow(dead_code,unused_variables,unused_mut)]
use std::sync::atomic::{AtomicBool,AtomicI32,AtomicI64,Ordering::Relaxed};
const ID:&str="demo";
struct Text(String);
impl Text { fn literal(value:impl Into<String>)->Self{Self(value.into())} }
struct Host { clicks:u32, last:String }
impl Host {
 fn consume_click(&mut self,_id:&str,_key:&str)->bool{if self.clicks>0{self.clicks-=1;true}else{false}}
 fn chat_line(&mut self,value:Text){self.last=value.0}
}
'''
factory='let mut host=Host{clicks:0,last:String::new()};'
checks={
 'atomic_toggle_count_and_guard':'tick(&mut host); assert_eq!(TICKS.load(Relaxed),1); host.clicks=1; tick(&mut host); assert!(!ENABLED.load(Relaxed)); assert_eq!(TICKS.load(Relaxed),1);',
 'atomic_assign_and_long_widen':'tick(&mut host); assert_eq!(TICKS.load(Relaxed),1); assert_eq!(LAST.load(Relaxed),1);',
 'atomic_compound':'tick(&mut host); assert_eq!(TICKS.load(Relaxed),3);',
 'atomic_constant_fold':'tick(&mut host); assert_eq!(TICKS.load(Relaxed),1);',
 'atomic_constant_wrap':'tick(&mut host); assert_eq!(GOT.load(Relaxed),1410065408);',
 'constant_string_and_int':'tick(&mut host); assert_eq!(host.last,"a1200");',
 'strict_local_decrement_loop':'tick(&mut host);',
 'strict_local_increment_loop':'tick(&mut host);',
 'array_and_list_local_mutations':'tick(&mut host);',
 'array_read_and_write':'tick(&mut host);',
 'array_length':'tick(&mut host);',
 'list_add_and_empty':'tick(&mut host);',
 'list_add_and_size':'tick(&mut host);',
}
result={}
for name,assertions in checks.items():
 case=cases[name]
 lines=case['blood']['hooks']['client_tick_post'][0]['lines']
 if any(line.lstrip().startswith('// TODO') for line in lines):
  raise RuntimeError('unexpected TODO in positive '+name)
 variables='\n'.join(code for _,code in case['blood_variables'])
 code=prefix+'\n'+variables+'\nfn tick(host:&mut Host){\n'+'\n'.join(lines)+'\n}\nfn main(){'+factory+assertions+'}\n'
 with tempfile.TemporaryDirectory(prefix='converter-generated-rust-') as td:
  src=pathlib.Path(td)/'fixture.rs'; binary=pathlib.Path(td)/'fixture'; src.write_text(code)
  build=subprocess.run([str(a.rustc.resolve()),'--edition=2024','-D','warnings','-A','unused_imports','-A','unused_parens',str(src),'-o',str(binary)],text=True,capture_output=True,timeout=30)
  if build.returncode==0:
   run=subprocess.run([str(binary)],text=True,capture_output=True,timeout=5)
   result[name]={'compiled':True,'ran':run.returncode==0,'error':run.stderr}
  else: result[name]={'compiled':False,'ran':False,'error':build.stderr}
summary={'rustc':subprocess.run([str(a.rustc.resolve()),'--version'],text=True,capture_output=True,check=True).stdout.strip(),'passed':sum(v['compiled'] and v['ran'] for v in result.values()),'total':len(result),'cases':result}
print(json.dumps(summary,indent=2))
if summary['passed']!=summary['total']: raise SystemExit(1)
