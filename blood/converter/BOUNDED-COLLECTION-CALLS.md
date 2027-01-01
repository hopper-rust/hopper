# Source-ordered owned collection calls

The existing hook-local ownership gate now has a separate closed linear
call plan. A fresh collection declaration must resolve the exact explicitly
imported java.util List/ArrayList, Map/HashMap or Set/HashSet type and exact
no-argument constructor. Conflicting imports and source type shadows are
rejected. The existing declaration/name collision and whole-listener
fallback remain active. Every owner occurrence is checked; direct mutations
must be entire top-level statements. Reads must be known total operations
at that exact source position, and delayed/captured expressions are
rejected. The plan keeps a source-positioned rendering for each operation,
not a representation of the final collection that could accidentally admit
an earlier invalid operation.

* `List<String>` / `ArrayList<String>` and `List<Integer>` /
  `ArrayList<Integer>` use a typed Vec. Direct add, checked positional
  insert, set, positional remove and clear maintain the exact current
  length. get admits an in-range decimal int index or exactly the original
  `owner.size() - 1` pattern with proven nonempty length at that use. size,
  isEmpty and literal contains preserve Java's ordering/contents semantics.
  String reads clone the immutable value, so later replacement cannot alter
  an earlier observation.
* `Map<String,Integer>` and `Map<String,String>` use a typed HashMap.
  Direct put (including replacement), remove and clear update the literal
  key presence proof. get requires a key established before that call;
  missing or nullable values are never presumed. containsKey, size and
  isEmpty are explicit. getOrDefault admits only a closed non-null literal
  fallback (Java eagerly evaluates this argument, unlike a lazy default).
* `Set<String>` / `HashSet<String>` use a typed HashSet with literal
  membership, add, remove, clear, size and isEmpty; duplicate inserts and
  removal have the same content semantics. No iteration or ordering
  behavior is inferred for HashMap/HashSet.
* Mutation values are closed literals or total same-owner reads. Integer
  arithmetic is limited to the bounded Java int `+`, `-`, `*` expression
  tree and explicit wrapping. Get of an Integer in an ordinary expression
  requires an exactly direct `int` local initializer, proving Java's
  unboxing; the known numeric mutation-value context also supports safe
  same-owner reads. Boxed reference equality and arbitrary boxed uses are
  not inferred. String reference identity is not substituted by content
  equality.

The previous live enhanced-for array/list proof is preserved as a separate
fallback; this new linear plan does not infer arbitrary mixed loops, nested
writes, map/set iteration, fail-fast structural mutation, aliases, owner
escape, nullable keys/values, arbitrary getters, unknown default or mutation
arguments, dynamic indices, unproved conditional writes, escaped literals
or general generic collection implementations. The converter is deliberately
partial; these calls remain bound to the existing supported listener and
SDK paths. Actual SDK-linked or game runtime parity is not claimed.

## Source provenance and proof

[bounded-collection-results.json](bounded-collection-results.json) records
37 replays against the previous wave10 default CLI (`98f8ac7`), the
independently linked Blood converter, and actual original Rust CLI/core.
All 37 current integrated default CLI replays reproduce the independent
linked projection exactly, with the Rust fallback unavailable.
The original fixture patterns are pinned by original source-file hash:
`core/src/convert/tests.rs` Names.last() (`all.get(all.size() - 1)`),
`core/src/convert/classes/tests.rs` list dedup contains and kept SEEN.add(size)
patterns, and keyed Integer get / nullable String get. Their proper-import
hook adaptations deliberately create a fresh local before testing the same
operation; they are not mislabeled as the original class/argument owners.
Three separate controls retain the exact original class method bodies under
explicit JDK imports and have byte-identical prior Blood projections. The
actual original core is independently run for all cases and its differences
are recorded (including existing class-writer differences).

Nine formerly refused callbacks now convert all their statements (including
four positive original-expression adaptations). Four prior output controls
are exact; twenty negative outputs are exact. One additional String identity
negative still emits zero active statements and no new state, but dependency
rollback collapses four Java TODO comments into a single inert TODO group.
Original Rust conversion counts and exact fields are recorded per case,
not treated as an automatic behavioral oracle. For instance the overflow
case exercises Java's wrapping and the Unicode map case verifies immutable
String copy, exact key and value behavior after replacement.

Actual OpenJDK executes all nine valid sources twice with real java.util
collections and a minimal Fabric tick/chat stub. The emitted Rust hooks
compile and execute separately using a recording host on both Horizon and
Sunrise, matching the JVM traces exactly. In addition, the exact emitted
source passes actual pinned Horizon and Sunrise SDK `ClientHost` cargo
checks. Both focused VM and native Blood test groups are 5/5. The isolated
converter check passes; lint has existing baseline warnings in unrelated
modules, not a clean-lint claim. The previous
[live collection replay](bounded-collection-live-regression-results.json)
also passes all 28 source cases against this independently linked converter
(eight existing positive runtime cases, three exact prior controls and
seventeen exact refusals). SDK-linked runtime and in-game testing were
not run.

Reproduce using the pinned compiler, original CLI/core oracle, and both SDK
source pins:

```sh
python3 blood/converter/bounded_collection_replay.py \
  --baseline /path/to/wave10/hopper-blood \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --java "$(command -v java)" --cargo "$(command -v cargo)" --rustc "$(command -v rustc)" \
  --horizon /path/to/horizon/crates/horizon-mod-api \
  --sunrise /path/to/sunrise/crates/sunrise-mod-api \
  --horizon-lock /path/to/pinned/horizon-probe/Cargo.lock \
  --sunrise-lock /path/to/pinned/sunrise-probe/Cargo.lock \
  --target /path/to/cargo-target
```
