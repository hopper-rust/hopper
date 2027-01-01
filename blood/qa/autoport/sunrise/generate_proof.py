#!/usr/bin/env python3
"""Run the actual Blood converter and scaffold exactly one verified Sunrise tick hook."""
import argparse,json,pathlib,subprocess
p=argparse.ArgumentParser(description=__doc__); p.add_argument('converter',type=pathlib.Path);p.add_argument('project',type=pathlib.Path); p.add_argument('evidence_dir',type=pathlib.Path)
a=p.parse_args(); a.evidence_dir.mkdir(parents=True,exist_ok=True)
source=pathlib.Path(__file__).resolve().parent.joinpath('fixtures/Hello.java').read_text()
wire=[{'path':'src/main/java/example/Hello.java','text':source}]
converted=json.loads(subprocess.check_output([str(a.converter.resolve())],input=json.dumps(wire).encode()))
assert set(converted['hooks'])=={'client_tick_post'} and converted['statements']==converted['converted']==3 and converted['kept']==0
assert not any(converted[k] for k in ('warnings','variables','sunrise','keys','settings','resource_fragments')) and not converted['classes']['files']
assert len(converted['hooks']['client_tick_post'])==1
lines=converted['hooks']['client_tick_post'][0]['lines']
assert lines==['if host.local_player().is_none() {','    return;','}','let _ = host.chat_line(Text::literal("Hello from Java"));']
# This is proof glue, not Hopper's general source emitter. The production emitter has its own admission policy.
code='''//! Generated native hook body from the Blood converter output.
use mod_api::{self, ClientHost, ClientTickPostEvent, Hooks, Text};
#[derive(Default)]
struct Mod;
#[mod_api::sunrise_mod]
impl Hooks for Mod {
    fn client_tick_post(&self, host: &mut dyn ClientHost, _event: &mut ClientTickPostEvent) {
'''+''.join('        '+line+'\n' for line in lines)+'''    }
}
'''
a.project.joinpath('src/lib.rs').write_text(code); manifest=a.project/'sunrise-mod.toml'; m=manifest.read_text(); assert 'side = "both"' in m and 'authors = []' in m
manifest.write_text(m.replace('side = "both"','side = "client"').replace('authors = []','authors = []\nlicense = "MIT"'))
a.evidence_dir.joinpath('blood-converter.json').write_text(json.dumps(converted,indent=2)+'\n'); a.evidence_dir.joinpath('generated-lib.rs').write_text(code)
