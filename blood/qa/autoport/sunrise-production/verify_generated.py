#!/usr/bin/env python3
"""Verify an emitted, strict-certificate Sunrise source archive with stock SDK tooling."""
import argparse,hashlib,json,os,pathlib,stat,subprocess,time,tomllib,zipfile
p=argparse.ArgumentParser(description=__doc__);p.add_argument('sdk_cache',type=pathlib.Path);p.add_argument('emitted_archive',type=pathlib.Path);p.add_argument('expected_sha256');p.add_argument('new_proof_dir',type=pathlib.Path);a=p.parse_args()
PIN='814d486a73389a36d02a4e5b1e04e43edd13a439'; cache=a.sdk_cache.resolve(); archive=a.emitted_archive.resolve(); dest=a.new_proof_dir.resolve(); project=dest/'project'; evidence=dest/'evidence'
assert not dest.exists(), 'new proof directory required'; assert archive.suffix=='.smod'; assert archive.stat().st_size<16*1024*1024; assert hashlib.sha256(archive.read_bytes()).hexdigest()==a.expected_sha256
expected={'sunrise-mod.toml','Cargo.toml','src/lib.rs','LICENSE','NOTICE-Source-MIT.txt','NOTICE-Hopper.txt','NOTICE-Port.txt','NOTICE-AUTOPORT.json','README.md'}
with zipfile.ZipFile(archive) as z:
    assert set(z.namelist())==expected and len(z.namelist())==len(expected), 'not the strict certificate package shape'
    assert all(0<e.file_size<1024*1024 and not e.is_dir() and not stat.S_ISLNK(e.external_attr>>16) for e in z.infolist()); assert z.testzip() is None
    files={name:z.read(name) for name in expected}
manifest=tomllib.loads(files['sunrise-mod.toml'].decode()); certificate=json.loads(files['NOTICE-AUTOPORT.json']);
assert manifest['native']['sunrise']==PIN and manifest['native']['game']=='26.3'; assert certificate['target']=='sunrise' and certificate['sdk']==PIN and certificate['certification']=='strict_fabric_guarded_literal_chat_v1' and certificate['complete'] and certificate['source_bytecode_verified'] and certificate['sdk_compilation_verified'] is False and not certificate['missing']
assert certificate['converter_statements']==certificate['converter_converted'] and certificate['converter_kept']==0
cargo=tomllib.loads(files['Cargo.toml'].decode()); assert cargo['package']['build'] is False and cargo['dependencies']=={'sunrise-mod-api':{'path':'.sunrise/sdk/api/crates/sunrise-mod-api'}}
# Only execute the known generated strict subset, not any arbitrary externally asserted certificate.
text=files['src/lib.rs'].decode(); starts='// Automatically emitted from fully certified Java client-tick source via the local Blood converter.\nuse mod_api::{ClientHost, ClientTickPostEvent, Hooks, Text};\n\n#[derive(Default)]\nstruct AutoportMod;\n\n#[mod_api::sunrise_mod]\nimpl Hooks for AutoportMod {\n    fn client_tick_post(&self, host: &mut dyn ClientHost, _event: &mut ClientTickPostEvent) {\n        if host.local_player().is_none() {\n            return;\n        }\n'; assert text.startswith(starts) and text.endswith('    }\n}\n')
# The stock tool compiles this source. Refuse executable/escape constructs outside simple literal chat.
lines=text[len(starts):-len('    }\n}\n')].splitlines(); assert len(lines)>=1
import re
for line in lines: assert re.fullmatch(r'        let _ = host\.chat_line\(Text::literal\("[A-Za-z0-9 .,!?_-]+"\)\);',line),line
project.mkdir(parents=True);evidence.mkdir()
for name,data in files.items():
    f=project/name; f.parent.mkdir(exist_ok=True,parents=True); f.write_bytes(data)
env=os.environ.copy(); env.update(PATH=str(cache/'cargo-home/bin')+':'+str(cache/'tool')+':'+env.get('PATH',''), RUSTUP_HOME=str(cache/'rustup'),CARGO_HOME=str(cache/'cargo-home'),XDG_CACHE_HOME=str(cache/'cache'),SUNRISE_SDK_BASE=str(cache/'sdks'),CARGO_BUILD_JOBS='1')
assert subprocess.check_output(['rustc','+1.99.1','--version'],env=env,text=True).startswith('rustc 1.99.1 ')
assert subprocess.check_output(['cargo','sunrise-mod','--version'],env=env,text=True).strip()==f'cargo-sunrise-mod commit {PIN} native-contract 2'
steps={}
def run(name, args):
    start=time.monotonic(); cp=subprocess.run(args,cwd=project,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True); elapsed=time.monotonic()-start; (evidence/(name+'.log')).write_text(cp.stdout.replace(str(cache),'<SDK_CACHE>').replace(str(dest),'<PROOF_DIR>')); print(cp.stdout); assert cp.returncode==0, (name,cp.returncode); steps[name]={'exit':cp.returncode,'wall_seconds':round(elapsed,3)}
run('check',['cargo','sunrise-mod','check','--uses']);run('build',['cargo','sunrise-mod','build','--timings']);mod_id=manifest['id']; assert re.fullmatch(r'[a-z0-9_]+',mod_id)
pack=project/'target'/'sunrise-mod'/(mod_id+'.smod');run('fit',['cargo','sunrise-mod','check',str(pack),'--build',PIN])
with zipfile.ZipFile(pack) as z:
    assert z.testzip() is None and len(z.namelist())==len(set(z.namelist())); assert set(z.namelist())==expected|{'uses.json'}; assert all(z.read(n)==d for n,d in files.items()); uses=json.loads(z.read('uses.json')); assert uses['schema']==3 and uses['made_for']==PIN; ids={e['id'] for e in uses['entries']}; assert {'hook:client_tick_post','macro:sunrise_mod','method:prelude::MenusClientHost::local_player','method:prelude::NetworkClientHost::chat_line','handle:text::Text::literal'}<=ids
    proof={'sdk':PIN,'rust':'1.99.1','original_emitted_sha256':a.expected_sha256,'stock_smod_sha256':hashlib.sha256(pack.read_bytes()).hexdigest(),'stock_smod_size':pack.stat().st_size,'stock_smod_crc_valid':True,'stock_steps':steps,'input_entries':sorted(expected),'stock_entries':sorted(z.namelist()),'common_entries_byte_identical':True,'added_entries':['uses.json'],'removed_entries':[],'uses_schema':3,'api_items':len(ids),'native_compilation_verified':True,'in_game_verified':False,'signed_registry_release':False,'original_embedded_certificate_unchanged':True}
(evidence/'production-proof.json').write_text(json.dumps(proof,indent=2)+'\n'); print(json.dumps(proof,indent=2))
