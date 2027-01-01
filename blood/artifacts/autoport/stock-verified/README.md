# Stock-verified Java-to-native source packages

These are **source-only** packages generated automatically from the same authored MIT Fabric Java guard fixture, not arbitrary Java mods. The native Blood autoport command verified source and JDK class bytes, accounted for the complete strict admitted source profile, emitted the target SDK Rust hook, and the genuine official stock tool checked and built the exact generated project. No original Java class, Blood compiler/runtime, SDK binary, or compiled mod binary is shipped inside either package. The user-side native launcher still compiles Rust. Actual gameplay and registry publication/signing are not claimed.

| Package | SDK | Official checks | SHA-256 |
|---|---|---|---|
| `guard-horizon.hmod` | Horizon `b7fad5b4222906033b3a3621924169e9256b1eee` (26.4.1) | stock source `check --uses`, `build`, exact-build `fits` succeeded | `5b2035130583ab0d6f8cc3bea37e3676b3c292c17cb02303ed566daeb64c334d` |
| `guard-sunrise.smod` | Sunrise `814d486a73389a36d02a4e5b1e04e43edd13a439` (26.3) | stock source `check --uses`, `build`, exact-build package `check` succeeded | `f3bf67649e6fad15aaa1ed75ad80d23cd5ac950a3f956d6656a6ea639baa77bb` |


Both target SDKs specify Rust 1.99.1. The Sunrise package adds only stock-generated schema-3 `uses.json` to the nine immutable source candidate entries. Horizon adds stock-generated Cargo.lock and schema-1 `uses.json`; all nine original source/manifest/notice entries remain byte-identical. See the [independent QA](../../../qa/autoport/README.md), [Sunrise production proof](../../../qa/autoport/sunrise-production/README.md) and [generator](../../../generator/AUTOPORT.md).

## Modern Fabric SDL key profiles

The four following packages are entirely automatically produced from authored synthetic MIT Java fixtures compiled using checksum-verified JDK 25 against the **actual** official Minecraft 26.3 / 26.4.1 and Fabric API JARs. The source uses current `KeyMappingHelper.registerKeyMapping`, `InputConstants.KEY_O` (SDL scan code 18, not GLFW 79). Whole-source AST and symbolic JVM coverage reject extra behavior. Exact target-specific key registration and Sunrise key-handle consumption are emitted without hand-editing. Both stock toolchains separately compiled and fit-checked the generated source, and independent SDK factory/dispatch traces match the JVM fixture (15 events for single, 25 for multi, per target), including key retention when player absent and consumption on return. These are controlled host traces, not in-game gameplay.

| Stock source package | SHA-256 |
|---|---|
| `key-horizon.hmod` | `4d7cd582f592c6a50d8a790b3c39bd518cc1b44e5b4b0bb67a973d3d18201311` |
| `key-multi-horizon.hmod` | `fe530fd9e1e3ae74821db98621b54f2576f5f0fcf7a337d6310f63560522036c` |
| `key-sunrise.smod` | `3f186dc0c5a2bacd62a223acde7df5500db9a381ec046fd9cd82588b59a184b4` |
| `key-multi-sunrise.smod` | `d671a2e2cac15c93e11bd16e10a75cc390d738a72c80b23cd99fe518b345b003` |

See [actual signed SDK traces](../../../qa/autoport-wave2/README.md), [key generator](../../../generator/AUTOPORT-KEY.md) and [stock proofs](../../../cli/AUTOPORT-STOCK.md). Raw source candidates remain separate. No arbitrary mod support, in-game validation, or official registry publication is claimed.

## Cross-file static tick profile

Two more complete certified source packages originate from authored synthetic MIT Fabric Java with two actual official-JDK25-compiled classes, `demo.Main` and `demo.util.Helper`; the native graph resolves the exact static method-reference registration and emits the helper's guarded literal-chat body (three of three statements). Both source and bytecode certificates account for the whole admitted two-file project. Both official SDKs checked, built, linked and fit-verified the exact sources. Independent controlled JVM/SDK macro factory, registrar and tick dispatcher traces equaled 9/9 per target. No external code or runtime binary is packaged, and no Minecraft gameplay claim is made.

| Stock source package | SHA-256 |
|---|---|
| `cross-tick-horizon.hmod` | `f5676847ccd4d91dd02f45c2c34af182c60de048132b1d0f8159b166392dabba` |
| `cross-tick-sunrise.smod` | `61ce6d7cd851c17b20fa728ee33b22d9474e1e52f7618a2ced5f0774d603ba72` |

See [static tick generator](../../../generator/AUTOPORT-STATIC-TICK.md) and [source coverage](../../../java-coverage/STATIC-TICK.md). The original ARMOR/HOTBAR and experimental CROSSHAIR cases remain explicitly incomplete because full target layer phase/visibility semantics are not yet proven.

## Stateful static-i32 counter profiles

Three additional counter variants per target are now stock-verified: exact static process-wide initialized state, guarded tick, Java wrapping increment, positive threshold, ordered chat and reset. The source was generated automatically in Blood and remains ordinary Rust source; stock proof compiled and linked real Rust privately, adding only actual SDK metadata. Separate SDK macro/dispatcher execution matched 674/674 original JVM recording events across 14 source candidates (six primary, eight boundary variants). The six primary artifacts below additionally received the stock package check/build/fit. No full game launch or global Java support is claimed.

| Archive | Bytes | SHA-256 |
|---|---:|---|
| [counter-horizon.hmod](counter-horizon.hmod) | 10195 | `dd4fd8b19e2634ad269006ab74ca06630960ce125df901e978762d899f489d3c` |
| [counter-multi-horizon.hmod](counter-multi-horizon.hmod) | 10243 | `f446eb20a05a3d8e43f7d8f8c976b919b8239d06e5b1f120de122b6102982d19` |
| [counter-multi-sunrise.smod](counter-multi-sunrise.smod) | 7469 | `74cedc8d2374e7ce451c71ed8ce853bfc296e1bfe7d6150895851333e1df4e78` |
| [counter-one-horizon.hmod](counter-one-horizon.hmod) | 10216 | `4407571e88554acb961a7124bc0b96278b91b776f14ebfb8c5aa5cc556793246` |
| [counter-one-sunrise.smod](counter-one-sunrise.smod) | 7444 | `733a2260b5fd21a5d0d0cb767e51459a116015cdd3cf2b815f4497e6ef8da439` |
| [counter-sunrise.smod](counter-sunrise.smod) | 7420 | `0d497fbe5c2c43a32c38f651fbe87f706203d0c8cc3cb918a773485b6f480ef5` |

See [counter certificate](../../../generator/AUTOPORT-COUNTER.md), [original JVM and actual SDK trace proof](../../../qa/autoport-stateful/README.md), [stock command](../../../cli/AUTOPORT-STATEFUL.md).

## Stateful local arithmetic / Boolean window

Two further variants per target: checked wrapping arithmetic, local integer/Boolean bindings, short-circuit comparisons and explicit else state. The four actual signed SDK macro/dispatcher traces matched all 272 original Java recording events; the same source archives passed both official stock tools check/build/fit. No in-game claim.

| Archive | Bytes | SHA-256 |
|---|---:|---|
| [typed-horizon.hmod](typed-horizon.hmod) | 10289 | `e7751b58a2a4122f6fc2c599f9470b86860d175ff0e2463b4779730f1594b3c9` |
| [typed-multi-horizon.hmod](typed-multi-horizon.hmod) | 10330 | `56cc12687308612ab3145d865260abc04352ff12115895d320dc6b7e4d579641` |
| [typed-multi-sunrise.smod](typed-multi-sunrise.smod) | 7552 | `899d73dd95cc2d7300f09ccfa0bc403bb4e3046512bd43c828fbdf25d1931a90` |
| [typed-sunrise.smod](typed-sunrise.smod) | 7514 | `9237f0a2b4df145bb491dc21b1ac874cbe57eb3637ff9b177a17c0f67aac2a87` |

[Profile](../../../generator/AUTOPORT-WINDOW.md) · [Original JVM and signed-SDK trace](../../../qa/autoport-typed/README.md) · [Stock frontend](../../../cli/AUTOPORT-WINDOW.md).
