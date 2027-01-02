# Owned Java method calls and original-compatible native converter integration

This is a bounded port of the original Hopper owned-method algorithms, not
a complete implementation of arbitrary Java calls. The central path uses
the same real native Java parser, immutable AST, typed ownership graph and
typed operation arena as the prior callback work. It preserves the original
feature-parity target and retains all unrelated existing converter output.

## Exact original primitives

`Method::key` is the supplied source file index and original method-body
start byte, not a simple method name or declaration start. The graph exposes
that key alongside the exact resolved method ID. `Own::take` subtracts
the original 1 MiB method-body expansion byte allocation and saturates at
zero on over-budget debit; a zero-byte debit at zero succeeds. The
`Own::start_again` reset returns the allocation to 1 MiB. This is one shared
pass budget, not a per-helper replenishment. Every syntactically expanded
helper occurrence consumes body bytes, including nested and cached-repeat
expansion; method caches reduce repeated IR construction, not the charged
expansion size. The graph reports remaining bytes. The original sizing
primitives are ported exactly; the original translator's broader allocation
timing and restart/fixpoint pipeline are separate and not declared fully
ported.

## Typed helper arena

`TypedExpr.op=="call"` contains exact graph `method_id` and ordered argument
expression IDs. The callback arena's `helpers` inventory stores each
`TypedMethod` with graph ID, original MethodKey, exact owner/name, declaration
and body AST references, typed parameters and their binding IDs/references,
return type, roots, locals and expanded byte cost. Helper statements use
`return_value` with a typed expression; all possible paths must return.
A helper may call another admitted static method, assign its own primitive
parameters (unless final) and initialized local variables, or use existing
typed arithmetic, comparison, branches and return expressions. The same
typed arena and primitive operation table are reused rather than substituting
source strings.

Admission requires unique graph-resolved static method ownership and exact
primitive int/boolean argument/return types. Same-arity ambiguity, recursion
or mutual recursion, native/synchronized/annotated methods, varargs,
unproved generic dispatch, constructors, unknown class receivers, inherited
class initialization or external helper fields/initializers are refused.
External helper classes must have no superclass, interfaces, fields or
static initializer. Same-owner static methods may be called from an already
initialized installer class; their admitted bodies are still pure and may
not read/write arbitrary fields, perform game/host calls, capture unknown
state or invoke external APIs. Depth, total body bytes, methods and arenas
remain bounded. This is deliberately not a full port of the original
`Translator::given` role/key/config/value ownership logic or arbitrary
`own_method` void/effect inlining.

Actual target Rust projection creates typed argument temporaries in Java
left-to-right evaluation order, before entering the helper. Unique graph
binding IDs prevent accidental capture or duplicate side-effect evaluation.
A labelled value block contains the actual typed helper statements, and a
return becomes a break to that exact call label carrying its value. Nested
calls have distinct labels; recursion is refused. Arithmetic is checked for
Java i32 wrapping independently of Rust build mode. The first original
single-return literal cases therefore preserve runtime behavior, while
some emitted Rust differs textually from the old substitution/retained
class strategy. New state-argument helper cases that the original emits
as TODO are separate improvements, never counted as old fidelity.

## Native general converter route

The new `hopper.java_apps.java_converter.main` uses the existing pure
converter's exact request parsing and version selection. It leaves existing
working hooks, class files, classes counters, settings, fragments, warnings,
custom event mappings and unrelated results alone. Only if the same hook
and source-file block inventory is fully graph-proved, the replaced block
has a legacy TODO, it has an exact typed owned-helper callback identity, all
graph callbacks were emitted without gaps, and key/state inventories do not
conflict, does it replace that hook body and corresponding hook counters.
The legacy class modules are retained. Existing converted blocks cannot
be silently replaced by a different projection. Unsupported recursion,
unknown ownership, ambiguous overload, explicit custom maps, unsupported
source/profile and resources fall back to the established native converter
rather than returning partial new output. A raw source graph has
`complete:false`, and the general adapter preserves the legacy incomplete
status. Complete package certification and actual game behavior remain
separate.

The old pure `hopper.apps.converter.main` remains buildable for direct
comparison. The normal build switches the existing `hopper-converter`
binary contract to the new native wrapper; no FFI grant is added to all
legacy converter consumers.

## Measured evidence

- Six fixtures supported by the actual original Rust converter (literal
  return, same-named parameter, two literal arguments, nested retained
  methods, branch return and cross-file literal helper) execute identically
  in actual JDK25 and both the original generated Rust and new graph/native
  adapter generated Rust.
- Three actual JDK programs with old explicit TODOs (parameter mutation
  and side-effectful argument, repeated argument evaluation order, and
  cross-file state-argument helpers with branch return) execute exactly
  with the new graph and adapter Rust. They are extensions over the tested
  old behavior, not claimed parity points.
- Actual source ASTs through the pinned Rust parser and literal extracted
  upstream MethodKey/Own budget functions verify exact keys/debits for all
  nine fixtures. Boundary/reset/saturation vector agrees with the native and
  pure VM tests. The oracle shim changes only the constant's test-module
  visibility; the extracted function bodies are literal original source.
- Four unresolved/already converted cases are byte-identical fallback. A
  separate native broad regression runs 279 existing converter fixture
  requests: config, command, official/custom event mappings, expressions,
  flows, hardening, mixins, version/source selection, state, rich values and
  the original converted starter Java fixture. Every output is byte-identical
  to the prior native converter. This is preservation proof, not an assertion
  that the prior converter already covers the full original starter fixture.

From `blood/`, run the foundation library checks:

    blood test semantic --engine native --offline
    blood test semantic --engine vm --offline -k "Owned byte budget"

Deferred to part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`):

    blood check java-apps --offline
    blood lint java-apps --offline
    blood test java-apps --engine native --offline -k "Native owned helper bridge" -k "Native bridge never"
    blood build hopper.java_apps.java_semantic.main -o ./hopper-java-semantic --offline
    blood build hopper.java_apps.java_converter.main -o ./hopper-converter --offline

Deferred to part 3 (integration; original series revision `d9b4b931166515463b6ad788be30b2d098343a56`) (legacy comparison executable):

    blood build hopper.apps.converter.main -o ./hopper-converter-legacy --offline

`semantic/owned_helper_differential.py` accepts these actual executables,
the pinned original full Rust converter oracle, Rust compiler, JDK25 bin,
actual pinned Rust Java AST parser oracle, upstream checkout and report file.
It compiles actual emitted target Rust without game SDK dependency for the
pure owned-value subset and compares actual Java runtime recording traces.
`semantic/native_adapter_regression.py` reuses authored prior fixture
definitions, not their execution loops. It compares complete native JSON
bytes, including the local official hook library projection. No Minecraft
launch or full feature parity is claimed.
