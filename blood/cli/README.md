# Blood CLI and Hopper server boundary

For the original native check command, native Linux default network behavior, and verified compatibility limits, see [FRONT-DOOR.md](FRONT-DOOR.md).
For the supervised native survey worker, see [WORKER.md](WORKER.md). For the non-writing port review and verified package/starter writer, see [PORT-FRONT.md](PORT-FRONT.md).

Package `hopper.cli`, targeting Blood 0.0.29. Native commands:

- `builds` lists Horizon/Sunrise builds from the original TOML files at the pinned upstream commit. Tests compare exact text, order, newest marks and JSON semantics.
- `api-builds` returns the native JSON body matching upstream `GET /api/builds`, without HTTP.
- `routes` and `route-probe GET /api/builds` describe migration boundaries. An actual HTTP preview is implemented by the separate Blood server package; see [server README](../server/README.md). Public library/survey/roadmap HTTP data is native. The original CLI check requests its usual Modrinth lookup and now uses Blood by default on verified Linux; experimental native Blood browser checks remain explicit opt-ins; the original Rust server and Rust browser starter path remain available.
- The CLI parses `check`, `port`, `convert`, and `worker` options, understands Horizon/Sunrise and build IDs, requires a port output directory, checks local files and the 200 MiB limit and refuses existing output. On verified Linux, the original check, convert, port and admitted worker routes now default to native Blood. The native starter and converter still cover a bounded subset; incomplete outputs are not certified mods. The original Rust compatibility backend is explicit, not an automatic retry.

## Build and test

From the package directory or the workspace pinned to Blood 0.0.29:

```sh
blood check
blood test --engine vm
blood test --engine native
blood lint
blood build hopper.cli.main --release -o ./hopper-blood
./hopper-blood builds
./hopper-blood api-builds
python3 cli/smoke_cli.py ./hopper-blood /path/to/pinned/hopper
```

When running within the package directory, use `./smoke_cli.py` instead. Keep Blood's cache outside the checkout. Refresh the build catalog separately with `python3 generate_catalog.py /path/to/pinned/hopper`; regenerating from a changed upstream requires updating the catalog tests.

## Full commands through an explicit backend

```sh
# No shell interpolation: each argument is transmitted as its own raw argv element.
export HOPPER_RUST_BIN=/absolute/path/to/upstream/target/release/hopper
export HOPPER_RUST_SERVER_BIN=/absolute/path/to/upstream/target/release/hopper-server
HOPPER_BLOOD_NATIVE_CHECK=rust ./hopper-blood check sodium --json
HOPPER_BLOOD_NATIVE_PORT=rust ./hopper-blood port modrinth-slug --out ./new-port --target sunrise
HOPPER_BLOOD_NATIVE_CONVERT=rust ./hopper-blood convert ./java-source --json
HOPPER_BLOOD_NATIVE_SERVER=rust ./hopper-blood server --listen 127.0.0.1:8080 --library ./library
```

The backend inherits stdin, stdout, and stderr rather than capturing them, preserving interactive license questions, JSON output, NDJSON worker communication and long-lived servers. Delegation diagnostics go only to stderr. The launcher propagates child exit status; a signal is conventionally reported as 128 + signal. A backend path must be absolute; symbolic and hard links back to the launcher are refused. A missing or inaccessible backend returns status 69 and an error. Nothing is downloaded, no report is fabricated and no port files are written by the launcher on refusal.

## Explicit experimental Blood modes

These require the corresponding compiled native packages and **do not replace full upstream semantics**:

```sh
export HOPPER_BLOOD_CHECKER_BIN=/absolute/path/to/hopper-checker
export HOPPER_BLOOD_CONVERTER_BIN=/absolute/path/to/hopper-converter
export HOPPER_BLOOD_GENERATOR_BIN=/absolute/path/to/hopper-generator
export HOPPER_BLOOD_SERVER_BIN=/absolute/path/to/hopper-server-blood
export HOPPER_BLOOD_MODRINTH_BIN=/absolute/path/to/hopper-modrinth-probe
export HOPPER_BLOOD_SOURCE_BIN=/absolute/path/to/hopper-source
export HOPPER_BLOOD_SERVER_DATA_BIN=/absolute/path/to/hopper-server-data
./hopper-blood inspect-mapping LIBRARY_PATH CLASS [MEMBER] [TARGET]
./hopper-blood check-blood LIBRARY_PATH --jar MOD.jar SPDX [--private]
# JSON list of {path,text} on stdin
./hopper-blood convert-subset < java-files.json
./hopper-blood generate-demo ID NAME OUTPUT.hmod
./hopper-blood server-native /path/to/pinned/hopper 8080
# Offline policy fixture input, not a live Modrinth request:
./hopper-blood modrinth-policy cases.json
# Local bounded archive inspection, with explicit license and private-mode policy:
./hopper-blood source-tools analysis-list MOD.jar MIT false
./hopper-blood source-tools source-list SOURCE.zip fabric MIT false
./hopper-blood source-tools range-probe MOD.jar 0 16
# Pure page/search/limiter diagnostics; no new HTTP listener:
./hopper-blood server-data roadmap /path/to/pinned/hopper/ROADMAP.md
./hopper-blood server-data survey-find /path/to/pinned/hopper/survey/all/survey.json "sodium"
```

The `check-blood` command reads a local JAR in the native checker without network access. Its analysis and JSON structure are not yet fully equivalent to the original `check`; the SPDX license is supplied by the user and is not verified on Modrinth. The [Modrinth policy](../modrinth/README.md), [source tools](../source/README.md), and [server data](../server-data/README.md) commands delegate only to the explicitly chosen Blood executables; they do not silently invoke live network requests or claim complete Modrinth/HTTP parity. CLI tests use controlled fake backends to assert argv, stdin, stdout, stderr and exit code. These prove the transport contract, not full feature parity of those modules. The project does not claim complete end-to-end Blood replacement of check, port, convert or HTTP. Native mod Rust source and the Rust launcher intentionally remain Rust.

## Upstream parity smoke

An additional real integration check passed with upstream Rust binaries compiled using Rust 1.101.0:

```sh
python3 smoke_rust.py ./hopper-blood /path/to/rust/hopper /path/to/rust/hopper-server /path/to/pinned/hopper
```

It verifies exact native `builds` text equality with Rust, semantic JSON equality for upstream and delegated `convert` on a tiny Java file, and JSON equality between native Blood and the real Rust server's loopback `GET /api/builds`. No Modrinth calls are made.

### Automatic routing between the existing native port starters

Set `HOPPER_BLOOD_NATIVE_PORT=auto` to select the already implemented Blood route for an original `port` request. A remote Modrinth slug/link selects the published path. An explicit local JAR is first checked by its exact SHA-512 to distinguish a Modrinth-known publication from an unverified local file. The selected route independently revalidates the identity and license; an uncertain or failed lookup never switches to an unverified route or invokes Rust. Local automatic selection has an extra identity lookup compared with explicitly choosing `local` or `published`. The existing consent, digest, output-path checks, source-linked restrictions and unfinished-starter boundary remain unchanged. This is not an installable-mod generator. This automatic native selection is the current default on the verified Linux build. Set `HOPPER_BLOOD_NATIVE_PORT=rust` only when explicitly comparing against the original implementation.

To verify the dispatch and preflight independently of Modrinth, run `blood test --engine native -k 'native auto port'` in `blood/cli` (the tests provide explicit synthetic network responses) and `python3 blood/cli/smoke_native_port_route.py /absolute/path/to/built/hopper-blood` from the fork root. Neither exercises a complete successful source port or game launch.

### Published local JAR with independently verified linked MIT source

```sh
hopper-blood port ./original.jar --fetch-source --source-license MIT \
  --source-url https://github.com/OWNER/REPO --out ./starter \
  --target horizon
```

With a local JAR, the explicit flag requires a known Modrinth publication. Independently verify
the linked repository's MIT license first. The canonical repository URL must
match Modrinth's linked repository; both the registry/JAR license and the
downloaded source archive must satisfy the existing complete canonical MIT
notice and archive-path rules. This route performs one exact SHA-512 file
lookup and matching project lookup, selects the original version-specific
source once, and never downloads the already-present JAR again. Git refs and
source archive redirects are refused rather than trusting a different repo;
license, identity and integrity failures do not fall back to another branch
or produce a project.

The chosen source files use the existing native AST converter and validated
original-project renderer. The receipt records the selected ref/URL, the
actual downloaded archive digest (not independently attested), the original
JAR digest and pinned SDK. It preserves source notices. The generated project
is an **incomplete Rust-source starter**, not an installable or certified mod.
Review and compile it with the stock target SDK; source/bytecode equality and
gameplay are not verified. Private, unknown-publication and closed-license
ports cannot use this route. The independent offline `port-source` and
published `--source-archive` routes remain separate; no implicit GitHub fetch
occurs on an ordinary `port` command without this opt-in.

The [linked-source CLI loopback proof](proof/online-source-port-results.json)
executed four real native starter writes: exact preferred tag and better
default-branch source on both Horizon and Sunrise. Original Rust source
selection agreed on the URL, game and ordered Java files. The original
project comparison found **44/48 exact members**; the only differences were
four copies of the same existing Helper class writer output: empty constructor
spacing and Java-width wrapping addition rather than Rust's bare addition.
Both emitted Rust modules were compiled and compared over 401 nonoverflowing
inputs per project (1,604 matched pairs). The receipt preserves the actual
diffs, not a blanket ZIP or full gameplay equivalence claim.

Nineteen denial/no-write controls passed, including both same-host redirect
attempts (no follow/fallback), unknown or wrong identity, closed/absent MIT
notices, a case collision, symlink, rate limit, invalid flags, existing output,
and a default source-linked port without opt-in. An independently hashed
offline starter retained its schema-1 receipt and source notices with no
network activity. All 54 observed metadata/Git requests used the disposable
test-only authenticated loopback listener; **no CDN JAR requests** occurred.

To reproduce, use a separate disposable checkout with the same source and
materialized pinned Blood parser dependencies (the harness inserts only a
test-only TLS socket/CA routing shim into that copy and restores it):

```sh
python3 blood/cli/proof/online_source_port_tls.py \
  --repo . --build-tree /path/to/disposable-checkout \
  --out /tmp/online-source-port-results.json
```

The same explicit online source route also accepts a Modrinth slug or link:

```sh
hopper-blood port https://modrinth.com/mod/EXAMPLE --fetch-source \
  --source-license MIT --source-url https://github.com/OWNER/REPO \
  --game 26.3 --target sunrise --out ./starter
```

Independently verify the linked repository's MIT terms before using this
command. The native route first checks the project ID, canonical slug and
repository/license, then uses the original Hopper version and primary-file
selection (including `--game`). Every listed version must belong to that
project; ambiguous version IDs, primary files, exact-file identities, and
missing SHA-512/size are refused. The chosen CDN JAR is downloaded **once**,
with no redirects, then its bytes are independently hashed and size-checked.
The same validated bytes and class scan enter the strict MIT source-fitting and
starter-generation path. Git-ref and archive redirects, mismatched repo or
digest, contradictory/missing MIT notices and unsafe paths all refuse output.

Remote receipt schema 3 records the selected Modrinth version ID, file name,
CDN URL, byte size and measured original JAR SHA-512 as well as the selected
source ref and measured source ZIP SHA-512. Local published requests retain
their schema-2 receipt; independently digested offline requests retain
schema 1. The source archive digest is a measurement, not an independent
attestation of source/bytecode equality. No automated GitHub fetch is added to
ordinary `port` without opt-in, and no stock SDK compile, game execution or
installable package is claimed.

The [remote linked-source CLI proof](proof/remote-source-port-results.json)
executed four real native remote starter writes (tag-full and better HEAD,
both targets, slug and link). The unchanged original Rust version selector
picked exactly the same Fabric primary file despite an earlier NeoForge
record, including explicit game selection, and original source fitting
agreed on the selected source URL/game and ordered Java paths. Each success
made exactly one CDN JAR request and verified the measured full SHA-512 and
length. Across 48 original project members, 44 were byte-exact; the four
copies of one existing Helper class module differed only in empty constructor
spacing and Java-width wrapping addition. Fresh compiled Rust helpers matched
401 nonoverflowing inputs each (1,604 paired cases). The receipt retains the
actual source differences and does not claim complete ZIP or game equivalence.

Both prior local source routes also passed (schema 2 and no CDN requests).
Thirty-one no-output controls passed, including dot-segment slug refusal
before network access, mismatch/ambiguity of project/version/primary file/
hash/size, failed hash after an actual CDN request, redirects at every strict
endpoint, canonical MIT/source repo/private/unsafe archive/rate-limit guards,
and ordinary remote port without source opt-in (no GitHub request). There
were 93 total authenticated loopback requests; 14 CDN request attempts
include negative controls and the ordinary-path check, with exactly four
verified successful remote source-project downloads. No live services were
contacted.

```sh
python3 blood/cli/proof/remote_source_port_tls.py --repo . \
  --build-tree /path/to/disposable-checkout \
  --out /tmp/remote-source-port-results.json
```
