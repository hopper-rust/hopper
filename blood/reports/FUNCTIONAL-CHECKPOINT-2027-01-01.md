# Native Hopper Blood functional checkpoint

Original reference: Hopper Rust commit 1b56e8e4c828aed9278654a4b96b7e7e9021c1de. Blood 0.0.29, tested Linux x86_64. Cloud-local candidate only; no push or publication. The earlier verified checkpoint is unchanged.

## Actual supported workflows

- The final native CLI release and separate native checker/server backends build. Default check, convert, port, worker (with explicitly trusted report root), and server routes use Blood; explicit compatibility flags may select the original Rust executable. No silent retry after native failure. Server uses loopback and memory-only by default; live Modrinth access is explicit, not implied by serving pages.
- Full merged 31-package source check passes, including shared native source converter and isolated local cache application; the final server route change passed the CLI package check.
- Actual default native converter compared with pinned original Rust on 26 rich local Java inputs: 22 byte-identical JSON and text reports, 8/8 guards. Four output differences intentionally preserve safety: one unknown Java early-exit guard is left inert rather than running later draw; three command outputs validate Brigadier input and i32 range. Actual merged emitted Rust recording-host test: 16 valid cases identical and 22 invalid/nonmatching inputs refused, 13 accepted by the weaker original output. No in-game test.
- Source-bearing native port shares the admitted AST/semantic/class conversion path only when the mapped pure baseline agrees; custom mappings and browser pure path are preserved. Actual CLI fixture test: 6/6 source bridge cases (existing, proved-return, unknown effect for both targets), 2/2 offline source target generations, 5/5 guards. Source identity, hashes and MIT notice preserved; unsupported behavior remains incomplete, not a completed mod claim.
- Worker: 5/5 actual NDJSON scenarios match original response/report bytes, missing trusted output root refused.
- Native server: 16/16 original local HTTP response bodies exact in explicit stock offline presentation mode; default native CLI server starts without any original Rust executable configured and health/docs respond 200.
- Native local JAR checker successfully reports both targets. Original default check still needs Modrinth identity resolution; external public-service access has not been verified here. Offline synthetic legacy slim-cache proof exactly matches original Rust JSON, refreshes access time, refuses corrupted cache records.
- Both final generated source projects are byte-identical to the independently stock-tested inputs (11/11 files). Official pinned Horizon and Sunrise check/build/fit passed. Result archives contain generated Rust source and original MIT license, no embedded binaries. Horizon stock tool selects a subset of source members; duplicate source-notices/LICENSE is omitted but root LICENSE is byte-identical to the original notice. Player still compiles the source using the stock launcher. No game launch/gameplay verification, no published package.

## Reproduction and actual limits

Install pinned Blood 0.0.29 and compatible compiler/linker. Build in the normal repo via bash blood/build.sh, and use bash blood/run.sh to supply native backends. The Linux release binaries are separately identified by SHA-256 in functional-checkpoint/native-binary-sha256.txt. Use the original project license/trust and SDK pin constraints. Worker only writes inside its explicitly configured report directory; cache defaults deliberately differ to avoid unsafe shared-root deletion.

These results demonstrate representative current Hopper features, not exhaustive parity for arbitrary Java mods, cross-class/inheritance/shared-state/graphics/mixin cases, arbitrary remote publication, Windows/macOS or live external services. Current project output can remain explicitly incomplete. The separate 464-declaration compiler experiment is not a production-readiness count. Original Rust source remains as reference/explicit fallback; it is not needed to execute the verified native CLI workflows. See raw receipts in functional-checkpoint and per-lane reports.


## Later combined functional audit — 04:29 UTC

The 50 directly extractable Java inputs from 88 original converter tests were replayed on the actual current native CLI. Initial native output was exact on 27 and shared exit behavior on all 50. Six targeted source lanes repaired real gaps while preserving intentional conservative refusals.

Final merged result: **35/50 exact JSON reports**, 50/50 process exit parity. The remaining 15 differences include stronger command lexical/range guards, unknown/missing imports and unresolved side effects safely refused, inert incomplete loops/changed parameters, equivalent numeric casts and text ownership clones. Actual valid counterpart/recording-host tests support these intentional differences; an unqualified raw fixture is not treated as valid Java. Sunrise overlapping command dispatch remains explicitly inert pending proof.

- Both previously failing full native regression cases fixed.
- **728/728 native workspace tests pass**, no failures, skips or refusals.
- All 31 actual source packages compile with zero diagnostics.
- Final actual native CLI release builds; exact 26-case front-door audit remains 22 byte-exact with four deliberate differences and all 8 guards. Worker 5/5; source port 2/2, guards 5/5; shared source bridge 6/6.
- Both final source fixture projects retain all 11 source files byte-identically to the officially stock-verified Horizon/Sunrise inputs. New explicit immutable client-field callback also passed both actual pinned stock SDK checks.

Raw final receipts are in functional-checkpoint/audit; older proof receipts are retained as separate snapshots. This is a strong usable checkpoint, not a claim of complete equivalence for all dynamic original test cases, arbitrary Java, live web services or actual gameplay. No production push.
