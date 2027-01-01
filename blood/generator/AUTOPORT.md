# Certified complete-only Java source autoport

The native Blood generator now translates restricted executable Fabric Java
source families into normal Rust SDK source for Horizon or Sunrise. This is not
a general Java transpiler. Outside the certified grammar it refuses to issue a
complete source candidate; the separately selected `export-port-source` route
remains an explicitly incomplete starter.

## Build and command

Use Blood 0.0.29 and the frozen workspace lock:

```sh
blood --frozen check generator --offline
blood --frozen test generator/generate_tests.blood --engine vm --offline
blood --frozen test generator/generate_tests.blood --engine native --offline
blood --frozen build generator.main --release --offline -o ./hopper-generator

./hopper-generator autoport-source TARGET ANALYSIS.zip ORIGINAL.jar \
  TRUSTED_JAR_SHA512 MODRINTH_URL SOURCE.zip TRUSTED_SOURCE_SHA512 \
  TRUSTED_SOURCE_GITHUB_URL OUTPUT_BASE
```

`TARGET` is `horizon` (Minecraft 26.4.1, SDK
`b7fad5b4222906033b3a3621924169e9256b1eee`) or `sunrise` (Minecraft 26.3,
SDK `814d486a73389a36d02a4e5b1e04e43edd13a439`). Supply a genuine analysis
export for that target, an independently verified original JAR and its SHA-512,
an independently trusted source ZIP and its SHA-512, and canonical HTTPS
Modrinth and GitHub repository URLs. The exporter reports the selected source
ref; this does not independently resolve the remote ref or prove its advertised
digest. MIT project, original and source license notices are checked; they are
retained exactly.

The output is a deterministic **SDK source candidate** at
`OUTPUT_BASE.hmod` or `OUTPUT_BASE.smod`. It contains a root native manifest,
Cargo.toml, actual converted src/lib.rs, original MIT notices, Hopper notice,
provenance and `NOTICE-AUTOPORT.json`. Existing target/starter files are never
replaced. Neither extension is proof of SDK admission. The generator does not
compile code, install mods, or manufacture API-use metadata. Extract the
candidate as a normal Rust project, with the matching SDK installed, and use
the *stock* SDK tool:

```sh
cargo horizon-mod check --uses
cargo horizon-mod build
# Or for the separately targeted Sunrise candidate:
cargo sunrise-mod check --uses
cargo sunrise-mod build
```

Use the stock SDK output, not a raw candidate, for launcher input. The signed
Sunrise SDK's stock fit command rejects a raw candidate lacking `uses.json`
(exit 2 even with the exact build); its project build produces the correct
list. The candidate's certificate deliberately keeps
`sdk_compilation_verified:false`: external testing of a specific fixture is
not a promise that every future emitted archive has been SDK-compiled.

## Whole-source and executable coverage

The three new modules have separate roles:

- `autoport_certificate.blood` tokenizes the entire bounded Java source and
  accepts exactly one public final Fabric ClientModInitializer with three
  exact imports, one overridden onInitializeClient, one END_CLIENT_TICK
  registration, one early null-player guard and 1–16 plain ASCII literal
  sendSystemMessage statements. All tokens must be consumed. Unicode escapes,
  other class/method/field/annotation/initializer declarations, escaped string
  literals, extra statements and unmatched source paths are rejected.
- `autoport_bytecode.blood` independently resolves the original class-file
  constant pool and exhaustively verifies constructor, initializer and
  synthetic lambda instruction sequences, exact Fabric/Minecraft owner/name/
  descriptors, branch, literal data, method flags, expected verifier frame,
  LambdaMetafactory invokedynamic and exact implementation/SAM binding. It
  requires Java 21–25 class versions and rejects extra methods, fields,
  executable code, exception handlers, class attributes and unknown ABI.
  This is a strict recognized bytecode profile, not a general JVM verifier.
- `autoport_complete.blood` revalidates the analysis export, digest, target,
  mapped direct/partial scan inventory, whole JAR and source ZIP member
  allowlists, exact Fabric metadata/client entrypoint and MIT attribution.
  It runs the actual local Blood converter on the complete chosen source.
  The hook body must exactly match the certified operations and statement
  counts; all proposed extra classes/settings/keys/resources/kept statements/
  warnings must be empty. The emitter uses the converter's actual hook lines,
  not a handwritten replacement. The generic converter's own global
  `complete:false` is preserved as `converter_generic_complete:false`; only
  this independent restricted profile yields `complete:true` and
  `missing:[]`. Target overrides may only be identical within this common
  SDK API profile.

The emitted hook maps Java client player presence to
`host.local_player().is_none()` and Java local system chat to
`host.chat_line(Text::literal(...))`, retaining the early return and literal
message order. This does not promise bytecode-to-Rust equality for unverified
Minecraft implementations, runtime scheduling or actual multiplayer/gameplay.
The later [modern Fabric SDL keyboard profile](AUTOPORT-KEY.md) independently
certifies exactly one key declaration, registration and guarded literal-chat
click loop. Legacy GLFW/keybinding API fixtures remain refused. Other key
bindings, mixins, server hooks, fields, arbitrary methods, custom resources,
extra classes, general Java, NeoForge or other targets are not admitted.

## Reproduction and evidence

`proof/autoport_certified.py` consumes the QA corpus produced by the real
Blood native exporter through controlled loopback and the original Rust
converter oracle. It can be rerun with:

```sh
python generator/proof/autoport_certified.py ./hopper-generator QA_DIR \
  RUST_ORACLE generator/proof/autoport-certified-results.json \
  --historical ../artifacts/autoport/source-candidates
```

Pass a directory containing `fixtures-final/{guard,key}` and
`analyses-final` for the QA input. The fixture is synthetic MIT source built
by actual JDK 21 against explicitly controlled API recording doubles, with
official Fabric/Minecraft symbolic descriptors; no stubs are packaged.
Neither the repository URL nor Modrinth URL is a production listing. The
original Rust oracle is `blood/converter/own_oracle.rs`, linked against the
unmodified original Hopper Rust project. No Java API binary is executed by the
Blood generator.

Pinned Blood compiler check succeeded; entire generator suite passed
**32/32 VM and 32/32 native**. The native executable passed two positive
certified candidates (both exact original Rust converter hook lines and
exact MIT licenses), 16 independent refusals/no-replace checks, and one
authentic exporter object-ref incomplete-starter regression. Negative tests
recompute trusted digests and internally consistent export bytes when
mutating class/source payloads, so the independent symbolic and lexical
checks, not merely a mismatched digest, reject altered message constants,
inverted null guards, malformed verifier frames, ignored source methods,
extra source/class files and agent manifests. Both obsolete key API fixtures in this historical regression corpus are refused.
See the measured JSON result.

Hardware-independent source-candidate SHA-256 values:
- Horizon: `e8b8596a806ddd4b2b6ba3a53e5961f062fc4d957b382e034917d0cd3cdc103c`
- Sunrise: `4b128598d74d51dea48a941964554ffbac804a2b682ca00a18f2406986d84c51`

Both v2 outputs are byte-identical to the exact source candidates previously
used in separate SDK validation. The signed exact Sunrise SDK's stock
project check and build succeeded; exact stock package fit succeeded and
stock package preserved all 9 original entries byte-for-byte, adding only
`uses.json` schema 3. The exact emitted source compiled and dispatched via
the actual Sunrise SDK macro/host, with 9/9 original controlled JVM trace
events matching. The exact Horizon stock project check and build also succeeded, then stock
fit passed. Stock Horizon preserved all 9 candidate entries, adding Cargo.lock
and uses.json schema 1. Separate tool/trace proof reports identify the stock
packages; neither claim is gameplay.

A distinct [certified START_CLIENT_TICK guarded literal-chat profile](AUTOPORT-START.md)
now maps the exact independent original START JVM registration to the pinned
native `client_tick_pre` hook. The original END-only source/key/stateful
profiles remain separate. The independently certified
[ordered multi-END literal-chat profile](AUTOPORT-MULTI-END.md) additionally
accepts a bounded group of distinct whole-source/JVM listeners with exact
source registration order and listener-local return isolation. Other multiple
callbacks remain unsupported.
