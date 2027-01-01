# Separate-source retained-state class linkage

The exact-source retained-state hook proof can now link public static nested
helpers in up to four supplied source files. The initial cross-file enclosure
is deliberately specific: a single ordinary Fabric ClientModInitializer with
the sole direct tick registration; zero or more of its local static nested
retained classes; and publicly visible static nested classes in inert public
top-level namespace carriers in other files. A foreign carrier must have its
public Java class's exact filename, no fields, methods, runtime/static
initializers, annotations or inheritance, and only public static nested
declarations and comments in its body. Every supplied class/file must be
accounted for by the owner, carriers and complete reachable class set.

Every class's existing retained-field, initializer and complete-method proof
is reused on its actual source AST and semantic graph. Foreign class receivers
must resolve to the exact supplied class method identity; cross-file calls
require a non-wildcard explicit import of that public nested class, a simple
class receiver, and a public method. The initializer and direct field-use
guards remain unchanged. Only scalar int/bool/void values cross class
boundaries; nullable Strings and owned List/arrays remain in their source
owning retained class. Unresolved, instance-qualified or visibility-invalid
calls, aliasing, shared/side-effecting initializers and direct foreign field
uses cannot enter the finished module set.

The whole used method closure determines actual generated class dependencies.
Each file's proved class bodies are emitted in original declaration order;
each cross-file dependency is resolved to the exact generated module name
and imported once as sorted `use super::<module>::<class>;`. All generated
class and module names are collision checked before admission. Callback
calls use the exact `classes::<module>::<class>::<method>` path. The original
whole-hook span/count/rollback transaction still commits every module and the
complete callback together. No prior class projection is overwritten; in
particular, existing top-level helper modules, complete or partial, are
preserved by the empty-class-projection guard.

## Reproduce

```sh
python3 blood/native-converter/multifile_stateful_hook_differential.py \
    --native /path/to/hopper-blood \
    --prior /path/to/previous/hopper-blood \
    --rust /path/to/unchanged/original/hopper \
    --rustc /path/to/rustc --java /path/to/java \
    --out /tmp/multifile-stateful-hook-proof.json
```

The first fixture uses demo/Main.java State, explicitly imported
support/Support.java Ledger with independent retained tally and a transitive
explicitly imported util/Utilities.java Calc. The second directly calls the
foreign public Ledger from the callback as well. The third uses two distinct
source files and retained identities. The actual supplied Java files are
compiled on a real JVM with minimal Fabric registration and pause-state
stubs. Native/debug and original/release generated Rust modules and callbacks
are separately compiled using the unchanged original Kept runtime. The
observations include both class counters, List size/tail, nullable String
snapshot, array elements and host pause-call counts over 5,001 callbacks
and the initial state. Original debug overflow is recorded independently.
The original full reports, emitted module names/order, hooks and generated
module text are retained in the receipt; explicit native wrapping or
preservation of a method call rather than original inlining can produce
intentional text differences despite matching runtime.

This profile does not cover arbitrary top-level foreign classes/previously
emitted modules, non-static nested receivers, wildcard/private imports,
external aliases, external class initialization, class loading concurrency,
arbitrary Java exceptions or game deployment.

## Measured final integrated receipt

`multifile-stateful-hook-proof.json` records the final integrated native
CLI SHA-256
`dee2238bc1a604e735772680c369e60044eb139a1976e2a13757a68b5f06a567`.
The three fixtures emit 3, 3 and 2 modules, and their full callback
conversion increases from 2, 0 and 2 to 6, 4 and 4 statements. All three
match the original full non-code report projection, exact named module
order, module imports, class names, public method/constant signatures and
hook/file counts. Original and native raw full reports are retained; the
intentional explicit wrapping and method call versus inlining differences
are not called byte-equal. Actual native debug Rust, original release Rust
and JVM agree across 15,006 state/host observations, 5,002 per fixture.
Original debug Rust overflows in all three. All 14 negative/control full
reports remained unchanged from the previous native release.

`multifile-stateful-hook-regression.json` records 60/60 previous standalone,
nested, cross-stateful and linked-class actual full reports unchanged from
wave11-final. The 10 previously exact full original reports remain exact,
with no losses. It also records a complete rerun of the previous wave11
cross-stateful three positive and newly supported previous retained-field
runtime fixtures: all 20,013 runtime observations again match JVM and
original release Rust, and all 14 prior cross controls remain unchanged.
The full 15 focused native tests passed (12 previous plus 3 new). A final
targeted three-test rerun also verifies the existing top-level class module
projection is preserved byte-for-byte.
