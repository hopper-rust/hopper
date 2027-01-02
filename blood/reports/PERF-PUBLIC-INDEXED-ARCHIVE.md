# Avoid copying unused compressed ZIP payloads

Locally vendor pinned MIT ZIP 0.1.0 with original attribution (see vendor/zip/UPSTREAM.md). Share the exact checked ZIP directory validation between legacy Archive and new IndexedArchive; scanner retains offsets/metadata and extracts only selected payloads from the already verified backing, avoiding a second full compressed copy. Legacy in-memory archive API and validation unchanged; existing browser/generation APIs retained. New authenticated block-reader foundation has dedicated full digest/mutation/link/truncation tests but is not yet wired to the decoder; this release still verifies and holds the original full archive.

Actual full workspace check, ZIP52/52 malformed/differential, authenticated blocks3/3, classfile52/52, checker53/53, network52/52, CLI49/49. Complete actual native direct4/11 and9 supervision cases, existing6/12 protocol/startup, dual24/24 reports. Actual shared WASM 60 start+bridge,36 exact complete reports, 43 ZIPs/358 exact members and14 retained picker cases. Full public100 outputs exactly match preceding Blood, including all seven deliberate embedded-license divergences from Rust, same exact Kotlin error. Derived public93 complete report/summary/cache/metadata gate exact against both versions. No redownload.

Actual same-window six balanced three-way measured permutations plus one warmup of identical frozen real public93 with4 jobs, stock Rust / preceding Blood / indexed Blood. Raw and summary parity every sample. Same synced mapping snapshot and respective native verified cache representations. Network denied. Capture/download separate.

| Metric | Stock Rust | Prior Blood | Indexed Blood |
|---|---:|---:|---:|
| Median survey wall | 1.064s | 2.028s | 1.914s |
| p95 wall (small pilot) | 1.119s | 2.236s | 1.960s |
| Listings/sec | 87.37 | 45.86 | 48.59 |
| Median user/system CPU | 2.769 / 0.484s | 4.945 / 1.942s | 4.724 / 1.718s |
| Peak individual child RSS p50 | 51,052 KiB | 184,822 KiB | 102,980 KiB |
| Separate sampled whole-tree PSS peak | 131,270 KiB | 294,157 KiB | 228,760 KiB |
| Separate sampled whole-tree RSS peak | 150,112 KiB | 329,684 KiB | 263,264 KiB |

Indexed Blood improves median wall 5.6%, peak individual RSS 44.3%, and sampled whole-tree PSS 22.2% versus prior Blood. It still loses to Rust on real survey wall and memory. Retain full-byte and embedded-license guarantees; the next potential improvement is bounded authenticated backing, not weaker verification or a reduced cohort. No blanket 2x claim.
