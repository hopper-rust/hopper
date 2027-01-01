# Source-proven conditional Text ownership and nested scope

The initial [unique-local Text mutation proof](OWNED-TEXT-MUTATION.md)
admitted standalone fresh append/style statements and one direct chat
observation. It now also accepts a bounded mutation tree through a proved
client-pause/immutable-Boolean condition: an if arm and its optional else
arm are each checked in their entirety, including nested ifs and empty
blocks. A branch may only contain source-proven mutations of the one owner
(or no effects). Each occurrence of that local in the source must be
accounted for. Unknown conditions, aliases, escaping calls, observations
in branches, returns, other effects and unproved nested controls remain
TODO. Neither a branch containing unsupported code nor a dropped second
observation can justify emitting a stale Text.

The existing typed conditional converter preserves which body executes. The
unique owner is initialized once, reassigned with each consuming SDK
`Text::append` / style change in the selected arm, then moved exactly once
to the post-join chat call. Direct unbraced else receivers are admitted only
after the same complete ownership proof. Bounded nested lexical blocks can
also host their own fresh local; inherited names and Rust spelling
collisions are refused, the old frame is retained after leaving the block,
and a new local cannot survive a partial/unsafe block emission. Loop and
execute-callback scopes are outside this proof.

## Evidence

[owned-text-branches-results.json](owned-text-branches-results.json) records
18 actual source cases. Six positive inputs now convert all statements
(previously 0 or 1); the proper-import version of the original two-local
regression with a conditional first mutation converts 5/8 statements, while
the second repeated-observation local's complete three-statement group
stays Java. The previous wave's nonconditional original mixed prefix is
unchanged. Ten negative cases preserve the prior 1815469 default native
CLI six-field report exactly. All 18 current integrated default CLI
replays match the independent linked backend with the Rust fallback unavailable. The old constant-arm negative is deliberately
superseded by this new complete branch proof, not counted as a regression.
The prior receipt remains pinned to its earlier implementation.

All seven newly admitted behaviors match the JVM reference fixture traces
on two successive ticks with distinct pause states. The Java fixture uses
the same recording mutable text component contract as the preceding proof.
Both real SDK ClientHost typechecks passed for the exact emitted Rust code.
Seven generated-Rust recording-model tests per target also pass; six focused native-release and five VM test groups pass. In all cases, the
recording model is distinct from the SDK typechecks, and no game/runtime SDK
execution is claimed. The original Rust reference can retain mutation as a
TODO yet emit a stale observation; differences in hooks/counts are explicit
in the receipt rather than asserted as exact byte-output parity.

Reproduce with pinned compiler, Rust reference/core oracle, and SDK source
pins as in the preceding proof:

```sh
python3 blood/converter/owned_text_branches_replay.py \
  --baseline /path/to/1815469/hopper-blood \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --java "$(command -v java)" --cargo "$(command -v cargo)" --rustc "$(command -v rustc)" \
  --horizon /path/to/horizon/crates/horizon-mod-api \
  --sunrise /path/to/sunrise/crates/sunrise-mod-api \
  --horizon-lock /path/to/pinned/horizon-probe/Cargo.lock \
  --sunrise-lock /path/to/pinned/sunrise-probe/Cargo.lock \
  --target /path/to/cargo-target
```
