#!/usr/bin/env python3
"""Execute the exact admitted guard hook and verified Sunrise-specific key adaptation.

Use the signed SDK's actual prebuilt native API/runtime obtained by the official
cargo-sunrise-mod tooling, not a replacement API. The original pinned Hopper
generate.rs::sunrise_keys key adaptation is replayed explicitly. Key proof is
NOT evidence that the existing Blood converter alone emits a complete Sunrise
mod; its Horizon host.consume_click call requires this target-specific adaptation.
"""
import argparse,hashlib,json,os,pathlib,re,subprocess
SOURCE='src/main/java/demo/Main.java'
PREFIX=r'''
#![allow(unused_variables,unused_imports,dead_code)]
use mod_api::*;
use mod_api::prelude::*;
use mod_vocab::__private::game::ClientBackendMutRefOf;
#[derive(Default)] struct Probe { present:bool, queued:usize }
impl Host for Probe {}
mod_api::impl_host_areas!(Probe);
impl ClientHost for Probe {
    fn client_backend_mut(&mut self)->Option<ClientBackendMutRef<'_>> {Some(ClientBackendMutRef::of(self))}
}
mod_api::impl_client_host_areas!(Probe, except(menus,network,client_input));
impl MenusClientHost for Probe {
    fn local_player(&self)->Option<PlayerRef>{
        self.present.then(||mod_api::__private::game::player_ref(EntityRef::new(WorldEpoch::new(1),7),42))
    }
}
impl NetworkClientHost for Probe {
    fn chat_line(&mut self,line:Text)->Result<(),TextFormError>{
        let mod_api::text::TextContent::Literal(value)=&line.content else {panic!("nonliteral text")};
        println!("message:{}",value);Ok(())
    }
}
impl ClientInputClientHost for Probe {
    fn mod_key_mapping(&self,owner:&str,id:&str)->Result<ModKeyMappingRef,ModKeyRefusal>{
        assert_eq!((owner,id),("autoport_fixture","open"));
        Ok(mod_api::__private::mod_key_mapping_ref(std::num::NonZeroU64::new(1).unwrap(),0))
    }
}
impl ClientBackendMut for Probe {}
mod_api::impl_client_backend_mut_areas!(Probe, except(client_input));
impl ClientInputClientBackendMut for Probe {
    fn mod_key_mapping_consume_click(&mut self,mapping:ModKeyMappingRef)->Result<bool,ModKeyRefusal>{
        assert_eq!(mod_api::__private::mod_key_mapping_parts(mapping),(std::num::NonZeroU64::new(1).unwrap(),0));
        Ok(if self.queued==0 {false} else {self.queued-=1;true})
    }
}
fn trace(hook:Box<dyn Hooks>,key:bool){
    mod_api::__private::install(vec![ModEntry::new("autoport_fixture",hook)].into());
    println!("tick:absent");
    let mut host=Probe::default();
    if key{host.queued+=2;}
    mod_api::dispatch_client_tick_post(&mut host);
    if key{println!("queued:{}",host.queued);}
    host.present=true;
    println!("tick:present");
    mod_api::dispatch_client_tick_post(&mut host);
    if key{println!("queued:{}",host.queued);}
    println!("tick:present-no-click");
    mod_api::dispatch_client_tick_post(&mut host);
    println!("tick:present-three-clicks");
    if key{host.queued+=3;}
    mod_api::dispatch_client_tick_post(&mut host);
    if key{println!("queued:{}",host.queued);}
    assert!(mod_api::__private::take_hook_panics().is_empty());
}
'''
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',required=True,type=pathlib.Path);p.add_argument('--converter',required=True,type=pathlib.Path);p.add_argument('--slice',required=True,type=pathlib.Path);p.add_argument('--rustc',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    rust=PREFIX;rows=[]
    for name in ('guard','key'):
        root=a.fixtures/name;source=(root/'src/demo/Main.java').read_text()
        raw=subprocess.check_output([a.converter],input=json.dumps([{'path':SOURCE,'text':source}]),text=True)
        r=json.loads(raw);assert r['kept']==0 and r['statements']==r['converted'] and not r['warnings'] and not r['classes']['files']
        blocks=r['sunrise'].get('client_tick_post',r['hooks']['client_tick_post']);assert len(blocks)==1
        lines=blocks[0]['lines'];body='\n'.join(lines)
        rewritten=body.replace('host.consume_click(ID, "open")','host.mod_key_mapping(ID, "open").and_then(|k| k.consume_click(host)).unwrap_or(false)')
        assert (rewritten!=body)==(name=='key')
        cls=name.capitalize()
        rust+=f'\nstruct {cls};\n#[mod_api::__subscriptions]\nimpl Hooks for {cls} {{\n fn client_tick_post(&self,host:&mut dyn ClientHost,event:&mut ClientTickPostEvent){{\n const ID:&str="autoport_fixture";\n'+rewritten+'\n }\n}\n'
        trace=json.loads((root/'manifest.json').read_text())['trace']
        rows.append({'name':name,'java_trace':trace[trace.index('tick:absent'):],'base_converter_body':body,'sunrise_body':rewritten,'target_adaptation_applied':rewritten!=body})
    rust+='\nfn main(){match std::env::args().nth(1).as_deref(){Some("guard")=>trace(Box::new(Guard),false),Some("key")=>trace(Box::new(Key),true),_=>panic!("fixture argument")}}\n'
    src=a.out/'main.rs';src.write_text(rust);exe=a.out/'trace'
    libs=[a.slice/'api/deps',a.slice/'api/host',a.slice/'runtime/deps']
    cmd=[str(a.rustc),'--edition','2024','-C','prefer-dynamic','-C','opt-level=2']
    for x in libs:cmd+=['-L',f'dependency={x}']
    for name in ('mod_api','mod_vocab'):cmd+=['--extern',f'{name}={libs[2]}/lib{name}.so']
    cmd+=[str(src),'-o',str(exe)]
    comp=subprocess.run(cmd,capture_output=True,text=True,timeout=180)
    result={'synthetic':True,'in_game_tested':False,'sdk_signed_slice':str(a.slice),'rustc':subprocess.check_output([a.rustc,'--version'],text=True).strip(),'compile_exit':comp.returncode,'compile_stderr':comp.stderr[-12000:],'rows':rows}
    if comp.returncode==0:
        sysroot=pathlib.Path(subprocess.check_output([a.rustc,'--print','sysroot'],text=True).strip())
        env=dict(os.environ,LD_LIBRARY_PATH=':'.join(map(str,[*libs,sysroot/'lib/rustlib/x86_64-unknown-linux-gnu/lib'])))
        for row in rows:
            p=subprocess.run([exe,row['name']],env=env,text=True,capture_output=True,timeout=20)
            row.update(rust_trace=p.stdout.splitlines(),runtime_exit=p.returncode,runtime_stderr=p.stderr[-6000:],exact_trace=p.returncode==0 and p.stdout.splitlines()==row['java_trace'])
    (a.out/'trace-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
    if comp.returncode or not all(r.get('exact_trace') for r in rows):raise SystemExit(1)
if __name__=='__main__':main()
