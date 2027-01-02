# Exact cross-file static tick/chat source-coverage profile

This additive Blood profile recognizes a narrow two-file Java project:
a Fabric client initializer registers one exact cross-file static
method reference for END_CLIENT_TICK, and its helper has a null-player
guard followed by literal chat sends. It reuses the guard profile's
structural null-player and literal-chat rules, the complete native
parser AST and source fingerprint verifier, rather than inferring
completeness from any generic converter counter.

The source proof is necessary but not sufficient for a finished
native port. Independently verify the original classfile instructions,
constant pool and bootstrap static method binding, full JAR/source/
metadata/license inventory, exact SDK output and compile, and target
runtime contract. The source certificate is not a live-game result.

## API and admission

Namespace java_coverage; package hopper.java_coverage. The function
certify_fabric_static_tick(files: [java_ast.SourceFile], source_game: str)
returns Result<StaticTickCertificate,CoverageError> and needs
java_ast.ParserC. It reparses the independently acquired exact source
bytes. The separate certify_fabric_static_tick_ast(project,source_game)
accepts only a trusted in-process native AST snapshot, not serialized
caller-provided ASTs or claims.

Public StaticTickCertificate fields:
source_game (str), callback_arity (u64), class_name, class_path,
source_path, helper_class_name, helper_class_path, helper_source_path,
helper_method, event (strings), messages (Vec<str>), coverage
(CoverageCertificate). Only source games 26.3 and 26.4.1 are recognized,
because those exact official Fabric/Minecraft callback ABIs were
independently inspected. The single Minecraft client callback role
is the same in these two versions.

The entry requires precisely one package declaration, the exact two
named API imports plus the exact helper FQN import, one public final
class implementing ClientModInitializer, and one public
@Override void onInitializeClient() containing only:

    ClientTickEvents.END_CLIENT_TICK.register(Helper::tick);

The helper must be a separate exact source path matching its own
package and class name. It has only the named imports
net.minecraft.client.Minecraft and net.minecraft.network.chat.Component,
one public final class and one public static void method, with exactly
one formal Minecraft parameter. Its method name must match the actual
method reference and its FQN must match the entry import. The method
body is exactly one null-player early return followed by 1..16 plain
ASCII literal messages:

    public static void tick(Minecraft client) {
        if (client.player == null) return;
        client.player.sendSystemMessage(Component.literal("Autoport cross-file"));
    }

The guard profile's literal restrictions apply (0..256 printable ASCII
bytes, no Java escapes, no guessing Java Unicode escape preprocessing).
Exact class/method/parameter names may vary, but all source paths and
helper import/receiver/method bindings must agree and API type names
may not be shadowed. Precisely two source files; file ordering is
irrelevant to recognition and preserved in claims. An extra class,
constructor, static or instance initializer, field, method, overloaded
method, interface, annotation, import, registration, expression,
callback mutation, unsupported event or wrong ABI is rejected.
No capturing/instance references, lambda substitution, implicit method
resolution or arbitrary subexpressions are admitted.

Every complete source node, including named declarations, anonymous
tokens, annotations, comments and import edges, is claimed exactly once
with the exact FileId, NodeId, rule ID, role, kind, field name and UTF-8
span. Terminal spans and intervening exact Java lexical whitespace cover
every byte. The complete coverage proof includes exact per-file path
and SHA-256. Replaying stale claims against a same-length changed helper
literal fails the source fingerprint check.

## Independent graph reconciliation

The approved source certificate is intended to be joined with the
actual native semantic graph's callback binding. The unique claim whose
kind is method_invocation and rule is
fabric.tick.register-static-methodref.v1 identifies the exact
registration FileId and NodeId. Compare that to the graph's
callback_bindings[0].registration, then compare the actual installer
owner/method, helper owner/method and helper file path (do not rely on
graph method-index numbers). Require exactly one callback, a resolved
non-null callback method, hook client_tick_post, roles [client], no
unexpected keys or HUD bindings, no gaps, and exact literal output
with helper source path.

The source-derived hook for both targets is precisely the same body
(null-player guard and one exact chat-line statement per literal);
there is no Sunrise override for this route. The generic graph's
complete flag remains false; neither that nor zero kept/gaps proves
the full source is covered. The independent adversarial check found
27 rejected cases in which the graph's counters/hooks looked clean,
illustrating the need for a separate complete source inventory.

## Native integration

Add static_tick.blood and static_tick_tests.blood into the existing
coverage package. No package manifest change is needed. The parser FFI
allowances are unchanged. An independent app root with direct deps
hopper.java_coverage and hopper.java_ast (allow_ffi:true on both)
provides java_ast.ParserC and calls static_tick_cli_main(). The JSON
request is {"source_game":"26.3","files":[{"path":...,"text":...},...]}.
Success is a single source certificate JSON; failure is structured
diagnostic on stderr, exit 1 and empty stdout.

Actual Blood 0.0.29 Linux x86-64 check passed, lint zero findings,
optimized native root executable built, and 23/23 native tests passed
(6 parser, 5 guard, 4 SDL key, 4 CROSSHAIR source-only HUD, 4 static
tick). No Rust implementation or runtime is linked in this source
certifier. The pinned C Java grammar and Blood runtime are the same
as earlier verified parser/source gates.

Independent QA reproduction:

The following is the historical executable proof command from a separate test workspace, not a runnable app in part 1. To rerun it, create a test-only root wrapper named `static_tick_coverage_app` with the direct AST/coverage FFI dependencies illustrated in [the coverage README](README.md), and give its root `main` the body `provide { java_ast.ParserC } { java_coverage.static_tick_cli_main() }`. Its separate parser and semantic executables require the part 2 Java-app wrappers. Current foundation native tests run from `blood/` with `blood --frozen test java-coverage --engine native`.


    blood build static_tick_coverage_app.main --release -o /tmp/hopper-java-static-tick-coverage
    python3 java-coverage/static_tick_adversarial.py       --certifier /tmp/hopper-java-static-tick-coverage       --parser /tmp/hopper-java-ast       --semantic /path/to/native/semantic-emitter       --fixture-root /path/to/fixtures-cross-tick/cross-tick       --report java-coverage/static-tick-adversarial-results.json

The actual test used the independently verified native graph backing
the same converter operations and compared exact binding and emitted
hook identity on every accepted source example. Both canonical fixtures
were compiled by the independent QA team's OpenJDK25 against actual
official API classpaths; JVM recording traces use separate test doubles,
not the actual game. The report joins their manifest exact source
ZIP and JAR SHA512 hashes, class hashes, precisely two classes and two
Java files, actual source bytes and matching metadata/MIT notice,
with the native parser AST and complete certificate. This inventory
does not substitute for symbolic original JVM behavior proof.

## Exact evidence

8 accepted source variants, 55 rejected adversarial variants. All eight
accepted variants also had the native semantic graph's exact expected
binding and hook output, including reversed file order, renamed helper,
comments/CRLF, empty message, ordered multi-message and sixteen-message
cases. Only the two official source fixtures have the separate JDK25
official classpath proof; other accepted variants are source/graph tests.
27 rejected variants looked clean by the generic graph counters;
the source certificate rejected them nevertheless.

On both official games, entry demo.Main (99 nodes, 344 bytes) and
helper demo.util.Helper (99 nodes, 313 bytes), 198/198 complete AST
claims and 657 total source bytes. Exact END_CLIENT_TICK static helper
tick, message "Autoport cross-file". Canonical AST registration
{file:0,node:82} exactly equals the graph registration Ref for the actual
ordered fixture sources; graph installer is demo.Main.onInitializeClient,
resolved callback demo.util.Helper.tick in
src/main/java/demo/util/Helper.java, single role client. The two game's
original JAR and source ZIP bytes are identical according to both
canonical manifests and independent checksum comparisons.

Source SHA-256:
- Entry: dc871bbf366d671225d9a90e6869156daff1dfe775ee3c5cb3af40b8297fb789
- Helper: 224b4737c0dea0250873268cd1ae586f3eb4d633fe8d1b947b0ed7260afbf4bf

Actual JAR SHA512:
893d44d0d3d799c5be86a2be81711b8b3152f61dc394efbb195794ddec3e3e5091043fb23f2314e682f95630d0fed33e472c29f34628f6f84cd8dc91c0f53cf6

Actual source ZIP SHA512:
60369da11c7829559e9d4c052eb36579df833fcf5ea719b900e07709a4c757a41f259c7476f58c1d6e0a2fa5221df2a435ab9e993588e8775e05c9e708d8e0ea

Exact full per-file source proof, original archive inventory and class
fingerprints, graph bindings/lines and all negative diagnostics are in
static-tick-adversarial-results.json. Original JVM symbolic instruction
proof and target SDK execution/admission remain separate requirements.

All prior guard, SDL key and separate CROSSHAIR HUD source profile code
and tests are unchanged byte-for-byte. No broader unsupported Java
source or arbitrary complete conversion guarantee is claimed.
