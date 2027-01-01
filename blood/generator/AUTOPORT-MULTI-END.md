# Certified ordered multiple END_CLIENT_TICK callbacks

The independent complete-only certificate
`strict_fabric_ordered_multi_end_guarded_literal_chat_v1` admits a bounded
group of 2..4 direct stateless Fabric `END_CLIENT_TICK` registrations in one
final client initializer, each with exactly one early null-player return and
1..16 plain ASCII literal chat calls (including empty strings). Every callback
has an independently resolved registration AST node, exact source owner,
matching full JVM body, and a distinct JDK bootstrap/method. Identical lambda
bodies compiled by JDK25 into one deduplicated synthetic method/bootstrap are
currently **refused**, not guessed. No keys, fields, dependencies, additional
callbacks/declarations, custom event phases, resources, exception semantics,
capture, arbitrary side effects or mixed START/END groups are admitted.

## Listener-local returns and ordered dispatch

Fabric's publisher-verified lifecycle and base source archives for both
pinned game versions document END at the Minecraft tick RETURN injection;
the event factory selects the void INVOKE_ALL dispatch, ordinary register
appends to DEFAULT_PHASE and traverses listeners in order. The independently
authenticated SDK surfaces and API-source archives name the client-side native
`client_tick_post` listen hook as END's Fabric counterpart; the exact pinned
runtime sources call native post after the target client tick body. See the
[actual event contract receipt](proof/autoport-multi-event-contract.json).
This evidence concerns only the intramod source-registration group; arbitrary
intermod event ordering, exceptions, game runtime or network/UI effects
are not certified.

The separate lexical recognizer and pinned Java AST coverage account for the
whole source, source path, owner, exact per-listener body/message order and
registration AST node IDs. The independent class layout parser and symbolic
JVM decoder account for every constructor, initializer, distinct lambda,
branch/instruction, stack-map layout and class attribute, exact END event and
SAM/implementation descriptors, exact registration sequence, bootstrap number
and target method handle. Changing an early listener's return or aliasing a
different listener bootstrap is not admitted even if the JAR has the same
static mapping inventory or all new hashes are coherent.

Both the old local converter and the native semantic graph must return all
ordered raw HookBlocks with exact expected bodies and no missing, kept,
unaccounted state or class material. Every registration is additionally linked
to its precise certified source AST reference. The native semantic graph's
actual dispatch and Sunrise projection must equal an independently reconstructed
dispatch, retaining one guard read per callback and scoping early return
to that callback. For nonfinal listeners the generated source uses
`'listener0: { ... break 'listener0; ... }`, then the next listener continues;
only the final listener can return from the target hook itself. The original
Rust converter's independently obtained raw blocks must also reconstruct
the exact published body.

The strict stock grammar independently checks the profile label, event/hook,
owner, count and ordered labels, null guards and exact chat grammar. Successful
stock uses metadata must contain the exact post hook and no pre hook. Other
strict START, END, key, window, typed and stateful profiles are unchanged.

## Actual source/JVM/behavior proof

- 6/6 real native generator and front-end raw candidates byte-identical:
  actual 2, 3, and 4 ordered listeners for both target pins; the four-listener
  fixture has 16 final chat messages including one empty literal. The
  prior producer rejected all six new candidates.
- All six complete emitted dispatches match the unchanged original Hopper
  Rust converter's raw ordered HookBlocks after independently reconstructing
  the early-return scope. 370 whole recording trace lines match the exact
  actual OpenJDK 25.0.2 Java class (major 69) against Rust 1.99.1 compiled
  emitted hook bodies, over all-present, all-absent, alternating and independent
  listener availability patterns. First absent / subsequent present continues
  subsequent listeners; final absent does not suppress prior listeners.
  Java source was compiled with the exact independently verified official
  Minecraft/Fabric classpath before any recording doubles were compiled.
  The same original class bytes then execute against recording doubles;
  neither harness is an actual game runtime.
- 22/22 coherent rehashed source/JVM negative controls refuse with no package;
  mixed START, reordered source, inverted/null guard, extra effect, wrong
  original JVM message/guard (both callbacks), duplicate executable method,
  duplicate invokedynamic bootstrap, swapped implementation handle, and
  actual JDK25 identical-body deduplication on both targets.
- 20/20 stock grammar negatives refuse before invoking the compiler marker:
  wrong certificate/body, global early return, wrong labels, pre-vs-post
  hook/event, inverted guard, extra operation, count or source owner.
- 34/34 previous START/END, ordered comparisons and positive-stride raw
  source candidates reproduced byte-for-byte through the new real CLI/producer.
  Previous committed source-only stock packages were not changed.
- Isolated Blood 0.0.29 generator and CLI compiler check, native Java coverage
  28/28, focused lexical-dispatch 1/1 and stock grammar 1/1, and actual release
  generator, CLI and analysis exporter build passed.

[Full source/JVM/trace and prior-profile receipt](proof/autoport-multi-end-results.json).
Actual original JAR, source archive and independently supplied capture digests,
exact compiled classpath, compiled class hash, emitted raw candidate hash and
no-overwrite checks are recorded. The original authored Java is synthetic MIT
test code; local trusted source captures do not establish live publication.

Reproduce via actual Blood 0.0.29 release builds of `generator.main`,
`hopper.apps.network.main`, `hopper.cli.main`; the original Hopper Rust oracle
driver `converter/own_oracle.rs`; official JDK25 and classpath from
`qa/autoport-wave2/` verified receipts. Run
`proof/autoport_multi_certified.py --generator PATH --cli PATH --exporter PATH
--oracle PATH --old-generator PATH --library PATH --jdk PATH --api-root PATH
--rustc ABSOLUTE_RUST_1_99_1 --work FRESH_DIR --report REPORT`.
Optional `--legacy-root PATH` replays previously generated wave 10/11/12
fixture work directories without modifying them.
Run real stock proof afterwards in the same fixture directory with
`--stock-tool ABSOLUTE_OFFICIAL_TOOL --target horizon|sunrise --case multi-three`
(or additional positive cases multi-two and multi-four), using the verified
toolchain and SDK setup documented in [the stride proof](AUTOPORT-STRIDE.md).

## Actual stock package proof

The publisher-authenticated Sunrise stock tool and exact Rust 1.99.1 (SDK
`814d486a73389a36d02a4e5b1e04e43edd13a439`) ran actual unified
`autoport-local-verified sunrise` source check, stock build and a separate
exact-build official check for all three positive fixtures. Final source-only
`.smod` archives are 7,078, 7,104 and 7,160 bytes. Each preserves all nine
original source/notice entries byte-for-byte, adds only actual stock-generated
schema-3 uses.json (27 items, exact post-only hook), has official fit exit 0,
and no overwrite/private staging leak or compiled binary. Both official tools
refused the raw candidates without generated uses (exit 2); raw extensions
alone are not stock verification.

[Actual Sunrise stock fit receipt](proof/autoport-multi-end-stock-sunrise-results.json)
and [source-only artifacts](../artifacts/autoport-multi-end/README.md).

The authenticated, unmodified pinned Horizon stock tool (SDK
`b7fad5b4222906033b3a3621924169e9256b1eee`) and exact Rust 1.99.1 also passed
actual host and wasm source checks, real source-package stock build and
separately repeated official exact-build fit of the **multi-three** fixture.
Its source-only `.hmod` is 9,911 bytes, SHA-256
`aafce4bdae2c506ba7ccd5f56438cdda5cbe74218963fc0d32142ae6d2f2994b`.
All nine original candidate members are byte-identical;
only actual stock Cargo.lock and schema-1 uses.json (26 API items,
exact post-only hook) were added. Fit exit 0, no overwrite or private
staging leak, no compiled binary. Other Horizon multi-listener cases are
whole-source/JVM/native-behavior proven but were not separately stock built
in this run.

[Actual Horizon stock fit receipt](proof/autoport-multi-end-stock-horizon-results.json)
and [source-only Horizon .hmod](../artifacts/autoport-multi-end/multi-three.hmod).
Player launcher still compiles ordinary Rust. No gameplay or registry release
claim.
