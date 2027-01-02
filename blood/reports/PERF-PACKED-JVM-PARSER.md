# Packed lazy JVM constant pool

Store each constant-pool slot as a packed 64-bit tag/offset/length or operand
record after the same complete structural validation. Decode UTF8 only when
consumed, with a checked printable ASCII branch and the original lossy
normalization for every other byte shape. Preserve all name charges (including
repeated lookups), malformed-tag and wide-slot behavior, owner/name error
precedence, annotation traversal, and complete-class staging. Move owned
reference fields rather than cloning them. No archive/source authentication,
CRC, class/ZIP/name/annotation/graph budget, mapping or license policy change.

Actual diagnostic of 68 independently SHA512-and-size-authenticated selected
archives, using the certified raw scanner and current typed mapping:
67 successful scans plus the existing common Kotlin loader error, 25,471
classes, 3,170,432 CP slots and 1,812,683 UTF8 slots (56,225,543 raw bytes).
99.46% of UTF8 slots were printable ASCII; 43.55% were never consumed.
CP reading and normalization accounted for 0.682s of the 1.950s instrumented
serial raw-scan total; parser total 0.850s and note_class 0.526s. This is a
phase diagnostic, not end-to-end survey timing. Runtime allocations during CP
were 2.956 million/approximately 499 MB cumulative allocation traffic,
**not** live memory. Diagnostics are not included in the optimized release.

## Verification

Pinned Blood check passed; 213 actual native tests (54 classfile, 108 checker
and network, 51 CLI), including all 256 singleton byte values, representative
multibyte, invalid and control sequences, name budget and final wide slot.
One initial CLI link test invocation refused missing materialized vendor
inputs; the existing pinned offline bundle was verified and materialized
and all CLI tests then passed. Independent static admission 24/24, Ready
5/5, durable 9/9 including isolated 1.5s timeout fixture, startup12/protocol6,
direct4/11. Full100 reports match preceding Blood including seven deliberate
embedded-license differences; derived93 all exact stock Rust and prior,
aggregate/metadata/cache all exact. Default checker dual TOML24/JSON24
both targets exact, custom edit and malformed-error behavior exact.

Fresh actual browser WASM build verified 60 start/bridge outcomes,
36 exact reports and existing explicit refusal differences (no new ones),
43 starter archives and 358 member bytes, four refusals, 14 retained cases,
both target scopes and stale/license/digest guards. This tests the actual
shared parser, not gameplay execution or live Java-mod compatibility.

## Real matched 93 survey

Six balanced actual groups plus warmup, same driver, verified archive/cache
policy and mapping, four jobs, exact all timed reports. Separate sampled
whole-tree PSS/RSS diagnostic, not instantaneous peak measurement.
Compare within this same window only.

| Metric | Stock Rust | Prior Blood (static + graph P0) | Packed parser Blood |
|---|---:|---:|---:|
| Median wall | 1.040s | 1.414s | 1.172s |
| p95 wall (six-sample pilot) | 1.184s | 1.926s | 1.404s |
| Median user CPU | 2.755s | 3.636s | 2.763s |
| Median system CPU | 0.511s | 0.934s | 0.860s |
| Median peak individual child RSS | 51,160 KiB | 51,164 KiB | 51,160 KiB |
| Sampled whole-tree PSS | 132,729 KiB | 132,689 KiB | 120,931 KiB |
| Sampled whole-tree RSS | 151,328 KiB | 169,516 KiB | 157,204 KiB |

The new release improves median wall by 17.14%, p95 by 27.12%, tree PSS
by 8.86% and aggregate RSS by 7.26% against the preceding Blood. Compared
with stock Rust, whole-tree PSS is 8.89% lower, aggregate RSS is 3.88%
higher, and median wall is still **12.65% slower**. The exact source archive
verification work differs (Blood full raw selected 188.5 MB versus Rust's
approximately 48.9 MB slim cache); no universal language speed claim or
upstream replacement performance gate met.
