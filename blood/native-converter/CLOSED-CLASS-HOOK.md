# Closed static class hook statement bridge

The original Rust translator's `Translator::typed` supplies class methods and retained field facts to a class writer, attempts a whole statement and commits written/used symbols only when the transaction succeeds. The native Blood path previously had a separate AST class writer and specific immutable-instance/list routes but no comparable class-bound typed statement path for stateless scalar static classes.

This route is deliberately smaller than the original generic fallback:

- A complete supplied-source graph, two class identities at most and an exact Fabric tick registration identify the callback and its receiver. A helper class has only ordinary static methods, no fields or initialization blocks, no inheritance/interface dispatch, and no unproved calls or mutable receiver state. The helper's scalar argument/return signature and emitted method come from the actual AST writer.
- The typed hook frame carries source-node-keyed `CWBoundCall` entries, each referencing an admitted method ID and fully qualified emitted path. The client pause call is proved by its callback parameter binding. No arbitrary Rust string replacement or assumed class-marker identity is used.
- A typed statement is attempted against the whole callback frame. The bridge compares every original output line to its exact source-derived TODO span or byte-identical already-converted statement lines. Failed typing, unmatched spans, stale or ambiguous receiver facts, class module collisions, or mismatched counters abort the entire candidate transaction. No tentative class, method-use, locals or counters leak into the accepted report. The legacy path remains authoritative for unsupported Java.
- This bridge admits integer/boolean scalar logic in tightly bounded static classes. General class constructors, instance ownership, nullable data, retained fields, cross-class side effects, Graphics bridges, other hooks and arbitrary mixed TODO postprocessing remain outside the proof. A separately emitted class module is accepted only if its existing emitted bytes and counters are identical to the new class proof; we never replace incompatible accepted class code.

Reproduce against the actual integrated CLI, a build of the original Rust CLI, and a preserved prior native folder CLI:

```sh
python3 blood/native-converter/closed_class_hook_differential.py \
  --native /path/to/hopper-blood --prior /path/to/prior-hopper-blood \
  --rust /path/to/original/hopper --rustc /path/to/rustc \
  --out /tmp/closed-class-proof.json
```

The differential projects the original/actual folder CLI reports, explicitly records prior native folder behavior and compares compiled emitted class and tick-hook Rust in a deterministic host stub with 5,001 integer and two pause-gate cases per admitted fixture. This is not an in-game SDK execution, compiled mod or complete port claim. Two focused native unit tests exercise successful typed admission and byte-for-byte candidate rollback for storage, initializer and receiver/proof failures.

## Actual integrated wave-6 receipt

[The recorded default CLI differential](closed-class-hook-proof.json) compared
nine fully imported candidate/control cases against the unchanged Rust CLI and
the preceding native CLI. Four newly admitted nested-helper cases matched the
original class files, hooks and report counters exactly (including mixed legacy
direct lines and reassignment); all four separately compiled generated Rust
fragments gave the same 20,012 combined runtime rows (5,003 per fragment),
including the host pause-check count and short-circuit behavior. Four refusal
cases and one two-file class-module control were unchanged from the previous
native CLI. That last source's earlier independently emitted class module has
different bytes, so substitution was refused instead of silently changing it.
The native focused tests passed 2/2 with no skips or refusals.
