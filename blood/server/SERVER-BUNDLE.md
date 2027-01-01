# Native local server package

The original `server/build.rs` copies the optional wasm-bindgen pair into Cargo's
OUT_DIR; `server/src/main.rs` embeds that pair and fixed pages/assets in its
Rust executable. The original arm64 server workflow builds the web checker,
server and CLI, then puts server, CLI, library and survey script into the
`server-latest` release.

The migration's **local native package** is built directly from Blood 0.0.29.
It retains the directory/tar layout and commands but uses a verified public
asset directory instead of claiming compile-time embedding in one ELF. Neither
Cargo, rustc nor wasm-bindgen is needed by the server or the built native
browser. The original production deployment workflow is intentionally not
changed by this local proof; there is no release upload or public server start.

From a trusted source checkout with pinned Blood 0.0.29, LLVM/LLD and the
verified Blood package cache configured:

```sh
BLOOD_JOBS=1 python3 blood/server/build_bundle.py build \
  --source . --out /absolute/new/hopper-native \
  --archive /absolute/new/hopper-server-x86_64-linux.tar.gz
python3 /absolute/new/hopper-native/verify-bundle.py verify /absolute/new/hopper-native
/absolute/new/hopper-native/hopper-server --listen 127.0.0.1:8080 --no-cache
```

The default builds the regular native CLI/backends using `blood/build.sh`
and browser using `blood/browser/build_browser.sh`. Add `--server-only`
to omit the CLI/backends/survey script, or `--no-browser` for the original
server's empty browser-artifact fallback. Use both flags to build the
smallest local package. Destinations must be new; they are never overwritten.
The compiler and package build lock are checked, staged files are regular,
and the manifest records exact file SHA-256, bytes, mode, native ELF machine
and required import-free WASM exports. The archive uses normalized tar
metadata. The manifest is a local integrity receipt, not a signature or
publisher authentication. Keep the compiler, source, package cache and
destination trusted; the script is not a sandbox for hostile checkout code
or concurrent filesystem mutation.

Native x86_64 Linux is actually tested. A native aarch64 Linux runner is
accepted by the builder and checked for the correct ELF machine, matching
the original arm64 release target; this report does not claim ARM compilation
or execution. Original Rust/wasm-bindgen deployment is independent.

The launcher works from outside the source checkout: it resolves its own
root, serves the bundled library/survey/pages, and selects the built Blood
browser pair. It still accepts original `--listen`, `--library`,
`--cache`, `--no-cache`, and ignored `--ports` options.
The listener remains exclusively loopback. Live Modrinth is explicit
`--live-modrinth`; reverse-proxy identity is trusted only with
`--trusted-cloudflare-proxy` in a private explicitly trusted ingress.
Installable Rust game mods and stock launcher compilation are independent.
Do not use these commands to publish/deploy automatically.

`SiteSnapshot.load` now preloads all seven rendered pages and fixed asset
bytes before listening, as the old embedded Rust binary did. CSS and social
image version hashes must match the loaded files. Runtime edits cannot change
already-versioned public bytes until restart. JSON map responses use the
Rust object-key order; the struct-order full library bytes remain unchanged.

The pinned 5,680-entry library regression
([proof](proof/bundle-test-v1.json)) builds a real native server and real
WASM, extracts the fresh archive, verifies the files, and runs the server
from outside its source tree with a restricted PATH containing no Blood,
Cargo, rustc or wasm-bindgen. Fourteen public responses are byte-identical
to the actual optimized original Rust loopback server, including:
4,929,904-byte full library, 4,240,660-byte entries list, survey, stats,
Unicode search, catalog, favicon/logo, CSS, social image, security.txt,
and sitemap. It exercises ten route/method/status cases including
`/ports/`, `/ports/foo/bar`, POST, OPTIONS and unknown API/HTML routes.
The deliberate preview notice remains in rendered HTML; encoded slash
`/ports%2Ffoo` is still rejected 400 by the pinned native HTTP parser
rather than original 404. It also loads the **actual served** Blood WASM
from HTTP into Node, executes the original worker's method signatures,
checks the real complete library, and exercises resource and known
code-bearing starter ZIP calls. The starter is an editable source project,
not a verified playable mod. A disposable post-start edit leaves existing
responses unchanged; integrity verification refuses the changed directory;
a restart adopts changed files. A separately built no-browser package
returns empty 404 for all three browser paths.

Reproduce the receipt using the unchanged original optimized Rust server:

```sh
python3 blood/server/smoke_bundle.py \
  --bundle /absolute/new/hopper-native \
  --archive /absolute/new/hopper-server-x86_64-linux.tar.gz \
  --rust /absolute/original/target/release/hopper-server \
  --source . --out /absolute/new/bundle-proof.json
```

Add `--no-browser-bundle /absolute/local/no-browser` to test a separately
built browser-free package. The receipt pins a real original dataset, not
every future upstream mapping update. Use the matching original checkout
and oracle for new datasets; the worker bridge fixture also pins its library
entry count. The wrapper's native CLI check/convert/port coverage is still
as documented by the CLI. Unsupported routes without a native replacement
fail closed when no compatibility executable is supplied.

## Cache behavior

`Cache.open` creates nested operator-owned directories recursively under
Linux, checks every existing path component no-follow, rejects parent
traversal, and falls back to memory when it cannot establish verified
ownership. The 500-result insertion cap, non-refreshing memory hits,
replacement ordering and 1 MiB disk-only rule are tested by
`production memory cap and large body policy`. `cache root safety and stale
report threshold` tests negative/future/overflow-safe age arithmetic,
the strict 30-day threshold, stale report deletion, retained ownership
marker and refused symlink ancestors. The native test suite now has
13 passing tests under Blood 0.0.29, no lint warnings in the changed files.
The Blood marker, bounded UTF-8 JSON report body and stricter allowed key
components deliberately do not consume Rust cache generations. No guarantee
against hostile concurrent local filesystem replacement is made.

A separate real TCP disk regression is provided:
```sh
python3 blood/server/smoke_cache.py --blood /absolute/hopper-server-blood \
  --root . --out /absolute/new/cache-proof.json
```
It uses explicitly labelled offline synthetic reports; does not contact
Modrinth or test unauthorized live traffic.
