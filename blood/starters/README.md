# Native original starter fixture emitter (Blood 0.0.29)

This package ports the synthetic CI fixture logic from the pinned upstream
`core/examples/starters.rs` without changing its deliberately minimal Class format
or its made-up Java example. The class files are **not executable Java**, and the
original full Java example is a converter stress test, not an actual game fixture.
All original data and labels are preserved.

`ClassPool.add/text/class/annotation` and `class_file` write the original JVM pool,
annotation and method byte layout. Pool/name overflow fails closed outside the original
bounded synthetic use. `uses`, `fabric`, `mods`, `fixture_zip` emit the exact nine
fixture inventories in their original order, including all mapping-library reference
names chunked 500 per `demo/Names*.class` and the unchanged MIT `KEYS_JAVA` constant.
The first-party ZIP writer uses the same Deflate method and ordered member payloads;
outer ZIP byte/encoder metadata equality is not claimed.

`newest_per_game` selects the last build of each exact game in each target's original
catalog order (not simply the newest build of a target): Horizon 26.3 `c666da0`,
Horizon 26.4.1 `b7fad5b`, Sunrise 26.3 `814d486`. The matrix therefore has **27 projects**.
`project_request` preserves the original example title/empty URL/license/source link
and fake `0a`×64 SHA-512 metadata (clearly synthetic, never independent provenance).
`convert_fixture` uses the actual current Blood converter with the library-backed
hook mapping projection. `verify_project` checks the exact original required hook,
consume-click, class file and class call assertions. `verify_project_tree` executes
those checks on a generated directory; the fixture CLI refuses existing output paths.

## Independent original differential

`proof/make_oracle.py` copies original Rust sources and replaces **only** the example
main with a receipt driver. Original `Class`, `mods`, `zip`, `project` and converter
remain unchanged. Running it compiled the real Rust core and original example and
produced 27/27 projects with all original assertions passing. It exposes full original
converter projection, fixture JARs and each target request. Actual Blood native entry
point independently produced:

* 9/9 fixtures, **72 ordered members, 1,974,105 exact payload bytes**, Deflate method
  match, exact original Java source SHA-256. Raw outer ZIP bytes differ.
* 3/3 builds, 27/27 request metadata exact; 24/24 no-source requests fully exact.
* Native `--verify-projects` on all 27 actual Rust output trees passed original
  required hooks/classes and hook counts (converted 7/7/6, everything 607/639/569).
* 6/6 VM and 6/6 native unit tests passed, `blood check` and release build passed,
  lint advice only. Existing-output refusal confirmed exit1, no replacement.

**Remaining compatibility dependency:** The actual current native converter
receipt differs substantially on the original converted Java example:
69/72 original statements versus 1/15 native, 7 versus 6 hook groups, missing key
registration, class/variables and Sunrise-specific conversions. Do not claim the
entire example project matrix is native-exact before those gaps are closed. The
upstream-compatible pure generator is integrated and verified separately. `proof/differential.py` supports a
separate generator-isolation matrix using the actual Rust converted projection; it
reports that separately from fully native converter inputs and only asserts a selected
matrix's equality when requested. No original Rust fallback is hidden in production.

## Reproduce

Append this package to the root workspace members; its local path dependencies are
existing `checker`, `converter` and shared `hopper.projectgen` plus pinned first-party `zip`. Build the actual
entry point:

```sh
blood --frozen check
blood test hopper.starters --engine vm
blood test hopper.starters --engine native
blood lint hopper.starters
blood --frozen build hopper.starters.main --release -o "$WORK/hopper-starters"
python3 starters/proof/make_oracle.py --upstream "$UPSTREAM" --out "$WORK/oracle"
(cd "$WORK/oracle" && cargo run -p hopper-core --features convert --example starters_fixture_oracle -- "$WORK/rust" "$WORK/oracle/library")
"$WORK/hopper-starters" --fixtures "$WORK/blood" "$UPSTREAM/library" "$UPSTREAM/core/data"
"$WORK/hopper-starters" --verify-projects "$WORK/rust/projects" "$UPSTREAM/library" "$UPSTREAM/core/data"
python3 starters/proof/differential.py --rust "$WORK/rust" --blood "$WORK/blood" --out "$WORK/results.json"
```

The receipts record historical input/output hashes and original fixture counts.
No proprietary game source, SDK, downloaded mod or binary artifact is included.

## Full same-process native composition

The shared **pure** `hopper.projectgen` package contains the original-compatible
incomplete source-project renderer, avoiding the standalone generator CLI's C parser
service dependency. This starter workflow invokes it in the same Blood process. No
child executable, OS process, shell, Rust Hopper, network, or SDK build is involved.
The generated projects are original Hopper starter sources, not certified playable
mods. Each generated member must be a bounded safe relative path with no case-folded
collision. Existing output destinations are refused; all original assertions are
checked before creating the directory in strict mode.

Three explicit modes distinguish compatibility and diagnostic provenance:

* `--projects OUT LIBRARY DATA`: actual Blood converter and pure renderer. The exact
  original example assertions must all pass before any final directory is created.
* `--matrix OUT LIBRARY DATA`: retains all generated **incomplete** raw source trees
  for differential QA even if original assertions fail; `MATRIX-REPORT.json` includes
  each generation and assertion outcome. No SDK compilation, installation or gameplay.
* `--oracle-projects OUT LIBRARY DATA ORIGINAL_CONVERTED_JSON`: generator isolation
  only, using the explicitly supplied original typed converter projection for this
  authored synthetic fixture. This is not native converter equivalence or a fallback.

```sh
"$WORK/hopper-starters" --oracle-projects "$WORK/oracle-projects" "$UPSTREAM/library" "$UPSTREAM/core/data" "$WORK/rust/fixtures/converted.converted.json"
python3 starters/proof/tree_differential.py --rust "$WORK/rust/projects" --blood "$WORK/oracle-projects" --manifest "$WORK/rust/manifest.json" --out "$WORK/oracle-tree-results.json" --mode original-projection --require-exact
"$WORK/hopper-starters" --matrix "$WORK/native-matrix" "$UPSTREAM/library" "$UPSTREAM/core/data"
python3 starters/proof/tree_differential.py --rust "$WORK/rust/projects" --blood "$WORK/native-matrix" --manifest "$WORK/rust/manifest.json" --out "$WORK/native-tree-results.json" --mode native-converter
```

### Historical explicit native-child proof

Before extracting the pure renderer, an independent Blood driver invoked the locally
built native generator-v2 via direct child args, caller-pinned SHA-256
`f553cc7a58debe2908f6e158bce8d3cd64a0c0309267ff9dac238d9ad3ed3ec1`, rechecked before each
invocation, private staging, bounded safe ZIP extraction and the same original project
assertions. This temporary FFI boundary workaround is superseded by same-process
composition; receipts remain as separate historical evidence. It generated 27/27
explicit original-projection projects, 228/228 exact members and 27/27 assertions;
the actual then-current Blood converter generated 27/27, but 24/27 exact trees and
24/27 assertions, with all three converted cases lacking classes. Its strict route
refused with `converted: no classes` and no final output. Four mismatched/relative/
self/missing child-path/hash preflight cases also refused without output. No Rust
Hopper child or fallback was used. These receipts do not claim native conversion
parity or game behavior.

### Same-process actual result

The final native binary, linked directly to the shared pure `projectgen` package,
passed Blood check, release build and six unit tests in both VM/native engines;
Blood lint reports advice only. The same original exact input differential was
rerun. Actual generator isolation produced **27/27 exact source trees, 228/228 exact
member files, 27/27 required assertions**. The genuine then-current native converter
mode generated **27/27 source trees**, but only **24/27 exact trees and 24/27 original
assertions**. There are six missing class files (222/228 member files) and changed
`README.md`/`src/lib.rs` in each of the three converted project trees; differences and
per-file SHA-256 are retained in `proof/native-pure-tree-diff.json`. Strict native
`--projects` exits 1 with `converted: no classes`, leaving the final output absent.
Existing fixture/matrix outputs and an incompatible explicit projection also refuse
without replacement/publication. There is no implicit projection, child process or
Rust fallback in this final same-process path. These results apply to the converter
snapshot actually exercised, not future changes or runtime gameplay.
