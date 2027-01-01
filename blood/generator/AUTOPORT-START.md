# Certified single START_CLIENT_TICK guarded literal-chat callback

The separate complete-only certificate
`strict_fabric_start_guarded_literal_chat_v1` admits one stateless Fabric
`START_CLIENT_TICK` callback. It does not broaden the old END-only certificates
or authorize arbitrary pre/post events. The sole final client initializer has
exact Fabric/Minecraft imports, one direct `ClientTickEvents.START_CLIENT_TICK`
registration of a single untyped client lambda, exact early null-player
return, then 1..16 plain ASCII literal `sendSystemMessage(Component.literal(...))`
statements in source order. No additional declarations, fields, keys,
constructors, callbacks, resources, dependencies or side effects are admitted.
The key/stateful/cross-file END-only profiles are unchanged.

## Exact phase and independently certified identity

The source lexical and independent pinned Java AST recognizers account for
all source, including the exact START registration. Their class/path/message
identity must match. The original JAR symbolic JVM decoder matches exact
`getstatic ClientTickEvents.START_CLIENT_TICK`, invokedynamic name
`onStartTick`, its factory returning `ClientTickEvents$StartTick`, exact
LambdaMetafactory implementation/SAM descriptor `(Minecraft)V`, original
class/field/method/inner-class/attribute inventory, guard/return and messages.
It cannot substitute an END registration even if the remaining original code
or source text looks identical. Static required mapping rows must be exactly
the six certified rows, including START event and START callback (not END).
The native semantic graph/unchanged original converter must both identify
`client_tick_pre` and the exact same guarded-message Rust body. Target Rust
uses `ClientTickPreEvent` and `Hooks::client_tick_pre` (not the post hook).
The stock grammar binds the new START certificate to the exact pre-hook and
event signature, body/count and source owner/path, and requires the actual
official generated `hook:client_tick_pre` use entry with no post-hook entry.
The old END candidate grammar cannot admit the START source body.

Both Fabric lifecycle source JARs from the pinned API receipts (26.3 and
26.4.1) were independently re-fetched and checked against their SHA-1 and
SHA-256. Their client event declaration and mixin identify START at the head
of the original Minecraft client tick. Both exact publisher-authenticated
signed SDK `surface.json` and `api-source.tar.xz` identify `client_tick_pre`
as the client-side listen counterpart of `ClientTickEvents.START_CLIENT_TICK`;
their exact pinned public runtime sources independently invoke native pre
before the conditional tick body and native post afterward. See the
[event-contract receipt](proof/autoport-start-event-contract.json). This
is target SDK phase/ABI evidence, not an assertion of full in-game timing,
network/UI behavior or gameplay compatibility.

## Actual official classpath / source / JVM / behavior proof

`proof/autoport_start_certified.py` compiles authored MIT Java with actual
OpenJDK 25.0.2 class major 69 against the independently receipt-verified
official Minecraft/Fabric API classpaths for both pinned game versions.
The original authored compilation classpath contains no recording doubles.
Separate recording doubles are compiled only afterward and run the exact
original class/JAR bytes. The Java runtime records distinct START and END
registration counts and phases of each synthetic tick. Player presence can
change between the pre and post phase; empty and multiple ordered messages
are included. The actual emitted Rust hook body is independently compiled
and executed at its emitted phase against recording doubles with exact
Rust 1.99.1. This records phase-specific guard/chat behavior in the harness,
not the actual Minecraft/target SDK runtime or gameplay.

- 10/10 actual generator/front raw candidates byte-identical (six new START
  cases: one, multiple, and maximum 16 messages including 256-byte boundary,
  each for both target pins; four legacy END cases byte-identical to the prior
  generator). All six new START cases refuse on the prior producer. An
  additional 18 prior stateful raw stride/ordered candidates (both targets)
  reproduced byte-for-byte through the new real frontend/producer; the
  previously committed official stock artifact directories are unchanged.
- The actual source/JVM scan inventory has exactly the expected START or END
  six mapping entries. Every emitted Rust hook and statement matches the
  unchanged original Hopper Rust converter. 562 complete recording trace
  lines match the actual official-classpath Java and exact Rust body, across
  both phases and targets, including absence/presence changes during tick.
- 18/18 coherent rehashed source/JVM adversarial fixtures refuse with no
  package, including wrong event, extra callback, wrong SAM, guard/message
  mutation, and forged static START mapping with a real original END JVM
  (rejected by the independent JVM decoder).
- 18/18 modified stock-source archives refuse before invoking a negative-test
  compiler marker, including START/END certificate/body/event swaps, guard,
  count, owner and Cargo build-script mutations. No mock is a positive port.
- Blood 0.0.29 isolated generator and CLI check, full native coverage 27/27,
  native lexical and stock grammar focused tests 1/1 each, actual native
  generator, CLI and exporter release builds all passed.

The [source/JVM/phase proof](proof/autoport-start-results.json) records the
exact source/classpath/JAR/capture hashes, candidate bytes, legacy byte
regressions, phase traces, and refusal diagnostics. Raw candidate extensions
are not package-fit evidence. The actual unified `autoport-local-verified`
command uses only independently certified source/JVM and then the verified
real official stock tool to publish source-only packages.

Reproduction: build `generator.main`, `hopper.apps.network.main`,
`hopper.cli.main` with Blood 0.0.29. Use the original Rust core converter
oracle driver `converter/own_oracle.rs`, official JDK25 and exact target API
classpath matching `qa/autoport-wave2/` published receipts. Run
`proof/autoport_start_certified.py --generator PATH --cli PATH --exporter PATH
--oracle PATH --old-generator PATH --library PATH --jdk PATH --api-root PATH
--rustc ABSOLUTE_RUST_1_99_1 --work FRESH_DIR --report REPORT`.
Actual stock proof uses the same work directory and separately
`--stock-tool ABSOLUTE_OFFICIAL_TOOL --target horizon|sunrise --case start-multi`
(and any other listed fixture). Use the publisher-authenticated SDK and exact
Rust 1.99.1 environment as documented in [the stride proof](AUTOPORT-STRIDE.md).

## Actual Sunrise stock verification

The authenticated official Sunrise SDK/tool (pinned commit
`814d486a73389a36d02a4e5b1e04e43edd13a439`) and exact Rust 1.99.1 ran actual
native unified `autoport-local-verified sunrise` source check, stock build,
and independent exact official fit for all three START fixtures
(one/multi/max message counts). Final source `.smod` files are 7,079, 7,089,
and 7,134 bytes; each preserves all nine original candidate payloads and adds
only official stock-generated schema-3 uses.json (27 API items, exact
`hook:client_tick_pre` present and `hook:client_tick_post` absent). Each
official fit returned 0; no overwrite or private staging leak, no compiled
binary. Actual raw-candidate official fit returned exit 2 on both targets
(missing generated use metadata). See [actual stock proof](proof/autoport-start-stock-sunrise-results.json)
and [the actual source-only artifacts](../artifacts/autoport-start/README.md).

## Actual Horizon stock verification

The authenticated, unmodified pinned official Horizon stock binary from
`b7fad5b4222906033b3a3621924169e9256b1eee` and exact Rust 1.99.1 passed actual
host and wasm source checks, native stock build and independently repeated
exact-build fit of the **start-multi** fixture through the real native unified
`autoport-local-verified horizon` route. Its source-only `.hmod` is 9,886 bytes,
SHA-256 `70c412619a48206a2df0d89e3e7be3230651ae39e0e9ba1d85f02b1938db0247`.
All nine candidate source/notice files are byte-identical; the stock package
adds only its actual Cargo.lock and schema-1 uses.json (26 API items, exact
`hook:client_tick_pre` present and post hook absent). Independent official fit
exit 0, no overwrite and private staging cleanup verified. The other two
Horizon START cases are whole-source/JVM/front/behavior proven but were not
separately Horizon stock-built in this run. The source-only package contains
no linked executable; there is no in-game or registry-signing claim.

[Actual Horizon stock proof](proof/autoport-start-stock-horizon-results.json)
and [real source-only START `.hmod`](../artifacts/autoport-start/start-multi.hmod).
