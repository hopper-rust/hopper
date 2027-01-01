# Current Hopper native Blood checkpoint — 2027-01-01

Original reference: Hopper Rust commit 1b56e8e4c828aed9278654a4b96b7e7e9021c1de. Blood 0.0.29, verified Linux x86_64. This is the native implementation of validated current Hopper workflows, not a universal Rust-to-Blood translator or arbitrary Java converter.

## Verified current workflows

- Full 31-package compiler check: zero diagnostics; **755/755 native workspace tests pass**, no failures, skips or refusals. Native release CLI, checker and server build.
- Native default check, convert, port, worker (trusted report root), and server routes execute verified workflows without original Hopper Rust; explicit compatibility escape remains. Server is localhost/memory-only by default; live usage is explicit.
- Original pinned Rust converter suite 88/88 pass with capture-only instrumentation. Actual original/native CLI replay of 187 distinct Java inputs: all matching process exits, 81 exact full JSON reports, no prior exact/converted-count regressions. The 21 concrete runtime/class/API-scope gap candidates were independently addressed with tested proper-import/ownership variants, retained artifacts, and explicit safety boundaries. Raw unresolved synthetic sources remain TODO rather than fabricated.
- Verified current features include same-class command helpers, static constants with correct Java float width, action-bar and key state, nested classes, retained static list/scalar state, nested Graphics/Font, mutable state with Java wrapping, bounded private helpers, and player/level alias proof. The font nested-mut regression was fixed and actual emitted Rust checks on both targets. Bounded greedy terminal command alternatives on Horizon passed 44 actual signed SDK dispatch cases; deeper ambiguous and Sunrise overlapping dispatch remain conservative TODO.
- Both offline source-generation targets and all five guards, shared native source bridge 6/6, worker five original scenarios exact, folder report 22/26 exact with deliberate stronger guard differences, eight guards. Both generated projects 11/11 source files byte-identical to officially stock-tested Horizon/Sunrise inputs. Both official check/build/fit pass; native mod packages contain Rust source and the original MIT license, no embedded binaries. Player-side stock compiler remains required; no gameplay proof.
- Native server local original pages 16/16 byte-exact; default native CLI server health/docs 200 without original Rust configured. Native local JAR checker succeeds for both targets.
- Fresh native browser WASM and JS verified: 60/60 start/bridge outcomes, 36 exact full checked reports, known stronger refusals unchanged; 27/27 original starter ZIPs and 222/222 extracted members, 16/16 private/open and 136/136 members, four refusals, 14/14 retained picker/bridge and localhost worker artifact proof.

## Scope and limitations

This is a stable validated workflow checkpoint, not a 100% claim over all originally accepted or arbitrary input. Missing imports, unresolved side effects, ambiguous ownership and command dispatch are safely refused; some synthetic stress-depth behavior differs. The capture helper does not cover all direct/multi-file original tests. Windows/macOS, external live service integration, gameplay, public production load and all Java conversion variants remain unverified. Further correctness work remains welcome. Performance comparisons must use equivalent output/workload and release binaries, with no safety tradeoff.

Build with pinned Blood 0.0.29 and a compatible C compiler/linker: bash blood/build.sh. Use bash blood/run.sh for native backends. The original Rust remains reference and explicit compatibility route; it is not required for the verified native workflows.
