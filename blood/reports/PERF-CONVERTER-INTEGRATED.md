# Request-local AST reuse and integrated conversion benchmarks

Reuse the request-local parsed AST/graph across conversion passes without changing path-specific or safety gates. The standalone cache candidate passed 758 native tests and 13 exact serialized oracles. Combined release passed all 769 native workspace tests; 31 alternating release pairs per workload passed full output admission and every timed output check, zero exclusions or integrity failures.

Pinned original Rust 1b56e8e4 stock release versus Blood 0.0.29 actual integrated release including earlier mapping projection and this cache. These are combined results, not attribution to AST reuse in isolation. Fresh processes, same corpus and mapping tree, warm filesystem, no network.

| Workload | Rust median wall (ms) | Blood median wall (ms) | Speedup | Rust p50 peak RSS (MiB) | Blood p50 peak RSS (MiB) |
|---|---:|---:|---:|---:|---:|
| Actionbar | 43.633 | 18.921 | 2.31x | 16.82 | 9.14 |
| Point | 42.432 | 18.581 | 2.28x | 16.79 | 9.29 |
| HUD | 42.163 | 18.620 | 2.26x | 16.76 | 8.37 |
| 256-statement conversion | 59.211 | 22.811 | 2.60x | 16.80 | 8.49 |
| 48-file batch | 57.534 | 22.986 | 2.50x | 16.80 | 8.54 |
| 32 mixed files | 55.741 | 24.839 | 2.24x | 16.82 | 8.43 |
| Empty folder startup | 39.402 | 18.456 | 2.13x | 16.79 | 7.14 |

Scope: seven admitted exact Folder conversion workloads, not an exhaustive Java compatibility or full survey benchmark.
