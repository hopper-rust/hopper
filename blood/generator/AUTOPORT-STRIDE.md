# Certified positive-stride static i32 counter

This is an additive whole-source profile, not a generic stateful Java
compiler and not a starter-project permission. It extends the previous
postfix-unit-counter route with a separate certificate:
`strict_fabric_static_i32_stride_counter_guarded_literal_chat_v1`.

One final Fabric `ClientModInitializer` source/class, a sole private static
explicit-zero Java `int`, one `END_CLIENT_TICK` callback, an exact null-player
return, and a same-field `ticks += N` where N is a canonical decimal signed
int32 literal in 2..2147483647. The next operation must compare that field to a
positive literal by exact equality. The true branch sends 1..16 ordered literal
messages, then resets the same field to explicit zero. No other source files,
fields, callbacks, resources, initializers, dependencies or executable
operations are certified. `+= 1`, negative/zero stride, alternate operators,
nondecimal constants, and other unsupported profiles remain refused by this
new gate. The original postfix `++` certificate and executable stock grammar
remain separate. In particular equality is not silently changed to `>=`, nor
is every threshold assumed reachable by repeated addition.

The source coverage pass claims every AST node and UTF-8 source byte. The
independent native semantic graph reconciles the exact RHS literal node,
field identity, callback and complete operation/expression arenas; it and
the original converter must emit the same Rust hook. The already strict JVM
symbolic decoder additionally matches the actual `iadd` operand (including
iconst/bipush/sipush/ldc encodings), exact same-field put/get, threshold and
branch target, reset, verifier frames, constructor/init/bootstrap and full
class/source/archive inventory. It never accepts a different original JVM
constant just because the source is valid. The Rust grammar rechecks the
entire atomic declaration, guard, canonical `fetch_add(N, Relaxed)`, equality,
literal chats, reset and exact count. The legacy certificate cannot admit a
stride body. The complete source certificate remains an input stage: all
normal provenance, MIT, archive, exact SDK pin, actual stock compiler and
no-replace publication safeguards apply.

## Reproducible evidence

`proof/autoport_stride_certified.py` authors exact MIT fixtures, compiles them
with the actual JDK 21 against descriptor-matched recording doubles, and uses
the real original unmodified Hopper Rust conversion oracle, actual native
Blood offline exporter, generator, and CLI. No game binary or third-party
source is copied into the JAR. No public release, actual Fabric/Minecraft
runtime, gameplay, concurrent callback or hot-reload equivalence is claimed.
The synthetic capture reports controlled local provenance, not a live lookup.

- Ten raw source-candidate outcomes: four new stride values (2, 128, 32768,
  2147483647), both target pins, plus two legacy unit-counter outcomes.
  Native generator bytes equal the separately verified actual frontend bytes;
  all Rust body/declaration lines match the unchanged original Rust oracle.
  Both legacy artifacts also match the previously built baseline generator
  byte-for-byte. Source bytecode and exact MIT/capture provenance verified.
- 412 full recording trace lines match between the independently compiled
  authored Java classes and the actual emitted Rust hook/body, including
  absent-player guard, ordered messages, resets and test-only int32 boundary
  injection. These are recording doubles, not SDK/game execution traces.
- Fourteen rehashed source/JVM mismatches/refusals (seven per target), all
  with no output. Twenty-four separate stock-input grammar mutations (twelve
  per target) refuse before even invoking a negative-test stock-tool marker.
- Blood 0.0.29 actual native exporter/generator/CLI release builds and isolated
  package checks passed. Native coverage 25/25, focused native CLI stride
  test 1/1 and counter grammar VM 3/3. Generator lint exits 0; existing CLI
  worker warnings remain (not newly introduced here).

Actual signed Sunrise SDK/tool pin `814d486a73389a36d02a4e5b1e04e43edd13a439`
(Minecraft 26.3) and separately checksum-verified exact Rust 1.99.1 were
used for the unified native `autoport-local-verified` path. Four real stock
source packages (stride 2, 128, 32768 and max) passed source check, stock build,
exact official fit (also repeated independently), no-overwrite and archive
validation. Nine original candidate members are byte-identical; only actual
stock schema-3 `uses.json` with 29 API items is added. The source-only packages
still require the player's Rust launcher. No linked binary is embedded.

See [raw source/JVM/grammar receipt](proof/autoport-stride-results.json),
[Sunrise stock receipt](proof/autoport-stride-stock-sunrise-results.json), and
[verified source artifacts](../artifacts/autoport-stride/README.md).

Reproduction (fresh work directory): build `generator.main`,
`hopper.apps.network.main`, and `hopper.cli.main` with pinned Blood. Supply
the real unchanged original Rust converter oracle (the driver in
`converter/own_oracle.rs`, stdin JSON JavaFile array,
stdout hook/variables/statement counters), library, actual Java and Rust
executables to the proof script. For stock proof rerun the script using the
same work directory with `--target sunrise --stock-tool ABSOLUTE_TOOL
--case stride-two --case stride-128 --case stride-32768 --case stride-max`, exact Rust 1.99.1 and
a publisher-authenticated official SDK cache. Do not use mock tools for
positive proof. See the existing official pinned SDK setup in
`qa/autoport/sunrise/prepare_sdk.py` and `qa/autoport/horizon-production/`.

The independently authenticated exact Horizon SDK asset/source pin receipt is
[here](proof/autoport-stride-horizon-sdk-verification.json). It records source
checkout and publisher/root/roles signature checks, not by itself stock
compilation or package fit. Only actual stock-admitted artifacts are retained.

The actual official raw-candidate fit commands return exit 2 on **both**
targets for stride-two (missing stock-generated use metadata). Source/JVM
completeness is therefore not a substitute for the later package fit step.

## Actual Horizon stock outcome

With the SDK asset/source pin above, the unmodified exact-commit official
`cargo-horizon-mod` was built using `cargo build --locked -p cargo-horizon-mod`
(exit 0, checked against all 18,472 regular files in the pinned official
source archive). Its independent executable SHA-256 is
`8e8cdb6ac313e2b7da433fab7d6cfb8cdebd9217fb0737afecc2e74fe016e845`.
Exact Rust 1.99.1 host and wasm target SDK checkout/build/fit ran through the
actual native unified `autoport-local-verified horizon` route. The stride-two
fixture's real stock `.hmod` is **10,179 bytes**, SHA-256
`73840949bf659d5596d25f89d3dc56f4a95dffcb757c7239b3fe0d3c1c8178d7`.
All nine candidate files are unchanged; the stock compiler added only its
actual Cargo.lock and schema-1 uses.json (27 API items). The separately invoked
actual exact-build `fits` returned 0, no-overwrite refused, and private staging
was cleaned. The larger three stride cases then passed separate actual Horizon stock runs
using the same official binary/authenticated SDK and exact Rust toolchain.
All four stride values therefore have real source-only stock packages on both
targets. The follow-up [three additional Horizon stock proofs](proof/autoport-stride-stock-horizon-more-results.json)
record source check/build/exact fit exit 0 and exact candidate member identity.

See [exact Horizon package receipt](proof/autoport-stride-stock-horizon-results.json)
and [the actual source-only `.hmod`](../artifacts/autoport-stride/stride-two.hmod).
The user-side Rust launcher still compiles Rust source. No in-game parity,
registry publication, or embedded executable is represented by this artifact.
