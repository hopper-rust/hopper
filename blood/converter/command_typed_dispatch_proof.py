#!/usr/bin/env python3
"""Actual Brigadier JVM parser/action oracle, native emitted Rust, original
converter comparison, and both official SDK source typechecks.

Only Fabric's source/feedback APIs are recording doubles. The Java parser
and registration/execution are the cached official Brigadier JAR itself.
The Rust recording host returns the typed invocation observed by Brigadier;
the separate SDK typecheck uses the actual pinned API, not these doubles.
"""
import argparse,base64,hashlib,json,pathlib,re,subprocess,tempfile
ROOT=pathlib.Path(__file__).resolve().parents[2]
TESTS=(ROOT/'blood/converter/command_typed_dispatch_tests.blood').read_text()
SOURCE=TESTS.split('priv fn typed_cmd_source(body:str)->str{\n    "')[1].split('"\n}')[0]
def tree(name):return TESTS.split(f'priv fn typed_cmd_{name}()->str{{\n    r#"')[1].split('"#\n}')[0]
def source(t):return SOURCE.replace('$body','d.register('+t+');')
CASES={
 'quoted':(source(tree('quoted')),['phrase help','phrase hello 2','phrase "two words" -2',"phrase 'single quote' 9",'phrase "" 0','phrase "escaped \\"quote\\"" 3','phrase help 1','phrase "help" 1','phrase hi 10','phrase "unterminated 1','phrase hi','phrase hi +1','phrase hi  1']),
 'quoted_group':(source('ClientCommands.literal("group").then(ClientCommands.literal("left").then(ClientCommands.argument("message",StringArgumentType.string()).executes(c->{c.getSource().sendFeedback(Component.literal("left"));return 1;}))).then(ClientCommands.literal("right").then(ClientCommands.argument("message",StringArgumentType.word()).executes(c->{c.getSource().sendFeedback(Component.literal("right"));return 1;}))).then(ClientCommands.argument("fallback",StringArgumentType.word()).executes(c->{c.getSource().sendFeedback(Component.literal("fallback"));return 1;}))'),['group left "a b"',"group left 'a b'",'group right hi','group foo','group left','group right','group right "a b"','group left "unterminated','group foo extra']),
 'greedy':(source(tree('greedy')),['compose bob list','compose bob hello world','compose bob  keep   spaces','compose bob "literal quotes"','compose bob list extra','compose bob','compose bob ','compose bob\tlist','compose ! no']),
 'long':(source(tree('wide')),['wide 0','wide 2147483648','wide -2147483649','wide 9223372036854775807','wide -9223372036854775808','wide 9223372036854775808','wide -9223372036854775809','wide +1','wide 1.2','wide']),
 'deep':(source(tree('deep')),['branch true yes','branch false yes','branch 1 num','branch 9 num','branch 0 num','branch 10 num','branch false num','branch 1 yes','branch true yes extra','branch 1  num']),
 'bounded':(source('ClientCommands.literal("limit").then(ClientCommands.argument("n",IntegerArgumentType.integer(1,9)).executes(c->{c.getSource().sendFeedback(Component.literal("limit="+IntegerArgumentType.getInteger(c,"n")));return 1;}))'),['limit 1','limit 9','limit 0','limit 10','limit +1','limit 2147483648']),
 'unbounded_long':(source('ClientCommands.literal("full").then(ClientCommands.argument("n",LongArgumentType.longArg()).executes(c->{c.getSource().sendFeedback(Component.literal("full="+LongArgumentType.getLong(c,"n")));return 1;}))'),['full -9223372036854775808','full 9223372036854775807','full 9223372036854775808','full 1.0']),
}
# Original-supported valid shapes for which original and native executable
# code are both comparable; original knowingly lacks quote/typed-greedy and
# registration bounds, so do not treat its invalid-input behavior as Java.
ORIGINAL_VALID={'quoted':{'phrase help'},'quoted_group':{'group right hi'},'long':{'wide 0','wide 2147483648','wide -2147483649','wide 9223372036854775807','wide -9223372036854775808'},'deep':{'branch true yes','branch false yes','branch 1 num','branch 9 num'},'bounded':{'limit 1','limit 9'},'unbounded_long':{'full -9223372036854775808','full 9223372036854775807'}}
GUARDS={
 'overlap':source('ClientCommands.literal("x").then(ClientCommands.argument("a",StringArgumentType.string()).executes(c->{return 1;})).then(ClientCommands.argument("b",StringArgumentType.word()).executes(c->{return 1;}))'),
 'same_name':source('ClientCommands.literal("x").then(ClientCommands.argument("a",LongArgumentType.longArg()).executes(c->{return 1;})).then(ClientCommands.argument("a",IntegerArgumentType.integer()).executes(c->{return 1;}))'),
 'fake_long':source(tree('wide')).replace('com.mojang.brigadier.arguments.LongArgumentType','other.LongArgumentType'),
 'false_predicate':source(tree('wide')).replace('ClientCommands.literal("wide")','ClientCommands.literal("wide").requires(c->false)'),
 'alias_rebind':source(tree('quoted')).replace('src.sendFeedback(feedback);src.sendFeedback(feedback);','src=other;src.sendFeedback(feedback);'),
 'alias_escape':source(tree('quoted')).replace('src.sendFeedback(feedback);src.sendFeedback(feedback);','unknown(ctx);src.sendFeedback(feedback);'),
 'wrong_source':source(tree('quoted')).replace('FabricClientCommandSource src=ctx.getSource()','OtherSource src=ctx.getSource()'),
 'unproved_branch':source(tree('greedy')).replace('src.sendFeedback(Component.literal(user+":"+message));','unknown(src);'),
}
JAVA=r'''
import com.mojang.brigadier.*;
import com.mojang.brigadier.arguments.*;
import com.mojang.brigadier.builder.*;
import com.mojang.brigadier.context.*;
import com.mojang.brigadier.tree.*;
import com.mojang.brigadier.exceptions.*;
import java.util.*;
import java.nio.charset.StandardCharsets;
record Component(String s){static Component literal(String s){return new Component(s);}}
class FabricClientCommandSource {
 final List<String> rows=new ArrayList<>();
 void sendFeedback(Component c){rows.add(c.s());}
 void sendError(Component c){rows.add(c.s());}
}
class ClientCommands {
 static LiteralArgumentBuilder<FabricClientCommandSource> literal(String name){return LiteralArgumentBuilder.literal(name);}
 static <T> RequiredArgumentBuilder<FabricClientCommandSource,T> argument(String name,ArgumentType<T> kind){return RequiredArgumentBuilder.argument(name,kind);}
}
class ClientCommandRegistrationCallback {
 static final Event EVENT=new Event();
 interface Listener {void register(CommandDispatcher<FabricClientCommandSource> d,Object access);}
 static class Event {
  final CommandDispatcher<FabricClientCommandSource> dispatcher=new CommandDispatcher<>();
  void register(Listener l){l.register(dispatcher,new Object());}
 }
}
class Main {
 static String q(String text){return Base64.getEncoder().encodeToString(text.getBytes(StandardCharsets.UTF_8));}
 public static void main(String[] args)throws Exception{
  new Demo().init();
  var dispatcher=ClientCommandRegistrationCallback.EVENT.dispatcher;
  var source=new FabricClientCommandSource();
  for(String line:args){
   source.rows.clear();
   var parsed=dispatcher.parse(line,source);
   try {
    int result=dispatcher.execute(parsed);if(result!=1)throw new AssertionError(result);
    var context=parsed.getContext();var chunks=new ArrayList<String>();
    chunks.add("ok");
    for(var parsedNode:context.getNodes()){
      var node=parsedNode.getNode();
      if(node instanceof LiteralCommandNode<?>){chunks.add("L:"+q(node.getName()));}
      else if(node instanceof ArgumentCommandNode<?,?>){
       var value=context.getArguments().get(node.getName()).getResult();
       var kind=value instanceof Long?"long":value instanceof Integer?"int":value instanceof Boolean?"bool":"str";
       chunks.add("A:"+q(node.getName())+":"+kind+":"+q(value.toString()));
      }else throw new AssertionError(node);
    }
    for(String row:source.rows)chunks.add("M:"+q(row));
    System.out.println(String.join("\t",chunks));
   }catch(CommandSyntaxException e){System.out.println("none");}
  }
 }
}
'''
# Exact text is encoded in UTF-8/base64 for reliable tab/newline transport.
def decode(s):return base64.b64decode(s).decode()
def run(cmd,*,data=None,cwd=ROOT,timeout=180):
    p=subprocess.run(list(map(str,cmd)),input=data,text=True,capture_output=True,cwd=cwd,timeout=timeout)
    if p.returncode:raise RuntimeError(f'{cmd[0]}: {p.stderr[-24000:]}')
    return p.stdout
def java_results(java,jar,root,s,inputs):
    stripped=re.sub(r'\bimport\s+[\w.]+\s*;','',s)
    file=root/'Main.java';file.write_text(JAVA[:JAVA.index('record Component')]+JAVA[JAVA.index('class Main {'):]+JAVA[JAVA.index('record Component'):JAVA.index('class Main {')]+stripped)
    rows=run([java,'-XX:-UsePerfData','--class-path',jar,file,*inputs]).splitlines()
    assert len(rows)==len(inputs),rows
    out=[]
    for line,raw in zip(inputs,rows,strict=True):
        result={'input':line,'ok':raw!='none','literals':[],'args':[],'messages':[]}
        if raw!='none':
            for chunk in raw.split('\t')[1:]:
                typ,*v=chunk.split(':')
                if typ=='L':result['literals'].append(decode(v[0]))
                elif typ=='M':result['messages'].append(decode(v[0]))
                elif typ=='A':result['args'].append([decode(v[0]),v[1],decode(v[2])])
                else:raise AssertionError(chunk)
        out.append(result)
    return out
def native(exe,s):return json.loads(run([exe],data=json.dumps([{'path':'Demo.java','text':s}])))
def original(exe,s,folder):
    folder.mkdir();(folder/'Demo.java').write_text(s)
    return json.loads(run([exe,'convert',folder,'--json','--target','horizon']))
def lines(report,key,target='horizon'):
    return '\n'.join(line for block in report.get('hooks' if target=='horizon' else 'sunrise',{}).get(key,[]) for line in block['lines'])
def rs_string(s):return json.dumps(s,ensure_ascii=False)
def rs_vec(values):return 'vec!['+','.join('String::from('+rs_string(x)+')' for x in values)+']' if values else 'Vec::<String>::new()'
def rs_invocation(row):
    if not row['ok']:return 'None'
    args=[]
    for name,kind,value in row['args']:
        variant={'str':'String','int':'Integer','long':'Long','bool':'Boolean'}[kind]
        code=rs_string(value)+'.into()' if kind=='str' else value
        args.append(f'Argument{{name:{rs_string(name)}.into(),value:CommandArgumentValue::{variant}({code})}}')
    return 'Some(Invocation{literals:'+rs_vec(row['literals'])+',arguments:vec!['+','.join(args)+']})'
MOCK=r'''
#![allow(unused,dead_code)]
extern crate self as mod_api;
#[derive(Clone,Debug)] pub enum CommandArgumentValue{String(String),Integer(i32),Long(i64),Boolean(bool)}
#[derive(Clone,Debug)] struct Argument{name:String,value:CommandArgumentValue}
#[derive(Clone,Debug)] struct Invocation{literals:Vec<String>,arguments:Vec<Argument>}
impl Invocation{fn argument(&self,n:&str)->Option<&CommandArgumentValue>{self.arguments.iter().find(|a|a.name==n).map(|a|&a.value)}}
#[derive(Clone)] struct Text(String);impl Text{fn literal(s:impl Into<String>)->Self{Self(s.into())}}
#[derive(Debug,PartialEq)]enum Flow{Continue,Cancel}
struct Host{input:Option<Invocation>,messages:Vec<String>,parses:std::cell::Cell<u32>}
impl Host{
 fn client_session(&self)->&Self{self}
 fn client_command_invocation(&self,_:&str)->Option<Invocation>{self.parses.set(self.parses.get()+1);self.input.clone()}
 fn chat_line(&mut self,t:Text){self.messages.push(t.0);}
}
struct Event<'a>{command:&'a str}
struct Registration{commands:Vec<Command>}
struct Command{usage:String,exec:Option<Box<dyn Fn(&mut Host,&Invocation)->Option<i32>>>}
impl Command{
 fn new(usage:&str)->Self{Self{usage:usage.into(),exec:None}}
 fn executes_client(mut self,f:impl Fn(&mut Host,&Invocation)->Option<i32>+'static)->Self{self.exec=Some(Box::new(f));self}
}
'''
def fixture_module(tag,report,rows):
    reg=lines(report,'register_client_commands')
    sun=lines(report,'register_client_commands','sunrise')
    hook=lines(report,'command')
    assert 'client_command_invocation(event.command)' in hook and hook.count('client_command_invocation(')==1
    checks=[]
    for row in rows:
        checks.append(f'({rs_string(row["input"])},{rs_invocation(row)},{str(row["ok"]).lower()},{rs_vec(row["messages"])})')
    # Corruption guards: an exact path with the wrong type / unexpected extra
    # arg must match no arm, even though a real SDK never exposes this input.
    good=next(r for r in rows if r['ok'] and r['args'])
    invalid=dict(good,args=[list(x) for x in good['args']])
    first=invalid['args'][0];first[1]='str' if first[1]!='str' else 'bool';first[2]='false'
    checks.append(f'("wrong-type",{rs_invocation(invalid)},false,Vec::<String>::new())')
    extra=dict(good,args=[*good['args'],['unexpected','str','bad']])
    checks.append(f'("extra-arg",{rs_invocation(extra)},false,Vec::<String>::new())')
    return f'''mod {tag}{{use super::*;
fn register(event:&mut Registration){{{reg}}}
fn sunrise(event:&mut Registration){{{sun}}}
fn horizon(host:&mut Host,event:&mut Event)->Flow{{{hook}
Flow::Continue}}
pub fn probe(){{
let mut hr=Registration{{commands:vec![]}};register(&mut hr);
let mut sr=Registration{{commands:vec![]}};sunrise(&mut sr);
assert_eq!(hr.commands.iter().map(|c|&c.usage).collect::<Vec<_>>(),sr.commands.iter().map(|c|&c.usage).collect::<Vec<_>>());
for (line,input,ok,messages) in [{','.join(checks)}]{{
let mut host=Host{{input:input.clone(),messages:vec![],parses:std::cell::Cell::new(0)}};
let result=horizon(&mut host,&mut Event{{command:line}});
assert_eq!(result==Flow::Cancel,ok,"Horizon {{line}}");assert_eq!(host.messages,messages,"Horizon {{line}}");assert_eq!(host.parses.get(),1);
host.messages.clear();let mut n=0;
if let Some(inv)=input.as_ref(){{for cmd in &sr.commands{{if (cmd.exec.as_ref().unwrap())(&mut host,inv)==Some(1){{n+=1}}}}}}
assert_eq!(n,usize::from(ok),"Sunrise {{line}}");assert_eq!(host.messages,messages,"Sunrise {{line}}");
}}
println!("{{}}", {len(checks)});
}}
}}'''
def sdk_module(tag,report,target):
    if target=='horizon':
        imports='use mod_api::{self,ClientHost,Command,CommandEvent,Flow,RegisterClientCommandsEvent,Text};'
        hooks=f'pub fn horizon(host:&mut dyn ClientHost,event:&mut CommandEvent<\'_>)->Flow{{{lines(report,"command")}\nFlow::Continue}}'
    else:
        imports='use mod_api::{self,ClientHost,Command,CommandArgumentValue,RegisterClientCommandsEvent,Text};'
        hooks=''
    return f'mod {tag}{{{imports}\npub fn register(event:&mut RegisterClientCommandsEvent<\'_>){{{lines(report,"register_client_commands",target)}}}\n{hooks}\n}}'
def old_module(tag,old,rows):
    selected=[r for r in rows if r['input'] in ORIGINAL_VALID.get(tag,set())]
    if not selected:return '',0
    hook=lines(old,'command')
    if not hook:return '',0
    checks=','.join(f'({rs_string(r["input"])},{rs_vec(r["messages"])})' for r in selected)
    return f'''mod old_{tag}{{use super::*;fn horizon(host:&mut Host,event:&mut Event)->Flow{{{hook}\nFlow::Continue}}
pub fn probe(){{for (line,messages) in [{checks}]{{let mut host=Host{{input:None,messages:vec![],parses:std::cell::Cell::new(0)}};assert_eq!(horizon(&mut host,&mut Event{{command:line}}),Flow::Cancel, "old {{line}}");assert_eq!(host.messages,messages,"old {{line}}");}}}}}}''',len(selected)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for v in ('blood','prior','rust-hopper','rustc','java','brigadier','cargo','sdk-horizon','sdk-sunrise'):p.add_argument('--'+v,required=True,type=pathlib.Path)
    a=p.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-command-typed-proof-') as td:
        root=pathlib.Path(td);results={};guards={};modules=[];orig_modules=[];actual={};calls=[];old_calls=[];java_total=0;old_count=0
        for tag,(src,inputs) in CASES.items():
            n=native(a.blood,src);prior=native(a.prior,src);old=original(a.rust_hopper,src,root/f'old-{tag}')
            assert n['converted']==n['statements']>0 and 'TODO' not in lines(n,'register_client_commands') and 'TODO' not in lines(n,'register_client_commands','sunrise'),(tag,n)
            rows=java_results(a.java,a.brigadier,root,src,inputs)
            java_total+=len(rows)
            modules.append(fixture_module(tag,n,rows));calls.append(f'{tag}::probe();')
            om,count=old_module(tag,old,rows)
            if om:orig_modules.append(om);old_calls.append(f'old_{tag}::probe();');old_count+=count
            results[tag]={'prior_converted':prior['converted'],'prior_statements':prior['statements'],'new_converted':n['converted'],'new_statements':n['statements'],'actual_java_cases':rows,'original_valid_runtime_cases':count,'native_sdk_usages':lines(n,'register_client_commands')}
            actual[tag]=n
        for tag,src in GUARDS.items():
            n=native(a.blood,src);h=lines(n,'command')
            assert 'client_command_invocation(' not in h and 'CommandArgumentValue::' not in h,(tag,n)
            guards[tag]='no typed root emitted'
        rs=root/'native.rs';exe=root/'native'
        rs.write_text(MOCK+'\n'+'\n'.join(modules+orig_modules)+'\nfn main(){'+''.join(calls+old_calls)+'}')
        run([a.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
        counts=[int(x) for x in run([exe]).splitlines()];assert counts==[len(v[1])+2 for v in CASES.values()],counts
        sdk={}
        for target in ('horizon','sunrise'):
            crate=root/f'sdk-{target}';(crate/'src').mkdir(parents=True)
            path=getattr(a,'sdk_'+target).resolve()/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text('[package]\nname="hopper-command-typed-sdk"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{path}"}}\n')
            (crate/'src/lib.rs').write_text('#![allow(unused,dead_code)]\n'+'\n'.join(sdk_module(tag,n,target) for tag,n in actual.items()))
            run([a.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            sdk[target]={'actual_source_typecheck':'passed','fixtures':len(CASES)}
        out={'base':'98f8ac7','brigadier_sha256':hashlib.sha256(a.brigadier.read_bytes()).hexdigest(),'real_brigadier_queries':java_total,'matched_native_runtime_checks_per_target':sum(counts),'original_supported_valid_runtime_checks':old_count,'targets':sdk,'fixtures':results,'guards':guards,
             'scope':'The actual official Brigadier JAR registers, parses and runs Java callbacks; only Fabric command-source and text are recording doubles. Native emitted Rust receives the exact recorded typed invocation and independently matches the selected handler/feedback; invalid input and injected wrong-type/extra-arg invocations remain inert. Actual SDK source typechecks, not game dispatcher execution or package admission. Original executable code tested only on source-supported valid paths; no quote/typed-greedy/range parity claimed for original.'}
        print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
