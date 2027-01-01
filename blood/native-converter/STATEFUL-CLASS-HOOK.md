# Source-keyed retained static class lowering

The original captured class case 68 has a mutable integer counter, initially
null String, private static final List<Integer> initialized to an empty
ArrayList, and a fixed integer-array literal. The original translator accepts
the captured source despite missing List/ArrayList imports; that text is not
standalone valid Java. This route requires the standard Java types to be
resolved by the supplied-source graph. The fully imported equivalent retains
the exact original field and method bodies and produces a genuine closed
stateful class, not a hand-written example.

- Static field identities and every admitted use come from the semantic AST
  graph. Source-node-keyed field and list-operation bindings are carried to the
  actual CW expression/statement writer. Retained primitives and nullable
  strings use the existing original Kept interface; static constants are emitted
  first. Nullable String uses Option<String>, including an initially null value,
  null resets, null guards, and actual returned snapshots.
- An empty private static final List<Integer> is represented by Kept<Vec<i32>>
  only when the exact declared type and constructor are verified. Its identity
  does not escape: add/clear as statements and size/isEmpty as scalar values
  are admitted, arbitrary collection operations and aliases are not. Arguments
  reading retained values are evaluated before the write lock. In particular,
  SEEN.add(SEEN.size()) cannot acquire that same lock while it is held.
- Final primitive array literals are emitted as fixed read-only slices only
  when no mutation or alias is admitted. A private final owned array with
  proved literal-index mutation uses Kept<Vec<T>> and computes the new value
  before a change closure. Each index is checked against the initializer
  length; outer field replacement, public mutable array exposure and dynamic
  or out-of-bounds indexes refuse. Local arrays are not admitted by this
  retained class proof; local declarations must resolve to supported scalar
  int/boolean/String, and every array access must resolve to a proved retained
  array identity.
- Independent literal/fresh initializers preserve sequential Java class
  initialization without calling unknown code. Integer arithmetic is explicit
  wrapping rather than depending on Rust release mode. Unchecked division,
  unknown methods, inheritance, external aliases, reflective/capture use,
  object construction in methods and incomplete method/field proofs refuse the
  complete candidate. Previously emitted unrelated class modules are not
  changed. Tested scope is a closed supplied standalone class with sequential
  method calls; no general external Java class, thread or game lifecycle
  equivalence is claimed.

## Reproduce

```sh
python3 blood/native-converter/stateful_class_hook_differential.py \
    --native /path/to/new/hopper-blood \
    --prior /path/to/previous/hopper-blood \
    --rust /path/to/unchanged/original/hopper \
    --rustc /path/to/rustc --java /path/to/java \
    --out /tmp/stateful-class-proof.json
```

The harness converts actual source files with both default CLIs, compiles
native and original class files using the unchanged original Kept runtime,
and executes the same method sequence in a real JVM. It exercises 5,011 state
observations per case, including signed 32-bit overflow and nullable state
transitions. Java reflection is diagnostic instrumentation to observe the
private list and, where applicable, array; it is not a claimed convertible
operation. Actual native debug Rust is compared to JVM and actual original
release Rust. Original debug Rust results are recorded separately, including
its overflow panic. The optional prior class-capture JSONL is replayed with
the unchanged original CLI, the previous native CLI and the final integrated
native CLI, and all previous exact reports must remain exact.

## Measured final integrated receipt

See `stateful-class-hook-proof.json`. On the hardened integrated native
binary SHA-256 `b942f535847eb88c37f9108d6b558e589dcbbf2eff318db449e4adc23602d6b2`,
all three complete native classes matched actual JVM and original release
Rust across 15,033 observations total. All ten negative/control reports
were unchanged from the prior native release, including local array
refusal. The 69 captured class cases retained every prior exact report;
68 of 69 reports were unchanged and the independent HUD lane changed one.
The focused native tests passed 4/4. These numbers represent this bounded
proof, not full retained-state or Java application parity.
