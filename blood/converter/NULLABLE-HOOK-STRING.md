# Proven nullable immutable String locals in hooks

The original `Frame::declare` registers a local by its Java name, Rust name,
kind and move status; `Frame::forget` clears prior role/type/move facts on
redeclaration. The existing portable callback context tracks `HookLocal.at`
(the source declaration token). This extension uses that exact identity
rather than matching a reused spelling or inferring a nullable value from
its Java type. It does not replace the original general Frame or the
separate AST lexical sibling-scope `forget` path.

A bounded fresh immutable `String` declaration in the supported ordinary
client tick hooks can now be represented as `Option<String>` when the actual
source contains a recognized null check and every observation has a source
proof. Initializers are a closed String/null literal, a conditional of
closed String/null branches with a supported boolean condition, or a direct
proved fresh `Map<String,String>.get(literal)` initializer. A key known
present uses the current immutable String copy in `Some`; a missing key uses
`.get(key).cloned()` with no indexing panic and no fabricated value. The
previous collection proof continues to reject unproven nullable values in
ordinary String and boxed-Integer expressions. There is no general null
representation for arbitrary Java object references.

The nullable plan records separate exact source ranges for `local == null`
and `local != null` (including reversed operands), and exact source-token
positions for non-null uses. The original null checks become `is_none()` or
`is_some()`; a guarded immutable String is read using `as_deref().unwrap()`
only where that source path proves it present. The analysis allows:

* selected branches of an exact null-aware ternary, including the original
  `b != null ? b : ""` string fallback;
* then/else scopes of `if`, with no assumption carried back into an
  unguarded sibling;
* the actually evaluated right side of `&&`/`||` when the preceding
  result logically proves presence, including the original
  `a != null && a.isEmpty()` example;
* a subsequent statement dominated by an exact direct callback `return;`
  in the null branch (including an else exit); no fake return or unknown
  call is given the status of a real exit.

Nonnull reads are rendered by the existing typed string/UTF-16 and text
rules and immutable binding lifetime. Declaration, present-value reads and
checks all must agree with the active source binding. No alias, delayed
callback, reference equality, mutation/reassignment, unsupported initializer,
unknown nullable map value, nullable boxed unboxing, arbitrary loop/try
or other control flow is inferred. The existing dependency rollback keeps
unknown operations TODO rather than retaining a detached active nullable
local. Unsupported nullable content use (including unguarded String
concatenation, which Java may render as literal `null`) is not approximated.
The earlier live and bounded collection paths remain unchanged except for
the explicit nullable initializer route.

## Actual-source and runtime evidence

[nullable-hook-string-results.json](nullable-hook-string-results.json)
records 63 differential replays against the preceding wave11 default CLI
(`26e4e0a`), independently linked Blood converter and actual original Rust
CLI/core. All 63 integrated default CLI replays exactly reproduce the
independent converter projection with the original Rust fallback unavailable.
The five original patterns are verified from the pinned
`core/src/convert/classes/tests.rs` source file with its SHA-256, then
adapted to proper-import fresh callback locals for a direct observation.
They are not mislabeled as ports of original class parameters or retained
fields. The source patterns cover nullable conditional returns, early null
exit before String length, short-circuit String checks, nullable keyed map
lookup, and a null check that does not actually leave the source method.

Twelve previously refused callbacks now convert all statements, including
one explicit former wave11 nullable-map guard, intentionally promoted by
this new proof. The remaining 33 prior hook collection cases retain their
exact prior projections. All 18 additional refusal controls preserve
refusal behavior: 17 exact reports plus one unknown guarded call whose
Java TODOs are regrouped with zero active statements (not a claim of
byte equality). Original CLI/core fields and conversion counts are recorded
per source; they are not assumed to prove behavioral parity.

All twelve valid sources execute on actual OpenJDK with java.util.Map and
String, using a minimal Fabric tick/chat stub and alternating pause state
across false/true/false/true invocations. The generated Rust source executes
as separate callback functions against a recording host with those same
states and exact matching traces on both Horizon and Sunrise. Early return
exits a callback, not the whole test. The UTF-16 fixture includes an emoji
whose Java String length is two. Both target projections separately pass
actual pinned SDK `ClientHost` cargo checks. Five focused VM and five
native Blood test groups pass, and isolated converter check passes. Lint
reports existing unrelated baseline warnings; no clean-lint claim.
SDK-linked runtime and game execution are
not claimed.

Reproduce using the exact original CLI/core oracle, compiler pins and SDK
source/lock pins:

```sh
python3 blood/converter/nullable_hook_string_replay.py \
  --baseline /path/to/wave11/hopper-blood \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --java "$(command -v java)" --cargo "$(command -v cargo)" --rustc "$(command -v rustc)" \
  --horizon /path/to/horizon/crates/horizon-mod-api \
  --sunrise /path/to/sunrise/crates/sunrise-mod-api \
  --horizon-lock /path/to/pinned/horizon-probe/Cargo.lock \
  --sunrise-lock /path/to/pinned/sunrise-probe/Cargo.lock \
  --target /path/to/cargo-target
```
