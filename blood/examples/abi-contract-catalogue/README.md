# Hopper exact Java/target ABI contract catalogue

This is a read-only, native Blood 0.0.29 discovery and drift tool. It compares actual **declared JVM signatures** from specific verified binary inputs and exact declaration IDs in the signed target SDK surface. It does not disassemble methods, reconstruct source, render game assets, execute a class, or infer semantic equivalence from names. It is complementary to Hopper's handwritten conversion rules, whole-source grammar, JVM certification and stock target SDK build checks; it is not a generic automatic translator or an installation verdict.

## Verified inputs

| Java game | Fabric aggregate | Selected modules | Target signed SDK |
|---|---|---|---|
| 26.3 | 0.170.0+26.3 | API base, lifecycle, key mapping, rendering, networking, message, Loader 0.20.1, official game client | [Sunrise 814d486a73389a36d02a4e5b1e04e43edd13a439](https://github.com/sunrise-org/sunrise/releases/tag/sdk-814d486a73389a36d02a4e5b1e04e43edd13a439) |
| 26.4.1 | 0.170.1+26.4.1 | Same eight families | [Horizon b7fad5b4222906033b3a3621924169e9256b1eee](https://github.com/horizon-rust/horizon/releases/tag/sdk-b7fad5b4222906033b3a3621924169e9256b1eee) |

The [exact input index](proof/catalogue-v2/catalogue-index.json) records official publisher URLs, SHA-1/SHA-256, module coordinates, queried owners, selected descriptors, fixture SHA-512, target SDK index/surface SHA-256, and signatures from the independent oracle. Fabric JARs come from [Fabric's official Maven repository](https://maven.fabricmc.net/); the client JAR and version manifest have exact publisher receipts. The target SDK index and surface are those authenticated in the independent pinned stock SDK proof (official signed distribution list and root roles), not arbitrary metadata downloaded from an untrusted server. This tool verifies each exact known input digest again; it does not replace official SDK signature verification. No input JAR, SDK, game binary or private user data is distributed here.

For reproducibility the native executable SHA-256 is recorded in the index. Different compiler builds need not yield byte-identical binaries, but the same inputs and query selection must produce the identical parsed result. Never advance a game/SDK pin without re-running the descriptor and behavioral proofs.

## Native implementation and actual validation

- `hopper.abi_contracts.class_signature` reads the JVM class-file header, offsets for necessary constant-pool names, interfaces and declared fields/methods. It bounds/skips all attributes, including Code, without instruction analysis. It refuses malformed/truncated class structures, duplicate declarations and ambiguous requested paths, and reports access flags and exact JVM descriptors rather than reconstructed Java source.
- `hopper.abi_contracts.jar_declarations` validates expected SHA-256 before opening the archive, bounds archive and extraction through the existing Hopper classfile limits, reads only explicitly queried class entries, validates exact owner/path, and records requested members and class SHA-256. Each class query may select exact names or all declarations of an explicitly selected small owner.
- `hopper.abi_contracts.signed_surface` reads schemas 2/3 and matches exact published declaration IDs from groups, methods, fields and variants, not text in docs or references. It preserves declared signature, hash, contract version, side, argument types and cancellation metadata. Duplicate requested ID or unknown schema/digest is refused.
- `java_drift` requires the same explicit class and selected member queries; `surface_drift` requires the same exact ID query order. Equal means the *selected observations* equal, not complete type or runtime compatibility. Surface comparison is **Horizon vs Sunrise**, not a claim of chronological ABI evolution within one target.
- `hopper.abi_apps.main` gives an effect-scoped executable. Inputs are bounded regular no-follow reads. No network or subprocess use is necessary. The Python scripts merely orchestrate the native executable and independent local declaration oracles; they never compile or run those JARs.

Historical native check and lint: **OK, 0 findings**. During part 1 documentation verification the dedicated unit tests were rerun with pinned Blood 0.0.29: **7/7** on native and VM ([native](proof/part1-test-native.log), [VM](proof/part1-test-vm.log)). An optimized native release also built ([build log](proof/part1-build-release.log)). These are fresh local foundation receipts, not a new official-input audit. Full official inputs previously inspected:

| Measurement | Result |
|---|---:|
| Verified input Java binary/family pairs | 16 |
| Exact requested class owners across both games | 110 |
| Observed classes | 88 |
| Declared member signatures matched with independent JDK25 `javap -p -s` | 278 |
| Exact target declaration-ID checks | 142 |
| Present target IDs | 114 |
| Authored official-ABI fixture JARs / exact classes / members | 8 / 12 / 36 |
| Unavailable requested modules | 0 |

Classfile memberships and fields/methods are cross-checked against independent ZIP owner lookup and **JDK25 javap -p -s only**, including public/private/protected/static/abstract access bits. SDK metadata is cross-checked against an independent JSON declaration scan. Requested member absent means **not declared by that exact owner in that inspected JAR**: inherited declarations, other modules, compiler bridges, remapping, annotations, implementation, constants and runtime dispatch require their own evidence. Queried class absent means not present in that JAR, not global classpath absence. This selected ASCII-owner parser intentionally excludes arbitrary identifier encodings, doesn't resolve generic signatures or JVM linkage, and doesn't act as a general classfile verifier.

## Curated contract decisions

The [machine-readable catalogue](proof/catalogue-v2/contract-catalogue.json) provides nine human-curated policy families with exact native report rows and the explicit behavioral decision. It is generated by `describe_contracts.py` using exact observed owner/ID references; there is no fuzzy/similarity search. The word certified applies only to independently verified restricted source/JVM profiles, never all methods listed in a family.

| Family | Actual observed declaration/contract | Port decision |
|---|---|---|
| Guarded end-client-tick literal chat; static method reference | Both Fabric versions: `ClientTickEvents$EndTick.onEndTick(Lnet/minecraft/client/Minecraft;)V`; both target tick-post hook contracts v1 and same mutable ClientHost signature. Exact LocalPlayer system-message and Component.literal; both SDK host-local-player, chat-line and Text.literal declared. | Separate complete guarded literal-chat and cross-file static-reference certificates were stock-built/fitted and traced. Do not apply to arbitrary callbacks. |
| Keyboard registration and consume | Both source versions: `KeyMappingHelper.registerKeyMapping(KeyMapping): KeyMapping`, `InputConstants.Type.KEYBOARD`; legacy KeyBindingHelper queried owners absent, KEYSYM/SCANCODE not declared. Horizon direct mutable host consume vs Sunrise fallible `mod_key_mapping(...).consume_click(host)`; both exact registrar methods declared. | Only the corrected approved source grammar. Constant SDL value and native key/category adaptation were proven separately, not inferred from declarations. |
| HUD layer attachment | `HudElement.extractRenderState(GuiGraphicsExtractor,DeltaTracker)V` in 26.3; unary extract and separate default `update(DeltaTracker)V` in 26.4.1. `GuiGraphics` absent, modern extractor present. Horizon register_hud_elements/gui_render_post present, Sunrise absent; gui_layer_post v1/v4, render_gui_post v1/v4 with different payload. | **Refuse complete ARMOR_BAR-relative profile**, despite feasible fill call. Prior actual runtime audit found anchor order/grouping, cancellation, F1 predicate differences. |
| Other client/level lifecycle | Both modern START_LEVEL_TICK/END_LEVEL_TICK; queried legacy StartWorldTick/EndWorldTick absent. `client_setup` changes v1/v2 and host context. | Declaration evidence; no assumed equal timing/frequency or lifecycle. |
| Server lifecycle/tick | Both Java server and level tick callbacks declared; queried exact `hook:server_tick_pre/post` and `method:Hooks::server_tick_pre/post` absent both target surfaces. Server started/stopping v1/v2. | No invented hook. Alternate mechanism may exist, not proven here. |
| Connection events | Java Join includes packet listener, sender and client; disconnect includes listener/client. Target login/logout event payload differs; logout v1 vs v2. | No assumed join equals logging in, or disconnect equals logging out. |
| Incoming game message | Java game listener `(Component,Z)V`, allow `(Component,Z)Z`, modify returns Component; targets both declare mutable cancellable client_chat_received (Flow, system, overlay, sender, message, cancellation etc.). | No assumed equivalence of event ordering, mutation, message type or cancellation. |
| Text and rendering overload drift | Component.getString(int) disappears from selected 26.4.1 declaration; fill pipeline overloads use RenderPipeline in 26.3 vs GuiPipeline in 26.4.1. | Require exact owner/descriptor. Never ignore parameters. |
| World/frame rendering | Queried legacy WorldRenderEvents/WorldRenderContext owners absent in inspected rendering module; exact render_level_post absent target surface; frame/screen hooks present. | No global absence claim, no invented world-to-frame mapping. |

The verified old-to-new Java input reports show four selected declaration changes: HudElement, Component, GuiGraphicsExtractor and Hud. 40 selected owner contracts equal and 11 owners absent in both queried binaries. Across the different targets: 16 exact selected observations equal, 34 changed, 9 Horizon-only, 5 Sunrise-only, 7 absent both. These are counts for a curated query set, not coverage percentages of the entire API or functional parity.

The separately verified guarded literal, key, key-multi and cross-file static-reference profiles retain their exact ordinary Rust source stock packages; target users still compile through the normal stock launcher and must test in the actual game. The synthetic JAR receipts in this catalogue cover key/key-multi and blocked HUD across game versions plus two cross-file Java fixtures. Their signature inventory is not a source-certificate replacement. The separate HUD runtime-source evidence points to [Horizon pinned HUD](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/crates/horizon-client/src/game/interface/hud.rs), [Horizon pinned layer ordering](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/crates/horizon-client/src/gui_layers.rs) and [Sunrise pinned runtime layer ordering](https://github.com/sunrise-org/sunrise/blob/814d486a73389a36d02a4e5b1e04e43edd13a439/crates/sunrise-client/src/gui_layers.rs); the separate behavioral challenge is not repeated by this declaration-only tool.

## Reproduce

Install trusted Blood v0.0.29 and its documented native linker. The integrated Hopper Blood workspace includes `blood/abi-contracts` and `blood/abi-apps` (the `classfile` dependency is the existing pinned package, not a second copied implementation). From the Blood workspace, with the verified dependency lock/cache:

```sh
blood check
blood lint
blood --frozen test abi-contracts --engine native
blood --frozen test abi-contracts --engine vm
blood --frozen build hopper.abi_apps.main --release -o /absolute/path/hopper-abi-contracts
```

The read-only tool independently rejects mismatched hashes and mismatched comparison query sets:

```sh
hopper-abi-contracts jar CLIENT.jar EXPECTED_SHA256 queries/minecraft-client.json
hopper-abi-contracts surface SDK/surface.json EXPECTED_SHA256 queries/target-surface.json
hopper-abi-contracts jar-diff a.json EXPECTED_A_SHA256 b.json EXPECTED_B_SHA256
hopper-abi-contracts surface-diff a.json EXPECTED_A_SHA256 b.json EXPECTED_B_SHA256
```

`run_catalogue.py` expects an already verified official input tree with game directories `26.3`, `26.4.1`, `fabric-api-receipts.json`, `additional-fabric-receipts.json` and `mojang-receipts.json` (exact hashes and publisher URLs in the included index), JDK25 javap, official authenticated pinned SDK directories (each with sdk.json and surface.json), and the separate synthetic official-ABI fixture directories containing manifest.json, version folders and original.jar. It does not fetch any input, install software, bypass signatures or run untrusted Java code. Missing optional module evidence is explicitly marked uninspected; the curated policy generator refuses an incomplete official input run.

```sh
python3 run_catalogue.py --binary /absolute/path/hopper-abi-contracts \
  --official /absolute/path/verified-official-api-cache \
  --javap /absolute/path/jdk-25/bin/javap \
  --horizon-sdk-dir /absolute/path/sdk-b7fad5b4222906033b3a3621924169e9256b1eee \
  --sunrise-sdk-dir /absolute/path/sdk-814d486a73389a36d02a4e5b1e04e43edd13a439 \
  --fixture-dir /absolute/path/fixtures-official \
  --fixture-dir /absolute/path/fixtures-cross-tick \
  --out /absolute/path/new-catalogue
python3 describe_contracts.py /absolute/path/new-catalogue /absolute/path/new-catalogue/contract-catalogue.json
```

Use the exact existing source, classfile, package and SDK locks. Both commands require a new output path. When rerunning another version, edit reviewed queries and rule decisions explicitly, keep original observations immutable, and perform independent actual API compilation and behavior checks before extending autoport admission. The evidence catalogue is not itself an admission rule.
