# Bounded listener state, arithmetic, collections and control flow

This is an incremental native Blood 0.0.29 implementation of selected ownership and
typed-expression logic in Hopper's Rust `core/src/convert/{java.rs,state.rs,classes/writer.rs}`.
It is not a Java compiler, and does not turn an arbitrary complete Java class into a
Horizon/Sunrise native mod. It preserves the converter's `complete = false` status.
Its output is the existing Rust hook fragment format, not a new runtime or host ABI.

## Supported subset

- A single supplied, lexable Java file with one top-level class and a direct Fabric
  START/END client-tick lambda can admit private/package-static `boolean`, `int`,
  and `long` fields with default or narrow literal initialization. Admission requires
  every lexical use of the field to be inside this particular listener. A field name
  reused by a local binding, another method, another listener or any other declaration
  cannot satisfy that proof. Public/protected, instance, multi-declarator, ambiguous
  class, static-import, class-literal and recognized reflective references are not handled.
  This is a conservative analysis of the supplied source, not a proof about externally
  loaded JVM bytecode, dynamically invoked reflection or missing source files.
- Admitted mutable primitive state has `AtomicBool`, `AtomicI32` or `AtomicI64`
  declarations in the converter's existing `variables` output. Reads use
  `load(Relaxed)`, writes use `store`, and integer increments/decrements/compound
  addition/subtraction use atomic fetch operations (wrapping fixed-width arithmetic).
  Boolean literal stores and toggles are supported. Int-to-long widening is explicit.
  Boolean conditions, integer comparisons and remainder by a positive literal are
  supported. Long-to-int narrowing and unknown arithmetic are not inferred.
- Static finals admit literal booleans and strings and bounded decimal integral
  constant expressions involving grouping, addition, subtraction and multiplication.
  Integer constant folding accounts for Java's 32-bit wraparound. Long expressions
  outside the verified narrow folding subset, division, hex/octal literals, symbolic
  constant dependencies and arbitrary method initializers stay unsupported.
- Ordinary local integer loops translate only when strict monotonicity is syntactically
  evident: a literal upper/lower bound, comparison `<`/`>`, and exactly the matching
  local `++`/`--` loop body. Existing host key-consumption loops are unchanged.
  Unproved loops remain inactive Java TODO comments.
- Local one-dimensional `int[]` created with a decimal length of 0–4096, or local
  explicitly imported `java.util.List<String>` created as `new ArrayList<>()`, may be
  admitted when their entire lexical use is known and nonescaping. Arrays support
  in-bounds constant indexing and assignments of a nonnegative decimal int, length,
  and indexed integer comparisons. Lists support literal-string `add`, `isEmpty`,
  and size comparisons. Rust vectors use `mut` when modified. Dynamic/negative/out-of-range
  indexing, passing the collection to another function, returning, rebinding, nested/captured
  uses, unknown constructors/methods, aliasing, multidimensional arrays, generics other
  than this exact string-list shape, and custom implementations are not inferred.
  The allocation restriction avoids generating unconstrained resource use.
- Field and collection migration is transactional across both Horizon and Sunrise
  branches: if any body statement remains TODO, or the translation cannot establish
  safe control flow, the candidate set is discarded and the body is retranslated
  without that state/collection. Ownership-sensitive unresolved code is deliberately
  retained rather than generated as partially executable Rust.

## Actual checks

Using the pinned Rust CLI built from the Hopper source and the standalone Blood
converter's native executable, the six-field comparison
(`hooks`, `key_defaults`, `statements`, `converted`, `kept`, `classes`) yielded:

| Corpus | Exact |
|---|---:|
| 29 new state/flow/collection fixtures | 19/29 |
| 14 previous Mixin fixtures | 14/14 |
| 21 previous converter fixtures | 19/21 (unchanged) |
| All package tests, Blood VM | 45/45 |
| All package tests, Blood optimized native engine | 45/45 |
| Generated positive Rust hook fragments compiled and executed | 13/13 |

The ten new nonexact cases are listed in `state-differential-results.json`.
Four emit the same operations and counts but intentionally improve the generated Rust by
adding `mut` to vectors that are modified. The original Rust CLI emits non-mutable
bindings in these fixtures, which cannot compile with the following index assignment
or `push`. The remaining six are conservative safety/retention divergences:
an extra unknown-control-flow warning; an unproved loop's Java TODO grouped with its
local declaration; an escaping array; a dynamic array index; a definitely out-of-bounds
array access; and an escaping list. The last four do not emit collection operations
where the Rust converter does. Exact output equality is therefore not asserted for
these cases.

The differential projection deliberately follows the actual Rust CLI JSON, which
does not include `variables`. The evidence additionally records Blood declarations,
and native/VM tests assert state declarations. `state_generated_rust.py` independently
builds 13 selected emitted hook bodies plus declarations with the actual Rust compiler
and minimal local host stubs. It executes every positive fragment and checks selected
atomic traces, fixed-width wrapping, string output and termination. This is a Rust
syntax/ownership/runtime-fragment test, not native HMod ABI/game execution.

## Reproduce

From this Blood package, with Blood 0.0.29 and Clang/LLD 19 available:

```sh
blood check
blood test --engine vm
blood test --engine native --release
blood build hopper.apps.converter.main --release -o /tmp/hopper-converter
python3 state_differential.py --rust /path/to/pinned/hopper --blood /tmp/hopper-converter --upstream /path/to/pinned/hopper-source > state-differential-results.json
python3 state_generated_rust.py --rustc /path/to/rustc --report state-differential-results.json
python3 differential.py --rust /path/to/pinned/hopper --blood /tmp/hopper-converter --upstream /path/to/pinned/hopper-source
python3 mixin_differential.py --rust /path/to/pinned/hopper --blood /tmp/hopper-converter --upstream /path/to/pinned/hopper-source
```

The isolated evidence was produced against the pinned phase-three upstream Rust source
at commit `f489b1c` using Rust 1.101.0, Blood 0.0.29 and Clang/LLD 19.1.7.
Neither the fixtures nor the generated-Rust harness invoke the game, download mods,
write a remote repository, or enable unsupported converter paths.

See the subsequent [owned live enhanced collection iteration](LIVE-COLLECTIONS.md) checkpoint for the proven fixed-index live array writes and exact-bound nonstructural ArrayList.set exception to the historical nested-write refusal.

See [source-ordered owned collection calls](BOUNDED-COLLECTION-CALLS.md) for the subsequent fresh List/Map/Set linear proof, exact per-use bounds and non-null literal key membership, and runtime-verified default/mutation semantics. The prior live iteration proof remains separate.

See the [source-proven nullable hook String](NULLABLE-HOOK-STRING.md) checkpoint for exact local identity and conditional non-null reads, guarded nullable map lookups, short-circuit and direct early-return dominance. The existing whole-listener refusal and sibling-scope proof remain distinct.

See [retained primitive state and source-typed local writes](RETAINED-PRIMITIVES.md) for the exact original mixed-width and overflow captures, prior declaration identity, typed integral and primitive boolean compound writes, plus verified Java-width state and observation order. Closed ownership and repeated-scope guards still apply.
