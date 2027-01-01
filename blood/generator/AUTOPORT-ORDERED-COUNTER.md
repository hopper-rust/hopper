# Certified signed ordered static int32 timers

This is an additive restricted complete-source profile, not a general Java
compiler or an incomplete starter permission. The separate certificate tags
are:

- `strict_fabric_static_i32_at_least_counter_guarded_literal_chat_v1` for an
  exact signed `>=` comparison (inclusive trigger).
- `strict_fabric_static_i32_greater_counter_guarded_literal_chat_v1` for an
  exact signed `>` comparison (strict trigger).

A single final Fabric `ClientModInitializer` class with one private static
Java `int` initialized to explicit canonical zero, one `END_CLIENT_TICK`
callback, exact null-player early return, then same-field postfix `++` or
positive canonical decimal `+= N` (2..2147483647). The only subsequent
operation is `if (field >= threshold)` or `if (field > threshold)` with a
positive int32 literal. The true branch sends 1..16 ordered plain literal
messages then resets the same field to canonical zero. No other declarations,
callbacks, state, external dependencies, files, resources, branch effects,
operators or side effects are admitted. The old counter and stride source APIs
remain exact-equality-only. In particular a step 4 and inclusive threshold 6
fires on 8 instead of silently missing the equality threshold; a strict
threshold 6 and step 3 does not fire on 6 and fires on 9. Java signed int32
wrapping and comparison semantics are preserved even when a counter wraps.

Independent AST classification accounts for the whole source and exact field,
mutation RHS, condition operator, threshold, guarded statement/control-flow
identities and literal chat/reset inventory. The native semantic graph must
resolve the same static binding and signed `ge` or `gt` operation, exact source
expression IDs, order and values. The original unmodified Hopper Rust
converter and native typed graph must emit exactly the independently expected
Rust declaration and body. The original JVM symbolic decoder verifies the
same exact class/field/initializer/bootstrap, `iadd` operand, signed false
branch opcode `if_icmplt` (for `>=`) or `if_icmple` (for `>`), exact branch
target/frame structure and complete executable chat/reset sequence. A source
change from equality to ordered comparison against an unchanged original JAR
is still refused, now at its exact JVM comparison rather than at its source
profile selection. The stock Rust grammar binds the separate comparator
certificate to the exact operation, canonical positive int32 addition and
threshold, guard, body, and same-field zero reset. The prior equality/stride
stock grammars still refuse every ordered body.

## Verified fixture and behavior evidence

The reproducible `proof/autoport_ordered_certified.py` compiles actual authored
Java with OpenJDK **25.0.2+10-69** against the actual receipt-verified official
Minecraft/Fabric APIs for each pinned game independently (26.3 and 26.4.1).
The 29 downloaded objects (the JDK archive, and 14 classpath artifacts per
Minecraft/Fabric target) match the original publisher SHA-1/SHA-256 receipts
in `qa/autoport-wave2/`. No recording double is placed on the authored mod's
compilation classpath. Only after compilation are separate recording doubles
compiled and used to run the **exact** original emitted JAR/class bytes.
Fixtures have class major 69. No third-party source, game binaries or doubles
are packaged into the synthetic original mod archives, and no real game
runtime or live publication is claimed. The local synthetic capture is a
caller-controlled trust-record fixture.

Actual native Blood 0.0.29 exporter, generator and CLI release builds used:

- 14/14 source/JVM and actual frontend/producer byte-identical raw candidates:
  10 new ordered-profile cases (both targets for inclusive unit, inclusive
  stride, strict unit, strict stride, max-int inclusive stride), plus 4 legacy
  unit/stride equality cases byte-identical to the previously built generator.
  Four distinct new representative cases also refuse on the prior producer.
- Every emitted declaration/hook line equals the unchanged original Hopper Rust
  converter. 562 recording trace lines of official-classpath authored Java
  and the actual emitted Rust body match exactly, including null-player
  ticks, strict versus inclusive boundary, skipped equality threshold, ordered
  messages, zero reset, and test-only injection at int32 MIN/MAX. The full trace was
  independently repeated under the exact stock target Rust 1.99.1 compiler
  with the same 562 matched lines. This is recording-double behavior, not
  Minecraft/SDK runtime traces.
- 20/20 rehashed coherent source/JAR mutations are refused with no output,
  including comparator, threshold, stride, branch, operation and reset.
- 28/28 separate rehashed candidate grammar mutations are refused before even
  invoking a negative-test compiler marker, including switching the comparator
  certificate/body, changing signed condition, unbounded/noncanonical literal,
  reset/order, owner, and Cargo build script. No mock is a successful port.
- Isolated package checks pass; 26/26 native coverage tests, focused native
  stock-grammar test 1/1 and counter stock VM tests 4/4 pass. Generator lint
  exits 0; existing CLI worker lint warnings remain outside this lane. The exact old counter and stride API tests remain.

The [raw/source/JVM/behavior receipt](proof/autoport-ordered-counter-results.json)
records the precise game, JDK and per-file classpath/archive SHA values,
original source/class identity, exact source candidate bytes, trace, and
refusal diagnostics. It is not a gameplay or package-fit claim by itself.

## Actual stock source packages

Using the authenticated official Sunrise stock tool and SDK pin
`814d486a73389a36d02a4e5b1e04e43edd13a439` and Rust 1.99.1, actual unified
`autoport-local-verified sunrise` stock check/build/fit succeeded for all five
new ordered cases: inclusive unit, inclusive stride, strict unit, strict
stride and max-int inclusive stride. All final source `.smod` files preserve
all nine unchanged original candidate members and add only actual stock
schema-3 uses.json (29 API items each). The
stock exact-fit command was independently invoked again and returned 0; no
intermediate private staging remained, the no-overwrite gate refused, and no
binary is included. Official raw fit for the inclusive case returns exit 2
on **both** targets, due to missing generated uses metadata. See
[Sunrise stock proof](proof/autoport-ordered-counter-stock-sunrise-results.json)
and [the verified stock artifacts](../artifacts/autoport-ordered-counter/README.md).

Reproduce with the actual pinned SDK setup described in
[AUTOPORT-STRIDE.md](AUTOPORT-STRIDE.md). Build `generator.main`,
`hopper.apps.network.main` and `hopper.cli.main` with pinned Blood. Provide
`converter/own_oracle.rs` built against the unchanged original Rust core,
actual Java 25.0.2 JDK and verified game/Fabric classpath directory matching
`qa/autoport-wave2/` receipts. Run `proof/autoport_ordered_certified.py` with
`--generator`, `--cli`, `--exporter`, `--oracle`, `--old-generator`,
`--library`, `--jdk`, `--api-root`, `--work` (fresh directory), `--report`.
Use the identical work directory and real `--stock-tool ABSOLUTE_TOOL`
`--target sunrise|horizon --case at-least-stride --case greater-stride` for
actual stock verification. No hidden Rust converter fallback is used.

### Actual Horizon inclusive and strict stock outcomes

The same real unified route, authenticated official Horizon stock binary built
from exact SDK source pin `b7fad5b4222906033b3a3621924169e9256b1eee` and exact
Rust 1.99.1, passed actual host and wasm checks, stock native build and
pinned package fit for the **at-least-stride** case. The official source-only
`.hmod` is 10,253 bytes, SHA-256
`003df88c9b72289b5284163f5eaa7dd8ae3cfca21c2baa6870ed3875208daaf2`.
All nine candidate members remained byte-identical; the stock output adds
only its actual Cargo.lock and schema-1 uses.json with 27 API items. The
separate official exact-build fit returned 0; no-overwrite and private
staging cleanup were verified. The separate **greater-stride** case also passed all actual host/wasm source
checks, native stock build and independently repeated exact fit (exit 0). Its
source-only `.hmod` is 10,249 bytes, SHA-256
`84a7d98405ac7aa7f24e4b620bbaf9548ce06d8c716527f016e4ea93681b90f2`, with
all nine candidate files unchanged and actual Cargo.lock / schema-1 uses.json
(27 API items). The three remaining Horizon cases retain exact whole-source,
JVM and Rust recording evidence but were not separately stock-built in this
run. No linked binary is included and there is no gameplay claim.

See [Horizon stock receipt](proof/autoport-ordered-counter-stock-horizon-results.json)
and the actual source-only [inclusive `.hmod`](../artifacts/autoport-ordered-counter/at-least-stride.hmod)
and [strict `.hmod`](../artifacts/autoport-ordered-counter/greater-stride.hmod).
