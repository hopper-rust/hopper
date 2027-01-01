# Certified typed static i32 tick counter

This complete-only profile adds one private static Java int32 counter to
the verified Fabric client-tick pipeline. The static state is preserved,
not replaced by a handwritten per-fixture Rust body. It is the first
production profile reconciled against both independent source operation
coverage and the semantic graph's reusable typed expression/statement
arenas.

## Exact admitted source family

```java
package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;

public final class Main implements ClientModInitializer {
    private static int ticks = 0;

    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            ticks++;
            if (ticks == 3) {
                client.player.sendSystemMessage(Component.literal("Autoport counter"));
                ticks = 0;
            }
        });
    }
}
```

The fixture is synthetic MIT source compiled by publisher-verified JDK25
against actual official Minecraft 26.3/26.4.1 and Fabric API binaries,
then executed against separate recording doubles (not shipped inside the
original JAR). The source requires one exact private static int field
initialized to zero, one zero-capture client-tick registration, a player
presence guard before any state mutation, exact postfix increment, an
integer equality comparison against a canonical positive decimal i32
threshold (1 through 2,147,483,647), 1–16 ordered plain literal local chat
calls, then exact zero reset. Safe field/class/parameter identifiers
may vary within the independently certified names and source paths.

No instance state, another field, volatile/multiple thread access,
extra initializer, callbacks, arbitrary Java arithmetic, non-equality
conditions, helper file, extra statements, mixins or functional assets
are silently admitted by this strict profile. The broader typed
classifier is reusable for future profiles but does not by itself issue
a complete certificate.

## Three-way independent evidence

1. The native Java AST typed source classifier accounts for the entire
   actual source and stable source node IDs. Its strict counter certificate
   records the declaration and owner, the exact registration/body,
   field id, initializer, threshold, reset, an ordered operation tree,
   literal messages and source fingerprints.
2. Independently parse the original executable class. Verify the
   entire private static int field, no attributes, exactly four
   executable methods: constructor, onInitializeClient, synthetic static
   callback and class initializer. The class initializer writes exact
   zero. Registration's bootstrap is exact static LambdaMetafactory
   binding. The callback is an exact early-return branch, getstatic,
   constant1, Java iadd, putstatic, getstatic, exact threshold constant,
   if_icmpne to final return, complete ordered literal sends, zero putstatic
   reset, and return. Every owner/name/descriptor and verifier frame
   is checked, including extended same_frame when necessary. Integer
   constant decoding recognizes iconst, signed bipush/sipush, and
   exact CONSTANT_Integer ldc/ldc_w; no guessed original value.
3. The semantic graph's indexed typed statement and expression arenas
   are reconciled recursively with independent source operation IDs and
   exact AST site/span claims. Field declaration, graph field ID,
   callback registration and body Ref, statement tree ordering, guard,
   typed int read/write, exact comparisons/literals and chat expressions
   must agree. Every graph statement/expression and independent source
   operation must be reached once; no dangling, cyclic, duplicated or
   omitted operation is allowed. The actual graph's produced declaration
   and hook lines must match both the typed source certificate's mapped
   operations and the independent local generic Blood converter
   projection (and the original Rust converter differential in the
   reproducible test).

The output uses the graph's actual emitted Rust:

```rust
use std::sync::atomic::{AtomicI32, Ordering::Relaxed};

static TICKS: AtomicI32 = AtomicI32::new(0);
// In the native client_tick_post hook:
if host.local_player().is_none() {
    return;
}
TICKS.fetch_add(1, Relaxed);
if TICKS.load(Relaxed) == 3 {
    let _ = host.chat_line(Text::literal("Autoport counter"));
    TICKS.store(0, Relaxed);
}
```

The field name in emitted Rust is the actual graph's safe uppercase
state symbol, not a hardcoded fixture identity. Rust `AtomicI32::fetch_add`
wraps int32 just like Java iadd, and the separate load preserves the
Java increment-then-read order. The narrow Java profile exposes the
field only to its single registered client callback. Both official
native target runtime sources confirm sequential client window tick
post dispatch. Their pinned `*-mod-host/src/native_libraries.rs` retains
native handles forever and `*-mod-vocab/src/runtime.rs` installs the mod
table once per process. Consequently this restricted module-static
state persists across ordinary world/instance changes within the
same process; no arbitrary thread race, plugin hot reload, classloader
replacement or game session equivalence is asserted. The target host
trace checks the local-player guard; no actual game launch is claimed.

## Package / offline provenance

The source candidate retains the same nine root entries, original and
source MIT notices and schema-1 certificate. Exact new certification
name `strict_fabric_static_i32_counter_guarded_literal_chat_v1`.
`complete:true` is only this restricted independent source/JVM/typed
graph proof; the generic graph's `complete:false` is preserved as
`converter_generic_complete:false`. `sdk_compilation_verified:false`
remains true-to-fact for the raw candidate. The actual stock pinned
SDK must build the raw project and add API-use evidence before
installation. The offline metadata capture origin, reported capture
hash (verified independently by the exporter/wrapper), and lack of live
remote lookup are explicit in NOTICE-Port.txt. The source generator
itself independently verifies original JAR and source ZIP, not the
capture bytes it never receives.

## Measured and reproducible

Use the frozen Blood 0.0.29 workspace and local native AST+typed semantic
packages; no new remote dependency lock or broad capability grants.

```sh
blood --frozen check generator --offline
blood --frozen build generator.main --release --offline -o ./hopper-generator
python generator/proof/autoport_counter_certified.py ./hopper-generator \
  STATEFUL_QA_DIR ORIGINAL_RUST_ORACLE OUTPUT_DIR --boundaries
```

The QA directory has actual official JDK25 fixture/source archives,
compiler manifests and class inspection under fixtures/ and
fixtures-boundaries/, plus actual trusted-local producer analyses and
independently hashed capture files under analyses/ and analyses-boundaries/.
The original Rust oracle links the unmodified Hopper Rust core.

- Actual compiler check/release native build succeeded; all existing
  34/34 VM and 34/34 native generator tests passed, lint no errors.
- **14/14 complete-only raw source candidates**: thresholds 3, 1,
  3 with three ordered messages, and JVM integer encoding boundaries
  127, 128, 32768, 2147483647; both pinned targets. Exact original Rust
  converter state declaration and hook lines, original MIT notices and
  local capture provenance.
- **44/44 adversarial rehashed source, executable JVM and no-overwrite
  refusals**, e.g. extra field/class/source, instance substitution,
  initializer/increment/equality/threshold/reset/guard/message/frame
  alteration. No incomplete package emitted as complete.
- Previous raw remote and local candidates remain exactly byte-identical:
  8 remote and 8 offline archives. Guard 2/16/1, key 4/38, cross-file
  2/38/4 authentic HUD refusals, local provenance 8/14 regressions all pass.
- The primary Java recording fixtures separately test multiple cycles,
  absent player no advance, second initializer/factory retaining shared
  static state, and **explicit test-only injection** of MAX_VALUE followed
  by wrapping MIN_VALUE. Normal positive-threshold state resets before
  overflow; injected states and boundary threshold−1 observations are
  not ordinary reachable behavior. Stock SDK package and unchanged-source
  runtime trace evidence are separate artifacts.

Measured exact raw archive SHA-256, including all eight boundary
candidates, is in proof/autoport-counter-results.json.

A separate [certified stride-counter profile](AUTOPORT-STRIDE.md) admits a
canonical positive `+= N` (2..2147483647), with independently matched JVM
operand and separate stock grammar. It does not weaken the postfix-unit
certificate or admit arbitrary additional operations.

The separate [signed ordered-counter profile](AUTOPORT-ORDERED-COUNTER.md)
admits exact `>=` and `>` positive literal thresholds, with verified signed
JVM complements and distinct stock certificate labels. The old equality-only
counter/stride APIs and byte-identical legacy candidate outputs are retained.
