# Retained primitive state and source-typed local writes

The original lexical ownership planner already establishes a closed set of
retained state fields and references for the listener, then checks that
both target translations complete and actually emit every mutable state
candidate. This extension keeps that transaction, field names, resolved
owner identity and the existing ordered/simple atomic rendering. It does
not infer ownership from a field spelling or from a successful arithmetic
expression. The runtime proof is sequential callback execution under the
existing ownership policy, not a new concurrent/volatile-state guarantee.

The state-number and state-boolean read paths now recognize specifically
source-positioned, previously declared `HookLocal` int, long and primitive
boolean bindings in a retained-state listener. A widened long initialized
from an admitted atomic int is the original exact Rust cast. The legacy
literal-int loop map had erroneously accepted a one-token nonliteral
initializer such as `int local = ticks`; in an owned-state callback only
the real numeric-literal initializer now enters that legacy map. The
nonliteral declarator retains its identity, width and change information in
the typed local context. This is deliberately not a replacement for the
general Frame, shadow/lifetime or repeated loop analysis.

A separate closed primitive-expression shape then allows the existing
typed hook expression engine to supply a retained RHS beyond the old
literal/field/ternary subset. Every leaf is an admitted source-bound
primitive field, a source-typed prior local, or a whole primitive literal;
only bounded unary, arithmetic, comparison, logical, ternary and explicit
integral cast shapes are considered. The existing renderer remains the
actual Java width, overflow and division proof. Unknown calls, host-effect
expressions, effectful pre/post increments embedded in the RHS, nullable
numeric objects and arbitrary receivers are never introduced by this path.
The original simple field/literal/ternary renderer is retained when it
already works.

Assignments still obey Java int/long promotion and the rule against an
implicit long-to-int simple assignment. Direct integer arithmetic and
compound `+=`, `-=`, `*=`, `&=`, `|=`, `^=` preserve the Java two's
complement width. For these integral operations only, Java's compound
implicit narrowing has the same low bits as narrowing a long RHS before
the int operation. Extended multiplication emits a load/explicit wrapping
multiply/store; bitwise state compounds use the corresponding atomic
fetch operation with a source-proven pure RHS. Primitive boolean writes
and `&=`, `|=`, `^=` compounds retain eager operand evaluation and actual
boolean values. The same closed source-typed locals can be mutated using
width-correct narrow/wide compound assignments, including the newly
covered `local += wide` and bitwise compounds. These rules do not silently
extend to division/remainder compounds, shifts, boxed/null booleans or
floating-point narrowing.

Newly admitted retained-local and typed-expression fallback paths require
the actual existing state plan and no repeated loop scope. Unknown owners,
other writing methods, reflective access, public mutable fields, delayed
captures, unknown call values, illegal narrowing, unsupported compound
operations and unproved repetitions remain fail-closed. Existing proved
simple state operations in existing loops retain their previous behavior.

## Actual original sources and runtime evidence

[retained-primitive-results.json](retained-primitive-results.json) records
74 replays against the previous wave12 default CLI / linked converter
(`c4da298`), independently linked native Blood converter and actual original
Rust CLI/core. All 74 current integrated default CLI replays reproduce
the independently linked projection exactly, with original Rust fallback
unavailable. Two **unaltered** original test inputs are retained as
[the mixed-width capture](retained-numeric-original.json) and
[the constant-wrap capture](retained-numeric-overflow-original.json).
They are normalized request SHA-256 7d2b21af… (capture row 215,
`core/src/convert/tests.rs::an_int_beside_a_long_is_made_one`) and
0ec9809f… (row 176, `a_constant_past_an_int_is_worked_out`). Both already
have the proper Fabric import, so no source corrections were necessary.
The actual original core fields, hooks, counts and retained variables now
match exactly: 11/11 versus the prior 0/4 for the mixed-width capture,
and 3/3 versus the prior 0/3 for the original constant-wrap capture.

Six additional valid mixed retained/local cases now convert completely,
including signed i32/i64 boundary overflow, long-to-int compound narrowing,
boolean eager compounds, explicit casts, mixed bitwise operations,
source-ordered mutable local snapshots and local-derived ternary branches.
All 51 previous state and ownership fixtures retain the exact previous
CLI and core projections; all 15 additional negative controls are exact,
with no inert regrouping. In source cases where the original Rust converter
was partial, the actual original fields and counts are recorded but not
misrepresented as behavioral evidence.

For every one of the eight new positive callbacks, actual OpenJDK executes
the exact source with real Java numeric/boolean semantics and a minimal
Fabric tick/chat stub. A separate package-level test driver sets three
input seed tuples (including integer min/max and wide long values), runs
three callback invocations per seed, and records both direct static-field values
and any chat in source order. The test driver is not included in the
converter input and does not alter either captured source. The emitted
Rust hook and actual generated atomic declarations are compiled and
executed in isolation with a recording host and the identical seed/order
protocol. All state and chat traces match on both target projections in
normal debug and optimized Rust builds. Both targets also pass actual
pinned Horizon/Sunrise SDK `ClientHost` cargo checks for the emitted code.
This does not claim SDK-linked runtime or in-game testing.

The focused `retained mixed` and `retained primitive` VM and native release
filters pass 3/3 each (five new test groups plus an existing retained test).
The isolated converter check passes; lint retains baseline warnings/advice
without a clean-lint claim.

Reproduce using the pinned compiler and original CLI/core oracle:

```sh
python3 blood/converter/retained_primitive_replay.py \
  --baseline /path/to/wave12/hopper-blood \
  --baseline-backend /path/to/wave12/hopper-converter \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --java "$(command -v java)" --cargo "$(command -v cargo)" --rustc "$(command -v rustc)" \
  --horizon /path/to/horizon/crates/horizon-mod-api \
  --sunrise /path/to/sunrise/crates/sunrise-mod-api \
  --horizon-lock /path/to/pinned/horizon-probe/Cargo.lock \
  --sunrise-lock /path/to/pinned/sunrise-probe/Cargo.lock \
  --target /path/to/cargo-target
```
