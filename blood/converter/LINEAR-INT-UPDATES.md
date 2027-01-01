# Proven primitive hook-local compound updates

The native Blood converter's legacy literal-int binding path previously
claimed declarations such as `int count = 1;` before the newer typed
expression translator, then could not translate standalone `count += 1;`.
Its existing whole-listener rollback correctly prevented the partly
translated binding from being reported as usable. A supplemental actual CLI
differential demonstrated that failure: Rust converted 2 of 3 statements
and retained an unsupported callback, while Blood converted 0.

The fix keeps both the legacy binding path (used for structural loop proofs)
and its fail-closed rollback. A bounded, per-binding proof records standalone
literal signed-i32 `+=`, `-=` and `*=` updates only when the original binding
is a direct legacy `int` declaration and all of its writes can be established
in sequence in the same lexical body. This proof does not execute Java or
assume that an unknown callback is harmless. It accepts nonescaping local
scalar writes that are already representable before/alongside a retained
TODO. Unknown statements referencing an admitted binding still cause the
existing rollback.

The value is tracked in i64; both operands of multiplication are signed i32,
so the proof itself cannot overflow. A mathematically in-range operation
keeps the original Rust compound spelling. An out-of-range result uses
explicit i32 wrapping, preserving Java arithmetic even in a Rust debug
build. Existing plain increment/decrement statements are admitted alongside
new compounds only while their proven values do not overflow. A nested,
conditional, unknown, assignment, shifted/bitwise, or nonliteral write
vetoes the new proof. Long narrowing, aliasing/reference mutation and
arbitrary dynamic expressions are outside this slice.

The synthetic unsupported callback remains Java TODO. This is an
**incomplete** translation; it is not a claim that the unsupported
callback's behavior runs on either target. No generated game APIs, package
format or SDK behavior were changed. The proof is shared by both targets
when their generated hook lines are identical.

## Reproduce

From the Blood workspace, with pinned Blood 0.0.29 and the project's
Clang/Rust environment:

```sh
blood --frozen --all-errors check
blood --frozen --all-errors test --engine vm -k 'linear integer compound'
blood --frozen --all-errors test --engine native --release -k 'linear integer compound'
blood --frozen --all-errors lint
blood --frozen build hopper.apps.converter.main --release -o /tmp/hopper-linear-converter
```

Compile the existing `config_oracle.rs` adapter against the unchanged
actual upstream `hopper-core` with its `convert` feature enabled. Then:

```sh
python3 converter/linear_updates_differential.py \
  --blood /tmp/hopper-linear-converter \
  --oracle /path/to/hopper-config-oracle \
  --rustc /path/to/rustc --java /usr/bin/java --upstream /path/to/hopper-rust
```

The differential records complete shared core reports rather than counting
all intentional divergences as exact. For the four admitted arithmetic
cases it executes the actual generated pure Rust lines under both debug
and optimized overflow behavior, then compares the local scalar results
to the same authored arithmetic compiled by the actual Java 21 compiler
and executed on the JVM. It does not execute the unknown callback or
claim that the game ran. The prior failure receipt in
`blood/qa/supplemental-native-parity/current-parity.json` remains unchanged.

## Executed evidence (2027-01-01)

| Check | Result |
| --- | --- |
| Frozen workspace check | Passed |
| Focused Blood VM | 5/5 |
| Focused Blood optimized native | 5/5 |
| Native converter release build | Passed |
| Lint in the changed converter/test files | No findings |
| Pinned actual upstream core differential | 13/13 expected outcomes; 3/13 exact shared reports |
| Actual Java 21 vs generated Rust values | 4/4; each Rust fixture compiled and ran in debug and release |
| Negative/ambiguous cases | 9/9 retained Java TODO instead of guessed executable local code |

The complete receipt is [linear-updates-differential-results.json](linear-updates-differential-results.json).
The reference is actual Hopper Rust commit
`1b56e8e4c828aed9278654a4b96b7e7e9021c1de`, and the runtime
versions are OpenJDK 21.0.13.1 and rustc 1.101.0. The full supplemental
callback now produces the same eight shared report fields, including
exact hook source lines, 2 converted / 3 seen statements, and the
unsupported callback TODO. The nonexact cases are deliberate signed
wrapping and nine conservative refusals, not hidden parity passes.

The actual release front-door `hopper.cli.main` was rebuilt and the
existing supplemental CLI runner was repeated with Rust fallback disabled.
It passed both checks (2/2): build list and converter metadata. In addition
to the runner's metadata comparison, the **entire** structured converter
report was exactly equal. The new supplemental receipt is
[resolved-linear-updates-parity.json](../qa/supplemental-native-parity/resolved-linear-updates-parity.json).
The actual reference CLI was compiled from the inherited Rust sources in
the fork; `core/`, `cli/`, `Cargo.toml` and `Cargo.lock` were independently
confirmed byte-identical to the clean reference checkout. This is only
two local, no-network checks; JAR check/port modes and game launch were
not part of this run.
