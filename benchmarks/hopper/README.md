# Hopper: parity-gated Rust/Blood performance benchmark

This harness measures **actual optimized Hopper executables**, not language microbenchmarks or projected speedups. It refuses to record timings when the compared output is not semantically equal. It does not contact external services or change an existing checkout. Every executable is copied and SHA-256 fingerprinted before timing; no active build can replace a measured binary midway.

## Requirements and invocation

Linux, Python 3, a trusted C compiler (`CC` or `cc`) for the small RSS runner, pinned Blood 0.0.29 and Rust toolchains, and already-populated offline package registries for optional build measurements. Build both actual targets in release mode. Example paths are placeholders:

```sh
# Original Rust optimized applications:
cargo build --release --locked --offline -p hopper-cli -p hopper-server
# Original unchanged offline Checked oracle, to avoid networked Rust CLI checks:
cargo build --release --locked --offline --manifest-path blood/qa/rust/Cargo.toml --bin checked-oracle
# Blood release applications using integrated workspace's normal build/entry wrappers:
HOPPER_BLOOD_OUT=/absolute/blood-release-bin bash blood/build.sh

python3 benchmark.py \
  --checkout /absolute/pinned-hopper \
  --blood-checkout /absolute/integrated-hopper \
  --rust-cli /absolute/rust-release/hopper \
  --rust-server /absolute/rust-release/hopper-server \
  --rust-checked-oracle /absolute/rust-release/checked-oracle \
  --blood-checker /absolute/blood-release-bin/hopper-checker \
  --blood-converter /absolute/blood-release-bin/hopper-converter \
  --blood-server /absolute/blood-release-bin/hopper-server-blood \
  --samples 31 --startup-samples 5 \
  --profile-attestation "Record actual Rust and Blood versions and release flags" \
  --work-dir /absolute/disk-backed-scratch \
  --out runtime.json
```

Add `--jar /path/to/trusted-local-mit-mod.jar` to test additional existing JARs, otherwise the checker uses a deterministic synthetic resource-only Fabric JAR. The original checker oracle calls the unmodified public Rust core with captured metadata and JAR bytes. The capture is synthetic, not claimed to be served by Modrinth; no external network requests are made. The Blood checker additionally verifies the declared SHA-512 and stricter local embedded-license policy, whereas the offline original core report oracle does not perform the transport-level digest check. Report equality alone therefore does not mean the exact same checks are performed internally.

Use `--pilot` during a shared development session. For shareable data without machine-specific filesystem paths, run `python3 summarize.py runtime.json runtime-public` to produce `runtime-public.json` and `runtime-public.csv`. JSON has raw observations, median, nearest-rank p95, minimum, maximum, RSS and binary checksums; CSV is convenient for plotting. Inspect any excluded diagnostic before sharing the unredacted raw report.

## Repeated build workflow

With the same binary/provenance arguments and environment, add:

```sh
--build-only --build-repeats 3 --work-dir /absolute/disk-backed-scratch --out release-builds.json
```

It runs one job per language per build. Every pair uses a freshly copied checkout and a new compiler artifact cache (`CARGO_TARGET_DIR` or `BLOOD_CACHE_DIR`). The sequence is:

1. **Compiler-cold release server build**, with already downloaded dependencies and toolchains. Does not purge OS cache or benchmark registry fetches.
2. **Unchanged warm release build** with the same cache.
3. **Edited warm release build** after replacing the startup diagnostic string with a benchmark-only variant. The edit is equivalent in purpose, forces a meaningful source change, and affects only the disposable copy.

Both build tools use their stock release profiles. These are total build workflow latencies, not matched compiler IR work or identical program semantics. Dependency precompilation, graph size, incremental policy, shipped runtime and SDK architecture differ. Run multiple repetitions on a quiet machine; don't present one cold trial as a general performance conclusion.

## Workloads and measurement

- **HTTP startup:** process start until the same `GET /api/builds` responds, with a 5ms polling interval. Fresh process, warm OS caches. Server RSS reads Linux VmHWM.
- **Warm HTTP:** both localhost servers are running simultaneously, three untimed warm-ups per endpoint; alternate the order of paired requests A/B then B/A. Consume the full body. JSON object/value equality for API endpoints and exact bytes for CSS/sitemap. Timing excludes subsequent parity checking. Use no live Modrinth route and no disk report cache. JSON encoding/precomputed data can differ internally; response bytes are recorded.
- **Conversion:** three original Java fixture sources from `core/src/convert/tests.rs`; exact equality of the original CLI's six public fields, including emitted Rust hook/classes content. Rust reads the file directory and the full mapping library; native Blood accepts the same Java file as JSON stdin. Startup, input protocol and library loading dominate tiny examples. This cannot be interpreted as a 20x language or converter algorithm speedup. Extra Blood fields are not claimed equivalent by this test.
- **Checker:** exact complete `Checked` JSON, including both target reports, same library and JAR data, fresh process each sample. Original unchanged optimized Rust offline Checked oracle vs native Blood checker. The extra Blood digest/license checks are explicit workload asymmetry. Never compare with the network-enabled original CLI or an unmatched debug oracle.
- **Generation:** deliberately excluded. The current complete Rust starter generator and Blood recipe/content subset/native-logic bridge do not emit fully equivalent artifacts. Add a parity gate before timing a future equivalent generator.
- **RSS:** the tiny C helper execs into a small process, forks the benchmark child, captures Linux `wait4` rusage and monotonic wall time. This avoids counting the Python parent's much larger parsed JSON heap as the child process peak. For build commands the maximum RSS includes the captured child/descendant peak, not total simultaneous process-tree RSS. Use cgroup accounting for summed-memory studies.

Take the load averages as context, not isolation proof. The script does not control frequency scaling, other processes, thermal state, CPU pinning or OS filesystem cache. The median of alternating runs is useful, not definitive. Perform at least 31 warm samples and at least three cold/edit build repeats on a quiet system; archive exact binary hashes and complete raw records.

## Local pilot (not a definitive speed claim)

The included scrubbed `pilot-public.json/.csv` were from optimized releases, nine samples each, three fresh server starts, while other agents were still developing. The exact observed complete report/semantic projections were two checker workloads, three converter examples, and eight HTTP endpoints. This is 13 matched workloads, **not** evidence of complete Hopper feature parity. The median local HTTP library-stat endpoint was faster in Blood (it is cached/precomputed), while full-library and survey-find responses were roughly comparable; the Blood checker was slightly slower on these two inputs but used less peak process RSS, and its report also verifies an extra digest. Blood server high-water RSS was higher in the pilot. The tiny converter examples visibly benefit from avoiding the Rust CLI's library load, so their ratios are an end-to-end developer workflow observation only. Consult raw samples and the explicit asymmetry notes.

### Diagnostic build pilot

One Rust trial and a separately retried Blood trial were recorded during concurrent development. The first paired trial could not start Blood because its cache was mistakenly inside a git checkout; the harness now places the Blood source copy in an independent temporary root and its compiler cache in disk-backed scratch. Do **not** combine these as a paired chart or publish a build speedup ratio: different times and contention, one observation per stage, different build graphs.

| Stage | Rust trial | Blood retry |
|---|---:|---:|
| Compiler-cold release | 181.154 s | 39.043 s |
| Unchanged warm invocation | 10.309 s | 0.0525 s |
| Edited warm invocation | 9.784 s | 1.796 s |
| Peak RSS cold | 647,492 KiB | 514,560 KiB |

Blood's unchanged and cold output artifacts had identical SHA-256; its edited build had changed SHA-256, proving the edit affected the executable. Rust's first trial did not retain successful compiler logs or output hashes, so the 10.309s unchanged invocation is **not** claimed to be a no-op. The upstream server build script tracks two files in the missing `web/pkg` directory, which can trigger reruns; this is an explanation to investigate, not a measured diagnosis. The corrected future harness retains the relevant successful stderr tail and artifact hashes and rejects an edit that did not affect the executable. The two scrubbed build JSON records are separate from the main runtime pilot.

Render the preliminary graphic with `python3 plot_pilot.py . Hopper-Blood-vs-Rust-Pilot.png` (matplotlib). The graphic labels the non-paired build diagnostics and shared-machine runtime pilot.
