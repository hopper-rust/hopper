# Linked class paths in native typed hooks

The original calls `Ready::all_needed` to close method/field dependencies and
`Names::written` to replace symbolic class references with allocated module
paths after the writer commits. The new native route handles a bounded
stateless multi-class subset without encoding textual marker strings at all.

- Every admitted call is resolved by the supplied-source semantic graph to an
  exact class and method identity, verified access, static receiver, and
  matching primitive signature. Its source-node-keyed ABI receives a typed
  Rust target from the same class-name/module allocation used for output.
- The AST method writer records only successful used-method IDs. The hook
  writer closes the direct use graph over transitively called methods and
  complete wanted classes; all candidate helper classes must be reached.
  Storage, unproved calls, classes with initialization/inheritance, overload
  collisions, name/module collisions and unproved external receiver
  evaluation refuse. A namespace-only static nested-class carrier can be
  omitted because it has no methods, fields or runtime initialization.
- Generated code uses `Self::name` for the same class, the resolved type name
  for another class, and actual `use super::module::Type;` imports for other
  source files. Hook call paths use `classes::module::Type::name` directly.
  Class order follows the original declaration traversal. Module/path
  conflicts and already emitted differing class modules are refused rather
  than silently rewriting valid output.
- The previous closed-class route and this new multi-class route share the
  same transactional source-span matcher. Every legacy hook line must be
  accounted for by its exact source TODO or a byte-identical already-written
  statement; inherited counters are checked. The actual `can_be_typed`
  original AST-kind predicate rejects line/block comments and break/continue
  statements before typed statement lowering. Any failure returns the
  unchanged original Blood projection, including class files, hooks, locals,
  method-use evidence and counters.

No retained field dependency, instance dispatch, arbitrary graphics or
full Rust class-name collision-renaming proof is claimed. The existing
one-class, nested value, static state and explicit compatibility routes remain
available.

The original quote-end parser already had a structural Blood implementation
in `cw_end_of_text`; the new tests check its exact byte offsets against the
actual unchanged Rust declaration, including slash parity, escaped quotes and
non-ASCII text. A separate real class conversion concatenates an escaped quote,
number, closing quote and literal into a single Rust `format!` expression by
the actual `cw_join` path. The native test explicitly confirms the pure
portable converter cannot emit that class and the native AST augmentation can.

## Reproduce

```sh
python3 blood/native-converter/linked_class_hook_differential.py \
    --native /path/to/new/hopper-blood \
    --prior /path/to/previous/hopper-blood \
    --rust /path/to/unchanged/original/hopper \
    --rustc /path/to/rustc \
    --out /tmp/linked-class-proof.json
```

The harness compares the full projected folder CLI results and separately
executes generated Rust in a deterministic host stub over 5,001 integer
inputs and two pause/short-circuit observations per linked fixture. The
escaped-quote class method is separately compiled and executed on 5,001
inputs. This does not execute Minecraft or claim a completed mod.

## Recorded integrated CLI proof

[The wave-7 actual default CLI receipt](linked-class-hook-proof.json) records
six newly admitted fully imported fixtures matching **the full original JSON
report**, not just a substring or a class helper. These cover two linked
classes in one module, a mixed already-written prefix, a negative
short-circuit input, three transitively linked classes, a same-class plus
foreign method, and a real imported nested helper in another file. All six
separately compiled generated Rust outputs matched each other across 30,018
runtime observations. Five control/refusal reports matched the previous
native CLI's complete JSON, including the separate-file earlier class-module
conflict, unknown receiver or method, retained field and name collision.

The actual escaped-literal Quote.render class report also matched the full
original JSON report, with 5,001 matching compiled runtime lines. Eight
additional quote-end offsets were reproduced by compiling the actual
unchanged Rust declaration; the native parser and Rust-reference expected
values agree. Seven new native focused tests passed (three linked graph tests,
the AST predicate, two quote scanner/assembly tests and the actual escaped
literal native class route). Two prior one-class typed-hook tests passed after
sharing the statement commit transaction.
