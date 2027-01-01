# Hopper Blood — experimental migration

> **Current validated native checkpoint (2027-01-01):** [1,045 passing native workspace tests, registered key helpers, retained primitives, exact Mixin selectors and stock ordered END ticks](reports/PARITY-WAVE-2027-01-01-KEY-MIXIN.md). Prior [1,022-test START checkpoint](reports/PARITY-WAVE-2027-01-01-START.md) remains a historical receipt. Stock package and SDK source checks are not gameplay or broad feature parity.


> **2027-01-01 functional native checkpoint.** On the verified Linux build, the current default CLI check, convert, port, worker (with an explicitly admitted report directory), and server routes use Blood, not the original Hopper Rust executable. The server backend must be built and supplied through the normal run script; live Modrinth access remains explicit. Native source-bearing port now shares the admitted AST conversion path; custom library mappings retain their existing policy. Existing Rust compatibility is only an explicit escape hatch. See [functional checkpoint evidence](reports/FUNCTIONAL-CHECKPOINT-2027-01-01.md) for the actual fixture and stock-tool results and remaining limits. This is not universal Java conversion or complete runtime parity.

This implementation lives separately in the Hopper fork. The original Rust remains a working reference and explicit backend. The port is not described as 100% complete: the upstream project contains considerably more Java/Kotlin conversion rules, networking and game integration than the Blood implementation currently covers. **A starter with TODOs is not a finished mod.**

- Upstream baseline: [hopper-rust/hopper, 188929e](https://github.com/hopper-rust/hopper/tree/188929e16228e38e2281a41d85bcfc52fd59d6f8).
- Blood: [0.0.29](https://github.com/anomalyco/blood/releases/tag/v0.0.29), commit `e81cbcb1b714fe58b5f7105029795fb684385674`. Early pre-alpha; dependencies are pinned in the workspace.
- Original license materials remain intact. No decompilation, AI calls at Hopper runtime, or fabricated SDK APIs.

## Implemented components

| Component | Path | Status |
|---|---|---|
| JVM classfile parsing and bounded ZIP/JAR reading | [classfile](classfile/README.md) | Native Blood, boundary tests and Rust oracle |
| Licenses, metadata, branches, reachability | [metadata](metadata/README.md) | Native Blood; parser differences documented |
| TOML mappings, lookup, classification and local JAR | [checker](checker/README.md) | Native Blood; upstream report schema, capture checks, build and metadata policies; theoretical verdict, not a finished port |
| Java to Rust conversion | [converter](converter/README.md) | Deterministic subset including supported Mixin injections, typed classes, bounded state and collections; `complete:false`; unsupported constructs stay TODO |
| Content-only and Rust starter generator | [generator](generator/README.md) | Real .hmod for fully supported content (125/125 recipe fixture); Blood Pulse, real Zoom, Replay Studio and Building Wand native Rust-source generation; incomplete native starter remains ZIP |
| Modrinth metadata and selection | [modrinth](modrinth/README.md) | Pure policy, 690/690 differential cases |
| Native HTTPS transport | [network](network/README.md) | Blood-managed bounded system curl/TLS, hash-verified JARs, 3/3 exact loopback report parity; live external DNS blocked in test cloud |
| Original resources, source selection, archive and range-reader state | [source](source/README.md) | Offline source tools plus explicit bounded HTTPS source/resource index; live external DNS blocked in test environment |
| Server data: roadmap, survey, rate limiter | [server-data](server-data/README.md) | Pure logic with Rust differential tests; not a production HTTP replacement |
| Browser WASM | [browser](browser/README.md) | Actual Blood wasm32 checker and bounded source starter generation (resource-only, pinned-hook TODO scaffolds, key defaults, API gaps), loaded in Node and served over native HTTP; other starters retain Rust fallback |
| CLI | [cli](cli/README.md) | Native default check/convert/port/worker routes on verified Linux, plus explicit upstream Rust fallback |
| HTTP preview | [server](server/README.md) | Native HTTP data, cache, rate policy and page routes; explicit opt-in live HTTPS and native browser check, verified local fixtures; external network and browser starter gaps remain |
| Missing and unknown API | [reports](reports/MISSING-API.md) | 46 Horizon and 92 Sunrise missing entries from the upstream mapping library; unknown symbols listed separately |

## Installation and build

Install official Blood **0.0.29** and a compatible Clang/LLD using the official instructions. These commands have been tested on Linux x86_64. Windows and macOS require independent verification.

From the fork root:

```sh
blood --version
bash blood/verify.sh
bash blood/build.sh
bash blood/run.sh builds
```

Scripts do not modify source or publish mods. The initial `blood pkg fetch` retrieves pinned first-party dependencies. Executables are placed in `blood/bin/` by default (gitignored). Set an absolute `HOPPER_BLOOD_OUT` to choose another destination. If the cache conflicts with the checkout, point `BLOOD_CACHE_DIR` outside it.

## Local checker and conversion

```sh
bash blood/run.sh check-blood ./library --jar /path/to/mod.jar MIT
bash blood/run.sh check-blood ./library --jar-report /path/to/mod.jar MIT --target horizon
bash blood/run.sh inspect-mapping ./library net.minecraft.world.entity.player.Player getUUID horizon
bash blood/run.sh convert-subset < java-files.json
bash blood/run.sh generate-demo hopper_demo "Demonstration" ./hopper_demo.hmod
bash blood/run.sh server-native "$PWD" 8080
# Additional offline policy and source utilities:
bash blood/run.sh modrinth-policy /path/to/cases.json
bash blood/run.sh modrinth-native --resolve MODRINTH_SLUG
bash blood/run.sh modrinth-native --check-remote-compat ./library MODRINTH_SLUG
bash blood/run.sh source-tools analysis-list /path/to/mod.jar MIT false
bash blood/run.sh server-data survey-find survey/all/survey.json sodium
```

The converter accepts JSON containing a list of `{"path":"Example.java","text":"..."}` objects with legally available source. `check-blood` uses a local JAR without Modrinth lookup and stops on a prohibited or conflicting license. Its output is an experimental Blood report schema and a theoretical classification, not a finished mod. `server-native` listens only on loopback.

## Blood-first native mod development

See the separate [Blood Pulse example](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/examples/blood-native/README.md), [real Zoom example](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/examples/blood-native-zoom/README.md), [Replay Studio example](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/examples/blood-native-replay/README.md), and [Building Wand example](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/examples/blood-native-building-wand/README.md). Zoom uses Blood for three scalar logic kernels, preserves the original Rust SDK adapter, and has 300,009 bit-identical outputs plus eight original SDK tests passing. Replay Studio replaces seven-channel interpolation kernels and retains the original Rust SDK adapter; 700,021 bit-identical outputs and 37 original mod tests passed. Building Wand ports geometry/range kernels with 220,793 byte-identical ordered rows, while the original SDK adapter retains host interaction; all 46 original SDK tests passed. A strict code generator implemented in Blood converts a narrow, tested Blood source function to ordinary Rust source. Native Blood and generated Rust produced identical results for 100,003 inputs. The real Horizon SDK adapter passed source-level Cargo check and build, and the resulting Rust-source-only native .hmod passed the pinned Horizon package and native-bundle admission. The player still compiles Rust, with no Blood installation required. This does not establish an overall compilation speedup; the tiny Blood test fixture was slower than Rust, while its warm check was slightly faster.

## Generating real .hmod files

For a supported data-only mod the generator produces an archive with `horizon-mod.toml`, allowed resource files and the original rights/attribution. It does not copy executable Java code. Limited recipe mode requires the exact SHA-512 of the input JAR, MIT licensing and an explicit list of supported files; unknown or incompatible recipes are not reported as ported. See [artifacts/](artifacts/) for documentation and validated example archives.

For a native Horizon/Sunrise mod Rust remains the SDK language. Blood can generate a Rust starter, but its actual supported hooks must be implemented and validated against the target SDK. Incomplete starters are `.zip`, not `.hmod`. The official Rust toolchain/launcher compiles the finished Rust source after the user explicitly trusts the mod. Native Blood must not be substituted for Rust ABI without verified compatibility.

## Full upstream functionality (network operations and unported rules)

```sh
cargo build --locked -p hopper-cli -p hopper-server
export HOPPER_RUST_BIN="$PWD/target/debug/hopper"
export HOPPER_RUST_SERVER_BIN="$PWD/target/debug/hopper-server"
HOPPER_BLOOD_NATIVE_CHECK=rust bash blood/run.sh check modrinth-slug --json
HOPPER_BLOOD_NATIVE_CONVERT=rust bash blood/run.sh convert /path/to/public/java --json
HOPPER_BLOOD_NATIVE_PORT=rust bash blood/run.sh port modrinth-slug --out /path/to/starter
```

These commands **explicitly** delegate to the original Rust implementation; they do not pretend to be a complete Blood port. Without a configured backend, the CLI refuses rather than fabricating a report or a finished mod.

## Real-mod developer benchmarks

See [Anti-Bot](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/benchmarks/anti-bot/README.md) and [Replay Studio](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/benchmarks/replay-studio/README.md). Both benchmark actual MIT-licensed upstream algorithms against compiled Blood with reproducible Rust oracles, rather than assuming a language speed advantage. Replay Studio cold tests improved from 8.45 s to 2.21 s; unchanged warm tests remained faster in Rust. Host/game behavior is deliberately outside these pure-logic comparisons.

## Quality checks and remaining boundaries

- The original Rust implementation remains intact; reference `cargo test --locked --workspace` passed 338 tests.
- The combined workspace passed 641 tests in an earlier original parity checkpoint without skips, refusals or failures. Twelve release backends built, including standalone HTTPS, Java AST, coverage and semantic graph executables. Converter evidence lists exact matches and deliberate safety divergences; class-generated Rust executed equivalently in 101/101 fixtures, and 15/15 configuration/command generated fragments compiled and ran. Compiler check, builds and lint completed; lint has stylistic advice but no warnings.
- Additional native and VM checks compare results against the Rust reference, not just successful compilation. See [verification report](reports/VERIFICATION.md) and [independent checker QA](qa/README.md).
- We do not claim parity for every function, platform, third-party API or mod. Remaining differences and unsupported APIs are documented. Compilation and package admission are not substitutes for launching Horizon or Sunrise and checking actual behavior.

The [function-level inventory](reports/FUNCTION-INVENTORY.md) enumerates all 831 upstream production declarations with individually reviewed status: 355 implemented-tested, 476 partial, 0 not ported, no unreviewed declarations. It is not a completion percentage.

For optimized actual Hopper measurements, see [parity-gated benchmark harness and pilot](../benchmarks/hopper/README.md) and the [strict final benchmark](../benchmarks/hopper/strict-final/README.md). Results are workload-specific, not a blanket language speedup.

## Verified automatic data-only port workflow

Use `modrinth-native --export-remote` for an explicit authorized, hash-verified analysis export, then `port-verified ANALYSIS.zip ORIGINAL.jar TRUSTED_SHA512 SOURCE_MODRINTH_URL OUTPUT_BASE --yes` for a supported resource-only `.hmod` or an explicitly incomplete `.starter.zip`. The digest must originate independently of the analysis export. See [port front door](cli/PORT-FRONT.md), [generator](generator/README.md) and [native network](network/README.md). Other arbitrary port routes still fall back to Rust. Native `check` defaults to Blood on verified Linux; the survey `worker` is native when the driver supplies its selected report root, as documented documented in [CLI](cli/README.md).

Expanded verified export supports nine bounded recipe forms, a closed resource graph, explicit item/block declarations and selected model/tag/loot resources. The official pinned Rust admission and reference checks accepted a synthetic 24-resource package (one item, one block; no errors or warnings). This is not a claim that every original mod type is portable. The optional `export-port-source` accepts independently trusted source ZIP/URL/SHA-512 and preserves the actual Blood converter result in an inert, explicitly incomplete Rust starter.

## Genuine Java-to-native autoport (initial certified profile)

See [checkpoint](qa/autoport/AUTOPORT-CHECKPOINT.md), [source-candidate CLI](cli/AUTOPORT-FRONT.md), [stock-build CLI](cli/AUTOPORT-STOCK.md) and [actual stock-verified packages](artifacts/autoport/stock-verified/README.md). Both official SDKs and exact Rust 1.99.1 successfully compile/build/fit eight packages across the strict guarded literal-chat, modern SDL key-click and cross-file static callback Java fixtures. The key fixtures were compiled against the actual official Minecraft/Fabric APIs using JDK25. A source candidate is **not** a ready stock-verified package until the official build supplies API-use metadata. The native pinned C Tree-sitter Java parser (91 exact original comparisons), semantic AST graph and whole-source coverage classifier are the foundation for expanding supported features safely. The original compatibility path remains available; no general arbitrary Java or in-game parity claim.

For supported profiles, the [one-command autoport-verified](cli/AUTOPORT-VERIFIED.md) performs certified generation and stock verification in private staging; only the final stock source archive is atomically published.

## One-command offline Java autoport

Use the verified local route when the original JAR, matching legal source ZIP
and trusted captured publication information are available. It does not require
preparing an analysis ZIP or the original Rust Hopper executable:

    # Linux x86_64 verified; Windows/macOS have not been independently validated.
    bash blood/build.sh
    mkdir -p output
    bash blood/run.sh autoport-local-verified horizon ./library original.jar TRUSTED_JAR_SHA512 \
      source.zip TRUSTED_SOURCE_SHA512 capture.json TRUSTED_CAPTURE_SHA512 ./output/my-mod \
      --stock-tool /absolute/path/to/cargo-horizon-mod TRUSTED_TOOL_SHA256

The command validates the exact input hashes, license, complete Java source and
original JVM classfiles, produces Rust source using the Blood autoporter, and
runs the pinned official SDK check/build/fit in private staging. It publishes
only the final source-only `.hmod` (Horizon 26.4.1 b7fad5b) or `.smod`
(Sunrise 26.3 814d486). Use the matching stock tool and target-specific input
release; the two targets need not accept the same original JAR. Output is a
base path without a suffix; an existing output is refused. Stock SDK and Rust
environment preparation remain necessary, and the user's launcher still compiles
the Rust source. This is not a universal mod converter or gameplay test.

See [exact capture inputs](network/LOCAL-EXPORT.md), [one-command options
and trust boundaries](cli/AUTOPORT-LOCAL-VERIFIED.md), and
[official stock tooling](cli/AUTOPORT-STOCK.md). Calibrated provenance
distinguishes caller-trusted captures from live publication verification.

## Typed semantic IR and ABI discovery

The parser-driven semantic graph now has a typed operation arena for exact i32
state and local integer/boolean expressions, resolved field identities,
arithmetic and conditions. See [typed IR](semantic/TYPED-IR.md) and
[whole-source operation coverage](java-coverage/TYPED-STATIC-TICK.md).
General typed classifications do not automatically confer complete mod status:
the exact source, original executable class, ABI and target SDK proof gates
remain independent.

The new [native ABI contract catalogue](examples/abi-contract-catalogue/README.md)
compares actual official game/Fabric JVM declarations and signed target SDK
declaration IDs, with exact version/hash input checks. It identifies unavailable
or changed signatures without guessing API semantics or decompiling game code.

## Original Hopper parity and development conveyor

The native original-format generator matched 27 original fixture projects, all 228 extracted member bytes when the original typed conversion projection was supplied. Actual native Java conversion remains partial on the rich original fixture; incomplete starter files retain TODOs. Native original check defaults to Blood on verified Linux, with an explicit Rust escape hatch. The actual supervised worker and original survey driver have direct differential proofs, and the native server now has a bounded concurrent worker pool and single-flight per-key cache. The starter fixture emitter regenerates the original nine JARs and all three newest-per-game build requests, with exact member payloads.

[Conveyor](reports/CONVEYOR.md) assigns independent original-function batches, validates patch/evidence handoffs, runs the native tests, and prepares exact staged-tree commits. The fork's [upstream-sync branch](https://github.com/kwent1/hopper-blood/tree/upstream-sync) tracks upstream without making main a mirror. [Current upstream delta](reports/upstream-sync.json) contains 751 changed data/static files independently validated and imported, no Rust source changes. Current mapping library: 6,343 entries.

## Shared native original generator and upstream sync

The shared pure projectgen package renders the original ordinary Rust starter for CLI, browser WASM, and the original starter fixture driver. Actual WASM original-web differential: 27/27 exact original project inventories and 222/222 members, plus 16/16 private/empty/public/open-license starter matches and four refusal matches. Current native source converter still retains TODOs on unsupported rich input.

The original native port route supports explicit HOPPER_BLOOD_NATIVE_PORT=local and =published modes; local/source-less published output directories were compared to actual original Rust. The Rust escape remains explicit until linked and other paths are verified.

[Port assistant](tools/port-assistant/README.md) extracts original Rust syntax/dependencies, supplies conservative Blood drafts and compiler/differential gates. 15 original function drafts passed 74 actual differential inputs, 25 unsupported/error cases refused; it does not pretend remaining complex functions are translated or silently apply its output.

[Upstream data sync](reports/upstream-sync-22eef516/README.md): exact Git mirror 22eef516, 6,343 mapping definitions, 26,676 lookup queries, 8,107 known classes, 1,073 availability results matched original Rust. Original 338 tests and 53 focused native checks passed; 27 exact native source project fixtures and 27 exact pure WASM fixtures independently reverified on new data.
