# One-command verified autoport

If you start with independently trusted local JAR/source archives and metadata capture rather than an existing analysis ZIP, use [autoport-local-verified](AUTOPORT-LOCAL-VERIFIED.md); it performs the offline analysis step privately as well.

Use this for the supported complete Java source shapes. It runs the existing independently verified source-candidate and actual official stock-package steps together, without exposing an intermediate candidate:

```sh
HOPPER_BLOOD_GENERATOR_BIN=/absolute/path/to/hopper-generator \
  hopper autoport-verified horizon \
  analysis.zip original.jar TRUSTED_ORIGINAL_SHA512 \
  https://modrinth.com/mod/slug source.zip TRUSTED_SOURCE_SHA512 \
  https://github.com/owner/repository output/my-mod \
  --stock-tool /absolute/path/to/cargo-horizon-mod TRUSTED_TOOL_SHA256
```

Use the explicit target `sunrise` and the corresponding trusted `cargo-sunrise-mod` executable for a Sunrise package. Configure the stock tool's actual pinned SDK/cache/toolchain environment as its official documentation specifies. The trusted input SHA-512s and stock executable SHA-256 are mandatory. The command also accepts `hopper autoport` with the full explicit stock-tool arguments. The old 10-argument `autoport` form remains the raw source-analysis candidate alias.

The verified command checks the destination and trusted official tool before invoking the native generator, independently verifies the original published JAR/source archive and whole-source profile, creates its source candidate only in an owned private directory, then computes the candidate hash internally. It reuses the stock body's exact certificate, source and Cargo grammar checks, all real SDK source-check/build/package-fit steps, package-byte and metadata verification, and atomic no-replace publication. Only the final official stock source `.hmod` or `.smod` is made visible, after both steps succeed. Unsupported Java, incomplete translation, failed certificate/compiler/fit, wrong tool/digest, conflicting output, or missing producer result leave no final artifact. No hidden Rust converter fallback is attempted.

The currently verified complete shapes are the guarded Fabric literal-chat client tick and the separately certified single registered alphabetic key with a target-specific consume-click loop (one or multiple literal messages), and the separately certified two-file static method-reference guard/chat entry and helper profile. This is not a general Java autoporter. The stock package has the original certified source files and official generated SDK metadata only; no compiled binary is included. The user's official Rust launcher still performs compilation. No gameplay or registry-signing claim is made.

For diagnosis or separate developer workflows, the original [explicit source-candidate](AUTOPORT-FRONT.md) and [official stock build](AUTOPORT-STOCK.md) commands remain available.

Actual one-command proof compares output ZIP bytes with independently existing official stock packages. Sunrise guard, key and key-multi all match exactly, with only the final artifact present, no intermediate candidate announcement, and a second invocation refusing to overwrite. Seven additional staged-procedure guards and three actual unsupported/mismatched input cases refuse without publishing; see [autoport-verified-sunrise-results.json](proof/autoport-verified-sunrise-results.json). Mock tools are negative tests only and no fabricated uses table is treated as positive.

The actual explicit two-step regression also passes after the shortcut refactoring: the source-candidate command retains its debugging artifact and announcement, then the separate stock build produces the same byte-identical official Sunrise package.

Actual Horizon one-command proof also passes for guard, key and key-multi: 9,305-byte, 10,344-byte and 10,370-byte stock source packages, respectively, byte-identical to their independent stock references. Each output directory contains only the final package; a second invocation refuses overwrite. No intermediate candidate announcement or file escaped the private staging. See [autoport-verified-horizon-results.json](proof/autoport-verified-horizon-results.json). All six tested certified profiles across both SDKs therefore have a single verified source-to-stock command, still with no binary embedded or gameplay claim.

An additional actual cross-file Sunrise profile produced the same independently stock-verified 6,714-byte source package through this single command, with only the final artifact present and no overwrite. See [autoport-verified-cross-sunrise-results.json](proof/autoport-verified-cross-sunrise-results.json).

The separate [positive literal stride static i32 profile](../generator/AUTOPORT-STRIDE.md)
also uses this same complete-only source/bytecode and actual stock-builder
route. It recognizes `field += N` for canonical positive N in 2..2147483647
with the exact independent guard/equality/chat/reset and whole inventory.
The new certified profile does not broaden ordinary incomplete starter ports.
See the proof for exact actual stock outcomes on each target.

The actual positive-stride profile is now stock verified for all four
boundary/representative stride values on both Horizon and Sunrise.
The [stock source-only artifacts](../artifacts/autoport-stride/README.md)
contain independently checked exact candidate bytes plus only official SDK
uses metadata (and Horizon's actual generated Cargo.lock). The profile's
[Horizon stock proof](../generator/proof/autoport-stride-stock-horizon-results.json),
[additional Horizon proofs](../generator/proof/autoport-stride-stock-horizon-more-results.json),
and [Sunrise stock proof](../generator/proof/autoport-stride-stock-sunrise-results.json)
record official fit exit 0, no overwrite, and no gameplay claim.

The independent [signed ordered-counter profiles](../generator/AUTOPORT-ORDERED-COUNTER.md)
add exact inclusive (`>=`) and strict (`>`) positive threshold timers with
a separately authenticated whole-source/JVM certificate and exact matching
stock-source grammar. Authored fixtures compile against official pinned
Minecraft/Fabric JDK25 classpaths. Both comparator profiles passed actual
stock Horizon check/build/fit, and all five representative ordered cases passed
actual Sunrise stock check/build/fit. See the profile receipt for exact
source-only artifacts. No arbitrary source acceptance or gameplay claim.

The separate [START_CLIENT_TICK guarded literal-chat certificate](../generator/AUTOPORT-START.md)
uses the actual certified pre-hook/event type and requires the official SDK
`hook:client_tick_pre` uses entry (not the END/post hook). Whole-source/JVM
and phase-specific JDK25 official classpath proof is independent from stock
fit or gameplay evidence. Actual Horizon START multi and all three Sunrise
START representative fixtures passed official stock check/build/fit with the
pre hook and no post hook in the generated uses metadata; see the actual
[source-only artifacts](../artifacts/autoport-start/README.md).

The separate [ordered multiple END_CLIENT_TICK certificate](../generator/AUTOPORT-MULTI-END.md)
certifies 2..4 bounded distinct source/JVM listener callbacks with separate
null-player early returns. The exact ordered post dispatch is independently
compared to original Java and Hopper Rust; only actual stock-authenticated
source archives are claimed as fit. See the [real source-only artifacts](../artifacts/autoport-multi-end/README.md).
