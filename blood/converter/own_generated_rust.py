#!/usr/bin/env python3
"""Compile and run actual Blood-emitted Rust primitive-state fragments.
Isolated standard-library atomic tests only; no game or native mod ABI."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--rustc',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('own-differential-results.json'));a=p.parse_args()
cases=json.loads(a.report.read_text())['cases']
checks={
 'private_with_other_class':'post();post();assert_eq!(N.load(Relaxed),2);',
 'shared_two_ticks':'for _ in 0..4{pre();post();}assert_eq!(N.load(Relaxed),0);pre();post();assert_eq!(N.load(Relaxed),1);',
 'shared_readonly_second_tick':'for _ in 0..4{pre();post();}assert_eq!(N.load(Relaxed),4);',
 'qualified_package_state':'for _ in 0..1201{post();}assert_eq!(TICKS.load(Relaxed),0);post();assert_eq!(TICKS.load(Relaxed),1);',
 'static_import_package_state':'for _ in 0..1201{post();}assert_eq!(TICKS.load(Relaxed),0);',
 'qualified_public_constant':'post();assert_eq!(N.load(Relaxed),1200);',
 'static_import_public_constant':'post();assert_eq!(N.load(Relaxed),1200);',
 'singleton_instance':'assert_eq!(LAST.load(Relaxed),-1);post();assert_eq!(LAST.load(Relaxed),1);assert_eq!(TICKS.load(Relaxed),1);',
 'duplicate_and_ID_names':'post();assert_eq!(A_N.load(Relaxed),1);assert_eq!(B_N.load(Relaxed),1);assert_eq!(MAIN_ID.load(Relaxed),1);',
 'logger_literal':'post();assert_eq!(N.load(Relaxed),1);',
 'unreachable_write':'post();',
 'private_ref_multi_file':'post();assert_eq!(N.load(Relaxed),1);'
}
def compile_run(code):
 with tempfile.TemporaryDirectory(prefix='own-state-generated-') as td:
  src=pathlib.Path(td)/'test.rs';exe=pathlib.Path(td)/'test';src.write_text(code)
  b=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(src),'-o',str(exe)],capture_output=True,text=True,timeout=30)
  if b.returncode:return {'compiled':False,'ran':False,'error':b.stderr}
  r=subprocess.run([str(exe)],capture_output=True,text=True,timeout=5)
  return {'compiled':True,'ran':r.returncode==0,'error':r.stderr}
result={}
for name,assertions in checks.items():
 c=cases[name]['blood']
 variables='\n'.join(decl for _,decl in c['variables'])
 lines={}
 for hook,fn in [('client_tick_pre','pre'),('client_tick_post','post')]:
  blocks=c['hooks'].get(hook,[])
  lines[fn]='\n'.join(line for block in blocks for line in block['lines'])
 if any(x.strip().startswith('// TODO') for text in lines.values() for x in text.splitlines()):
  result[name]={'compiled':False,'ran':False,'error':'unexpected TODO in positive fixture'};continue
 code='#![allow(unused_imports,unused_parens,dead_code)]\nuse std::sync::atomic::{AtomicI32,AtomicI64,AtomicBool,Ordering::Relaxed};\n'+variables+'\nfn pre(){\n'+lines['pre']+'\n}\nfn post(){\n'+lines['post']+'\n}\nfn main(){'+assertions+'}'
 result[name]=compile_run(code)
summary={'rustc':subprocess.run([str(a.rustc.resolve()),'--version'],text=True,capture_output=True,check=True).stdout.strip(),'passed':sum(v['compiled'] and v['ran'] for v in result.values()),'total':len(result),'cases':result}
print(json.dumps(summary,indent=2))
if summary['passed']!=summary['total']:raise SystemExit(1)
