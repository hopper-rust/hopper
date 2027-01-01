# Certified single static i32 counter: complete-only CLI

The `autoport-source`, `autoport-build`, `autoport-verified` and
`autoport-local-verified` commands accept the additional explicitly typed
profile `strict_fabric_static_i32_counter_guarded_literal_chat_v1`.
Other profiles and command syntax are unchanged. This is a bounded whole-source
profile, not support for arbitrary fields, Java programs, or mods.

The trusted producer requires a single source entry owner, original classfile
and typed graph proof, guarded client tick, process-wide static i32 initially
zero, increment by one, a positive i32 comparison threshold, one to sixteen
literal chats, then reset to zero. The independent frontend/stock verifier
checks the same source owner/path, statement count, exact target-specific
manifest description, canonical original-field-to-Rust-atomic name, and every
line of the Rust source grammar, including its atomic operations and order.
No compiler is invoked on an altered candidate.

Native Blood raw frontend differential:
`proof/autoport-stateful-front-results.json` verifies all fourteen actual
counter fixtures (including 127, 128, 32768, and 2147483647 boundaries for both
targets) and the eight previous guard/key/cross fixtures, byte-identical to
the separately invoked real Blood producer. All fifteen process refusal
checks pass. Two focused independent grammar/certificate tests pass in both
native and VM modes.

The three real Sunrise primary SDK stock builds (`counter`, `counter-one`,
`counter-multi`) passed actual check, build, and pinned SDK package fit. Nine
original source/notice entries were retained byte-for-byte. The only added
member is official `uses.json` schema 3; no compiled binary was included.
Each proof includes mutated initial value, increment, reset, zero/overflow
thresholds, static symbol, owner, and statement-count refusal cases, plus
the existing stock mutation and no-overwrite regression checks:

- `proof/autoport-stock-counter-sunrise-results.json`
- `proof/autoport-stock-counter-one-sunrise-results.json`
- `proof/autoport-stock-counter-multi-sunrise-results.json`

Full source production evidence and profile limitations are in
`../generator/AUTOPORT-COUNTER.md`. Stock success demonstrates pinned SDK build
and source archive compatibility, not in-game behavior, release signature,
or arbitrary Java completeness. The launcher still compiles native Rust.

The three actual Horizon stock builds also passed official
check/build/fit, with all nine original source/notice members retained,
only Cargo.lock and uses.json added, and no embedded binaries. See
[Horizon counter](../qa/autoport/counter-stock-horizon-proof/counter-proof.json),
[threshold one](../qa/autoport/counter-stock-horizon-proof/counter-one-proof.json),
and [multi-chat](../qa/autoport/counter-stock-horizon-proof/counter-multi-proof.json).
All six primary official stock source packages are available under
[stock-verified artifacts](../artifacts/autoport/stock-verified/README.md).
