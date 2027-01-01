#!/usr/bin/env python3
"""Copy pinned original source to a private oracle and replace only example main."""
import argparse,pathlib,shutil
p=argparse.ArgumentParser();p.add_argument('--upstream',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
for name in ('core','library'):shutil.copytree(a.upstream/name,a.out/name)
for name in ('Cargo.toml','Cargo.lock'):shutil.copy2(a.upstream/name,a.out/name)
root=a.out/'Cargo.toml';s=root.read_text();assert 'members = ["core", "cli", "server", "web"]' in s;root.write_text(s.replace('members = ["core", "cli", "server", "web"]','members = ["core"]'))
original=(a.out/'core/examples/starters.rs').read_text();assert original.count('fn main() {')==1
prefix=original.rsplit('fn main() {',1)[0];driver=(pathlib.Path(__file__).parent/'oracle_main.rs.in').read_text();(a.out/'core/examples/starters_fixture_oracle.rs').write_text(prefix+driver)
