# Closed client-command method references and richer typed actions

This increment ports another genuine source-supported Brigadier cluster
without loosening the wave 11 typed-dispatch safety rules. It does not
implement arbitrary Java callback graphs.

## Direct method references and default branches

A complete registered usage can now use the actual Brigadier
`executes(this::handler)` or `executes(Owner::handler)` shape instead of
wrapping the same call in a lambda. The selected handler must be a unique
same-owner method, with a proved nonvirtual/private/final instance
receiver (or an exact same-owner static reference), an exact imported
`CommandContext<FabricClientCommandSource>`, and the supported action
body with terminal success. Virtual, inherited, overloaded, unknown,
generic-context, arbitrary receiver and recursive references are refused.
An unknown reference still reserves its original parsed usage, so the
existing omission closure can suppress a potentially exposed sibling while
keeping an independent literal branch.

A root's own default executor and its nested literal or typed argument
executors are emitted as distinct usages. No optional/default syntax is
guessed from missing arguments. The command path and exact argument
variants of the actual SDK invocation distinguish these executors; all new
reference/rich paths require that typed route, not a silent fallback to
manual raw token splitting.

## Closed richer action grammar

Exact-import callback bodies can use immutable `int`, `long`,
`boolean`, and `String` locals, including inferred `var` and `final`.
Existing Java-width scalar rules preserve wrapping integer arithmetic,
widening, short-circuit Boolean logic, comparison, and Java UTF-16
`String.length()`. A direct recognized typed argument getter may be an
expression leaf, without inventing a context object. Integer division or
remainder is admitted only with a proved nonzero literal divisor.
Literal String concatenation and the bounded String value operations
`equals`, `isEmpty` and `length` can feed fresh literal Text values.

The existing closed context/source aliases are supported, and literal
Text locals may be reused for feedback. Bounded lexical `if`/`else`
branches retain source order and branch-local scope, including nested and
single-statement branches. The outer callback must end in the supported
constant-success return. This intentionally does not infer arbitrary
assignments/mutation, loops, early returns, exceptions, unknown effects,
String reference identity, float/double registration bounds, dynamic
permission predicates, or arbitrary source-context getters. Original
`requires` availability restrictions remain partial, and uppercase
Sunrise literal roots retain the preceding explicit whole-root refusal.

## Reproducible evidence

`command-rich-reference-proof.json` records four exact-source fixtures
against the published `26e4e0a` converter:

| Fixture | Prior converted | Native converted / seen |
| --- | ---: | ---: |
| Default, literal and typed argument method references | 0 | 11 / 11 |
| Typed source aliases, nested feedback and Java-width local values | 0 | 15 / 15 |
| Original-supported integral local and if/else feedback | 0 | 7 / 7 |
| Closed final-owner method reference and rich body | 0 | 6 / 6 |
| **Total** | **0** | **39 / 39** |

The official cached Brigadier 1.3.11 JAR actually registers, parses and
runs the Java callbacks. Across 47 real input queries, native emitted Rust
matches success, refusal, feedback order and values on both targets,
plus eight injected malformed invocation checks (55 checks per target).
The independently observed JVM values include `int` wrap at both extrema,
`long` widening to 4,294,967,295, truncating signed division, and UTF-16
rather than Unicode scalar counts for supplementary characters. Fourteen
valid source-supported, non-overflow inputs also match actual original
Hopper emitted Rust. Both exact pinned official SDK source checks pass all
four native outputs (eight fixture/target checks).

Twelve unsafe or unproved source variants remain wholly inert; one fixture
with an unresolved reference emits only its independent safe literal.
The five new VM groups and complete 29-test command VM filter pass.
The recording Rust harness receives the typed invocation observed by the
real JVM parser; separate real SDK source checks establish actual API
compatibility. This is not a claim of game dispatcher execution, gameplay,
package admission, or universal Java callback parity.

The SDK pins remain Horizon `b7fad5b4222906033b3a3621924169e9256b1eee`
and Sunrise `814d486a73389a36d02a4e5b1e04e43edd13a439`. The receipt contains
the official Brigadier JAR SHA-256.

```sh
python blood/converter/command_rich_reference_proof.py \
  --blood /path/to/new/hopper-converter \
  --prior /path/to/26e4e0a/hopper-converter \
  --rust-hopper /path/to/original/hopper \
  --rustc /path/to/rustc --java /path/to/java \
  --brigadier /path/to/brigadier-1.3.11.jar --cargo /path/to/cargo \
  --sdk-horizon /path/to/horizon --sdk-sunrise /path/to/sunrise
```
