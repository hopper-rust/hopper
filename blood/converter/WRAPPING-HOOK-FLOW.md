# Bounded numeric hook locals and wrapping control-flow

The existing listener converter now shares two new reusable rules.

## Java floating-point locals

A proven non-escaping mutable float or double local supports standalone assignment, postfix increment/decrement, and compound addition, subtraction, multiplication, division and remainder. Each compound operation promotes both operands at their actual Java numeric width before narrowing to the declared local width. It preserves float rounding, NaN, signed zero, negative remainder, and selected branch evaluation. Unknown receiver/RHS or nonstandalone mutation remains TODO.

## Java wrapped integer flow

The prior finite invariant range rule is preserved. When its safe local-update proof would reject sign overflow, an independent typed write pass emits explicit i32 wrapping arithmetic for the fully known standalone mutation sites. That includes lexical scope-local increments, already-proved straight-line overflow, and known literal compounds in bounded loops. Integer division and remainder require a nonzero known literal; Rust wrapping_div/wrapping_rem preserve Java MIN/-1 behavior. Unknown nested writes and unproved mutation shapes remain inert.

A second bounded loop-control proof admits changed counters or bounds and short wrapping while/do sequences. It requires known integer locals, a direct relational comparison and complete standalone literal updates for the control bindings. It simulates only those integer control transitions, with Java signed wrapping, for at most 4,096 iterations. The generated program still evaluates its actual condition and updates in Java's order; the proof is not emitted as unrolled code. Dynamic control-flow exits, unknown scopes, nested loops, unknown RHS, and unproved condition/bound effects refuse. A Java do-body runs before its condition. The original raw do_overflow fixture (MAX increment followed by n < 3) would execute over two billion iterations; it stays TODO, while the terminating n > 0 counterpart is admitted. Existing invariant range loops retain the one-million-iteration cap.

## Evidence

Pinned Blood 0.0.29 compiler check and release build succeeded. Four new grouped VM tests plus 24 focused prior flow/expression/linear regression tests passed. Prior negative test assertions were updated only for newly proved safe constructs; unproved shapes remain rejected.

Twenty actual native converter fixtures compile emitted Rust with overflow checks enabled and execute under both target projections. The original Java listener bodies run independently on OpenJDK 21 with deterministic chat/paused host doubles. Both target transcripts exactly match Java; original Hopper counts are recorded separately because prior emitted plain Rust arithmetic and mutable counters do not guarantee Java semantics. Ten adversarial inputs retain zero conversion, including over-budget wrapping do, infinite loops, mutated branch bound, and zero integer divisor. All twenty emitted source fixtures pass Cargo check against each real pinned official SDK (Horizon b7fad5b4222906033b3a3621924169e9256b1eee and Sunrise 814d486a73389a36d02a4e5b1e04e43edd13a439): forty SDK source/target checks.

Replaying actual prior Blood and the new native converter on the historical 46 flow and 46 expression cases had 85 byte-identical reports and 7 improvements, with zero lower converted counts. The six flow improvements are for_counter_mutation, for_mutable_bound, for_outer_overflow, for_bitwise_index, for_bitwise_then_incr and scope_overflow. The expression improvement is unsupported_mutable_float (now fully translated). Those names refer to the historical fixture labels; the original safety boundaries remain distinct.

Reproduce:
```sh
cd blood
blood test converter --offline --engine vm -k 'hook numeric wave'
blood build hopper.apps.converter.main --release -o /tmp/numeric-convert
python3 converter/wrapping_hook_flow_proof.py --blood /tmp/numeric-convert \
  --rust-hopper /path/to/original/hopper --baseline-blood /path/to/prior/blood-converter \
  --sdk-horizon /path/to/pinned/horizon --sdk-sunrise /path/to/pinned/sunrise
```

See wrapping-hook-flow-proof.json for per-fixture conversion counts, exact runtime hashes, actual SDK check scope when present, and historical regression receipts. This is not a game launch or package admission, nor arbitrary Java/control-flow parity.
