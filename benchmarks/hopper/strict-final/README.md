# Final strict Hopper Rust/Blood benchmark

This is the final benchmark harness for the updated integration. It supersedes the earlier six-public-field converter **pilot** for final performance claims but preserves that pilot separately as historical evidence. Do not run while other agents are compiling, or treat a quiet-window run as a language microbenchmark.

## Exact parity gates

- **HTTP:** exact type-preserving canonical JSON value (every field, boolean/int/float distinctions retained) for public endpoints, exact entire body bytes for fixed CSS and sitemap; same actual status, full body read. Warm alternating A/B requests and fresh process readiness use the same `/api/builds` path. No outside network.
- **Checker:** exact full `Checked` JSON from the same captured metadata, same full library and same local JAR. Original optimized offline Rust core report oracle, not the networked CLI. Blood's stricter embedded-license and captured SHA-512 checks are extra work; disclose this asymmetry. No output projection.
- **Converter:** same Java JSON input to compiled original Rust core and actual optimized native Blood converter. The optional strict Rust adapter serializes **every** public semantic field of the unchanged original `Converted` type (complete classes object with flags/counts, all hooks and Sunrise blocks, all key IDs/labels/defaults, variables, settings and counts). It includes explicitly neutral adapter-only `warnings:[]`, `resource_fragments:[]`, `complete:false` placeholders, because those fields do not exist on original Rust Converted. No original semantics field is dropped. The final benchmark requires entire parsed JSON equality, including those neutral slots, on every timed sample. Any changed code, missing/added output, nonempty native diagnostic or resource field excludes that case. This measures equal original-converter result semantics for those fixtures only, not generic native conversion coverage. If the full oracle is not supplied, conversion is skipped.
- **Browser starter:** optional actual native Blood WASM in Node, current JS compatibility adapter, and the optimized unchanged original Rust web generator oracle. Exact ZIP filename, exact set of extracted entry names and *each entry byte* (reversible hex comparison, not a selected-field projection). ZIP compressor container bytes can differ. Two explicit supported fixtures: resource-only and Flow/key TODO scaffold. Both write the entire source ZIP file in the timed region. No broad generation timing or installed mod claim.

The script makes stable private copies of executable/module files and records SHA-256 and byte counts. A parity preflight happens before any timing, and the whole output is checked after each timed invocation. A case with unequal output is excluded, not normalized or reported as a speedup.

## Prepare the strict converter oracle (defer build to the quiet window)

The final adapter is a small offline wrapper around original Rust `hopper_core::convert`, using the same empty library as the original converter unit fixtures. It does not contact Modrinth and has no Blood code. The lock is copied from the earlier upstream converter oracle. Prepare without compiling:

```sh
python3 prepare_oracle.py /absolute/pinned/upstream /absolute/new-oracle-source
```

Then, only during the coordinated quiet window, compile the adapter using the same pinned optimized Rust toolchain and already-populated Cargo registry:

```sh
cargo build --release --locked --offline --manifest-path /absolute/new-oracle-source/Cargo.toml --bin hopper-full-converter-oracle
```

Build or reuse the actual optimized original Rust CLI/server and the original offline Checked/browser starter proof oracles, and the updated integrated Blood binaries and actual browser WASM. The root application's `blood/build.sh` takes `HOPPER_BLOOD_OUT` from the environment, and the browser package's `build_browser.sh` takes an explicit absolute output directory.

```sh
python3 benchmark.py \
  --checkout /absolute/pinned/upstream \
  --blood-checkout /absolute/current/integrated \
  --rust-cli /absolute/rust-release/hopper \
  --rust-server /absolute/rust-release/hopper-server \
  --rust-checked-oracle /absolute/rust-release/checked-oracle \
  --rust-full-converter-oracle /absolute/rust-release/hopper-full-converter-oracle \
  --rust-browser-starter-oracle /absolute/rust-release/browser-starter-oracle \
  --blood-checker /absolute/current/blood-bin/hopper-checker \
  --blood-converter /absolute/current/blood-bin/hopper-converter \
  --blood-server /absolute/current/blood-bin/hopper-server-blood \
  --blood-browser-wasm /absolute/current/browser-output/hopper_web_bg.wasm \
  --samples 31 --startup-samples 5 \
  --profile-attestation "Exact pinned source commits, Rust and Blood versions, release flags, quiet-window status" \
  --work-dir /absolute/disk-backed-scratch \
  --out /absolute/final-runtime.json
python3 summarize.py /absolute/final-runtime.json /absolute/final-runtime-public
```

Use explicit `--jar /path/to/trusted/local/MIT.jar` for an additional complete Checker report workload. If the final strict converter emits nonmatching fields, keep the exclusion (the old pilot did only six public CLI fields, which is not the final parity gate). If a final browser artifact is unavailable, omit both browser options. Use the actual source checkout that matches each executable and pinned public corpus.

## Metrics and interpretation

Linux, Python 3, native C compiler (`CC` or `cc`) and Node for the browser workload. The small C exec/fork wrapper captures monotonic elapsed time and child peak RSS as `wait4` returns (avoids the Python parent heap contaminating tiny-process RSS). Server RSS samples `VmHWM` during startup and warm HTTP; it is a cumulative high-water mark, not the endpoint's isolated allocation. Build RSS is a max child/descendant process figure, not simultaneous process-tree sum. Each runtime pair uses one untimed parity run per side and alternates A/B then B/A; HTTP uses three extra warm-ups; 31 measured samples per side, five fresh starts. The 95th percentile uses nearest rank.

There is deliberately no same-algorithm/OS cache guarantee. Original converter and Blood both accept the same JSON through their appropriate native entry here; exact output does not guarantee identical algorithm. Browser starter compares Rust native executable vs Node+WASM initialization, JSON library and original Rust TOML loading, so that is an end-to-end workflow comparison, not WASM-vs-native algorithm speed. HTTP precomputes data differently. Checker digest/license checks differ. Include the raw results, binary fingerprints, load/CPU context and exclusions in any graphic or prose; do not average heterogeneous speed ratios into a global language claim.

Build timing is separate and optional: `--build-only --build-repeats 3` with already cached dependencies; source copies outside Blood cache root, separate compiler artifact caches, one job, fresh release build then unchanged invocation then a meaningful startup diagnostic edit. Artifact hashes and successful compiler diagnostic tails are recorded; never call an unchanged invocation a no-op without evidence. The previous trials happened on a shared machine in different windows and were not paired; do not mix them with final matched runtime results. No benchmark has been run from this final harness yet.

## Measured final runtime

The final quiet-window run used optimized, immutable binaries from the 473-test integrated checkpoint, all coding agents/compilers idle at start. All 15 attempted matched workloads met the strict whole-output gates; each had 31 interleaved samples, and server readiness was measured in five fresh starts. Full raw, scrubbed observations are in `final-runtime-public.json` and the compact CSV. Generic generator comparison was deliberately excluded; browser ZIP pairs compare every extracted entry byte, not compression bytes.

- Native direct converter: 1.58–1.73x lower median process latency on the three exact all-field fixtures, not the early CLI-library-load pilot.
- HTTP library stats: 7.63x lower median, while full-library and survey-find were roughly comparable and library entries slower in Blood.
- Checker: Blood slightly slower on both exact reports, lower peak process RSS; it adds SHA-512 and embedded-license verification.
- Browser starter: cold Node+WASM process startup and complete ZIP output is substantially slower than the native Rust oracle. This is not a measurement of persistent browser WASM latency.
- Server memory: Blood uses more peak RSS in this run. No general language or launcher compile speed is claimed.

## Paired release server build diagnostic (one repeat)

One sequential quiet-window trial with fresh compiler artifacts, offline cached dependencies and one build job per compiler measured: cold Rust 163.934 s vs Blood 32.705 s; unchanged Rust 10.457 s vs Blood 0.061 s; edited Rust 9.980 s vs Blood 1.114 s. Both cold/unchanged artifact hashes were identical for each language, and each edit changed its artifact hash. The captured Rust log explicitly rebuilt hopper-server on the unchanged invocation, so this is a workflow observation, not a no-op compiler comparison. Feature completeness and dependency/build-script differences are real confounders; one repetition is diagnostic, not a general compilation ratio. End-user native source packages still compile with Rust. Raw scrubbed measurements and logs are in `final-build-public.json` and CSV.

Render the final comparison graphic with `python3 plot_final.py . Hopper-Blood-vs-Rust-Final.png final-build-public.json` using matplotlib.
