# Hopper Checker in Blood 0.0.29

See [generator metadata and notice audit](PROJECT-INPUTS.md) for the bounded, non-writing local project input inspector.

## Build and run

The package `hopper.checker` is part of the shared workspace with `hopper.classfile` and `hopper_metadata`. The workspace pins toolchain 0.0.29, the first-party `toml` dependency and the vendored ZIP package. Run the following from the shared workspace root:

```sh
blood check
blood test checker --engine native
blood lint checker
mkdir -p bin
blood --frozen build hopper.foundation_apps.checker.main --release -o bin/hopper-checker
```

Independent command examples from the repository root (`./library` is the original TOML mapping directory):

```sh
./blood/bin/hopper-checker ./library com.mojang.renderpearl.api.device.GpuDevice getDeviceInfo sunrise
./blood/bin/hopper-checker ./library --known-classes
./blood/bin/hopper-checker ./library --classify extracted-input.json
./blood/bin/hopper-checker ./library --jar example.jar MIT
./blood/bin/hopper-checker ./library --jar example.jar LicenseRef-Custom --private
```

A JSON list in the format of the original `/api/library/full` endpoint can be passed instead of a TOML directory.
The `--classify` option accepts JSON containing the `refs`, `own_classes`, and `mixin_targets` lists and the analysis flags (see `Input` in classify.blood); omitted fields use defaults.

**This is a static assessment, not generation of a complete mod.** The verdict reproduces upstream Hopper's rules, and its original English text is preserved for differential testing. In the JSON, `basis` identifies the theoretical assessment, `port_verified: false` explicitly indicates that a build or in-game test was not performed, and `note` explains the limitation. The deprecated `note_ru` alias is retained for compatibility and now contains the same English text as `note`; consumers should migrate to `note`. Even a `fully_portable` verdict does not prove that the new Blood generator has materialized the resources or that the .hmod works. The analysis does not execute Java code.

## Implemented

- Recursive TOML loading (the first-party Blood TOML library) and JSON loading; mapping identifiers, aliases, class index, precedence for exact members, mixin rules, and nested JVM classes.
- Horizon/Sunrise mapping, including status and `hook`, `host`, `api`, and `rust` overrides; direct/partial/missing counts and easy/partial/needs_a_person thresholds; resources, minor mappings, unknown classes, compatibility mixins, optional code, and dependencies.
- Bounded ZIP/JVM reading using the parser in `hopper.classfile`; Fabric/NeoForge metadata and reachability links from `hopper_metadata`; selection of bundled JAR parts and nested IDs up to depth 8; old intermediary names and obfuscation indicators.
- License validation before reading the local file; restricted and unknown licenses without private permission stop analysis. After reading the JAR, the supplied license is compared with SPDX information in the metadata, and root LICENSE/LICENCE/COPYING files (UTF-8/UTF-16) are checked, including those in bundled parts that were read. A conflict returns `cant_port`, `scan: null`, `classification: null`, and `basis: embedded_license_conflict`.

## Parity limitations

- The local CLI does not contact Modrinth, verify the JAR hash, ownership, or published license, or replace the user's own license confirmation. A public port still requires separately verifying the conditions checked by the original network-enabled CLI.
- The new command's `--jar` JSON contract differs from the original website/CLI: classification and Sunrise data are nested inside `classification`. This output must not silently replace the original API.
- At the initial synthetic test stage, the Blood ZIP adapter was stricter than Rust: it rejected padding following EOCD and oversized MANIFEST.MF files (64 KiB). The differential test results below describe that initial adapter; the malformed-archive error text can still differ.
- The mapping file loader is sequential; Rust uses up to eight reader threads. The code makes no promise of performance parity. The input JAR limit is 256 MiB; additional ZIP/JVM limits are defined in the classfile package. This early release of Blood is not presented as a production-ready, cross-platform port.

## Verification

- `blood --all-errors check` in a separate integration workspace.
- 17/17 targeted checker tests in the ordinary run and 17/17 with `--engine native`; lint succeeded with one for-else expression advisory.
- The native executable loads the original Hopper TOML mappings from the selected library directory. The baseline proof used 5,680 entries; the 22eef516 upstream data sync was independently verified with 6,343 entries. For `com.mojang.renderpearl.api.device.GpuDevice#getDeviceInfo`, Sunrise returns partial and `host.render_capabilities`.
- Native analysis of the real `craftable-items-1.9.0.jar` (MIT) reported 0 classes, only_files=true, and fully_portable (theoretical; port_verified=false).
- An independent agent compared 39 synthetic JARs with the Rust core oracle before the local license post-check: 31 matching normalized reports or errors, and 37/39 matching exit statuses. Ordinary valid JARs matched on common fields, summary, and Sunrise. The two initial exit-status differences were oversized MANIFEST.MF and trailing ZIP padding; six further failures differed in wording.
- The final CLI was separately verified against JARs with supplied MIT and ARR in metadata or a LICENSE file: both returned cant_port and scan=null. Explicit All-Rights-Reserved for a nonexistent path does not open the file. A private license remains a separate branch.

## Opt-in Rust-format reports

From the repository root, use the standalone checker built above, not the network-enabled Rust CLI:

```sh
./blood/bin/hopper-checker ./library --jar-report mod.jar MIT
./blood/bin/hopper-checker ./library --jar-report mod.jar MIT --target sunrise
./blood/bin/hopper-checker ./library --jar-report mod.jar MIT --without-original
```

The protocol is the upstream Rust `Report` JSON (including which empty fields are omitted). Without `--target` both games are reported; choosing either game drops the nested Sunrise report. `--without-original` is for a caller who knows the original JAR cannot be referenced: a “fully portable” resources verdict then becomes partial, while unrelated verdicts remain unchanged. `--private` is still a separate license decision. The reporting command neither resolves a Modrinth file hash nor downloads a copy. A report is a theoretical assessment, not proof of a finished mod or a game run; use the existing `--jar` format to retain the explicit provenance fields. Stronger checks on embedded local licenses are applied even in Rust-format mode. Bundles now report actual candidate components by name (`bundled_maybe`), and an unread bundle is not fabricated as a dependency.

The [complete-object oracle](proof/report_diff.py) invokes the upstream Rust core unchanged. The opt-in oracle supports `--target` using upstream `Report::for_game`. The checked-in [result](proof/report-differential.json) covers 45 deterministic JARs, both games and each single-game view, plus 12 private-file cases: 135 exact JSON values or diagnostic strings, 6 equal refusals whose diagnostic wording differs, and 6 intentionally stricter local-license decisions (2 JARs × 3 views). The differential run uses a real upstream mapping in a small library for speed; `--library ./library` selects the entire corpus. No normalized-field comparison is counted as exact here.

```sh
cargo build --locked --offline --manifest-path blood/qa/rust/Cargo.toml
python3 blood/checker/proof/report_diff.py --blood blood/bin/hopper-checker --rust blood/qa/rust/target/debug/hopper-qa-oracle
```

## Native full build catalog

```sh
# queries.json is an array, for example:
# [{"op":"newest-for","target":"horizon","games":["26.3"]},{"op":"oldest-with","target":"horizon","symbols":["map_color"]},{"op":"parts","target":"sunrise"}]
./blood/bin/hopper-checker core/data --build-policy queries.json
```

Reads the original `core/data` files, including historical `was` signatures, complete `lacks`, mixin revisions, part ownership and client-only hook lists. Supported operations: `all`, `newest`, `newest-for`, `oldest-with`, `hooks`, `parts`, `client-hook`, `words`, `find`, `label`, `short`, `fits`, `has` and `was`. A missing commit returns JSON null. Unknown or malformed operations fail rather than guessing. Unlike Rust's internal loader for compiled-in constants, invalid or empty external catalog files are an explicit error.

The [build differential](proof/catalog_diff.py) executes unmodified `hopper_core::builds` and compares complete responses. [10,811 queries passed](proof/catalog-differential.json), covering 16 Horizon builds/1,011 hooks and one Sunrise build/777 hooks. It exercises each missing API, historical signature, exact catalog row, full map of part hooks, and both client-hook predicates. This is catalog parity, not in-game verification.

## Offline project + file + report

```sh
./blood/bin/hopper-checker ./library --checked ./mod.jar ./capture.json
```

The capture must have `slug`, a Modrinth v2 project object in `project`, a v2 version array under `versions`, and optionally a Minecraft version string in `game`. For example, get the JSON externally through the trusted Rust transport; the native command itself sends no requests. A project license that disallows scanning returns the upstream stopped `Checked` object (no version, file or scan) **before opening the JAR or the library**. Where the license specifically permits a private port, the explicit `--private` flag has the same meaning as in the local checker.

The chosen file must have a SHA-512 matching the exact bytes supplied, an acceptable CDN URL, and a matching size if one was declared. This validates consistency with the supplied capture; it does not authenticate a user-supplied capture as originating at Modrinth. The native memory-bounded checker then builds the upstream envelope, including omitted-empty `games`, project metadata, version/file and the full report. The local embedded-license checks deliberately remain stricter than `mod_page::report`.

[31 full envelopes](proof/checked-differential.json) matched direct upstream calls to `read_project`, `stopped`, `plan` and `report`; seven independent invalid-input or integrity conditions were refused. [The fixture generator](proof/checked_diff.py) requires no network. Reproduce both checks after building the native checker:

```sh
cargo build --locked --offline --manifest-path blood/qa/rust/Cargo.toml --bins
python3 blood/checker/proof/catalog_diff.py --rust blood/qa/rust/target/debug/catalog-oracle --blood blood/bin/hopper-checker
python3 blood/checker/proof/checked_diff.py --rust blood/qa/rust/target/debug/checked-oracle --blood blood/bin/hopper-checker
```

## Metadata, license and loader records

```sh
# Only the ZIP directory is inspected; a loader name is not permission to port or a game check.
./blood/bin/hopper-checker --loader-of ./mod.jar MIT
# Array of metadata objects to inspect, no JAR download or class parsing:
# [{"op":"licenses","fabric":"{\"license\":\"MIT\"}"},{"op":"conflict","text":"MIT","typed":"Apache-2.0"}]
./blood/bin/hopper-checker --metadata-policy inputs.json
```

Metadata operations are `read`, `licenses`, `check`, `conflict` and `closed-text`. For `read` or `licenses`, supply the literal optional `fabric` JSON, `neoforge` / `forge` TOML, and `manifest` texts. Those strings are data, not filesystem paths. `--loader-of` looks only for root loader metadata by pathname, Fabric first; malformed/unsupported archives or no supported loader produce `null`. It does not unpack class bodies, prove a declared license, or authorize conversion. A stopped supplied license refuses before opening the named JAR.

[8,580 direct Rust policy cases](proof/metadata-differential.json): 8,577 exact outputs including 7,921 license conflict pairs; three malformed documents rejected by both parsers with different error text. Eleven bounded JAR fixtures matched `meta::loader_of`. The tests exposed and fixed five mismatches in how the Blood TOML adapter represented an author's non-textual license. [Reproduce the comparison](proof/metadata_diff.py) after building the `metadata-oracle` binary in the QA Cargo package; it uses the original core as a path dependency. The license decisions are upstream Hopper's heuristics, not legal advice.

## Native batch scanner: fast Rust/Blood testing without recompiling a mod

```sh
# Example manifest: [{"file":"demo.jar","spdx":"MIT","target":"sunrise"},{"file":"other.jar","spdx":"MIT"}]
./blood/bin/hopper-checker ./library --jar-batch ./test-jars ./cases.json
```

Each result is `{"file":...,"report":...,"error":...}`. Rows stay in order, including repeated filenames. Omit `target` to get both games; `private` defaults to false. Each case names one nonhidden regular `.jar` directly inside the operator-selected directory; invalid manifest paths, unknown targets and symlinks to files are never followed. The manifest is capped at 4 MiB or 4,096 cases, and an input JAR is capped at 256 MiB. An ordinary per-file refusal does not stop the remaining rows. Shared mappings are loaded once, or not at all if every supplied license stops analysis. No class runs, no network request is made, and nothing is installed into Horizon.

- [Original Rust fixture replay](proof/upstream-scanner-differential.json): 38 original Rust tests passed while generating inputs; 34 emitted 209 distinct JAR/mapping pairs across two real mapping sets. The unmodified `check_for` oracle and native batch checker produced 207 identical complete reports and two identical diagnostic strings. Includes only-optional code, service and plugin starts, nested parts and IDs, loader-specific metadata, Forge sides, old class names, and real library references.
- [Archive edges](proof/scanner-edge-differential.json): 23 exact reports/refusals, plus two expected stricter local-license gates for unreadable alternate metadata in mod-owned parts. The scanner distinguishes a corrupt root class from a corrupt class in a selected bundled part, reads only selected inner metadata, and reproduces upstream error order for old class names and invalid metadata.
- [Batch comparison](proof/batch-differential.json): 54 exact mixed-target and mixed-license rows; ten separate guards. Eight prebuilt Blood scans with a real 4,929,904-byte mapping set took a median 0.404 s in eight standalone invocations vs 0.054 s in one batch (three timings per mode, warm files, one Linux environment). This measures repeated scanner startup and mapping loads, **not Rust compilation, Blood compilation, .hmod packaging, or game startup**; no general speed multiplier is claimed.

Reproduce after building the package's independent Rust oracle and native checker:
```sh
cargo build --locked --offline --manifest-path blood/qa/rust/Cargo.toml --bins
python3 blood/checker/proof/upstream_scans.py --blood blood/bin/hopper-checker --rust blood/qa/rust/target/debug/scanner-oracle
python3 blood/checker/proof/edge_scans.py --blood blood/bin/hopper-checker --rust blood/qa/rust/target/debug/scanner-oracle
python3 blood/checker/proof/batch_diff.py --blood blood/bin/hopper-checker --rust blood/qa/rust/target/debug/scanner-oracle
```

See [generation policies and English AGENTS.md rendering](GENERATION-POLICY.md) for the native dry-run documentation, SDK-signature and missing-API query interface.
