# Reusable typed static-tick AST classifier and exact counter profile

This wave separates structural source coverage classification from
admission of one exact counter behavior. The classifier is a reusable
typed operation arena over the pinned Java parser, not a lexical
whole-file template, a guessed target program, or a generic Java
interpreter. Independent recognition rules cover each AST node and
each source byte, and exact source hashes bind those claims. The
strict counter admission gate then validates a specific semantic
operation sequence over that complete typed inventory. No target
artifact can be admitted from source coverage or generic conversion
counters alone.

## Reusable typed source classification

Namespace java_coverage. Package hopper.java_coverage.

classify_fabric_typed_tick(files: [java_ast.SourceFile], source_game: str)
-> Result<TypedTickCertificate,CoverageError>, needs java_ast.ParserC,
parses fresh independently obtained source. Its trusted AST variant
classify_fabric_typed_tick_ast(project,source_game) accepts only a
known in-process parser snapshot, never serialized caller claims or AST.

The classifier currently recognizes a bounded single final Fabric
ClientModInitializer with the exact three known API imports, 1..8
explicit private static int fields, and a sole annotated public
onInitializeClient() with one zero-capture END_CLIENT_TICK lambda.
Source game explicitly 26.3 or 26.4.1. All fields require a named
canonical Java signed int32 literal initializer, including the exact
negative unary decimal MIN value. No final, volatile, instance fields,
other types, implicit initialization, duplicate names, local shadows,
dynamic values or hidden declarations/initializers.

TypedField identities:

- id (source field-table index), file, node (AST field_declaration),
  declarator (AST variable_declarator), initial_node (AST literal)
- owner (declared fully qualified class), name, type_name = int,
  initial (i64 constrained to signed int32), is_static = true

TypedTickOp is a separate indexed, preorder operation arena:

- id, file, node (AST statement root), start/end UTF-8 byte offsets;
  roots and children are operation arena indices, not AST NodeIds.
- kind and operator describe exact typed operation and original
  supported operator form.
- expression_node, field_id, field_ref_node, value_node are explicit
  optional AST/source-field references; value is optional signed
  literal, message optional exact string.
- children is the ordered nested statement list (conditional body).

Each operation keeps structural source identity; no free-form emitted
Rust is embedded in this operation arena. Current known grammar:

- Exact null-player guard and early return, represented as
  if(player_absent) with a typed return child.
- Exact plain literal Component.literal/system chat send.
- Standalone unused-value int32 field increment/decrement, prefix
  or postfix. Operator retains the original pre/post form.
- Int32 field assignment, compound addition/subtraction, respectively
  field_store/field_add/field_sub; preserves actual signed literal and
  explicit original operator. Java int arithmetic semantics are
  wrapping; no f64 or i64 promotion, no unsupported division or other
  expression evaluation.
- If block comparing a resolved static int field to a signed int32
  literal with ==, !=, <, <=, > or >=; recursively typed statement
  list. No arbitrary otherwise/else or untyped branch, and no unknown
  semantics accepted. Maximum 16 levels and 128 operations.
- Only unqualified references to the explicitly declared private static
  int fields, distinct from callback binding, so no this capture,
  local alias, expression receiver or guessed cross-class field access.

The classifier is deliberately narrower than Java. It supplies complete
structural coverage for the bounded known operations, including their
field declaration and actual statement identities. Generic
TypedTickCertificate includes source_game, callback_arity, class_name,
class_path, source_path, event, registration/body (SourceNode{file,node}),
fields, operations, roots, coverage; counter_admitted is always false
for this classification. The complete source inventory is not equivalent
to admission to the exact counter or any target-SDK profile.

Independent consistency verification checks the typed operation arena
itself against the original AST: valid field declaration/initializer
identities, exactly resolved field reference text, all operation/child
references and spans, deterministic reachable roots and children,
no duplicate statement nodes, and every executable statement in the
callback body present exactly once. The existing complete-source verifier
still checks exact fingerprints, all named/anonymous AST nodes and
UTF-8 terminal/whitespace spans. The general coverage role vocabulary
adds mutation, and assignment_expression/update_expression require it.
All prior profiles remain byte-for-byte unchanged except those two
additive role-validation entries.

## Strict source counter profile

certify_fabric_counter_tick(files,source_game)
-> Result<CounterTickCertificate,CoverageError>, needs java_ast.ParserC,
uses the reusable typed classifier, then requires one and only one field
initialized to explicit canonical decimal zero, exact root sequence:

1. if (client.player == null) return; (before mutation)
2. exact postfix increment of the same static int field
3. if (field == positive canonical int32 threshold) {
   1..16 exact plain ASCII literal system chat calls, then field = 0;
   }

No other operations, mutations, declarations, branches or files. The
threshold is any positive signed int32 integer, at most 2147483647.
Explicit initial/reset must be 0, not even an equivalent -0 spelling.
Prefix++ or +=1 may be classified safely as known int32 operations but
are not admitted to this exact JVM certificate profile. General
classifier success does not silently broaden strict admission.

CounterTickCertificate fields:
source_game, callback_arity=1, class_name, class_path, source_path,
event=END_CLIENT_TICK, field_name, field_id, field_node, initial,
threshold, reset, messages, registration, body, fields, operations,
roots, coverage. The source field-table ID is not assumed equal to
the semantic graph's own field ID; join by exact owner, name,
declarator AST file/node and int32 type. The source profile is
fabric.stateful-static-counter-tick.<source_game>.v1 rather than the
generic fabric.typed-static-tick.classification.<source_game>.v1.

Expected Java source shape:

    private static int ticks = 0;
    @Override public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            ticks++;
            if (ticks == 3) {
                client.player.sendSystemMessage(Component.literal("Autoport counter"));
                ticks = 0;
            }
        });
    }

Class and callback field identities are explicitly verified, including
absence of a captured instance receiver. The source is static shared
class state, not independent per-mod-instance state. On the admitted
normal source path, initialized zero increments only when player is
present and resets at a positive threshold, hence ordinary overflow is
unreachable; nonetheless Java signed int32 overflow must remain wrapping
when considering instrumented or out-of-scope state. The actual QA trace
uses explicit injected MAX→MIN to test wrap as a recording-double
experiment, not an additional admitted source action. The actual SDK/
JVM proof must separately address static lifecycle, listener
registration, sequential dispatch and target persistent state. There is
no arbitrary concurrent execution or per-instance state equivalence
claim in this source certificate.

## Independent native typed graph reconciliation

The actual semantic graph independently emits an indexed typed callback
with registration/body refs, state variables, expressions and statements.
Graph arena identifiers need not be the same as source operation IDs.
Compare by recursive root/child order, exact source AST refs, operator
and value, and exact static field declaration/name/type/owner, not
array positions. In particular:
- graph StateVariable.declaration corresponds to source fields[i].declarator,
  not the outer field_declaration node.
- graph field increment literal1 expression.at is the actual update_expression
  source op.expression_node.
- graph comparison expression.at corresponds to source binary expression;
  field_read.at corresponds to field_ref_node and int_literal.at
  to value_node.
- graph chat text_literal expression.at refers to the actual nested
  Component.literal invocation; the supplied source value_node is its
  string_literal child. Resolve that parent AST relationship exactly.
- every graph statement/expression must be reachable from the exact
  callback roots; no extra state variables, other callbacks, gaps,
  key or HUD bindings, unsupported emitted logic or stray expressions.

For the strict source counter only, the actual typed graph was compared
to the exact expected state declaration and emitted hook body, including
AtomicI32::new(0), fetch_add(1, Relaxed), load(Relaxed)==threshold, exact
ordered chat statements and store(0, Relaxed). Both target hook bodies
were identical (no Sunrise override); graph complete remained false as
expected for the generic converter. This is source/IR/emission
comparison, not compilation of the final generated mod or game execution.

## Native integration, tests and evidence

Add typed_tick.blood and typed_tick_tests.blood; update coverage.blood
with the additive mutation role and assignment/update family sanity.
No new dependencies. A root app directly depending on hopper.java_coverage
and hopper.java_ast with allow_ffi:true provides java_ast.ParserC and
calls java_coverage.typed_tick_cli_main(). Source input JSON has files
and source_game as the other profiles; mode defaults to "counter" for
strict certificate, or explicitly "classify" for the reusable typed
source inventory, which must never be treated as target admission.

Actual Blood 0.0.29 Linux x86-64 check passed, lint **0 findings**,
optimized native certifier built and **28/28 native tests passed**
(6 parser, 5 guard, 4 official SDL key, 4 separate HUD source-only,
4 cross-file static tick and 5 typed/counter tests). The source certifier
has no Rust implementation/runtime (only the pinned parser C ABI).
Earlier source profile files and tests remain byte-identical.

Independent reproduction:

The following is the historical executable proof command from a separate test workspace, not a runnable app in part 1. To rerun it, create a test-only root wrapper named `typed_tick_coverage_app` with the direct AST/coverage FFI dependencies illustrated in [the coverage README](README.md), and give its root `main` the body `provide { java_ast.ParserC } { java_coverage.typed_tick_cli_main() }`. Its separate parser and semantic executables require the part 2 Java-app wrappers. Current foundation native tests run from `blood/` with `blood --frozen test java-coverage --engine native`.


    blood build typed_tick_coverage_app.main --release -o /tmp/hopper-java-typed-tick-coverage
    python3 java-coverage/typed_tick_adversarial.py       --certifier /tmp/hopper-java-typed-tick-coverage       --parser /tmp/hopper-java-ast       --semantic /path/to/native/semantic-typed-graph       --fixture-root /path/to/official/stateful/fixtures       --report java-coverage/typed-tick-adversarial-results.json

Verified results:
- **12 strict accepted variants**, all exact native typed graph
  registration/body/static field identities, recursive expression and
  statement refs, operation values, emitted Rust declarations and hook
  bodies. Six are actual official JDK25 classpath compiled fixture
  cases (counter, counter-one, counter-multi on both target versions);
  six additional accepted source variants are AST+graph only (threshold
  max, renamed field, reserved native ID handling, empty and sixteen
  messages, comments/CRLF). No compiled/game claim for those extra variants.
- **15 broader typed classified but NOT admitted**. Complete AST node/
  byte/typed operation arena evidence retained, including signed int32
  initial values, alternate comparisons, prefix or compound updates,
  extra known typed fields/mutation and nested known conditionals.
- **42 unsupported cases refused by both** classifier and strict profile:
  wrong instance/final/volatile/long or implicit field declarations,
  bad int literal bounds, unbound/qualified receiver, unknown operations,
  hidden state/initializers/methods/other statements, unsupported game
  expressions, aliases/type ownership or syntax recovery.
- Among all rejected cases, 29 had graph hook/counter outputs that
  superficially looked clean. Source/operator coverage remains essential.

Actual official source fixture coverage:

| Source profile | Exact nodes per game | UTF-8 bytes | threshold/messages |
| counter | 179/179 | 634 | 3 / 1 |
| counter-one | 179/179 | 634 | 1 / 1 |
| counter-multi | 225/225 | 799 | 3 / 3 |

Both exact games have identical corresponding original source/JAR bytes.
Source SHA-256 counter:
60e42176abc0d6739b330b34a38a10e083d18c91ed88881ef0ddff251b7e6547;
counter-one:
ba335caaeb61ad959a25ae73fbdef31f5611d23d53e3f7a58411a215a8ee9ff1;
counter-multi:
391e9c7b75a40d8de9b20bc7a88b365911b80a419803544565cb14480d847927.
Actual registration Ref {file:0,node:99}; body Ref {file:0,node:111};
field declaration AST node 74, declarator 80. The report records all
individual source, JAR, source ZIP and class hashes and exact source/archive
inventory checks using the real JDK25 compiled fixture directories,
actual typed semantic graph evidence plus its binary checksum, and QA
recording traces (separate test doubles; not live game execution).

The symbolic original JVM certificate and target SDK packaging and
runtime checks are separate gates. No source-first generic classifier
claim implies every supported operation is already proven for both
targets.

The additive `certify_fabric_stride_tick` source API uses the same typed arena
and all-node coverage while independently selecting the distinct positive
literal compound-add profile (2..2147483647). It does not broaden
`certify_fabric_counter_tick`: the original postfix-unit classifier still
rejects every stride. See [complete source and JVM integration](https://github.com/kwent1/hopper-blood/blob/d9b4b931166515463b6ad788be30b2d098343a56/blood/generator/AUTOPORT-STRIDE.md) in part 3 (integration; original series revision `d9b4b931166515463b6ad788be30b2d098343a56`).

The separate `certify_fabric_ordered_counter_tick` source gate also recognizes
exact signed `>=` and `>` upper-threshold counters, including `++` or bounded
positive compound addition; it does not change equality-only counter or stride
admission. Each comparator has a separate complete-source/stock certificate.
See [whole-source and JVM ordered-counter proof](https://github.com/kwent1/hopper-blood/blob/d9b4b931166515463b6ad788be30b2d098343a56/blood/generator/AUTOPORT-ORDERED-COUNTER.md) in part 3 (integration; original series revision `d9b4b931166515463b6ad788be30b2d098343a56`).
