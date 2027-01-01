# Owned live enhanced collection iteration

The Java enhanced-for over an int array reads the element at the current
index immediately before executing its body. Mutating a later index affects
the value seen on a later iteration. The original enhanced_array_write
fixture emitted an iterator borrowing the vector for the entire loop and
then attempted to mutate it (it was also emitted as immutable). That code
does not compile in Rust. Copying the whole vector first would compile but
would be semantically wrong for mutations of future elements.

The new owner proof admits only a local fixed-size zero-initialized int
array, the existing exact bounded declaration/escape checks, and complete
immediate array assignments in its enhanced body. The receiver must be
the same owned array, every destination index is an in-bounds integer
literal, and the RHS is a bounded int tree of literal, current element,
same owned array constant-slot reads and checked wrapping addition,
subtraction or multiplication. The existing typed expression rules do the
actual width-correct Rust lowering. A live loop emits a unique hygienic
index in the fixed array's range, copies the current element into the
Java loop-local name, then runs the original body in order. No reference to
the array remains borrowed between element read and mutation. The old
read-only enhanced loop rendering is retained when the body does not use
the owner. Whole-listener rollback still applies on any untranslated
collection-dependent statement, unknown control flow or target difference.

For a unique explicitly imported java.util.List<String> or
java.util.ArrayList<String> built with the exact ArrayList constructor,
the enhanced loop also supports ordered literal additions outside the
loop, read-only String iteration, and the nonstructural ArrayList.set
operation on an exactly source-proven in-bounds constant index. The
pre-loop length is proved from direct additions before that specific loop,
not from any future pushes. Each live list iteration copies the current
immutable String value before its body, and a supported set writes a
literal String or the current element's String value. Java's nonstructural
set does not change ArrayList iterator modification state; indexed
iteration therefore observes the same current elements. Structural adds
or removes during traversal are refused, rather than silently dropping
Java's fail-fast behavior. General collection types and identity semantics
are not inferred.

Dynamic/negative/out-of-bounds indices, unknown initializers, owner aliases,
escapes/captures, nested owner writes, unknown RHS, unsupported loop-var
mutation, long narrowing, other mutable collection methods, fake imports
or actual unsafe output stay TODO. This is a narrow extension of the
existing lexical whole-listener owner proof, not a general Java compiler
or arbitrary collection migration.

## Verified differential and runtime receipt

[live-collections-results.json](live-collections-results.json) records 28
actual source replays against the previous 507b170 default Blood CLI,
independently linked native Blood converter, and actual original Rust
CLI/core. Eight previously refused source cases now convert completely,
three prior fixtures retain their exact previous six-field output, and
seventeen negative cases remain unchanged. All 28/28 current integrated default CLI replays exactly reproduce the independent linked converter projection with the original Rust fallback unavailable. The exact original
enhanced_array_write fixture (including its original key field/header)
converts 3/3 statements instead of 0/2 in the prior Blood report. The
actual original Rust generator emits 3/3 but its code is independently
compiled and demonstrably fails with E0502; the native Blood indexed
loop emits compilable Rust and preserves the actual integer values.
Future-slot, same-array RHS, Java i32 wrapping, ordered List/String
iteration and live nonstructural set traces are all verified.

Unmodified valid Java fixtures were compiled and executed on OpenJDK 21
using actual JDK arrays, java.util.List and ArrayList, plus a minimal local
Fabric tick/chat stub. The eight generated Rust fragments are compiled and
executed separately with a matching recording host stub, on both target
projections, and compare exactly against the JVM trace across two
invocations. The original no-chat fixture adds an independent generated
Rust assertion for its expected final array. The exact emitted code also
passes actual Horizon/Sunrise SDK ClientHost typechecks. These are distinct
runtime-model and real-SDK typecheck proofs, not an in-game execution or
full SDK-linked runtime claim. Five focused VM and six native-release
test groups pass; read-only loops retain their old output.

Reproduce with the pinned tools, original core oracle and SDK source pins:

```sh
python3 blood/converter/live_collections_replay.py \
  --baseline /path/to/507b170/hopper-blood \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --java "$(command -v java)" --cargo "$(command -v cargo)" --rustc "$(command -v rustc)" \
  --horizon /path/to/horizon/crates/horizon-mod-api \
  --sunrise /path/to/sunrise/crates/sunrise-mod-api \
  --horizon-lock /path/to/pinned/horizon-probe/Cargo.lock \
  --sunrise-lock /path/to/pinned/sunrise-probe/Cargo.lock \
  --target /path/to/cargo-target
```
