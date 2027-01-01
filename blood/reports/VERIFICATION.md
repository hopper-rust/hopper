# Final integration verification

Verified on December 31, 2026, on Linux x86_64, Blood 0.0.29, Clang/LLD 19, and Rust 1.101.0. Original Hopper baseline: 188929e16228e38e2281a41d85bcfc52fd59d6f8.

| Check | Result |
|---|---|
| Rust `cargo test --locked --workspace` | 338 passed, 0 failures |
| Blood `blood --frozen --all-errors check` | Passed |
| Blood `blood --frozen test`, verdict cache disabled | 139/139 executed, 0 failures, skipped or refused |
| Blood `blood --frozen lint` | Exit code 0, 0 warnings; style advice remains |
| Blood `blood/build.sh` | Five release backends successfully built |
| JVM / ZIP | 41/41 VM/native; 22 differential classes |
| Metadata / licenses | 43/43 VM/native; 602 results in the Rust license matrix |
| Checker | 17/17; independent comparison of 39 synthetic JARs: 39/39 identical exit codes, 27 matching full reports, 4 exact refusals, 6 error-text differences, and 2 deliberately stricter local license checks |
| Java converter | 19/19 VM and native; 12/16 original fixtures exactly match the selected shared Rust output fields |
| Generator | 11/11 VM/native; three `.hmod` archives accepted by Horizon's official `Package::read` and `Content::read` |
| CLI | 6/6 VM/native; native `builds` matches Rust byte for byte; real child-process backend and synthetic JAR |
| HTTP preview | 2/2 native; 1/1 VM for the pure component; live loopback smoke test passed |
| Final workspace smoke test | Real Classic Notch Apple Recipe JAR yields theoretical fully_portable, converter JSON has complete=false, and HTTP and CLI smoke tests passed |

The full differential checker procedure and reproducible scripts are in [qa/](../qa/README.md). Java converter differences are documented in [converter/](../converter/README.md). Available archives and their limitations are in [artifacts/](../artifacts/README.md).

These checks do not establish full functional equivalence of all 26,738 lines of the original Rust code, cover every public function, or prove that the .hmod archives run in the game. Unported routes retain explicit Rust fallback, while unknown mod APIs and functional differences are reported separately. Windows/macOS and external production HTTP were not tested.


## Second integration pass (Phase 2)

- Full workspace compiler check passed. **185 tests executed, 185 passed, no failures, skipped or refused tests**. Lint completed with no warnings. All eight release backends built and actual CLI and HTTP smoke tests passed.
- Converter: 29 tests pass in VM and native; 19/21 original Rust CLI fixture projections match exactly. Remaining ambiguous Java semantics stay TODO.
- Modrinth offline policy: 16 tests in VM and native; 690/690 exact differential cases against the original Rust functions.
- Source tooling: 12 tests VM and native; 12 direct differential cases, including resource manifests and range reader traces. Local archive analysis verified, no live transport or decompilation.
- Server data: 7 tests VM and native; exact real roadmap and 50 generated markdown fixtures, real 17,404-row survey and full library-derived page, 1,033 randomized limiter events and 10,002 cleanup cases.
- Real-mod algorithm benchmarks: [Anti-Bot](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/benchmarks/anti-bot/README.md), [Replay Studio](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/benchmarks/replay-studio/README.md). Pinned MIT source, comparable deterministic inputs and actual measured execution/test-loop results; no gameplay or native release compatibility claimed.

These modules are callable as explicit offline Blood backend commands. The legacy full check/port/convert/network/HTTP routes still use Rust until complete behavior is supported and verified. The port is not advertised as full parity.

## Third integration pass, first rolling checkpoint

- Unchanged Rust workspace: 338 tests passed again. Blood workspace: 196/196 tests executed, all passed, no skips or refusals.
- New checker upstream JSON report mode: 123 exact report comparisons, 18 matching refusal outcomes with differing details and six deliberately stricter local license gates; native checker tests passed 20/20.
- New Mixin rules: 14/14 exact Rust CLI projections; 37/37 standalone converter tests on both VM and native. Existing converter projection results remain 19/21.
- Function inventory: 831 non-test Rust declarations, 176 marked implemented-tested at their stated boundary, 77 partial, 47 reviewed absent, and 531 not individually verified. See [inventory](FUNCTION-INVENTORY.md).

## Third integration pass, second rolling checkpoint

- Combined workspace 265/265 executed and passed, no skipped or refused tests; eight dependencies verified (new first-party image package).
- Pinned build catalog 10,811/10,811 exact original Rust differential queries; captured check envelopes 31/31 exact, seven invalid captures blocked.
- Metadata 8,577/8,580 exact, three equivalent parser refusals with different wording; 11/11 loader checks.
- Typed classes: 28/28 Rust outputs compiled and executed equivalently (including 10 actual SDK-value cases and six constructor/dispatch cases); five shared and three stricter refusals. Bounded state: 19/29 exact, four deliberate Rust mutability corrections, six conservative safety differences, 13/13 generated positive Rust fragments compiled and ran.
- Server actual TCP differential: 11 JSON responses, five byte-identical assets, seven page layouts with explained preview/token differences, roadmap, fixture rate cap and cache restart/invalidation.
- HTTPS native workflow: 14 local TLS HTTP requests including six ranges, 3/3 exact original Rust Checked reports; separate six-request TLS/size/digest proof. External official DNS could not be exercised directly in the test cloud.
- Content .hmod: two complete original MIT recipe sets (125 and 1 recipes, original byte-for-byte), verified official Horizon package/content admission. Native Pulse generated a Rust-only archive passing official native admission, with earlier-proven byte-identical logic. No in-game tests.

- Real MIT Zoom v3.1.0: three generated scalar kernels, 300,009 bit-identical numeric outputs, eight original Rust tests against the pinned Horizon SDK, and official native package admission; remaining hooks/state machine stay original Rust.

- Integrated workspace check and lint passed (zero warnings); nine release backend executables built through independent app entry wrappers.

## Third rolling checkpoint

- Integrated Blood tests: 309 passed, 309 executed, no skips/refusals.
- Full native server opt-in live check and experimental actual wasm32 checker. Production invalid requests fail closed; injected local fixtures match 2/2 complete original Rust Checked reports. Actual HTTP-served JS/WASM executed in Node, all 5,680 mapping entries loaded, original worker call shape exercised. Browser starter generation explicitly unsupported.
- Checker batch: 209/209 original generated JAR/mapping inputs (207 full reports, two errors); edge scan 23/25 exact, two deliberately stricter license gates; historic report parity improved to 135/147 (six refusal wording differences and six stronger license gates).
- Typed class executable fixtures now 44/44 equal, including 21 actual Horizon SDK fixtures. 13 refusals match or are deliberately stricter. Config/command slice 12/24 exact eight-field & CLI comparisons, 7/7 config-only, 15/15 positive emitted Rust harnesses. More restrictive input validation is not counted as exact.
- Network verified-cache, source fitting, bounded resource extraction; real MIT Craftable Items local index 125 paths/39,540 bytes, no external provenance claim.
- Replay Studio native-source archive passed official admissions and 37/37 original SDK tests; 700,021 bit-identical camera interpolation outputs, with the pinned upstream Rust adapter retained.
- Reviewed function ledger: 240 implemented-tested at stated boundaries, 220 partial, 31 reviewed absent, 340 individually unverified. Not a percent complete.

## Fourth rolling checkpoint

- Integrated workspace: 351/351 tests, zero lint warnings.
- Generation policy: 31,919/31,919 exact results for 19 original helper behaviors including hook/ABI data, build instructions and AGENTS docs. No mod generation claim from the dry policy.
- Resource input contract: 9/9 raw published, 9/9 upstream-slimmed and 18/18 mixed batch exact; original 209 upstream-generated cases preserved.
- Atomic native analysis export: 9/9 exact Checked, original manifest/README fragments, source/resource bytes and notice selection; 35 trusted local TLS requests including six ranges; no external traffic. Analysis ZIP is not a .hmod.
- Class generation: 57/57 compiled execution fixtures equal, 26 against actual SDK, plus 20 conservative refusal fixtures. Events: 20/27 exact upstream comparisons, 16/16 positive emitted Rust harnesses compiled and ran; prior regressions preserved.
- Building Wand: 220,793 ordered rows / 5,383,457 bytes identical across original Rust/generated Rust/native Blood; 46/46 original SDK tests and official package, native bundle and content admission. Original host adapter retained; no gameplay.
- Function ledger: 259 implemented-tested, 219 partial, 26 reviewed absent, 327 individually unverified.
- Published reproducible optimized benchmark harness plus preliminary shared-machine pilot, no general performance claim.

- Experimental browser starter: actual import-free Blood WASM; three exact original Rust decompressed source ZIP entry/filename comparisons, five explicit refusals, and real HTTP/Node worker check+port shape. Explicit opt-in, public MIT resource-only Fabric subset, source starter ZIP not a finished .hmod.

## Fifth rolling checkpoint
- Integrated workspace: 414/414 tests, no skips/refusals, zero lint warnings.

- Native opt-in original `check`: 55/55 actual Rust CLI stdout/stderr/exit/request-path comparisons exact, six deliberately stricter embedded-license refusals. Native survey worker: 18/18 actual protocol/guard scenarios, timeout, cache tamper, interactive flush. Explicit default Rust fallback retained.
- Native port review: 14/14 Rust consent/refusal and projected report comparisons; verified-port 10/10 package/negative proofs, actual data `.hmod` versus incomplete source ZIP. No guessed arbitrary port.
- General `export-port`: independently verified hash, source identity, selected exact resource bytes, notices, mappings. Complete real MIT Craftable Items 125/125 and mixed synthetic recipe/lang/texture/model 5/5; official Package+Content admission; seven unsupported inputs produced incomplete starters, nine tampered inputs produced no output.
- Classes: 80/80 compiled execution fixture outputs equal, 34 with official Horizon SDK; 34 shared or stricter refusals; cross-source immutable type identity and nested field proof.
- Ownership/copies: 17/22 exact native vs original, 11/11 Java-copy fixtures, 12/12 compiled Rust traces, 5/5 text resource contracts. Expressions: 30/46 exact, 39 emitted hook fragments compiled against actual SDK, 26 linked Rust tests passed; deliberate Java semantic corrections documented.
- Browser code-bearing TODO scaffold: 23/23 exact source ZIP entry/filename comparisons including all 17 pinned builds; prior resource-only 3/3 exact; 8 unsafe cases refused. Actual WASM, Node and local HTTP, not a compiled mod.
- Function ledger: 264 implemented-tested, 230 partial, 22 reviewed absent, 315 individually unverified.

## Sixth/final rolling checkpoint

- Integrated workspace: 473/473 tests, no skipped/refused tests; compiler check, lint (zero warnings), nine native release executables and actual browser WASM release.
- Class converter: 101/101 compiled execution outputs equal, 36 against actual Horizon SDK; 44 explicit shared/stricter refusal fixtures, array/index and NaN edge checks.
- Control flow/hardening: 19/46 exact flow comparisons, 22/22 compiled/runtime harnesses, 8/12 exact hardening comparisons and 7/7 state+listener harnesses. Rich values: 25/47 exact Rust comparisons, 37 supported generated hooks compiled and 19 SDK-linked tests passed, 10 deliberate refusals; earlier expression corpus unchanged.
- Browser: 65/65 code-bearing and 5/5 resource/key exact Rust ZIP names and uncompressed entry bytes over pinned hook/build configurations; nine refusals. Actual import-free WASM and local HTTP Node worker proof. Source TODO scaffolds, not complete native gameplay.
- Original project input helpers: 5,343 exact private Rust comparisons and four equivalent refusal outcomes with parser-wording differences. API-gap helper: 842 exact requirement sets and 18,919 exact mapped-row descriptions across 5,680 real mapping IDs and 17 pins.
- Expanded export: actual TLS producer + native generator, 24 byte-identical resources, nine recipe types, one item and one block; official Horizon Package::read, Content::read and reference check returned zero errors/warnings. Ten unsupported cases returned incomplete starters. Independently verified source ZIP path produced an inert converter-report starter; six source tamper cases refused. Prior artifacts byte-identical.

- Final complete declaration audit: 831/831 individually reviewed; 270 implemented-tested at stated boundaries, 486 partial, 75 explicitly not ported, zero individually unreviewed. The source-level port remains partial.
- Final workspace Blood lines: 32,860 total, including 5,952 test lines and 7,711 generated identifier/build-catalog lines (19,197 other source and manifest lines). The line count is not evidence of full parity.

- Strict final benchmarks: 15 exact runtime workloads, 31 interleaved samples per pair and five startup samples, no changed outputs timed. Native direct converter 1.58–1.73x faster on three exact all-field fixtures; checker slightly slower, browser fresh Node+WASM starter substantially slower. One paired quiet server build diagnostic: 163.934 s Rust vs 32.705 s Blood cold, 9.980 vs 1.114 s edited; differing feature coverage and build-script behavior, not launcher compilation. See [benchmark](../../benchmarks/hopper/strict-final/README.md).
