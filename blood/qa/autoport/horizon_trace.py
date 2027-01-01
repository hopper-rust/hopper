#!/usr/bin/env python3
"""Compare exact native converter output to live JVM trace using real Horizon SDK.

This compiles emitted Rust body bytes in actual Hooks impls and invokes them through
the real ClientHost/ClientTickPostEvent traits with recording doubles. It does NOT
prove engine registration, package load, in-game behavior, or all client input
conflict contexts. The original Java was executed separately by create_fixtures.py.
"""
import argparse,hashlib,json,os,pathlib,subprocess
SOURCE='src/main/java/demo/Main.java'
WRAPPER=r'''
#![allow(unused_variables,dead_code,unused_imports)]
use mod_api::*;
use mod_api::prelude::*;
#[derive(Default)]
struct Probe { present: bool, queued: usize }
impl Host for Probe {}
mod_api::impl_host_areas!(Probe);
impl ClientHost for Probe {}
mod_api::impl_client_host_areas!(Probe, except(menus, network, client_input));
impl MenusClientHost for Probe {
    fn local_player(&self) -> Option<PlayerRef> {
        self.present.then(|| mod_api::__private::game::player_ref(EntityRef::new(WorldEpoch::new(1), 7), 42))
    }
}
impl NetworkClientHost for Probe {
    fn chat_line(&mut self, line: Text) -> Result<(),TextFormError> {
        println!("message:{}",line.plain());
        Ok(())
    }
}
impl ClientInputClientHost for Probe {
    fn consume_click(&mut self,mod_id:&str,id:&str)->bool {
        assert_eq!(mod_id,"autoport_fixture");
        assert_eq!(id,"open");
        if self.queued==0 {false} else { self.queued-=1;true }
    }
}
fn trace(hook:&dyn Hooks,key:bool){
    println!("tick:absent");
    let mut host=Probe::default();
    if key {host.queued+=2;}
    hook.client_tick_post(&mut host,&mut ClientTickPostEvent{});
    if key {println!("queued:{}",host.queued);}
    host.present=true;
    println!("tick:present");
    hook.client_tick_post(&mut host,&mut ClientTickPostEvent{});
    if key{println!("queued:{}",host.queued);}
    println!("tick:present-no-click");
    hook.client_tick_post(&mut host,&mut ClientTickPostEvent{});
    println!("tick:present-three-clicks");
    if key{host.queued+=3;}
    hook.client_tick_post(&mut host,&mut ClientTickPostEvent{});
    if key{println!("queued:{}",host.queued);}
}
'''
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',required=True,type=pathlib.Path);p.add_argument('--converter',required=True,type=pathlib.Path);p.add_argument('--sdk',required=True,type=pathlib.Path);p.add_argument('--cargo',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);(a.out/'src').mkdir()
    rust=WRAPPER;reports=[];expected={}
    for name in ('guard','key'):
        root=a.fixtures/name;source=(root/'src/demo/Main.java').read_text()
        blob=subprocess.check_output([a.converter],input=json.dumps([{'path':SOURCE,'text':source}]),text=True)
        report=json.loads(blob)
        assert report['warnings']==[] and report['kept']==0 and report['converted']==report['statements']
        assert not report['classes']['files'] and not report['classes']['left'] and not report['variables'] and not report['settings']
        assert set(report['hooks'])=={'client_tick_post'} and not report['sunrise']
        blocks=report['hooks']['client_tick_post']
        assert len(blocks)==1 and blocks[0]['file']==SOURCE
        lines=blocks[0]['lines'];assert all('TODO' not in line and 'unimplemented!' not in line for line in lines)
        if name=='key':
            assert report['key_ids']=={'key.autoport_fixture.open':'open'}
            assert report['key_defaults']=={'key.autoport_fixture.open':'key.keyboard.o'}
        elif report['keys']:raise AssertionError('unexpected key')
        (a.out/f'{name}-converter.json').write_text(blob)
        # Real SDK trait implementation with the unmodified converter lines.
        class_name=name.capitalize()
        rust+=f'\nstruct {class_name};\n#[mod_api::__subscriptions]\nimpl Hooks for {class_name} {{\n fn client_tick_post(&self,host:&mut dyn ClientHost,event:&mut ClientTickPostEvent){{\n const ID:&str="autoport_fixture";\n'+ '\n'.join(lines)+'\n }\n}\n'
        trace=json.loads((root/'manifest.json').read_text())['trace']
        expected[name]=trace[trace.index('tick:absent'):]
        reports.append({'name':name,'converted':report['converted'],'statement_count':report['statements'],'converter_sha256':hashlib.sha256(blob.encode()).hexdigest(),'body_sha256':hashlib.sha256('\n'.join(lines).encode()).hexdigest()})
    rust+='\nfn main(){ match std::env::args().nth(1).as_deref(){Some("guard")=>trace(&Guard,false),Some("key")=>trace(&Key,true),_=>panic!("fixture argument")}}\n'
    (a.out/'src/main.rs').write_text(rust)
    (a.out/'Cargo.toml').write_text('[package]\nname="hopper-autoport-trace"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path='+json.dumps(str(a.sdk.resolve()))+'}\n[workspace]\n')
    rows=[]
    for report in reports:
        name=report['name']
        proc=subprocess.run([str(a.cargo.resolve()),'run','--offline','--quiet','--',name],cwd=a.out,capture_output=True,text=True,timeout=180)
        trace=proc.stdout.splitlines()
        rows.append({**report,'cargo_exit':proc.returncode,'java_trace':expected[name],'rust_trace':trace,'exact_trace':proc.returncode==0 and trace==expected[name],'stderr':proc.stderr[-6000:]})
    result={'synthetic':True,'in_game_tested':False,'actual_sdk':str(a.sdk),'sdk_manifest_sha256':hashlib.sha256((a.sdk/'Cargo.toml').read_bytes()).hexdigest(),'rust_source_sha256':hashlib.sha256(rust.encode()).hexdigest(),'rows':rows}
    (a.out/'trace-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    if not all(r['exact_trace'] for r in rows):raise SystemExit(1)
if __name__=='__main__':main()
