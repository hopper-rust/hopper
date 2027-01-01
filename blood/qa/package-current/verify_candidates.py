#!/usr/bin/env python3
"""Regenerate both official-target source candidates from authored synthetic Java.

This exercises freshly built Blood binaries, not Rust-Hopper or stock tooling.
Only the stock tool can add official package admission metadata; comparing an
emitted candidate to a historical package is regression evidence, not a new
stock SDK build. The capture is synthetic, not a real registry publication.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tomllib
import zipfile

ROOT = Path(__file__).resolve().parents[3]
PINS = {
    'horizon': ('26.4.1', '2026-12-31', 'b7fad5b4222906033b3a3621924169e9256b1eee', 'hmod'),
    'sunrise': ('26.3', '2026-12-02', '814d486a73389a36d02a4e5b1e04e43edd13a439', 'smod'),
}


def digest(path, algorithm='sha512'):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, algorithm).hexdigest()


def entries(path):
    with zipfile.ZipFile(path) as archive:
        assert archive.testzip() is None
        assert len(archive.infolist()) == len(set(archive.namelist()))
        assert all(not f.is_dir() and not stat.S_ISLNK(f.external_attr >> 16) for f in archive.infolist())
        return {n: archive.read(n) for n in archive.namelist()}


def run(args, work, name, env=None, expect=True):
    result = subprocess.run([str(a) for a in args], capture_output=True, text=True,
                            cwd=ROOT, env=env, timeout=180)
    (work / (name + '.stdout')).write_text(result.stdout)
    (work / (name + '.stderr')).write_text(result.stderr)
    assert (result.returncode == 0) == expect, (name, result.returncode, result.stderr)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--network', required=True, type=lambda s: Path(s).resolve())
    p.add_argument('--generator', required=True, type=lambda s: Path(s).resolve())
    p.add_argument('--cli', type=lambda s: Path(s).resolve(), help='Optional current native Blood CLI')
    p.add_argument('--java', default='/usr/bin/java')
    p.add_argument('--out', required=True, type=lambda s: Path(s).resolve())
    a = p.parse_args()
    a.out.mkdir(mode=0o700, parents=True, exist_ok=False)
    run([sys.executable, ROOT/'blood/qa/autoport/create_fixtures.py', '--out',
         a.out/'java', '--java', a.java], a.out, 'fixture')
    guard = a.out/'java/guard'
    fixture = json.loads((guard/'manifest.json').read_text())
    jar, source = guard/'original.jar', guard/'source.zip'
    jh, sh = digest(jar), digest(source)
    assert fixture['jar_sha512'] == jh and fixture['source_sha512'] == sh
    assert fixture['trace'] == ['registrations:1', 'keys:0', 'tick:absent',
        'tick:present', 'message:Autoport fixture', 'tick:present-no-click',
        'message:Autoport fixture', 'tick:present-three-clicks', 'message:Autoport fixture']
    sys.path.insert(0, str(ROOT/'blood/network/proof'))
    from trusted_local_export import capture
    source_files = entries(source)
    original_license = source_files['fixture-v1.0.0/LICENSE']
    cases = []
    env = os.environ.copy()
    env.update(PATH='/no-external-tools-for-candidate', HOPPER_RUST_BIN='/nonexistent-rust-hopper',
               HOPPER_BLOOD_GENERATOR_BIN=str(a.generator))
    for target, (game, date, pin, suffix) in PINS.items():
        work = a.out/target; work.mkdir(mode=0o700)
        cp = work/'capture.json'
        cap = capture(fixture, jar, 'guard', game)
        cp.write_text(json.dumps(cap, sort_keys=True, separators=(',', ':')))
        ch = digest(cp)
        ex = run([a.network, '--export-local', work, 'analysis.zip', ROOT/'library', jar, jh,
                  source, sh, cp, ch, target, date, game], work, 'export', env)
        summary = json.loads(ex.stdout)
        assert summary['basis'] == 'trusted_local_static_check' and summary['remote_lookup'] is False
        assert summary['capture_sha512'] == ch and not summary['port_verified']
        base = work/'candidate'
        args = [target, work/'analysis.zip', jar, jh, cap['modrinth_url'],
                source, sh, cap['source']['repo']]
        run([a.generator, 'autoport-source', *args, base], work, 'generator', env)
        candidate = base.with_suffix('.'+suffix)
        raw = entries(candidate)
        assert set(raw) == {target+'-mod.toml', 'Cargo.toml', 'src/lib.rs', 'LICENSE',
            'NOTICE-Source-MIT.txt', 'NOTICE-Hopper.txt', 'NOTICE-Port.txt', 'NOTICE-AUTOPORT.json', 'README.md'}
        manifest = tomllib.loads(raw[target+'-mod.toml'].decode())
        assert manifest['native'][target] == pin and manifest['native']['game'] == game
        cargo = tomllib.loads(raw['Cargo.toml'].decode())
        assert cargo['package']['build'] is False and set(cargo['dependencies']) == {target+'-mod-api'}
        assert raw['LICENSE'] == original_license and raw['NOTICE-Source-MIT.txt'] == original_license
        assert b'TODO' not in raw['src/lib.rs'] and b'Autoport fixture' in raw['src/lib.rs']
        assert ('#[mod_api::'+target+'_mod]').encode() in raw['src/lib.rs']
        cert = json.loads(raw['NOTICE-AUTOPORT.json'])
        assert cert['target'] == target and cert['sdk'] == pin and cert['complete']
        assert cert['original_jar_sha512'] == jh and cert['source_archive_sha512'] == sh
        assert cert['source_bytecode_verified'] and cert['sdk_compilation_verified'] is False
        assert cert['converter_converted'] == cert['converter_statements'] == 3
        assert cert['converter_kept'] == 0 and not cert['missing']
        assert ch.encode() in raw['NOTICE-Port.txt'] and b'No live remote registry/repository lookup' in raw['NOTICE-Port.txt']
        ref = ROOT/'blood/artifacts/autoport/local-stock-verified'/f'guard-{target}.{suffix}'
        historical = entries(ref)
        metadata = {'uses.json'} | ({'Cargo.lock'} if target == 'horizon' else set())
        assert set(historical) == set(raw) | metadata
        assert all(historical[name] == v for name,v in raw.items()), 'historical source baseline changed'
        cli_result = None
        if a.cli:
            front = work/'front'
            run([a.cli, 'autoport-source', *args, front], work, 'cli', env)
            cli_result = digest(front.with_suffix('.'+suffix), 'sha256') == digest(candidate, 'sha256')
            assert cli_result
        target_hash = digest(candidate, 'sha256')
        run([a.generator, 'autoport-source', *args, base], work, 'no-overwrite', env, expect=False)
        assert digest(candidate, 'sha256') == target_hash
        # Refuse the identical fixture when its independently supplied original hash disagrees.
        wrong = work/'wrong-hash'
        bad_args = args.copy(); bad_args[3] = '0'*128
        run([a.generator, 'autoport-source', *bad_args, wrong], work, 'wrong-hash', env, expect=False)
        assert not wrong.with_suffix('.'+suffix).exists()
        cases.append({'target': target, 'game': game, 'sdk': pin, 'package': candidate.name,
             'bytes': candidate.stat().st_size, 'sha256': target_hash, 'archive_members': sorted(raw),
             'converted_statements': 3, 'kept_statements': 0, 'source_bytecode_verified': True,
             'native_cli_and_generator_bytes_match': cli_result,
             'stock_source_byte_matches_historical_archive': True,
             'historical_stock_additional_members': sorted(metadata),
             'no_overwrite': True, 'wrong_digest_refused': True, 'new_stock_compilation_verified': False,
             'in_game_verified': False})
    result = {'synthetic_fixture': True, 'java_runtime': fixture['java_runtime'],
        'jar_sha512': jh, 'source_sha512': sh, 'java_trace': fixture['trace'],
        'source_candidates': cases, 'rust_hopper_fallback': False, 'remote_lookup': False}
    (a.out/'results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
