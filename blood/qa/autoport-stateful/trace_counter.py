#!/usr/bin/env python3
"""Trace exact generated static-counter lib.rs through the official signed SDK.

Private recording test harness includes the entire generated source unchanged,
exercises the actual macro factory, real SDK registration and real dispatcher,
and observes same-module static TICKS. It explicitly injects overflow state,
and toggles two test-only dispatcher entries (only one enabled at a time) to
model repeated initialization/factory lifetime. No game or concurrency claim.
"""
import argparse,hashlib,json,pathlib,subprocess,sys,tomllib,zipfile
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'autoport-wave2'))
from signed_archive_trace import compile_run
HARNESS=r'''
mod qa {
use mod_api::*;
use mod_api::prelude::*;
use std::sync::atomic::Ordering;
#[derive(Default)] struct Probe {present:bool}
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
        println!("message:{}",value);Ok(())
    }
}
fn state(){println!("counter:{}",super::TICKS.load(Ordering::Relaxed));}
fn tick(host:&mut Probe,label:&str,present:bool){
    println!("tick:{}",label);
    host.present=present;
    mod_api::dispatch_client_tick_post(host);
    state();
}
pub fn run(){
    let first=super::hooks();let second=super::hooks();
    for hook in [&first,&second]{
        let mut subscribed=hook.subscribed().iter().flatten();
        assert!(matches!(subscribed.next(),Some(HookId::ClientTickPost)));assert!(subscribed.next().is_none());
    }
    // Deliberately two test-only dispatcher objects in one module, never
    // simultaneously enabled. The certified real mod registers once.
    let mods:Mods=vec![ModEntry::new("autoport_fixture",first),ModEntry::new("fixture-second",second)].into();
    mod_api::__private::install(mods.clone());
    let schema=mod_api::__private::RuleSchema{category:&|_|false,position:&|_|None,rule_count:0};
    mod_api::__private::install_parts(&mods,&schema,|_|false).unwrap();
    assert!(mod_api::__private::key_mappings().is_empty());
    assert!(mod_api::__private::set_mod_enabled("fixture-second",false));
    HORIZON_PHASE
    println!("registrations:1");
    println!("initial");state();
    let mut host=Probe::default();
    tick(&mut host,"absent-start",false);
    tick(&mut host,"present-1",true);
    tick(&mut host,"absent-between",false);
    tick(&mut host,"present-2",true);
    tick(&mut host,"present-3",true);
    tick(&mut host,"present-cycle2-1",true);
    tick(&mut host,"present-cycle2-2",true);
    tick(&mut host,"absent-cycle2",false);
    tick(&mut host,"present-cycle2-3",true);
    tick(&mut host,"before-second-factory",true);
    println!("factory:second");
    // Exercise actual late macro factory construction; it must not reset the
    // static. Then enable the already registered second test-only dispatcher.
    let before=super::TICKS.load(Ordering::Relaxed);
    let late=super::hooks();assert_eq!(before,super::TICKS.load(Ordering::Relaxed));drop(late);
    assert!(mod_api::__private::set_mod_enabled("autoport_fixture",false));
    assert!(mod_api::__private::set_mod_enabled("fixture-second",true));
    println!("registrations:1");state();
    tick(&mut host,"second-present-1",true);
    tick(&mut host,"second-present-2",true);
    tick(&mut host,"second-present-3",true);
    // Explicitly injected out-of-domain overflow; ordinary positive threshold
    // resets before overflow, and no production source exposes this mutation.
    println!("instrumentation:set-max");super::TICKS.store(i32::MAX,Ordering::Relaxed);state();
    tick(&mut host,"instrumented-absent",false);
    tick(&mut host,"instrumented-wrap",true);
    INSTRUMENTED_THRESHOLD
    println!("instrumentation:reset-zero");super::TICKS.store(0,Ordering::Relaxed);state();
    tick(&mut host,"after-instrumentation",true);
    PANIC_CHECK
}
}
fn main(){qa::run();}
'''
def sha(data):return hashlib.sha256(data).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',type=pathlib.Path,required=True);p.add_argument('--archives',type=pathlib.Path,required=True);p.add_argument('--rustc',type=pathlib.Path,required=True);p.add_argument('--horizon-slice',type=pathlib.Path,required=True);p.add_argument('--sunrise-slice',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--cases',nargs='+',default=['counter','counter-one','counter-multi']);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    for name in a.cases:
        for target,game,ext,slice in [('horizon','26.4.1','hmod',a.horizon_slice),('sunrise','26.3','smod',a.sunrise_slice)]:
            case=a.out/f'{name}-{target}';case.mkdir()
            package=a.archives/f'{name}-{target}.{ext}'
            m=json.loads((a.fixtures/name/game/'manifest.json').read_text());trace=m['trace']
            with zipfile.ZipFile(package) as z:
                original=z.read('src/lib.rs');manifest=tomllib.loads(z.read(f'{target}-mod.toml').decode())
                assert manifest['native']['game']==game and manifest['id']=='autoport_fixture' and manifest['license']=='MIT'
                assert z.read('LICENSE')==z.read('NOTICE-Source-MIT.txt')
                cert=json.loads(z.read('NOTICE-AUTOPORT.json'));assert cert['complete'] and cert['source_bytecode_verified']
                license=sha(z.read('LICENSE'))
            (case/'generated.rs').write_bytes(original)
            boundary=f'println!("instrumentation:threshold-minus-one");super::TICKS.store({m['threshold']-1},Ordering::Relaxed);state();tick(&mut host,"instrumented-threshold",true);' if m['threshold']>3 else ''
            harness=HARNESS.replace('INSTRUMENTED_THRESHOLD',boundary).replace('HORIZON_PHASE','let _phase=mod_api::__private::PhaseOwner::scope(mod_api::__private::ModPhase::World);' if target=='horizon' else '').replace('PANIC_CHECK','assert!(mod_api::__private::take_hook_panics().is_empty());' if target=='sunrise' else '')
            (case/'main.rs').write_text('include!("generated.rs");\n'+harness)
            result=compile_run(a.rustc,slice,case)
            rows.append({'name':name,'threshold':m['threshold'],'sends_per_threshold':m['sends_per_threshold'],'target':target,'archive_sha256':sha(package.read_bytes()),'exact_lib_sha256':sha(original),'license_sha256':license,'sdk_pin':manifest['native'][target],'signed_mod_api_sha256':sha((slice/'runtime/deps/libmod_api.so').read_bytes()),'original_java_trace':trace,**result,'exact_trace':result['compile_exit']==0 and result['runtime_exit']==0 and result['rust_trace']==trace})
    report={'synthetic_java':True,'actual_official_signed_sdk':True,'real_registrar_dispatch_and_factory':True,'actual_generated_lib_rs_unchanged':True,'explicit_test_only_overflow_injection':True,'two_test_only_hook_objects_one_enabled_at_a_time':True,'in_game_tested':False,'rustc':subprocess.check_output([a.rustc,'--version'],text=True).strip(),'rows':rows}
    (a.out/'results.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
    if not all(r['exact_trace'] for r in rows):raise SystemExit(1)
if __name__=='__main__':main()
