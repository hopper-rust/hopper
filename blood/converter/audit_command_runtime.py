#!/usr/bin/env python3
"""Compile actual native-emitted Rust first-match handlers and exercise dispatch.
The host is a recording double, not the Horizon game; no Java API runtime claim.
"""
import argparse,json,subprocess,pathlib,tempfile,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--converter',type=pathlib.Path,required=True);p.add_argument('--rustc',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
base='''import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback;
import static net.fabricmc.fabric.api.client.command.v2.ClientCommands.literal;
import static net.fabricmc.fabric.api.client.command.v2.ClientCommands.argument;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import net.minecraft.network.chat.Component;
class A {void init(){ClientCommandRegistrationCallback.EVENT.register((dispatcher,access)->dispatcher.register(literal("home")%s));}}'''
word='.then(argument("name",StringArgumentType.word()).executes(c->{c.getSource().sendFeedback(Component.literal("word"));return 1;}))'
num='.then(argument("n",IntegerArgumentType.integer(1,9)).executes(c->{c.getSource().sendFeedback(Component.literal("integer"));return 1;}))'
literal='.then(literal("list").executes(c->{c.getSource().sendFeedback(Component.literal("literal"));return 1;}))'
fixtures=[('word-first',base%(word+num+literal),[('home list','literal'),('home 4','word'),('home 11','word'),('home abc','word'),('home !','none'),('home','none'),('home list extra','none')]),('integer-first',base%(num+word+literal),[('home list','literal'),('home 4','integer'),('home 1','integer'),('home 9','integer'),('home 0','word'),('home 10','word'),('home -1','word'),('home abc','word'),('home !','none')])]
out=[]
with tempfile.TemporaryDirectory(prefix='hopper-audit-command-runtime-') as td:
 w=pathlib.Path(td)
 for name,src,cases in fixtures:
  proc=subprocess.run([str(a.converter.resolve())],input=json.dumps([{'path':'Test.java','text':src}]),text=True,capture_output=True,check=True,timeout=60)
  obj=json.loads(proc.stdout)
  lines=obj['hooks']['command'][0]['lines']
  data='\n'.join(lines)
  harness='''enum Flow {Continue,Cancel}
struct Event<'a>{command:&'a str}
struct Text(String);
impl Text{fn literal(s:impl Into<String>)->Self{Self(s.into())}}
struct Host{seen:Vec<String>}
impl Host{fn chat_line(&mut self,t:Text){self.seen.push(t.0);}}
fn run(event:Event,host:&mut Host)->Flow{
'''+data+'''
Flow::Continue
}
fn main(){for command in std::env::args().skip(1){let mut host=Host{seen:vec![]};
 let _=run(Event{command:&command},&mut host);
 println!("{}",host.seen.first().map(String::as_str).unwrap_or("none"));
}}
'''
  rs=w/(name+'.rs');rs.write_text(harness);exe=w/name
  compile=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(rs),'-o',str(exe)],text=True,capture_output=True,timeout=60)
  assert compile.returncode==0,compile.stderr
  ran=subprocess.run([str(exe),*[q for q,_ in cases]],text=True,capture_output=True,check=True,timeout=60)
  seen=ran.stdout.strip().splitlines()
  checks=[{'command':q,'expected':expected,'actual':result,'pass':result==expected} for (q,expected),result in zip(cases,seen)]
  assert len(checks)==len(cases) and all(c['pass'] for c in checks)
  out.append({'fixture':name,'generated_lines':lines,'generated_rust_compiled':True,'checks':checks,'sunrise_inert':all(l.startswith('// TODO') for l in obj['sunrise']['register_client_commands'][0]['lines'])})
ret={'pass':True,'cases':sum(len(x['checks']) for x in out),'results':out,'boundary':'Native converter actual emitted Rust exercised using mock host; not a Java Brigadier implementation or gameplay test.'}
a.out.write_text(json.dumps(ret,indent=2)+'\n')
print('actual emitted Rust runtime cases',ret['cases'],'pass')
