#!/usr/bin/env python3
"""Run exact generated source archive bytes using real SDK macro factory/dispatcher.

Original Java fixture is compiled and recorded independently. The entire lib.rs
from each generated .hmod/.smod is included unchanged; no reconstructed handler
or edited Rust body. The native SDK dispatcher executes its generated hook factory.
Recording Host doubles model only admitted guard/chat effects; not gameplay.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tomllib,zipfile
HARNESS=r'''
#[allow(unused_imports)]
mod qa {
use mod_api::*;
use mod_api::prelude::*;
#[derive(Default)]
struct Probe { present:bool }
impl Host for Probe {}
mod_api::impl_host_areas!(Probe);
impl ClientHost for Probe {}
mod_api::impl_client_host_areas!(Probe, except(menus,network));
impl MenusClientHost for Probe {
    fn local_player(&self)->Option<PlayerRef> {
        self.present.then(||mod_api::__private::game::player_ref(EntityRef::new(WorldEpoch::new(1),7),42))
    }
}
impl NetworkClientHost for Probe {
    fn chat_line(&mut self,line:Text)->Result<(),TextFormError>{
        let mod_api::text::TextContent::Literal(value)=&line.content else {panic!("nonliteral text")};
        println!("message:{}",value);Ok(())
    }
}
pub fn run() {
    let hooks=super::hooks();
    assert!(matches!(hooks.subscribed(),[Some(HookId::ClientTickPost)]));
    println!("registrations:1");
    println!("keys:0");
    mod_api::__private::install(vec![ModEntry::new("autoport_fixture",hooks)].into());
    // HORIZON_PHASE
    let mut host=Probe::default();
    println!("tick:absent");
    mod_api::dispatch_client_tick_post(&mut host);
    host.present=true;
    println!("tick:present");
    mod_api::dispatch_client_tick_post(&mut host);
    println!("tick:present-no-click");
    mod_api::dispatch_client_tick_post(&mut host);
    println!("tick:present-three-clicks");
    mod_api::dispatch_client_tick_post(&mut host);
    assert!(mod_api::__private::take_hook_panics().is_empty());
}
}
fn main(){qa::run();}
'''
def h(x):return hashlib.sha256(x).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--jvm-manifest',type=pathlib.Path,required=True);p.add_argument('--hmod',type=pathlib.Path,required=True);p.add_argument('--smod',type=pathlib.Path,required=True);p.add_argument('--horizon-sdk',type=pathlib.Path,required=True);p.add_argument('--cargo',type=pathlib.Path,required=True);p.add_argument('--sunrise-slice',type=pathlib.Path,required=True);p.add_argument('--sunrise-rustc',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--only',choices=['horizon','sunrise']);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    trace=json.loads(a.jvm_manifest.read_text())['trace']
    for target,package in [('horizon',a.hmod),('sunrise',a.smod)]:
        if a.only and a.only!=target:continue
        root=a.out/target;root.mkdir();src=root/'src';src.mkdir()
        with zipfile.ZipFile(package) as z:
            original=z.read('src/lib.rs');manifest=tomllib.loads(z.read(f'{target}-mod.toml').decode())
            assert manifest['id']=='autoport_fixture' and manifest['license']=='MIT'
            from create_fixtures import MIT
            assert z.read('LICENSE')==MIT.encode() and z.read('NOTICE-Source-MIT.txt')==MIT.encode()
            assert 'Autoport fixture' in original.decode() and 'TODO' not in original.decode()
            original_notice=h(z.read('LICENSE'))
        (src/'generated_lib.rs').write_bytes(original)
        rust='include!("generated_lib.rs");\n'+HARNESS.replace('// HORIZON_PHASE','let _phase=mod_api::__private::PhaseOwner::scope(mod_api::__private::ModPhase::World);' if target=='horizon' else '')
        (src/'main.rs').write_text(rust)
        if target=='horizon':
            (root/'Cargo.toml').write_text('[package]\nname="hopper-archive-trace"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path='+json.dumps(str(a.horizon_sdk.resolve()))+'}\n[workspace]\n')
            proc=subprocess.run([str(a.cargo.resolve()),'run','--offline','--quiet'],cwd=root,capture_output=True,text=True,timeout=180)
            comp_exit=proc.returncode;run_exit=proc.returncode;stdout=proc.stdout;stderr=proc.stderr
        else:
            libs=[a.sunrise_slice/'api/deps',a.sunrise_slice/'api/host',a.sunrise_slice/'runtime/deps'];exe=root/'trace'
            cmd=[str(a.sunrise_rustc),'--edition','2024','-C','prefer-dynamic','-C','opt-level=2']
            for lib in libs:cmd+=['-L',f'dependency={lib}']
            for name in ('mod_api','mod_vocab'):cmd+=['--extern',f'{name}={libs[2]}/lib{name}.so']
            cmd += [str(src/'main.rs'),'-o',str(exe)]
            c=subprocess.run(cmd,capture_output=True,text=True,timeout=180);comp_exit=c.returncode;run_exit=None;stdout='';stderr=c.stderr
            if comp_exit==0:
                sysroot=pathlib.Path(subprocess.check_output([a.sunrise_rustc,'--print','sysroot'],text=True).strip())
                env=dict(os.environ,LD_LIBRARY_PATH=':'.join(map(str,[*libs,sysroot/'lib/rustlib/x86_64-unknown-linux-gnu/lib'])))
                p=subprocess.run([exe],env=env,text=True,capture_output=True,timeout=20)
                run_exit=p.returncode;stdout=p.stdout;stderr+=p.stderr
        rows.append({'target':target,'archive_sha256':h(package.read_bytes()),'exact_src_lib_sha256':h(original),'license_sha256':original_notice,'sdk_pin':manifest['native'][target],
            'compile_exit':comp_exit,'runtime_exit':run_exit,'java_trace':trace,'rust_trace':stdout.splitlines(),'exact_trace':comp_exit==0 and run_exit==0 and stdout.splitlines()==trace,'stderr':stderr[-10000:]})
    result={'synthetic':True,'in_game_tested':False,'actual_generated_archive_source_included_unchanged':True,'actual_macro_factory_and_dispatch':True,'rows':rows}
    (a.out/'trace-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
    if not all(r['exact_trace'] for r in rows):raise SystemExit(1)
if __name__=='__main__':main()
