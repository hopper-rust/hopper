# Cross-file client tick, HUD refusal, and real published Java source QA

## Certified owned static reference

The original two-class synthetic Fabric profile is a final ClientModInitializer, with an exact initializer registration of ClientTickEvents.END_CLIENT_TICK.register(Helper::tick), importing its owned demo.util.Helper. The unique public static helper accepts the actual Minecraft client, returns if client.player is null, then displays one literal text line. No other source logic is omitted.

OpenJDK 25 compiled both original classes against the actual checksum-verified publisher API JARs separately for Minecraft 26.3 and 26.4.1. Both original archive and source ZIP byte hashes are identical across versions. The original JAR SHA-512 is 893d44d0d3d799c5be86a2be81711b8b3152f61dc394efbb195794ddec3e3e5091043fb23f2314e682f95630d0fed33e472c29f34628f6f84cd8dc91c0f53cf6; the source ZIP SHA-512 is 60369da11c7829559e9d4c052eb36579df833fcf5ea719b900e07709a4c757a41f259c7476f58c1d6e0a2fa5221df2a435ab9e993588e8775e05c9e708d8e0ea.

The packaged original contains exactly two actual JDK-produced classfiles and the original canonical MIT/metadata, not the recording doubles. Both source units are selected through the actual native TLS-loopback exporter, class count 2 and unknown references empty. The original JVM executes the exact packaged classes against separate narrow recording doubles.

Independently executing the exact unchanged src/lib.rs of each actual certified raw native generated archive with official signed SDK macro factory, actual engine registrar and tick dispatcher gave **9/9 full original JVM trace events on each target**, compile/runtime exit 0. Actual raw source candidate hashes:
- Horizon d8e762a5a49ecb8dd822f9a7231fa414089aef880818f62bd005e3891542a8d0
- Sunrise 272d14a381c43a4fc20b79c7e9c68f1a800e89295ec7b1b16e4688b41134c49f

This is evidence of the admitted behavior and owned method-reference resolution, not arbitrary cross-file Java or real game execution.

## HUD: structural support is not visual-semantic equivalence

Actual official 26.3 Fabric HudElement has a two-parameter SAM, GuiGraphicsExtractor and DeltaTracker; 26.4.1 has one GuiGraphicsExtractor and a default update(DeltaTracker). The per-game actual source method references compiled against those exact separate API JARs.

ARMOR_BAR and HOTBAR attach-relative fixtures were successfully JVM-compiled and recorded, but are not complete cross-target profile claims. The Horizon implementation has a combined player-health/armor/food/air draw pass and draws hotbar at a different point from the original 26.4.1 Fabric status order. Fabric attached elements inherit the anchor's Hud.isHidden render condition; Sunrise's ordinary layer dispatcher can run while original paint is hidden. A suffix-matching post hook alone cannot establish preservation of a named Fabric custom layer, insertion identity, exact order, or visibility. The owner-scoped CROSSHAIR fixtures compiled and traced visible, visible original-paint skipped, and hidden recording cases; current actual certified generator refuses them rather than silently making a complete HUD claim. This negative evidence remains useful for developing the proper SDK registration/visibility mapping.

## Real public release: Veltium, explicit safe refusal

A real published mod was independently examined, not decompiled. [Veltium on Modrinth](https://modrinth.com/mod/veltium), project license MIT, [public repository](https://github.com/m5120/Veltium), MIT. Exact original published 26.3 version 0.1.22+26.3 and 26.4.1 version 0.1.23+26.4 were matched to immutable source tag commits respectively 8ca0c9add86b373e2fc0a1b4335955a694769ecf and e652225ce5679eeb95180887d301adc475095332. Published JAR SHA-512s and exact source archive SHA-512s, source/archive URLs and class/file inventories are in real-veltium-audit-results.json. Original JAR and source MIT notices match after line-ending normalization, not byte-for-byte. The JAR's own fabric.mod.json instead declares CC0-1.0. Even though both are permissive identifiers, the native checker correctly stops on the explicit mismatch, yielding cant_port and no scan rather than substituting a different license. No license was rewritten; no output port was emitted.

Separate static analysis of the authorized public MIT source (not JAR decompilation) confirmed seven production Java files and the seven outer class paths of the ten published classes. The release tags match the advertised versions; full independently rebuilt source-to-compiled-bytecode identity was not established. Both source trees parsed successfully, approximately 17,350 AST nodes each, 49 method declarations, 77 field declarations and 180 lambda expressions. They have multiple entrypoints, mixins, a YACL configuration dependency and optional ModMenu/Sodium integration outside the current strict profile. The native converter covered 0/3 counted statements and reported TODOs/warnings, not a complete result. These are concrete migration gaps; no stock compile or gameplay is asserted for Veltium.

Several closer tiny candidates could not be selected responsibly because their Modrinth entries lack a verified public source URL; do not reconstruct a source from the published JAR. A real small mod must have independently verified original source/license and class identity before a complete profile can be evaluated.

## Reproduction and evidence

Use the existing official compiler and synthetic fixture driver. Run build_cross_tick.py with --jdk, --api-root and --out as in the prior official-ABI wave. The updated build_official_fixtures.py supports --only-hotbar and --only-crosshair for the respective distinct per-game original sources; no complete HUD claim follows from compiling them. Combine the cross-tick and crosshair fixture directories and their manifest rows under a fresh fixture root, then run export_modern_fixtures.py with --test-name "owned cross-file tick and CROSSHAIR Java fixtures through native exporter". The test-only native TLS adapter exported 4/4 cases. The actual generated cross-tick source archives are then tested using signed_archive_trace.py with --cases cross-tick.

The real Veltium audit driver accepts only separately obtained exact originals and the source tag receipts; it verifies hashes and notices and calls actual native checker/converter/Java parser. It outputs aggregate evidence rather than original source files. All publisher API and game inputs stay in private caches rather than in the repository. No third-party JAR, SDK source, or original game binary is copied into this source-only evidence overlay.

No in-game, remote publishing, external communications or upstream mutation occurred.
