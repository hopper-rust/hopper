# Hopper Modrinth policy in Blood 0.0.29

This package ports the deterministic portions of the original `core/src/mod_page.rs` and `core/src/modrinth.rs`. It is independent of the live Modrinth/GitHub transport and does not contact either service. The current Rust transport remains the authority for actual HTTP/TLS, download storage, and SHA-512 hashing. It must not be silently replaced by the fixture runner.

## Implemented

| Upstream function or responsibility | Native Blood API |
| --- | --- |
| Slug/ID and game-version handling | `slug`, `game_ok`, `request` |
| Project, file/hash, and versions endpoint addresses | `project_url`, `file_url`, `versions_url` |
| Project metadata and API response fields | `read_project`, `Project`, `Version`, `games_of`, `project_id_of_version` |
| Latest Minecraft release rather than latest upload | `newest_release`, `newest_index`, `pick`, `fabric_beside`, `pick_for_game` |
| Bulk version sorting and early completion | `as_listed`, `settled` |
| Primary file selection, usable ID, CDN and maximum-size validation | `plan`, `Ready`, `no_version` |
| License gate before constructing versions request | `resolve_project`, supplied `LicenseDecision` |
| Mod ID/name candidate handling | `named_candidates`, `named_project` |
| Response classification without transport | `HttpAnswer`, `json_answer`, `found`, `parse_response` |
| GitHub repository parsing and ref URLs | `github_repo`, `git_upload_pack_url`, `source_archive_url`, `encode_ref` |
| Git upload-pack v2 packet request and response prefix parser | `git_refs_request`, `read_refs` |
| Range request description, threshold, and rate-limit fallback policy | `range_header`, `expected_content_range`, `accepts_content_range`, `fetch_mode`, `retry_after_range` |

The version picker receives the original API's ordered JSON list; the bulk sorter reconstructs that order from publication timestamps. The distinction between 404/not found and other network failures is retained: only an explicit 404 can mean that Modrinth does not know a file. JSON response bodies are decoded with surrogate rejection. All generated addresses are strings for the transport to evaluate, not active requests.

The typed `LicenseDecision` must come from the existing Hopper license checker, not an arbitrary caller-supplied assertion. A stopped license only allows proceeding when the caller requested a private port and the license checker explicitly allows it. The first `Request` validates the target and game; `resolve_project` consumes the parsed project and already validated game and emits either a stopped decision or a description of the next version request.

## Build, test, and offline fixture runner

From the `blood/` workspace, run the available foundation library checks:

```sh
blood --frozen check
blood --frozen test modrinth --engine native
blood --frozen test modrinth --engine vm
blood lint modrinth
```

The reusable Modrinth package is imported by the checker in this foundation and cannot itself be selected as a workspace root CLI. The root fixture runner arrives with part 3 (integration; original series revision `d9b4b931166515463b6ad788be30b2d098343a56`). In that checkout, from `blood/`, build it using `blood --frozen build hopper.apps.modrinth.main -o modrinth/hopper-modrinth-probe`; then change to the `modrinth/` directory for the following examples. The native fixture runner accepts a JSON array of operations. It prints a corresponding array of `{"ok": true, "value": ..., "error": null}` or structured failures.

```json
[
  {"op":"slug","text":"https://modrinth.com/mod/sodium/versions"},
  {"op":"request","text":"sodium","game":"26.3"},
  {"op":"found","status":404}
]
```

```sh
./hopper-modrinth-probe examples.json
```

The `probe` operations are explicit in `probe.blood`; they include planning, metadata decoding, version ordering, Git packet decoding, and range/retry policy. They perform no network I/O.

## Differential verification

The offline oracle in `proof/rust` invokes the original Hopper project's public Rust Modrinth functions. It does not implement its own comparison model. The deterministic fixture script creates cases with both ordinary and malformed metadata, randomized version lists, snapshots, numeric releases, loader preferences, bounds, CDN checks, URL parsing, and exact result/error comparison.

```sh
# From the package directory in this fork. The oracle's manifest points to the
# original Rust core at the root of this checkout.
cargo build --manifest-path proof/rust/Cargo.toml --offline
python3 proof/differential.py ./hopper-modrinth-probe proof/rust/target/debug/hopper-modrinth-oracle
```

If the Rust checkout lives elsewhere, update only the oracle's local path dependency to point to the same pinned baseline; the test source itself remains unchanged. The generated `proof/cases.json` is reproducible from the script and does not need to be checked in.

Observed on Linux x86-64 with Blood 0.0.29:

- `blood --all-errors check`: success.
- 16/16 tests on the native engine; 16/16 on the VM. The settled-version invariant additionally enumerates all 780 lists of up to four fixture kinds and every nonempty prefix.
- `blood lint`: success; one advisory about the two boolean flags in the retry helper.
- Native executable build: success.
- 690/690 differential cases exactly matched the original Rust public API results, including error strings; zero differences (`proof/differential-results.json`).
- Git packet-level and response policy cases that call private original functions were ported as explicit unit tests, not counted in the public-API differential total.

## Remaining boundaries and deliberate differences

- HTTP/TLS requests, status/header acquisition, redirects, actual range reads, whole-file streaming, temporary-file lifecycle, cache integration and hashing stay in the Rust transport. This package cannot report that a project exists, a ZIP was downloaded, or a hash was verified by itself.
- Actual archive/source extraction and the current checker/generator remain separate modules. This package does not generate `.hmod` files.
- A supplied Range result must have the exact Content-Range header and exact byte length; short successful bodies fail closed here. Original `part` checked the header and read success, leaving some size checks to its Remote adapter.
- Malformed JSON is rejected; precise parser error wording can differ from serde_json.
- URL-building helpers mirror upstream deterministic string generation. Before using their outputs for real requests, the existing transport remains responsible for validating the final destination, redirects, response caps and trust boundaries. No new unreviewed TLS or cryptography path was introduced.
