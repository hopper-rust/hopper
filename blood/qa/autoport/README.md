# Java → Hopper Blood → target SDK: independent autoport QA

## What was tested

Baseline Hopper commit `bf37024966cb80af96c28e63aa41dca3a9b48804`, Blood 0.0.29, original synthetic Java source authored for QA. Both fixture classes are compiled by OpenJDK 21.0.13.1 using `jdk.compiler/com.sun.tools.javac.Main` and executed by the actual JVM against small recording doubles. The doubles use the exact verified relevant official JVM descriptors (including Fabric `Event.register(Object)`, Minecraft `Minecraft.player:LocalPlayer`, `Component.literal(String):MutableComponent`, and `LocalPlayer.sendSystemMessage(Component)`). They are **not the game or real Fabric runtime**. Neither recording doubles nor their compiled classes go in the fixture mod JAR. No decompilation, external repo access, redistribution of SDK source, or real third-party mod claim.

The two fixture names refer to distinct synthetic repository identities. A disposable local TLS server presents Modrinth/GitHub-shaped metadata and exact authored JAR/source bytes to the real bounded Blood transport and export pipeline. This uses the test-only loopback capability; the production curl path cannot change the server or CA. Synthetic Git refs and registry metadata are not independent internet publication evidence. Original JAR and source ZIP SHA-512s, classfile SHA-512s, both JVM traces and canonical MIT notice are reproducible. The JAR contains exactly one real compiler-produced `demo/Main.class`, `fabric.mod.json`, the MIT notice, and the manifest. The source archive contains exact Java, license, and matching original metadata.

| Scenario | Java trace | Horizon SDK actual hook | Sunrise SDK actual hook |
|---|---|---|---|
| Guarded client tick: no player → no effect; with player → literal client chat | 7 callback trace events, plus registration/key-count lines | Exact unchanged emitted Blood converter body, 7/7 | Exact unchanged body, real dispatcher, 7/7 |
| Registered key mapping: absent player leaves queued clicks; present player consumes 2 or 3; empty queue produces no messages | 11 callback trace events, plus registration/key lines | Exact unchanged emitted Blood converter body, real host, 11/11 | Official target-specific key-handle adaptation from pinned Rust `generate.rs::sunrise_keys`, real dispatcher/backend, 11/11 |

The key proof does **not** imply the base converter's Horizon key call is valid on Sunrise. The latter requires `host.mod_key_mapping(ID, "open").and_then(|k| k.consume_click(host)).unwrap_or(false)` and separately verified registration/manifest. These are bounded recording-double traces, not in-game interaction, hotkey conflict-context, GUI, or publication tests.

The exact owner-generated guard `.smod` (SHA-256 `4b128598d74d51dea48a941964554ffbac804a2b682ca00a18f2406986d84c51`) was independently exercised as an unmodified `src/lib.rs` from the actual archive. The official signed Sunrise SDK macro factory generated exactly one ClientTickPost subscription; the real SDK dispatcher ran it and matched the full JVM trace, including registration/key count, **9/9**. Original MIT notice is identical. SDK pin `814d486a73389a36d02a4e5b1e04e43edd13a439`, Rust 1.99.1. This is separate from the stock tool's native package build/admission checks.

Horizon pinned SDK `b7fad5b4222906033b3a3621924169e9256b1eee` (Minecraft 26.4.1) compiled and executed both original emitted hook bodies with its genuine host/hook traits and subscription macro. The owner-generated guard `.hmod` archive SHA-256 is `e8b8596a806ddd4b2b6ba3a53e5961f062fc4d957b382e034917d0cd3cdc103c`; the exact whole-archive trace was not repeated in this independent QA run due to the concurrent official Horizon toolchain build and shared Cargo cache rebuild. Its source hook body is the same observed converter output. Do not confuse that with the successful earlier whole SDK hook-body test or the separate official package tool build. There is no generated installable key fixture claim here.

Actual native Blood exporter: one native loopback test passed, all 4 target-specific archives matched original source bytes, SHA-512, MIT, exact game, class count and selected source path, with no unknown Java references in the static report. Guard mappings include direct tick + literal chat and explicitly partial player/event registration mappings; key adds partial registration/input type mappings. Static classification alone does not prove validity.

## Why converter counters cannot certify completeness

The native tree-sitter Java AST adapter was independently used to parse all fixture source bytes. The complete exact admitted shape accounted for every node/edge and all non-whitespace bytes: 145 AST nodes in guard, 278 in key. The audit cross-checks all original JAR/source entries, exact independently compiled class hash, exact MIT, source metadata and known loader dependencies. This is an independent **test certificate** for exact authored fixture shapes, not a production verifier or generalized Java acceptance.

19 adversarial source variants were rejected. **16 looked clean** to the pre-existing converter's counters (equal converted/statements, kept=0, no warnings/known TODO and no reported class remainder). Examples include unused imports, added annotations, extra methods, constructor, eager static/instance initializer, field, extra/nested class, additional source unit, an initializer-side effect before or after registration, duplicate key registration, extra interface, or Java overflow arithmetic. For these examples do not accept code merely because a bounded converter says there are no leftover statements, or because its Rust output compiles. Unsupported or unaccounted Java input must prevent a complete artifact.

A production completeness gate needs:

1. Independently verified original JAR/source digests, lawful license and exact ref/loader/game metadata; source archive matches both executable class inventory and original resource/dependency inventory. A trusted source ZIP hash is not evidence of correspondence to another binary: certify exact original class bytes or verified symbolic bytecode semantics and invokedynamic/bootstrap targets.
2. Whole-source AST accounting: every production compilation unit, package, import, annotation, class and member declaration, static/instance field and initializer, constructors, methods, event registrations, control-flow exits and executable expressions must be admitted or explicitly replaced by a recorded equivalent. Comments may be intentionally skipped; ignored executable bytes may not. Additional resource files, metadata entrypoints, mixins, dependencies or nested binaries must be accounted for or rejected.
3. Target-specific coverage: source operations and registrations mapped to the actual pinned target SDK API; source order/branching/state effects preserved; no TODO/kept/unknown/unverified mapping or target-only missing API. A shared Horizon hook is not automatically valid on Sunrise.
4. Code generation binds proof to exact emitted bytes, original notices and target manifest. Verify actual package admission, requested Rust toolchain build, and independently observed behavior. Record evidence levels separately: source shape, JAR match, generated source, package admission, SDK compile, recording-double runtime, real gameplay.
5. A complete flag is meaningful only for the admitted scope and target, not for arbitrary mods. Never treat compilation, a static library mapping, a synthetic JAR fixture, or test doubles as proof of general mod/game equivalence.

## Reproduction

This directory contains all authored test sources, driver scripts, and saved evidence. It contains no third-party runtime binaries or game SDK source. The fixture and source archives are generated locally. Use the pinned Blood and target SDK tools already obtained by the respective official toolchain workflow, and the native Java AST parser binary from the repository's parser package.

```sh
# From the repository root. Use distinct fresh output directories.
python3 blood/qa/autoport/create_fixtures.py --out /tmp/autoport-fixtures
python3 blood/qa/autoport/loopback_export.py --fixtures /tmp/autoport-fixtures \
  --out /tmp/autoport-analyses --blood blood
python3 blood/qa/autoport/coverage_audit.py --parser /path/to/hopper-java-ast \
  --converter /path/to/hopper-converter --fixtures /tmp/autoport-fixtures \
  --out /tmp/coverage-audit.json

# Use existing disk-backed Cargo home/target cache, one build job.
CARGO_BUILD_JOBS=1 python3 blood/qa/autoport/horizon_trace.py \
  --fixtures /tmp/autoport-fixtures --converter /path/to/hopper-converter \
  --sdk /path/to/horizon-mod-api --cargo /path/to/cargo \
  --out /tmp/horizon-trace

# Signed native Sunrise SDK prebuilt slice and exact Rust toolchain must come
# from the official SDK release tooling. This does not download or bypass it.
python3 blood/qa/autoport/sunrise_trace.py \
  --fixtures /tmp/autoport-fixtures --converter /path/to/hopper-converter \
  --slice /path/to/api-slices/x86_64-unknown-linux-gnu --rustc /path/to/rustc \
  --out /tmp/sunrise-trace

python3 blood/qa/autoport/archive_trace.py --only sunrise \
  --jvm-manifest /tmp/autoport-fixtures/guard/manifest.json \
  --hmod /path/to/actual/generated.hmod --smod /path/to/actual/generated.smod \
  --horizon-sdk /path/to/horizon-mod-api --cargo /path/to/cargo \
  --sunrise-slice /path/to/api-slices/x86_64-unknown-linux-gnu \
  --sunrise-rustc /path/to/rustc --out /tmp/archive-trace
```

Evidence files: `fixture-manifests.json`, `loopback-export-results.json`, `coverage-audit-results.json`, `horizon-hook-results.json`, `sunrise-hook-results.json`, and `archive-sunrise-results.json`. Absolute SDK and scratch paths in saved reports describe the observed run, not a requirement to redistribute those files.

No actual public Java release was selected in this bounded first end-to-end proof; the source/class identity is the original authored and compiled synthetic fixture. A real open-licensed published mod needs independent original source, published JAR, exact license/ref and broader admitted structure. A source-only archive and executable mod gameplay are distinct outcomes; neither is asserted beyond the evidence above.
