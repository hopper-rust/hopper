# One-file native server for Hopper’s public pages

Upstream compiles its public site, roadmap, survey and optional browser checker into its executable. This alternative packs the same fixed resources into a **native Blood Linux ELF** after linking. The server reads them directly from that executable once at startup; it does not unpack a directory, launch a wrapper, download anything, or need the sources on the deployment machine. **The mapping library is still an external input**, as in original Hopper. The ordinary loose-file server and the directory bundle remain available.

From the checkout, with Blood 0.0.29, fetched dependencies and a compatible Clang/LLD:

```sh
(cd blood && blood --frozen build hopper.server.main --release -o /tmp/hopper-server-base)
python3 blood/server/pack_site.py --server /tmp/hopper-server-base --out /tmp/hopper-server-packed
cd /tmp
./hopper-server-packed --embedded-site --original-pages --library /absolute/path/to/library --no-cache
```

The last command runs in stock offline page mode. Omit `--original-pages` for the labelled preview. No server-side live network checks are enabled by packing assets. The listener stays loopback-only. The pack includes Hopper's original MIT license. Distributors must still preserve applicable Blood and browser dependency notices.

By default, the worker, JavaScript and WASM routes have the original no-browser 404 behavior. To embed a trusted, matching browser build, choose **one** pack-time option:

- `--stock-web DIR`: upstream Rust-generated web files;
- `--blood-check-web DIR`: Blood check-only build;
- `--blood-starter-web DIR`: Blood checker/starter build.

The directory must contain `hopper_web.js` and `hopper_web_bg.wasm`. The packer checks that JS is nonempty UTF-8 and WASM has a v1 header, not that code is safe or matches the ABI. Use a browser build whose correctness you have independently established. Experimental Blood browser modes remain labelled and cannot select stock-only page presentation. Packed and loose browser options cannot be mixed.

## Format and trust boundary

The ELF code, entry point and program headers are untouched. After the ordinary executable come a one-byte browser mode and nineteen fixed, versioned resource slots. Each slot has a little-endian u64 payload length, SHA-256 of its fixed name, SHA-256 of its bytes, and the bytes. The footer is `HOPSITE1` plus a little-endian u64 total payload size. Name hashes reject a mismatched pack schema; the format never interprets input text as a filesystem path. The reader enforces the same per-resource bounds as loose-file startup, a 192 MiB aggregate limit, exact EOF, exact reads, and consistent optional pairs. The packer's new output must not exist and is published without overwriting an existing file. A checksum proves local consistency, not publisher identity; trust the input executable and sources. Pack before distribution signing. A corrupt pack fails startup rather than silently serving a different loose file.

## Reproduce

```sh
python3 blood/server/smoke_embedded_site.py /tmp/hopper-server-base \
  --rust /path/to/unchanged/no-browser/hopper-server \
  --out /tmp/hopper-embedded-proof.json
```

Add `--blood-web /absolute/path/to/a/fresh/blood-browser-build` to pack actual JS/WASM into a separate executable and run the Node worker bridge, including resource-only and code-bearing source-starter fixtures served by that executable.

The harness compares private loopback GET and HEAD bodies, statuses and response headers against both the loose Blood server and stock Rust where available. It starts the packed server from a clean independent working directory with only an explicit mapping-library argument, checks a separately packed **synthetic** optional browser pair, and rejects corrupted input. Serving those fixture bytes is not gameplay, browser execution or external-service validation. This packaging format targets Linux x86-64 and AArch64 ELF; only architectures actually exercised by a recorded run are verified.

### Recorded Linux x86-64 check

The [integration receipt](proof/embedded-site-v1.json) records the actual release
ELF and original Rust binary hashes. All 48 GET/HEAD observations matched loose
Blood and all 48 matched the original no-browser Rust status, body and selected
representation headers. The packed native browser passed the existing Node
worker bridge using all 6,343 mapping entries and resource-only and code-bearing
starter fixtures. The focused native pack tests passed 2/2 with no skips or
refusals. The no-browser pack added 5,011,393 bytes plus its 16-byte footer.
The checkout and stock build use the same pinned input files; this evidence is
specific to those Linux workflows and does not certify public deployment.
