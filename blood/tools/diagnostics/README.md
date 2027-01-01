# Batch migration compiler diagnostics

Use this after the Rust-to-Blood port assistant has produced draft source and a human or agent has materialized a trusted local Blood batch. It runs the real pinned compiler (0.0.29), not a simulated type checker. It does not change source, publish, execute generated functions, or claim semantic parity. The compiler may write its own local build/check cache.

From repository root:

```sh
python3 blood/tools/diagnostics/check_batch.py \
  --compiler blood --workspace blood --target converter \
  --translator-evidence blood/tools/port-assistant/proof/actual-drafts.json \
  --out batch-diagnostics.json
```

For a conveyor batch, use the existing `blood/reports/conveyor.py` plan to choose its functions, materialize the corresponding draft package, and replace `--workspace blood --target converter` with that actual package directory. Repeat `--target` for more than one path, package, or symbol; omit all targets to check the package/workspace. Repeat `--translator-evidence` for multiple existing port-assistant JSON exports (drafts or negative proof records). Each refusal entry is reported in its own evidence input, so supplying duplicate exports can duplicate refusal records. `--timeout` sets the maximum check duration in seconds.

Exit codes: 0 compiler passes; 1 compiler rejects materialized source; 2 runner failure (wrong compiler, unusable output, timeout, etc.). A compiler pass **does not** imply all translator drafts exist or that refused items are solved. `translator_refusals` distinguishes unsupported Rust constructs, original coordinates and reasons from actual `compiler_diagnostics`. The original compiler's full JSON and stderr accompany the parsed diagnostic fields.

### Explicit source provenance

Optionally pass `--provenance map.json`. The map is an explicit association created when the batch source is materialized, not inferred from names:

```json
[
  {
    "generated_path": "fixture.blood",
    "generated_start_line": 2,
    "generated_end_line": 7,
    "generated_symbol": "batch.fixture.project_url",
    "rust_file": "core/src/mod_page.rs",
    "rust_symbol": "project_url"
  }
]
```

The generated path is relative to the compiler workspace, and its line interval must describe the actual final materialized source. Keep the map current after editing. A diagnostic with no match is unmapped; overlapping matches are ambiguous and never silently resolved. No original source mapping is guessed from a diagnostic message or function name. Compiler paths, lines, columns, diagnostic code, message (including compiler context), stage and the unaltered diagnostic strings remain available. A locationless diagnostic is retained with null fields rather than assigned a fabricated path or coordinate.

`summary.files` and `summary.root_cause_heuristics` identify where to start. `unbound_name` is classified as name resolution; `type_mismatch` as a type mismatch; other reported codes retain their names. These groups are only report-code heuristics, **not a proof** of dependency or root-cause ancestry. Fix actual load/name errors first, rerun, then inspect type errors. The compiler can stop at the load stage even with `--all-errors`, so an empty later-stage category is not proof it has no defects. Then run native tests and actual original-vs-Blood differential proof before updating the conveyor ledger.

### Reproduce the real compiler proof

```sh
python3 blood/tools/diagnostics/prove.py --compiler blood \
  --out blood/tools/diagnostics/proof-results.json
```

The proof generates isolated, synthetic packages to verify a successful check, a real pair of type mismatches, and a real unresolved-name load failure. It also imports existing real translator refusal evidence, exercises unique/ambiguous/unmapped provenance, and saves compiler outputs. The synthetic errors are deliberately invalid source; those failures are not attributed to actual Hopper Rust functions.
