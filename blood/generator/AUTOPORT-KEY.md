# Certified modern Fabric keyboard autoport

This profile extends the prior [guarded client-tick literal chat](AUTOPORT.md)
source-candidate route. It accepts one keyboard mapping and preserves a
guarded callback that drains queued clicks and emits one or more literal
chat messages per click. It is not a general key-binding or Java converter.

## Official input API and exact profile

The pinned targets remain Horizon/Minecraft 26.4.1 and Sunrise/Minecraft
26.3. For these games, modern Fabric renamed the key registration helper
to `net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper` and
`registerKeyMapping`. The official Minecraft client binaries use
`InputConstants.Type.KEYBOARD` and the SDL keyboard constants
`InputConstants.KEY_A` through `KEY_Z` with numeric scancodes 4 through
29. The old GLFW import, numeric GLFW constants, old KEYSYM type and
old KeyBindingHelper/registerKeyBinding method are deliberately refused.
For example, O is SDL scancode 18, not GLFW code 79.

The full recognized source family is:

```java
package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.minecraft.client.KeyMapping;
import com.mojang.blaze3d.platform.InputConstants;
import net.minecraft.network.chat.Component;

public final class Main implements ClientModInitializer {
    private static final KeyMapping OPEN = new KeyMapping(
        "key.autoport_fixture.open", InputConstants.Type.KEYBOARD,
        InputConstants.KEY_O, KeyMapping.Category.MISC);
    @Override
    public void onInitializeClient() {
        KeyMappingHelper.registerKeyMapping(OPEN);
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            while (OPEN.consumeClick()) {
                client.player.sendSystemMessage(Component.literal("Autoport key"));
            }
        });
    }
}
```

This is the synthetic MIT test behavior; repository URL/project identity
are synthetic fixture identifiers, not production listings. The class,
package, field and lambda-parameter names can vary within certified
identifier syntax, with exact source/class/metadata correspondence. The
language key is `key.<modid>.<action>` with simple lowercase ASCII IDs
(alpha initial, then alpha/digits/underscore, each at most 64 bytes).
The original Fabric mod ID must exactly match the language key owner and
the emitted manifest. Only a single mapping, only A–Z defaults, exactly
MISC category, one registration, one non-shadowed consumeClick loop,
one null-player guard and 1–16 unescaped printable ASCII literal messages
are supported. No hidden methods, fields, additional files, resources,
mixins or arbitrary metadata can enter a complete source candidate.

## Independent source, bytecode, and converter agreement

In addition to the existing full lexical recognition, both certified guard
and key profiles now call the pinned native Java AST coverage library
(`hopper.java_ast`, `hopper.java_coverage`). The native FFI capability
`java_ast.ParserC` is explicitly scoped to the `autoport-source` command.
Every AST node must have a rule, exact span and source fingerprint; syntax
recovery, unaccounted bytes, extra declarations and any mismatch between
the independently returned AST and lexical identities/operations are
refused. Existing guard source candidate bytes are unchanged.

The original JAR's executable class is validated independently:
- exactly one private static final KeyMapping field, no field attributes;
- constructor and client initializer instructions, exact registration call
  to the modern Fabric method and discarded returned mapping, then one
  exact END_CLIENT_TICK invokedynamic registration and lambda binding;
- static initializer construction and assignment, exact symbolic modern
  KEYBOARD and MISC ABI, exact language literal and SDL scancode
  (iconst_4/5 or bipush 6–29), exact constructor descriptor;
- guarded lambda's null branch, exact field, consumeClick()Z call, loop
  false exit and signed backedge, complete ordered literal chat instructions,
  and exact verifier frame offsets (including extended same_frame if needed);
- exact class/field/method flags, complete executable method inventory,
  and no hidden exception handler, bootstrap or class payload.

The authentic export's mapped API inventory must contain exactly the
profile's six guard and six key mappings with the allowed direct/partial
statuses. Actual local Blood converter output must agree on all callback
lines, local initialization/registration evidence and exact key identity/
default/label inventory. Statement counts remain the converter's own
body counts, not a substitute for the independent declarations and
bytecode coverage. The original Rust converter oracle provides the
reference body and default key in the differential proof.

The output is a stock-SDK **source candidate**, not an installable package.
It emits the actual converter's hook body and known registration values,
using the verified native SDK adapter:
- Both targets register `KeyRegistration::new(action,
  "key.keyboard.<letter>").label(original_lang_key)
  .category("key.category.minecraft.misc")` in `Hooks::register`.
  The modern Minecraft MISC translation key was verified directly from
  `KeyMapping.Category.label()` and the pinned client English language
  resources. SDKs group the key under the native mod heading; this is a
  documented target-native UI adaptation, not pixel-identical UI.
- Horizon uses `host.consume_click(ID, action)`.
- Sunrise uses the exact pinned upstream `sunrise_keys` rule:
  `host.mod_key_mapping(ID, action).and_then(|k| k.consume_click(host))
  .unwrap_or(false)`. The key ID, label, default and category do not
  change between targets.

The key profile's existing schema-1 certificate has
`certification:"strict_fabric_guarded_key_literal_chat_v1"`.
The generic converter's `complete:false` remains present as evidence;
`complete:true` means only this certified shape and verified original
JVM executable, not a general guarantee. As before,
`sdk_compilation_verified:false` is intentional for raw output. They must
be extracted to a Rust SDK project and built by the stock matching tool
to create API-use evidence. An emitted candidate is never advertised as
an independently fit/installable stock package.

## Reproducibility

Use Blood 0.0.29 and the local pinned parser package. No new remote
package locks or broad capability grants; generator's two local parser
dependency edges are explicitly `allow_ffi:true`. Run the generator
tests through both VM (pure test roots) and native engines.

`proof/autoport_key_certified.py` accepts repeatable
`--case TARGET NAME FIXTURE_DIRECTORY ANALYSIS_ZIP` pairs and compares
actual generated candidate hooks to a binary built from the original
Rust Hopper converter. It checks exact MIT notices, exact default and label
registration, and independently rehashed adversarial source/class
modifications. The fixture directory contains original.jar, source.zip,
manifest.json and original class inspection. Use the test-only authentic
native exporter ZIP of the appropriate exact target. The analogous
`proof/autoport_certified.py` still reruns the original guard and obsolete
key API negative corpus.

The key proof fixtures are compiled by publisher-verified OpenJDK 25
against actual official client and Fabric API binaries for both targets,
then the exact resulting classes execute against controlled recording API
doubles. This is stronger than compiling against synthetic stub APIs,
but is still not a Minecraft launch or live gameplay test.

### Measured generator proof

- Compiler check PASS, entire generator suite **34/34 VM and 34/34 native**.
- Native AST inventory of the exact official-API-compiled source: 265/265
  claims (single literal), 311/311 claims (three literals). Lexical and
  symbolic JVM profile additionally mandatory.
- Native CLI **4/4 positive**: single/three-message Java fixture for each
  target. Class major 69. Exact Rust converter hook equality after the
  pinned target adaptation, equal original key binding and MIT notices.
- **38/38 independent refusals or no-replacement guards** across both
  targets, including rehashed source/JVM default, label, old method names,
  loop/branch changes, bad verifier frames, unknown category, hidden fields
  and omitted scan mapping. See `proof/autoport-key-certified-results.json`.
- Existing guard profile rerun 2 positives, 16 refusals, 1 authentic
  incomplete-starter regression. Both generated guard archives remain
  byte-identical to the historical verified guard candidates. See
  `proof/autoport-guard-ast-regression.json`.

Raw source-candidate SHA-256:
- key Horizon: `c4b295d0b439825085425113509ac10eb3ca98f85083ae11f6b45b5c7fd32dd1`
- key Sunrise: `ab5dac50f2ea3e7518f623a1934ee767096feab71bbc4def406ac13929cf9db3`
- key-multi Horizon: `fdddfe42f6a8f829d02bbd5b74fb2e4e6e3f39665c05f2faec3cab8cbc91aeca`
- key-multi Sunrise: `074c0a5c9a74f07064dae6f4bac4a156f0984da8249fe76abee2c0bb26fadd46`

These are the actual generated artifacts for independent stock SDK validation;
the stock SDK-produced packages and SDK execution traces are separate evidence.
