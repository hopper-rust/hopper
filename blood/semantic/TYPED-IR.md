# Typed indexed callback IR and integer state

The semantic emitter now has a reusable typed operation arena. This is an
additional native Java AST-to-target-Rust route, not a source matcher,
general-purpose Java compiler, or whole-mod completeness assertion. Existing
key-click, cross-file tick and HUD semantic routes remain intact. Generic
output still explicitly reports `complete:false`.

## Data model

Each typed callback has an immutable original registration/body AST
reference, exact hook, source file and optional resolved method ID. It owns a
flat expression arena and flat statement arena:

- Expressions carry AST reference, result type, op tag, ordered operand
  IDs, optional exact state field/local binding ID, and typed literals.
  Operations include i32/boolean/text literal, field/local read,
  player-null test, integer comparison, boolean equality/short-circuit
  logical operators, unary negation/not, add/subtract/multiply.
- Statements carry AST reference, op tag, optional expression and
  field/binding IDs, ordered child and alternative statement IDs.
  Operations include return, conditional, block, chat, local declaration,
  local store/increment/decrement/multiply, static field store/add/sub.
- Callback roots are ordered statement arena IDs. No arena node contains
  free-form generated Rust. The typechecked builder lowers only exact
  semantic graph identities derived from the native parser.
- A state variable has exact graph field ID, fully qualified source owner,
  declared field name and AST declarator reference, i32 initialization,
  deterministic original-compatible Rust symbol and AtomicI32 declaration.

The semantic CLI's existing emit request returns `typed_callbacks`,
`state_variables` and original-format `variables`, plus the normal
`hooks`, `sunrise`, callback identities, gaps and counts. Source certificates
can independently compare the graph IDs and ordered operation tree before
consuming the actual lowered code.

## Supported typed subset and safety

The first fully checkable source profile is a final ClientModInitializer
with a private static int set to zero, a direct END_CLIENT_TICK lambda,
a player-null early return, a post-increment, comparison to any positive
i32 threshold, ordered literal chats, and reset to zero. The graph's
general bounded typed subset also admits int/boolean locals with explicit
initializers, exact lexical bindings including shadowing, if/else,
ordinary independent assignments and arithmetic, shared fields across
multiple direct pre/post tick callbacks, more than one private static i32
field, signed i32 literal including MIN, and literal initial values.

For mutable state, graph candidates require exact private static non-final,
non-volatile, unannotated int fields in a final top-level declared class
without unsupported superclass or static initializer. State field reads and
writes must be enclosed in admitted typed callback bodies. A field-usage
closure check iteratively invalidates connected callbacks if any of their
state is used in an unsupported callback or retained ordinary method;
class-literal reflection candidates are refused. Plan count, state field
count, arena sizes and nesting are bounded. A typed callback failure is not
silently handed back to a lexical matcher or partially emitted. Source
certification must still exclude arbitrary project side effects/unknown
reflection and prove whole-source/JVM equivalence before a complete source
candidate is accepted. Instance fields, volatile fields, long, general
Java casts/arrays/objects/method expressions, arbitrary loops, division,
short-circuit side effects, external field escapes and dynamic dispatch are
not guessed.

## Rust projection and semantics

For the canonical threshold profile the output is exactly the existing
Rust converter's original static AtomicI32 declaration and callback lines:

    static TICKS: AtomicI32 = AtomicI32::new(0);
    TICKS.fetch_add(1, Relaxed);
    if TICKS.load(Relaxed) == 3 {
        let _ = host.chat_line(Text::literal("Autoport counter"));
        TICKS.store(0, Relaxed);
    }

The early null guard precedes all mutation. Java int32 arithmetic wraps
rather than panics at overflow: AtomicI32 fetch_add/fetch_sub have that
behavior; generic expression arithmetic and local updates use explicit
Rust wrapping_add/sub/mul/neg. This is intentional when the old converter's
generic arithmetic previously emitted ordinary Rust operations or local
names; local names encode exact binding IDs instead of relying on
spellings. The first profile uses static state, not an approximation of
Java per-instance state; module state persists across factory creation.
The verified scope is serialized client tick dispatch; no cross-window
concurrent execution or complete game runtime claim is made.

## Reproduction and evidence

From `blood/`, after materializing the pinned native Java parser, run these foundation checks with Blood 0.0.29:

    blood test semantic --engine native --offline
    blood test semantic --engine vm --offline -k "Typed arena pure"

The CLI comparison requires part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`). In that later checkout, from `blood/`:

    blood check java-apps --offline
    blood lint java-apps --offline
    blood --frozen build hopper.java_apps.java_semantic.main -o ./hopper-semantic --offline

The native suite includes exact typed counter, multi-callback shared state,
multiple declaration ordering, local binding shadowing, arithmetic wrap,
retained state access and fixed-point invalidation refusals. A pure arena
projection test runs under the Blood VM as well as native; parser-backed
tests require the actual C service and native engine.

Run `semantic/typed_differential.py` with the native semantic executable,
pinned original Rust full converter oracle, Rust compiler, publisher-verified
OpenJDK25 bin directory and independent stateful fixture directory. It:

1. Rehashes and checks the original official-API-compiled Java JAR, source
   archive, each source and each class (major 69).
2. Checks exact original Rust hook bodies, static declarations, counts,
   and key inventory for all six fixtures (threshold 1/3, one/three messages,
   source 26.3 and 26.4.1).
3. Compiles the actual emitted Rust in debug and replays only tick/factory/
   instrumentation inputs from each independently recorded JVM trace. All
   six traces match exactly, including absent-player ticks, second factory
   static persistence, and instrumented i32 MAX-to-MIN wrapping.
4. Compiles an independently written pure Java arithmetic oracle via
   OpenJDK25 and actual graph-generated Rust, and compares identical
   five-tick traces for local int/boolean, add/multiply/subtract, condition,
   static write and overflow.
5. Compares a shared-state two-callback source against the actual original
   Rust converter, establishing exact hook/count/declaration equivalence.

The result stores the actual source fixtures, graph expressions/statements,
Rust output, SHA-512 of the executed binaries and Rust harness sources,
and the JVM/compiled graph traces. The standalone recording host is not
the stock SDK or a Minecraft launch. Stock SDK packing/registration and
runtime dispatch evidence are separate production checks.

The earlier 35-case emitter differential and six official key/cross-tick
differential fixtures were also rerun after typed routing; their exact
matches, known 26.4.1 HUD extension, and conservative refusal counts are
unchanged.
