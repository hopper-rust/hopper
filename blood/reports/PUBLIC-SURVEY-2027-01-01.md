# Actual 100-listing public Hopper survey (2027-01-01)

Official source baseline 85a4651c, same updated 6,343-entry mapping library on both engines. Stock Rust source unchanged from 1b56e8e4. Blood release from the verified Horizon-only durable worker, explicit immutable Linux opt-in. Four jobs, original survey query for 100 most-downloaded real client-scope mods across seven Minecraft 26.x releases. Exactly frozen public metadata/versions/selected full archive SHA-512 and size; no mods installed or run. The historical 17,404-listing survey is a separate prior snapshot, not this pilot.

Capture completed with 100 project listings, 3,811 staged version records, 75 selected full verified files (192,075,741 bytes), 25 original metadata license stops. No capture failures or omitted files. Common provisioning measured 9 logical metadata calls, 5,117,613 decoded bytes / 30.976s aggregate call time, 289.212s aggregate download time. These are capture costs, not a Rust-vs-Blood production download benchmark. The Rust native cache contains slim archive/FNV representations while Blood caches verified full archive bytes; full100 cache sizes 50,979,691 / 192,075,741 bytes.

## Complete 100-listing actual result (untimed parity/memory diagnostic)

Both actual full survey-driver runs produced all 100 reports. 93/100 complete per-mod raw reports exactly match. Seven intentional embedded-license policy divergences, not conversion or scanner mismatches among the admitted results:

| Verdict | Rust | Blood |
|---|---:|---:|
| easy | 19 | 18 |
| partial | 23 | 19 |
| hard | 32 | 30 |
| can't | 25 | 25 |
| error/refusal | 1 | 8 |
| Total | 100 | 100 |

Veinminer Client (declared/embedded AGPL3 vs LGPL3-only), Zoomify and Debugify (LGPL3-or-later vs LGPL3-only), OptiGUI (MIT vs LGPL3-or-later), Forge Config API Port, Puzzles Lib and Visual Workbench (embedded all-rights-reserved asset license). Blood conservatively refused these rather than claiming license equivalence. Kotlin for Forge returned the same invalid non-Fabric/non-NeoForge metadata error in both. No license rule was weakened. This is static compatibility analysis, not a record of working ports.

Complete 100-listing parity gate fails by design; no 100-listing performance ratio claimed. Separate diagnostic sampled aggregate PSS Rust 131,418 KiB / Blood 311,783 KiB and aggregate RSS 150,268 / 339,060 KiB; extra supervisor processes and raw archive bytes matter. Shared-memory double counting in aggregate RSS does not apply to proportional PSS, but sampler peaks may miss short-lived processes.

## Explicit derived 93-listing exact matched cohort

The derived frozen cohort omits **only** the above seven intentional differences (not a fresh top93 selection). 25 metadata license stops + 68 selected JARs, including one identical Kotlin error; same metadata, same pinned library, actual full survey driver, no public network in timed runs. Actual complete per-mod report bytes, aggregate JSON/Markdown, logical metadata request multiset and verified cache bytes exact on every sample; all expected successful cache-use markers verified, one identical error did not refresh Blood cache. Inherited kernel socket denial verified; ptrace unavailable, so no external claim about zero attempted syscalls. Warm caches exclude capture/download/provisioning.

Five alternating paired measured runs + one warmup, same host and four jobs, release binaries. No public archive or private local paths are distributed.

| Metric | Rust | Blood |
|---|---:|---:|
| Median whole survey wall | 1.105s | 2.093s |
| p95 wall | 1.406s | 2.533s |
| Listings/sec (including 25 metadata stops) | 84.15 | 44.44 |
| Median user CPU | 2.899s | 4.800s |
| Median system CPU | 0.518s | 2.019s |
| Peak individual child RSS p50 | 49.84 MiB | 180.91 MiB |
| Warm cache bytes | 48,931,188 | 188,528,081 |

Separate sampled aggregate PSS Rust 129,406 KiB / Blood 325,232 KiB; aggregate RSS 148,324 / 357,004 KiB. Do not conflate with individual wait4 RSS.

**Result:** Blood is ~1.89x slower than Rust on this real matched cohort, with higher RAM. The earlier small synthetic direct Ready cohorts passed 2.88x and lower peak child RAM; these numbers do not generalize. Blood currently fully authenticates raw JARs and its ZIP representation duplicates all compressed payloads, including unused large asset files. The real survey exposes this important bottleneck. Investigate bounded authenticated file-backed access without weakening full-file identity, embedded-license safeguards, parser validation or output parity. No blanket language speed claim.

Artifact identity SHA256:
- capture_sha256: 20d35ecc70d1bf052d9cf15e461cd62f862e21e0697c9230a3f30839ddffb522
- cache_preparation_sha256: 9f138cc6c848ae0664d128189a52dc1d60f700f1d8fe5c42a632c755e93553bb
- rust_sha256: 0f90cf3a1bdfa8d6e897f5f467e3edf5845aac7dfaf0dcecc8457c042258f1ab
- blood_sha256: ee1457a052d951d3b526aed4aeed200133c0033e6967cc10be7201565bea9fee
- blood_immutable_fingerprint: 943dc3aedcc4a3a9c77c98a8ea8c304ce7ee3ce92e6394dbe7a89e3cfe6124b0

Raw local benchmark receipt SHA256: ec59b4960018c29e6cafb119733dc2af642ea33d446ce11901f62a4f74f20d32
