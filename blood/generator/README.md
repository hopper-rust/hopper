# Hopper generator in Blood 0.0.29

## Scope of the port

New: [Complete-only certified Java guarded-chat source autoport](AUTOPORT.md), with Horizon/Sunrise source candidates, actual converter bodies, and independent whole-source/JVM bytecode admission. The [certified modern Fabric SDL keyboard profile](AUTOPORT-KEY.md) adds exact key registration and guarded click-drain behavior via independent native AST coverage.

This package partially ports Hopper's `core/src/generate.rs` and `core/src/port.rs`. Blood generates files; Rust and the Horizon/Sunrise tooling **are retained for native mods**. Empty handlers are not represented as working mods.

- `generate.blood`: identifiers (horizon_id, key_id, assign_key_ids), TOML escaping, content/native manifests and Cargo.toml, build pins, path and collision checks.
- `pack.blood`: bounded deterministic ZIP32 Store (CRC-32, ASCII paths, ordinary files with 0644 permissions; 4096 files, 16 MiB per file, 64 MiB of content), a demonstration block, Rust starter ZIPs, and non-overwriting publication by hard-linking a fully written staging file. Verified on Linux; other operating systems need separate testing.
- `port.blood`: normalization of commented language JSON, Java source filename to JAR class matching, and limited migration of explicitly selected shaped recipes. It compares the JAR SHA-512 against a trusted published hash supplied by the caller; checks Fabric metadata; rejects class files, nested JARs, native binaries, mixins and unexpected dependencies; and requires MIT with the original license notice. Original JSON and licenses are preserved byte for byte. SHA-512 is used to verify a public artifact, not as a production security claim. Only explicitly allowlisted known vanilla IDs are supported, without tags, custom serializers, arbitrary components or foreign namespaces.
- `starter` creates only a .zip containing a clearly labeled INCOMPLETE Rust project and signatures from a hook table. It is not a .hmod/.smod, has not been compiled against the native SDK, does not implement the original mod's behavior and is not ready to install.

Not fully ported: Modrinth discovery and retrieval, Java source/branch selection and provenance resolution from port.rs; full resource collection and [[jar]] modes, adaptation of every hook/part, registrations, settings, variables, converted blocks and Java source from generate.rs. This does not support every Java mod or game version. The certified guarded-chat native source candidate route now also emits .smod for the pinned Sunrise SDK. It requires stock SDK compilation and package checks; see [Certified autoport](AUTOPORT.md). No gameplay test is claimed.

## Package format

Pinned Horizon SDK, Minecraft 26.4.1, commit b7fad5b4222906033b3a3621924169e9256b1eee:
- [Content starter](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/docs/modding/src/start/first-content-mod.md)
- [Manifest/package](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/docs/modding/src/reference/manifest.md)
- [Content rules](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/docs/modding/src/how-to/content-mods.md)
- [Package admission source](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/crates/horizon-mod-package/src/manifest.rs), [Content](https://github.com/horizon-rust/horizon/blob/b7fad5b4222906033b3a3621924169e9256b1eee/crates/horizon-mod-package/src/content.rs).

A content-only .hmod is a ZIP with horizon-mod.toml **at the root** and files under assets/... and data/.... There is no [native], Cargo.toml, mod.wasm or source code. By contrast, a Hopper source-project ZIP wraps the project in its ID directory.

## Build

Use the shared Blood workspace with neighboring classfile (hopper.limits) and metadata (hopper_metadata.license) packages and compiler 0.0.29. The root workspace.blood declares members and the toolchain. The generator/package.blood local dependencies are ../classfile and ../metadata; the first-party zip package is pinned via .Blood. The binary entry point is generator.main.

```sh
blood pkg lock
blood check generator --offline
blood test generator/generate_tests.blood --offline --engine vm
blood test generator/generate_tests.blood --offline --engine native
blood build generator.main -o ./hopper-generator --offline
```

Verified on Linux x86-64 with Clang 19 and Blood 0.0.29: 11/11 VM tests, 11/11 native tests, build and binary execution.

### 1. Original demonstration

```sh
./hopper-generator demo hopper_calcite "Hopper Glowing Calcite" hopper_calcite.hmod
```

This example adds hopper_calcite:glowing_calcite, a block declaration, blockstates/model/item, language data, loot, a shapeless recipe (calcite + glowstone dust) and a pickaxe tag. It is an original demonstration, not a converted third-party mod. Its structure follows the documented content API and uses references to vanilla textures. Includes the Hopper MIT notice.

SHA-256: b915de10f14b812745ca7d3e7cfdc146e20d1560861d6b133826279825164a43.

### 2. Real MIT mod, partial port

Craftable Items, BadutZY, 1.9.0 (Modrinth lists 26.3–26.4.1), [project page](https://modrinth.com/mod/craftable-items-mod), [official JAR](https://cdn.modrinth.com/data/5UBsskoI/versions/iiOKh7b4/craftable-items-1.9.0.jar). Verified the MIT project license, original LICENSE.txt (Copyright 2026 BadutZY), SHA-512 and absence of Java classes. The original contains 125 functional recipes. **4/125** were ported byte for byte: saddle, enchanted_golden_apple, totem_of_undying and trident; the remaining 121 were deliberately excluded.

```sh
./hopper-generator recipes craftable-items-1.9.0.jar \
  1c42ff7e69cfa7b589b0a5bb6a0591cb2e94929fb40d6bc5b250b23bb03a73a3b12a2161b88e06102cb671359a739a5b4b5e54953fe7c78a497904896e68e2f3 \
  "Craftable Items by BadutZY" \
  https://modrinth.com/mod/craftable-items-mod \
  craftable_items_recipe_subset.hmod \
  data/craftable_items/recipe/saddle.json \
  data/craftable_items/recipe/enchanted_golden_apple.json \
  data/craftable_items/recipe/totem_of_undying.json \
  data/craftable_items/recipe/trident.json
```

SHA-256: c0d5ae7fe4907312d57f3004af099ba8f09df5ff115ed4922786ec5d8bbd0c01.

### 3. Real MIT mod, complete functional data payload

Classic Notch Apple Recipe, levls, MIT, publication 1.0.0+26.2 (fabric.mod.json version 1.0.0), [project page](https://modrinth.com/mod/classic-notch-apple-recipe), [official JAR](https://cdn.modrinth.com/data/htlRe60h/versions/K4FTGkda/classic-notch-apple-recipe-1.0.0%2Bmc26.2-26.3.jar). Modrinth lists 26.2 and 26.3; metadata specifies Minecraft >=26.2. Running it on Horizon 26.4.1 has not been tested.

The original has nine regular files: the single data/classic_notch_apple_recipe/recipe/enchanted_golden_apple.json recipe (eight gold blocks + an apple), icon.png, pack.png (identical bytes), LICENSE (Copyright 2024–2026 levls), and five Java/pack metadata files. The port preserves the **complete original data/asset payload (1/1 recipe)**, identical icon and LICENSE; the loader metadata is replaced with a Horizon manifest. No Java code exists and no custom logic is simulated. This is not a claim of in-game testing.

```sh
./hopper-generator recipes classic-notch-apple.jar \
  e5b510b56664e461a11e14f306e829089448846e0e388767c996276426208d46954420dfee885720719aa68f2923bb60c9bc1ab681c6a178b8b4351e0fe54b23 \
  "Classic Notch Apple Recipe by levls" \
  https://modrinth.com/mod/classic-notch-apple-recipe \
  classic_notch_apple_recipe.hmod \
  data/classic_notch_apple_recipe/recipe/enchanted_golden_apple.json
```

SHA-256: 244b574eb01abf3939584d0cf610824de2877e45fdd102eeb2811d71af9dbe0d.

### 4. Native starter — not an installable mod

```sh
./hopper-generator starter hopper_stub "Starter demo" horizon 26.4.1 b7fad5b4222906033b3a3621924169e9256b1eee 4b21053b491513f3991272cca1898e39889de06c ../core/data/hooks.txt starter.zip
```

No original third-party mod source files are copied. The raw upstream hook table is processed and included as a reference list in PORTING.md, without mapping hooks to a specific mod. The project is marked INCOMPLETE. Implement the actual Rust logic, obtain necessary rights and the exact SDK, then run cargo horizon-mod check/build or cargo sunrise-mod check/build and test in game.

## Verification

1. All three final .hmod files were validated using the unmodified official Horizon API: Rust 1.101.0, horizon-mod-package crate at pinned Horizon b7fad5b..., calling Package::read and Content::read. PASS: classic_notch_apple_recipe 1 resource/0 blocks; craftable_items 4/0; hopper_calcite 8/1.
2. Python's standard library verified CRC, no duplicate or case-colliding entries, no unsafe file modes, a parseable root TOML manifest and JSON files, no native/Wasm/Cargo payload, byte-identical MIT notices, four selected and one complete recipe byte-identical to the source JARs, and an identical levls icon. Repeated output to an existing path was refused without altering the original SHA; an incorrect JAR SHA-512 did not produce a .hmod. The English localization was generated again and checked through admission, CRC and byte-for-byte comparison of all files except manifest.
3. These checks are not gameplay tests, registry/publishing checks or complete Hopper parity. No mod was published; original JARs and remote repositories were not changed. Installation and gameplay testing on a suitable build remain to be done.

`blood lint generator` exits 0 after wiring four helper functions to CLI commands, with advice only (adjacent string arguments and best-effort cleanup of the owned temporary file on failure). Check, VM/native 11/11, build and binary execution were repeated.

### Helper CLI commands

```sh
./hopper-generator normalize-id 'Hopper-TEST ✨'  # hopper_test
./hopper-generator key-ids key.demo.a-b key.demo.a.b key.demo.a_b_2
./hopper-generator source-match src/main/java/pkg/Demo.java pkg/Demo pkg/Another
./hopper-generator normalize-lang input.txt output.json
```

The first command retains Hopper's identifier normalization algorithm, the second allocates IDs without collisions and prints JSON, the third reports true/false for whether a Java file matches a known class, and the fourth removes comments and permitted Minecraft-specific deviations from language JSON (no output is produced if the result is invalid). All four were verified by executing the binary.

## Phase 3: complete recipe-only and real native source routes

The optional Blood-first native logic examples used by the `native-pulse`, `native-zoom`, `native-replay` and `native-wand` commands are maintained in the [source fork examples](https://github.com/kwent1/hopper-blood/tree/2dd820672312781c1e6b5cc9ba337daf54ed6385/examples). The relative `../../examples/` commands below are run from that checkout; the experimental integration does not import those independent example projects.

The earlier partial recipe command remains available. The new full route inventories every regular original file, refuses omitted functional payloads, checks Fabric and secondary Forge/NeoForge/Quilt metadata, vanilla version constraints and recognized complete MIT notices, and emits only admitted modern shaped or shapeless vanilla recipes. It uses an identifier-only catalog generated from official vanilla client 26.4.1 (pinned SHA-1 c51ee711a01fe08367403248f57ab6be85b372ac), and the first-party Blood image package for bounded icon resizing. Static item-model and tag presence are evidence, not a claim of runtime registry verification. Oversized icons are resized to fit the actual Horizon 512×512 and 256 KiB requirements. No unrecognized content is silently skipped.

    hopper-generator recipes-all SOURCE.jar TRUSTED_SHA512 "Original author credit" https://modrinth.com/mod/PROJECT output.hmod
    hopper-generator native-pulse blood_pulse "Blood Pulse" ../../examples/blood-native/logic/pulse.blood ../../LICENSE blood_pulse.hmod

The first command converted all 125 original Craftable Items recipes and Classic Notch Apple's one recipe, with byte-identical data and original MIT notice. Both passed official Package::read and Content::read. The second emitted a conventional native Rust-only .hmod source archive using the previously tested Blood pulse translator and exact pinned SDK adapter; official Package::read and native Bundle::read passed. It is not a precompiled binary or gameplay-tested mod. See [the artifact evidence](../artifacts/phase3-generator/README.md). Generator check, VM and native tests passed (16/16 each). Toolchain and image dependency are pinned in the workspace lockfile.

### Typed Blood logic to conventional Rust native source

The bounded typed translator accepts a namespace and one or more public scalar functions with explicit u32, f32 and bool parameter/result types, explicitly typed immutable local bindings, parentheses, conditionals with same-type branches, comparisons, short-circuit booleans, and limited arithmetic/math intrinsics. Integer arithmetic emits explicit checked operations, independent of Rust debug/release mode. It does not embed raw Rust or arbitrary external calls; rejects unrecognized input before writing anything. This does not implement the full Blood language: no user-function calls, loops, arrays, mutation, methods, ownership/borrowing, effects/failures, imports or SDK hooks. Floating-point special values, signed zero, every intrinsic edge case and cross-architecture bit equality are outside the measured proof. The actual Zoom finite positive game-domain proof is documented below.

    hopper-generator typed-rust SOURCE.blood OUTPUT.rs
    hopper-generator native-zoom ../../examples/blood-native-zoom/logic/zoom_logic.blood generator/zoom-template zoom_blood_native.hmod

The native Zoom command emits a source-only native archive with the original MIT Horizon Zoom v3.1.0 host adapter, replacing exactly three scalar expressions with generated Rust. Template source/icon/translation/license are SHA-256 pinned. No host API is invented. See the [example and reproducible differential](../../examples/blood-native-zoom/README.md). Native package admission and Rust SDK compilation/tests pass. Generator check and tests 18/18 on both engines. No game launch, publication or compiled .hmod is claimed.

### Extended typed emitter and actual Replay Studio path algorithm

The next version extends the bounded subset to f64/u64 and one-dimensional fixed arrays `[scalar; N]` for N=1..32. It parses typed homogeneous array literals, checked indexing with unsigned indices, assignment to previously declared local values (including array elements), calls to earlier declared typed functions, and literal u64 half-open `for` ranges restricted to 0..32. Function calls are type checked, array element types and lengths are enforced, and unsigned arithmetic uses checked Rust operations. It still does not support dynamic loops, recursion, forward function calls, nested/dynamic arrays, mutable references/parameters, arbitrary calls, language effects or other general Blood syntax. Bounds traps and finite numeric domain are preserved for tested use; special floating-point domains and all possible programs are not claimed equivalent. It parses and emits only supported tokens. Existing Zoom package is byte-identical after upgrade.

    hopper-generator native-replay ../../examples/blood-native-replay/logic/replay_native_logic.blood generator/replay-template replay_studio_blood_native.hmod

This emits the original pinned MIT Replay Studio host adapter with the seven-channel interpolation interior (Hermite curve, angular short-turn unwrapping and pitch/FOV clamps) generated from three canonical typed Blood functions, using array indexing, local mutations, a seven-iteration loop and typed calls. Endpoint behavior, timeline search, UI, commands, settings, camera rotations/frustum, serialization and other original mod logic remain Rust. Every upstream template file used is integrity-pinned. Actual official Rust Package::read and native Bundle::read admit the archive; extracted source builds against exact pinned Horizon SDK with all 37 original full-mod tests passing. Native Blood and generated Rust match original Rust on all 100,003 rows × 7 values. Generator check, 20/20 VM and native tests; canonical 3/3 each, actual original/patch spline tests 17/17. No compiled launcher/runtime load or gameplay test. See [reproducible example](../../examples/blood-native-replay/README.md).

### Signed integer geometry and real Building Wand native package

The typed emitter now also accepts i64 and fixed arrays of i64, checked signed addition/subtraction/multiplication/division/remainder and checked unary negation, exact whitelisted i64/u64 conversions to the other 64-bit integer type or f64, i64 unsigned_abs, i64/u64 saturating_mul and std.num.min/max on those types. Native and VM tests verify signed truncating division, sign-bit casts, saturation and rejection of out-of-range literals/wrong intrinsic types. Token budget is explicitly bounded to 2048 (source 8192 bytes). Existing emitted Zoom and Replay packages are byte-identical to earlier artifacts. General structures, dynamic collections, dynamic loops, arbitrary casts, recursive functions and arbitrary SDK methods still are not supported.

    hopper-generator native-wand ../../examples/blood-native-building-wand/logic/building_wand_logic.blood generator/wand-template building_wand_blood_native.hmod

The exact MIT upstream Building Wand v0.1.1 full subtree at gutirodrii/horizon-mods-src ea186c6002434752e39092af2c33599f554382a1 contains all 8 original assets/data files. Nine typed Blood functions implement shape counts/axes, line rounding, indexed point geometry for all four modes, resize extents and block-center reach checks. Rust retains the original Shape API, guarded Vec allocation/enumeration, enum conversion, all host SDK hooks, inventory material/authorization and placement logic, settings/UI and network. Geometry kernel expects i32-domain coordinates widened to i64 and the trusted adapter enforces MAX_SHAPE=50,000 before indexed enumeration. Original i32 resize conversion behavior preserved. All emitted template files integrity-pinned and actual modified adapter bytes checked; original data, PNG, language JSON, README and MIT preserved exactly. Official Rust Package::read, native Bundle::read and Content::read accept the archive; one item and one creative tab, 8 resources. Exact extracted SDK package 46/46 tests and locked build pass; canonical 4/4 both engines, generator 22/22 both engines; 10,003 shapes + 210,790 ordered point/range rows byte-identical original Rust/generated Rust/native Blood. A tampered template produced no output, existing package not overwritten. Source-only, no launcher or gameplay verification. [Reproducible example](../../examples/blood-native-building-wand/README.md).

## Verified analysis export -> automatic bounded resource port

The actual native generator now consumes the `hopper.network` analysis ZIP format without trusting its self-asserted digest. The caller must provide the original published JAR and independently obtained expected SHA-512 (e.g. trusted official Modrinth publication metadata), exact project URL, and a new output base. Never pass only a local computed hash as proof of official provenance. The consumer independently recomputes original SHA-512, verifies exact resource and root notice bytes against it, checks complete declared archive coverage and source path collisions, public canonical MIT original/project license, verified static analysis, consistent Fabric id/version and official target game 26.4.1. No optional source files are copied or executed; source license assertions in the index are not authority. The existing external-JAR original table in the analysis remains the upstream reference, not permission to copy arbitrary resources.

    hopper-generator export-port ANALYSIS.zip ORIGINAL.jar TRUSTED_SHA512 https://modrinth.com/mod/PROJECT output-base

The result is exactly one of:

- `output-base.hmod`: complete **supported** original content inventory, all functional assets/data files retained byte-for-byte; the original Fabric metadata is included verbatim in NOTICE-Port.txt for authors/contributors and attribution, and the original semantic three-part numeric version is preserved. Root MIT notice is retained, loader metadata is replaced by the actual Horizon manifest, original icon may be resized to official limits (not silently omitted). Official package admission and gameplay verification are separate.
- `output-base.starter.zip`: explicitly incomplete Rust scaffold with PORTING.md listing the unsupported behavior/reasons and missing Java APIs/mixins from the supplied static analysis. No copied original Java/code/resource payload or invented host implementations; empty SDK hook implementation. Not installable and not a .hmod/.smod. Unsupported but verified source produces this fallback, even though exit status is success. Check the returned suffix. Untrusted/malformed/mismatched source/export/digest/license produces no artifact and nonzero exit. Refuses if either destination already exists; the generator never overwrites an existing candidate or pairs a stale .hmod with a new starter.

Supported resource family mappings (pinned Horizon b7fad5b4222906033b3a3621924169e9256b1eee and game 26.4.1): own namespace modern shaped/shapeless vanilla recipes (previous pinned catalog); own language JSON flat unique string mapping with valid locale name; own static PNG textures (CRC/header/chunk/size/decoded pixels checked, 2048 per axis and 4M pixels cap, no APNG/unknown metadata animation); own item model JSON with explicit minecraft:item/generated or handheld parent and contiguous layer0..layer4 own texture references to present verified resources; allowed vanilla flat item-definition overrides with minecraft:model and resolved own item-model reference plus validated vanilla item ID. Namespace, path and reference validation are explicit; arbitrary block models, custom item/registry definitions, tags, functions, shaders, sounds, animations, Java API/host code and all other resource families are unsupported here. No omissions permitted. Mixed resource/data pack metadata must include both pinned resource format 104.0 and data format 129.0, as recorded in the verified official client version.json; preserves client/server/both metadata subject to supported family compatibility. Only non-private MIT with recognized complete original notice supported, Fabric identity plus previously verified secondary metadata, static analysis must prove code/mixin-free and publication list target game. Other target versions or Sunrise are not claimed.

### Actual end-to-end evidence

The native network transport exported two actual verified analysis ZIPs through loopback TLS with official-shaped mocked project/version metadata: an original synthetic five-family fixture (recipe/language/PNG/model/vanilla item-definition), and the real public MIT Craftable Items 1.9.0 publication JAR with independently verified Modrinth SHA-512. Both consumed through the actual CLI, official pinned Rust Package::read and Content::read PASS, all 5/5 and 125/125 assets/data exact, MIT notice and original Fabric metadata exact, original versions 1.0.0 and 1.9.0 and authors. Direct compiled original Hopper Rust original.rs selected whole original JAR and produced **exact external-JAR manifest and README snippets** for both exports; the Rust generator intentionally references the JAR rather than copying it, so this is selection/reference parity, not a claim of byte-identical generated package formats. Seven further synthetic admissible-but-unsupported input variants produced starters only (missing model ref, unsupported function, bad PNG, trailing PNG, wrong resource format, wrong published game, Java missing API); nine tampered/provenance/path variants refused entirely, no output. All previous complete recipe and three real native source example packages regenerated byte-identical. Generator check and all 26/26 tests pass on both VM/native. No new package dependencies or grants. Evidence and portable scripts in proof/; see [proof guide](proof/README.md). No game launch or tested runtime behavior.

## Expanded resource codecs, explicit Registry declarations and opt-in verified Java source starter

The generic `export-port` route now extends the exact supported set without altering prior explicit recipe commands or native examples. New modern built-in vanilla codecs: smelting, blasting, smoking, campfire cooking (finite bounded experience, positive bounded ticks and valid category), stonecutting, smithing transform and crafting transmute, in addition to shaped/shapeless. All ingredients are simple item or tag strings; result is an explicit id/count stack. Foreign/custom serializers, component patches, brewing, dynamic logic and arbitrary schemas remain refused. Custom result count cannot exceed the verified declared stack size (and the existing 64-result cap). The 26.4.1 official client SHA-1 `c51ee711a01fe08367403248f57ab6be85b372ac` yielded a new identifier-only catalog (1,313 blockstate IDs, 314 nonempty recursively verified block tags, 4,010 texture IDs); no original vanilla assets or models are shipped. Static catalog evidence is not an exhaustive live registry proof.

Own plus official shared `minecraft`/`c` item and block tags are supported when all required IDs and nested tags resolve to actual verified registry declaration files or pinned vanilla identifiers. `replace=true`, unknown IDs even if optional, duplicate values and local cycles/depth>64 are refused. Own item-model layer textures may reference verified pinned vanilla texture IDs as well as present own PNGs. The explicit `data/<id>/horizon/item` and `horizon/block` schemas support a conservative set of known inert vanilla templates and bounded property overrides, only when those registry files actually exist in the original JAR. No Java-created item/block inferred from model names. Each item/block has explicit own item definition and English name, each ordinary item-bearing cube block a single empty-key variant blockstate, `minecraft:block/cube_all` model with resolved texture, simple self-drop loot (optional survives-explosion condition). Horizon own item/block registry, asset paths and reference graph checked; client-only metadata cannot declare registries. Arbitrary interactive templates, stateful/multipart blocks, custom codecs/models, arbitrary loot, dynamic context functions and additional namespaces are unsupported. Whole original payload required; if any unsupported mapping, only INCOMPLETE starter. Prior actual real Craftable Items and prior mixed resource outputs are byte-for-byte unchanged under the extended verifier.

Actual native producer loopback returned 24 original-resource synthetic fixture, with nine recipe types, nested shared/own tags, one actual custom item and one custom block, original PNG and explicit vanilla texture reference. Native generator emitted standard complete data-only archive, 24/24 original resource bytes exact. Official pinned Rust Package::read + Content::read + its actual offline `content::references::check` PASS: one item, one block, zero errors/zero warnings. Ten negative graph/codec/registry-reference cases produced only incomplete starters. Direct compiled original Hopper Rust original.rs external-JAR manifest and README exactly match actual native exporter. No game launch or runtime-loaded gameplay claimed. New synthetic fixture is original proof material, not a real public mod; additional public candidate inventory/license audit is in proof/README.md. Actual prior public MIT Craftable Items re-admitted 125/125 and remains real evidence.

### Verified Java source starter (explicit opt-in)

    hopper-generator export-port-source ANALYSIS.zip ORIGINAL.jar TRUSTED_JAR_SHA512 SOURCE_MODRINTH_URL SOURCE.zip TRUSTED_SOURCE_SHA512 TRUSTED_SOURCE_GITHUB_URL OUTPUT_BASE

This separate CLI produces **only** `OUTPUT_BASE.starter.zip` for a verified but unsupported code-bearing input, or refuses. All ordinary export/JAR checks still apply. The source archive and exact GitHub repository URL must be independently provided/verified by caller; do not treat a locally computed digest or index's asserted license/ref as publication authority. It checks trusted archive SHA-512, canonical root MIT license, source notice inventory and exact selected Java bytes against both the supplied analysis export and independently supplied source ZIP, portable one-root source paths and selected paths matching original JAR outer class names. The class-name match is path-level evidence, not an assertion the source semantically compiles to the original class bytes. Original source exporter reference name is recorded with its limitation. Source paths can have literal `$` (inner-class names), interior spaces and other portable original-source characters, but input paths never extracted; traversal, file-directory/case collisions and symlink types refused. Selected source cap 256 files, 1 MiB each, combined 8 MiB, 4 MiB converter-output budget; source ZIP 64 MiB/4096 entries. Sources remain private inputs and are not copied as `.java` files into project.

The actual local pure `converter.convert(files)` is invoked (new local path dependency `../converter`; no external dependency lock/grant changes), and its `complete:false` output is retained as inert `CONVERSION-REPORT.json`, with proposed hook groups, warning and missing API TODOs in PORTING.md; exact source MIT notices and independently trusted source SHA are recorded. **No arbitrary generated Rust fragments are compiled or installed.** The starter's Rust SDK hook adapter remains an empty, labeled implementation; no `.hmod`, no dynamic behavior, no new guessed host calls. Synthetic source proof used actual selected Java source: two statements, one converted, `client_tick_post` proposed, complete=false, no `.java` files or unverified fragments in compiled Rust. Six source SHA/URL/byte/notice/file/class mismatch cases refused no artifact. This matches parent's safe generic converter workflow; true full Rust implementation requires review and pinned SDK/game validation.

Final sixth-wave generator check and **30/30** tests pass in both VM/native engines (one compiler worker). Earlier explicit recipe+Zoom/Replay/Wand native source outputs and previous actual-export candidate hashes unchanged. [Proof guide](proof/README.md).
