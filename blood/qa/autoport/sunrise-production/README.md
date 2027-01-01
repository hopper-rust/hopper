# Production Blood Java autoport: certified Sunrise SDK compilation

This is distinct from the small independent converter scaffold experiment. It verifies the **actual restricted autoporter package** emitted by Hopper's Blood generator from the synthetic official-ABI Java/JVM fixture, preserved byte-for-byte as input. The package's embedded certificate declares `complete:true` only for the fully certified guarded literal-chat grammar, `source_bytecode_verified:true`, `sdk_compilation_verified:false` until independently checked by the target SDK. The generic converter is not complete for arbitrary mod source.

Using the authenticated exact Sunrise SDK `814d486a73389a36d02a4e5b1e04e43edd13a439` (MC 26.3), stock `cargo-sunrise-mod` from that exact release (native contract 2), and official Rust 1.99.1, an unchanged copy of the generator's `guard-sunrise.smod` was extracted to a new source project:

- Generator input package SHA-256: `4b128598d74d51dea48a941964554ffbac804a2b682ca00a18f2406986d84c51`.
- Stock `cargo sunrise-mod check --uses`: exit 0; 27 actual used API items. `client_tick_post`, `ClientHost`, `Text::literal`, `local_player`, and `chat_line` are listed.
- Stock `cargo sunrise-mod build --timings`: exit 0; actually compiled and linked the native x86_64 `.so` in the private work cache, then produced `autoport_fixture.smod`, 6,498 bytes, SHA-256 `f3bf67649e6fad15aaa1ed75ad80d23cd5ac950a3f956d6656a6ea639baa77bb`.
- Stock `cargo sunrise-mod check target/sunrise-mod/autoport_fixture.smod --build 814d486a73389a36d02a4e5b1e04e43edd13a439`: exit 0, `814d486 made for`.
- Every original archive entry's decompressed bytes (all nine files, including source, manifest, licenses and embedded certificate) remained **identical**. No entries were removed. Stock tooling added only `uses.json`, schema 3. ZIP integrity verified; the archive contains Rust source, not a private toolchain, Blood runtime, compiled library, SDK or `build.rs`.
- Repeated from a new project using the same warm signed SDK cache. All three commands again exited 0 and the exact stock SDK-produced package SHA-256 was identical. Structured [`production-proof.json`](production-proof.json), [`check.log`](check.log), [`build.log`](build.log), [`fit.log`](fit.log) are that rerun.

The SHA-256-preserved input certificate intentionally remains unchanged; separate verification evidence records that compilation succeeded. The missing registry icon/page warnings are expected for a local synthetic fixture. This does not claim publication, registry-attestation validity or in-game test. This proves one precisely certified native behavior can proceed from actual Java/JVM fixture to target Rust source to stock Sunrise proof; it is not a claim about arbitrary Java mods, every possible hook, or Minecraft game behavior.

The producer archive remains a source candidate until the end user's stock tool builds it; don't install a raw candidate or rename a Horizon archive to Sunrise. A program or UI may report native compile/SDK-fit verification only with a real corresponding tool invocation and use `in_game_verified:false` until real gameplay has been tested.

## Reproduce

Use the signed SDK setup documented in the independent Sunrise SDK proof. It downloads no game assets, only official SDK/tool release artifacts, verifies the pinned publisher signature, and isolates official Rust 1.99.1. After running the native autoporter on the corrected guarded fixture, invoke:

```sh
python3 verify_generated.py /absolute/path/to/signed-sdk-cache \
  /absolute/path/to/guard-sunrise.smod \
  4b128598d74d51dea48a941964554ffbac804a2b682ca00a18f2406986d84c51 \
  /absolute/path/to/new-proof-dir
```

This verification script accepts only the restrictive generated guarded literal-chat shape and expected archive entry inventory before it executes stock SDK checks. It will refuse arbitrary supplied native source and is not a general source trust verifier. The emitted archive must be supplied with an independently trusted expected hash from the generator's fixture proof. No SDK binaries or built game libraries should be committed alongside the evidence. The script's path and dependency prerequisites are portable; no private filesystem references are required.

Official documentation: [Exact Sunrise SDK release](https://github.com/sunrise-org/sunrise/releases/tag/sdk-814d486a73389a36d02a4e5b1e04e43edd13a439), [SDK commands](https://playsunrise.net/docs/modding/reference/sdk/commands), [native packages](https://playsunrise.net/docs/modding/how-to/native-mods/the-package).
