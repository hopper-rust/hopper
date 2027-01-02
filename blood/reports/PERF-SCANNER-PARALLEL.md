# Compact ordered scanner index and parallel validation

Class buckets keep sorted member/source-index rows, deduplicate equivalent keys, and preserve source entry order. Native checker loads and validates all mapping files in bounded parallel shards; original sequential API remains available. Results preserve error precedence, including malformed and missing files. Typecheck, 43 native tests, and 24 complete report rows replayed successfully in serial, default and explicit four-thread environments.

Five alternating pairs, two discarded warmups, pinned Rust 1b56e8e4 release versus Blood 0.0.29 release on the same authored local fixtures. Same complete report outputs, no refusals or skipped work. Warm filesystem, fresh processes, mapping validation on both sides.

| Workload | Rust wall p50 (ms) | Blood wall p50 (ms) | Rust / Blood | Rust peak RSS p50 (KiB) | Blood peak RSS p50 (KiB) |
|---|---:|---:|---:|---:|---:|
| Raw small mixed | 55.54 | 47.27 | 1.17x | 16052 | 22844 |
| Raw 52-class mapping | 661.59 | 185.12 | 3.57x | 48024 | 44936 |
| Raw 5000 distinct classes | 98.29 | 76.50 | 1.28x | 24752 | 30076 |
| Pre-slim small mixed | 52.31 | 45.71 | 1.14x | 16624 | 22796 |
| Pre-slim mapping | 637.11 | 178.18 | 3.58x | 47828 | 44980 |
| Pre-slim distinct | 96.67 | 76.40 | 1.27x | 24252 | 30016 |

Pilot, not full survey result. Heavy workload is faster with lower memory; small and distinct cases still exceed Rust RSS and do not achieve 2x.
