# Uniquely owned fresh Text mutation

Java `MutableComponent.append` and `MutableComponent.withStyle` (or Yarn
`MutableText.append` and `formatted`) mutate their receiver and return that
same object. The target SDKs have owned Text trees; `Text::append(self,
child: Text)` consumes and returns the updated tree. Treating the Java
mutation as a discarded result or mutating a Rust clone leaves a stale
value. A successful conversion must assign the new tree to the one proven
local binding.

The new portable hook proof accepts a literal/empty factory of the exact
imported Mojang or Yarn mutable text type, then proves **all** lexical uses
of that variable in a direct recognized client tick. It allows immediate
standalone append/style statements, chained calls with fresh literal child
arguments, exact known style constants and exactly one subsequent direct
chat observation. Every occurrence must belong to a proven statement. The
factory, mutable type and formatting enum require their explicit unambiguous
imports. It tracks the unique mutable local, emits `let mut`, and moves
the updated owned Text back into that binding on every mutation. The
single observation consumes the final value, without unnecessary cloning.

This is not general Java alias analysis. Unknown factory calls, received
or copied-from-unproved objects, alias/rebinding/escape, self-append,
unknown child, unknown/reset formatting, captured/nested mutation,
repeated observation and mutation after observation remain TODO. Imported
source names missing from the original synthetic capture also remain TODO.
In the proper-import version of the original two-local regression, the
fresh single-observation local can be converted independently while the
second local's repeated/inline style observation remains completely inert.
A partial result never certifies the Java mod as fully ported.

The generated Rust uses real Horizon/Sunrise SDK Text children, style
fields, and the existing `host.chat_line(Text)` API. It does not add a new
host entry point or claim Minecraft runtime equivalence; the Java execution
harness uses a small local component double with the ordinary mutable-tree
contract and a recording chat sink.

## Verification

The [replay harness](owned_text_replay.py) compares the actual prior default
CLI, independently linked Blood converter, original Rust CLI/core and
optionally current default CLI. It executes unchanged Java source fixtures
with the local component double and compiles the emitted Rust hook statements
against the actual pinned SDK ClientHost traits. The generated Rust is also
compiled and executed separately with a minimal recording Text model;
the trace checks each literal node, ordered child, color and relevant style
fields after each of two invocations. The real SDK typecheck and this
recording runtime are distinct proofs. Full SDK-linked runtime compilation
was attempted but exceeded the 240-second limit on this shared machine; it
is not claimed here. Original stale code from the exact
rich-differential fixture is run as a separate counterexample rather than
called equivalent. Unsupported negative cases must preserve the previous
six-field native CLI projection exactly.


[owned-text-results.json](owned-text-results.json) records 17/17 integrated
default CLI replays against the independent backend: four fully converted
positive cases, one independently admitted first-local prefix of the
original mixed regression (three of six statements), and twelve negative
cases unchanged from the previous CLI. The exact rich mutation fixture
now converts all three statements instead of the original's two and emits
the correct appended child. Both actual SDK host typechecks pass; six
recording Rust test executions per target pass, including the original
stale-tree counterexample. Five Java fixture traces match their respective
generated Rust traces after two invocations (the mixed fixture compares
only the emitted, source-proven first-local prefix). The original stale
snippet emits only the unmodified root. Three focused native-release tests
pass, including the existing copy-before-mutation/refusal regression.

Reproduce with the pinned tools and SDKs:
```sh
python3 blood/converter/owned_text_replay.py \
  --baseline /path/to/57572c1/hopper-blood \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --java "$(command -v java)" --cargo "$(command -v cargo)" --rustc "$(command -v rustc)" \
  --horizon /path/to/horizon/crates/horizon-mod-api \
  --sunrise /path/to/sunrise/crates/sunrise-mod-api \
  --horizon-lock /path/to/pinned/horizon-probe/Cargo.lock \
  --sunrise-lock /path/to/pinned/sunrise-probe/Cargo.lock \
  --target /path/to/cargo-target
```
The oracle is the existing `blood/converter/own_oracle.rs`. Use
`--linked-sdk-runtime` to optionally attempt full SDK-linked runtime tests;
that mode is not the basis for the checked receipt.

Subsequent checkpoint: [conditional and scoped owned Text mutation](OWNED-TEXT-BRANCHES.md) adds a proof-gated exception to the historical conditional refusal, including the old fixture with a constant true arm. Unknown conditions and incomplete/escaping arms remain TODO; the original receipt above stays pinned to wave 8.
