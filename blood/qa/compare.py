#!/usr/bin/env python3
import argparse
import concurrent.futures
import json
import subprocess
from pathlib import Path


def run(binary, args):
    try:
        r = subprocess.run([binary, *map(str, args)], capture_output=True, timeout=60)
    except subprocess.TimeoutExpired:
        return {'exit': 124, 'stderr': 'timeout', 'timeout': True}
    result = {'exit': r.returncode, 'stderr': r.stderr.decode('utf-8', errors='replace').strip()}
    if r.returncode == 0:
        try:
            result['json'] = json.loads(r.stdout.decode('utf-8'))
        except (ValueError, UnicodeError):
            result['output'] = r.stdout.decode('utf-8', errors='replace')
    return result


def report_error(report, blood):
    """Check the report's required common fields before any normalization."""
    if not isinstance(report, dict):
        return 'expected a JSON report object'
    if not all(isinstance(report.get(k), str) for k in ('verdict', 'summary')):
        return 'missing or invalid verdict/summary'
    license = report.get('license')
    if not isinstance(license, dict) or not all(
        isinstance(license.get(k), str) for k in ('id', 'verdict', 'reason')
    ):
        return 'missing or invalid license'
    if 'scan' not in report:
        return 'missing scan (null is valid for a license refusal)'
    scan = report['scan']
    if scan is None:
        return None
    if not isinstance(scan, dict):
        return 'invalid scan'
    for k in ('loader', 'mod_id', 'name', 'version', 'environment'):
        if not isinstance(scan.get(k), str):
            return f'missing or invalid scan.{k}'
    for k in ('classes', 'mixins'):
        if type(scan.get(k)) is not int:
            return f'missing or invalid scan.{k}'
    if type(scan.get('obfuscated')) is not bool:
        return 'missing or invalid scan.obfuscated'
    for k in ('bundled', 'requires'):
        if not isinstance(scan.get(k), list):
            return f'missing or invalid scan.{k}'
    classification = report.get('classification') if blood else scan
    if not isinstance(classification, dict):
        return 'missing or invalid classification'
    for k in ('mapped', 'unknown', 'unknown_mixins', 'compat_mixins'):
        if not isinstance(classification.get(k), list):
            return f'missing or invalid classification.{k}'
    return None


def norm(report, blood):
    c = (report.get('classification') or {}) if blood else (report.get('scan') or {})
    license = report['license']
    scan = report['scan']
    result = {
        'license': {k: license.get(k, False if k == 'private' else '') for k in ('id', 'verdict', 'reason', 'private')},
        'verdict': report['verdict'], 'summary': report['summary'], 'private': report.get('private', False),
        'scan': None, 'sunrise': c.get('sunrise') if blood else report.get('sunrise'),
    }
    if scan is not None:
        result['scan'] = {
            k: scan.get(k, False if k == 'only_files' else [])
            for k in ('loader', 'mod_id', 'name', 'version', 'environment', 'classes', 'mixins', 'obfuscated',
                      'only_files', 'bundled', 'bundled_read', 'other_files', 'requires', 'other_code', 'optional_code')
        }
        for k in ('mapped', 'unknown', 'unknown_mixins', 'compat_mixins'):
            result['scan'][k] = c[k]
    return result


def differences(r, b):
    d = {}
    if r['exit'] != b['exit']:
        d['exit'] = [r['exit'], b['exit']]
    for name, result, blood in [('rust', r, False), ('blood', b, True)]:
        if result.get('timeout'):
            d[name + '.timeout'] = True
        if result['exit'] == 0:
            problem = report_error(result.get('json'), blood)
            if problem:
                d[name + '.invalid_report'] = problem
    if r['exit'] != 0 and b['exit'] != 0:
        if r['stderr'] != b['stderr']:
            d['error_text'] = [r['stderr'], b['stderr']]
    if r['exit'] == b['exit'] == 0 and not d:
        rn = norm(r['json'], False)
        bn = norm(b['json'], True)
        for k in rn:
            if k == 'scan' and rn[k] is not None and bn[k] is not None:
                for x in rn[k]:
                    if rn[k][x] != bn[k][x]:
                        d['scan.' + x] = [rn[k][x], bn[k][x]]
            elif rn[k] != bn[k]:
                d[k] = [rn[k], bn[k]]
    return d


def compare(name, spec, args, fixtures):
    path = fixtures / spec['path']
    if not path.is_file():
        raise FileNotFoundError(f'Missing fixture: {path}')
    flags = ['--private'] if spec['private'] else []
    r = run(args.rust, [args.library, path, spec['spdx'], *flags])
    b = run(args.blood, [args.library, '--jar', path, spec['spdx'], *flags])
    return name, {'rust': r, 'blood': b, 'differences': differences(r, b)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--rust', required=True)
    p.add_argument('--blood', required=True)
    p.add_argument('--library', required=True)
    p.add_argument('--out', default='qa-results.json')
    p.add_argument('--jobs', type=int, default=4)
    args = p.parse_args()
    fixtures = Path(__file__).resolve().parent / 'fixtures'
    cases = json.loads((fixtures / 'manifest.json').read_text(encoding='utf-8'))
    if not cases:
        p.error('empty fixture manifest')
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for name, result in pool.map(lambda kv: compare(*kv, args, fixtures), cases.items()):
            results[name] = result
            print(name, result['rust']['exit'], result['blood']['exit'],
                  ','.join(result['differences']) or 'MATCH', flush=True)
    Path(args.out).write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding='utf-8')
    print('total', len(results), 'exact normalized',
          sum(not x['differences'] for x in results.values()), 'exit parity',
          sum(x['rust']['exit'] == x['blood']['exit'] for x in results.values()))
    # Semantic/diagnostic differences are measured and kept in the result;
    # a failed harness or malformed successful report is never accepted.
    return int(any(key.endswith(('.invalid_report', '.timeout'))
                   for result in results.values() for key in result['differences']))


if __name__ == '__main__':
    raise SystemExit(main())
