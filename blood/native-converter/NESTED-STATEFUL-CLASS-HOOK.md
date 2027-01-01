# Source-keyed retained class linking in Fabric tick callbacks

This route reuses the actual mixed retained-state typed writer, against
the original nested class's semantic graph, and atomically links the
finished class into an original Fabric tick callback. It does not extract
a new Java source string or replace encoded class-name markers. The callback
and retained class are independently type-checked against the same source
method/field IDs, then emitted as one report transaction.

Initial supported enclosure is a complete, single supplied source file,
one ordinary `ClientModInitializer` with its sole direct registered START or
END tick lambda, and one static nested, non-public retained class. The
enclosing class has no fields, extra methods, constructors or initializers.
The nested class's complete methods and fields must pass the mixed retained
class proof, including independently initialized primitives, nullable String,
private final `List<Integer>`, and fixed primitive arrays. Standard boxed
Integer and explicit or diamond ArrayList constructor arguments must resolve
to their actual Java identities. Incomplete or wildcard-import ambiguities
are refused. Java String reference identity comparisons are not translated as
Rust value comparisons.

The implementation closes direct `State.tick` and `State.size` calls and
their transitive, source-keyed exact static method dependencies. It emits
one original-compatible `Kept` storage path per state field, and every
admitted method accessing the field shares that path. No external field use,
instance-qualified call, unresolved method, escaping collection reference,
or omitted initializer/runtime method enters the proof. Callback arguments
and return projections are int/bool or void; nullable String snapshots remain
admitted inside supported class methods. The initial callback supports
whole typed scalar statements and simple conditional control flow, including
short-circuit pause tests. Values read/updated through static methods are
evaluated in Java order; signed integer arithmetic uses explicit wrapping.

The report transaction only accepts an empty earlier class projection and
one original hook block. Every original TODO source span or already-converted
byte-identical step must be accounted for with its source statement count.
The legacy conditional-continuation diagnostic may be consumed only if it
immediately follows the corresponding failed simple AST if/return statement;
the complete remaining callback must also be typed. Unexpected diagnostics,
missing/extra spans, other callback/module outputs or unsupported loader
selection leave the prior report unchanged. The class and hook are committed
together only after the entire transaction succeeds.

## Reproduction

```sh
python3 blood/native-converter/nested_stateful_class_hook_differential.py \
    --native /path/to/hopper-blood \
    --prior /path/to/previous/hopper-blood \
    --rust /path/to/unchanged/original/hopper \
    --rustc /path/to/rustc --java /path/to/java \
    --out /tmp/nested-stateful-class-hook-proof.json
```

The harness compiles the actual supplied Java source with minimal Fabric
registration and pause-state stubs, registers and fires the callback on a JVM,
and compiles the actual emitted original/native Rust class and hook using the
unchanged original Kept runtime. It compares retained counter, nullable String
snapshot, List length/latest value, array elements and pause-call counts over
5,001 ticks plus initial state. The Java reflection reads private fields only
as a diagnostic observer; it is not an admitted converter operation. Native
debug and original release Rust are compared to actual JVM observations. The
original debug overflow behavior is also recorded, not silently patched.

This bounded proof does not assert arbitrary nesting/multiple state
classes, other loader callbacks, game/SDK deployment, thread scheduling,
reflection, arbitrary Java exceptions or general application parity.

## Measured final integrated receipt

`nested-stateful-class-hook-proof.json` records the final integrated native
CLI SHA-256
`82c1d2f11be265889431b1c543add3a2175c73a6ed55d70a602383127edd5f12`.
The three supported callbacks emit one complete retained class apiece and
convert 6, 4 and 5 statements (previously 2, 0 and 2). Native generated Rust
in debug and original generated Rust in release matched the JVM across all
15,006 state/host observations (5,002 per fixture). Native explicit wrapping
and retained getter calls need not match original inlined Rust text
byte-for-byte; the original debug Rust overflowed in all three cases.
All sixteen refusal/control reports were unchanged compared with the prior
native release.

`nested-stateful-class-hook-regression.json` contains the corresponding
replays of the previous standalone retained-class and linked-class suites
against this same SHA. All thirteen standalone reports remained unchanged,
including three JVM/native/original release runtime comparisons and ten
negative controls. All six previously exact linked stateless hook reports
still matched original output and runtime; all five previous linked guard
reports still matched their pre-feature baseline. The quote route retained
the exact original report and all 5,001 compiled runtime rows. The eight
focused native tests passed (four prior and four new, with transaction
rollback guards).
