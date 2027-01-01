# Certified cross-file static Fabric tick callback

The native generator now has a separate two-source-class complete-only
profile for a Fabric client initializer which registers a static helper
method reference. It extends the restricted single-file guarded-chat
and modern SDL keyboard profiles without broadening them.

## Exact accepted source shape

```java
package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import demo.util.Helper;
public final class Main implements ClientModInitializer {
    @Override public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(Helper::tick);
    }
}
```

```java
package demo.util;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;
public final class Helper {
    public static void tick(Minecraft client) {
        if (client.player == null) return;
        client.player.sendSystemMessage(Component.literal("Autoport cross-file"));
    }
}
```

The synthetic MIT fixture is compiled by publisher-verified OpenJDK 25
against actual pinned official Minecraft 26.3 and 26.4.1 client and Fabric API
binaries, producing byte-identical JAR/source archives for both. The exact
compiled classes subsequently execute against separate controlled
recording doubles. They are not production project listings or proof of
Minecraft gameplay. No API doubles are packaged in the original JAR.

Top-level class, package, helper method and callback parameter identifiers
can vary only within the strict source recognition and exact path/type
identity requirements. The helper must have 1–16 unescaped printable ASCII
literal messages, exact null-player guard, no additional methods/fields,
initializers, classes, annotations, resources, code or unsupported
dependencies. The original Fabric metadata must point to the certified
entrypoint and include the pinned target game. Exactly two original
executable class members and two source files are admitted, with canonical
MIT notices and exact archive metadata.

## Independent whole-source, executable and graph proof

- Native Java AST certificate `certify_fabric_static_tick` accounts for
  every node, field, leaf span, whole file fingerprint and registration.
  It recognizes the exact cross-file helper declaration, imported owner
  and method reference. Syntax recovery, source ambiguity, extra files
  and undeclared behavior are inadmissible.
- `certify_static_tick_classes` independently resolves the original
  class-file constant pool for both classes. It verifies class flags,
  interfaces/no fields, exactly two methods per class, both implicit
  constructors, complete entry initializer instruction sequence,
  `Event.register(Object)`, zero-capture invokedynamic SAM
  `onEndTick(Minecraft)`, exact LambdaMetafactory static handle to the
  certified helper method and descriptor, and all helper instructions,
  early-return branch, verifier frame and ordered string literals. No
  bytecode is loaded/executed by Hopper. This is a strict classfile
  pattern recognizer, not a general JVM verifier.
- The actual local semantic graph emitter now resolves independently the
  exact installer owner/method, callback owner/file/method and client
  tick roles. The graph registration's file/node Ref must equal the
  unique independently claimed AST registration method_invocation, not
  an inferred index or merely matching method names. The actual graph
  callback's hook lines must exactly equal all certified guard/message
  operations, with no extra hooks, keys, resource or semantic gaps.
  The original Rust Hopper converter is a separate differential oracle;
  it must agree on the complete hook body and counts in the test fixture.

The actual graph's body is emitted as ordinary native Rust
`Hooks::client_tick_post` on Horizon and Sunrise, retaining the guarded
early return and literal chat calls. The generic semantic emitter's
`complete:false` remains preserved as `converter_generic_complete:false`;
only this restricted independent source+JVM+graph certificate issues
`complete:true`. Certificate schema remains 1 and profile name is
`strict_fabric_static_methodref_guarded_literal_chat_v1`.
`source_files` lists both verified paths; `source_class` is the exact
entrypoint class. Raw output remains a stock-SDK **source candidate**,
`sdk_compilation_verified:false`, not a ready-to-install mod. Extract it
as a normal Rust SDK project and use the stock pinned SDK build to add
real API-use evidence.

## HUD remains explicitly refused as a complete two-file profile

Official original ARMOR_BAR render ordering does not match either pinned
native engine: Horizon combines health, armor, food and air in one pass;
Sunrise reverses the source armor/heart relative order, and its slot
visibility differs. HOTBAR also differs in 26.4.1 relative to status rows
and spectator dispatch. A CROSSHAIR registration can retain a named
target layer and F1 condition with the documented custom-layer APIs, and
the separate semantic graph can emit literal rectangle geometry, but
full render-phase, visibility and cross-mod equivalence is not certified
in this production profile. It is deliberately refused, not silently
lowered to an approximate post event or advertised as a complete package.
An incomplete source starter or graph analysis is separate, not a
working mod. Actual authenticated ARMOR and CROSSHAIR two-source exports
for both games are negative native generator cases.

## Reproduce

Use the Blood 0.0.29 frozen workspace, the local approved native parser
and semantic package dependencies (`allow_ffi:true`; no new remote lock
entries or broad capability grants). The certificate's parser capability
is scoped to `autoport-source` in the native generator.

```sh
blood --frozen check generator --offline
blood --frozen build generator.main --release --offline -o ./hopper-generator
python generator/proof/autoport_static_tick_certified.py ./hopper-generator \
  QA_DIR ORIGINAL_RUST_ORACLE OUTPUT_DIR
```

The QA directory contains the official `fixtures-cross-tick/cross-tick/<game>`
fixture JAR, source ZIP, independently recorded digest/compiler manifest
and original class inspection; authentic native exporter
`analyses-cross/cross-tick-<game>.zip`; and the corresponding actual HUD
negative fixtures and analysis exports. The original Rust oracle links
`blood/converter/own_oracle.rs` against the unmodified Hopper Rust core.

The native proof independently checks original JAR/source/class digests,
MIT notices, graph callback, exact original Rust oracle hook body, and
deliberately rehashes adversarial original/source payloads. It verifies no
complete artifact on every explicit refusal, including changed static
method-reference target name/class, changed SAM, extra helper method or
class, inverted guard, malformed verifier frame, changed literal, omitted
mapping, wrong trusted digest, and existing-output preservation.

### Measured exact proof

- Native compiler check and release build PASS; existing 34 generator
  tests pass on VM and native engines. The independent AST test suite
  reports 198/198 nodes for both actual source inputs (99 per file).
- Final v2 exact AST registration Ref comparison and actual native
  source-candidate CLI **2/2 positive, 38/38 negative/no-replace,
  4/4 authentic HUD refusals**. Original Rust converter hook body
  and statement counters (3/3) exactly equal both emitted target bodies.
- Both prior guarded-chat candidates and all four prior SDL key source
  candidates regenerate byte-for-byte unchanged. Their regression tests
  also pass (2 positive/16 negative/1 incomplete starter; 4 positive/
  38 negative).
- The exact v1 emitted archive sources, byte-identical to final v2,
  compile against the signed SDKs and dispatch through their real native
  macro/registration/host paths, matching the controlled original JVM
  trace 9/9 for each target, with successful compile/runtime exit status.
  This is not a Minecraft game launch.

Final raw source-candidate SHA-256:
- Horizon: `d8e762a5a49ecb8dd822f9a7231fa414089aef880818f62bd005e3891542a8d0`
- Sunrise: `272d14a381c43a4fc20b79c7e9c68f1a800e89295ec7b1b16e4688b41134c49f`

SDK stock package build/fit evidence is separate from the raw candidates.
