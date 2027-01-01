# Real open-licensed publications: provenance and explicit refusals

These are **real public releases**, not the synthetic complete-profile fixtures. All
original JAR and tagged-source archives remain private and are not redistributed in
this QA overlay. The retained receipts contain public release metadata, hashes and
structural inventories only; no downloaded source, game code or compiled classes.

## HM Scoreboard Toggle (real source and exact executable)

* Publisher [Modrinth project](https://modrinth.com/mod/hm-scoreboard-toggle),
  [version OkZCQBVh](https://modrinth.com/mod/hm-scoreboard-toggle/version/OkZCQBVh),
  version 26.4.1-1.1.0; **Fabric 26.4.1 only**.
* Exact [source tag](https://github.com/henrymmey/hm-scoreboard-toggle/tree/26.4.1-1.1.0),
  immutable commit `62b188999a6a3d2cf800d7844067022709298654`.
* Project, JAR metadata and repository MIT; original root `LICENSE_hm-scoreboard-toggle`
  is byte-identical to the tagged source `LICENSE`. Icon and English key/category
  language resource are byte-identical. Source resource `fabric.mod.json` differs
  semantically only by Gradle `${version}` expansion to the released version.
* Publisher JAR verified SHA-512
  `03a4e809184941febeaaa1a39f980e1a07d774a90a8411355782e9ce61657dda288237745205d608f0dd50b2bc180dac2b0e95ff667d0e3caa1d3cc3fecab0c5`.
* Immutable tagged source archive SHA-512
  `26d3b63172f69f313c919f59998b4ddb5e6367bca021e177b456e41585786f3f7028f88fd209468961af091955726e7e6208b8646464352298dc4e020d9f8658`.
* **Actual byte-for-byte executable match:** compile the sole Java source with verified
  publisher Mojang/Fabric 26.4.1 APIs and OpenJDK 25 `--release 25 -g -proc:none`.
  The class is exactly the same 4,409 bytes as the publisher JAR, SHA-512
  `cf2508777d56b33d3608a75c30c59cd5a1912b2258a3b2916445cc592ade564c7a5decad9a5731eb463544e68d0319e119c5e8543bca88b4475659f284498e8c`.
  No decompilation is used. Other javac debug flag variants do not produce exact
  bytes and are not treated as matching proof.
* The real native offline analysis exporter succeeds for this exact JAR, source ZIP
  and observed public publication capture (private QA; caller must independently
  authorize trusted digests in production). Its static compatibility result is
  **5 direct, 11 partial, 0 missing; no unknown classes, mixins or dependencies**.
  `easy` is a mapping-classification verdict, not a claim of a complete port.
* The unchanged original publisher JAR runs on OpenJDK 25 against separately authored
  recording doubles of its checked ABI: 87 trace events establish registration,
  SDL keyboard K=14, category, single callback, drain-all behavior even when no
  player/open screen, default visible, odd/even valid toggles, and conditional
  call of the original scoreboard renderer. No Minecraft runtime/game is launched.

### Why the exact complete-source route must refuse today

Actual source wraps Fabric `HudElementRegistry.replaceElement(SCOREBOARD)` and
conditionally calls the original vanilla renderer. Horizon's signed SDK has a
separate `minecraft:scoreboard_sidebar` layer and a cancellable `gui_layer_pre`.
A cancellation is **not** equivalent to an arbitrary wrapper: it changes layer
post-hook/other-mod behavior. More importantly, the runtime audit found a single-mod
obstruction: Horizon's `current_screen_parts()` reports no screen for certain remote
level-loading/reconfiguration overlays even with a local player present; the Java
`gui.screen()!=null` guard then prevents a toggle. Horizon key gating does not cover
all such overlays, input can enqueue, and client-tick dispatch still occurs. No exact
public screen/transition state access recovers these semantics. The alternative
`playing()` is not a demonstrated exact inverse of Java screen null either.
Therefore no exact supported Horizon complete port is asserted and no hidden
behavior is dropped. A target-relative experimental adaptation would require a
separate, explicitly qualified route. Sunrise has a real layer wrapper API, but
**the project's four published versions include no Fabric 26.3 release**. The declared
26.4.1 publication is not a trusted exact source fit for Sunrise's pinned 26.3 target.
No Sunrise complete result is asserted either.

## Other screened publications

The bounded public metadata/inventory screening receipt records twelve MIT candidate
releases and exact root notice/tag requirements. One other real eligible provenance
candidate, AFK Filter 1.3.0 (`hide-afk-from-tab-list`), has exact MIT tagged-source
and original notice match for 26.3 but contains three product classes, config/command/
connection integrations, player-list mixin and separate game-test Java source; it is
not an admitted whole-source profile. Most others have missing exact release tags,
no bundled root notice, mixins or unsupported integrations. Craftable Items 1.9.0
has the publisher MIT JAR notice and both games, but the source repo's only tag `MOD`
is not release-matched (repo last push January 2026; publication October 2026).
A data-only JAR translation can preserve JAR notice independently; do not infer an
exact matching tagged-source release from that data-only proof.

All external links point to primary publisher locations. Result JSON files are
historical receipts, not live availability assertions or independent authorization.

## Reproduce

Use exact publisher original JAR and tag ZIP stored in a private directory with
`project.json` and `version.json` from the official Modrinth API, plus `tags.json` from the official GitHub tags API. Supply verified
publisher APIs, OpenJDK25, native exporter and mapping library (not included here).
`verify_scoreboard.py` repeats exact compilation/hash, resource matching, official
version metadata lookup and local analysis. The verifier was rerun successfully against the exact receipts and native exporter. `trace_scoreboard_original.py` runs the
unchanged publisher bytes with recorder-only APIs (not real Fabric or Minecraft).

```sh
python3 verify_scoreboard.py --wave2 ../autoport-wave2 --api-root "$OFFICIAL_API" --jdk "$JDK25" --publication "$PUBLICATION" --network "$NETWORK" --library "$LIBRARY" --out "$WORK/provenance"
python3 trace_scoreboard_original.py --jdk "$JDK25" --jar "$PUBLICATION/original.jar" --expected-sha512 03a4e809184941febeaaa1a39f980e1a07d774a90a8411355782e9ce61657dda288237745205d608f0dd50b2bc180dac2b0e95ff667d0e3caa1d3cc3fecab0c5 --wave2 ../autoport-wave2 --out "$WORK/trace"
```
