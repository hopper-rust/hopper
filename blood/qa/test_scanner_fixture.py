#!/usr/bin/env python3
"""Regression proof: the batch Rust scanner must not turn missing fixtures into empty inputs."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--binary', required=True, type=Path)
    p.add_argument('--library', required=True, type=Path)
    a = p.parse_args()
    binary = a.binary.resolve(strict=True)
    library = a.library.resolve(strict=True)
    if not __debug__:
        raise SystemExit('Run this proof without -O/PYTHONOPTIMIZE')
    with tempfile.TemporaryDirectory(prefix='hopper-scanner-fixture-') as d:
        root = Path(d)
        (root / 'empty.jar').write_bytes(b'')
        manifest = root / 'cases.json'
        manifest.write_text(json.dumps([{'file': 'empty.jar', 'spdx': 'MIT'}]), encoding='utf-8')
        p = subprocess.run([binary, library, root, manifest], capture_output=True)
        assert p.returncode == 0, p.stderr
        rows = json.loads(p.stdout)
        assert len(rows) == 1 and rows[0]['file'] == 'empty.jar' and rows[0]['error']
        print('Actually empty fixture retains scanner rejection result: PASS')
        manifest.write_text(json.dumps([{'file': 'empty.jar', 'spdx': 'MIT'},
                                        {'file': 'missing.jar', 'spdx': 'MIT'}]), encoding='utf-8')
        p = subprocess.run([binary, library, root, manifest], capture_output=True)
        assert p.returncode != 0, 'Missing fixture was silently read as empty'
        assert str(root / 'missing.jar').encode('utf-8') in p.stderr
        assert not p.stdout, 'Failed batch emitted a partial report'
        print('Missing fixture: nonzero exit with path, no partial report: PASS')


if __name__ == '__main__':
    main()
