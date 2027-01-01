# Broader event resolution and host-role ownership

This Blood 0.0.29 slice extends the previous Mixin, state, configuration, and
command converter. It remains a bounded Java source converter emitting Rust
hook fragments, not a general Java compiler, HMod ABI validation, or game
runtime. Its `complete` flag remains false.

## Listener discovery and exact ownership

The previous direct lambda path is maintained. Fabric/HUD/client-command
registration and supported NeoForge event registration now admit:

- An instance method reference `this::tick` resolved to exactly one matching
  method in its lexical top-level class, with the listener's required arity.
- A same-class static reference `Main::tick` or a public static reference
  `Events::tick` to a unique supplied top-level class in the same package or
  explicitly imported package. Fully qualified static type names are supported.
  The output records the actual referenced source file, not the registration
  file. A type reference to a nonstatic method, ambiguous same-arity overload,
  unknown class, private cross-class method, dynamic object instance, inherited
  method, type-argument/varargs ambiguity, or unrecognized body is retained rather
  than inferred.
- Known Fabric events written using their fully qualified class name, or a
  single explicit static field import with no detected local shadowing.
  Registration with a phase or other unverified argument order remains inert.
- Known NeoForge `EVENT_BUS.addListener` with a typed lambda, supported method
  reference, or the explicit event-class argument. An imported/fully qualified
  `@SubscribeEvent` or its empty-parentheses form is supported. Multiple
  registrations of the same resolved body, same hook and same guard emit once,
  including an annotated method also registered with a method reference.
  Explicit unknown event-ordering/priority options are preserved as inert
  comments rather than silently changing ordering.
- A directly registered private tick method with exactly one lexical reference
  and no other use can use the preceding closed static-field analysis. A method
  invoked elsewhere is not admitted as owning the state.

Only supplied, bounded and structurally lexed Java source is analyzed. This is
not a proof about omitted classes or dynamically linked Java implementations.

## Library-only event retention

The Rust converter also preserves events with no executable rule when the
Hopper library maps their exact class/member to a supported Horizon hook. The
Blood converter exposes this as an optional mapping input; it never
manufactures executable code for an unknown event.

`convert(files)` remains compatible and supplies no additional library event
mappings. `convert_with_hooks(files, event_hooks)` accepts exact map records of
the form:

```json
{"class":"net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientChunkEvents","member":"CHUNK_LOAD","hook":"client_chunk_load"}
```

NeoForge nested class records use the library's binary spelling (such as
`net.neoforged.neoforge.event.tick.PlayerTickEvent$Post`) and a null member.
The native CLI accepts both the prior JSON file array, prior
`{files,game,loader}` version-selection object, and the new
`{files,event_hooks,game?,loader?}` object. There are at most 4096 map records,
and hook names must be in a generated allowlist from Hopper's pinned
`core/data/hooks.txt` (Horizon SDK
`b7fad5b4222906033b3a3621924169e9256b1eee`). A malformed, conflicting or
unknown hook is not executed or emitted as a fallback. The reserved
`register` hook is excluded.

The small read-only `event_library_export.py` derives exact original and
alias class/member/hook triples from the local supplied Hopper TOML library
and the pinned hook signatures. The real pinned library produced 964 records.
This is an explicit adapter, not an implicit network lookup or embedded
unchangeable mapping of every mod. Callers that already have the Blood checker
library model can supply the corresponding records without a Python runtime.
The converter deliberately does not load a mutable directory behind the
caller's back.

Every library-only body remains Java TODO lines under its associated hook,
with top-level statement counts in `kept`, not `converted`. A conditional
registration preserves the original enclosing guard. When a single guard
contains both a library-only mapping and a known event of the same hook, the
guard is emitted once and the counts match upstream.

## Host role aliases and conditions

A single immutable local `LocalPlayer` / `ClientPlayerEntity` or
`ClientLevel` / `ClientWorld` that is directly assigned from the exact
listener's client parameter can be admitted when all of its lexical uses are
known and cannot escape, rebind, or alias another unknown object. The supported
uses are player and level presence checks, literal chat/system/action-bar
messages, and supported player connection chat/command calls. The declaration
is removed only when it has a known host role; if a resulting unresolved
statement refers to the alias in either target branch, the alias mapping is
rolled back. Unknown or mutable references stay Java.

Known non-null client and connection presence checks are simplified as
Hopper's original client host does. Boolean short-circuiting is retained and
only duplicate stable player-presence predicates can be collapsed, never
duplicated key-consumption effects. A known always-false pure client guard
does not generate executable dead code.

A Fabric receive-message listener or verified NeoForge receive event can read
its existing message as `event.message.clone()`. Direct re-send to
`Minecraft.getInstance().player` / Yarn's corresponding client getter is
admitted only when lexical source does not indicate a conflicting Minecraft
class/import. Arbitrary event getters/data, typed Mixin parameter remapping,
general ownership or dynamic source reflection remain outside this slice.

## Evidence

All evidence was produced against the real pinned Hopper Rust CLI and core,
using Rust 1.101.0, Blood 0.0.29, and Clang/LLD 19.1.7.

| Check | Result |
|---|---:|
| New real Rust CLI six-field comparison | 20/27 exact |
| New direct Rust core nine-field comparison (adds settings, Sunrise, variables) | 20/27 exact |
| Shared fields between original CLI/core on all new fixtures | 27/27 exact |
| All Blood package tests, VM | 71/71 |
| All Blood package tests, optimized native | 71/71 |
| Generated Rust event fragments compiled and executed | 16/16 |
| Prior baseline CLI corpus | 17/21 exact (unchanged) |
| Prior Mixin corpus | 14/14 exact (unchanged) |
| Prior state/collection corpus | 19/29 exact (unchanged) |
| Prior config/command corpus | 12/24 exact (unchanged) |

The seven nonexact new cases are explicitly preserved in the differential
report: ambiguous same-arity and nonstatic class references become inert TODO
registrations rather than disappearing; fully qualified and explicit static-
import Fabric forms become executable known hooks where upstream retained or
missed them; a known registration with unknown phase, an explicit NeoForge
priority, and an escaping player alias remain conservative TODOs. No unsupported
event is presented as an executable port.

The actual Rust oracle verifies exact state declarations for the private
method-ref fixture, exact cross-file output paths, alias and receive-message
host output, official library-only Fabric/NeoForge mappings, synthetic
library-only mappings, and shared guard accounting. The independent generated
Rust harness compiles and runs 16 emitted positive event snippets, with stub
traces for chat/command, state increment/reset, client/player absence, received
message guards, and command cancellation. These are genuine Rust snippet
builds and executions with minimal stubs; they are not an SDK ABI or game test.

## Reproduce

From this converter package:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native --release
blood build converter.main --release -o /tmp/hopper-converter
python3 event_library_export.py --library /path/to/pinned/hopper/library --hook-signatures /path/to/pinned/hopper/core/data/hooks.txt > event-hooks.json
```

The direct Rust core fixture `event_oracle.rs` uses actual upstream
`Library::load` and the public `convert` entry point. Put it in a small
temporary Cargo package's src/main.rs with dependencies
`hopper-core = { path = "/path/to/pinned/hopper/core", features = ["convert"] }`
and `serde_json = "1"`, then build offline against the populated cache.
The oracle reads an array of source files on stdin and accepts the library
directory as its first CLI argument.

```sh
python3 event_differential.py --rust /path/to/hopper --blood /tmp/hopper-converter --oracle /path/to/hopper-event-oracle --upstream /path/to/pinned/hopper > event-differential-results.json
python3 event_generated_rust.py --rustc /path/to/rustc --report event-differential-results.json
```

All previous actual-Blood/Rust regressions were rerun and separate evidence
files retained. No game launch, network request, or remote publication was
performed.
