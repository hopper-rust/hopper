#!/usr/bin/env python3
"""Exercise actual Blood compiler against independent valid, type-error and load-error batches."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

p = argparse.ArgumentParser()
p.add_argument('--compiler', default='blood')
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
here = Path(__file__).resolve().parent
refusals = here.parent / 'port-assistant/proof/negative-results.json'
reports = {}
with tempfile.TemporaryDirectory(prefix='blood-diagnostics-proof-') as temp:
    root = Path(temp)
    cases = {
        'valid': 'namespace diag_fixture\npub fn answer()->u64 { 42u64 }\n',
        'type_errors': 'namespace diag_fixture\npub fn wrong()->u64 { "no" }\npub fn wrong_two()->bool { 3u64 }\n',
        'load_error': 'namespace diag_fixture\npub fn wrong()->u64 { "no" }\npub fn missing()->u64 { missing_value }\n',
    }
    for name, source in cases.items():
        work = root / name
        work.mkdir()
        (work / 'package.blood').write_text('Package { name: "diag_fixture", version: "0.1.0" }\n')
        (work / 'fixture.blood').write_text(source)
        # Explicit synthetic source identity: no claim these deliberate errors came from a real Hopper function.
        mapping = [{'generated_path': 'fixture.blood', 'generated_start_line': 2, 'generated_end_line': 2,
                    'generated_symbol': 'diag_fixture.wrong', 'rust_file': 'synthetic/fixture.rs', 'rust_symbol': 'wrong'}]
        (work / 'provenance.json').write_text(json.dumps(mapping))
        run = subprocess.run([sys.executable, str(here / 'check_batch.py'), '--compiler', a.compiler,
                              '--workspace', str(work), '--provenance', str(work / 'provenance.json'),
                              '--translator-evidence', str(refusals)], text=True, capture_output=True)
        assert run.returncode == (0 if name == 'valid' else 1), (name, run.stderr, run.stdout)
        report = json.loads(run.stdout)
        assert report['summary']['translator_refusals'] > 0
        if name == 'valid':
            assert report['status'] == 'pass' and not report['compiler_diagnostics']
        elif name == 'type_errors':
            first, second = report['compiler_diagnostics']
            assert first['code'] == second['code'] == 'type_mismatch'
            assert first['path'] == second['path'] == 'fixture.blood'
            assert (first['line'], first['column']) == (2, 23) and (second['line'], second['column']) == (3, 28)
            assert first['provenance_state'] == 'explicit' and first['provenance']['rust_file'] == 'synthetic/fixture.rs'
            assert second['provenance_state'] == 'unmapped' and second['provenance'] is None
        else:
            [first] = report['compiler_diagnostics']
            assert first['code'] == 'unbound_name' and first['line'] == 3 and report['compiler_stage'] == 'load'
        # Preserve actual compiler responses, diagnostic parser output and refusal totals;
        # full repeated translator evidence lives in the original negative-results.json.
        report['translator_refusals'] = [{'ledger_id': r['ledger_id'], 'issue_count': len(r['issues'])} for r in report['translator_refusals']]
        reports[name] = report
    # Explicitly verify ambiguous mapping behavior without inventing another compiler error.
    work = root / 'type_errors'
    data = json.loads((work / 'provenance.json').read_text())
    data += [dict(data[0], rust_symbol='alternative')]
    (work / 'provenance.json').write_text(json.dumps(data))
    run = subprocess.run([sys.executable, str(here / 'check_batch.py'), '--compiler', a.compiler,
                          '--workspace', str(work), '--provenance', str(work / 'provenance.json')], capture_output=True, text=True)
    assert run.returncode == 1, run.stderr
    first = json.loads(run.stdout)['compiler_diagnostics'][0]
    assert first['provenance_state'] == 'ambiguous' and first['provenance'] is None and len(first['provenance_candidates']) == 2
result = {'scope': 'Actual Blood compiler synthetic fixtures; pre-existing real translator refusal evidence retained independently.',
          'cases': reports, 'ambiguous_provenance_refused_to_guess': True}
a.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
print('PASS: valid, 2 type mismatches, 1 unbound name, real refusal evidence, explicit/ambiguous/unmapped provenance')
