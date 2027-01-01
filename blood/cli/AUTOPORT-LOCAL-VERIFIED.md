# Trusted-local source to official stock package

No analysis ZIP needs to be prepared manually:

```sh
HOPPER_BLOOD_GENERATOR_BIN=/absolute/path/to/hopper-generator \
  hopper autoport-local-verified horizon library original.jar TRUSTED_ORIGINAL_SHA512 \
  source.zip TRUSTED_SOURCE_SHA512 capture.json TRUSTED_CAPTURE_SHA512 output/my-mod \
  --stock-tool /absolute/path/to/cargo-horizon-mod TRUSTED_TOOL_SHA256
```

For Sunrise use target `sunrise` and the corresponding official `cargo-sunrise-mod` executable. The alias `autoport-local` has the same explicit argument contract. The required library is the local Hopper mapping catalog; no remote mapping is fetched. Configure the actual pinned stock SDK/toolchain/cache environment as for the existing official build command.

The capture is an explicitly trusted local JSON record with schema 1, canonical Modrinth project URL, raw captured Modrinth project JSON and exact version JSON, and source metadata containing canonical GitHub repository URL, exact branch/tag identity and MIT source license. The captured project and version IDs, selected file's published SHA-512/size, exact Minecraft game, Fabric loader, project/source license and source archive identity are checked. See the standalone native network export documentation for its complete schema and constraints.

The independent original-JAR, source-ZIP and capture SHA-512 digests and trusted official tool SHA-256 are required. Hash verification alone does not establish whether a capture is truthful or originally obtained from a remote registry; the caller explicitly supplies and trusts it. This route does not fetch or refresh the Modrinth/GitHub project, version or source. It invokes the native trusted-local exporter directly in-process, with filesystem capability only, derives the exact pinned game/build date, validates local provenance and source selection, then reuses the complete-only verified native producer and official stock checks.

The temporary analysis and source candidate remain in owned private staging and are removed after success/refusal. The candidate must include the explicit offline origin and exact capture digest in its original NOTICE-Port.txt before stock compilation. The official final source package must retain this notice byte-for-byte; an older producer that omits the local capture notice is refused. Only the final official source package is atomically published; it contains stock-generated uses.json (and Horizon Cargo.lock), not a compiled binary. Explicit stock-tool SDK compilation/cache/network is distinct from metadata lookup and was requested by this command.

Unsupported/incomplete Java, conflicting captured metadata/license, wrong digests or target, missing source/candidate, stock-check failure or existing output leave no final artifact. No hidden Rust converter fallback is attempted. This is still the exact certified supported source profiles (guard, key/key-multi, cross-file static tick) only. End users' official Rust launcher compiles source; no gameplay or registry-signature claim is made.

For debugging, the native network backend's separate trusted-local analysis export, the source-candidate command and the stock build command are still available.

Actual trusted-local Sunrise end-to-end proof: all four supported fixture profiles (guard, key, key-multi and cross-file tick) passed this single command with the finalized local-provenance native generator and actual official pinned stock tool. The official source-only outputs (6,790 / 7,818 / 7,845 / 7,010 bytes) retain every independently generated local candidate member byte-for-byte, including the exact caller capture SHA-512/offline provenance notice; stock added only uses.json. Independent official fit checks succeeded and each output directory held only the final artifact. Eleven refusal cases also passed: wrong three hashes, independently rehashed inconsistent IDs/repository/license/publication size/unsafe ref, missing generator output, real older producer missing the local notice, and stock failure. See [autoport-local-verified-sunrise-results.json](proof/autoport-local-verified-sunrise-results.json). These are controlled local captures; no live registry identity or arbitrary source completion is inferred.

Actual trusted-local Horizon end-to-end proof: all four profiles passed with
the authentic pinned Horizon stock tool, exact capture notice, original
source/member bytes retained, only Cargo.lock and uses.json added, official
fit exit 0, final-only publication and no overwrite. See [Horizon
proof](proof/autoport-local-verified-horizon-results.json) and [all eight
offline source packages](../artifacts/autoport/local-stock-verified/README.md).
Four additional authentic JDK25 HUD cases (crosshair/hotbar on both games)
admitted valid local source captures but explicitly refused complete porting
with no output: [refusal proof](proof/autoport-local-real-refusals-results.json).
