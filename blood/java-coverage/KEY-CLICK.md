# Separate official Fabric key-click source coverage profile

This is an additive source-only profile on top of the frozen guarded
literal-chat AST gate. The old `certify_fabric` entry and its admission
boundary are unchanged. The key-click profile cannot replace or silently
broaden guard-only admission. Its proof is one input to a separate original
JVM field/initializer/lambda/registration proof plus target SDK validation.

## Verified source rule

`certify_fabric_key(files: [java_ast.SourceFile]) ->
Result<KeyFabricCertificate, CoverageError> needs { java_ast.ParserC }`
parses fresh source using the pinned C Java grammar. There is also
`certify_fabric_key_ast(project: java_ast.AstProject)` for trusted
in-process snapshots. The separate `key_cli_main` helper provides an
independent root-application entry. The returned source class/path/message
fields and complete coverage evidence have the same contract as the
guard-only certificate. `KeySpec` additionally exposes:

- `field_name: str`: the actual private static final KeyMapping field.
- `lang_key: str`: exact `key.<modid>.<action>` translation key, each
  component begins with lowercase ASCII letter; subsequent lowercase
  ASCII letters, digits or underscores; 1–64 bytes each.
- `key_id: str`: the exact action component. A consumer must check
  that the independently verified mod ID equals the language-key mod ID,
  and target manifest registration uses this ID.
- `default_key: str`: exact `key.keyboard.<lowercase letter>`.
- `sdl_scancode: u64`: the official SDL-compatible key scancode,
  A=4 through Z=29, for independent comparison against the original
  JVM constant. O=18. Both pinned official 26.3 and 26.4.1
  Mojang clients expose this complete letter mapping (not GLFW ASCII).
- `category: str`: the exact supported `MISC` category.

The recognized Fabric/Minecraft game API is the verified newer spelling:

```java
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
// ...
private static final KeyMapping OPEN = new KeyMapping(
    "key.autoport_fixture.open", InputConstants.Type.KEYBOARD,
    InputConstants.KEY_O, KeyMapping.Category.MISC);
// In onInitializeClient:
KeyMappingHelper.registerKeyMapping(OPEN);
ClientTickEvents.END_CLIENT_TICK.register(client -> {
    if (client.player == null) return;
    while (OPEN.consumeClick()) {
        client.player.sendSystemMessage(Component.literal("Autoport key"));
    }
});
```

The exact six imports, package, final client class, static field
declaration and initializer arguments, method annotation and signature,
registration-before-callback ordering, single null guard, single matching
field consume-click loop and one through sixteen plain literal chat
statements must all be explicitly recognized by AST rules. The field
is registered exactly once. The lambda and class cannot shadow the
authorized API symbols or key field. Extra sources, members, registration
calls, executable expressions and recovery nodes are rejected. The old
`keybinding.v1.KeyBindingHelper.registerKeyBinding` and
`InputConstants.Type.KEYSYM` spellings and all GLFW key forms/imports are intentionally rejected; do
not rewrite them or infer admission based on similar names.

This profile does not prove resolution of the real Fabric API classpath,
original JVM bytecode equivalence, original metadata/target compatibility,
source provenance, preservation of launch behavior, target key category
semantics, or Rust SDK compile/runtime behavior. The generator must check
those independently. In particular, the source-only coverage flag does
not mark a port complete. Horizon/Sunrise use different key SDK operations;
the source certificate deliberately does not give target-specific emitted
Rust for either.

## Reproduction

Copy the additive `key_fabric.blood` and `key_coverage_tests.blood`
into the guard coverage package. No change to the package manifest or
its parser FFI dependency is needed. A root app can use exactly the
same direct dependency allowances as the guard app and call:

```blood
namespace key_coverage_app
pub fn main()->u8 needs { std.sys.Stdio } {
    provide { java_ast.ParserC } { java_coverage.key_cli_main() }
}
```

Verified using the real Blood 0.0.29/Linux-x86_64 native toolchain:
`blood check`, `blood lint` (zero findings), native optimized root
build and **15/15** native tests (6 parser, 5 guard, 4 key).

The following is the historical executable proof command from a separate test workspace, not a runnable app in part 1. To rerun it, create a test-only root wrapper named `key_coverage_app` with the direct AST/coverage FFI dependencies illustrated in [the coverage README](README.md), and give its root `main` the body `provide { java_ast.ParserC } { java_coverage.key_cli_main() }`. Its separate parser and semantic executables require the part 2 Java-app wrappers. Current foundation native tests run from `blood/` with `blood --frozen test java-coverage --engine native`.

```sh
blood build key_coverage_app.main --release -o /tmp/hopper-java-key-coverage
python3 java-coverage/key_adversarial.py \
 --certifier /tmp/hopper-java-key-coverage \
 --parser /tmp/hopper-java-ast \
 --guard /path/to/qa/guard/src/demo/Main.java \
 --key java-coverage/proof/key_official_shape.java \
 --old-key /path/to/qa/old-key/src/demo/Main.java \
 --glfw-key /path/to/superseded-modern-glfw/Main.java \
 --report java-coverage/key-adversarial-results.json
```

The stored initial report compared the corrected **authored Java source
shape**, not a claim about a compiled or published mod. Its profile
accounted for 265/265 native AST nodes and 792 terminal bytes + 146
whitespace bytes = 938 UTF-8 bytes, source SHA-256
`90a82effdb09d71e3971d1761a242f537a7d3f64474c96f0215fc3ca827ba996`.
Exact source facts: field OPEN, language key key.autoport_fixture.open,
key ID open, SDL scancode 18, key.keyboard.o, category MISC, literal
message “Autoport key”. Independent Python QA compared every claim
directly to the native parser's complete AST and source spans, and
replayed output determinism. **6 accepted source variants and 46
rejected adversarial variants**, including legacy API, mismatched
field, wrong category/default/type/language key, extra registration
and executable statements, field shadowing, syntax recovery and wrong
source path. The QA source shape is available under
`proof/key_official_shape.java` with its established authored fixture
provenance; use the real corrected JDK-built fixture source with
`--fixture-label` for a separately pinned bytecode run.

The independent QA team's corrected canonical
`source-inputs/key/Main.java` was subsequently compared byte-for-byte
against this authored source (identical) and the certificate rerun on those
actual QA input bytes. The canonical three-message
`source-inputs/key-multi/Main.java` was also verified: 311/311 nodes,
923 terminal + 180 whitespace = 1103 UTF-8 bytes, SHA-256
`69cf2b6da4f510fd9ae0d23a5eb22515eab3e0833efe31033344b9e4fe18d881`,
same KeySpec and messages “Autoport key”, “Second line”, “Third line”.
Use `--multi /path/to/source-inputs/key-multi/Main.java --multi-report
java-coverage/key-canonical-multi-results.json` to reproduce its proof.
This is source evidence; the independent JDK/official API and original
JVM tests join these exact source hashes outside this package.

The source recognizer explicitly supersedes the intermediate
corrected-name but still GLFW-based experiment: the official client
manifests have no LWJGL-GLFW library for these game versions. Independent
official JAR inspection verified InputConstants KEY_A..KEY_Z as 4..29:
26.3 client SHA-1 `e877b6a07acd633fb3bb475002175cec036e7b87`; 26.4.1
client SHA-1 `c51ee711a01fe08367403248f57ab6be85b372ac`. The source
profile does not require a GLFW library or infer numeric ASCII codes.
Both old and superseded GLFW fixture forms are in the rejection suite.

The initial guard-only converter's source, tests and rule files were
compared byte-for-byte against the prior frozen package: unchanged.
