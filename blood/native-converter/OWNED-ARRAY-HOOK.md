# Bounded owned primitive arrays in typed tick hooks

The original class writer can write array creation, index, and element updates
from typed values. Native Hopper previously handled literal-index local integer
arrays lexically, but rejected the original array_dynamic_index fixture because
the index was a local variable. Some original accepted array reports themselves
emit an immutable Rust Vec before changing it; copying such code would not be a
valid compile-ready port.

This native route applies bounded source analysis and the real AST writer:

- Only fresh one-dimensional int or boolean arrays owned by callback-local
  bindings are admitted. Allocation lengths must be known, nonnegative and at
  most 4096, with a combined 8192-element bound. Literal array initializers are
  supported. A dynamic but proved length attaches a source-node-keyed size
  fact to the typed writer; it is not a fabricated literal or an unchecked
  arbitrary size.
- Scalar and array identities use exact semantic binding IDs. Integer
  arithmetic, index reassignment and element values are propagated forward;
  every index must have a known in-range integer value at its precise use.
  Both branches are validated and their facts are intersected conservatively
  before subsequent reads or writes. Unknown values cannot serve as indexes,
  sizes, or arithmetic operands. Overflow, unchecked division, unsupported
  loops and capturing closures refuse rather than creating guessed code.
- Array references are never ordinary values: only the element and length of
  the exact owned array can be used. Rebinding, aliasing, external escape,
  object arrays, nested arrays, and unknown methods refuse. The sole external
  call in this bounded proof is the exactly bound Fabric tick callback's
  client pause query. All steps use the established class AST expression and
  statement writer, including mutable Vec declarations and dynamic index
  casts whose bounds are actually proved.
- The transaction shares the earlier exact written-line / source TODO matcher.
  When a prior whole callback was one grouped TODO, the alternative requires
  an inert original block, its exact raw trimmed source-body projection,
  zero converted statements and one original counted statement. No partial
  arbitrary text replacement occurs. Existing complete reports are untouched.
  Key metadata not used by the new hook is preserved as original.

The original unproved array casts, missing mut on an updated Vec, all primitive
types, runtime-unknown bounds and retained or aliased shared array storage are
not all implemented. The route explicitly retains existing behavior when
proof fails. This is a deliberate safe subset and not universal Java
array lowering.

## Reproduce

```sh
python3 blood/native-converter/owned_array_hook_differential.py \
    --native /path/to/new/hopper-blood \
    --prior /path/to/previous/hopper-blood \
    --rust /path/to/unchanged/original/hopper \
    --rustc /path/to/rustc --java /path/to/java \
    --out /tmp/owned-array-proof.json
```

The harness executes original and native folder CLI reports, real JVM source
execution and actual generated Rust compilation/execution. Local instrumentation
records array contents and pause-query counts after the original operations.
The original raw compiler result is separately recorded; an explicitly labelled
diagnostic-only mut correction to the original generated vector is compared in
additional cases, never silently claimed as the original output. The original
array fixtures in the existing state differential data are replayed against
both actual CLI versions. Neither runtime stub claims Minecraft gameplay or
complete Horizon/Sunrise SDK parity.

## Recorded integrated verification

[Actual default CLI / JVM / generated Rust receipt](owned-array-hook-proof.json):
eight newly admitted cases previously converted zero statements; all now
recover the original Rust translator's statement counts (40 total). All eight
actual generated native Rust fragments compile and their 38 observations
(16 runtime executions, both host pause states for each fixture) match the real
JVM, including observed array mutations, boolean elements, two independent
arrays, index reassignment, length-derived index, and conditional updates.

All eight raw original Rust fragments refused compilation with E0596. The
separately labelled diagnostic oracle adds mut solely to each updated Vec's
declaration: seven of the eight complete reports then match the actual native
report exactly; the eighth differs only in parentheses around the length cast.
After that diagnostic-only correction, the original generated Rust runtime
also matches the JVM on every case. Ten guard/control reports remain unchanged
from the previous native CLI. Five of six historical array fixtures are
unchanged, with the original dynamic local index fixture now genuinely typed
and compile-ready. Five focused native tests pass without skips or refusals.
