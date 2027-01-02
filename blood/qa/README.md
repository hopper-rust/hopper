# Independent integration QA: Hopper / Blood 0.0.29

## What was verified

39 reproducible synthetic JARs (generated using the Python standard library; no Java code is executed). **Two actually built native executables** were compared against the same TOML library from the original Hopper:

- Rust: the minimal offline oracle `hopper-qa-oracle`, which calls **the unmodified** `hopper_core::check_for` and serializes the original `Report` through `serde_json`. Rust 1.101.0, Cargo offline, and the original `Cargo.lock` were used. This oracle does not call Modrinth, depend on the network, or rewrite the Hopper source.
- Blood: `blood --frozen build hopper.foundation_apps.checker.main --release -o bin/hopper-checker` (v0.0.29, Clang/LLD 19, Linux x86-64). First the initial build `hopper-checker-integrated`, then `hopper-checker-final-qa` after the fixes. The Blood local-file invocation is `LIBRARY --jar MOD.jar SPDX [--private]`.

The comparison normalizes **only the differences in the JSON schemas**, without modifying their contents: mappings are located in Rust's `scan`, whereas Blood puts them in `classification`; empty optional Rust fields are sometimes absent. The comparison covers license.id/verdict/reason/private, verdict, summary, private, loader/id/name/version/environment, classes, mixins, obfuscation, only_files, bundled/bundled_read, other_files, requires, other/optional_code, all mapped/unknown/unknown_mixins/compat_mixins, and the Sunrise result. Fields introduced only in Blood, such as `basis`, `port_verified`, and `declared_licenses`, were verified separately where relevant.

Apart from those 39 cases, the classfile package has **41/41** passing tests on the VM and **41/41** natively, including 22 comparisons with the Rust class parser, and zero `blood lint` warnings.

## Results

| Metric | Initial integration | Final integration |
|---|---:|---:|
| Cases | 39 | 39 |
| Matching exit code | 37 | **39** |
| Exact matches of normalized reports or diagnostic results | 31 | 31 |
| Matching successful reports on common fields | 27 | 27 |
| Both implementations reject the file, but their error text differs | 6 | 6 |
| Rust accepts the JAR, Blood returns an error | 2 | **0** |
| Local JAR license conflict: Blood blocks analysis, Rust core allows it | 0 | **2** |

After fixing the large manifest and zero-padded JAR tail, two additional valid files matched Rust. The number of exact matches remained 31 because final Blood also intentionally began applying **an additional local-file license gate**, which exists in the original Rust CLI but not in the Rust core function being compared. No case showed an unexpected decision difference after the fixes.

### Final comparison case matrix

**Exact normalized report matches (27):**

- Data-only: recipe, translation, unfamiliar directory, loot modifiers with differing Horizon/Sunrise behavior, unknown required dependency, empty version/invalid ID.
- Fabric: empty mod, known API, unknown member, external code, optional integration, malformed class, obfuscation, game mixin, third-party mod mixin, old version declaration.
- NeoForge: data-only mod, client annotation.
- Metadata at the exact 64 KiB boundary, large Manifest (>64 KiB), zero-padded ZIP.
- Jar-in-jar: part of the same mod and an unreadable nested entry.
- Closed/unknown license, custom private license.

**Matching rejection and error text (4):** old JVM intermediary names, missing metadata, legacy Forge, and ZIP comment over 4096 bytes.

**Matching rejection, different error text (6):** malformed Fabric JSON and NeoForge TOML (parser diagnostic format); exceeding TOML depth or individual-file limits (Rust includes the file name); broken ZIP and metadata CRC (Blood gives a generic message, Rust a precise ZIP diagnostic). These are remaining diagnostic differences, not authorization of unsafe or incomplete reports.

**Additional local license restrictions (2):** user-declared MIT with All rights reserved in `fabric.mod.json`, and user-declared MIT with All rights reserved in a LICENSE file. Native Blood v3 returned `cant_port`, `basis=embedded_license_conflict`, `scan=null`, and `port_verified=false` in both cases. Rust core `check_for` does not check these conflicts; the original CLI does so separately in `core/src/port.rs::check_file` using `license::conflict` and `closed_license_file`. Therefore, these two results are semantically consistent with the Rust CLI. The original CLI was not exercised over the network.

Blood v3 also returned `cant_port` and `basis=license_gate` for an explicitly closed license and a **nonexistent path**, without reading the JAR. Matching MIT produced a theoretical assessment, but always with `port_verified=false`. A private custom license with an open license stated inside the JAR remains private partial, which matches Rust's exception for private ports as long as the file contains no prohibitive terms.

## Reproducibility

- `fixtures.py` creates 39 synthetic archives and a manifest; no real mods are downloaded.
- `compare.py` runs the two supplied binaries and records stdout, exit codes, diagnostics, and detailed differences.
- `rust/src/main.rs`/`rust/Cargo.toml`/`rust/Cargo.lock` contain the Rust oracle. The dependency path in the manifest now points to the original `core/` at the fork root.
- `qa-results.json` contains the initial comparison results.
- `qa-results-final.json` contains the final results, including all output.
- `local-license-v3.json` contains the separate license-gate verification. The generated binary fixtures in `fixtures/` need not be committed: the script reproduces them deterministically using the local deflate version.

```sh
# From this fork's blood/qa/ directory:
python3 fixtures.py
cargo build --offline --manifest-path rust/Cargo.toml
python3 compare.py \
  --rust rust/target/debug/hopper-qa-oracle \
  --blood /path/to/native/hopper-checker \
  --library ../../library \
  --out qa-results-final.json
```

The recorded JSON results are historical test evidence. Their original captured output is preserved, including messages in the language used by the binaries at the time of verification.

## Evidence boundary

This is checker testing, not a test of running a generated Rust mod in Horizon/Sunrise. It does not establish full parity across all ZIP formats, the Modrinth network CLI, Web/Wasm, the server, native-mod generation, or builds through the launcher. The original tree contained no `.jar` or `.class` fixtures from real mods; our own synthetic data was tested without accessing unavailable or third-party protected files. The common JSON fields match the original fields, but the new checker's schema is not identical to that of the Rust CLI. Limits were not disabled on closed or unsupported inputs just to obtain matching results.

The ZIP fixes retain resource limits. A trailing zero region is scanned within the directory budget, and ambiguous EOCD records are rejected. A signed manifest is read only up to 64 KiB. DEFLATE uses a bounded prefix decoder that reports the compressed bytes actually consumed. Other metadata is decoded within the established caps and subject to CRC checks, rather than without limits.
