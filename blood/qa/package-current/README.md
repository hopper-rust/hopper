# Current-checkout native source-package regression

This focused QA driver regenerates the authored synthetic guarded client-tick Java
fixture with JDK 21, runs its recording trace, produces a hash-verified offline
analysis with the native Blood exporter, and sends the real input to the native
Blood complete-only generator for both pinned targets. It does not use Rust-Hopper.
The fixture's metadata capture is synthetic and is **not** evidence of a registry
publication. No game, commercial game assets or external mods are downloaded.

Use the current checkout's actual Blood 0.0.29 release executables. From the fork
root, for example:

```sh
repo="$PWD"
mkdir -p "$HOME/hopper-native-bin"
bin="$HOME/hopper-native-bin"
(cd blood && blood pkg fetch && \
  blood --frozen build hopper.apps.network.main --release -o "$bin/hopper-network" && \
  blood --frozen build generator.main --release -o "$bin/hopper-generator" && \
  blood --frozen build hopper.cli.main --release -o "$bin/hopper-blood")
python3 "$repo/blood/qa/package-current/verify_candidates.py" \
  --network "$bin/hopper-network" --generator "$bin/hopper-generator" \
  --cli "$bin/hopper-blood" --out /absolute/path/to/new-proof
```

The output directory must not exist yet. The script verifies CRCs, unique regular
entries, exact per-target SDK and game pins, build-script-disabled SDK-only Rust
project, source/JVM certification, MIT notices, no retained/missing statements,
source-only contents, exact byte matches to the nine source members of the
previously independently stock-verified guard packages, actual CLI versus
actual direct generator package bytes, no overwrite, and wrong-digest refusal.
The historical package's official metadata is intentionally **not** copied into
raw source candidates.

A raw `.hmod` or `.smod` is only a source candidate. Reuse the real target-tool
stock check/build/fit workflow in [the stock guide](../../cli/AUTOPORT-STOCK.md)
for fresh official admission; matching known source bytes is not a new SDK
compilation. Keep gameplay, signed registry publication and arbitrary Java
conversion claims separate. The player still compiles the emitted Rust mod
source using normal stock native handling, with no Blood runtime required.

## Executed results (2027-01-01)

Both current release-built native Blood paths succeeded: the fresh JDK 21 fixture
ran its expected recording trace, native offline export succeeded for Horizon
26.4.1 and Sunrise 26.3, and the current native CLI and independent current
native generator emitted byte-identical target-specific source archives. See
[`results.json`](results.json). All nine source/manifest/notice members in each
candidate are also byte-identical to the corresponding historical local-stock
verified archive. Exact source proof, 3/3 converted statements, 0 retained, no
Rust-Hopper fallback or network lookup, no binaries/build scripts, and both
no-overwrite/wrong-digest guards succeeded on **each target**. This is a regression
of one precisely certified fixture, not broader arbitrary Java support.

The current Sunrise candidate was additionally compiled, linked and packed by the
actual stock tool (`814d486a73389a36d02a4e5b1e04e43edd13a439`, native contract 2),
with exact Rust 1.99.1, an authenticated pinned publisher-signed SDK mirror, and
normal signature checks. `check --uses`, `build --timings`, and package exact-build
`check --build` all exited 0. The final 6,790-byte source `.smod` preserves every
one of the nine raw candidate members and adds only the SDK-generated `uses.json`
(schema 3, 27 API items). Nothing was executed in a Minecraft game. The
`sunrise-stock-results.json` receipt and the three command logs preserve the fresh
proof; timings are for this isolated cloud run, not a matched compiler benchmark.
The official SDK preparation used the existing `../autoport/sunrise/prepare_sdk.py`
verification with the pinned publisher key (see `sunrise-sdk-signature.txt`).
The archive itself is not checked into QA; it was retained in the separate proof
output directory.

The matching Horizon release has no prebuilt stock CLI asset, so the exact,
unmodified official source (`b7fad5b4222906033b3a3621924169e9256b1eee`) was checked
out and built with `cargo build --locked -p cargo-horizon-mod` (7m00s, Rust
1.101.0). The [`horizon-sdk-receipt.json`](horizon-sdk-receipt.json) records the
independent publisher/root/role-signed authentication of the seven necessary
assets; [`verify_horizon_sdk.py`](verify_horizon_sdk.py) creates the fresh private
stock-tool cache with the unchanged signed release envelope and ordinary lock.
This metadata receipt alone is not a stock compilation. The actual native
`autoport-build` command subsequently passed current stock `check --uses`, `build`
and `fits --build` on the newly generated Horizon source candidate using exact
Rust 1.99.1. See [`horizon-stock-results.json`](horizon-stock-results.json).
The 9,597-byte final `.hmod` retains all nine input source/manifest/notice files
and adds only genuine `Cargo.lock` and `uses.json` (schema 1, 26 API items).
The raw candidate's stock fit correctly returned 2, while the final stock fit
returned 0; all nine stock refusal/no-overwrite guards passed. No compiled code
is embedded in this source package. Both targets still use ordinary stock native
compilation on the player's machine; no live game or registry release was tested.

To reproduce the fresh Horizon stock verification, obtain the exact official
source checkout at the SDK pin, the pinned official SDK release's `sdk.json`,
`surface.json`, `calls.json`, `api-source.tar.xz`, `build-data.tar.xz`, Linux
x86-64 API/runtime slices and signed `SHA256SUMS{,.sig}` under
`MIRROR/sdks/sdk-<pin>/`, and the current official signed `dist/releases.json`
under `MIRROR/dist/`. Use only an independently verified official checkout and
publisher data; do not substitute custom trust keys or altered release records.
With Python `cryptography`, Rust 1.99.1 (including `wasm32-unknown-unknown`), the
current native Hopper CLI and the stock tool built from the pinned source:

```sh
python3 blood/qa/package-current/verify_horizon_sdk.py "$HORIZON_SOURCE" \
  "$MIRROR" "$NEW_PRIVATE_GAME_HOME" /absolute/path/to/receipt.json
export HORIZON_HOME="$NEW_PRIVATE_GAME_HOME" HORIZON_SDK_BASE="$MIRROR/sdks"
export RUSTUP_TOOLCHAIN=1.99.1
python3 blood/cli/proof/stock_autoport.py --blood "$NATIVE_HOPPER" \
  --target horizon --candidate /absolute/path/to/new-proof/horizon/candidate.hmod \
  --tool "$HORIZON_SOURCE/target/debug/cargo-horizon-mod" \
  --work /absolute/path/to/private-work --out /absolute/path/to/result.json \
  --preserve /absolute/path/to/final.hmod
```

The `stock_autoport.py` proof also performs direct independent stock fit for the
preserved final archive, nine refusal/no-overwrite guards, and exact entry
comparison. It is an ordinary tool/package workflow: no game binaries or assets
are run and no software is published.
