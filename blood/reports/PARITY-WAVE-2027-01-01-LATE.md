# Original Hopper parity: parallel late wave (1 January 2027)

Base: `4162e3b`. Blood 0.0.29 (release SHA-256 verified), Clang/LLD 19.1.7, Rust 1.101.0, Linux x86-64. Six independent lanes with reusable compiler/converter modules; no changes to original application Rust, no AI calls at Hopper runtime, no original upstream writes. The separate Rust-to-Blood port-assistant change was published as `2bc8354`.

## Verified lane results

| Lane | Evidence | Boundary |
|---|---|---|
| Rust-to-Blood drafting | [Proof](../tools/port-assistant/proof/translator-wave5-proof-summary.json): 33 original function drafts, 1,182 exact native outputs, 507 new outputs, 213 synthetic vectors, 19 Rust unit tests | Drafts are not production ports; 18 of 479 pending source identities draftable in the pre-wave ledger. |
| Class writer | [String/loop proof](../converter/classes-strings-loops-differential-results.json): eight previously refused multi-file methods, 33 Java/original Rust/Blood observations; 69 original test inputs preserve previous native output; 326/326 native converter-package tests in lane | Output selection guarded; complex locale/ownership and unsafe loop cases refuse. |
| Listener values | [Proof](../converter/hook-value-wave-proof.json): 12 previously incomplete source cases now fully translate, 48 target/input JVM-vs-generated-Rust runs, eight unsupported cases remain TODO | Scoped typed String, conditional and wrapping-negation rules, not universal Java. |
| Retained fields | [Proof](../converter/retained-field-results.json): seven newly successful cases, 18 default CLI replay cases, 14 JVM-matched Rust target runs, 11 guard cases, 33 prior fixtures unchanged | Closed sibling private helper calls and simple interface constants; no arbitrary ownership widening. |
| Source archives | [Order](../source/qa/source-order-differential-results.json): 64/64 exact; [recursive slim](../source/qa/slim-index-differential-results.json): 56/56 member records, 52/52 compressed leaf payloads, six archive cases; 15/15 native source tests | Physical source order; no claim of byte-identical ZIP headers or unrestricted networking. |
| Server | [Proof](../server/proof/embedded-site-v1.json): 48/48 comparisons with loose native Blood and original Rust; 2/2 host tests; actual embedded fresh Blood WASM runs check/resource/source starter via original Node bridge against all 6,343 mappings | Optional single ELF static pack, mappings external; not public production deployment or gameplay. |

Combined compiler check passed with zero diagnostics, the actual native CLI release executable built, and the entire Blood workspace ran 883/883 tests with cached verdicts disabled (zero failed, skipped or refused). The native and original build catalog outputs were byte-identical. [Fresh real CLI folder replay](../cli/proof/folder-convert-2027-01-01-late.json) retained 22/26 exact JSON and text reports and passed all eight guards, without losing previous exact cases. Workspace lint surfaced 35 warnings and 136 advice (exit 1); the warning in the edited server file was an unchanged existing function. No clean-lint claim. The original unchanged Rust workspace independently passed all 338 tests. The function ledger was regenerated with the Rust AST inventory: 352 implemented-tested, 462 partial, 17 not ported, zero unreviewed. Two previously unrecorded but already-wired original color/format cases are now accurately described as partial following actual native and original executable comparison. These counts are not a percentage of effort or feature completion.

## Upstream

The fork's `upstream-sync` branch advanced nonforce from `22eef516` to actual official `85a4651c`, with ancestry proven and the expected prior SHA checked. All 18 changed mapping TOMLs from the mirror delta match the fork main exactly. The original server workflow packaging change is noted separately; this is not evidence of a native Blood ARM64 build.

## Next highest-leverage original feature families

1. Scoped Graphics/Font/Pose/Client/Window bridge: extend the existing HUD bridge and converter record path with proven clip stack, lines/outline, window/font size and nested draw helpers. Verify against the original class/drawing fixtures and both SDKs; rollback an unproved whole group.
2. Wire existing AST class/hook helper implementations into normal converter dispatch using source-keyed used/stale evidence and closed typed whole-statement fallback. Do not substitute unresolved text markers.
3. Connect the existing config persistence predicate to proven ownership/config facts. Horizon only until Sunrise has a verified API; unrelated side effects must remain TODO.
4. Expand scoped ARGB and literal formatter reuse from the existing class writer to actual multiple-file and listener paths, preserving real imports, type and shadow checks and Java semantics.
5. Resolve the original limited Screen/AbstractWidget field proxy chain only after the Graphics bridge is proven; refuse shadowing/cycles rather than general inheritance guesses.

Preserve strict complete-mod certification separately from the original starter converter. The player continues to compile ordinary generated Rust source through the official launcher. Full original parity, external network, other platforms and gameplay are not complete or proven.
