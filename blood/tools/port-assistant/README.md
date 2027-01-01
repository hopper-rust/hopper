# Hopper port assistant (developer tool, v1)

A **development-only** Rust AST assistant for the Rust→Blood migration. It does not
replace or run inside Hopper's production implementation. It uses the original
upstream lock's exact `syn 2.0.119`, `proc-macro2 1.0.107`, `quote 1.0.47`, serde/JSON
versions; the standalone Cargo workspace is not a production workspace member.
No generated code is applied to the repository, no file is overwritten, and it
never pushes, opens pull requests, fetches or checks out a Git ref. The authorized
user/agent reviews, compiles and tests drafts separately.

## Build and use

```sh
cargo build --locked --manifest-path blood/tools/port-assistant/Cargo.toml
# --offline also works when the pinned crates are already cached.
TOOL="$PWD/blood/tools/port-assistant/target/debug/hopper-port-assistant"
UPSTREAM="/absolute/path/to/pinned/original/Hopper"
"$TOOL" inventory "$UPSTREAM" core/src/convert/java.rs
"$TOOL" draft "$UPSTREAM" core/src/convert/java.rs widened hopper.draft
"$TOOL" draft-all "$UPSTREAM" core/src/convert/classes/writer.rs hopper.draft
"$TOOL" diff "$UPSTREAM" OLD_LOCAL_REF NEW_LOCAL_REF core/src
python3 blood/tools/port-assistant/proof/scan_ledger.py --assistant "$TOOL" --root "$UPSTREAM" --ledger blood/reports/function-inventory.tsv --out /tmp/draft-triage.json
```

`inventory` and `draft` return JSON with exact UTF-8 function spans, signature,
visibility-bearing declaration, body, full source, exact `rust_file::rust_symbol`
ledger ID, line range, attributes and syntactic dependency categories (calls,
methods, macros, type paths and value paths). Inline module and inherent impl
owners are included; trait impls use `<Type as Trait>::method` to avoid accidental
collisions. A duplicate exact symbol refuses single-symbol drafting and ambiguous
ref diffs instead of silently discarding one implementation. Dependencies are
syntactic, not a resolved Rust type/call graph. `draft-all` is a candidate list; do
not paste every generated function into one namespace without resolving collisions.

Each draft is either `status: "draft"` with Blood source or `status: "refused"`
with **null Blood source and structured issues** (source line, zero-based column,
construct, reason). Refusal is a normal successful analysis response; no compilable
fake stub is emitted. Invalid arguments, unresolved symbols and invalid local refs
exit nonzero with structured JSON on stderr. The assistant is not a Rust compiler;
`draft` is not parity. Review ownership, effects, numeric overflow/panic, Unicode,
ABI and external dependencies before applying anything. `usize/isize` maps to
64-bit in this wave. Only same-mapped-type and proven widening primitive casts
are automatically drafted; narrowing/unknown cast requires review.

Supported initial pure subset: primitive/bool/string and basic Option/Vec type
shapes, literal and variable expressions, typed locals, simple branches/returns,
match literal alternatives/wildcards, `matches!` without guards, basic Boolean
and arithmetic operators, verified string methods/ASCII predicates, byte/char
`all`/`any` closures, named/simple positional `format!` interpolation, literal
same-module constants and selected scalar conversions. Unknown type/method/call,
self receiver, unresolved field/path, generics/lifetimes/FFI/async/unsafe/cfg,
complex closures, iterator pipelines, destructuring, macro formatting specs,
unsupported control flow, collection mutation or error propagation is refused.
The tool does not guess library APIs or silently assume a target configuration.

## Read-only upstream-ref workflow

`diff REPO OLD_REF NEW_REF PREFIX` resolves both explicit local refs to commits,
reads Git blobs directly with lazy fetch disabled, and produces added/removed/
modified function records and all changed Rust file paths. It never switches refs,
stages, fetches or writes into the checkout. Source-only diff cannot prove semantic
unchanged behavior: constants, types, configuration, macros and linked dependencies
may change without changing a function body. Review changed files and dependency
inventory too. The synthetic private two-commit proof covers addition, removal,
modification, unchanged Unicode source spans and independently qualified trait
impls; worktree and HEAD remain unchanged. The original local working copy had only
one commit visible, so asking it for `HEAD~1` correctly refused rather than fetch.
The actual separately staged local upstream refs `refs/remotes/upstream/pinned` and
`refs/remotes/upstream/main` were also compared: **zero changed Rust files/functions
under core/src**, both exact ref IDs unchanged. Data/build/static changes are outside
this function-source inventory; see `proof/actual-upstream-ref-diff-results.json`.

## Prioritized actual ledger use

The current ledger triage receipt matched **475** partial/not-ported source IDs;
four are draftable by this narrow initial lowering (all currently partial, and all
included in the 74-case compiler/differential proof):

1. `core/src/convert/java.rs::widened` (numeric-expression text formatting).
2. `core/src/convert/classes/writer.rs::in_condition` (condition-parentheses helper).
3. `core/src/convert/commands.rs::parse` (literal Brigadier argument mapping).
4. `core/src/convert/classes/game.rs::each` (array formatting helper).

Six ledger trait-impl spellings did not exactly match this tool's fully qualified
symbols and are preserved as unmatched, not silently skipped. The other matched
functions require manual migration. High-value initial extraction candidates are
`core/src/convert/classes/writer.rs::end_of_text` (character-index iteration,
closure capture and Option), `core/src/jars.rs::checksum` (wrapping fold + endian),
`core/src/convert/classes.rs::Names::written`, `core/src/convert/config.rs::Config::any`,
`core/src/convert/java.rs::Frame::forget`, and `server/build.rs::main` (effects/FS).
Use `inventory`/`draft` to provide an agent exact source and dependency/error list,
then implement and test manually. No not-ported item was falsely marked draftable.
Most frequent refusal categories are method, expression, path, type, call, receiver,
pattern and local binding. The triage result is draftability, not completion status.

## Compiler and differential scaffold

`verify ABS_BLOOD WORKSPACE ABS_RUST_ORACLE ABS_BLOOD_ORACLE CASES.json` runs actual
Blood frozen check and VM/native test, then sends the exact case JSON to both
caller-provided prebuilt local oracles on stdin and compares parsed JSON output.
It performs no shell invocation or source rewriting. Child execution/capture is
bounded (180s compiler/test, 30s oracle/Git; direct-child timeout, not an isolated
process-group supervisor). The caller is responsible for trusting the explicit
local compiler/oracles. A compiler refusal or differential mismatch exits 2 and
includes structured results; an invalid invocation exits 1. Equality is evidence
for the supplied cases, not a universal proof or game compatibility claim.

Reproduce actual proof (fresh private output):

```sh
DIR=blood/tools/port-assistant
python3 "$DIR/proof/prepare_cases.py" --assistant "$TOOL" --upstream "$UPSTREAM" --out "$WORK"
cp "$DIR/Cargo.lock" "$WORK/rust/Cargo.lock"
(cd "$WORK/rust" && cargo build --offline)
(cd "$WORK/blood" && blood --all-errors check && blood test --engine vm && blood test --engine native && blood build proof.main --release -o "$WORK/blood-oracle")
"$TOOL" verify "$ABS_BLOOD" "$WORK/blood" "$WORK/rust/target/debug/assistant-rust-oracle" "$WORK/blood-oracle" "$WORK/cases.json"
python3 "$DIR/proof/regression.py" --assistant "$TOOL" --upstream "$UPSTREAM" --blood "$ABS_BLOOD" --proof "$WORK" --rust-oracle "$WORK/rust/target/debug/assistant-rust-oracle" --out "$WORK/regression"
```

The proof generator emits actual assistant drafts directly, without hand-editing
Blood draft source; oracle wrappers compile the exact original Rust function
source plus required literal constants. Witnesses: **15 actual Hopper functions,
74/74 exact original Rust vs native Blood JSON cases**, real Blood check/native
release and VM/native test execution; final hardened assistant re-emits the exact
same accepted function drafts. Includes numeric/Unicode/string/Option/format/match
edge cases. Actual 25 regression cases passed: ten original complex refusals,
seven synthetic unsupported/conditional/narrowing/etc. refusals, exact Unicode
span and read-only ref comparison, four invalid input structured errors, intentional
compiler refusal and differential mismatch (nonzero). No third-party source,
game client, SDK or compiled tool/binary is bundled. The historical JSON receipts
record only source/metadata, generated draft text and test outcomes.

## Extended, compiler-tested draft subset

The assistant restores its local binding/type information on every nested-block
exit, clears stale types when a name is rebound without an annotation, and refuses
Rust `ref` and `@` local patterns. It additionally lowers `str::strip_prefix` and
`strip_suffix` (string and literal character patterns), literal-string `unwrap_or`
for those Option results, and `is_ascii` for strings, scalar values and bytes.
The default expression is deliberately limited to a literal so translating Rust's
eager `unwrap_or` to Blood's lazy `??` cannot discard work.

A narrowly typed `str::char_indices().find_map` form is also supported: a closure
with two plain `(byte_index, scalar)` bindings, a final `bool.then_some(index)`,
and no early return, nested closure or `?`. It preserves UTF-8 byte offsets and
mutable captured state for the supported body. This is not a general iterator
translator. The actual upstream `core/src/convert/classes/writer.rs::end_of_text`
function becomes draftable without manual Blood edits; its 12 new quote/escape/
Unicode examples bring the actual differential proof to 16 functions and 86
vectors. This does not make the writer's other dependent functions complete.

The separate focused string proof compiles a small Rust oracle, extracts the
unchanged Rust-to-Blood output, and checks it with both VM and native Blood tests:

```sh
python3 blood/tools/port-assistant/proof/strings_regression.py \
  --assistant "$TOOL" --blood "$ABS_BLOOD" --rustc "$(command -v rustc)" \
  --out "$FRESH_WORK_DIR"
```

See `proof/extended-proof-summary.json` for the exact new Hopper source,
generated draft, compared outputs, compiler checks and scoped triage receipt.
The translator still refuses unresolved Rust semantics instead of pretending to
port complex generic code, and an accepted draft still requires human review and
integration tests before it is production Hopper code.

## Second draft-expansion proof (2027-01-01)

The additional subset supports:

- Literal/wildcard match arms guarded by read-only, typed boolean bindings,
  literals, negation and logical/equality combinations. Arbitrary calls, mutable
  effects and unpublished binding patterns are refused.
- Rust's total `str.split('char').next()?` and `rsplit('char').next()?` forms.
  A source expression is evaluated once in a generated local; the first/last
  half uses the Blood standard text split, retaining the entire source on no
  delimiter. Empty, absent and repeated delimiter cases are preserved. Other
  iterator/Option `?` forms, predicate splits and `next_back` remain refused.
- String repeat with a known 64-bit count and join only for known string slices
  or vectors. Arbitrary numeric narrowing or slice element types are refused.
- `Option<str>` filter only for a plain closure evaluating a known string
  predicate with a literal pattern, followed by `map_or(default, str::to_string)`
  where the default is a string. The generated block evaluates the default
  eagerly as Rust does; arbitrary closures and mappers are still refused.

The same `prepare_cases.py`/compiler verification pipeline now drafts **21 exact
original Hopper functions**, with **213/213** matching Rust/native Blood vectors.
The five newly drafted, previously partial ledger functions account for 127 new
vectors: Fabric and NeoForge HUD layer selection (both game modes), Brigadier
argument kind parsing, formatting expression assembly, and styled text assembly.
The generated Blood was not manually edited. Its checks, VM and native smoke
assertions (including the five additions), and native release oracle build all
passed. The focused Rust/string VM/native oracle now exercises 27 vectors,
including multi-byte separators and filtered Unicode fallback. Nine Rust unit
tests and 25 refusal/reference regressions also pass.

The current snapshot's ledger scan found 10 draftable declarations among 475
matched partial/not-ported rows; six exact names are unresolved. Five candidates
were newly draftable in this wave. This is a source-conversion capability, not
an integration or production completeness count. The working Rust fallback and
existing Blood runtime remain unchanged. Reproducible actual test results,
source and unedited output, and the ledger snapshot digest are in
[`proof/translator-wave2-proof-summary.json`](proof/translator-wave2-proof-summary.json).

## Third draft-expansion proof (2027-01-01)

The focused third wave adds three narrow reusable iterator shapes, not a
general Rust iterator runtime:

- A typed byte-slice/vector `iter().fold(...)` with an explicit u64 seed,
  an accumulator XOR of the widened dereferenced u8 element, and literal
  `wrapping_mul`, ending in `to_le_bytes()`. It emits an explicit wrapping
  u64 loop and fixed `[u8; 8]` little-endian output, without changing the
  checksum into an authentication or integrity guarantee. Ordinary
  potentially overflowing arithmetic, wrong element widths and a different
  endian operation are refused.
- A typed string split by a nonempty literal Unicode scalar, a closed pure
  string map with literal branches / a single captured **closure-parameter**
  interpolation, explicit `collect::<Vec<_>>()`, and literal string join.
  Empty fields and repeated/trailing separators are preserved. Closures
  with effects, external captures or arbitrary expressions are refused.
- A string's scalar sequence mapped by a closed, pure scalar substitution
  (literal, same scalar, or supported conditional), then a literal
  `usize`-sized `take` and `collect` **only in** an explicitly String-typed
  local. Rust's control category Cc is implemented as C0/C1. This is not
  general collection inference or a `Vec<char>` lowering.

The wave also fixes a real Unicode semantic mismatch: Blood 0.0.29
`trim`/`trim_start`/`trim_end` are ASCII-only whereas Rust's str methods
recognize Unicode White_Space. The generated Rust-compatible trim scans UTF-8
scalar indices, preserving the exact byte boundaries, including the all-
whitespace case. Synthetic regression tests exercise every whitespace scalar
and nearby nonmembers; no faster-runtime claim is made for this lowering.

The exact original Hopper `jars.rs::checksum`,
`convert/classes/writer.rs::indent` and `convert/classes.rs::plain_text`
are emitted unmodified by the new assistant. Together with earlier waves:
**24 actual original functions and 261/261 exact Rust/native Blood cases**,
including 48 new cases, real Blood 0.0.29 compiler/VM/native checks and release
oracle execution. The expanded synthetic string fixture has **142/142** Rust-
derived vectors checked in both engines; the negative/ref proof has 32
successful checks and the Rust tool has 12 passing unit tests. See
`proof/translator-wave3-proof-summary.json`.

The current ledger snapshot records `indent` and `plain_text` as partial
production rows, while another independently implemented production
`checksum` was already marked implemented-tested. The translator's
checksum proof is independent; do not count it as another pending row or
change the production ledger from these drafts.

## Fourth draft-expansion proof (2027-01-01)

Four additional actual Hopper declarations are automatically draftable:

- `convert/classes/game.rs::style`: restricted Rust string Debug formatting
  (`{:?}`) for a **single** explicit string argument known to contain only
  printable ASCII excluding quotes/backslashes. The proof comes from a
  literal value or an exact literal-only match arm's direct format tail;
  arbitrary strings, Unicode, escaping, additional explicit arguments, and
  intermediate/shadowing statements are refused. This is not general Rust
  Debug formatting.
- `convert/java.rs::wraps`: an exact two-Result i32 parsing let-else shape,
  with both original string parses evaluated before rebinding and the exact
  `return false` failure path; typed i32 `checked_add/sub/mul(...).is_none()`
  map to the checked Blood operations. Other widths, altered error flow,
  expression effects and closure-return contexts remain refused.
- `convert/java/kinds.rs::is_same`: a local `chars()` iterator, an exact
  `from_fn` scanner consuming the following scalar after a delimiter,
  and a closed pure scalar `all` predicate. The scanner consumes the
  delimiter and its following scalar as one pair, respects short-circuiting,
  and does not yield a value for a trailing separator. Arbitrary iterator
  closures, captures, different consumption direction, and other effects
  remain unsupported.
- `convert/java.rs::has_word`: an exact closed `Option<char>::is_none_or`
  boundary predicate, the original nonoverlapping `match_indices` semantics,
  and `any` over both adjacent scalar boundaries. Empty patterns advance by
  UTF-8 scalar, including the terminal boundary; arbitrary index calculations,
  captured predicates and unrelated iteration are refused.

The previous wave already drafted the static associated
`meta.rs::Files::wants`, but its fixture did not exercise that function.
The fourth wave includes an isolated Rust impl wrapper preserving the exact
original associated function, and compares exact metadata names, case,
prefix/suffix and unrelated-name negatives.

The fixture now covers **29 original functions and 675/675 Rust vs native
Blood JSON vectors**, including 414 additional vectors (398 for new lowering,
16 for the previously draftable static function). All 414 additional vectors
also run as independently Rust-oracle-derived assertions in both VM and native
Blood 0.0.29 engines, without modifying any generated draft. For that expanded
cross-engine proof, after building the Rust oracle and before the first Blood
check in the earlier reproducible workflow, run:

```sh
python3 "$DIR/proof/actual_vm_cases.py" --proof "$WORK" \
  --rust-oracle "$WORK/rust/target/debug/assistant-rust-oracle" --min-id 24
```

The previous 142-case synthetic string fixture remains green in both engines,
44 negative/ref regression checks pass and the Rust assistant has 16 passing
unit tests. The actual current scoped ledger snapshot matched 474 partial/
unverified/not-ported declarations; 16 are draftable, four more than wave 3.
Six exact symbols remain unresolved. The static `Files::wants` did not add
another new lowering. All statuses remain draftability only; no production
migration or gameplay/runtime completion is claimed.

See `proof/translator-wave4-proof-summary.json` for exact original source,
generated Blood source, raw new vectors, compiler receipts and snapshot digest.

## Fifth wave: reusable text predicates and guarded dispatch

Two AST lowering modules now plug into the same `draft`/`draft-all` entry points:

- [Text iterators](src/text_iter.rs) lowers a read-only subset of literal
  `str::split` with `any`/`all`, nested `Some` let-else guards, the last
  nonempty trimmed line, stripped prefixes/suffixes, tuple tests on
  `split_once`/`rsplit_once`, and decimal unsigned parse success. It
  preserves Unicode whitespace, Rust's optional leading plus, integer
  bounds and closure-local failure. It also supports whitespace-token joins.
- [Option dispatch](src/option_dispatch.rs) translates string match tables
  with literal alternatives, byte-length guards and a local closed ASCII
  classifier. Filter failure inside a supported `?` returns None from the
  enclosing Option function. Adjacent literal arms stay in one match;
  guards retain source order. No key names, prefixes or output strings are
  hard-coded. Unknown calls, captures, effects, predicates and alternate
  control-flow shapes outside this subset are refused.

These modules enable unedited drafts of four original functions:
`imports_static`, `input_key_name`, `part_of_the_loader` and `comment_line`.
The first two are still partial in the **production** ledger; the other
two already have independently implemented production equivalents. This
improves the migration tool, not Java compatibility, runtime coverage or
launch performance by itself. The more complex `glfw_key_name` remains a
checked refusal.

**Receipts:** 33 original declarations, **1,182/1,182 exact Rust/native
Blood outputs**, with 507 new cases. The 921 expanded assertions also passed
in both Blood VM and native engines (all 507 new cases included). Separate
reusable/synthetic string suite: 213 exact Rust-derived vectors in each
engine. The port assistant passed 19 Rust tests, five ledger identity tests
and 54 negative/reference/compiler checks. `cargo test --locked` in this
directory and `python3 proof/ledger_identity_test.py` reproduce the unit
checks; use the earlier `prepare_cases.py`, `actual_vm_cases.py --min-id 24`,
`verify`, `strings_regression.py` and `regression.py` recipes for both
compiled oracles. [Exact original cases, drafts and receipts](proof/translator-wave5-proof-summary.json).

The original source ledger uses short names for six generic trait impls.
Triage now retains the canonical, generic-aware AST symbol and accepts a
short name only when the AST-derived alias is unique in its file **and**
the original function-token line matches. Ambiguous or moved aliases
remain unresolved, not silently attributed. The reviewed 4162e3b snapshot
matches all 479 partial/not-ported declarations, 18 draftable, 461 refused.
Resolving names does not turn any refusal into a ported function. The draft
tool also rejects inherited and nested conditional compilation attributes
instead of guessing the active target.

## Sixth wave: closed algebraic queries and persistent map entries

The [enum query module](src/enum_queries.rs) derives a Blood enum from the
actual same-Rust-module AST declaration, including unit, tuple and named
variants with explicitly supported primitive/string/Option payloads. It
translates borrowed enum slices through `iter().any/all`, closed
`matches!` and typed variant guards, and `iter().zip` with the original
ordered match and Boolean return behavior. Zip stops at the shorter slice;
the source's subsequent length comparison remains a separate expression.

A second rule within the module recognizes the original typed
`BTreeMap<(usize, String), usize>` entry walk. It requires a proven,
same-module one-map struct, actual std collection import/path,
exhaustive or-pattern extraction of one string from every enum variant,
and the exact original key/entry/update/push shape. Rust's `&mut self`
becomes an explicit Blood mutable receiver parameter. The key is cloned
before storage; existing IDs are reused and new IDs inserted in order.
No original enum, field, argument name or literal is hard-coded. Ambiguous
patterns, custom/aliased collections, conditional or generic declarations,
unresolved effects, other entry updates and non-exhaustive extraction refuse.

Each successful draft includes the generated supporting enum/struct
declarations. Its JSON `supporting_types` and exact
`supporting_type_sources` map allow a reviewer to audit the source schema.
These are isolated draft types: merge into the actual target's reviewed
types and ownership conventions, rather than pasting duplicate declarations.

**Actual original proof:** the untouched bodies of
`commands.rs::has_quoted`, `commands.rs::exposed` and
`commands.rs::Tried::order` compiled as Rust along with their exact original
`Part` and `Tried` declarations. The assistant-generated Blood passed
**1,261/1,261** Rust-derived vectors in both Blood VM and native engines:
157 quoted queries, 970 overlap queries, and 134 persistent registrations.
The stateful proof checks every map key/value and total size after each
registration, not merely the returned order. Thirteen compiler test groups
passed in each engine. Renamed synthetic enums with numeric/Boolean/string
payloads, changed field and type names, and a separate mutable map owner
passed another **174/174** vectors in both engines. The original 33 Wave 5
drafts and their 1,182 inputs remained byte-identical; 21 Rust unit tests
passed. Scoped ledger triage resolves all 479 remaining rows, 21 draftable
and 458 refused. Those are developer-tool counts, not production parity.
No runtime Hopper behavior or release readiness is inferred from drafts.

Reproduce, using the existing pinned Cargo.lock, compiler and Clang/LLD:
```sh
cargo test --locked --manifest-path blood/tools/port-assistant/Cargo.toml
cargo build --locked --manifest-path blood/tools/port-assistant/Cargo.toml
DIR=blood/tools/port-assistant
TOOL="$PWD/$DIR/target/debug/hopper-port-assistant"
python3 "$DIR/proof/enum_query_proof.py" --assistant "$TOOL" --upstream "$PWD" \
  --blood "$(command -v blood)" --rustc "$(command -v rustc)" --out /tmp/enum-proof-new
python3 "$DIR/proof/enum_synthetic_proof.py" --assistant "$TOOL" \
  --blood "$(command -v blood)" --rustc "$(command -v rustc)" --out /tmp/enum-synthetic-new
```

See [proof/translator-wave6-proof-summary.json](proof/translator-wave6-proof-summary.json)
for exact schemas, original body source, emitted Blood, individual cases,
compiler receipts, scope and ledger snapshot digest. The remaining
`usage_text` command formatter calls an unresolved cross-module Rust
`snake` helper and is deliberately refused by this closed module.

## Seventh wave: typed Option flow and local helper bundles

The [Option flow module](src/option_flow.rs) runs only after the existing
drafting paths refuse. It accepts a closed subset of functions returning
`Option<String>`: typed string and pair `Option` values, literal-character
`split/rsplit().next()`, `split_once`/reverse splitting, fallible stripping
with an explicit None return for `?`, and chained `if let Some(...)`
bindings with short-circuit scope. It preserves shadowing through fresh
locals, exhaustive Some/None matches, early returns, and the eager argument
to `or` versus a lazy `or_else` closure. Read-only string filters, maps,
literal-array `find_map`, suffix trimming and restricted literal
format interpolation compose with these operations. A fallible strip is
never elided as a total split.

For one exact same-module dependency with a proven string parameter and
`Option<String>` result, the tool invokes its existing AST drafter and
includes its accepted unmodified function in the same namespace. It
refuses imported or unresolved helpers, recursive dependency expansion,
and helper drafts requiring further type/function declarations. The
`supporting_functions` and `supporting_function_sources` JSON fields
identify the exact bundled original function source. The entry point
retains its original name; integration still requires ownership review.

The new Unicode uppercase predicate is generated from the actual Rust
compiler's `char::is_uppercase` scalar ranges. It uses a bounded binary
search rather than assuming Blood's Unicode data or ASCII semantics
matches Rust. The verified Rust 1.101.0 toolchain reports Unicode
18.0.0. Unsupported closure effects, pointer operations, ambiguous
imports, recursion, conditional declarations, and non-string conversions
remain structured refusals.

**Actual original proof:** two additional functions draft without source
rewriting: `convert/mod.rs::glfw_key_name`, including the already
verified original same-module `input_key_name` helper, and
`convert/config.rs::current_name`. The exact Rust function bodies
and the extracted helper compiled independently; **3,000/3,000** outputs
matched the untouched assistant Blood source in both VM and native engines.
This comprises 1,022 GLFW/input strings, 208 old-config names, and
1,770 adjacent Unicode uppercase transition codepoints. The previously
documented GLFW refusal is superseded by this proof.

Another 153/153 synthetic Rust-derived tests cover eager/lazy Option
evaluation (including a fallible eager alternative), a renamed local
helper and chained Some binding, string matching and literal-array
search. Blood compiler checks and the 26 actual/5 synthetic test groups
passed in both engines. The assistant passed 22 Rust unit tests and all
54 prior negative/reference/compiler regression checks (the newly
supported GLFW helper is replaced by a still-unsupported original
declaration in the refusal list). All 36 previous actual drafts remained
byte-identical to the 2,443 previously verified input receipts. The
current ledger matches 479 remaining declarations: 23 draftable and
456 refused. This is draft capability only, with no production status
promotion or game behavior claim.

Reproduce after the pinned Cargo build:
```sh
DIR=blood/tools/port-assistant
TOOL="$PWD/$DIR/target/debug/hopper-port-assistant"
cargo test --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/option_flow_proof.py" --assistant "$TOOL" --upstream "$PWD" \
  --blood "$(command -v blood)" --rustc "$(command -v rustc)" --out /tmp/option-proof-new
python3 "$DIR/proof/option_flow_synthetic.py" --assistant "$TOOL" \
  --blood "$(command -v blood)" --rustc "$(command -v rustc)" --out /tmp/option-synthetic-new
```

See [proof/translator-wave7-proof-summary.json](proof/translator-wave7-proof-summary.json)
for actual source, bundled dependency identity, emitted Blood, per-case
oracle outputs, compiler version/range proof, regression counts and ledger
digest.

## Eighth wave: closed scalar string builders and prefix scans

The [scalar text module](src/scalar_text.rs) adds reusable String-builder
drafting after existing paths refuse. Locally owned String builders and
primitive locals can be mutated through a bounded subset of scalar
iteration, Boolean assignment, conditional/character-pattern branches,
String push and push_str, and full per-scalar uppercase extension.
`chars().enumerate()` counts Rust Unicode scalar positions, not UTF-8
byte positions. Character-array replacement is simultaneous, not a
sequence that can replace its own insertions. Mutable borrowed strings,
mutation of an iterator source, unresolved calls, arbitrary iterator
adapters, early loop exits and unknown writes remain refusals.

Two structural iterator rules preserve the Rust source's actual scope:
first-scalar uppercase expansion followed by the remaining untouched
UTF-8 text (including empty input), and an ASCII-delimiter prefix scan
using `take_while`, an explicitly proved byte-length sum, bounded
`split_at` and subsequent string transforms. An unsupported separator,
incorrect delimiter width or unknown predicate refuses. Named imports
such as `use foo::{self, T}` now preserve the exact local name foo
rather than being treated as glob imports; unresolved relative self
imports and actual globs remain conservative.

Exact Unicode uppercase/lowercase properties and full uppercase scalar
expansions come directly from the Rust compiler's character tables.
Single-scalar changes are compressed into sorted signed-offset runs;
multi-scalar expansions are emitted explicitly. This does not assume
Blood's built-in Unicode version matches Rust's, and does not advertise
general locale-dependent string case conversion. The proof records the
Rust compiler's Unicode 18.0.0 version.

**Actual original proof:** six exact original Hopper declarations now
draft in this module: `convert/state.rs::constant_name`,
`convert/config.rs::words`, `convert/mod.rs::library_name`,
`convert/java.rs::snake`, `server/src/roadmap.rs::slug`,
and `core/src/generate.rs::toml_str`. The first three are still partial
production ledger rows; the latter three already have independently
tested production equivalents. The actual Rust bodies compiled unchanged
and yielded **9,356/9,356** exact Blood VM/native comparisons:
1,854 ordinary and adversarial strings, 3,202 comparisons covering every
one of the 1,601 scalars whose full uppercase mapping changes, and
4,300 comparisons across 2,150 adjacent boundaries of both Unicode
case-classification tables. All 28 test groups passed in both engines.

A separate renamed synthetic receipt exercised scalar indexing with
mutable state, overlapping replacement sets, renamed first-scalar
iterators, lowercase-prefix selection with a different delimiter, and
character match guards. All 388/388 comparisons passed in both engines.
The assistant passed 23 Rust unit tests and 54 prior negative/reference/
compiler regressions. All 38 previously validated actual drafts and
their 5,443 input receipts remained byte-identical; the final six new
actual draft bodies were also byte-identical to the compiler-tested
versions after ownership hardening.

The current production ledger has 477 outstanding audited declarations
after separate native work. All match the assistant's source inventory:
25 draftable, 452 refused. These are developer-tool counts, not
completed production functions or game compatibility claims.
No production status is promoted based on an isolated draft.

Reproduce with the pinned toolchain:
```sh
DIR=blood/tools/port-assistant
TOOL="$PWD/$DIR/target/debug/hopper-port-assistant"
cargo test --locked --manifest-path "$DIR/Cargo.toml"
cargo build --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/scalar_text_proof.py" --assistant "$TOOL" --upstream "$PWD" \
  --blood "$(command -v blood)" --rustc "$(command -v rustc)" --out /tmp/scalar-proof-new
python3 "$DIR/proof/scalar_text_synthetic.py" --assistant "$TOOL" \
  --blood "$(command -v blood)" --rustc "$(command -v rustc)" --out /tmp/scalar-synthetic-new
```

See [proof/translator-wave8-proof-summary.json](proof/translator-wave8-proof-summary.json)
for original source spans, emitted Blood and exact oracle outputs,
Unicode version, check results, regression counts and ledger digest.

## Ninth wave: typed field projection and collection ownership

The [collection field module](src/collection_fields.rs) adds a distinct
**field-projection draft** for methods of local Rust structs. It does
not invent or replace an entire receiver type. The generated Blood
function takes exactly the touched, disjoint BTreeMap/BTreeSet/Vec fields
as parameters (mutable for mutations), leaving all other owner fields
in the actual integration's owner. Each draft carries a structured
`field_projection` with original receiver name, Rust field types,
Blood parameter names/types, opaque payload type parameters, alias
source evidence, and the explicit adapter contract. These are not
drop-in methods on an invented equivalent struct: connect the
parameters to the real target's reviewed receiver fields.

A bounded resolver checks actual local and explicit relative module
aliases/re-exports inside the supplied source root. For example, the
original `Frame` field `Vars<'a>` resolves through the actual
`classes::writer` alias to `BTreeMap<&'a str, Var>`; `Field<'t>`
and `At` resolve to their real tuple aliases. No external crate type
layout is guessed, and opaque values retain generic type parameters,
rather than fabricated structs. The adapter must instantiate them with
their reviewed Blood representations, preserving original value and
drop semantics (and Clone only where declared). Known custom Drop
effects, unknown collection implementations, unresolved keys, loan
violations, aliases without a proven collection shape and arbitrary
receiver effects are refused.

The admitted rules include map/set membership and removal, clearing,
Vec truncation/ordered length tuples, explicit disjoint field mutations,
and narrow Option entry insertion. A consumed Rust Option payload is
a Blood `move` parameter with moved pattern binding, not a guessed
clone. Borrowed map value accessors use `get_view` and explicitly state
the map lender with `from`; string-field views keep that provenance.
A static-string selection emits the selected immutable text value.
Local supporting structs are emitted only for known simple field
layouts. Full receiver-type conversion, arbitrary Result/iterator
effects, AST/game-dependent methods, and lazy declaration stream
materialization are outside this rule family.

The read-only `type-source ROOT FILE.rs TYPE` command extracts a unique
exact AST struct/enum/type-alias declaration and source span, using
the tool's same bounded-root rules. It provides the type witnesses
needed to compile original method oracles; it does not choose,
resolve, or modify types in the source tree.

**Actual original proof:** 12 original methods from five owner families
now emit compiler-tested isolated field adapters:

- `Frame::{declare,forget}`, including the real cross-file Vars alias;
- `Config::{any,has,option}`;
- `State::{constant,variable,cast,give_up}`;
- `Class::has_method`;
- `Written::{len,cut}`.

The first ten are pending production ledger rows; the two Written
rollback methods already have independently tested production
implementations. The exact original full owner structs, their actual
dependent type declarations, and all method bodies compiled with
the pinned original tree-sitter and tree-sitter-java dependencies.
The **3,212 original-derived comparison assertions**, across 77
test groups in each Blood VM/native engine, checked persistent
Frame state after each mutation, Config and State lookups, borrowed
values, map membership including an empty method vector, complete
rollback vector contents, and no change to untouched original
receiver fields. Opaque payload tests use explicit normalized fixture
value representations; they are not evidence that game/AST/ABI payload
types have already been ported. The exact original Rust payloads
were used in the independent oracle.

The safe adapter emitter was checked with 24 Rust unit tests. Previous
54 refusal/reference/compiler checks remain part of the regression
suite. All earlier 44 actual draft bodies and the 14,799 prior verified
input receipts remained unchanged; all 12 final projection draft
bodies were byte-identical to their compiler-tested sources after
the last refusal hardening. These are development-only draft
capabilities, not a production migration count.

Reproduce using the existing pinned Rust/Blood/Clang environment:
```sh
DIR=blood/tools/port-assistant
TOOL="$PWD/$DIR/target/debug/hopper-port-assistant"
cargo test --locked --manifest-path "$DIR/Cargo.toml"
cargo build --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/collection_projection_proof.py" --assistant "$TOOL" --upstream "$PWD" \
  --blood "$(command -v blood)" --cargo "$(command -v cargo)" --out /tmp/field-proof-new
```
The proof uses the original lock in a private temporary Rust Cargo
workspace, normalizes only its root package entry and builds offline.
It needs the original pinned crates cached locally. An optional
`--rust-target` path reuses a trusted compilation cache.

See [proof/translator-wave9-proof-summary.json](proof/translator-wave9-proof-summary.json)
for the exact original owner/type declarations, emitted field adapters,
alias provenance, assertion receipts, previous-draft stability and
ledger snapshot digest.

### Closed aggregate / recursive enum drafts (wave 10)

The aggregate module resolves actual Rust record and enum definitions,
explicit imports/re-exports, named field accesses and transitive
inherent methods. It supports closed record constructors and owned
updates, immutable borrowed receivers, scalar field mutations, exact
derived unit/tuple enum variants, borrowed matches (including guards
and alternative bindings), and recursive boxed payloads. It emits
all referenced type layouts and helper definitions in the draft, rather
than a guessed record or mocked callee. Each emitted type layout and called function has a
path, symbol and byte-exact source in `draft.aggregate_evidence`. Literal
constants are extracted from their original declarations; the proof
records these exact source declarations separately.

This path drafted the complete actual typed-expression writer family:

- `Ex::{new,atom,number,form,known}` (creation and owned updates);
- `Ex::{at,typed,object,method,then,there,lent,key}` (precedence,
  literal suffixes, nullable and lending decisions, method syntax).

The drafts carry the original recursive `Ty` algebraic enum, `Game`,
`Form` and `Ex` layouts and only the transitively used original query
methods and class-link helper. No opaque fake type is required for
this family. `Box<T>` reads are views; an explicit Rust clone of the
inner value becomes an owned Blood copy, not a borrowed view returned
as owned. The adapter for a Rust `impl Into<String>` parameter accepts
the already-converted Blood `str`: integration must perform the
original conversion at the appropriate evaluation point. Static
borrowed text returns are represented as Blood text values; arbitrary
borrowed returns, mutable-reference methods, custom trait/Drop
implementations, foreign effects, unresolved types/calls or
conditional declarations are refused. This is a closed AST drafting
subset, not a Rust trait solver or a replacement for a compiler.

The independent proof compiles the original `Ex`, `Ty`, `Game` and
`Form` declarations and all actual supporting method bodies unchanged
with pinned Rust, then compares generated Blood adapters over all 32
selected actual Rust type trees (including every unit and payload
variant, every Game variant, nested boxes and nullable collections),
all four Forms and both literal states. Its **3,328 exact
original-derived vectors, 11,520 comparison assertions**, and 104/104
test groups passed both Blood VM and native. Comparison includes all
five fields of returned records rather than only the emitted Rust
string, plus input diversity in precedence, empty/Unicode/control/
separator text, and nested type renders. All 27 Rust unit tests
passed, including 11 unsupported aggregate cases. The previous 54
negative/reference/compiler checks also passed, all 56 prior actual
draft bodies remained byte-identical, and all 13 new emitted bodies
were unchanged from the compiler-tested sources after final hardening.
The pinned ledger snapshot contains 476 pending rows, 476 matched
exactly, 48 draftable (+13), 428 refused and zero unmatched.

Reproduce in the pinned Rust/Blood/LLVM environment:

```sh
DIR=blood/tools/port-assistant
cargo test --locked --manifest-path "$DIR/Cargo.toml"
cargo build --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/aggregate_proof.py" \
  --assistant "$PWD/$DIR/target/debug/hopper-port-assistant" \
  --upstream "$PWD" --blood "$(command -v blood)" \
  --rustc "$(command -v rustc)" --out /tmp/aggregate-proof-new
```

See [proof/translator-wave10-proof-summary.json](proof/translator-wave10-proof-summary.json)
for exact original declaration and dependency provenance, emitted
qualifier/ownership-aware drafts, oracle vectors, comparison receipts
and earlier-draft stability. This developer tooling does not alter any
production port ledger status or claim the generated adapters are
already wired to the production Java converter.

### Real retained-context Result/Option adapters (wave 11)

The aggregate module now also audits a complex owner's actual receiver.
If the original receiver is an immutable reference and the AST proves
that neither the method nor its resolved calls access the receiver,
the generated function omits it and records the **complete original
owner declaration** as provenance. The same proof is checked for
recursive calls (notably `Writer::cast`); a self call that depends on
unknown or mutable owner state is refused. An alternative, narrow
read-only projection accepts only the exact touched, independently
Copy-capable scalar/record fields of the owner. It passes those fields
as named inputs, not a reconstructed or incomplete owner. Mixed
unresolved method/field effects, foreign calls, hidden or mutable
receiver operations are refused.

New actual original families are:

- `Writer::{id,place,same_game,game_field,cast}` and `is_id`:
  receiver-independent identifier expressions, index checks, game
  field access and comparison, and the original recursive number-cast
  rules, including nonnumeric and malformed original input behavior;
- `Writer::path`: read-only `class` and `outside` receiver projection;
- `Class::place`: read-only `Place` receiver projection, emitting the
  actual `Place { file, class }` layout.

The AST lowerer supports exact `Result<T,String>` aliases (including
the real original `Res<T>` alias), `Option<T>` constructors, typed
fallible return/propagation, tuple patterns and read-only projected
field expressions. It checks the original generic error helper
declaration's actual body before lowering the helper, and does not
assume that every function with a familiar name has standard error
semantics. Signed-decimal parse acceptance is checked using the
original width, exact ASCII sign/digit rules and bounded accumulation;
unknown number widths and effectful conversions are refused. Older
field, enum, string and closed aggregate drafts are preserved.

The proof copies the **complete original core workspace** and appends
private fixture-only instrumentation; it does not recreate a reduced
`Writer`, `Own`, `Class`, `Ty` or `Ex`. Rust compiles the actual
upstream source using the original pinned Cargo lock, builds real
tree-sitter AST sources, constructs the original `Own` and `Writer`
with their genuine constructors, and invokes the original method
bodies. Test wrappers merely make private fields/results observable.
The generated Blood modules then compare complete returned record
fields, precise errors/absence, original tag/literal/form state,
whitespace, arbitrary UTF-8, signed decimal boundaries, huge values
and real per-file/nested class ownership cases. The original full-core
reference passed, and **3,597 actual-derived input vectors, 17,387
assertions, and 150/150 test groups** passed on both Blood VM and native.
All 30 Rust unit tests and 54 prior negative/reference/compiler checks
passed. Eight new actual methods were compiler-tested; all 69 prior
actual draft bodies and all eight final new draft bodies remain
byte-identical after structural hardening. Shared immutable AST module
cache and a structural preflight prevent unsupported large methods
from exhausting the ledger scan deadline. The pinned snapshot had
476 pending rows, all 476 matched, 56 draftable (+8), 420 refused,
and zero unmatched. There is no production
migration or wiring claim.

Reproduce under pinned Rust/Blood/LLVM:

```sh
DIR=blood/tools/port-assistant
cargo test --locked --manifest-path "$DIR/Cargo.toml"
cargo build --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/context_result_proof.py" \
  --assistant "$PWD/$DIR/target/debug/hopper-port-assistant" \
  --upstream "$PWD" --blood "$(command -v blood)" \
  --cargo "$(command -v cargo)" --out /tmp/context-result-proof-new
```

An optional `--target` reuses an already pinned local Cargo build
cache; the original crate dependencies must be cached for the offline
test run. The proof receipt is
[proof/translator-wave11-proof-summary.json](proof/translator-wave11-proof-summary.json).

### Retained writer coercion graph and typed collection propagation (wave 12)

The closed aggregate lowerer now builds an explicit immutable receiver
call graph from actual inherent method declarations and computes the
transitively accessed field set by fixed point, including recursive
calls. A helper receives only the fields actually required by that
helper's reachable graph, not an invented full owner or global context.
It resolves the original owner and caller module; only uniquely
identified, supported inherent methods are accepted. Mixed direct
field/method effects and unknown branches still fail closed.

New actual original functions:

- `Writer::is_changed_text`: exact `BTreeMap<&str, Var>` lifetime-only
  `Vars<'t>` alias and `BTreeSet<&str>` field projection. The translated
  predicate visits an ordered cloned-key snapshot, reads each value via
  `get_view` (no unnecessary value clone), and stops at the first
  matching predicate. Opaque/fake variable records are not involved.
- `Writer::{as_type,give,pair}`: actual recursive nullable/coercion
  branches, derived recursive type ordering, immutable per-helper
  state, exact original error/absence propagation, and owned tuple
  results with scoped shadowing.
- `Writer::{fractions,numbers}`: explicitly resolved borrowed slice
  map, original `Res<Many<_>>` collect shape and immediate `?`
  boundary, in-order successful values and first-error propagation.
  The result is joined only after all elements succeed, preserving
  the empty collection and failure behavior.

The collection predicate and map closures are only admitted for
narrow, read-only closed forms (no mutable capture, nonlocal return,
foreign effects, unverified type aliases, or unstated iterator
methods). The emitter preserves original layouts and included source
paths, and compiles the actual `Var`, `Ex`, `Ty`, `Game` and `Form`
representations rather than making a substitute context. The proof
uses the full original core workspace and Cargo lock, constructs the
actual original `Own` and `Writer` with real tree-sitter input, and
only appends private fixture accessors. A data table exercises
actual original methods without recompiling thousands of expanded
test calls; both error values and every returned aggregate field are
checked against the generated Blood modules with their original
container/enum semantics. **2,917 actual-original input vectors and
4,907 comparison assertions** passed all 122/122 tests in both Blood
VM and native. All 33 Rust unit tests (including five new refusal
cases), and all 54 prior negative/reference/compiler checks passed.
All 77 older draft sources and all six current compiler-tested draft
sources remained byte-identical. The pinned ledger snapshot had
476 exact pending matches, 62 draftable (+6), 414 refused and no
unmatched rows.

#### Bridge guide for production-port agents

1. Generate the exact root method and transitive source module, e.g.
   `hopper-port-assistant draft . core/src/convert/classes/writer.rs Writer::as_type hopper.review.coerce`.
   Keep the JSON `aggregate_evidence` and the pinned commit with the
   draft. The module contains its resolved source-derived layout and
   helper declarations, so review that set before inserting it.
2. Review the boundary before using it: this family expects borrowed
   original-shaped `changed: std.BTreeSet<str>`,
   `vars: std.BTreeMap<str, Var>` and values with the exact recursive
   `Ty`/full `Ex` layout. Existing flattened production type/context
   structures are not nominally identical. Supply a reviewed,
   equivalent typed conversion for those fields; preserve live state,
   original input ordering and error/absence semantics. Do not replace
   borrowed views with arbitrary clones or fabricate missing owner
   information.
3. Use one selected generated namespace as a coherent typed module.
   Independently emitted namespaces have separate nominal types even
   with identical source layouts; merge only verified identical common
   declarations, or use explicit typed adapters. Keep unchanged
   original model/ABI boundaries and compile the integrated module.
4. Run the exact differential proof and an end-to-end original-vs-new
   converter test using real local state and both VM/native backends.
   Regenerate and differential-test after upstream changes; a draft
   or a passing isolated unit test never automatically updates the
   production parity ledger.

Reproduce under pinned Rust/Blood/LLVM:

```sh
DIR=blood/tools/port-assistant
cargo test --locked --manifest-path "$DIR/Cargo.toml"
cargo build --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/coercion_graph_proof.py" \
  --assistant "$PWD/$DIR/target/debug/hopper-port-assistant" \
  --upstream "$PWD" --blood "$(command -v blood)" \
  --cargo "$(command -v cargo)" --out /tmp/coercion-graph-proof-new
```

An optional `--target` reuses a pinned Cargo build cache. The full
original crate dependencies must be cached for this offline proof.
See [proof/translator-wave12-proof-summary.json](proof/translator-wave12-proof-summary.json)
for the exact recorded original methods, layouts, aliases,
transitive source provenance, vectors and compiler receipts.

### Mutable retained Writer fields and error-side effects (wave 13)

The next aggregate module family handles audited **mutable** receiver
projections and per-helper transitive effects. A mutation passes a
real mutable field to a resolved method, rather than cloning the
entire owner or silently changing an immutable argument. The current
supported stored collection operations are explicit ordered set
extension, map insertion, and the narrow original filtered
map-entry update in a borrowed-slice loop. For the last operation
Blood's `BTreeMap` has no mutable entry view: the adapter gets a
cloned original-shaped derived value, checks its exact predicate,
updates the proven copy field, reinserts it at the same key, and
appends the owned key to the original ordered output. It refuses
unresolved mutable references, arbitrary callbacks, unsupported
mutation order, custom record effects, and foreign collection
layouts. Borrowed Rust string keys become owned Blood strings; set
extension and explicit replacement may copy keys/values, so these
are semantic rather than performance claims.

New actual original mutable families and their integration boundaries:

- `Writer::changing` → `changing(mut assigned, names)`.
- `Writer::there` → `there(mut vars, known)`. Only previously
  unknown nullable variables are marked, and the returned names
  preserve first-seen input order.
- `Writer::declare` → `declare(mut vars, java, move ty, form)`.
  The original name-collision check precedes the insertion.
- `Writer::param` →
  `param(assigned, mut vars, java, ty, mut lines)`.
  This uses the actual transitive declaration and borrowing/type
  formatting dependency graph and preserves the original mutations
  and line emission even on error. In particular, a later error
  from an assigned non-copy value does **not** undo a preceding
  successful declaration.

The module `name_shapes.rs` admits narrowly proven complete AST
shapes of the original class acronym-aware snake conversion, Java
per-uppercase conversion, keyword escaping and wrapper composition.
It resolves the actual imported Java module and original helper
sources and extracts the exact reserved identifiers from the
original local constant AST. Changed shapes, names with unavailable
dependencies or different effect/keyword contracts are refused.
Both ASCII-only case rules and preservation of other Unicode scalar
values are covered by the Rust differential.

**Production bridge:** pass the actual live mutable fields at the
original call boundary, including the separate mutable output-line
vector where applicable. The emitted `Var`, recursive `Ty` and
`Form` are source-derived nominal layouts; unify or explicitly map
them with the already generated coercion graph from wave 12 before
integration. Do not replace mutable arguments with temporary cloned
contexts, nor add rollback to the error path. Higher-order
`Writer::with` remains refused: arbitrary callback access to the
whole original owner is not proven by this field subset. Apply the
same compiler/original differential gates as earlier waves; there is
no production parity promotion.

The complete original core workspace and lock are copied privately,
and original `Own`, `Writer`, Java parser and state declarations
are compiled unchanged with a test-only driver. Its **722 sequential
actual-original operations and 33,038 complete-state/result
comparison assertions** passed every one of 52 Blood VM and 52
Blood native test groups. Tests check full variable record state
(name, type, form and null knowledge), assigned set, emitted lines,
every returned result and ordered name list after each operation,
including errors and repeated/colliding names. All 36 Rust unit
tests passed, including five new effect/shape refusal cases; all
54 prior negative/reference/compiler checks also passed. All 83
previous actual draft sources and all four new compiler-tested
sources remained byte-identical. The pinned ledger had 476 exact
pending matches, 66 draftable (+4), 410 refused and no unmatched
rows. Original declaration results include 161 successes/49
errors; original parameter results include 163 successes/125
errors.

Reproduce with pinned Rust/Blood/LLVM:

```sh
DIR=blood/tools/port-assistant
cargo test --locked --manifest-path "$DIR/Cargo.toml"
cargo build --locked --manifest-path "$DIR/Cargo.toml"
python3 "$DIR/proof/mutation_graph_proof.py" \
  --assistant "$PWD/$DIR/target/debug/hopper-port-assistant" \
  --upstream "$PWD" --blood "$(command -v blood)" \
  --cargo "$(command -v cargo)" --out /tmp/mutation-proof-new
```

The optional `--target` reuses a pinned Cargo build cache; original
crate dependencies must be cached for the offline full-core proof.
See [proof/translator-wave13-proof-summary.json](proof/translator-wave13-proof-summary.json)
for original source provenance, actual input sequences and entire
expected state after every operation, compiler and differential
receipts.
