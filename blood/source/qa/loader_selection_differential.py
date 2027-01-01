#!/usr/bin/env python3
"""Compare actual native archive selection against the original Rust loader predicate.

Only synthetic licensed text is used. This proves the loader-folder policy, not
streaming ZIP parity, repository provenance, or full conversion.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

p = argparse.ArgumentParser()
p.add_argument('--repo', type=Path, required=True)
p.add_argument('--binary', type=Path, required=True)
p.add_argument('--rustc', required=True)
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
source = (a.repo / 'core/src/modrinth.rs').read_text()
start = source.index('fn other_loader_folder(')
end = source.index('\n}', start) + 2
predicate = source[start:end]
segments = [
    'forge', 'fabric', 'neoforge', 'quilt', 'common', 'main', 'java',
    'Forge', 'Fabric', 'NeoForge', 'Quilt', 'FORGE', 'FABRIC',
    'neoforge2', 'fabric-api', 'forge-old', 'quilted', 'forger',
    'forge.java', 'neo forge', 'fabric_1', 'fabric1', 'fabríc', 'мод',
    'ｆａｂｒｉｃ', '火', 'xforge', '_forge', '.forge', 'forge.',
    'forGe', 'forge-common', 'fabric.common', 'quilt-loader', 'sources',
    'platform', 'shared', 'src', 'testdata', 'testing', 'TEST', 'Tests',
]
with tempfile.TemporaryDirectory(prefix='hopper-source-loader-') as d:
    root = Path(d)
    rust = root / 'oracle.rs'
    exe = root / 'oracle'
    rust.write_text('mod meta {#[derive(Clone, Copy)] pub enum Loader{Fabric,NeoForge}}\n' + predicate + '''
fn main(){
    use meta::Loader;
    for segment in std::env::args().skip(1) {
        println!("{} {}",other_loader_folder(&segment,Loader::Fabric),other_loader_folder(&segment,Loader::NeoForge));
    }
}
''')
    subprocess.run([a.rustc, '--edition=2024', rust, '-o', exe], check=True)
    reference = subprocess.check_output([exe, *segments], text=True).splitlines()
    archive = root / 'source.zip'
    paths = []
    with zipfile.ZipFile(archive, 'w') as z:
        z.writestr('repo/LICENSE', 'MIT synthetic fixture')
        for i, segment in enumerate(segments):
            path = f'common/{segment}/C{i}.java'
            text = f'// synthetic fixture {i}\nclass C{i} {{}}'
            paths.append((path, len(text.encode())))
            z.writestr('repo/' + path, text, compress_type=zipfile.ZIP_STORED if i % 2 else zipfile.ZIP_DEFLATED)
        z.writestr('repo/src/test/T.java', 'test')
        z.writestr('repo/src/tests/T.java', 'tests')
        z.writestr('repo/src/B.java.backup', 'not Java')
    rows = []
    for col, loader in enumerate(('fabric', 'neoforge')):
        selected = json.loads(subprocess.check_output([a.binary.resolve(), 'source-list', archive, loader, 'MIT', 'false']))
        expected = [{'path': path, 'bytes': size} for i, (path, size) in enumerate(paths) if reference[i].split()[col] == 'false']
        assert selected == expected, (loader, selected, expected)
        selected_paths = {item['path'] for item in selected}
        for i, (path, _) in enumerate(paths):
            rows.append({'loader': loader, 'segment': segments[i], 'excluded': path not in selected_paths})
    # End-to-end license contradiction must fail before a source report is returned.
    closed = root / 'closed.zip'
    with zipfile.ZipFile(closed, 'w') as z:
        z.writestr('repo/Main.java', 'class Main {}')
        z.writestr('repo/LICENSE', 'All rights reserved. No copying.'.encode('utf-16'))
    denied = subprocess.run([a.binary.resolve(), 'source-list', closed, 'fabric', 'MIT', 'false'], capture_output=True, text=True)
    assert denied.returncode != 0 and not denied.stdout and 'all-rights-reserved' in denied.stderr, denied
result = {'original_predicate_sha256': hashlib.sha256(predicate.encode()).hexdigest(), 'exact_loader_decisions': len(rows),
          'rows': rows, 'utf16_contradictory_root_license_refused': True,
          'scope': 'Exact original pure loader-folder filter through actual native source archive CLI; stricter archive license validation is intentional; no claim of streaming ZIP parity.'}
a.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
print('Exact loader decisions:', len(rows), '; contradictory root license refused')
