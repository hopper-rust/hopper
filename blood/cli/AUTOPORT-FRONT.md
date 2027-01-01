# Verified Java source autoport CLI

For the normal complete-to-stock workflow, prefer the [one-command verified autoporter](AUTOPORT-VERIFIED.md). This explicit command is the source-candidate debugging step.

The whole-source autoporter is a distinct complete-only command:

```sh
HOPPER_BLOOD_GENERATOR_BIN=/absolute/path/to/hopper-generator \
  hopper autoport-source horizon analysis.zip original.jar ORIGINAL_SHA512 \
  https://modrinth.com/mod/slug source.zip SOURCE_SHA512 \
  https://github.com/owner/repository output/mod

# Substitute sunrise for horizon to target the separate Sunrise SDK.
```

The output base has no extension. Horizon writes a certified Rust **source candidate** `.hmod`, Sunrise writes a certified Rust **source candidate** `.smod`. Neither raw candidate is stock-fit-validated or ready to install. Use [autoport-build](AUTOPORT-STOCK.md) for genuine official packaging metadata and SDK checks. The certified whole-source profiles are the bounded Fabric guarded client-tick literal-chat shape its separately certified single registered alphabetic key + consume-click loop (one or multiple literal chat messages), and the separately certified cross-file static client-tick method-reference profile (exact entry class and distinct helper). The generator recognizes each profile by source/AST and original executable bytecode checks, including target SDK mapping. Modern corrected Java key fixtures use InputConstants key constants, not the older unchecked GLFW shape. Arbitrary Java, unknown API mappings, incomplete generic conversions, unsupported resources/classes/behavior, conflicting license or provenance, and noncanonical URLs are refusals, **not** successful partial mods.

The launcher independently checks trusted original/source SHA-512s, invokes only its configured native generator and supplies a private temporary output base. It verifies one correctly targeted source package, root manifest and exact game/SDK/mixins pins, required files, a `NOTICE-AUTOPORT.json` matching both input digests/URLs and the strict whole-source certificate, and zero retained/missing statements. It refuses wrong-target packages, Java/class files or Rust TODO markers, never invokes Rust fallback, and publishes only verified bytes with a no-replace atomic hard link to the final requested path. An invalid staged artifact is not left at that destination.

The generated source candidate is **not** stock-validated, precompiled, installed, or game-tested. The official Rust launcher still compiles the source for the pinned target, as before. The certificate's `sdk_compilation_verified:false` refers to this individual invocation; independent real-SDK compilation proofs for known fixtures are distinct. The checker does not infer broad Java equivalence from archive structure alone: the trusted actual generation backend performs the independent source/bytecode certification.

A directory of Java without verified published JAR/source provenance is available through the separate `convert-native` analysis command; it is not auto-authorized as a publishable complete source mod.

`proof/autoport_front.py --blood /path/to/hopper --out guards.json` tests adversarial process output, wrong input hashes, duplicate output and staging. Mock providers are **negative tests only**. To verify real outputs, pass `--generator /path/to/hopper-generator --case /path/to/verified-fixture.json` for each target, with case fields `target,analysis,jar,jar_sha512,modrinth_url,source,source_sha512,source_url`, paths relative to the case JSON or absolute. Real output is compared byte-for-byte against the actual generator and checked via its exact certificate.

Verified with the actual native complete-only generator and the independently checked synthetic guard original JAR, source archive and analysis exports: both target source packages matched the direct generator byte-for-byte and refused a second write. Each certificate records three converted of three statements and no kept/missing code. Six additional actual generator refusals (unsupported keybinding fixture, wrong target analysis and source/analysis mismatch for each target) left no artifact. See [autoport-front-real-results.json](proof/autoport-front-real-results.json). This is proof of the supported complete source shape and safe rejection, not a claim of a generic fully ported Java converter.

Actual corrected key source-candidate proof: six real outcomes byte-identical to the direct generator (both targets for guard, key and key-multi), six independently real refusals and all 15 adversarial process guards. Key profiles preserve exact target-specific key consumption and all original source statements (4/4 single-message, 6/6 multi-message, zero retained/missing). See [autoport-key-front-real-results.json](proof/autoport-key-front-real-results.json). This certifies the recognized whole-source profiles only; use the separate stock-tool command before treating them as official source packages.

The exact cross-file profile carries its own certificate ID, two distinct safe Java source paths in entry/helper order, entry owner/path binding, and the separately resolved whole executable static callback body. It is not a general cross-file Java or HUD converter. Actual finalized producer comparison passed eight candidate outcomes (both cross-file target candidates plus all six prior guard/key regressions), with the same six real refusal and fifteen process guard cases; see [autoport-cross-front-results.json](proof/autoport-cross-front-results.json).
