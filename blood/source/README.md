# Hopper source and resource planning in Blood

This package is a focused port of the pure and local-archive parts of Hopper's `core/src/original.rs`, `core/src/remote.rs` and the archive/source filtering portions of `core/src/mod_page.rs` and `core/src/modrinth.rs`. It deliberately does not implement HTTP fetching, Git transport, Modrinth project/version resolution, or Java-to-Rust conversion. The separate Modrinth package owns URI and Git ref planning; upstream Rust transport remains an explicit boundary.

## Modules

| Blood module | Ported upstream behavior |
|---|---|
| `hopper.source.original` | folder, for_others, can_name, original plan, manifest and README generation. Handles the namespace-root sounds.json exception, obsolete folder copies, vanilla namespace restrictions, the 2026-11-24 Horizon partial-resource feature, sorted deduplicated selections, SHA-512 validation and fully commented disabled resource tables. |
| `hopper.source.remote` | Remote new, signed SeekFrom behavior, request/cache/refill state, 1 MiB base and 4 MiB maximum sequential windows, tail clamping, sticky wrong-size/missing-range failure. The transport is a caller responsibility, not a stored closure. |
| `hopper.source.archive` | license_file, kept, own_code, bounded slim analysis archives, nested bundles, class names (not decompilation), source ZIP path filtering, loader-specific exclusions, UTF-8 and size bounds, license checks. |
| `hopper.source.main` | A read-only local JSON diagnostic CLI for resource plans, range probes, source file listings and JAR analysis summaries. |

## Boundaries and safety

- The resource plan is a recommendation for the **existing source archive**, not proof that the target game can load it. The caller establishes licensing, exact target build, dependency requirements and original archive hash. The SDK is not run by this package.
- A slim analysis ZIP is never a playable mod, nor is it intended for distribution. The public CLI emits its class names, retained paths and size only. It does not emit class bytes. The immutable ZIP index shares input bytes. Kept entries preserve compressed payload bytes; unrelated asset payloads are not copied, and discarded asset files leave empty folder markers. Owned compatible nested bundles retain code opaque for later analysis; other bundles retain metadata only, with broken/excluded entries left empty. License and private-port checks run before reading local archives; Java source retrieval is refused for private or stopped licenses.
- The original JAR contents and third-party license notices are not rewritten. No class method instructions are interpreted, no Java decompilation takes place, no external archives are executed, and no network requests are dispatched.
- Blood's first-party ZIP package accepts a bounded full in-memory archive. It is not a streaming ZIP reader accepting Rust's Read+Seek interface. The port can parse and slim a bounded already-downloaded JAR, but does not reproduce Rust's sparse network downloading of a large JAR. The pure remote state machine can be wired to an explicit Rust range transport later. Its `request` returns a half-open byte range or none on EOF/cache hit; `supply` verifies that request and exact response size; `read_cached` returns a short read or refuses a cache miss. Missing/short responses set the sticky failed state; stale/mismatched responses are rejected without silently replacing the cache. Integer overflow and negative seeks are checked, including i64.MIN and u64.MAX. No unaudited Blood TLS is used.
- `java_files` receives source ZIP bytes after an upstream source license/provenance check. It also verifies the declared license via the metadata package, rejects a private port, refuses explicitly all-rights-reserved repository-root LICENSE/LICENCE/COPYING files (UTF-8 or BOM-marked UTF-16), and bounds license inspection to 512 KiB per file and 2 MiB total. It requires a bounded archive smaller than both the requested cap and 200 MiB, and accepts only selected valid UTF-8 Java files up to 1 MiB each. Repository-root paths, test/tests folders, other-loader folders, traversal and symlinks are checked. It returns source text only to authorized caller code; the CLI reports file paths and byte counts rather than showing source text.
- Differences versus upstream Rust: Blood ZIP validates more structure up front (including UTF-8 names and duplicate entries); malformed/unsafe entry paths can be refused where Rust read them without extracting. Source archive filtering validates the complete directory, then reads selected Java entries in physical local-record order, matching the original stream even when the directory lists entries differently. It still needs the bounded archive as input; global limits are stricter than merely streaming the HTTP response cap. Slim ZIP headers need not be byte-identical to Rust-generated ZIP headers, even when retained compressed payloads match. Do not reuse a Rust slim-cache entry as if it were a validated Blood slim output; use a distinct cache key/format provenance. The pinned upstream SLIM_VERSION constant is 4, but this port does not manage that cache.
- For upstream callers, integration remains explicit; no hidden network download, no generated mod or game test.

## Build and test

From `blood/`, use Blood 0.0.29 and the shared workspace containing the source package and its sibling classfile and metadata packages. The source package depends on hopper.classfile, hopper_metadata and the vendored ZIP package; TOML is pinned by the workspace package.lock.

```sh
blood pkg fetch
blood check source --offline
blood test source/source_tests.blood --offline --engine vm
blood test source/source_tests.blood --offline --engine native
blood lint source
blood --frozen build hopper.foundation_apps.source.main -o ./hopper-source --offline
```

Earlier Linux x86-64 checkpoint, Blood 0.0.29, Clang 19: all 12 tests passed in both VM and native; lint reports zero findings; check and build succeeded. The fixtures cover the original Rust resource test cases, manifest formatting and disabled rows, obsolete names, range growth/EOF/seek overflow/short responses, nested JAR ownership, raw compressed bytes, license gates, source selection, symlinks and traversal.

### Actual CLI entry points

```sh
./hopper-source original horizon 2026-11-24 true demo 1.0 "$(printf '0a%.0s' {1..64})" \
    assets/demo/models/block/a.json data/demo/tags/item/a.json
./hopper-source analysis-list original.jar MIT false
./hopper-source source-list source.zip fabric MIT false
./hopper-source range-probe local-file.bin 1048574 20
```

`original` produces a JSON selection, other folders and exact proposed manifest/README text; this is not publication. `analysis-list` produces ZIP size, entry names and classes under the declared analysis rights. `source-list` filters a source ZIP; it lists path and byte length only. `range-probe` simulates a range transport on local bytes; it prints the received data as hexadecimal and the requested ranges.

### Reproducible Rust differential checks

From the Hopper root after building the Blood binary, run:

```sh
python3 blood/source/qa/compare.py --repo . --binary ./blood/hopper-source
```

Set --rustc to the installed Rust compiler if necessary. The script uses the unmodified upstream original.rs and remote.rs directly through Rust's path module attribute; its small harness supplies the Build/Target fields and the upstream TOML formatter needed by original.rs. It compares actual CLI JSON to the original Rust output for seven resource cases and five range cases, including exact manifest/readme strings and byte/range traces. It also generates a synthetic source ZIP and verifies that the license refusal happens before an attempted read of a nonexistent file. An optional --mit-jar accepts the verified public Classic Notch Apple Recipe 1.0.0 JAR for a real content-only archive smoke test.

Observed results: 12/12 differential cases PASS; source extraction and private/closed-license refusal PASS; analysis of actual MIT Classic Notch Apple Recipe archive PASS (no classes, expected recipe folder). The original Rust baseline tests for original and remote were also green in the existing Hopper baseline test run. None of these tests claims game compatibility or complete source/network parity.

The native legacy_slim checksum now ports the original FNV-1a little-endian
eight-byte corruption trailer exactly: 48 direct original Rust-vs-Blood
vectors passed, including empty, all-byte, large repeated and random inputs.
The pure pack/unpack/leaf helpers allow safe compatibility analysis of the
legacy format. A matching FNV trailer is **not original JAR authentication**;
native publication verification continues to use its separate full-file
SHA-512 cache and never trusts a legacy slim blob as an original JAR.
See qa/checksum-differential-results.json.

### Loader selection and archive license contradiction proof

Run the actual native source CLI against the original Rust loader predicate using
synthetic source archives and the Rust toolchain:

```sh
python3 blood/source/qa/loader_selection_differential.py --repo . \
  --binary ./blood/hopper-source --rustc rustc \
  --out blood/source/qa/loader-selection-differential-results.json
```

This compares both loaders across 42 folder names, including exact names,
case variants, Unicode and lookalikes, and checks exact selected paths/lengths.
The binary also refuses a contradictory UTF-16 root license even when the
caller supplied MIT. The separate license gate is intentionally stricter than
Rust's streaming Java reader; it neither establishes a missing license nor
claims that Blood implements the original streaming archive semantics.


### Original source order and slim payloads

A ZIP directory can list a project’s Java files in a different order than their
local records. Rust’s streaming reader returns local-record order. The Blood
intake used by source selection, offline ports and source-tools now validates an
immutable archive index, checks all paths and root licenses, and uses the physical
order for eligible files. Stored and Deflated entries follow the same path. No
unrelated compressed asset is cloned into a second owning archive. The local
and verified-download slim paths reuse the same index recursively, without
relaxing license, resource-budget or entry checks. This does not turn a cache
entry into a complete or authenticated mod, or make a whole-file download sparse.

From the repository root, after building the native source and cache commands
with the pinned compiler:

```sh
python3 blood/source/qa/source_order_differential.py --repo . \
  --binary /path/to/hopper-source --out /tmp/source-order.json
python3 blood/source/qa/slim_index_differential.py --repo . \
  --source-bin /path/to/hopper-source --cache-bin /path/to/legacy-slim-cache \
  --out /tmp/slim-index.json
```

The first harness compiles the unchanged original Rust `java_files` and loader
predicate with upstream limits and locked ZIP dependency. It compares the
**ordered** public source-list response, not just a sorted set. The second uses
original `hopper_core::mod_page::slim` and Blood's local analysis and verified
cache entry points; it compares recursive member inventories, methods and exact
retained compressed leaf payloads, not ZIP header bytes or game behavior.

Results: [64/64 ordered source responses](qa/source-order-differential-results.json)
match across both loaders, stored and deflated inputs, and reordered directories.
[All six slim cases](qa/slim-index-differential-results.json) matched across 56
recursive members, including four nested archives and 52 byte-exact compressed
leaf payloads. All 15 source tests passed natively on the frozen package set;
focused VM checks also covered physical order and the retained-byte budget.
