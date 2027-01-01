# Known immutable mapping in isolated Ready workers

Candidate based on `3765a8cd1639bf9cc4b542c97fd49cfaa28bfea3`; Blood compiler 0.0.29. This changes the **existing isolated Linux one-shot Ready** worker path only when its caller supplies the exact build-time certified mapping fingerprint. Each child independently enumerates and authenticates the installed mapping bytes and bounded regular paths. Unknown, malformed, changed, absent or uncertified mappings use the original full loader and original first-error behavior. No persistent-process expansion, new trust authority, mapping supplied by the parent, cache identity relaxation, deadline adjustment, or opaque job transport. The inherited filesystem contract is a caller-promised immutable directory and exact digest of enumerated canonical path/read bytes, not an atomic directory snapshot: no-follow checks apply to root and final regular-file components, not a new ancestor-race guarantee. The default path remains unchanged.

The existing full SHA-512/size checks, cache policy, embedded-license checks, original SystemDigest/SystemCurl and cache miss/download/store effect order, supervisor and typed report publication are retained. Miss order and failure semantics were checked with actual native effect mock tests; live network was deliberately not exercised. No remote dependency was added.

## Actual warm survey (frozen 93)

The original captured 100 highest-download client listings include 25 metadata-only license stops and 75 selected archives. Blood conservatively refuses seven embedded-license cases that original Rust handles differently. The matched-policy 93 is the exact remaining cohort (25 metadata stops, 68 selected archives, including one identical final error). It is **not** a fresh top-93 or a timing claim for all 100. Both engines run the same Python driver, metadata and four worker slots, using the same original archives with their original cache formats. Rust's slim cache and Blood's independently SHA-512-authenticated full archive cache are intentionally not made equivalent by weakening verification. Cache preparation and download costs are excluded; the run is warm. All report/summary/metadata/cache gates passed each trial; 67 successful Blood cache refreshes and one identical Kotlin error without refresh, no unexpected misses. Linux inherited seccomp denies network-capable socket use; ptrace audit unavailable, so this is not a claim that no network syscall was attempted. No game/mod was installed or executed.

| Engine | Wall p50 (ms) | Wall p95 (ms) | User CPU p50 (ms) | System CPU p50 (ms) | Individual child peak RSS p50 (KiB) |
|---|---:|---:|---:|---:|---:|
| Rust | 1803.56 | 2430.94 | 3805.79 | 950.89 | 51196 |
| Prior Blood | 2062.34 | 3496.70 | 4046.25 | 1524.29 | 51158 |
| Candidate | 1923.42 | 3162.46 | 3749.20 | 1468.20 | 51164 |


After one warmup, eight exact groups covered all six order permutations plus the first two repeated (near-balanced, not perfectly positional). Candidate wins 5/8 against preceding Blood, p50 improves 6.74%, tail improves 9.56%, paired median ratio 1.1324x. It wins 4/8 against Rust; its median still takes 6.65% longer than Rust. Individual peak RSS is effectively unchanged. Shared cloud host has variable load; the small Rust gap is not a decisive speed superiority.

| Group | Order | Rust wall ms | Prior Blood wall ms | Candidate wall ms |
|---|---|---:|---:|---:|
| 1 | Rust → Prior Blood → Candidate | 1926.89 | 1894.43 | 2304.23 |
| 2 | Prior Blood → Candidate → Rust | 2430.94 | 2368.70 | 1855.11 |
| 3 | Candidate → Rust → Prior Blood | 1447.06 | 1542.44 | 1942.40 |
| 4 | Rust → Candidate → Prior Blood | 1644.83 | 2035.25 | 1505.36 |
| 5 | Candidate → Prior Blood → Rust | 1680.22 | 2089.43 | 1904.45 |
| 6 | Prior Blood → Rust → Candidate | 2369.67 | 2175.46 | 1863.09 |
| 7 | Rust → Prior Blood → Candidate | 1524.89 | 1948.78 | 3162.46 |
| 8 | Prior Blood → Candidate → Rust | 2127.48 | 3496.70 | 2007.52 |


Separate sampled stable process-tree memory (KiB; not timed): process PSS apportions shared pages while RSS counts each mapping. These are sampled peaks, not a proof of absolute peak.

| Order | Rust PSS/RSS | Prior Blood PSS/RSS | Candidate PSS/RSS |
|---|---:|---:|---:|
| AB (prior then candidate) | 128114 / 146808 | 135772 / 172008 | 104138 / 151712 |
| BA (candidate then prior) | 130389 / 149344 | 133715 / 170592 | 111490 / 158312 |

Candidate tree PSS reproducibly improves 23.30% and 16.62% vs prior, and 18.71% and 14.49% vs Rust. Candidate tree RSS also improves vs prior but stays 3.3–6.0% above Rust. Do not claim all memory metrics beat Rust.

## Direct attribution on five actual oversized Ready jobs

Separately, run five actual final metadata payloads through normal worker entry without durable transport. Six permutations plus warmup; all reports/cache exact. Candidate default remains comparable with published known-env baseline; exact known mapping opt-in reduces time and memory. This is a stage diagnostic, not Rust or whole-survey speed.

| Arm | Wall p50/p95 ms | Individual peak RSS p50 KiB | Separate tree PSS/RSS KiB |
|---|---:|---:|---:|
| Published, known env | 610.11 / 821.26 | 27240 | 37811 / 42980 |
| Candidate, default | 615.67 / 643.89 | 27318 | 38023 / 43016 |
| Candidate, known env | 384.99 / 512.51 | 19628 | 29467 / 34084 |

Known mapping opt-in reduces direct wall 36.90% vs published and 37.47% vs candidate default; one-shot peak RSS reduces 27.94% vs published.

## Exact functional and safety gates

- Full pinned workspace check; 159/159 relevant native tests actually executed, zero cached, including cache miss/hit/damaged-cache recovery, exact effect order, policy, invalid SHA, malformed/archive/cap cases, known/unknown/mismatched/malformed mapping fallback, first error and report authority.
- 68 actual direct one-shot selected jobs; 67 byte-identical reports and one identical error, all five oversized cases; 11 exact fallbacks/authority cases.
- Actual static admission 24, Ready 5, durable supervision 9 (actual 1.5s scaled test binary for the timeout case, normal 300s retained), startup 12, protocol 6, direct Ready 4/11. Mapping mutation, symlink, bounds, parent identity, report staging, timeout and parent death retained.
- Independent same-source admission probe returned packed for exact source: 6,343 entries, 8,107 known classes, 25,869 source keys and 16,384 zero-allocation/copy lookup hits. Probe is a distinct executable; production release source uses the same admission helper, but its branch is not instrumented with a route log. The actual release ran direct and complete survey with exact outputs, known environment and independently verified inputs.
- Full100 exactly matched preceding Blood reports, aggregates and metadata/cache gates (same seven deliberate conservative license differences from Rust), and exact matched93 vs both prior Blood and Rust.
- Actual pinned Blood 0.0.29 WASM build, LLD19.1.7, no imports: 60/60 checked cases have identical prior case/outcome rows and zero unexplained differences; 27 original full starter cases / 222 exact archive members, private 16 positive and 4 refusal cases, 14 original and 14 compatibility retained picker cases, 2 exact target check/starter paths, stale-handle and license/digest guards pass. Full/private receipts exactly match prior. Shared checker/network dependencies rebuilt, no browser source edits. WASM is 2,328,204 bytes vs prior 2,286,055 (+1.84%), no browser performance win claimed. New WASM SHA256 3184dc47256277433b11daae25862e5e132f48fe065cca3082410c29fcfbdea5.

See the separate numeric receipt for exact raw timing samples, CPU/memory, process role data, source/input/executable hashes. No private reports, archive bytes, local paths or credentials are included. Full cold/network throughput, arbitrary game behavior, and all-input or all-platform superiority are not claimed.
