#!/usr/bin/env python3
"""Check accepted and oversized observations using the native ABI CLI.

All declarations are synthetic; the archive is never executed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import zipfile


def u2(n):
    return struct.pack('>H', n)


def utf8(raw):
    return b'\1' + u2(len(raw)) + raw


def synthetic_class(n):
    # Repeated large descriptors amplify the JSON report without a huge input.
    cp = [utf8(b'demo/A'), b'\7' + u2(1), utf8(b'java/lang/Object'),
          b'\7' + u2(3), utf8(b'L' + b'a' * 4094 + b';')]
    cp.extend(utf8(f'f{i}'.encode('ascii')) for i in range(n))
    fields = b''.join(u2(1) + u2(6 + i) + u2(5) + u2(0) for i in range(n))
    return (bytes.fromhex('cafebabe00000045') + u2(len(cp) + 1) + b''.join(cp)
            + u2(33) + u2(2) + u2(4) + u2(0) + u2(n) + fields + u2(0) + u2(0))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--binary', required=True, type=Path)
    binary = parser.parse_args().binary.resolve(strict=True)
    if not __debug__:
        raise SystemExit('Run this proof without -O/PYTHONOPTIMIZE')
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        q = folder / 'query.json'
        q.write_text(json.dumps([{'owner': 'demo/A', 'members': []}]), encoding='utf-8')
        for n in (100, 2200):
            jar = folder / f'{n}.jar'
            with zipfile.ZipFile(jar, 'w') as z:
                z.writestr('demo/A.class', synthetic_class(n))
            p = subprocess.run([binary, 'jar', jar, digest(jar), q], capture_output=True)
            if n == 100:
                assert p.returncode == 0, p.stderr
                out = folder / 'report.json'
                out.write_bytes(p.stdout)
                assert len(p.stdout) < 8 * 2**20
                d = subprocess.run([binary, 'jar-diff', out, digest(out), out, digest(out)],
                                   capture_output=True)
                assert d.returncode == 0, d.stderr
                assert json.loads(d.stdout)['classes'][0]['state'] == 'selected_declared_abi_equal'
                print('Accepted report: digest-checked self-comparison PASS')
            else:
                assert p.returncode != 0 and b'exceeds 8 MiB bound' in p.stderr
                assert not p.stdout, 'Oversized report partially published'
                print('Oversized report: refused before stdout PASS')


if __name__ == '__main__':
    main()
