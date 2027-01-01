# Bounded Java listener body control flow

This native Blood 0.0.29 slice extends the prior structural Hopper converter.
The rules correspond to the admitted portions of upstream
`core/src/convert/java.rs` and `core/src/convert/classes/writer.rs`, but
do not claim arbitrary control-flow analysis, full Java semantics, native
HMod ABI validation or a real-game test. Unsupported constructs remain
inert Java TODO; `complete` is false.

## Supported and bounded constructs

- A counted `for (int i = first; i <|<=|>|>= last; i++|--i)` becomes a
  Rust range (including descending ranges). The start and end must be
  decimal i32 literals or exact, previously initialized immutable local
  integer values whose unchanged values are provable. The body cannot
  rebind or mutate the induction variable or endpoint. A literal-proven
  maximum of one million iterations is enforced, and inclusive
  `i32::MAX`/minimum boundary cases that would wrap under Java are not
  admitted. Nested constructs must also translate completely. The broader
  Rust fallback for arbitrary updates, assignment-based init and dynamic
  conditions is deliberately not guessed.
- Enhanced `for (int item : items)` works over the exact previously
  admitted fixed-size owned local `int[]`. Elements are copied with
  `.iter().copied()`. The collection cannot be changed, aliased, or even
  referenced inside the iteration body; the scalar loop binding cannot
  escape or be mutated. Only primitive int arrays are admitted here,
  not general Iterable, user-defined collections, or enhanced string lists.
- Ordinary `while` loops can have known operations before a syntactically
  mandatory terminal increment/decrement matching a strict or safely bounded
  inclusive condition. There is no unknown progress update or continuation
  that could skip it. The bound is a literal or proven steady local value.
  The proof establishes mathematical termination for the counter rather than
  limiting all ordinary while loops to a fixed runtime iteration budget.
- A constant-true loop is admitted only when it has a known unconditional
  terminal exit and no skipped progress. The host's queued key-click loop
  remains supported if its translated condition is **exactly** the single
  consumption call. An alternative/held-key condition cannot accidentally
  be treated as a finite queue. A partial key loop may preserve the existing
  valid TODO-body/known-return behavior, but unknown break/continue or unsafe
  alternate conditions keep the entire loop inactive.
- `do { ... } while (...);` supports a known constant-false body or a
  monotone counter with a provably safe initial value. The post-test is
  explicit in Rust and the body executes first. Unproved first-iteration
  overflow, continuation semantics, unknown calls or missing progress retain
  the original Java. A terminal exit omits an unreachable post-test.
- Exact unlabeled `break;` and `continue;` are admitted only in a proven
  loop scope. Known `return` inside a loop retains its hook return semantics.
  For a Fabric allow listener, direct lambda boolean expression or known
  `return expr;` becomes `return if expr { Flow::Continue } else {
  Flow::Cancel };`. An unknown allow return is not guessed.
- Narrow integer switch **statements** support arrow cases and colon groups
  with stacked empty labels, literal integer patterns, optional default and
  no fallthrough. A terminal unlabeled colon break is removed and counted
  as converted; nested switch-target breaks, duplicate patterns, mixed arrow/
  colon mode, fallthrough, switch expressions/yield, and unknown arms remain
  Java. The subject is evaluated exactly once in a Rust match. Only known,
  complete arm bodies translate.
- A naked Java block keeps a literal Rust block, so local bindings do not
  leak past the block. Simple nested int/boolean literal declarations are
  admitted with proved local scope; uncertain mutation, conflicting names,
  unknown uses and arithmetic overflow risks roll back these locals. Known
  `else if` is flattened, and a literal `assert true;` disappears without
  adding any observable behavior.

For the new flow constructs, a conservative worst-case increment/decrement
bound is checked for known outer integer locals where plain Rust updates
would otherwise differ from Java's wrapping arithmetic. Initial values,
write counts and finite iteration bounds must establish safety; uncertain
initial state, mixed rebinding/bitwise assignment, nested amplification,
and signed overflow stay Java. Existing typed expression/atomic helpers
retain ownership of arithmetic conversion. This is intentionally not a
general data-flow or termination proof.

Unsupported exceptions (`throw`, `try/catch/finally`), synchronized blocks,
unresolved conditions and nonlocal exits are never made executable from
partial guesses. The converter retains following code as TODO when an
unresolved control transfer could invalidate its execution. Unknown ordinary
loops and switch arms are transactional rather than executing a partially
translated body.

## Actual evidence

| Check | Result |
|---|---:|
| New 46-case actual Rust CLI six-field differential | 19/46 exact |
| Same direct actual Rust core nine-field differential | 19/46 exact |
| Original CLI/core shared projections agree | 46/46 |
| Blood VM tests | 100/100 |
| Blood optimized native tests | 100/100 |
| Actual generated Rust positive fragment compilation/execution | 22/22 |
| Prior baseline/Mixin/state/config/event/ownership corpora | 17/21, 14/14, 19/29, 12/24, 20/27, 17/22 (unchanged) |
| Prior direct Rust Java copy fixtures and native fragment contracts | 11/11 and 5/5 (unchanged) |

The 27 nonexact new cases have full output and per-field differences in
`flow-differential-results.json`. The differences are not hidden as
successful parity:

- Five new executable improvements: verified counted host-effect and return
  loops, a known queued-key break, enhanced local-int-array host effects and
  an integer switch with known host effects. Original Rust leaves all or part
  of these constructs Java; Blood's narrow output has been compiled and
  executed using local Rust host stubs.
- Enhanced-array pure iteration adds the required Rust `mut` to the mutated
  local vector, matching operations and counts but intentionally differing
  from the original invalid nonmutable binding.
- Remaining differences are conservative TODO/statement accounting, refusing
  counter or endpoint mutation, overflow, huge iteration bounds,
  skipped-progress continuation, writes during borrowed iteration, unknown
  switch exits/fallthrough, unsupported exceptions, uncertain scopes or
  unknown allow returns. Some original Rust snippets can loop forever or
  overflow due to missing Java semantics; they are not adopted blindly.

The independent generated Rust harness uses the actual emitted hook lines,
compiles without relying on a generated pseudo-language, runs the results,
and asserts range counts, descending/inclusive bounds, continue and break,
observable host chat/cancellation behavior, monotone while/do postchecks,
array iteration, switch dispatch, nested lexical variables, and known
allow-flow values. It uses minimal local host stubs and is **not** a real
Horizon/Sunrise SDK/ABI or game test.

## Reproduce

Using pinned Blood 0.0.29, Clang/LLD 19.1.7 and actual Rust 1.101.0:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native --release
blood build converter.main --release -o /tmp/hopper-converter
```

The direct Rust oracle is the preceding `own_oracle.rs` adapter, using actual
upstream `hopper_core::convert::convert`. Compile it as the temporary Cargo
package described in OWNERSHIP-COPIES.md, using the pinned Hopper source
phase-three f489b1c and existing offline cache.

```sh
python3 flow_differential.py --rust /path/to/hopper --blood /tmp/hopper-converter --oracle /path/to/hopper-own-oracle --upstream /path/to/pinned/hopper > flow-differential-results.json
python3 flow_generated_rust.py --rustc /path/to/rustc --report flow-differential-results.json
```

The separate previous-regression result files are kept for audit.
`flow-hooks.patch` and `flow-collections.patch` are the minimal integration
diffs against the preceding ownership snapshot. The expression wave adds
its own Context fields, typed local helpers and calls; merge those with
`loop_depth`, scoped body and structural statement wiring, rather than
replacing the entire converter. A merged package's test counts and emitted
formatting must be verified again; standalone evidence is not automatically
an integrated artifact test.

No network, actual game execution, or remote publication occurred.

## Straight-line primitive compound mutations

See [LINEAR-INT-UPDATES.md](LINEAR-INT-UPDATES.md) for the conservative
legacy literal-int update proof and actual JVM/generated Rust execution
evidence. This resolves the three-statement supplemental callback's
local-coverage gap without turning the unsupported method into executable
code. The structural loop proof itself remains unchanged.
