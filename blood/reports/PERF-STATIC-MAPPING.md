# Read-only, source-verified mapping pack

The opt-in immutable native Horizon worker can use a deterministic mapping index
embedded in its executable. Each isolated child still independently enumerates,
bounds, reads and hashes every original mapping file. Only the exact canonical
SHA-256 of the build-validated snapshot admits the packed mapping. Unknown,
changed, malformed or failed admission uses the original full parser and error
ordering. No parent-provided mapping authority, external derived cache, archive
identity shortcut, or change to the ordinary/default dual-target checker.

The actual pinned Blood 0.0.29 parser exports all 6,343 complete mapped rows
(including Sunrise fields). The deterministic layout-only generator produces
2,780,764 bytes of text and numeric tables, in 49 static read-only shards.
Canonical source SHA-256:
`943dc3aedcc4a3a9c77c98a8ea8c304ce7ee3ce92e6394dbe7a89e3cfe6124b0`.
Packed semantic SHA-256:
`87d1dfad6389345f466cb6253d5ef4499a70b45800a8a641a421a702111fde47`.
The generated-data verifier compared 6,343 rows, 25,869 source keys
(25,868 distinct triples), 8,107 known classes, missing/class-only/empty
cases and mixin fallback against the original full lookup. 16,384 runtime
scalar class/member lookup hits had zero measured heap allocations, heap bytes
and buffer copies. This is a targeted lookup proof, not end-to-end zero-RAM
operation. All 49 shards were byte-verified in non-writable ELF LOAD pages.
The production CLI is approximately 9.5 MiB; the pack is not linked into the
ordinary checker. Rust can implement comparable static layout techniques.

## Verification

Whole workspace check and 159/159 native checker/network/CLI tests passed.
24/24 full dual-target raw/slim TOML reports and 24/24 original JSON reports
matched prior and stock results. A same-size/mtime edited mapping changed the
expected report in both old and new checkers; invalid TOML/JSON retained exact
errors. Independent child admission 24/24, static Ready boundaries 5/5
(including same-source lifetime, changed source restart refusal, valid different
digest fallback and owner-path refusals), existing durable 9/9 (scaled
1.5-second timeout fixture only), startup 12/12, protocol 6/6, direct 4/11 exact.
Full 100-mod survey matches all preceding Blood reports including the seven
intentional embedded-license policy differences from stock Rust. The retained
93 comparable listings match Rust and prior Blood byte-for-byte, with identical
aggregate reports, metadata and cache audit gates. Production timeout remains
300 seconds.

## Measured real public survey

Six balanced groups and one warmup, the same frozen 93 listings, metadata,
prepared cache policy, Python survey driver and four jobs; no new download.
Same-window comparison only. Separate whole-process-tree memory diagnostic
samples stable process membership; PSS divides shared pages proportionally,
while aggregate RSS double-counts shared pages.

| Metric | Stock Rust | Previous Blood | Static mapping Blood |
|---|---:|---:|---:|
| Median wall | 1.483s | 2.054s | 1.878s |
| p95 wall (six-sample pilot) | 1.580s | 2.177s | 1.972s |
| Median user CPU | 3.933s | 5.328s | 4.785s |
| Median system CPU | 0.776s | 1.400s | 1.268s |
| Peak individual child RSS median | 51,284 KiB | 51,154 KiB | 51,226 KiB |
| Sampled whole-tree peak PSS | 131,924 KiB | 146,153 KiB | 120,520 KiB |
| Sampled whole-tree peak aggregate RSS | 150,728 KiB | 182,552 KiB | 153,720 KiB |

Compared with previous Blood, median wall improves 8.55%, p95 improves
9.41%, tree PSS falls 17.54%, and aggregate RSS falls 15.79%. Compared with
Rust, sampled tree PSS is 8.64% lower, aggregate RSS is 1.98% higher, and median
wall is **26.62% slower**. The full source authentication work differs:
188.5 MB raw verified archive data in Blood versus approximately 48.9 MB
slim cache data in stock Rust. No claims of universal language superiority,
2×/20× speed, or 5 MB whole-tree memory. This is a measured improvement on
the current Blood implementation, not sufficient evidence for an upstream
performance-replacement PR.

## Reproduce the pack

The following export/verify executables and `blood/build.sh` arrive in part 3 (integration; original series revision `d9b4b931166515463b6ad788be30b2d098343a56`). The foundation contains the validated static data and the checker library, but not these root entry points. Reproduce from the repository root in that later revision, with the pinned Blood toolchain/materialized vendor and dependencies:

```sh
cd blood
blood --frozen build hopper.apps.mapping_pack_export.main --release -o /tmp/hopper-mapping-pack-export
blood --frozen build hopper.apps.mapping_pack_verify.main --release -o /tmp/hopper-mapping-pack-verify
digest=943dc3aedcc4a3a9c77c98a8ea8c304ce7ee3ce92e6394dbe7a89e3cfe6124b0
/tmp/hopper-mapping-pack-export ../library "$digest" > /tmp/hopper-mapping-export.json
python3 tools/mapping-pack/generate.py /tmp/hopper-mapping-export.json /tmp/packed_mapping_data.blood --receipt /tmp/hopper-mapping-pack-receipt.json
cmp /tmp/packed_mapping_data.blood checker/packed_mapping_data.blood
/tmp/hopper-mapping-pack-verify ../library "$digest"
```

The exporter itself rejects a mismatching snapshot. To regenerate for a later
mapping revision, compute the full canonical fingerprint using the repository
fingerprint tool, export with that identity, regenerate the static table,
rebuild, and re-run exact verifier and survey/protocol gates. The old binary
uses the original full parser for changed/custom sources; no stale packed
answers.
