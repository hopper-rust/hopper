# Typed Brigadier client-command dispatch

This native Blood increment replaces manual token splitting for a new,
bounded class of **complete, source-proved command roots**. It uses the
actual pinned SDKs rather than implementing a second speculative Brigadier
parser.

## Exact target API

The official Horizon SDK exposes
`host.client_session().client_command_invocation(event.command)`. Its
resolved `CommandInvocation` contains the literal path and named typed
arguments in parse order. It returns no invocation if the command is
unknown, malformed, belongs to vanilla, is unavailable to the local player,
or there is no logged-in client world. The generated Horizon hook parses
once for its admitted typed paths, compares both exact literal and argument
name sequences, matches every expected argument variant, and cancels only
when an admitted action runs.

Sunrise directly attaches each usage's action with
`Command::new(usage).executes_client(|host, invocation| …)`. The generated
closure checks the same path and variants before executing. Both pinned
SDKs have these real usage kinds:

- `string`: Brigadier's word-or-quoted string; decoded quotes/escapes and
  additional arguments after it are supported;
- `text`: the terminal greedy string, including after a typed argument;
- `integer(min,max)` and `long(min,max)`: actual registration bounds,
  including an omitted upper bound, rather than advertising unrestricted
  input and checking only after dispatch;
- `long`: full signed 64-bit values, using
  `CommandArgumentValue::Long(i64)`, including on Sunrise;
- `word` and `boolean`.

Recognized actions can use exact, nonescaping local aliases of the original
Brigadier command context and Fabric client command source, existing typed
getters and immutable aliases of their results, and owned literal Text
values reused for feedback. Source argument and command node names stay
separate from collision-safe Rust bindings. The new route does not
manufacture source objects or execute unknown method bodies.

The typed root must have exact imported builders and types, a supported
complete action for every path, and compatible node names, types and
bounds. Exact literals take precedence over argument siblings. Distinct
boolean versus integer/long arguments have disjoint domains. Different
potentially overlapping argument nodes, duplicate executors, normalized
name collisions, incompatible shared nodes or indistinguishable invocation
signatures are not guessed: that root is not admitted to the new route.
Previously supported legacy raw branches remain independent, and the
existing omission closure still protects disjoint branches from unsupported
quoted/action siblings. General redirects, suggestions, arbitrary
permissions, Java float/double registration bounds and action graphs are
not completed by this increment.

## Evidence

`command-typed-dispatch-proof.json` records seven exact-source fixtures
against published baseline `98f8ac7` and actual native/original converters:

| Fixture | Prior converted | Native converted / seen |
| --- | ---: | ---: |
| Nonterminal quoted string, integer range and source aliases | 0 | 14 / 14 |
| Quoted branch, distinct literal branch and word fallback | 3 | 9 / 9 |
| Greedy after word and reserved literal sibling | 3 | 10 / 10 |
| Full signed long with explicit bounds | 5 | 5 / 5 |
| Deeper disjoint boolean and integer branches | 0 | 7 / 7 |
| Actual bounded integer registration | 4 | 4 / 4 |
| Unbounded full-domain long | 3 | 3 / 3 |
| **Total** | **18** | **52 / 52** |

The official cached Brigadier 1.3.11 JAR actually registers, parses and
runs these Java callbacks. The Fabric client source and Text objects in the
JVM harness only record feedback. All 61 raw inputs, including quotes,
escapes, empty quoted strings, literal precedence, spaces, numeric extrema,
out-of-range and invalid input, agree with the native emitted Rust
recording runs on each target. The Rust recording host receives the parsed
invocation recorded by the real Brigadier JVM run, not an independently
invented string parser. Fourteen injected wrong-type/extra-argument cases
also remain inert on each target (75 runtime checks per target). Fifteen
source-supported and valid inputs match the original Hopper emitted Rust.
Unsupported original quoted/typed-greedy paths and original registration
bounds are not claimed equivalent.

All seven generated native target outputs separately typecheck with each
actual pinned official SDK source (14 fixture/target checks). Eight negative
root/alias/refusal fixtures remain inert in the typed route. The five new
focused VM tests, six Brigadier-filtered old/new VM tests and all 22
command-filtered VM tests pass, including the old omission test's genuinely
unsupported handler variant. These test groups overlap.

The SDK pins are Horizon `b7fad5b4222906033b3a3621924169e9256b1eee` and
Sunrise `814d486a73389a36d02a4e5b1e04e43edd13a439`. The fixture proof
records the official Brigadier JAR SHA-256. This is a proof of source
conversion, original executable fragments, real JVM Brigadier semantics,
native emitted action dispatch and SDK type compatibility, not a claim of
game loading, complete Java command parity or package admission.

Reproduce with the pinned Blood 0.0.29 converter build, prior published
converter, original Hopper, a JDK and the official Brigadier JAR, and the
pinned SDK source checkouts:

```sh
python blood/converter/command_typed_dispatch_proof.py \
  --blood /path/to/new/hopper-converter \
  --prior /path/to/98f8ac7/hopper-converter \
  --rust-hopper /path/to/original/hopper \
  --rustc /path/to/rustc --java /path/to/java \
  --brigadier /path/to/brigadier-1.3.11.jar --cargo /path/to/cargo \
  --sdk-horizon /path/to/horizon --sdk-sunrise /path/to/sunrise
```

### Deeper literal versus a greedy argument

The former conservative refusal `a <rest:text>` versus `a b c` now has its
own regression receipt, `audit-greedy-deep-proof.json`. The exact original
audit fixture converts 4/4 statements, and a feedback-observable twin
converts 6/6. The actual Brigadier JAR exercised 40 raw inputs. Native Rust
matched those plus four injected invalid-invocation checks on each target.
Both exact pinned SDK source checks passed both fixtures. Their actual
parser source independently confirms that a matching literal is the only
relevant child, even when its remaining path fails, and the registration
parser maps `text` to the greedy argument type. In particular `a b c` uses
the literal handler, `a b`, `a b x` and `a b c extra` must not fall back
to greedy, and `a  b c` uses greedy with the remaining leading space.
The audit keeps its unknown greedy handler refusal and also checks that an
unknown deeper literal handler cannot expose greedy input.

The SDK source review identified a target compatibility difference:
Sunrise's usage parser accepts lowercase ASCII literal letters while
Horizon accepts either case. Both the new typed route and the legacy
route now retain the complete affected parsed command root as explicit
Sunrise TODOs if any of its paths contains an uppercase literal. Dropping
only that path could expose a greedy/argument fallback. Horizon preserves
the original case-sensitive literal names and unaffected lowercase roots
remain independent on both targets. Uppercase Java argument names, which
are not literal nodes, remain normalized as before.

The supplemental `command-sunrise-case-proof.json` verifies the final
integrated converter's typed and legacy case guards: Horizon output is
unchanged from the pre-guard converter; 20 actual JVM Brigadier queries and
20 generated-Rust checks per target preserve source case distinctions.
Sunrise registers only the independent lowercase roots and retains the
complete affected roots as TODO, including their otherwise lowercase
siblings. The typed fixture also verifies a normalized uppercase argument
name does not block an otherwise lowercase root. Both actual pinned SDK
source typechecks passed both fixtures; the real SDK `command_word`
predicates and exact source hashes are in the receipt. Reproduce using
`command_sunrise_case_proof.py` with the final converter and the pre-guard
wave 11 converter.
