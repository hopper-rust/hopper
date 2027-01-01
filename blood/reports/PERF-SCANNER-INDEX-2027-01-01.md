# Checker structural indexing optimization

Replace repeated alias and mapped-entry scans with exact structural reference indexing; preserve member-fallback ambiguity, alias order, mapping row identity, source ownership, and all archive/license checks. Focused native checker regression 42/42; actual 24/24 complete original Rust report rows matched across raw and identical pre-slimmed JAR fixtures.

## Current measured pilot

Pinned original Rust release 1b56e8e4c828aed9278654a4b96b7e7e9021c1de vs actual Blood 0.0.29 release, same local fixture bytes and full report equality. Five alternating paired samples per workload; p50 wall milliseconds.

| Workload | Rust | Blood optimized | Rust/Blood |
| --- | ---: | ---: | ---: |
| Raw mapping-heavy 52 classes | 718.03 | 228.40 | 3.14x |
| Pre-slimmed mapping-heavy | 660.15 | 245.45 | 2.69x |
| Raw distinct 5,000 classes | 115.30 | 109.08 | 1.06x |
| Pre-slimmed distinct 5,000 | 98.61 | 99.19 | 0.99x |
| Raw 10-small-JAR batch | 60.50 | 73.54 | 0.82x |
| Pre-slimmed 10-small-JAR batch | 63.70 | 79.99 | 0.80x |

Heavy mapping now exceeds the 2x wall-clock target; small workloads have eager index startup overhead and still need optimization. No universal speed claim. Previous Blood raw mapping pilot was 2854.78ms in a separate paired run.
