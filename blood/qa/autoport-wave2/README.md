# Official Java 25 ABI and dual-target key autoport QA

This continuation strengthens the first synthetic fixture proof without conflating it with a real published mod or gameplay. It verifies real API compatibility, registration and exact trace of the actual generated native packages, and catches version-specific false assumptions. The later HOTBAR and CROSSHAIR experiments are separate workstreams, not included.

## Verified compiler and original source API

- Downloaded OpenJDK 25.0.2 from the official [OpenJDK archive](https://jdk.java.net/archive/) and matched publisher SHA-256.
- Official Minecraft 26.3 and 26.4.1 client JARs matched Mojang's version manifest and client SHA-1 (respectively e877b6a07acd633fb3bb475002175cec036e7b87 and c51ee711a01fe08367403248f57ab6be85b372ac). The selected compile-time libraries were likewise checked against publisher hashes.
- Fabric Loader 0.20.1 and official Fabric API Maven releases 0.170.0+26.3 and 0.170.1+26.4.1 were fetched with exact declared module versions and publisher SHA-1s. See receipt JSON files. These official SDK/JAR binaries are **not redistributed**.
- Six synthetic Java cases were compiled with actual publisher API JARs on the mod compilation classpath. No recording doubles are present on that classpath. Real OpenJDK 25 classfiles have major version 69. The separately compiled recording host executes the exact original mod JAR bytes with narrow test doubles; the game itself is not launched.
- The two key source variants (one literal send and three ordered sends per consumed click) independently compiled for 26.3 and 26.4.1 with identical bytecode, JAR SHA-512 and source archive SHA-512 between versions. Exact MIT notice, metadata, class path, source path and recording trace are recorded. No fixture bundles test-double classes.

### Important migration corrections

Fabric migrated KeyBindingHelper.registerKeyBinding to KeyMappingHelper.registerKeyMapping ([official migration guide](https://github.com/FabricMC/fabric-docs/blob/main/versions/26.1.2/develop/porting/fabric-api.md)). In both actual pinned Fabric API JARs the modern method descriptor is (Lnet/minecraft/client/KeyMapping;)Lnet/minecraft/client/KeyMapping;.

Both actual target Minecraft clients expose InputConstants.Type.KEYBOARD (not KEYSYM) and SDL key scancodes KEY_A=4 through KEY_Z=29; KEY_O=18. The actual game library manifests no longer ship lwjgl-glfw. Do not certify old GLFW numeric O (79) as modern physical O. The fixture source uses InputConstants.KEY_O, and the emitted native target binds key.keyboard.o. Actual original bytecode compiled successfully against both targets. The old wave's key fixture was only a test-double source shape under the older API spelling; this wave supersedes its source-ABI claim.

Modern Fabric HUD also changed: 26.3 HudElement.extractRenderState(GuiGraphicsExtractor,DeltaTracker), whereas 26.4.1 HudElement.extractRenderState(GuiGraphicsExtractor) plus default update(DeltaTracker). Two armor-reference sources compiled against their actual game/API version and produced equal controlled rectangle traces; **that is not a complete Horizon port**. Horizon's health/armor/food/air rows occupy one aggregate layer; an insertion after Fabric ARMOR_BAR cannot be certified as identical to Horizon's post-player-health behavior. HUD complete-generation is outside this freeze.

## Actual native analysis and generated packages

The bounded Blood producer ran the six actual compiled synthetic JAR/source cases through local verified TLS with synthetic registry metadata, 30 requests, no external access during producer execution. All source hashes, classes, selected game, MIT notice and paths matched; unknown references were empty. The official ABI dependency fetches above are separate public downloads, not production transport results.

The generated key and three-send .hmod/.smod archives were produced by the actual certified native Blood generator. Independent QA included the exact entire src/lib.rs from each archive unchanged, compiled using Rust 1.99.1 with the official **signed prebuilt native SDK libraries**, and exercised the SDK's actual macro-generated hook factory, engine install_parts registration and real tick dispatcher, not replacement Rust-side API stubs. The actual registered owner autoport_fixture, local ID open, default key.keyboard.o, translation label key.autoport_fixture.open, category key.category.minecraft.misc, universal conflict context and no modifiers were checked. Sunrise uses its actual mapped-key handle call; Horizon uses its direct consume-click method. Recording client doubles observe no-player/has-player and queued input.

| Generated complete candidate | Horizon | Sunrise |
|---|---:|---:|
| Guarded tick chat (prior original guard fixture, exact archive) | 9/9 | 9/9 |
| Modern key / one send per click | 15/15 | 15/15 |
| Modern key / three sends per click | 25/25 | 25/25 |

All six compile and runtime exit codes were 0, stderr empty, 98 trace events exact. The key trace includes registration/default binding, two queued presses preserved while no player exists, then drained with an active player, no message on an empty queue, and exactly one or three ordered messages per each of three subsequent presses. The original source for both key variants was actually compiled against both official API versions, not decompiled or inferred. The exact guard archive's Horizon verification is now complete at this SDK-dispatch evidence level, superseding the earlier missing archive trace.

No real game launch, external game server, game UI/control menu integration, arbitrary Java behavior or unrestricted port completeness is asserted. The package remains a native Rust source artifact; stock target compiler/launcher package admission is a separate proof.

## Reproduce

From repository root, install pinned Blood and use the legitimate official SDK/toolchain workflow for target API JARs and signed native SDK slices. This directory records exact public URLs/checksums, not SDK contents. Stage publisher files in API_ROOT/<game>/... with the two receipt JSONs, game client named minecraft-client.jar, and loader/module JARs at receipt names. Do not bypass verifier checks or substitute a different SDK.

    python3 blood/qa/autoport-wave2/build_official_fixtures.py --api-root "$API_ROOT" --jdk /path/to/jdk-25.0.2 --out /tmp/official-fixtures
    python3 blood/qa/autoport-wave2/export_modern_fixtures.py --fixtures /tmp/official-fixtures --out /tmp/official-analyses --blood blood
    python3 blood/qa/autoport-wave2/signed_archive_trace.py --fixtures /tmp/official-fixtures --archives /path/to/actual/generated/key-archives --rustc /path/to/exact/rustc --horizon-slice /path/to/signed/horizon/x86_64-slice --sunrise-slice /path/to/signed/sunrise/x86_64-slice --out /tmp/key-archive-trace

Each driver uses fresh output paths. The modern_java_fixture_tests.blood file is the test-only loopback integration entry (skips when its four test environment variables are absent). Original source is authored in build_official_fixtures.py, whose JDK-produced fixture archive and classfiles are reconstructible. The official-compile-results.json, official-export-results.json, key-archive-results.json and guard-archive-results.json files record observed evidence. The APIs' licenses and copyrighted game artifacts remain in the private normal development cache; no game JAR, SDK binary or third-party source has been added to this overlay.
