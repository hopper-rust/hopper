# Hopper native HTTP transport

This is a separate package, not a dependency of the checker or pure Modrinth policy.

## Explicit native HTTPS transport (Linux)

The policy fixture runner in the separate modrinth package remains offline. Build `hopper.apps.network.main` and select one of these network subcommands explicitly:

```sh
blood build hopper.apps.network.main -o hopper-network
./hopper-network --resolve MODRINTH_SLUG [GAME|-] [--private]
./hopper-network --check-remote LIBRARY MODRINTH_SLUG [GAME|-] [--private]
./hopper-network --check-remote-compat LIBRARY MODRINTH_SLUG [GAME|-] [--private]
./hopper-network --check-remote-range LIBRARY MODRINTH_SLUG [GAME|-] [--private]
./hopper-network --git-refs MODRINTH_SLUG VERIFIED_SOURCE_SPDX
./hopper-network --source-index MODRINTH_SLUG VERIFIED_SOURCE_SPDX fabric|neoforge [branch|tag REF]
```

Square brackets describe optional arguments. `--check-remote-compat` returns `{"checked": ..., "evidence": ...}`, separating the original upstream-shaped Checked object from the new evidence. `--check-remote-range` emits the same envelope and prefers verified range reconstruction for large JARs (16 MiB or larger). `--check-remote` returns the project, file, license and static check with both targets' classification. It reports `sha512_verified: true` only after checking the actual downloaded full-file SHA-512 against the Modrinth version manifest. `port_verified: false` remains explicit. No generated mod or downloaded source body is copied to a user output folder. `--source-index` returns Java paths only; trusted library consumers can use `source_files` after independently verifying the linked repository's source license.

### Implementation and security boundaries

- **Blood orchestration, system TLS:** the network adapter explicitly invokes absolute `/usr/bin/curl` (8.4.0 or newer, to enforce transfer-body limits even without Content-Length), and `/usr/bin/sha512sum` for full JAR integrity. It uses the system curl trust store. It is not a pure Blood TLS implementation.
- **Endpoint allowlist:** only HTTPS `api.modrinth.com/v2/`, `cdn.modrinth.com`, GitHub upload-pack, and codeload GitHub archive endpoints are used. No userinfo, alternate port, host override, redirects to unapproved authorities, bearer credentials, proxy, curlrc, or insecure TLS option is accepted. At most three redirects are followed after *separate* validation. Git POST redirects must preserve the method. TLS 1.2 or newer and normal certificate validation are mandatory.
- **Bounds:** JSON at most 32 MiB, JAR/source ZIP at most 200 MiB, Git refs at most 8 MiB. Each request has connection and transfer timeouts. Curl's streaming maximum is followed by a bounded, regular-file, nofollow read from a private temporary directory, with deferred cleanup. The process environment is explicitly restricted, and body bytes do not pass through stdout/stderr.
- **License gates:** project metadata is the only request before deciding the project's license. A denied license prevents both version-list and JAR requests; the private exception is analysis-only. A full JAR requires a usable manifest SHA-512 before its download, exact digest and declared size (when supplied), and no contradictory embedded license/file. For source retrieval, the caller must separately establish the repository/branch license and supply its SPDX; the project license is not proof of repository permission. Private source retrieval and explicitly closed LICENSE files are rejected. The application does not claim to establish unfamiliar repository licenses merely by reading a text file.
- **Rate limits and partial reads:** explicit 429 is a failure, never a trigger for another full request. The range helper verifies 206, exact Content-Range, and byte count, but partial bytes cannot be reported as full-file digest verification. Current end-to-end remote checking deliberately downloads the whole permitted JAR before static analysis. The optimized Rust sparse/partial ZIP workflow and remote cache integration are not yet replaced by this slice.

### Native network verification

The ordinary network tests include a deterministic mocked transport for blocked license, private exception, primary file, digest mismatch, size limits, malformed responses, redirects, exact ranges and HTTP 429. A separate test-only loopback harness proves the actual system curl subprocess with a disposable certificate and an HTTPS server listening only on 127.0.0.1:

```sh
cd blood
python3 network/proof/loopback_tls.py
```

This harness builds/runs the specific native test, and asserts exactly six local HTTP requests. An untrusted certificate must fail before any second HTTP request; a chunked response exceeding the configured bound fails; redirects are returned without automatically following the Location; 429 is retained; a full body is hashed with the system SHA-512 utility; and the exact range response is read. The test-only connect-to and local CA flags are never accepted by the production command-line route.

The resulting `proof/loopback-tls-results.json` records the observed local request paths and success. No external service was contacted by this proof.



## Integration and range workflow

The `hopper.network` workspace member depends on pure `hopper.modrinth`, `hopper.checker`, `hopper_metadata`, `hopper.source`, and `hopper.classfile`. The pure Modrinth policy package has no dependency on the network member or checker. The separate executable is built with:

```sh
blood --all-errors check
blood test network --engine native
blood build hopper.apps.network.main -o hopper-network
```

The original `hopper.modrinth.main` fixture entry point remains offline and unchanged.

`RangeReader` feeds real exact half-open CDN byte ranges into the existing `hopper.source.remote.Remote` state machine. It retains a bounded cache, validates offsets and read progress, and limits cumulative transferred bytes and requests. The range-first route downloads the entire JAR through that reader, hashes the reconstructed bytes with system sha512sum, and accepts the result only if the whole digest matches. If the range transport fails in an eligible way, it falls back once to an independently verified whole download. It never retries after HTTP 429, a license refusal, an unapproved redirect/URL, or an integrity mismatch. This is not the original Rust sparse ZIP optimization: the entire file must be obtained to verify its full SHA-512. Range counters in the compatibility evidence count a successful range reconstruction; a failed partial attempt is not reported as successful range traffic.

The compatibility report intentionally exposes the established upstream `Checked`/ `Report` fields inside `checked`, with static classification and explicit stopped-license behavior. Its `evidence` object describes the native path, verified full-file SHA-512 and theoretical (not game-tested) verdict. The `bundled_maybe` heuristic uses parsed outer class count and may differ from the original for malformed class files; this is explicitly listed in evidence rather than asserted as general report parity. No original server endpoint or Rust transport is silently replaced.

### Complete workflow proof

```sh
# From the Blood workspace. Oracle path assumes the original retained Rust core.
cargo build --manifest-path network/proof/rust/Cargo.toml --offline
python3 network/proof/workflow_tls.py network/proof/rust/target/debug/hopper-network-oracle
```

This test starts a disposable HTTPS server on 127.0.0.1 and generates synthetic small and 16 MiB+ resource JARs with SHA-512 in captured API-shaped metadata. A local TLS certificate is trusted only by the test-only adapter. The suite verifies real native project and version GETs, a small whole download, the large JAR's six exact range requests, both full-file SHA-512 checks, original-shaped static reports, a stopped license (one metadata request only), Git protocol POST, and separately licensed source extraction. It uses the original retained Rust core's public Modrinth `slim`, `report`, and `stopped` functions as the offline oracle.

Observed result in `proof/workflow-tls-results.json`: 14 local HTTP requests, six large-file range requests, one blocked-project metadata request, and **three out of three exact complete Checked JSON comparisons** with Rust. No external request was sent by the harness.

The live native `--resolve craftable-items` attempt against the official Modrinth endpoint failed with curl exit 6 (DNS resolution unavailable on the direct, no-proxy cloud path). No live Modrinth response or download is claimed. The system transport has verified TLS behavior and complete mocked workflow evidence, not a verified successful production Internet transfer from this environment.

Final standalone member validation: full workspace `blood --all-errors check` succeeded; all 13 network tests executed and passed in the ordinary suite (the optional loopback tests execute their external fixture assertions in the separate proof harnesses). Native standalone executable built successfully. The upstream policy member is unchanged; the previously verified 690-case pure policy regression remains separate.

## Local verified cache, source fitting, and original resource extraction

These optional routes live in the same standalone `hopper.network` library. The executable entry is exposed through the independent apps wrapper so that the network package can also be a server dependency. With the unified root entrypoints, build `hopper.apps.network.main` rather than declaring a host-dependent main inside the network library.

```sh
mkdir -m 700 ~/.hopper-verified-jars
hopper-network --check-remote-cache ~/.hopper-verified-jars LIBRARY MODRINTH_SLUG [GAME|-] [--private]
hopper-network --source-fit-index LIBRARY MODRINTH_SLUG VERIFIED_SOURCE_SPDX TARGET_GAME
hopper-network --source-fit-local-index LIBRARY ORIGINAL.jar VERIFIED_SOURCE_SPDX TARGET_GAME
hopper-network --resource-index LIBRARY MODRINTH_SLUG horizon|sunrise BUILD_DATE [GAME]
hopper-network --resource-local-index LIBRARY LOCAL_JAR SPDX horizon|sunrise BUILD_DATE
```

### Cache

An opt-in existing private directory (mode 0700 on Linux) stores complete publicly licensed JARs under exact lowercase SHA-512 filenames. A cache hit re-reads a bounded non-symlink regular file, checks the declared length and recalculates the full SHA-512 with the trusted system digest service. The project's current license is checked before accessing a cache file; private/restricted checks never cache. New files are written atomically only after full-file verification, successful static analysis and embedded-license conflict checking. No raw source code is stored by this cache, and the cache is not shared externally.

The default capacity is 512 MiB (1 byte–4 GiB for explicit programmatic policy). At capacity, the check returns without storing a new file. It never silently evicts or removes unrelated entries. The capacity check is not a cross-process locking scheme: use a private exclusively managed directory, not a shared multi-writer cache. The new cache intentionally does not reuse old Rust slim+FNV cache files.

### Source fitting

The fitted-source selector determines a Minecraft game release from the JAR's listed games and selected target game. It reads repository branches/tags via Git v2 and reuses the ported upstream branch-fitting algorithm. Java paths are retained only when a complete suffix matches a class path from the slimmed analysis JAR. The original converter's `one_of_each` chooses the loader/game-specific source copy.

A fitting branch/tag with at least 95% coverage of JAR class paths wins. When it is incomplete, the default branch is selected only if it provides more matching classes. A GitHub HTTP 429, license refusal or invalid endpoint is not retried via the default branch. The original ref name is included in the returned source address, but branch and tag names are not immutable commit hashes. Repository/branch licensing must be independently verified by the caller; the project license alone is not proof. The CLI exposes selected paths, not the source bodies.

### Already downloaded, published JAR source fitting

`fitted_sources_local(library, jar_bytes, request)` is the reusable
original-source selection entry point for a local JAR. The network CLI
`--source-fit-local-index` reads a bounded regular file without following a
final-component symbolic link. It computes the actual SHA-512 once, looks up
that exact file, and checks that the fetched project ID matches the version's
project ID. One file record must match the digest and byte length, even if the
matching original is not the primary file. Unknown or ambiguous publications,
bad file identity, disallowed project/source licenses, contradictory embedded
notices, and unsafe source endpoints cannot proceed. The supplied source SPDX
must have been independently verified before invoking; a discovered repository
link does not establish that permission.

The verified local bytes go through the same JAR scanner and original class
selection as the remote route; the original game/ref fitting, 95% rule and
default-branch fallback are reused. No CDN JAR download is performed. The
network CLI returns the selected path index and provenance URL, not source
contents; internal authorized callers receive the selected source files and
notices. This diagnostic is not a generated project, SDK build or certified autoport.
The explicit local-published `port --fetch-source` route separately uses the
strict staged MIT admission described in the [CLI README](../cli/README.md).

Reproduce the [local fitting proof](proof/local-source-fit-results.json) with
the pinned Blood compiler and Rust/Cargo on PATH:

```sh
python3 blood/network/proof/local_source_fit_tls.py --repo . \
  --out /tmp/local-source-fit-results.json
```

The harness redirects **only the test transport** to authenticated loopback
TLS and compares the actual native result with freshly compiled original Rust
`read_source`, `source_game`, `in_jar`, branch/copy selection, metadata, and
Java ZIP code. Rust network calls are replaced with the same fixture packet and
archive bytes; no external service is contacted. Seven selected-source cases
matched exactly, including a non-primary file, fallback/tie/404 cases, the 95%
cutoff, and NeoForge prerelease selection. Eleven integrity/license/rate/absence
guards passed. There were 54 actual metadata/Git requests and zero CDN JAR
requests. The main-port opt-in integration has a separate actual CLI loopback proof;
SDK/gameplay proof remains separate.

### Original resources

The public-license-only resource extractor checks the archive and its stated license, uses the original Horizon/Sunrise target/date resource selection rules, decompresses the actual selected assets/data bytes, rejects unsafe paths, links and duplicates, and applies per-file 8 MiB and total 64 MiB extraction ceilings (caller may request lower limits). It never executes bytecode and does not write arbitrary archive paths to the filesystem. The CLI outputs a path/size inventory; library callers can use the extracted bytes where their verified license permits it.

The verified remote route may return the upstream external-JAR manifest using the Modrinth-published SHA-512. The local-JAR route computes a local digest and checks embedded licenses but cannot prove Modrinth provenance, so its manifest is intentionally null and `origin_verified: false`.

### Verification of the additional slice

Native tests exercise:
- exact hash key, verified repeated cache hit, damaged-file miss/replacement, symlink refusal, capacity without deletion, no private/closed-license store, no store after embedded conflict;
- game release selection, branch/tag fitting, class-path suffix filtering, source variants, matching-tag versus more complete default, no rate-limit fallback;
- real compressed ZIP resource bytes, target/date-dependent selection, exclusion of pending tags and bytecode, extraction caps, and private-license refusal.

The additional network tests passed on the native engine. The original direct cloud Modrinth DNS blocker remains unchanged; these capabilities were verified locally with synthetic fixtures rather than claiming successful external live requests.

The final additional slice passed **24/24 native network tests**, full workspace check and lint (one existing sticky range-cache advisory). The independent executable-wrapper build succeeded. The offline local extraction of the available MIT Craftable Items 1.9.0 JAR yielded 125 resource paths and 39,540 decompressed bytes, with `manifest: null` and `origin_verified: false` (see `proof/local-resource-results.json`).

## Private atomic analysis export

```sh
mkdir -m 700 ./analysis
hopper-network --export-remote ./analysis mod-analysis.zip LIBRARY MODRINTH_SLUG horizon 2026-12-31 -
# Optional source selection: first independently verify the repository/branch license.
hopper-network --export-remote ./analysis mod-analysis-with-sources.zip LIBRARY MODRINTH_SLUG horizon 2026-12-31 - MIT 26.3
```

This opt-in command obtains and verifies a single full Modrinth JAR (including the complete range reconstruction when applicable), scans it, and reuses the result for selected resource bytes and optionally Java source selection. It refuses a private or stopped project, conflicting embedded license, missing digest, rate-limited/ineligible source request, nonportable path, or exceeded budget. A source license must be explicitly and independently established by the caller; the Modrinth license alone is not evidence about a GitHub repository or branch. The command does not read source unless this additional source option is supplied. Exact class path membership now uses one hash-set index instead of searching the complete class list for every candidate path suffix; source copy selection and its ordering are unchanged.

The resulting ZIP contains `report.json` (original-compatible `Checked` plus verification provenance), `index.json`, selected `resources/` and optional `sources/` file bodies, and bounded root `LICENSE`/`COPYING`/`NOTICE` files in `licenses/` when present. `original-jar.toml` and `original-files.md`, when present, are the upstream external-JAR manifest fragment and instructions; the generated mod must reference the original JAR, not distribute the extracted resource copies. Empty directories do not themselves select original resources. The code-bearing decision incorporates the original's non-inner-class test as well as its `only_files` classification. This archive is a **private analysis artifact, not an installable `.hmod`, a generated Rust project, a source-license audit, or permission to republish third-party files**. It does not claim a port was compiled or tested in Minecraft.

The archive uses stored ZIP entries and is bounded to 96 MiB combined member bytes, 8,192 entries, 512-byte portable member paths, and an additional maximum 16 MiB of ZIP overhead. Source files have the existing per-file and total source-archive extraction bounds; resources retain their 8 MiB/file and 64 MiB/total bounds. No archive member is extracted to a filesystem path. ASCII portability restrictions reject traversal, device names, control bytes, drive names, ambiguous case-folded filenames, and file/directory collisions. The sole destination is an explicitly named ZIP in an existing private directory; temporary files are exclusively created with mode 0600, synced and closed before atomic no-replace hard-link publication. Destination filesystem hard-link support is required. The result reports directory sync and staging cleanup status separately from successful atomic publication. Do not use a directory or ancestors that another actor can mutate. No automatic overwrite, cross-process directory locking, or shared-cache publication is attempted.

The `proof/export_tls.py` harness uses a disposable loopback-only TLS server and generates synthetic JAR/source fixtures. It compares the complete `Checked` to the original Rust core, the external manifest and README fragments to the original full Rust generator, the branch and Java copy selection to the original Rust converter, and every extracted file byte to the fixture. It also checks no-repeat JAR acquisitions, range reconstruction, closed-project request gates, root notices and secure modes. Build the oracle in `proof/rust` using `cargo build --bin export_oracle`, then invoke `python3 network/proof/export_tls.py PATH_TO_EXPORT_ORACLE` from the Blood workspace. This is test-only endpoint injection; production TLS does not accept a custom certificate or endpoint.

Verification: full workspace check and all 30 native network tests passed. The loopback export proof completed **9/9 exact original Rust `Checked`, generated manifest/README, selected source/resource bytes, notice, and private mode comparisons**, over 35 HTTPS requests including six byte ranges for the single large JAR and just one project lookup for a stopped license. The empty-directory case depends on the checker's explicit published-archive versus already-slimmed input contract; see the checker package. `proof/export-tls-results.json` contains the independently measured evidence. No external live transfer was performed.

### Explicit remote published source starter

The strict remote starter admission uses the same staged scan/source selection
as the strict already-local route, after the original version/primary-file
policy has selected a single publication. Project and version identities,
canonical repository and MIT status are established before CDN acquisition;
ambiguous IDs or primary files, missing digest/size and all endpoint redirects
are refusals. The existing verified downloader retrieves the selected whole JAR
once. Its received bytes are independently hashed and exact-size checked,
then used for the existing class/embedded-license/canonical MIT checks and Git
source fitting, without a second download. This explicit path is separate from
the ordinary remote checker and default port behavior. See the
[CLI linked-source docs](../cli/README.md) for the opt-in and measured-digest
receipt boundaries.
