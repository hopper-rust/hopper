# Current Hopper local support improvements

Reference Rust revision: 1b56e8e4c828aed9278654a4b96b7e7e9021c1de.
This candidate prioritizes actual current native checker/generator operation,
not arbitrary Rust language parity or exact malformed metadata wording.
All listed declarations remain candidate-only pending the combined checkout
and full semantic regression. Previously verified metadata/library/build
catalogue corpus behavior is not relabeled as new.

* `source/legacy_slim.blood` adds the actual current upstream slim cache
  version/game directory layout, FNV trailer disk get/put and atomic writes.
  Existing authenticated full-file cache is unchanged; this is a distinct
  analysis-only cache. Explicit private directory, regular no-follow file,
  full local SHA-512 verification at store route, and license checks remain.
  Native get refreshes the actual open file descriptor's mtime with futimens;
  this capability is confined to a new independent cache-apps native entry.
  No network or package installability claim.
* `source/archive.blood` exposes shared-limit slim operation; debits actual
  retained compressed payload without inflating it; reads nested bundles via
  a real helper with sticky limits preserved, and retains empty placeholders.
* `checker/jar.blood` exposes shared-budget scanner, directly processes a
  bundled mod and records each exact selected outer index for generation.
  `checker/package_uppercase.blood` mirrors the actual Rust toolchain Unicode
  Uppercase property, fixing package labels for legitimate Unicode Java names
  whose scalar casing does not change. Generation never selects solely by
  a potentially duplicated nested basename.
* `checker/project_inputs.blood`, `checker/upstream_generation_bridge.blood`
  and `projectgen/upstream_project.blood` share the same generator budget for
  language and notices and use exact scanner-selected indices for fallback.
  A standalone notice-index query now includes actually selected bundle
  license files too. Metadata budget failures stay sticky instead of silently
  ignoring a corrupt/oversized second metadata file.
* `checker/checked.blood` has a reusable local actual report route, used
  after captured digest validation, preserving existing embedded-license gate.

No protected external JAR was downloaded; all end-to-end proof inputs are
synthetic or existing authorized local fixtures. Native full JAR/cache output
not used as a packaged playable mod. In-memory/streaming ZIP and malformed
parser wording differences remain; they do not establish current gameplay or
SDK correctness.

Verification: full frozen workspace check exit 0 (hybrid-support-check.log).
The isolated native legacy cache executable built successfully. A synthetic
MIT resource JAR was admitted, its actual SHA-512 verified, cache stored in
the upstream version/game directory, then cache re-opened without network.
The full parsed native checker report exactly equaled the actual offline
original Rust browser-report-oracle report (both Horizon and Sunrise).
A read changed the cache file's mtime from Unix epoch to current time;
a deliberately corrupted fixture cache record returned miss/exit 1.
See hybrid-support-cache-{build.log,store.json,check.json,rust-check.json,
mtime.log,corrupt.log}. This is local analysis proof, not SDK/gameplay proof.
