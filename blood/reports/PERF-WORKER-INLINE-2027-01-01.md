# Bounded deterministic worker fast path

Resolve only small, depth-bounded, validated, side-effect-free metadata outcomes in-process. Effectful, malformed, oversized or unresolved cases retain the supervised child and deadline. Report publication uses the same confined atomic writer; startup library validation retained.

Eight focused and 46 full CLI native tests passed. Six actual before/after protocol groups had byte-identical stdout/stderr/reports, including a verified Ready cache hit, large/deep fallback, malformed inputs and path/symlink/atomic guards.

Five alternating exact-release pilot samples, median wall ms:

| Workload | Rust | Prior Blood | Optimized Blood |
| --- | ---: | ---: | ---: |
| 5 offline jobs | 44.624 | 74.576 | 67.482 |
| 100 offline jobs | 69.513 | 219.966 | 75.631 |

100-job Blood median improves 2.91x over prior Blood, but is not yet faster than Rust. Startup validation remains the next bottleneck. These are the exact offline metadata scenarios, not a live service throughput claim.
