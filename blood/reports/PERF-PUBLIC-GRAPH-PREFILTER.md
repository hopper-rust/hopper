# Avoid unnecessary optional-dependency reachability work

The original optional-dependency verdict requires at least one outside name
interned into the graph, in addition to the existing reachability thresholds.
Return the same false verdict without creating closure/ownership projections
when the outside list is empty, none of its names is in the graph, or the
caller has a required outside dependency. Otherwise reuse the resolved outside
IDs and the ordered own-class vector, preserving the original predicate and
ordering. Drop the scanner-local graph after its final boolean is computed,
before allocating classifier/report data. No class parsing, archive/CRC
verification, limit charging, graph producer or public Links API changes.

On the frozen real survey's 67 successful scans, 33 of 56 potentially eligible
finalizations had no outside classes. This is a structural observation,
not a 58.9% whole-program speed claim. A test-only copy of the prior predicate
compared 1,024 deterministic mixed graphs across ten outside/library cases
plus precise positive/negative fixtures. All 13 focused tests and 258 native
metadata/classfile/checker/network/CLI tests passed. Whole workspace check,
exact static mapping verifier (6,343 rows, 25,869 source keys, 8,107 classes,
16,384 zero-allocation scalar hits), 24 dual-target TOML and 24 JSON comparisons,
custom/edit/error fallback, actual independent admission 24/24, Ready 5/5,
durable 9/9 (scaled timeout fixture), startup 12/12, protocol 6/6 and direct
4/11 gates passed. All 100 public reports match prior Blood including the
seven deliberate stricter license differences; all 93 matched-policy reports
match stock Rust byte-for-byte, with identical aggregate/metadata/cache gates.

## Actual matched public 93 survey

Six balanced groups plus warmup, same captured metadata/cache policy, Python
driver and four jobs; all samples exact. Absolute times vary by cloud host
load, so compare only within this window. Memory is measured in a separate
stable process-tree sampling run; PSS allocates shared pages proportionally.

| Metric | Stock Rust | Published static Blood | Graph prefilter Blood |
|---|---:|---:|---:|
| Median wall | 1.530s | 2.415s | 2.108s |
| p95 wall (six-sample pilot) | 1.756s | 3.166s | 2.463s |
| Median user CPU | 4.196s | 5.972s | 5.387s |
| Median system CPU | 0.795s | 1.579s | 1.399s |
| Median peak individual child RSS | 51,224 KiB | 51,162 KiB | 51,260 KiB |
| Sampled whole-tree PSS | 132,559 KiB | 136,184 KiB | 125,473 KiB |
| Sampled whole-tree RSS | 151,280 KiB | 174,872 KiB | 160,400 KiB |

Median wall 12.71% lower, tree PSS 7.87% lower and aggregate RSS 8.28%
lower than previous Blood; five of six paired wall-time wins, lower p95.
The candidate uses 5.35% less sampled whole-tree PSS than stock Rust,
but remains 37.76% slower median wall (all six paired Rust runs faster).
This is a specific implementation improvement, not language-level superiority.
Blood independently verifies full raw archive identity (188.5 MB selected
raw data vs Rust's approximately 48.9 MB slim cache). The experimental upstream
speed target has not been achieved.
