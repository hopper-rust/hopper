# Cross-class retained-state linkage

The retained-state Fabric tick route now supports a bounded set of two to
four sibling static nested classes in one complete supplied source file
(in addition to the original one-class profile). Every retained field and
each typed class method is prepared against its actual semantic graph
identity before any code is written. The exact source method ID and static
class receiver determine foreign class calls; a class is never linked by
replacing a marker or by flattening guessed source text.

The initial enclosure remains a regular `ClientModInitializer` with one
sole directly registered tick lambda, no outer fields or other methods,
and non-public static nested classes with no unknown base or runtime
initializers. Each sibling must pass the complete retained class preparation
and writer. A sibling with no retained field can act as a scalar static
utility. The whole admitted set must contain retained state, and every
sibling must be reached in the actually traversed exact method-call graph.
The renderer emits all complete methods of each class in the same module, in
the original reverse nested declaration order. Distinct Rust class names are
checked before generation; no previously emitted module is replaced.

Retained state may belong to multiple siblings. Each class retains its
own source field IDs and scope, and direct use of another class's retained
field is refused. Every initializer is an independent scalar literal,
null, fixed primitive array, or fresh standard empty List of boxed Integer;
an initializer calling a sibling or referencing external state is refused,
so lazy Kept initialization cannot reorder observable Java effects in this
profile. Foreign methods receive and return only resolved int, bool or void.
No collection reference, nullable String, instance-qualified static
receiver or unknown external call is passed across this boundary.
The complete class method body writer records consumed exact method IDs;
the callback traverses those dependencies transitively, including class
reference cycles whose actual method chain is acyclic. Scalar wrapping,
retained List snapshot and array update ordering use the established typed
retained class writer.

The existing single whole-hook/module transaction remains the sole
admission boundary. A failed proof cannot publish any of these sibling
classes, inject another independent variable, or replace arbitrary hook text.
The earlier exact source-span, original statement-counter, continuation
diagnostic and unsupported-loader checks are unchanged.

## Reproduce

```sh
python3 blood/native-converter/cross_stateful_class_hook_differential.py \
    --native /path/to/hopper-blood \
    --prior /path/to/previous/hopper-blood \
    --rust /path/to/unchanged/original/hopper \
    --rustc /path/to/rustc --java /path/to/java \
    --out /tmp/cross-stateful-class-hook-proof.json
```

The fixtures exercise a retained State, independent retained Ledger, and
pure Calc helper; a direct and transitive pure sibling helper; and a mutual
class reference with acyclic method dependencies. The harness compares
actually registered Java callbacks in a JVM with minimal Fabric API stubs
and the generated Rust hook and original Kept runtime. It observes both
retained identities (including independent Ledger tally), nullable state,
list length/tail, array elements and host pause-call count over initial state
and 5,001 callbacks. Native debug explicit wrapping is compared with original
release Rust and JVM; original debug overflow outcomes are separately
recorded.

This bounded route does not claim general cross-package/multi-file retained
class linking, side-effecting Java initializers, arbitrary external
instances/aliases, class-loading concurrency, exception parity or game
deployment.

## Measured integrated receipt and previous frontier

`cross-stateful-class-hook-proof.json` records integrated native CLI SHA-256
`75bc9d9229d0fde2355593eed29a1c5b247ac8f818ef41b4df89c7e69a75486c`.
All three cross-class fixtures produced complete modules containing 3, 2
and 3 classes; callback statements converted 6/4/4. Their actual generated
native debug Rust, original release Rust and JVM observations matched over
15,006 rows; all fourteen new refusal/control reports were unchanged from
wave10-final. The original debug overflow results are retained in the
receipt rather than modified.

The old linked-stateless suite's exact `retained_field` negative is now
an intentionally supported frontier: Calc has one retained int, Numbers
calls its proved method, and the entire set is closed. The old stateless
route still refuses retained fields; the new retained-state route emits
the stock Kept ownership and full 3-statement callback. The primary receipt
contains the exact previous source and separately compiled JVM/generated
Rust proof over 5,007 observations, including signed extremes and callback
pause-call counts. This is not an untested relaxation of the old guard.

`cross-stateful-class-hook-regression.json` records all 19 previous nested
stateful full reports unchanged from wave10-final, all 13 previous
standalone stateful full reports unchanged, and all six previously exact
linked-stateless original/runtime cases still exact; the remaining four
linked control reports are unchanged. The previous quote route remains
exact with 5,001 compiled rows. The strict old linked differential script
reports one changed control because the specific retained-field frontier
is now admitted; the new `cross_stateful_class_hook_regression.py` checks
the unchanged cases and requires the exact old source, matching converted
hook, complete emitted class and actual JVM/Rust runtime proof for that
single advancement. This adjudication passed. All 12 focused native tests
passed (8 previous, 4 new).
