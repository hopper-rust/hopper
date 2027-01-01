#!/usr/bin/env python3
"""Compile/run native Blood-emitted command and config hook fragments in local Rust stubs.
No game, actual Horizon/Sunrise SDK, or network is involved."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--rustc',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('config-command-results.json'));a=p.parse_args()
cases=json.loads(a.report.read_text())['cases']
prefix=r'''
#![allow(dead_code,unused_variables,unused_mut,unused_parens)]
struct Text(String);
impl Text { fn literal(v:impl Into<String>)->Self{Self(v.into())} }
struct Host{ last:String }
impl Host {
 fn chat_line(&mut self,text:Text){self.last=text.0}
 fn setting_bool(&self,_:&str)->Option<bool>{Some(true)}
 fn setting_f64(&self,_:&str)->Option<f64>{Some(5.0)}
 fn setting_choice(&self,_:&str)->Option<usize>{Some(1)}
}
#[derive(PartialEq,Debug)] enum Flow { Cancel, Continue }
struct Event{command:String,commands:Vec<Command>}
enum CommandArgumentValue{ Integer(i32), Boolean(bool), Number(f64), String(String) }
struct Invocation{ key:String, value:CommandArgumentValue }
impl Invocation{ fn argument(&self,k:&str)->Option<&CommandArgumentValue>{if self.key==k{Some(&self.value)}else{None}}}
struct Command{ body:Option<Box<dyn Fn(&mut Host,&Invocation)->Option<i32>>> }
impl Command{
 fn new(_:&str)->Self{Self{body:None}}
 fn executes_client<F: Fn(&mut Host,&Invocation)->Option<i32>+'static>(mut self,f:F)->Self{self.body=Some(Box::new(f));self}
}
'''
commands={
 'bounded_integer':(['bounded -2','bounded 9'],['bounded -3','bounded 10','bounded +2','bounded 2147483648','bounded 2.0'],('value','Integer',[-2,9],[-3,10])),
 'bounded_unused_integer':(['bounded 1','bounded 9'],['bounded 0','bounded 10'],('value','Integer',[1,9],[0,10])),
 'unbounded_integer':(['int -2147483648','int 2147483647'],['int -2147483649','int 2147483648','int +1'],None),
 'boolean_value':(['bool true','bool false'],['bool TRUE','bool 1'],('enabled','Boolean',[True,False],[])),
 'finite_double_unused':(['num 0','num -1.25'],['num NaN','num inf','num 1e3','num '+('9'*400)],('value','Number',[0.0,1.25],['f64::NAN','f64::INFINITY'])),
 'word_validation':(['word Ab1_.+-'],['word hello!','word hé','word "quoted"','word '],('word','String',['Ab1_.+-'],['hello!','hé','"quoted"',''])),
 'greedy_nonempty':(['say two words'],['say '],('message','String',['two words'],[''])),
 'long_full_domain':(['long -9223372036854775808','long 9223372036854775807'],['long 9223372036854775808','long +5'],None),
 'long_bounded_i32_domain':(['long 0','long 9'],['long -1','long 10'],('value','Integer',[0,9],[-1,10])),
 'disjoint_static_import_branches':(['home list','home next'],['home','home invalid'],None),
 'reserved_argument_binding':(['x true'],['x hello!'],('true','String',['true'],['hello!'])),
}
def string(x):return json.dumps(x,ensure_ascii=False)
def lit(kind,v):
 if kind=='String':return string(v)+'.into()'
 if kind=='Boolean':return str(v).lower()
 return str(v)
def compile_run(code):
 with tempfile.TemporaryDirectory(prefix='config-generated-rust-') as td:
  src=pathlib.Path(td)/'fixture.rs';exe=pathlib.Path(td)/'fixture';src.write_text(code)
  build=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(src),'-o',str(exe)],text=True,capture_output=True,timeout=30)
  if build.returncode:return {'compiled':False,'ran':False,'error':build.stderr}
  run=subprocess.run([str(exe)],text=True,capture_output=True,timeout=5)
  return {'compiled':True,'ran':run.returncode==0,'error':run.stderr}
def hook(case,key,host='hooks'):return '\n'.join(case['blood'][host][key][0]['lines'])
result={}
for n,(valid,invalid,sun) in commands.items():
 c=cases[n];body=hook(c,'command')
 checks=''.join('assert_eq!(run('+string(v)+'),Flow::'+('Cancel' if yes else 'Continue')+');' for yes,inputs in ((True,valid),(False,invalid)) for v in inputs)
 sunrise=''
 if sun is not None:
  name,kind,good,bad=sun;reg=hook(c,'register_client_commands','sunrise')
  sunrise='fn sun(v:CommandArgumentValue)->Option<i32>{let mut event=Event{command:String::new(),commands:vec![]};let mut host=Host{last:String::new()};'+reg+'\nlet invocation=Invocation{key:'+string(name)+'.into(),value:v};(event.commands[0].body.as_ref().unwrap())(&mut host,&invocation)}\n'
  checks+=''.join('assert_eq!(sun(CommandArgumentValue::'+kind+'('+lit(kind,v)+')),'+('Some(1)' if yes else 'None')+');' for yes,values in ((True,good),(False,bad)) for v in values)
 code=prefix+'\nfn run(input:&str)->Flow{let event=Event{command:input.into(),commands:vec![]};let mut host=Host{last:String::new()};\n'+body+'\nFlow::Continue}\n'+sunrise+'fn main(){'+checks+'}'
 result[n]=compile_run(code)
for n in ('cloth_range_choice_and_toggle','cloth_reversed_enum','midnight_float_and_bool','terminal_clock_execute'):
 body=hook(cases[n],'client_tick_post')
 code=prefix+'\nfn tick(host:&mut Host){\n'+body+'\n}\nfn main(){let mut host=Host{last:String::new()};tick(&mut host);}'
 result[n]=compile_run(code)
summary={'rustc':subprocess.run([str(a.rustc.resolve()),'--version'],capture_output=True,text=True,check=True).stdout.strip(),'passed':sum(x['compiled'] and x['ran'] for x in result.values()),'total':len(result),'cases':result}
print(json.dumps(summary,indent=2))
if summary['passed']!=summary['total']:raise SystemExit(1)
