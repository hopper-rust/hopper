# Validated worker startup projection

The worker supervisor validates all mapping files in the original error order but does not build or retain an unused full mapping index. Ready children still run the normal supervised scan. Exact matching startup/protocol cases cover malformed irrelevant mappings, multiple errors, a missing root, cache guards and Ready digest cache hits.

Blood 0.0.29 optimized native release vs pinned Hopper Rust 1b56e8e4 release. Fresh processes, same offline job streams and fresh disposable output/cache paths, five alternating measured pairs after two warmups, complete stdout/stderr/report-byte parity. Peak RSS is wait4 peak individual process/descendant RSS, not aggregate simultaneously-resident memory.

| Workload | Rust median wall | Blood median wall | Rust / Blood | Rust peak RSS median | Blood peak RSS median |
|---|---:|---:|---:|---:|---:|
| 5 metadata jobs | 46.492 ms | 23.437 ms | 1.98x | 16,300 KiB | 6,808 KiB |
| 100 metadata jobs | 48.817 ms | 20.164 ms | 2.42x | 16,332 KiB | 6,696 KiB |

46 CLI tests, 12 startup parity cases and 6 worker protocol groups passed. Pilot only; does not establish network or Ready-scan throughput, nor entire-application parity.
