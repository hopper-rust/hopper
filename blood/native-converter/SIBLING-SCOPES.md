# Source-proven sibling lexical frames

The original `Frame::forget` clears eight categories of name bindings (typed
locals, roles, keys, config references, local renders, kinds, moved values,
and numeric width) without erasing the source-wide declaration/reassignment
analysis. The native AST frame implements that operation, and now uses it
when admitting and leaving independently scoped sibling Java blocks. Reusing
a spelling in a later block, especially with a different primitive or String
type, can no longer force both blocks to remain Java solely because the
portable hook converter's nested local subset did not admit those types.

The new native path requires a single top-level fieldless class, a single
parameterless method with exactly one direct Fabric client-tick registration,
and two to eight sibling lexical blocks of bounded simple statements.
The scope walker accepts only source-local primitive/String declarations,
checked local assignments and known Component literal client-player chat
calls. It proves that all value references bind within the current scope and
explicitly forgets every binding on exit. Imports must identify the real
Fabric and Component names; name collisions across Rust spelling, duplicate
declarations within one scope, stale names, nested callbacks, escapes,
unsupported initializer calls, external state and other effects stay refused.
No arbitrary Java lifetime/type inference or omitted-source proof is implied.

Each accepted scope is then converted through the existing actual Blood hook
converter using the original source/import/registration context and only its
source-proved noncapturing lexical block as the listener body. All scopes must
fully convert with no added state, variables, metadata, classes, keys, warnings
or target differences. The existing report must be exactly a sequence of
those sibling groups: already emitted executable groups must match the new
rendered groups **exactly**; only entirely inert TODO groups can be replaced.
The source scopes, braces, counts, and ordering remain unchanged. The portable
fallback is still available if the AST proof or translation does not admit the
entire sibling sequence.

## Evidence

The [replay receipt](sibling-scopes-results.json) compares the pinned original
Rust core and original CLI, published c0d2485 default Blood CLI, and linked
Blood converter. Five positives convert previously refused sibling scopes;
four match the original in all nine compared report fields, and the fifth
differs only in the emitted wrapping long arithmetic expression. Actual
unmodified Java sources compiled and ran on OpenJDK 21 with a minimal local
Fabric tick/chat stub; the five emitted Rust fragment executables compiled
and ran with an equivalent capture stub. All five stdout traces match after
two hook invocations, including a long overflow from MAX to MIN. Seven
negative source cases preserve the full previous six-field native CLI report. The integrated native default CLI reproduced the linked backend projection on all 12/12 cases with no original Rust fallback.
Three focused native-release test groups pass (including all eight binding
categories on the direct AST Frame operation). No game or SDK runtime is
claimed; this only reuses previously admitted chat and arithmetic hooks.

Reproduce:
```sh
python3 blood/native-converter/sibling_scopes_replay.py \
  --baseline /path/to/c0d2485/hopper-blood \
  --backend blood/bin/hopper-converter --front blood/bin/hopper-blood \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference \
  --rustc "$(command -v rustc)" --java "$(command -v java)"
```
The original core oracle is `blood/converter/own_oracle.rs`. Omit `--front`
to reproduce the standalone linked-backend receipt without the integrated
default CLI.
