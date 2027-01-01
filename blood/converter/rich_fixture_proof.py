#!/usr/bin/env python3
"""Actual rich original KEYS_JAVA differential and signed-SDK command fragment trace.

Original Java fixture is the pinned Hopper example, not an installable real mod.
No arbitrary Java/Rust from external inputs is executed: only the local immutable
original fixture's selected generated command fragments and the test harness.
"""
import argparse, hashlib, json, os, pathlib, subprocess
from event_library_export import export, names

def sha(b):return hashlib.sha256(b).hexdigest()
def compile_run(rustc,slice,root):
    libs=[slice/'api/deps',slice/'api/host',slice/'runtime/deps']
    exe=root/'trace';cmd=[str(rustc),'--edition','2024','-C','prefer-dynamic','-C','opt-level=1']
    for lib in libs:cmd+=['-L',f'dependency={lib}']
    for name in ('mod_api','mod_vocab'):cmd+=['--extern',f'{name}={libs[2]}/lib{name}.so']
    cmd += [str(root/'main.rs'),'-o',str(exe)]
    c=subprocess.run(cmd,capture_output=True,text=True,timeout=90)
    if c.returncode:return {'compile_exit':c.returncode,'runtime_exit':None,'stderr':c.stderr,'trace':[]}
    sysroot=pathlib.Path(subprocess.check_output([rustc,'--print','sysroot'],text=True).strip())
    env=dict(os.environ,LD_LIBRARY_PATH=':'.join(map(str,[*libs,sysroot/'lib/rustlib/x86_64-unknown-linux-gnu/lib'])))
    p=subprocess.run([exe],env=env,capture_output=True,text=True,timeout=30)
    return {'compile_exit':0,'runtime_exit':p.returncode,'stderr':c.stderr+p.stderr,'trace':p.stdout.splitlines()}
BASE=r'''
mod qa {
use mod_api::*;
use mod_api::prelude::*;
#[derive(Default)] struct Probe { present:bool, messages: Vec<String> }
impl Host for Probe {}
mod_api::impl_host_areas!(Probe);
impl ClientHost for Probe {}
mod_api::impl_client_host_areas!(Probe, except(menus,network));
impl MenusClientHost for Probe {
    fn local_player(&self)->Option<PlayerRef>{
        self.present.then(||mod_api::__private::game::player_ref(EntityRef::new(WorldEpoch::new(1),7),42))
    }
}
impl NetworkClientHost for Probe {
    fn chat_line(&mut self,line:Text)->Result<(),TextFormError>{
        let mod_api::text::TextContent::Literal(value)=&line.content else{panic!("nonliteral text")};
        self.messages.push(value.clone()); Ok(())
    }
}
#[derive(Default)] struct Demo;
'''
H_BODY=r'''
pub fn run() {
    let mods:Mods=vec![ModEntry::new("demo",hooks())].into();
    mod_api::__private::install(mods.clone());
    let schema=mod_api::__private::RuleSchema{category:&|_|false,position:&|_|None,rule_count:0};
    mod_api::__private::install_parts(&mods,&schema,|_|false).unwrap();
    let _phase=mod_api::__private::PhaseOwner::scope(mod_api::__private::ModPhase::World);
    let mut host=Probe::default();
    let mut registered=Vec::new();mod_api::dispatch_register_client_commands(&mut host,&mut registered);
    assert_eq!(registered.len(),1);assert_eq!(registered[0].usage,"demo <type:integer>");
    println!("registered:{}",registered[0].usage);
    for (present,input,expected) in [(false,"demo 3",None),(true,"demo 3",Some("Type 3")),(true,"demo -2147483648",Some("Type -2147483648")),(true,"demo 2147483647",Some("Type 2147483647")),(true,"demo 2147483648",None),(true,"demo +3",None),(true,"demo x",None),(true,"other 3",None)]{
        host.present=present;host.messages.clear();let mut ran=false;
        mod_api::dispatch_command(&mut host,input,&mut ran);
        assert_eq!(ran,expected.is_some()); assert_eq!(host.messages.first().map(String::as_str),expected);
        assert_eq!(host.messages.len(),usize::from(expected.is_some()));
        println!("{present}:{input}:{ran}:{}",host.messages.join("|"));
    }
}
}
fn main(){qa::run();}
'''
S_BODY=r'''
pub fn run() {
    let mods:Mods=vec![ModEntry::new("demo",hooks())].into();
    mod_api::__private::install(mods.clone());
    let schema=mod_api::__private::RuleSchema{category:&|_|false,position:&|_|None,rule_count:0};
    mod_api::__private::install_parts(&mods,&schema,|_|false).unwrap();
    let mut host=Probe::default();
    let mut registrations=Vec::new();mod_api::dispatch_register_client_commands(&mut host,&mut registrations);
    assert_eq!(registrations.len(),1);let registration=registrations.pop().unwrap();assert_eq!(registration.mod_id,"demo");
    let (desc,executor)=mod_api::__private::split_client_command_registration(registration.answer);
    assert_eq!(desc.usage,"demo <type:integer>"); println!("registered:{}",desc.usage);
    for (present,value,expected,label) in [
      (false,Some(CommandArgumentValue::Integer(3)),None,"3"),
      (true,Some(CommandArgumentValue::Integer(3)),Some("Type 3"),"3"),
      (true,Some(CommandArgumentValue::Integer(i32::MIN)),Some("Type -2147483648"),"MIN"),
      (true,Some(CommandArgumentValue::Integer(i32::MAX)),Some("Type 2147483647"),"MAX"),
      (true,Some(CommandArgumentValue::String("3".into())),None,"wrong-type"),
      (true,None,None,"absent-argument")]{
        host.present=present;host.messages.clear();
        let arguments=value.map(|value|vec![CommandArgument::new("type".into(),value)]).unwrap_or_default();
        let input=CommandInvocation::new(vec!["demo".into()],arguments,DimensionKey::OVERWORLD,[0.0;3],[0.0;2]);
        let ran=executor(&mut host,&input);
        assert_eq!(ran,expected.map(|_|1));assert_eq!(host.messages.first().map(String::as_str),expected);
        assert_eq!(host.messages.len(),usize::from(expected.is_some()));
        println!("{present}:{label}:{ran:?}:{}",host.messages.join("|"));
    }
    assert!(mod_api::__private::take_hook_panics().is_empty());
}
}
fn main(){qa::run();}
'''
def main():
    p=argparse.ArgumentParser()
    for name in ('blood','original','oracle','out','rustc','horizon-slice','sunrise-slice'):
        p.add_argument('--'+name,type=pathlib.Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    source=(a.oracle/'fixtures/converted.java').read_text()
    original=json.loads((a.oracle/'fixtures/converted.converted.json').read_text())
    maps=export(a.original/'library',names(a.original/'core/data/hooks.txt'))
    request={'files':[{'path':'src/client/java/demo/Main.java','text':source}],'event_hooks':maps}
    raw=json.dumps(request).encode()
    call=subprocess.run([str(a.blood.resolve())],input=raw,capture_output=True,check=True)
    converted=json.loads(call.stdout)
    assert converted['key_defaults']==original['key_defaults'] and converted['keys']==original['keys']
    assert converted['settings']==original['settings'] and converted['key_ids']==original['key_ids']
    for hook in ('client_chat_received','render_gui_pre','server_started','register_client_commands'):
        assert converted['hooks'][hook]==original['hooks'][hook],hook
    assert converted['hooks']['client_tick_post'][0]==original['hooks']['client_tick_post'][0]
    # The exact original guard is now present before unknown class/helper TODOs.
    assert converted['hooks']['client_tick_post'][2]['lines'][:3]==original['hooks']['client_tick_post'][2]['lines'][:3]
    results=[]
    for target,slice in [('horizon',a.horizon_slice),('sunrise',a.sunrise_slice)]:
        root=a.out/target;root.mkdir()
        reg=converted['hooks' if target=='horizon' else 'sunrise']['register_client_commands'][0]['lines']
        hook=converted['hooks']['command'][0]['lines'] if target=='horizon' else None
        code=BASE+f'#[mod_api::{target}_mod]\nimpl Hooks for Demo {{\nfn register_client_commands(&self,_host:&mut dyn ClientHost,event:&mut RegisterClientCommandsEvent<\'_>) {{\n'+'\n'.join(reg)+'\n}\n'
        if hook:code+='fn command(&self,host:&mut dyn ClientHost,event:&mut CommandEvent<\'_>)->Flow{\n'+'\n'.join(hook)+'\nFlow::Continue\n}\n'
        code+='}\n'+(H_BODY if target=='horizon' else S_BODY)
        (root/'main.rs').write_text(code)
        result=compile_run(a.rustc,slice,root)
        results.append({'target':target,'signed_mod_api_sha256':sha((slice/'runtime/deps/libmod_api.so').read_bytes()),'actual_hook_fragments_unchanged':True,**result})
    report={'source_sha256':sha(source.encode()),'library_event_rows':len(maps),'original_counts':{k:original[k] for k in ('converted','statements','kept')},'blood_counts':{k:converted[k] for k in ('converted','statements','kept')},'exact_original_blocks':['client_chat_received','render_gui_pre','server_started','register_client_commands (Horizon)','client_tick_post[0]'],'source_generation_incomplete':True,'sdk_trace_scope':'actual signed SDK dispatch with recording host, isolated actual generated command hooks; not Java game or gameplay','converted':converted,'original':original,'traces':results}
    (a.out/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('converted','original')},indent=2))
    if any(r['compile_exit']!=0 or r['runtime_exit']!=0 for r in results):raise SystemExit(1)
if __name__=='__main__':main()
