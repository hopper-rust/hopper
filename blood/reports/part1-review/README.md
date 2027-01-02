# Part 1: January 2 review response

These corrections address the maintainer's [nine requests](https://github.com/hopper-rust/hopper/pull/447#issuecomment-8299896695) and the [71 CodeRabbit findings](https://github.com/hopper-rust/hopper/pull/447#pullrequestreview-6587728173) against the original foundation commit `fb7f5f9`. The working changes remain under `blood/`. The original Rust implementation, generated mapping data, existing survey script, and upstream CI are unchanged. The integrated converter and full application packages are later parts.

## Maintainer's requests

1. Stage-1 docs use the checker/source foundation wrappers and actual package/test entry points. Instructions that require later application packages are explicitly marked as deferred.
2. Isolated checker proofs register their own real probe entry point, copy the vendored ZIP dependency, and validate the stage's lockfile. Project-input proof runs the available checker cases and reports network-dependent cases as deferred until part 2; it supports requiring those cases explicitly.
3. Proof harnesses now reject missing, extra, reordered, malformed or mismatched outputs and cannot silently pass when the underlying fixture cannot be read. Added regression cases with deliberately bad oracle responses.
4. The archive preflight refuses competing end records, including ambiguity with zero padding. ZIP's locator and reader share descriptor-width validation. Added adversarial tests.
5. Unknown explicit checker targets are errors; Horizon remains the implicit/default target, and valid Horizon/Sunrise selectors are preserved.
6. Both missing-API reports exclude the three partially supported Horizon mappings. Ranking filters by current/pinned mapping status before selecting thirty entries; structured report data is preserved.
7. The original 363-test transcript is included, broken links corrected, and actual ABI-native/VM/build receipts are included.
8. Vendored ZIP provenance records the pinned compiler and test evidence, including local descriptor-width fix; original license remains.
9. Five standalone Rust oracle manifests have independent `[workspace]` entries.

## CodeRabbit dispositions

| Findings (original review order) | Correction and scope |
| --- | --- |
| 1–3, 8, 15, 37, 40, 44–46, 54, 57, 62–63, 66, 71 | Stage-accurate build and verification docs, mapping path, report ranking/status, workspace manifests, real links and stage-appropriate commands. |
| 4–7, 16, 51 | Cache non-ASCII normalization per constant-pool slot; printable ASCII marks in the existing compact slot while per-use budgets remain intact. Align ZIP end-record and descriptor selection; preserve Unicode Rust paths and require exactly one well-formed response per negative evaluator query. |
| 17–22, 48–50 | Checker target validation and Sunrise duplicate-ID selection; indexed resource directories; exact response cardinality/association and isolated reproducible proof workspaces. |
| 23–36, 38–39, 41, 53, 55 | Java writer protects string/Unicode literals and evaluation order, Java arithmetic (including overflow, NaN, signed zero and rounding), self-append, reserved Rust identifiers, exact qualifier/receiver handling, ambiguous List.remove refusal, UTF-8 paths/I/O, strict JSON types and negative/graph proof checks. |
| 56, 58–61, 64–65, 67–70 | Semantic resolution observes postfix dimensions, current package and type-parameter shadowing, accounts for inheritance, refuses unresolved qualifiers/overloads/constructor effects and unproved closure dependencies, preserves String literal identity, restricts locale-sensitive casing, and updates owned state vectors without repeated copies. |
| 9–14, 42–43, 47, 52 | Strict surrogate handling, indexed bundle paths, portable UTF-8 I/O and absolute executables; fail-closed comparison/scanner, ABI report-size symmetry (including final newline), optimized-Python audit refusal. |

Some generated-source issues existed in stock Rust too, including Java integer overflow division/rem, floating-point min/max/round, string self-append and evaluation order, ambiguous List.remove, and locale-sensitive zero-argument String casing. The experimental Blood fixes correct bounded cases or deliberately refuse uncertain conversions rather than preserve those bugs. Rust itself is not modified. See original stock `core/src/convert/classes/writer.rs`, `classes/game.rs`, `convert/java.rs`, and `convert/own.rs` for the inherited paths. In particular, unresolved cases remain TODO/gaps rather than a claim of full Java or gameplay parity.

## Verification evidence (individual workstreams)

- Actual Rust scanner comparison: 25 edge-scanning cases (23 exact, two deliberate stricter local-license blocks), 10 raw + 10 slim resource cases and 20 complete mixed-batch rows exact against Rust. Two targeted native checker regressions and seven actual target-CLI cases pass; eight deliberately bad oracle-harness cases rejected under optimized Python. Full 6,343 mapping entries and 8,107 known classes match Rust for TOML and JSON; 152 synthetic cases (74 exact, 78 matching refusals with different diagnostic prose). Project-input proof: 3,783 checker-only comparisons (3,779 exact, four matching refusals with different text), all four production inspector checks passed; 1,564 network-dependent cases explicitly deferred until part 2. Generation-needs proof: 893 requirement-set comparisons, 20,954 mapped-row descriptions, 17 real build pins and three full target/pin sweeps; eight actual API-gap CLI rows and four guard cases passed, zero unexpected field differences.
- Constant-pool stress: direct stock Rust oracle confirms expected fields, no text emission and exact remaining name budget on authored repeated-reference fixture. The targeted native classfile/limits/ZIP suite passed 106/106, including the same expected result, ASCII/non-ASCII cache behavior, competing ZIP end records and descriptor fallback. Rust class fixtures regenerated byte-for-byte (22) under a Unicode checkout path.
- Java writer: native generator emitted Rust for an authored combined fixture; OpenJDK 21 versus Rust 1.101.0 debug and optimized traces matched all 132 lines (SHA-256 `4cd43a514b8003df8f866dfa7c8447ca25d1208d1ed0a37d7abc8ad7d5d3fb00`). All 9 targeted native tests passed on the primary writer fix; the follow-up literal-zero case passed separately and matched actual Java and Rust runtime behavior. Full Java 25 executable differential requires later integration CLI and external JDK/fixtures.
- Semantic fixes: all 11 targeted native review regressions passed; no failed, skipped or refused cases.
- Metadata/ABI/support: 76 actual source differential cases and 48 checksum comparisons matched Rust, including Unicode/quoted paths; 3 targeted Blood native tests, two ABI report-limit probes, two actual Rust scanner fixture cases, five comparator unit tests; malformed-success CLI fixtures refused. Modrinth UTF-8 I/O exercised 690 synthetic probe responses under a strict C locale, not a repeat of the full real Modrinth differential. The official ABI catalogue was not rerun against external inputs.
- Docs: both full pinned workspace native release builds succeeded; all nine documented checker/source smokes were byte-identical to independent reduced builds; API report data regenerated byte-identically apart from corrected Markdown rankings; all five standalone oracle manifests checked; ABI build + 7 native + 7 VM tests.
- Stock checks on the unchanged base: Rust 1.101.0 `cargo fmt --check`, `cargo test --locked` (338 passed), `cargo clippy --locked --workspace --all-targets --all-features -- -D warnings`; mapping validation (6343 entries, 0 problems); Python SDK and survey tests (4 and 24 passed) and node checker page tests (5 passed).

## Combined corrected foundation

Pinned Blood 0.0.29 frozen all-errors check passed. **392 native tests executed, 392 passed, zero failed/skipped/refused**, including the original 363 and 29 added regressions. See [actual check](final-check.log) and [native transcript](final-native.log). Lint still reports 21 warnings and 77 advice diagnostics; this PR does not claim lint-clean. The unchanged stock Rust checks above also passed. The individual workstream receipts and authored Java/Rust fixture are retained in this directory; no JARs, executables or protected mod sources are included.

Disposable Rust proof harnesses now isolate target directories, select exact named tests and require fresh expected output. This prevents a Cargo run with zero selected tests from being accepted as a proof.
# Second review response

The [second CodeRabbit review](https://github.com/hopper-rust/hopper/pull/447#pullrequestreview-6588553487) on 7a3c7e7 raised eight minor findings. All were independently checked.

* Generation-needs guard cases now use an existing data JAR for target/build/private-source invalid configuration, and require the intended diagnostic and exit behavior; only the closed-license guard deliberately uses an absent JAR. A freshly built exact foundation checker passed all four guards and six false-pass controls were rejected. The full earlier 893-row generation proof is retained as prior evidence rather than claimed rerun.
* Enum consumer methods, parameters, locals and enhanced loop variables refuse reserved emitted Rust names. Enum qualifier resolution refuses ambiguous enclosing, inherited or statically imported value names. Actual authored Java shadowing controls returned false where the previously emitted self-comparison would return true; positive nested qualifier controls remain admitted. Frozen check and 11 targeted native review tests passed.
* Semantic member type/field resolution and inherited overload proof now inspect inherited/transitive interface scopes (including superclass paths) before interpreting a package or imported class qualifier. Unknown or cyclic ancestry is conservatively unresolved. Exact externally imported Fabric initializer is allowed only within its previously proved bounded case. All 71 targeted native semantic tests passed.
* Server-data VM and native commands now scope to the intended package: 10/10 each. Checksum differential refuses optimized Python before executable invocation, and ordinary actual native checksum results still match Rust 48/48.

No stock Rust or mapping code is changed. These are narrower corrections and additional refusals, not a claim of arbitrary Java semantics or game parity.

Combined second-review frozen compiler check passed; **397/397 native tests passed, zero skipped/refused/failed**. [Check](round2-check.log), [native receipt](round2-native.log), [guard proof](round2-checker-guards.json).

# Third review response

The [third CodeRabbit review](https://github.com/hopper-rust/hopper/pull/447#pullrequestreview-6588657783) raised two minor findings. Both are verified and corrected:

- Refuse an enum if a fallback field accessor clashes with an emitted method name. The exact adverse fixture reproduced duplicate-method emission before the fix, and the positive simple accessor case still passes. All 12 focused native writer regression tests pass.
- Preserve the conservative refusal for an unproved imported Fabric registration, but report an explicit source-location diagnostic for a syntactically recognizable supported registration. Do not attribute unrelated methods, local/field shadows, fake imports or unknown event shapes to the SDK. Verified 73/73 targeted native semantic tests, including valid registration and unrelated-call controls.

While retesting part 2 with the previous semantic changes, two valid AutoConfig alias cases were uncovered. The correction narrowly recognizes the exact qualified or explicitly imported external me.shedaniel.autoconfig.ConfigData interface contract (no fields; declared validatePostLoad and nested ValidationException remain guarded). Verified identical official [v26.4 source](https://github.com/shedaniel/cloth-config/blob/v26.4/common/src/main/java/me/shedaniel/autoconfig/ConfigData.java) Git blob cb3c1059f3078de742b2e6b255e836990bfc975c at v8, v26.3 and v26.4; supplied source lookalikes and unproved other inherited paths still refuse. The focused downstream/native tests passed 7/7; the full cumulative stage suites before these final two review-only corrections passed 398/948/1080. No stock Rust or mapping change.

Combined third-review frozen compiler check passed; **400/400 native tests passed, zero skipped/refused/failed**. [Check](round3-check.log), [native receipt](round3-native.log).
