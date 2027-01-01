# Certified typed static i32 local/boolean window

A complete-only extension of the static counter profile now handles two
local declarations, wrapping int32 addition, short-circuit boolean
comparisons and an ordered if/else. It uses the actual native semantic
graph emitter with reusable typed expression and statement arenas, not
a handwritten Rust replacement.

## Exact source family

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
            int next = ticks + 1;
            boolean reached = next >= 3 && next <= 5;
            if (reached) {
                client.player.sendSystemMessage(Component.literal("Autoport typed"));
                ticks = 0;
            } else {
                ticks = next;
            }
        });
    }
}
```

The independently certified identifiers, positive canonical decimal i32
lower/upper bounds (low <= high, high <= 2147483647), and 1–16 ordered
literal chat messages may vary. Exact one static private int field
initialized to zero and two initialized local declarations only.
No instance fields, extra declarations/callbacks, other arithmetic,
arbitrary condition expression, extra code/files/resources, mixins,
or unsupported profile can silently use this route. The wider general
typed classifier and graph IR are reusable; their broader classification
or statement counters alone do not grant production completeness.
The original fixtures are synthetic MIT Java compiled by actual
publisher-verified JDK25 against the pinned official Minecraft and
Fabric API binaries for both targets. The actual original classfiles
are executed separately with controlled recording doubles, not
Minecraft gameplay.

## Independent CFG, local state and graph evidence

- The exact Java native AST source profile classifies all source
  expressions, statements, scopes, local declarations, state field
  identity and full coverage. The strict window gate proves one
  guard, wrapping add, local int declaration, local bool using
  short-circuit inclusive window, then ordered chat+zero reset,
  else exact next-state store.
- The original JVM class verifier shares the existing static i32 class
  inventory with the counter profile. The reusable Code reader retains
  the independent root bytecode-layout decode (instruction boundaries,
  explicit CFG edges and no unreachable executable instructions),
  exact stack/local inventory, no exception handlers and preserved
  method attributes whitelist. On top of it, the window bytecode
  verifier proves **every executable opcode**: static initialization,
  no-capture Event.register bootstrap, early null guard, getstatic/iadd,
  istore_1/iload_1, exact lower and upper integer constants,
  short-circuit if_icmplt and if_icmpgt to the same false branch,
  exact boolean materialization with goto join, istore_2/iload_2,
  ifeq true/else split, literal chat/reset vs exact iload_1 static store.
  Every branch target is calculated from actual instruction positions,
  not hardcoded fixture offsets. All five original StackMapTable
  frames have the exact offsets and int verification types: post-guard
  same frame, append int local, one-stack-int boolean join, append
  boolean-as-int local at else, final same frame. No Java class loading
  or arbitrary executable JVM invocation occurs inside Hopper.
- Source and graph typed arenas recursively reconcile exact
  expression/statement AST refs, op/type/constant/argument ordering,
  independent declaration owner and scope identities, graph binding IDs
  and visible spans, state field IDs, both branch sequences and callback
  registration/body Ref. Every source and graph statement/expression
  must be visited exactly once. The independently classified state
  read is after the guard; the two stores are under mutually exclusive
  then/else guards. The actual graph's emitted Rust body and module
  static declaration must also match exact certified Java wrapping
  arithmetic, short-circuit and state effect sequence.

The actual typed graph emits Rust using a static AtomicI32 initialized
to zero, a guarded client_tick_post callback, a wrapping local integer
addition, a local boolean short-circuit range test, and the ordered
then/else stores. This is an intentional improvement over the previous
generic Blood converter, which emits TODOs for this shape (2/5 converted
statements in the actual fixtures), and the original Rust converter,
which emitted a bare `TICKS.load(Relaxed) + 1` and can panic on injected
overflow in a debug build. The old Rust converter's state declaration
and statement counts match; its Rust text is **not** claimed exact.
The new graph uses `.wrapping_add(1)` so Java i32 overflow semantics
are independent of Rust build profile. Actual typed graph debug Rust
and the original recorded JVM traces match. Normal positive-threshold
behavior and explicitly instrumented state/overflow cases are reported
separately.

Both pinned native SDKs run the client-window tick callback sequentially,
with native module-static state retained while the native library stays
loaded in the game process. Static AtomicI32 uses Relaxed order for this
single callback and preserves the Java process-static state in the tested
scope. No arbitrary concurrent path or hot-reload equivalence claimed.

## Source candidate and provenance

The same nine root archive members and schema-1 certificate are retained.
New certification:
`strict_fabric_static_i32_local_window_guarded_literal_chat_v1`.
Source SHA-512, original JAR SHA-512, offline metadata capture report and
exact original/source MIT notices remain checked and recorded. Raw
`sdk_compilation_verified:false`; build extracted Rust with the stock
pinned SDK to add actual API-use evidence. No native binary or gameplay
claimed by the raw candidate.

## Measured proof

Use frozen Blood 0.0.29, local Java AST and semantic packages.

```sh
blood --frozen check generator --offline
blood --frozen build generator.main --release --offline -o ./hopper-generator
python generator/proof/autoport_window_certified.py ./hopper-generator \
  TYPED_QA_DIR SEMANTIC_CLI ORIGINAL_RUST_ORACLE HISTORICAL_BLOOD_CLI OUTPUT_DIR
```

The fixture directories contain real official-API JDK25 original class
bytes, source ZIP, independently recorded SHA-512s and native trusted-local
analysis with captured metadata. The original Rust oracle is compiled
from the original Hopper core, not from the new typed graph.

- Actual compiler check and release build PASS; existing 34/34 VM
  and 34/34 native generator tests passed; no lint errors.
- Actual native generator **4/4 raw complete-only source candidates**,
  single and three message source for both pinned targets. Exact emitted
  typed graph hook+state declaration, counts 8 and 10, exact original
  license bytes and offline capture marker.
- **56/56 independent rehashed source/JVM negatives or no-replacement
  guards**. These cover changed local declarations, comparison bounds,
  short-circuit operator, else store, state declaration, hidden source,
  original JVM local slot, wrapping arithmetic opcode, lower/upper
  conditions, exact branch target, boolean materialization, then/else
  control flow, reset, original literal, exact verifier frame type,
  offset and count. No complete artifact on a refused case.
- All previous remote/offline guard/key/cross-file and counter
  candidates remain byte-identical (8 remote, 8 offline, 14 counter).
  All historical negative tests pass; independent structural decoder
  now rejects the malformed historic key interior branch even earlier,
  with an exact stronger diagnostic.
- **4/4 unchanged emitted source archives** compile and run through
  the signed real SDK registrar/factory/client dispatcher against
  recording host doubles, matching all 272 controlled original JVM
  trace events (single 63 and multi 73 events on each target).
  Explicit range-edge tests (next2 false, 3 true, 5 true, 6 false),
  else persistence, absent player, second factory and instrumented
  MAX→MIN wrap matched. The only warnings were unused Rust local
  mutability; no compilation/runtime errors or gameplay claim.

Raw source candidate SHA-256:
- typed Horizon: `95b79d6714445a72c5b89df6e176f34d84d883cecff617524b4f9c06e8289ba7`
- typed Sunrise: `05a9c235db0648bacf66f579205272063b58b29c085ecdfcb2d20f873d12f004`
- typed-multi Horizon: `79d0534f619a3bde5855d9f8e1a7c862a6a9e93a540731ed1b0414a5109097a4`
- typed-multi Sunrise: `4a6aeabdb0177ed5a7fbc9ed9f6929c704360d73d225bf8f5b1e59f21c2f73d8`

Actual stock SDK build/fit outputs are separate proof artifacts, not
implied by these raw hashes.
