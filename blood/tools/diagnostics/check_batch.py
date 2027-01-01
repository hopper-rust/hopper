#!/usr/bin/env python3
"""Run actual offline Blood checks; collect compiler diagnostics and translator refusals separately."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import subprocess
import sys

PINNED_VERSION = '0.0.29'
HEADER = re.compile(r'^\[(?P<stage>[^\]]+)\]\s+(?P<severity>rejected|warning|error|note)\s+(?P<code>[\w.-]+):\s*(?P<body>.*)$')
LOCATION = re.compile(r'\s+at\s+(?P<path>.+?):(?P<line>\d+):(?P<column>\d+)(?:\s+\(expr\s+\d+\))?$')
MARKER = re.compile(r'^\s*-->\s+(?P<path>.+?):(?P<line>\d+):(?P<column>\d+)\s*$', re.M)


def relative_path(value: str, workspace: Path) -> str:
    path = Path(value)
    if path.is_absolute():
        try:
            return path.relative_to(workspace).as_posix()
        except ValueError:
            return value
    return path.as_posix()


def parse_diagnostic(raw: str, workspace: Path) -> dict:
    first = raw.splitlines()[0] if raw else ''
    result = dict(stage=None, severity=None, code=None, message=first, path=None,
                  line=None, column=None, raw=raw, parsed=False)
    match = HEADER.fullmatch(first)
    if match:
        result.update({key: match[key] for key in ('stage', 'severity', 'code')})
        result['message'] = match['body']
        result['parsed'] = True
        location = LOCATION.search(match['body'])
        if location:
            result['message'] = match['body'][:location.start()]
    else:
        location = LOCATION.search(first)
    location = location or MARKER.search(raw)
    if location:
        result.update(path=relative_path(location['path'], workspace),
                      line=int(location['line']), column=int(location['column']))
    return result


def load_provenance(path: Path | None, workspace: Path) -> list[dict]:
    if path is None:
        return []
    data = json.loads(path.read_text())
    if not isinstance(data, list):
        raise ValueError('Provenance must be a JSON array')
    for row in data:
        required = ('generated_path', 'generated_start_line', 'generated_end_line',
                    'generated_symbol', 'rust_file', 'rust_symbol')
        if not isinstance(row, dict) or not all(key in row for key in required):
            raise ValueError('Each provenance row must provide generated path/range/symbol and original Rust file/symbol')
        if not all(isinstance(row[key], str) and row[key] for key in ('generated_path', 'generated_symbol', 'rust_file', 'rust_symbol')):
            raise ValueError('Provenance path and symbol fields must be nonempty strings')
        start, end = row['generated_start_line'], row['generated_end_line']
        if type(start) is not int or type(end) is not int or not 1 <= start <= end:
            raise ValueError('Invalid provenance line range')
        row['generated_path'] = relative_path(row['generated_path'], workspace)
    return data


def attach_provenance(diagnostic: dict, provenance: list[dict]) -> None:
    line = diagnostic['line']
    matches = [row for row in provenance if row['generated_path'] == diagnostic['path'] and
               line is not None and row['generated_start_line'] <= line <= row['generated_end_line']]
    diagnostic['provenance'] = matches[0] if len(matches) == 1 else None
    diagnostic['provenance_state'] = 'explicit' if len(matches) == 1 else 'ambiguous' if matches else 'unmapped'
    if len(matches) > 1:
        diagnostic['provenance_candidates'] = matches


def translator_refusals(files: list[Path]) -> list[dict]:
    """Read existing port-assistant draft export rows and negative proof rows; no inferred statuses."""
    refusals = []
    for path in files:
        records = json.loads(path.read_text())
        if not isinstance(records, list):
            raise ValueError('Port-assistant evidence must be a JSON array')
        for row in records:
            if not isinstance(row, dict):
                raise ValueError('Port-assistant row must be an object')
            draft = row.get('draft', row)
            if not isinstance(draft, dict) or draft.get('status') != 'refused':
                continue
            issues = draft.get('issues', [])
            if not isinstance(issues, list):
                raise ValueError('Refusal issues must be a JSON array')
            refusals.append({'ledger_id': row.get('ledger_id'), 'rust_file': row.get('rust_file'),
                             'rust_symbol': row.get('rust_symbol'), 'status': 'refused',
                             'evidence_input': path.name, 'issues': issues})
    return refusals


def categorize(code: str | None) -> str:
    # Deliberately conservative grouping; not a dependency graph or a proof of causality.
    if code == 'unbound_name':
        return 'name resolution'
    if code == 'type_mismatch':
        return 'type mismatch'
    return 'unclassified' if code is None else f'compiler code: {code}'


def check_batch(compiler: str, workspace: Path, targets: list[str], provenance: list[dict], refusals: list[dict], timeout: int) -> dict:
    version = subprocess.run([compiler, '--version'], capture_output=True, text=True, check=True, timeout=15).stdout.strip()
    if not re.search(r'(?<![\d.])' + re.escape(PINNED_VERSION) + r'(?![\d.])', version):
        raise ValueError(f'Expected Blood {PINNED_VERSION}; got {version!r}')
    if any(not target or target.startswith('-') for target in targets):
        raise ValueError('Targets must be package/path/symbol names, not compiler flags')
    args = [compiler, '--json', '--all-errors', 'check', *targets, '--offline']
    execution_failure = None
    try:
        proc = subprocess.run(args, cwd=workspace, capture_output=True, text=True, timeout=timeout)
        stdout, stderr, exit_code = proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as exc:
        def text(v):
            return v.decode(errors='replace') if isinstance(v, bytes) else v or ''
        stdout, stderr, exit_code = text(exc.stdout), text(exc.stderr), None
        execution_failure = f'Compiler exceeded {timeout}s timeout'
    parsed = None
    try:
        candidate = json.loads(stdout)
        if isinstance(candidate, dict) and isinstance(candidate.get('ok'), bool) and isinstance(candidate.get('diagnostics'), list):
            parsed = candidate
    except json.JSONDecodeError:
        pass
    if parsed is None and execution_failure is None:
        execution_failure = 'Compiler did not return the expected structured result; consult raw stdout/stderr'
    diagnostics = []
    if parsed is not None:
        for item in parsed['diagnostics']:
            d = parse_diagnostic(item if isinstance(item, str) else json.dumps(item, ensure_ascii=False), workspace)
            attach_provenance(d, provenance)
            d['category'] = categorize(d['code'])
            diagnostics.append(d)
    groups = defaultdict(list)
    files = defaultdict(list)
    for i, d in enumerate(diagnostics):
        groups[(d['category'], d['code'])].append(i)
        files[d['path'] or '(unknown)'].append(i)
    status = 'execution_failure' if execution_failure else 'pass' if exit_code == 0 and parsed['ok'] else 'compiler_error'
    return {'schema': 1, 'compiler': version, 'command': [Path(compiler).name, *args[1:]],
            'status': status, 'exit_code': exit_code, 'execution_failure': execution_failure,
            'compiler_stage': parsed.get('stage') if parsed else None, 'compiler_diagnostics': diagnostics,
            'translator_refusals': refusals, 'summary': {'compiler_diagnostics': len(diagnostics),
                'translator_refusals': len(refusals), 'translator_issue_count': sum(len(r['issues']) for r in refusals),
                'refusal_construct_counts': dict(Counter(str(i.get('construct', 'unknown')) for r in refusals for i in r['issues'] if isinstance(i, dict))),
                'files': [{'path': p, 'diagnostic_indices': indices} for p, indices in sorted(files.items())],
                'root_cause_heuristics': [{'category': category, 'diagnostic_code': code, 'diagnostic_indices': indices}
                                          for (category, code), indices in sorted(groups.items(), key=lambda v: str(v[0]))]},
            'limitations': ['Groups reflect compiler diagnostic codes, not proven causal ancestry.',
                            'Only compiler-reported positions are retained; provenance maps explicit generated ranges, never guessed.',
                            'Translator refusals are not compiler errors and may have no generated code.',
                            '--all-errors does not guarantee later-stage errors are visible after a load failure.',
                            'A successful check is not runtime or semantic parity proof.'],
            'raw_compiler_result': parsed, 'raw_stdout': stdout if parsed is None else None, 'raw_stderr': stderr}


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--compiler', default='blood')
    p.add_argument('--workspace', type=Path, required=True, help='Materialized local Blood workspace/package')
    p.add_argument('--target', action='append', default=[], help='Repeat a path/package/symbol; omit for all')
    p.add_argument('--provenance', type=Path)
    p.add_argument('--translator-evidence', type=Path, action='append', default=[])
    p.add_argument('--timeout', type=int, default=300)
    p.add_argument('--out', type=Path)
    args = p.parse_args()
    try:
        workspace = args.workspace.resolve(strict=True)
        if not workspace.is_dir() or not any((workspace / name).is_file() for name in ('workspace.blood', 'package.blood')):
            raise ValueError('Workspace must be a directory with workspace.blood or package.blood')
        if not 1 <= args.timeout <= 3600:
            raise ValueError('Timeout must be 1–3600 seconds')
        report = check_batch(args.compiler, workspace, args.target, load_provenance(args.provenance, workspace), translator_refusals(args.translator_evidence), args.timeout)
        rendered = json.dumps(report, indent=2, ensure_ascii=False) + '\n'
        if args.out:
            args.out.write_text(rendered)
        else:
            print(rendered, end='')
        return 0 if report['status'] == 'pass' else 1 if report['status'] == 'compiler_error' else 2
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f'Diagnostics runner failed: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
