# Native Blood hook expression subset

This is an independently tested, conservative expansion of the event/hook translator corresponding to the original Rust `core/src/convert/java.rs` and `core/src/convert/java/kinds.rs`. It is not a whole Java compiler, method-reference resolver, class writer, or complete Java semantics implementation. Unsupported statements remain `// TODO (Java)`; if a failed statement references an admitted typed local the enclosing listener rolls back instead of emitting a dangling binding. No generated fragment is represented as an in-game-tested port.

## Supported slice

- Direct, typed immutable hook-local declarations (`int`, `long`, `float`, `double`, `boolean`, `String`, `var`) with a known supported initializer. Standalone assigned/updated local `int`/`long`/`boolean` declarations are admitted where the lexical use is unambiguous; integer mutation explicitly preserves Java's wrapping behavior. Old simple-int/state handling is retained separately.
- Signed decimal and Java integer hexadecimal literals, decimal underscores, finite decimal/exponent literals, explicit primitive numeric casts, typed primitive promotion, unary Boolean negation, floating negation, bounded integer arithmetic, comparisons, short-circuit Boolean operations, and compatible simple ternaries. No dynamic integer division/remainder whose divisor is unproven; a known nonzero divisor is accepted and the `MIN / -1` special case uses wrapping semantics. No bitwise/shift extension or general class cast in this slice.
- Real Java `float` versus `double` width: explicit `f32` literals and Java promotion prevent loss of float rounding when a `float` is later widened to `double`. Java MIN/MAX finite literal calls use Rust matching numeric operations; general fractional calls evaluate both operands once in order, propagate NaN and preserve signed zero. Typed `Math.abs` calls use Rust integer `wrapping_abs` (including signed MIN) or width-matched floating `abs`; imported unrelated classes named Math remain unsupported. Long and signed hex overflow are converted with explicit safe casts/wrapping; textual differences from the Rust converter in these cases are intentional.
- `String` literal joining to `format!`, numeric/Boolean display (not float/Text formatting guesses), known `equals`, `contains`, `startsWith`, `endsWith`, `isEmpty`, and `java.util.Objects.equals` only for known compatible values. Java reference-identity comparisons with strings are not relabeled as content comparisons. Owned string aliases and reused `Text::literal` arguments are cloned where necessary. Unknown text/locale casing and mutable floating/string local operations remain TODO.
- Known Horizon calls: paused/client-player state (`isPaused`, `isOnGround`/`onGround`, `isSwimming`, `isFallFlying`), GUI scaled width/height via the actual draw context, client received-message text with `text_string`, exact `InputConstants.isKeyDown(client.getWindow().handle(), GLFW.GLFW_KEY_...)`/`getWindow()` only with recognized imports, and `System.currentTimeMillis` with the original converter's documented mapping. The window-handle argument is checked, not silently dropped if it contains an unknown side effect. Local/foreign-name shadows of Java built-ins are rejected. `fill`/text coordinates accept supported integer expressions and reject duplicated clock retrieval. Sunrise uses the original entity-state and message-text differences from the pinned API symbol data. Gliding remains TODO on Sunrise because its pinned API does not supply that host method.
- Output is bounded: maximum 192 tokens/expression, 24 expression recursion levels, 32 concatenation parts, and at most 64 newly admitted locals/128 candidate initializers in a listener no larger than 4,096 tokens. Unsupported or oversized forms are retained as Java TODO. Existing event/reference/class/config/collection logic stays in its own modules.

## Reproduce

With Blood 0.0.29, in this converter package:

```sh
blood --all-errors check
blood --all-errors test --engine native
blood --all-errors lint
blood build -o /tmp/hopper-expression-converter
python3 expression_differential.py --blood /tmp/hopper-expression-converter --rust PATH_TO_DIRECT_RUST_CORE_ORACLE > expression-differential-results.json
```

The Rust oracle is the direct `hopper_core::convert::convert` adapter in `event_oracle.rs` (or the equivalent existing event proof oracle), compiled against unchanged original Rust core with `convert` feature. It accepts a JSON array of Java files on stdin. All fixtures in the expression differential are synthetic; no external sources or network requests are used. The resulting report stores the Blood and original Rust output per fixture, including intentional differences rather than measuring only passing cases.

For the real SDK compile and pure generated-value execution:

```sh
python3 expression_sdk.py --sdk PATH_TO_PINNED_HORIZON_SDK/crates/horizon-mod-api \
    --cargo PATH_TO_RUST_CARGO --report expression-differential-results.json > expression-sdk-results.json
```

This proof builds an isolated API-linked Rust crate using `cargo check --offline --tests` and `cargo test --offline --lib`. It inserts the actual emitted supported Horizon hooks and uses the SDK's real `mod_api::*` types/signatures, rather than a pretend game API. For pure expression fragments the proof replaces only the chat side-effect marker with a Boolean observation and actually executes assertions (including wrapping, signed hex, float rounding, NaN/signed zero, non-shadowing Math operands, comparisons and owned strings). This proves host API type compatibility at compile time and selected pure-value behavior at runtime; it is not a Minecraft run, an HMod ABI load, a Sunrise SDK compile, or full Java translation parity.

### Verified result

- Blood workspace check passed; **77/77 native and 77/77 VM tests** passed, including the six dedicated expression tests. Lint exited successfully with only the preexisting advisory in `state.blood`.
- The independent 46-case original Rust core differential had **30/46 exact complete reports**. The other 16 cases are explicit documented differences: safe Sunrise gliding refusal, Java signed-long and signed-hex wrapping, zero-divisor refusal, explicit Java float width/promotion, whole-listener rollback for reference identity, unverified/spoofed Math refusal, wrapping mutable long operations, NaN/signed-zero-correct Math, unknown window side-effect refusal, and unimplemented mutable floating locals. **39/46 cases** had supported nonzero statements and seven retained unsupported Java. There are no claims of exact equality for all cases.
- Actual pinned Horizon API crate: **39 generated hook fragments compiled** and **26 generated-value Rust tests passed** (`cargo check --offline --tests`, `cargo test --offline --lib`). The tests include f32 rounding, f32→f64 promotion, long/hex wrap, NaN propagation, negative zero, argument nonshadowing, owned string aliasing and comparisons. The report includes the SDK manifest digest and exact commands/outputs; no in-game execution or Sunrise SDK compilation occurred.
