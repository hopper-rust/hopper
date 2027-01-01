# Shorter generation memory lifetimes and owned ZIP path

Transfer newly owned text buffers to bytes without cloning, move project members into ZIP packing, and release library, parsed archive, input and catalog scopes before compression. Borrowed APIs, existing budget/failure order, compression and output format remain unchanged.

Full workspace check, five targeted native tests, 27/27 full compressed ZIP bytes vs preceding Blood release and all original archive member bytes, four malformed-input guard cases, exact stdout/stderr and no output on refusal. Five alternating measured pairs (75 samples total) after warmups, exact output gate each. Optimized release includes previously published scanner allocation changes; comparison is combined, not isolated attribution. Pinned original Rust release and Blood 0.0.29. Fresh-process warm filesystem.

| Workload | Rust ms / MiB | Previous Blood ms / MiB | New Blood ms / MiB | Rust/Blood |
|---|---:|---:|---:|---:|
| horizon-b7fad5b-converted | 57.91 / 16.68 | 69.07 / 25.50 | 47.38 / 21.05 | 1.22x |
| horizon-b7fad5b-everything | 731.86 / 30.09 | 228.67 / 46.56 | 216.49 / 39.12 | 3.38x |
| horizon-c666da0-mixin | 63.89 / 16.44 | 55.77 / 25.26 | 50.63 / 20.70 | 1.26x |
| sunrise-814d486-neoforge | 59.93 / 16.74 | 49.88 / 24.93 | 45.67 / 20.45 | 1.31x |
| sunrise-814d486-only_files | 102.06 / 16.69 | 81.29 / 24.94 | 63.95 / 20.58 | 1.60x |

All five medians improved over the preceding Blood release and peak RSS fell. Heavy generation exceeds 3x Rust wall speed; remaining small workloads and memory vs Rust are short of the target. Pilot only; paired sample dispersion matters.
