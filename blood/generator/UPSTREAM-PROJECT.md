# Original Hopper source project generation in Blood

The `upstream-project` command is a native Blood 0.0.29 port of the original
Hopper `core/src/generate.rs::generate` source-project renderer. This is **not**
the certified complete-profile autoporter, an installable mod, or a claim of
full Java translation. It preserves the original starter's TODOs, build
availability limits, partial/unknown mappings, license terms and source-project
layout. The generated code remains ordinary Rust for the pinned target SDK.
No SDK download, compilation or installation happens in this command.

```sh
hopper-generator upstream-project library core/data request.json original.jar project.zip
```

Request fields: `target` (horizon/sunrise), `build` (newest/commit/prefix),
`title`, `url`, `license`, `private`, optional `sha512` (reported external
JAR reference, not independent attestation), `source_code`, `unconverted`,
`converted_from`, and either `converted` (trusted typed precomputed converter
result) or `java_files` (actual Blood converter source files, path/text).
For a raw Java request, optional `source_game` is the independently known Java
source game (empty if unknown). It is not inferred from the selected SDK.
The native command now routes these inputs through the same mapping-aware AST
converter service as the verified native source-port entry point. The original
browser/pure renderer remains a pure converter; the native command requests
the parser service explicitly, without calling the converter for private
ports, contradictory-license, obfuscated, or conflicting raw/typed requests. Caller-supplied Java text here
does not independently attest source ownership, JAR matching or target compilation.
The CLI reads regular bounded files and creates a new ZIP without overwriting.
Inside the ZIP all files live under the normalized original mod ID. The public pure API now lives in hopper.projectgen: projectgen.generate_upstream_project(library,catalog,index,source,jar) returns Project{id,files}; projectgen.upstream_project_zip creates the ZIP. This same renderer is used by CLI, browser WASM and starter driver.

The renderer implements target adaptation (Sunrise hook overrides, key handles,
settings page TODO), build/side-filtered hook signatures and historical
signatures, parts, import/unused-parameter detection, labeled multiple
listeners, default returns, key collision handling and default registration,
setting toggle/range/choice registration, referenced atomics and missing-write
notices, exact original class support templates, Cargo and native manifest,
license-file ranking and selected bundled fallback, normalized language JSON,
external JAR resource selection, README, PORTING, AGENTS, CLAUDE and .gitignore.
Sunrise generation deliberately preserves the upstream *Horizon* status sort
before rendering Sunrise-specific mappings; the report's own ordering remains
unchanged. Private-only port requests remove source conversion, copied language
and license files, external JAR references and descriptions. A contradictory
embedded license is rejected (a deliberate additional guard beyond the raw
historical core renderer). Input source/class paths and ZIP member collisions
are guarded. An external JAR hash is only recorded as supplied, never certified
by this compatibility renderer; verified-source and stock-build paths remain
separate.

## Actual differential, pinned original source

`core/examples/starters.rs` is the independent fixture/oracle source. The
unmodified original Rust `generate::generate`, with its original converter
projection exported for isolation, produced 9 examples at each of three real
pinned builds (Horizon c666da0, Horizon b7fad5b and Sunrise 814d486). The oracle
emitted 27 complete original source-project trees. Native Blood
`upstream-project` produced **27/27 exact project inventories, all 228/228
member byte contents identical**, including settings, classes, kept/graphics
templates, state atomics, mapped TODO hooks/parts, manifests, comments, license
and external-JAR metadata. ZIP compression bytes themselves are not compared;
member content and inventory are. The largest fixture exercises hundreds of
original library hooks and mappings.

The separately evaluated complex original source fixture fed to this snapshot's
actual Blood converter produced 3/3 unfinished projects with 21/33 expected
member contents identical. Four files differ for each target: README, lib.rs,
and two classes modules. This difference is in the still-partial legacy Java
converter, not hidden by the exact typed projection. The renderer output did
not fabricate missing classes or declare conversion complete. The original
example intentionally includes a synthetic supplied JAR hash; this is an
oracle fixture, not evidence of a publishable or verified external reference.

Reproduction (with the original Rust oracle fixture emitter):
```sh
python blood/generator/proof/upstream_projects.py /path/to/hopper-generator \
  /path/to/pinned-hopper /path/to/rust-oracle /path/to/results --java
```

`blood check` and native `blood build --dev` both passed. Exact differential
results (including all failed converter-side file diffs) are in
`proof/upstream-project-results.json`. Neither original nor generated starter
projects are asserted to compile or work in game as-is. Source templates are
the original Hopper MIT-licensed templates, included unchanged. No protected
third-party game assets or original JAR/class bytes are included in this slice.

## Setting registration and numeric rendering regression

The native renderer now formats range bounds/defaults with Blood's shortest
floating-point display, rather than JSON number text. Rust's original
`SettingKind::Range` uses `Debug`: for example, it emits `1e-5`, not
`0.00001`, and `1e16`, not `1e+16`. The new differential drives the **actual
unchanged** original `hopper_core::generate::generate`, with `generate.rs`
SHA-256 `213391960bd0cc585aca7287443df379accd120474e5caad974bd87f3700f707`.
The Rust test-only driver builds typed settings values and passes the same values
to Blood by the normal generator request. It does not predict output itself.

Nine full projects cover the three real build pins, client named/fallback
language labels and server-only suppression. The typed projection includes toggle
and choice defaults, escaped and Unicode labels/options, exact and suffix language
matching, and ranges with signed zero, fixed/scientific format boundaries,
subnormals, extrema and 1,024 deterministic finite binary64 patterns. Before the
fix, only 3/9 projects and 81/87 members matched; 1,452 setting lines differed.
Afterward, **9/9 projects, 87/87 members, 1,614/1,614 registrations and every
one of the 6,336 repeated floating-point values match byte-for-byte**. The
direct native edge-case unit test also passed. Four malformed projection inputs (null range bound, quoted NaN, numeric overflow, unknown setting kind) were rejected without writing a ZIP. This measures the renderer with
typed valid JSON; some deliberate numeric probes are not meaningful settings,
and neither Java config discovery nor SDK acceptance of every probe is asserted.

The newly built Blood generator also passed the existing 27-project starter
oracle with **27/27 exact inventories and 228/228 exact member contents** on
the current mapping library. It re-emitted both previously stock-admitted guard
source candidates with identical complete archive bytes (not just equivalent
Rust text); each nine original source/manifest/notice members is still identical
to the corresponding earlier stock-verified .hmod/.smod. No additional SDK
compilation was performed in this regression, nor is gameplay claimed.

Reproduce from a disposable copy of the pinned upstream tree (the Rust binary
is an independent test oracle, not a production dependency):

```sh
cp blood/generator/proof/setting_oracle.rs "$UPSTREAM_COPY/core/examples/setting_oracle.rs"
(cd "$UPSTREAM_COPY" && cargo build --locked -p hopper-core --example setting_oracle)
(cd blood/generator && blood build generator.main --release -o "$WORK/hopper-generator")
python3 blood/generator/proof/setting_renderer.py "$WORK/hopper-generator" \
  "$UPSTREAM_COPY/target/debug/examples/setting_oracle" "$WORK/settings-results"
# Optional regression using the original starter fixture oracle:
python3 blood/generator/proof/upstream_projects.py "$WORK/hopper-generator" \
  "$UPSTREAM_COPY" "$WORK/original-starter-fixtures" "$WORK/starter-regression"
# Optional stock-source archive regression: inputs are the previous package-current
# QA private output and stock archives, not downloaded game data.
python3 blood/generator/proof/setting_stock_regression.py "$WORK/hopper-generator" \
  "$WORK/current-proof" "$WORK/verified.hmod" "$WORK/verified.smod" "$WORK/package-regression"
```

Receipts: [settings](proof/setting-renderer-results.json),
[full starter regression](proof/setting-starters-regression.json),
[stock source archive regression](proof/setting-stock-regression.json).

### Native raw-source converter service (wave 6)

The native generator command was tested against its frozen previous release and
a freshly compiled independent driver of original Rust
`convert::convert` and `generate::generate`. Both targets used actual
generator ZIP output, not an injected converter projection. Across twelve
projects, exact member sets/content improved from **6/12 to 10/12 projects,
108/120 to 118/120 members**, with no additional difference paths. Switches
and Bag now match all original project files on both targets. Meter's only
remaining difference is equivalent constructor text: emitted assignment
before returning instead of the original struct literal. Fresh compiled Rust
modules agreed on 861 runtime input pairs per target. Literal-hook, no-source,
and empty typed requests remain exact; conflicting raw/typed requests and
closed-license inputs produce no ZIP, and private output excludes both source
and notices. Browser remains the pure provider (compiler check passed).

Receipt: [native-upstream-source-differential-results.json](proof/native-upstream-source-differential-results.json).
Reproduce using the frozen old and new native generator release binaries, with
the Rust compiler and Cargo on PATH:

```sh
python3 blood/generator/proof/native_upstream_source_differential.py \
  --repo . --old /path/to/old-generator --new /path/to/new-generator \
  --out /tmp/native-generator-results.json
```

This measures source generation only, not SDK compilation, gameplay, or a
complete certified autoport.
