# Reusable lexical typed tick source classifier and strict window profile

This wave generalizes the earlier primitive source inventory.
It independently classifies a bounded set of well-typed Java expressions
and statements, preserves lexical binding identity and registration
order, and verifies every AST node and UTF-8 source byte. It then
reconciles every source expression, statement, local/field binding and
guarded field effect to the actual native semantic graph. It is not
a general Java compiler, a substitute for original bytecode proof, or
target SDK/game admission.

## General source grammar

API: classify_fabric_general_tick(files, source_game) needs java_ast.ParserC.
A trusted in-process parser snapshot may use classify_fabric_general_tick_ast.
The input game is explicitly 26.3 or 26.4.1. Untrusted serialized ASTs
or claim labels are never an admission source.

One exact source file, package, final ClientModInitializer, exact two
required Fabric imports and optional Minecraft Component import, 0..8
explicit private static int fields, sole annotated public initializer
with 1..8 ordered direct START_CLIENT_TICK or END_CLIENT_TICK
registrations of untyped one-parameter lambdas. No capture, arbitrary
constructor, initializer, extra declarations or methods. Component
must be the actual imported type for a chat operation. Per-callback
lexical scope IDs and local declarations, expressions, statements,
root IDs and source refs are explicit. All declared locals are
initialized single int or boolean declarators. Sibling lexical scopes
may reuse names, active local/parameter shadowing is rejected; static
field shadowing by a legitimate local is resolved exact local-first,
never guessed by text alone. Pending initializer self-reference and
out-of-scope locals are rejected. Each scope and declaration maps to its
native AST node and source positions.

Known typed expressions:
- canonical signed int32 literals, including wrapped negation MIN,
  boolean literals, exact lexical local and static field reads.
- parentheses, typed wrapping int32 addition/subtraction/multiplication,
  unary negation, boolean logical not.
- same-type equality and inequality, signed int32 ordered comparisons,
  short-circuit boolean AND/OR, typed ternary branches of equal types.
- exact null-player equality/inequality through the callback's bound
  Minecraft client, and plain literal Component text.
Known statements:
- initialized single int/bool local declaration, typed local/field
  store, wrapping int32 add/subtract, local multiply assignment,
  statement-only prefix/postfix increment/decrement.
- exact literal chat call, lexical block, ordered if/else including
  else-if, bare return. No unreachable statements after guaranteed return.
- field multiply-assignment, value mutations inside expressions,
  division/remainder/bitwise/shifts, grouped declarators, other local
  or field types, unsupported loops/calls or unresolved identities
  remain outside this source classifier. Some have separately supported
  graph operations, but this source profile deliberately fails closed
  until their exact coverage rules are added.

Bodies and expressions use separate bounded arenas with independently
verified AST identities, reachability, postorder links, exact typed
binding and lexical visibility. All statements inside callback blocks
must be in the typed arena exactly once. Field effect sites preserve
potential Java evaluation order: operand reads; compound target read
before RHS and write after; then and else separately guarded; short
circuit RHS and ternary selections explicitly path guarded; statements
following a possibly returning prior statement have a normal-continuation
guard. This is an abstract path-conditional effect inventory, not a
claim of arbitrary concurrent atomic-event ordering or runtime counts.

Callbacks preserve actual registration source order, exact START/END
hook IDs, registration/body/parameter AST refs, scopes, locals, expr/
statement roots, used static field IDs and ordered guarded field effects.
The returned GeneralTypedTickCertificate has target_admitted=false.

## Narrow strict window source gate

certify_fabric_window_tick(files, source_game) needs java_ast.ParserC.
It reuses the classifier and then validates a precise typed operation
sequence, not a second Java lexical parser or a guessed emitted body.
One static private int field initialized to explicit canonical decimal
zero; one END callback; null-player return; two locals in root scope:

    int next = ticks + 1;
    boolean reached = next >= 3 && next <= 5;
    if (reached) {
        client.player.sendSystemMessage(Component.literal("Autoport typed"));
        ticks = 0;
    } else {
        ticks = next;
    }

Local/field names can vary with exact binding and no shadow. Positive
canonical int32 low/high with low<=high, 1..16 literal chats, exact
same-field read/store/reset and source-ordered short-circuit expression.
The sole field read is after the player guard; the writes are exclusively
in the respective then/else condition paths. Broader typed shapes remain
classified but are not strict-window admitted.

WindowTickCertificate includes source_game, class_name,class_path,
source_path, callback_arity,event, registration/body SourceNode,
field_name,field_id,field_node,initial,low,high,reset,messages,
next_local_id,reached_local_id,fields,callback (complete GeneralCallback
source arena and lexical/effect proof),coverage. Joined graph identities
must be compared by exact actual native AST refs and qualified owners,
not equality of independently assigned arena IDs.

## Integration and exact evidence

Add general_tick.blood, window_tick.blood, general_tick_tests.blood to
the existing coverage package and one additive "expression" role in
coverage.blood. No new dependencies; existing parser FFI allowances
remain explicit on all direct/transitive edges. Root wrapper with direct
coverage+AST dependencies provides java_ast.ParserC and invokes
general_tick_cli_main(). JSON input {files,source_game,mode} defaults
to classify, or mode window requests the strict source certificate.
Success returns exact JSON; any refusal is explicit stderr diagnostic
and exit 1 with no partial project output.

Native Blood 0.0.29/Linux-x86_64 check and lint zero findings, optimized
root build, **34/34 native tests** (6 new general/window plus all prior
28). No Rust runtime is linked into the native source classifier.

Independent verification against actual latest native typed semantic
graph:
- **8 strict window exact cases**, four official JDK25 compiled source
  fixtures (typed/typed-multi in both 26.3 and 26.4.1) and four authored
  source variants. Exact original source/JAR ZIP inventories+hashes,
  metadata/notice, fields/declarators, two local declaration/scope
  identities, expression and statement AST refs, recursive branch
  ordering and values, all guarded field effects, exact emitted
  static declaration/hook and dispatch, no Sunrise override.
- **12 broader source-classified but strict-window-refused cases**,
  all independently exact native graph IR and Rust projection. Include
  multiple ordered START/END and same-hook callbacks with early-return
  isolation, sibling lexical shadowing, ternary, signed wrapping
  arithmetic and boolean short-circuit, field effects, nested else,
  and known alternative window expressions. These authored source
  variations are not independently official JDK25/game compiled cases.
- **31 unsupported source semantics refused**; 12 nonetheless looked
  clean at generic graph hook/counter level, including graph-supported
  constructs deliberately outside this coverage profile.

Actual one-message fixture 208/208 nodes, 747 bytes, 15 expressions,
8 statements; three-message fixture 254/254 nodes, 924 bytes,
17 expressions, 10 statements, same field/locals. Both games share
corresponding identical original source/JAR bytes. Source SHA-256:
typed 27f950b9df57b13f73ad18579ca77e3139620d9250a09578e4b8eb2bd4b16410;
typed-multi 9559f0760cdfc69c375fc339237e7bc4b4e2be3eaec206644a84a3a4f8221b3b.
Native registration Ref {file:0,node:99}; body {file:0,node:111};
static field variable declarator 80, next local declaration 131,
reached local declaration 141.

The independent comparison reconstructs each source and graph effect
site from the typed arenas, proves exact mapped lexical declarations/
scopes, expression refs, values, nested branch/short-circuit paths and
source/graph operation tree, then independently emits expected Rust lines
for the bounded known grammar and compares actual graph hook and
per-event dispatch output. Same-hook multiple callback dispatch local
return isolation is compared exactly (source-order listener blocks
with labeled break when required). This proves source/IR/emission
reconciliation, not live runtime execution or SDK admission.

Reproduction:


The following is the historical executable proof command from a separate test workspace, not a runnable app in part 1. To rerun it, create a test-only root wrapper named `general_tick_coverage_app` with the direct AST/coverage FFI dependencies illustrated in [the coverage README](README.md), and give its root `main` the body `provide { java_ast.ParserC } { java_coverage.general_tick_cli_main() }`. Its separate parser and semantic executables require the part 2 Java-app wrappers. Current foundation native tests run from `blood/` with `blood --frozen test java-coverage --engine native`.
    blood build general_tick_coverage_app.main --release -o /tmp/hopper-java-general-tick-coverage
    python3 java-coverage/general_tick_adversarial.py --certifier /tmp/hopper-java-general-tick-coverage --parser /tmp/hopper-java-ast --semantic /path/to/native/typed-graph --fixture-root /path/to/typed/fixtures --report java-coverage/general-tick-adversarial-results.json

The stored report has exact proof of file hashes, original official-
classpath JDK25 source/JAR/class inventories, node claim and scope/arena
identity, per-field effect lists and dispatch, graph executable checksum,
and all refusal diagnostics. The official independent JVM recordings
are test doubles, not Minecraft game execution. Full original JVM and
SDK compatibility remain separate gates.
