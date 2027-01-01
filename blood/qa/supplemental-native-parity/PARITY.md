# Hopper Blood port validation

Reference: hopper-rust/hopper main at 1b56e8e4c828aed9278654a4b96b7e7e9021c1de (clean public reference checkout), checked 2027-01-01.

## Executed on Dot cloud

From the reference checkout:
- python3 scripts/test_sdk_names.py: 4 passed
- python3 scripts/test_survey.py: 24 passed
- python3 scripts/check_library.py: 6,343 entries, zero problems
- node --test scripts/test_check_page.js: 5 passed

Cargo and javac were not installed on PATH. No Rust workspace build/tests, generated package compile, Blood executable parity or game run is implied by these results.

The Python runner `hopper_parity.py` was syntax-checked and successfully generated synthetic Fabric and NeoForge archives, one declared nested archive, an unknown call, a closed-license archive, malformed input and a small authored Java event fixture without requiring javac. Its class stubs are scanner input only, not actual game mods.

## Reproduce

With compiled reference and Blood binaries:

```sh
python3 blood/qa/supplemental-native-parity/hopper_parity.py \
  --out /tmp/hopper-test-fresh \
  --rust /path/to/reference/hopper --blood /path/to/hopper-blood \
  --library /path/to/reference/library --check-jars --port
```

The runner only writes an initially nonexistent output directory. Local JAR check/port may call Modrinth's public API (hash/license lookup); no proprietary files are used. Network errors count as failures or test blockers, not matching output. Detailed stdout/stderr/exit status are saved to parity.json.

The reference and Blood CLI should have:
- identical build list and exact structured report JSON across both targets;
- identical semantic Java converter hook names, coverage counts, source association, unsupported TODO counts; generated source itself may differ (Rust versus Blood);
- identical exported manifest identity, side, capabilities, and target pins while preserving the output target type. If a deliberate manifest ABI change is necessary, report it rather than lowering the gate.
- an explicit nonzero status and no project for restricted licenses.

## Separate completion gates

1. Build Rust reference: cargo build --locked && cargo test --locked; cargo fmt --check; cargo clippy --locked --workspace --all-targets --all-features -- -D warnings.
2. Build Blood port with pinned compiler, run its own tests, differential runner.
3. Check generated starter fixtures using real SDKs:
   - Reference includes synthetic examples via cargo run -p hopper-core --features convert --example starters -- starters.
   - Upstream scripts/check_starters.py starters horizon and starters sunrise enforce compiler diagnostics. Use corresponding version-specific mod tools for Blood output.
   - Produce target/horizon-mod/<id>.hmod and target/sunrise-mod/<id>.smod through real native tooling. Validate via tool's check, inspect package type and manifest, and show correct SDK/toolchain pin. Do not rename a foreign shared library as an executable mod package.
   - Preserve license enforcement/private-only behavior, source attribution, resource hashes and unsupported TODOs.
4. Launch each package in disposable Horizon/Sunrise instances and verify native compilation on install, expected hook behavior, expected unsupported mapping behavior and no source-code loss. Report compilation and gameplay separately.
5. Benchmark translation/checking runtime against reference on identical fixture inputs, same machine and repeated warm/cold runs. Native mod game build/setup and Hopper compiler process time are distinct.

No game data, native package or complete Blood implementation was produced by this validation workstream.

## Existing Hopper Blood repository found

Actual fork base commit cd910d6. Do not replace or duplicate its extensive QA. The extra runner intentionally disables the Rust fallback with HOPPER_RUST_BIN set to a nonexistent path and explicitly requests original native check/convert/local-port modes. Set backend env variables as normal before running (see blood/run.sh), or pass the blood/run.sh executable wrapper if executable. Native mode refusals and unsupported paths remain failures; this is stricter than a transport-only smoke test.

Prefer the fork's established suites:
- blood/verify.sh: pinned Blood 0.0.29 package fetch, frozen full check/test/lint.
- blood/qa/fixtures.py and compare.py: previous 39 differential synthetic JAR cases.
- blood/cli/smoke_cli.py and smoke_rust.py: front-door and actual Rust differential.
- blood/cli/ORIGINAL-LOCAL-PORT.md, FOLDER-CONVERT.md: explicit non-delegated native modes and recorded proof.
- blood/qa/autoport/AUTOPORT-CHECKPOINT.md: staged cross-game native proofs, latest published checkpoint records (not re-run by this agent) 641/641 Blood tests, 338/338 Rust tests, 350 tested-implemented/454 partial/27 not-ported of 831 inventoried functions.
- blood/qa/autoport/create_fixtures.py and associated trace, package and SDK helpers: licensed original inputs and stock game packaging.

## Current cloud execution

After installing Rust and Clang, the unchanged Rust workspace passed 338 tests. The supplemental executable test (no network) passed the build-list comparison; the authored three-statement Java callback did **not** match. The Rust path converted two local statements and kept one TODO; the Blood path retained all three as TODOs, with zero converted statements. The Blood CLI returned the explicit partial-analysis warning. This is a genuine remaining parity gap, not a test pass. The JAR and port modes were not run in this supplemental pass.

## Resolved scalar fixture (2027-01-01, next conversion wave)

The original failing receipt remains unchanged above. A bounded literal
integer mutation proof now preserves the callback's two admitted locals
and the unsupported method as one TODO. A fresh release native Blood CLI
was built and reran the original no-network runner with the Rust fallback
disabled: **2/2 passed**, including the original build list comparison.
An additional exact comparison of the *full* converter JSON (not only
metadata) also passed. See the new
[resolved-linear-updates-parity.json](resolved-linear-updates-parity.json)
and the separate [native converter/JVM proof](../../converter/LINEAR-INT-UPDATES.md).
The unsupported method remains TODO; this is not a general port or a
gameplay parity pass.
