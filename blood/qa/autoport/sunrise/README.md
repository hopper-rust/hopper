# Sunrise Java-to-Rust native SDK proof

**Verified on Linux x86_64; game execution and a signed registry release are not verified.**

Hopper's pinned Sunrise build is `814d486a73389a36d02a4e5b1e04e43edd13a439` (game `26.3`, release SDK date 2026-12-02). The official SDK specifies Rust `1.99.1`, package format 6; the stock `cargo-sunrise-mod` binary reports native contract 2. This is not a Horizon SDK: the actual package extension is `.smod`, the source manifest is `sunrise-mod.toml`, the dependency is `sunrise-mod-api` (library name `mod_api`), and the macro is `#[mod_api::sunrise_mod]`.

## Executed evidence

The input [`fixtures/Hello.java`](fixtures/Hello.java) is an original synthetic MIT-licensed Fabric Java fixture using `END_CLIENT_TICK` and a player presence guard followed by a chat line. With the native Blood converter from the `bf37024` migration checkpoint, the actual result [`proof/blood-converter.json`](proof/blood-converter.json) emits three of three recognized statements, zero kept statements and no warnings. The converter's `complete:false` diagnostic still prevents any generic whole-mod claim. The proof adapter in `generate_proof.py` deliberately verifies **exact** expected emitted statements and absence of additional classes, settings, keys, warnings or target overrides before writing the stock template's Rust hook. It does not implement arbitrary Java source generation and it is not a substitute for a production whole-source certificate.

The generated [`proof/generated-lib.rs`](proof/generated-lib.rs) uses the actual method signature from the SDK's generated `crates/sunrise-mod-vocab/generated/mod_api_generated.rs`:

```rust
fn client_tick_post(&self, host: &mut dyn ClientHost, event: &mut ClientTickPostEvent)
```

The SDK file `crates/sunrise-mod-vocab/src/host/menus.rs` declares `local_player(&self) -> Option<PlayerRef>`, `src/host/network.rs` declares `chat_line(&mut self, line: Text) -> Result<(), TextFormError>`, and `src/text/mod.rs` declares `Text::literal(value: impl Into<String>) -> Self`. We imported their actual public types and consumed the `Result` using the converter's `let _ =` statement; no fake game API or Rust fallback inside the converter.

1. Downloaded and authenticated the stock release's Ed25519 signature over the checksum list for its exact tag using the public key in the pinned project's official source (`release-keys.txt`). All requested assets matched their signed SHA-256. No arbitrary install scripts, custom keys, SDK signature bypass, SDK modifications or unpinned game checkout were used. The tool binary also verified the SDK when fetching it into the project.
2. Installed exact official Rust 1.99.1 in a separate rustup directory; `rustc 1.99.1 (58cf8f9c3 2026-10-13)` / Cargo 1.99.1. Stock `cargo sunrise-mod new --template native --sunrise <pin>` succeeded against the authenticated offline SDK mirror.
3. `cargo sunrise-mod check --uses` exited 0 and listed **27 used API items**, including `client_tick_post`, `local_player`, `chat_line`, the `sunrise_mod` macro and `Text::literal`. First invocation 7.672 seconds including unpacking the already downloaded local precompiled SDK slices. [`proof/check.log`](proof/check.log)
4. `cargo sunrise-mod build --timings` exited 0, invoked real pinned `rustc` with authenticated precompiled game API/runtime libraries and `--crate-type dylib`, produced an x86_64 ELF shared object in its private work directory and packed a native `.smod`. First build invocation 0.606 seconds; the stock log reports actual Rust compilation 213 ms. This SDK-only dependency route did not run Cargo for the build. Those timings are not an equivalent-workload comparison with Blood or other compilers. [`proof/build.log`](proof/build.log)
5. Stock `cargo sunrise-mod check target/sunrise-mod/java_fixture.smod --build <pin>` exited 0 and reported `814d486 made for`. [`proof/fit.txt`](proof/fit.txt) This is source-package **fit**, not a registry attestation; plain file `check` demands a signed registry attestation. We did not sign, publish or execute it in a game.
6. Package validation: the ZIP's CRCs are all valid and the generated Rust source matches byte-for-byte. Five entries: `sunrise-mod.toml`, `Cargo.toml`, `README.md`, `src/lib.rs`, and stock-generated `uses.json`. No `.sunrise`, `.horizon`, Blood source, dylib, binaries, `target` artifacts, build script or bundled SDK; no extra crates were declared, and the tool's prebuilt route didn't emit a Cargo.lock. `uses.json` schema 3 pins the exact build and fingerprints all API entries. Stock build injected `api = "0.2"`, capabilities and exact `mixins = "e59da9094f0c2fdda6c627fe9eff22dec6a906f0"` into the packaged manifest. The source-only package is 2,788 bytes; SHA-256 `d1afbde7f0920eaa9e2bcd24e5f74b1213b04d544c940825658a87c5bac9b2d9`. [`proof/package.json`](proof/package.json)
7. Re-ran the portable proof from a clean project directory using the existing warm SDK cache; all three stock commands succeeded, and the whole structured package report and `.smod` SHA-256 were identical. Warm new-project check 0.346 s, build 0.510 s. [`proof/repeated-proof.json`](proof/repeated-proof.json)

Tool warnings said the fixture still lacks registry page metadata/screenshots; these are expected for a local synthetic fixture, not native compilation warnings or grounds for a release claim. No actual players, original Minecraft assets, or online game are involved. The real target accepts the generated hook at the API, native-link and source-package-fit levels; the game behavior itself needs a prepared user-owned game installation and testing.

## Reproduce

Linux x86_64; Python 3.11+ (with `cryptography`), ordinary Rust toolchain `1.99.1` through official `rustup`, and a compiled Hopper Blood converter are required. The SDK cache is external to the repository; it contains the official game API/runtime and must **not** be committed or redistributed as part of this proof. Use a new disk-backed directory:

```bash
SDK_CACHE="$HOME/.cache/hopper-sunrise-proof"
python3 prepare_sdk.py "$SDK_CACHE"
# Install the pinned Rust toolchain with the official rustup installer, using these
# two directories so the verification does not change your default toolchain:
export RUSTUP_HOME="$SDK_CACHE/rustup"
export CARGO_HOME="$SDK_CACHE/cargo-home"
# Follow https://rustup.rs/ for rustup installation, with --no-modify-path;
# then this exact release and target:
export PATH="$CARGO_HOME/bin:$PATH"
rustup toolchain install 1.99.1 --profile minimal
rustup default 1.99.1
./run_proof.sh "$SDK_CACHE" /absolute/path/to/hopper-converter "$PWD/new-proof"
```

`prepare_sdk.py` checks the exact official release key and signed tag before verifying the downloaded SDK files, refuses oversized downloads/mismatch, and extracts **only** the authenticated CLI file from the tool tar. The independent setup above does not modify your user's existing game or contact the registry, and the proof's `.smod` is generated in the new project. The first cold download requires the official GitHub release to remain available; the `run_proof.sh` rerun was verified entirely against a locally cached authenticated mirror. The preparation script's cached verification was executed; initial official release downloads were performed with equivalent curl commands before it was written.

For any production emitter-created Sunrise source project, do not zip it manually or rename a Horizon file to `.smod`. Use these official commands against its pinned source:

```bash
export PATH="$SDK_CACHE/cargo-home/bin:$SDK_CACHE/tool:$PATH"
export RUSTUP_HOME="$SDK_CACHE/rustup" CARGO_HOME="$SDK_CACHE/cargo-home"
export SUNRISE_SDK_BASE="$SDK_CACHE/sdks" XDG_CACHE_HOME="$SDK_CACHE/cache"
export CARGO_BUILD_JOBS=1
cd /absolute/path/to/new/sunrise/project
cargo sunrise-mod check --uses
cargo sunrise-mod build --timings
cargo sunrise-mod check target/sunrise-mod/<id>.smod --build 814d486a73389a36d02a4e5b1e04e43edd13a439
```

Only after these have successfully finished should a UI label a supported fixture `compiled and SDK-fit verified`, and it should still expose `in_game_verified:false`. A compile failure or unsupported Java input must not be hidden; a source scaffold is not an automatically ported game mod. Never sign or publish a local fixture as a real registry release.

## Primary sources

- [Exact official Sunrise SDK release](https://github.com/sunrise-org/sunrise/releases/tag/sdk-814d486a73389a36d02a4e5b1e04e43edd13a439)
- [Release signature verification source](https://github.com/sunrise-org/sunrise/blob/814d486a73389a36d02a4e5b1e04e43edd13a439/crates/sunrise-release-sign/src/lib.rs) and [pinned release verification public key](https://github.com/sunrise-org/sunrise/blob/814d486a73389a36d02a4e5b1e04e43edd13a439/crates/sunrise-release-sign/release-keys.txt)
- [Pinned Sunrise licensing terms](https://github.com/sunrise-org/sunrise/blob/814d486a73389a36d02a4e5b1e04e43edd13a439/LICENSE) §2(b) explicitly permits tools and mods working through its mod API; the game and SDK binaries are not redistributed in this repository.
- [Native package format](https://playsunrise.net/docs/modding/how-to/native-mods/the-package), [SDK commands](https://playsunrise.net/docs/modding/reference/sdk/commands), [official SDK trust and fetch](https://playsunrise.net/docs/modding/reference/sdk/in-a-project), and [tool installation](https://playsunrise.net/docs/modding/start/install-tool).
- Hopper pinned source: `core/data/sunrise/builds.toml`, `core/data/sunrise/hooks.txt`, `core/src/generate.rs` (`for_target`, `sunrise_keys`, `build_steps`, `manifest`, `cargo_toml`).
