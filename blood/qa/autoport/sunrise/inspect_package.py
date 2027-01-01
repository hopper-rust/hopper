#!/usr/bin/env python3
"""Inspect stock-produced, unsigned Sunrise native source archive, not a registry attestation."""
import argparse,hashlib,json,pathlib,tomllib,zipfile
p=argparse.ArgumentParser(description=__doc__);p.add_argument('project',type=pathlib.Path);p.add_argument('package',type=pathlib.Path);p.add_argument('output',type=pathlib.Path); a=p.parse_args()
PIN='814d486a73389a36d02a4e5b1e04e43edd13a439'
assert a.package.suffix=='.smod'
with zipfile.ZipFile(a.package) as z:
    assert z.testzip() is None
    names=z.namelist(); assert len(names)==len(set(names)); assert {'sunrise-mod.toml','Cargo.toml','src/lib.rs','uses.json'}<=set(names)
    for n in names:
        path=pathlib.PurePosixPath(n); assert not path.is_absolute() and '..' not in path.parts
        assert not ({'.sunrise','.horizon','target'} & set(path.parts)) and path.suffix.lower() not in {'.blood','.so','.dll','.dylib','.a','.rlib','.o','.exe'} and path.name!='build.rs'
    manifest=tomllib.loads(z.read('sunrise-mod.toml').decode()); assert manifest['side']=='client' and manifest['native']=={'game':'26.3','sunrise':PIN,'mixins':'e59da9094f0c2fdda6c627fe9eff22dec6a906f0'} and manifest['api']=='0.2'; assert manifest['license']=='MIT'
    cargo=tomllib.loads(z.read('Cargo.toml').decode()); assert cargo['dependencies']['sunrise-mod-api']['path']=='.sunrise/sdk/api/crates/sunrise-mod-api'
    uses=json.loads(z.read('uses.json')); assert uses['schema']==3 and uses['made_for']==PIN
    ids={e['id'] for e in uses['entries']}; required={'hook:client_tick_post','macro:sunrise_mod','method:prelude::MenusClientHost::local_player','method:prelude::NetworkClientHost::chat_line','handle:text::Text::literal'}; assert required<=ids
    assert z.read('src/lib.rs')==a.project.joinpath('src/lib.rs').read_bytes()
    proof={'sdk_commit':PIN,'rust_version':'1.99.1','package_format_from_sdk':6,'native_contract_from_tool':2,'file':a.package.name,'size':a.package.stat().st_size,'sha256':hashlib.sha256(a.package.read_bytes()).hexdigest(),'entries':[{ 'name':e.filename,'size':e.file_size,'sha256':hashlib.sha256(z.read(e.filename)).hexdigest()} for e in z.infolist()],'crc_valid':True,'exact_source_bytes':True,'source_only':True,'manifest':manifest,'uses_schema':uses['schema'],'api_items':len(ids),'required_api_items':sorted(required),'signed_registry_release':False,'in_game_verified':False}
a.output.write_text(json.dumps(proof,indent=2)+'\n'); print(json.dumps(proof,indent=2))
