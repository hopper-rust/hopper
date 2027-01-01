#!/usr/bin/env python3
"""Run entire generated native Rust lib.rs, unchanged, in the real signed SDK.

Both target SDKs' own registrar and dispatch machinery are used. The actual
mod hook factory is emitted by #[horizon_mod]/#[sunrise_mod]. The host is a
recording double only for tick/player/key/chat observations. This is not gameplay.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tomllib,zipfile
PREFIX=r'''
mod qa {
use mod_api::*;
use mod_api::prelude::*;
#[derive(Default)] struct Probe {present:bool,queued:usize}
impl Host for Probe {}
mod_api::impl_host_areas!(Probe);
impl ClientHost for Probe {CLIENT_BACKEND}
mod_api::impl_client_host_areas!(Probe, except(menus,network,client_input));
impl MenusClientHost for Probe {
    fn local_player(&self)->Option<PlayerRef>{
        self.present.then(||mod_api::__private::game::player_ref(EntityRef::new(WorldEpoch::new(1),7),42))
    }
}
impl NetworkClientHost for Probe {
    fn chat_line(&mut self,line:Text)->Result<(),TextFormError>{
        let mod_api::text::TextContent::Literal(value)=&line.content else{panic!("nonliteral text")};
        println!("message:{}",value);Ok(())
    }
}
CLIENT_INPUT
pub fn run() {
    let hooks=super::hooks();
    let mut subscribed=hooks.subscribed().iter().flatten();
    assert!(matches!(subscribed.next(),Some(HookId::ClientTickPost)));assert!(subscribed.next().is_none());
    let mods:Mods=vec![ModEntry::new("autoport_fixture",hooks)].into();
    mod_api::__private::install(mods.clone());
    // The actual SDK's engine-side registration is exercised; the fixture defines
    // no gamerules or dimensions, so the official minimal schema is sufficient.
    let schema=mod_api::__private::RuleSchema{category:&|_|false,position:&|_|None,rule_count:0};
    mod_api::__private::install_parts(&mods,&schema,|_|false).unwrap();
    let keys=mod_api::__private::key_mappings();
    assert_eq!(keys.len(),KEY_COUNT);
    println!("registrations:1");
    println!("keys:{}",keys.len());
    if KEY_COUNT==1 {
        let (owner,key)=&keys[0];
        assert_eq!(*owner,"autoport_fixture");
        assert_eq!(key.id,"open");
        assert_eq!(key.label,"key.autoport_fixture.open");
        assert_eq!(key.category,"key.category.minecraft.misc");
        assert_eq!(key.key,"key.keyboard.o");
        assert_eq!(key.modifiers,ClientModifiers::default());
        assert!(matches!(key.context,KeyConflictContext::Universal));
        // Official Mojang InputConstants.KEY_O=18 in both pinned clients.
        println!("key:{}:18",key.label);
    }
    DROP_KEYS
    HORIZON_PHASE
    let mut host=Probe::default();
    println!("tick:absent");
    if KEY_COUNT==1{host.queued+=2;}
    mod_api::dispatch_client_tick_post(&mut host);
    if KEY_COUNT==1{println!("queued:{}",host.queued);}
    host.present=true;
    println!("tick:present");
    mod_api::dispatch_client_tick_post(&mut host);
    if KEY_COUNT==1{println!("queued:{}",host.queued);}
    println!("tick:present-no-click");
    mod_api::dispatch_client_tick_post(&mut host);
    println!("tick:present-three-clicks");
    if KEY_COUNT==1{host.queued+=3;}
    mod_api::dispatch_client_tick_post(&mut host);
    if KEY_COUNT==1{println!("queued:{}",host.queued);}
    PANIC_CHECK
}
}
fn main(){qa::run();}
'''
HORIZON_INPUT=r'''
impl ClientInputClientHost for Probe {
    fn consume_click(&mut self,owner:&str,id:&str)->bool{
        assert_eq!((owner,id),("autoport_fixture","open"));
        if self.queued==0{false}else{self.queued-=1;true}
    }
}
'''
SUNRISE_INPUT=r'''
use mod_vocab::__private::game::ClientBackendMutRefOf;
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
'''
def sha(x):return hashlib.sha256(x).hexdigest()
def compile_run(rustc,slice,root):
    libs=[slice/'api/deps',slice/'api/host',slice/'runtime/deps'];exe=root/'trace'
    cmd=[str(rustc),'--edition','2024','-C','prefer-dynamic','-C','opt-level=2']
    for lib in libs:cmd+=['-L',f'dependency={lib}']
    for name in ('mod_api','mod_vocab'):cmd+=['--extern',f'{name}={libs[2]}/lib{name}.so']
    cmd+=[str(root/'main.rs'),'-o',str(exe)]
    c=subprocess.run(cmd,capture_output=True,text=True,timeout=90)
    if c.returncode:return {'compile_exit':c.returncode,'runtime_exit':None,'stderr':c.stderr,'rust_trace':[]}
    sysroot=pathlib.Path(subprocess.check_output([rustc,'--print','sysroot'],text=True).strip())
    env=dict(os.environ,LD_LIBRARY_PATH=':'.join(map(str,[*libs,sysroot/'lib/rustlib/x86_64-unknown-linux-gnu/lib'])))
    p=subprocess.run([exe],env=env,capture_output=True,text=True,timeout=30)
    return {'compile_exit':0,'runtime_exit':p.returncode,'stderr':c.stderr+p.stderr,'rust_trace':p.stdout.splitlines()}
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',type=pathlib.Path,required=True);p.add_argument('--archives',type=pathlib.Path,required=True);p.add_argument('--rustc',type=pathlib.Path,required=True);p.add_argument('--horizon-slice',type=pathlib.Path,required=True);p.add_argument('--sunrise-slice',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--cases',nargs='+',default=['key','key-multi']);p.add_argument('--guard-manifest',type=pathlib.Path);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    for name in a.cases:
        for target,game,ext,slice in [('horizon','26.4.1','hmod',a.horizon_slice),('sunrise','26.3','smod',a.sunrise_slice)]:
            case=a.out/f'{name}-{target}';case.mkdir()
            package=a.archives/f'{name}-{target}.{ext}'
            m=json.loads((a.guard_manifest if name=='guard' else a.fixtures/name/game/'manifest.json').read_text())
            trace=m['trace'];keycount=1 if name.startswith('key') else 0
            with zipfile.ZipFile(package) as z:
                original=z.read('src/lib.rs');manifest=tomllib.loads(z.read(f'{target}-mod.toml').decode())
                assert manifest['native']['game']==game and manifest['id']=='autoport_fixture' and manifest['license']=='MIT'
                assert z.read('LICENSE')==z.read('NOTICE-Source-MIT.txt')
                license=sha(z.read('LICENSE'))
            (case/'generated.rs').write_bytes(original)
            harness=PREFIX.replace('KEY_COUNT',str(keycount)).replace('CLIENT_BACKEND',"fn client_backend_mut(&mut self)->Option<ClientBackendMutRef<'_>>{Some(ClientBackendMutRef::of(self))}" if target=='sunrise' else '').replace('CLIENT_INPUT',SUNRISE_INPUT if target=='sunrise' else HORIZON_INPUT).replace('HORIZON_PHASE','let _phase=mod_api::__private::PhaseOwner::scope(mod_api::__private::ModPhase::World);' if target=='horizon' else '').replace('DROP_KEYS','drop(keys);' if target=='horizon' else 'let _=keys;').replace('PANIC_CHECK','assert!(mod_api::__private::take_hook_panics().is_empty());' if target=='sunrise' else '')
            (case/'main.rs').write_text('include!("generated.rs");\n'+harness)
            result=compile_run(a.rustc,slice,case)
            rows.append({'name':name,'target':target,'archive_sha256':sha(package.read_bytes()),'exact_lib_sha256':sha(original),'license_sha256':license,'sdk_pin':manifest['native'][target], 'signed_mod_api_sha256':sha((slice/'runtime/deps/libmod_api.so').read_bytes()),'original_java_trace':trace,**result,'exact_trace':result['compile_exit']==0 and result['runtime_exit']==0 and result['rust_trace']==trace})
    report={'synthetic_java':True,'real_signed_sdk_registrar_and_dispatch':True,'actual_generated_lib_rs_unchanged':True,'in_game_tested':False,'rustc':subprocess.check_output([a.rustc,'--version'],text=True).strip(),'rows':rows}
    (a.out/'results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
    if not all(r['exact_trace'] for r in rows):raise SystemExit(1)
if __name__=='__main__':main()
