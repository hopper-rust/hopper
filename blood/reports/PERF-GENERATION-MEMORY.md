# Parallel project generation and borrowed render context

Validate the mapping library through bounded parallel loading, use a borrowed render context instead of duplicating the library/build/scan, and reuse the validated immutable JAR with separate post-open resource budgets for metadata, provenance and notices. No output/compression policy change.

Full workspace check, 10 targeted native tests and all 27 original generator projections and complete archive member bytes matched. Five alternating paired release samples and two warmups after exact preflight, same source/archive. Earlier combined parallel+renderer Blood candidate shown as intermediate comparison. Rust release 1b56e8e4; Blood 0.0.29. Peak RSS is wait4 p50.

| Workload | Rust ms / MiB | Intermediate Blood ms / MiB | Optimized Blood ms / MiB | Speedup vs Rust |
|---|---:|---:|---:|---:|
| horizon-b7fad5b-converted | 58.75 / 16.67 | 76.31 / 38.17 | 46.59 / 25.47 | 1.26x |
| horizon-b7fad5b-everything | 721.13 / 30.18 | 303.50 / 61.76 | 228.54 / 46.54 | 3.16x |
| horizon-c666da0-mixin | 65.14 / 16.44 | 68.58 / 37.72 | 49.10 / 25.27 | 1.33x |
| sunrise-814d486-neoforge | 65.20 / 16.77 | 69.42 / 37.10 | 61.58 / 24.79 | 1.06x |
| sunrise-814d486-only_files | 69.38 / 16.67 | 82.24 / 37.24 | 63.22 / 25.01 | 1.10x |

Compared with the intermediate Blood candidate the new implementation reduced RSS and wall time on all five pilot workloads. Heavy generation exceeds 3x Rust wall speed; small cases and RAM versus Rust remain short of the 2x/less-memory goal. Pilot only, no gameplay or survey claim.
