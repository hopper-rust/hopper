# Original HUD texture geometry and retained resource identifiers

The owned Graphics translator recognizes the original GuiGraphicsExtractor.blit overloads only for the exact imported Mojang RenderPipelines.GUI_TEXTURED. A static-final Identifier initialized with a validated literal factory is retained using the original Kept<Identifier> accessor; it is available to earlier or later class methods. Direct texture arguments may also be exact validated Identifier.parse, fromNamespaceAndPath, or withDefaultNamespace literals. Unresolved, shadowed, dynamically constructed, malformed or unknown resource identifiers stay Java. This proves the resource identifier reference and SDK call, not that its texture bytes are installed.

The four original blit overload shapes differ by optional color tint and optional distinct source width/height. Lowering stages the Identifier and each typed argument in Java left-to-right order before the shared mutable Graphics borrow; destination or source sizes used twice are evaluated exactly once. Destination rectangles and UV coordinates retain the original values, including typed scalar-returning drawing helpers, Font/window size reads and f32 UVs. Positive literal source/destination/texture extents are required for this path; arbitrary dynamic extents remain unproved. Generated temporaries are collision-checked. An optional tint defaults to -1, exactly as the original Graphics writer.

A balanced, known nextStratum() follows the original rule that later target draw calls appear later in drawing order. It does not invent a rendering method. Existing shared pose and clip proofs still apply. An unscoped pose operation, unbalanced scope, fake/unknown pipeline, unsupported blitSprite, false import, unknown receiver or effect retains the whole affected drawing method/callback as Java TODO.

## Proof

The actual original drawing class capture now retains its valid icon accessor and previously proved scalar-returning line helper. Its original unscoped pose alias/rotation and unsupported sprite method deliberately remain two TODO methods. The valid balanced original drawing counterpart (including both texture calls and nextStratum) and a separate all-four overload fixture each improve from one to two emitted methods and two TODO members to none; 24 executable class statements total and the static resource accessor are retained.

Actual original and Blood-emitted Rust execute against unchanged original Graphics and Kept adapters for both targets with overflow checking. All 15 draw trace records per target, including six texture records, match original Hopper exactly; independent OpenJDK source-launch fixtures match their draw values. Both native and original emitted code passed Cargo check against the pinned official Horizon and Sunrise SDK snapshots (8 source/target checks). Thirteen negative fixture variants remain inert. Five new texture VM tests, four prior scalar-helper tests, four scope tests and eight grouping tests passed; the direct listener texture proof also checks unknown-pipeline rollback on the canonical Graphics receiver.

Reproduce:

```sh
cd blood
blood test converter --offline --engine vm -k 'HUD texture wave'
blood build hopper.apps.converter.main --release -o /tmp/hud-texture-convert
python3 converter/hud_texture_values_proof.py --blood /tmp/hud-texture-convert \
  --prior /path/to/prior/blood-converter --rust-hopper /path/to/original/hopper \
  --rustc /path/to/rustc --java /path/to/java --cargo /path/to/cargo \
  --sdk-horizon /path/to/pinned/horizon --sdk-sunrise /path/to/pinned/sunrise
```

See hud-texture-values-proof.json for actual observed counts, trace hashes, guards and exact SDK pins. The original Java resource/renderer API family is translated through the original SDK adapter, not an arbitrary newer Minecraft pipeline or unsupported sprite API. No texture assets were read or generated; no gameplay, package admission or pixel-rendering claim is made.
