# Focused listener and state hardening

This seventh native Blood converter slice closes a common ownership gap rather
than adding an unverified broad API: a uniquely owned primitive field now
survives a tick write followed by an admitted HUD read. The preceding global
preflight is extended to the exact already-known Fabric lifecycle, chat,
networking, HUD and NeoForge event shapes, including precise HUD registry
layers (with Horizon/Sunrise layer differences). The discovery path and actual
HUD registration translator use the same shape helper.

Known direct NeoForge bus listeners and exact private annotated methods may
participate in the supplied-source ownership proof. A private method also
annotated and directly registered, or otherwise observed at additional lexical
call sites, is deliberately not judged exclusive. An unsupported write in a
read-only render hook prevents shared state from being emitted in any hook.
These are whole-supplied-source proofs; omitted external invocations or JVM
reflection are not guaranteed absent.

Two concrete registration hardening fixes prevent erroneous executable output:
the exact known event receiver cannot be a detected shadowed lexical object,
and an explicit NeoForge event-class argument must agree with any independently
resolved typed listener. Both unresolved combinations stay inactive. A
library-only method reference with a simple nonprimitive return type can now be
resolved for TODO retention only, not executable fallback behavior.

## Verified results

- Blood 0.0.29: **108/108 VM tests and 108/108 optimized native tests**.
- Actual pinned Rust CLI and direct core (including settings/Sunrise/variables):
  **8/12 new cases exact**, with both original oracles agreeing on shared
  projections in all twelve.
- **7/7 generated Rust event-state fragments independently compiled and executed**
  using actual Rust 1.101.0 and minimal local host stubs. Runtime assertions
  cover shared tick/HUD toggles, lifecycle initialization/reset, Horizon and
  Sunrise HUD layers, NeoForge tick/render/state and flow-return behavior.
- Previous actual-executable baseline, event, ownership/copy, and flow
  corpora remain 17/21, 20/27, 17/22 + 11/11, and 19/46 exact respectively.
- Lint has only existing-style manual-loop advice and **zero warnings**.

All four nonexact new cases are intentional conservative divergences:
a read-only render mutation rolls back all shared state; uncertain duplicate
annotation/registration state remains unconverted; a shadowed receiver is not
treated as an official registration; and a mismatched explicit NeoForge event
type cannot execute the callback. The eight exact cases include ordinary
Fabric lifecycle/tick/HUD/chat sharing, HUD target layer separation, private
NeoForge annotated/reference state, and library-only nonprimitive result
retention.

The Rust oracle is the existing public-core own_oracle.rs adapter from the
preceding ownership slice, using the pinned upstream Hopper checkout. The new
hardening_differential.py drives native Blood, actual Rust CLI and direct
Rust core. hardening_generated_rust.py compiles/runs emitted bodies and
declarations against local Rust stub host APIs; no SDK ABI/game execution is
claimed.

## Function-level evidence ledger

SYMBOL-EVIDENCE.tsv records **123 unique precisely located original Rust
declarations**, one per row, across registration/Mixin/key discovery,
configuration, commands, primitive state, own method reference/class identity,
versioned Java copies, and bounded event body flow. Every path and line anchor
was checked against the actual pinned source. Each row has one primary Blood
counterpart (or none), explicit evidence file/case, limited status and
boundary. partial_verified means an actual bounded behavior has a relevant
executed test or differential observation, not that the complete original
declaration is equivalent. not_claimed identifies paths with no established
matching implementation in these slices; unsupported identifies a known
remaining gap, such as arbitrary NeoForge ConfigSpec holder discovery.

The ledger deliberately does not count broad expression helper, general class
writer, actual remote port flow or generator internals as completed by this
slice. Other independent evidence can be merged by original source path and
line; do not sum rows as percentages of the whole project.

## Reproduction and integration

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native --release
blood build converter.main --release -o /tmp/hopper-converter
python3 hardening_differential.py --rust /path/to/hopper --blood /tmp/hopper-converter --oracle /path/to/hopper-own-oracle --upstream /path/to/pinned/hopper
python3 hardening_generated_rust.py --rustc /path/to/rustc --report hardening-differential-results.json
```

Use one compiler job when sharing the environment. The minimal
hardening-hooks.patch modifies only the two event-discovery blocks in
converter.blood, and was dry-run checked against the current merged
integration snapshot with rich expression/class/CLI wiring. Replace the
unchanged-from-flow baseline event_refs.blood and own_state.blood with
this slice's versions and add hardening_tests.blood. No overlapping
expression, class writer or CLI wrapper edits are included.

The separate private rebase of the previous flow slice was also verified:
full integrated Blood workspace check passed and its optimized native test
run passed **433/433** with expression/class/CLI wiring present. That run
used the earlier integrated snapshot, not the new seventh code; revalidate
the final integrated checkpoint separately.

No network, game launch or remote publication was performed.
