#!/usr/bin/env python3
"""Compare selected source order for reordered interoperable ZIPs to original Rust."""
import argparse
import hashlib
import io
import itertools
import json
import os
from pathlib import Path
import random
import re
import shutil
import struct
import subprocess
import tempfile
import tomllib
import zipfile


def original_function(source, name):
    start = source.index("fn " + name + "(")
    return source[start:source.index("\n}", start) + 2]


def make_reference(root, work, cargo):
    src = (root / 'core/src/modrinth.rs').read_text()
    java = original_function(src, 'java_files')
    folder = original_function(src, 'other_loader_folder')
    maximum = re.search(r'^const MAX_SOURCE:.*?;$', src, re.M).group(0)
    limits = root / 'core/src/limits.rs'
    manifest = tomllib.loads((root / 'Cargo.lock').read_text())
    zip_ver, = [p['version'] for p in manifest['package'] if p['name'] == 'zip']
    here = work / 'reference'
    here.mkdir(); (here / 'src').mkdir()
    shutil.copyfile(root / 'Cargo.lock', here / 'Cargo.lock')
    (here / 'Cargo.toml').write_text(
        '[package]\nname="source-order-oracle"\nversion="0.1.0"\nedition="2024"\n'
        '[dependencies]\nzip={version="=' + zip_ver + '",default-features=false,features=["deflate"]}\n')
    (here / 'src/main.rs').write_text(
        '#![allow(dead_code)]\nuse std::io::Read;\n#[path=' + json.dumps(str(limits), ensure_ascii=False) + '] mod limits;\n'
        'use limits::Limits;\nmod meta { #[derive(Copy,Clone)] pub enum Loader { Fabric, NeoForge } }\n'
        + folder + '\n' + maximum + '\n' + java + '''
fn main() {
    let args: Vec<_> = std::env::args().collect();
    let loader = if args[2]=="fabric" {meta::Loader::Fabric} else {meta::Loader::NeoForge};
    let result=java_files(std::fs::File::open(&args[1]).unwrap(),loader,200u64<<20).unwrap();
    for (path,text) in result {println!("{}\\t{}",path,text.len());}
}
''', encoding='utf-8')
    env = os.environ.copy()
    target = Path(env.get('CARGO_TARGET_DIR', here/'target')).absolute()
    env['CARGO_TARGET_DIR'] = str(target)
    subprocess.run([cargo, 'build', '--manifest-path', here/'Cargo.toml', '--quiet'], check=True, env=env)
    sha = hashlib.sha256((folder+'\n'+maximum+'\n'+java).encode()).hexdigest()
    return target/'debug/source-order-oracle', sha, zip_ver


def permute_directory(blob, permutation):
    eocd = len(blob)-22
    assert blob[eocd:eocd+4] == b'PK\x05\x06'
    at = start = struct.unpack_from('<I', blob, eocd+16)[0]
    records = []
    while at < eocd:
        assert blob[at:at+4] == b'PK\x01\x02'
        sizes = struct.unpack_from('<3H', blob, at+28)
        end = at+46+sum(sizes)
        records.append(blob[at:end]); at = end
    assert at == eocd and sorted(permutation) == list(range(len(records)))
    out = blob[:start]+b''.join(records[i] for i in permutation)+blob[eocd:]
    assert len(out)==len(blob)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--binary', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--cargo', default=os.environ.get('CARGO','cargo'))
    args = parser.parse_args()
    binary = args.binary.resolve()
    with tempfile.TemporaryDirectory(prefix='hopper-source-order-') as tmp:
        work=Path(tmp)
        oracle, oracle_digest, zip_ver=make_reference(args.repo.resolve(),work,args.cargo)
        # Synthetic, shareable source only. Forge, tests, invalid UTF-8, and unrelated
        # bytes are deliberate exclusions. Empty Java source is a valid edge case.
        members=[
            ('repo-main/common/C.java',b'class C {}'), ('repo-main/LICENSE',b'MIT test fixture'),
            ('repo-main/fabric/Z.java',b'class Z {}'), ('repo-main/tests/Test.java',b'not selected'),
            ('repo-main/common/B.java',b''), ('repo-main/neoforge/N.java',b'class N {}'),
            ('repo-main/common/U.java',b'bad \xff source'), ('repo-main/assets/blob.bin',b'asset'*30000),
            ('repo-main/forge/F.java',b'not selected'), ('repo-main/common/A.java',b'class A {}'),
        ]
        good=work/'source.zip'; outputs=0
        rng=random.Random(20270101)
        for flip_local, compression in itertools.product((False,True),(zipfile.ZIP_STORED,zipfile.ZIP_DEFLATED)):
            physical=list(reversed(members)) if flip_local else members
            wire=io.BytesIO()
            with zipfile.ZipFile(wire,'w',compression) as z:
                for name,content in physical: z.writestr(name,content)
            identity=list(range(len(members)))
            perms=[identity,identity[::-1]]+[rng.sample(identity,len(identity)) for _ in range(6)]
            for order in perms:
                good.write_bytes(permute_directory(wire.getvalue(),order))
                for loader in ('fabric','neoforge'):
                    answer=subprocess.check_output([oracle,good,loader],text=True)
                    want=[dict(path=parts[0],bytes=int(parts[1])) for row in answer.splitlines()
                          if (parts:=row.split('\t'))]
                    got=json.loads(subprocess.check_output([binary,'source-list',good,loader,'MIT','false']))
                    assert got==want,(loader,order,got,want)
                    outputs+=1
        print(f'{outputs} exact source-list results against original Rust java_files')
        result={'reference':'unchanged core/src/modrinth.rs java_files, other_loader_folder and MAX_SOURCE; unchanged core/src/limits.rs',
                'selected_upstream_source_sha256':oracle_digest,'rust_zip_version':zip_ver,
                'compared':'ordered paths and UTF-8 byte lengths, without sorting results',
                'cases':outputs,'exact':outputs,'loaders':['fabric','neoforge'],'wire_methods':['stored','deflated'],
                'physical_order_variations':2,'directory_permutations_per_configuration':8,
                'scope':'Complete synthetic seekable archives with valid local/central records. No network streaming, SDK or gameplay claim.'}
        args.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
