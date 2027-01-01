# Owned typed cache-only worker reports

Scope: explicit immutable Linux durable worker only. Build the exact typed Horizon worker report from the existing verified cache and full dual-target classification, using the moved report rows instead of constructing redundant compatibility JSON and re-decoding it. Parent still validates every field and publishes exact staged UTF-8. Retain the original published immutable snapshot identity implementation; default/effectful worker remains unchanged. Full byte SHA-512, all cache and license checks, deadlines, parent-death and report guards preserved.

Full compiler check, native snapshot/typed report tests, all 9 actual process safety and timeout/restart cases, old protocol 6/6 and startup 12/12. Pinned original Rust, preceding Blood durable, and two isolated candidates: chunked-hash plus typed report, and typed report-only. Every actual 4/11 Ready report, protocol, cache-hit identity and bytes matched. Five balanced four-way samples after warmup, same host window; exact parity on each sample. Linux kernel denial guard, no downloaded/public survey workload; individual peak child RSS, not concurrent aggregate.

| Jobs | Rust p50/p95 ms | Prior Blood p50/p95 ms | Chunk+typed p50/p95 ms | Selected typed-only p50/p95 ms | Rust / prior / selected peak RSS p50 KiB |
|---|---:|---:|---:|---:|---:|
| 11 | 972.89 / 1263.19 | 425.97 / 559.80 | 296.14 / 465.63 | 342.07 / 448.12 | 33112 / 41796 / 37156 |
| 4 | 806.26 / 1019.21 | 334.28 / 669.43 | 309.24 / 466.52 | 291.42 / 321.30 | 33208 / 41788 / 37188 |

Select typed-only: both 4/11 median wall and RAM improve vs previous Blood, lowest RSS of the two candidates, lower tail and no change to fingerprint validation. 11 wall 2.84x Rust / 1.25x prior, peak RSS 11.1% lower than prior Blood but higher than Rust. The chunked candidate's 11 median was faster, not selected. An earlier unchunked combined variant regressed wall and was not published.

This is a warm direct worker cohort, not a full survey or universal language performance result.
