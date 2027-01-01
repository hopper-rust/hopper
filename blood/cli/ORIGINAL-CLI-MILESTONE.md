# Original Hopper CLI/worker native parity checkpoint

This checkpoint targets the original Rust Hopper application's CLI and survey
workflow, separately from complete-only Java autoport. The original `check`
command is native by default on verified Linux; the original network
operation is unchanged in intent. Explicit Rust override:

```sh
HOPPER_BLOOD_NATIVE_CHECK=rust HOPPER_RUST_BIN=/absolute/path/to/hopper blood/run.sh check MOD --json
```

The legacy survey command can use the native launcher with no manual report
root setup:

```sh
python3 scripts/survey.py --hopper "$PWD/blood/bin/hopper-blood" --out ./survey --jars ./jars
```

The script supplies its exact report directory, preflights the worker before
committing a fresh generation, and preserves previous survey results on
startup failure. Existing regular report directories that are not writable
by other accounts are admitted. The native worker does not accept arbitrary
unconfined output paths, and does not silently retry via Rust. With no selected
report root, or explicit `HOPPER_BLOOD_NATIVE_WORKER=rust`, the existing visible
Rust compatibility lane remains.

## Real differential

- [original-cli-default-results.json](proof/original-cli-default-results.json):
  103/103 total. 96 exact original Rust stdout/stderr/status and fixture
  request path comparisons, six intentional contradictory-license
  refusals, one explicit Rust escape route.
- [original-worker-results.json](proof/original-worker-results.json):
  24/24 actual worker stream cases, compact final report bytes, actual
  cached digest verification/hit time refresh, retry statuses, true canceled
  transport and scaled deadline. The supervisor alone publishes a completed
  staged report after child success, preserving existing/report absence on
  cancellation or timeout. Six focused native worker tests and two pure VM
  tests passed; host effects are not claimed VM-executable.
- [original-survey-results.json](proof/original-survey-results.json):
  both actual workers under the real survey driver, identical three
  compact report files, JSON summary and rendered README, fresh generation
  and resume with no additional downloads. No mock is a positive package or
  worker result. Only fixture registry metadata/listing and loopback
  transport destination are instrumented.
- Original Python survey tests: 25/25 including native cache trimming.

Remaining boundaries include the native stricter license/digest and output
confinement policies, 16 MiB job input and bounded report size, 300-second
hard deadline (Rust watchdog can last up to 600), stricter full-file cache
capacity, some malformed JSON explanation differences, unsupported Windows
native transport, and unproven arbitrary class/report/corrupt file behaviors.
`print` has actual bundled read/unread/maybe, obfuscated, required-mod and
foreign-code/mixin branch evidence; the optional-support fixture's actual
report is other-code, not a proven optional branch. Arbitrary original
`port` and general Java `convert` continue to use the explicit Rust
compatibility route, except for separately named and proven native subsets.
