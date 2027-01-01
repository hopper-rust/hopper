# Practical offline autoport request and doctor

The JSON request replaces long positional source-port commands. It is still
the same complete-only native Blood pipeline and actual official Rust stock
SDK checks. It does not broaden the supported Java or mod profiles.

## 1. Prepare trusted inputs

Build the Blood launcher and generator with Blood 0.0.29 using
`blood/build.sh` from the repository root. Use the actual separately trusted
official stock tools and their exact pinned SDK/cache environment.

For each target, obtain the exact original published JAR, corresponding
authorized MIT source archive ZIP (one enclosing repository root), raw
Modrinth project JSON object, and raw **single exact version** JSON object.
The version and project must each list the target's Minecraft game, and
the publication's selected JAR size and SHA-512 must match the actual JAR.

- Horizon: Minecraft 26.4.1,
  `b7fad5b4222906033b3a3621924169e9256b1eee`.
- Sunrise: Minecraft 26.3,
  `814d486a73389a36d02a4e5b1e04e43edd13a439`.

A game-specific JAR/source/version may differ between the targets.
Do not just reuse a 26.4.1 JAR for Sunrise without exact source/publication
evidence. Current complete-only support requires both original and source MIT
licenses and strict certified source/classfile coverage.

The capture helper is offline. With the verified repository identity and
source ref in hand, prepare the exact schema-1 metadata record:

```sh
blood/run.sh prepare-capture project.json version.json \
  https://github.com/OWNER/REPO tag v1.0.0 capture.json --source-mit
```

Use `branch` instead of `tag` when appropriate. This only composes an
explicit local metadata record, refuses project/version or repository identity mismatch,
duplicate fields, unsafe ref and non-MIT captured project license, and prints
the **observed** digest. The `--source-mit` flag is your assertion of separately
established source licensing. It does not fetch the raw records, prove that
they are truthful, verify the repository/ref/license independently or establish
a trusted digest merely because it hashes locally produced bytes.

Review and independently establish the source/archive/capture digests and tool
identity. Hashes verify the bytes you intended to trust, not the truth of the
metadata. For an observed local digest (Linux shell), `sha512sum FILE` and
`sha256sum TOOL` print the bytes' current hashes; use independently established
expected hashes in the request.

## 2. Save the request

Copy [autoport-request.example.json](examples/autoport-request.example.json)
to your working directory, fill its paths and exact trusted digest values,
and remove the other job if you only need one target. Paths are resolved
relative to the request JSON's directory, not the launcher's current directory.
The shared `library` must point to the actual local Hopper `library/`.
Each target's output parent must exist, and output base must be distinct,
without `.hmod`, `.smod`, or `.zip`. A request accepts schema 1, one or two
jobs, each target at most once, no unknown/duplicate fields or trailing JSON.
Lowercase hex SHA-512 is 128 characters and SHA-256 is 64 characters.
The example intentionally contains unusable placeholder trust values.

## 3. Preflight, then run

From repo root, after setting the stock SDK/cache environment:

```sh
blood/run.sh autoport-doctor /path/to/request.json
blood/run.sh autoport-request /path/to/request.json
```

The doctor returns JSON describing each target's pin/date/game, output path,
and actual trusted-local input analysis. It checks the configured native
generator file is a separate regular executable candidate, official stock
tool file's independently trusted hash, exact local input digests, library,
captured metadata and selected source through the real filesystem-only
native exporter inside disposable private storage. It never starts the
generator or stock tool, never publishes a candidate/package, and claims
only readiness to **attempt** the port. Tool execution availability, source
conversion completeness, gameplay, remote publication truth and registry
release signature remain unverified at this point.

The request preflights *all* jobs first, then serially runs the existing
complete-only trusted-local command. Each final stock package is individually
atomically published after actual official source check, build and pinned
package-fit verification; no intermediate candidate or compiled binary is
published. Unsupported, incomplete or failed targets stop the request with a
nonzero exit, with no hidden Rust converter fallback. If an earlier target
already succeeded, its verified archive remains intact; the whole request
is **not an all-or-nothing transaction**. Distinct output bases and existing
destination guards prevent overwrite.

Both targets still require the user-side official Rust launcher to compile
the source package. There is no live Modrinth/GitHub metadata lookup in this
workflow. Official stock SDK/cache acquisition is a separate explicitly
requested stock tool operation. The combined toolchain/cache configuration has
only been exercised in the Linux environment; native Windows tool installation,
paths, and stock SDK execution have not been validated.

## Evidence

- [autoport-request-input-results.json](proof/autoport-request-input-results.json):
  two actual raw capture reconstructions, both-target actual offline doctor
  with no generator/stock execution, 21 refusal/no-overwrite guards.
- Two focused Blood VM and native tests each for exact request/capture schema.
- The full scope and existing stock boundaries are in
  [AUTOPORT-LOCAL-VERIFIED.md](AUTOPORT-LOCAL-VERIFIED.md) and
  [AUTOPORT-STATEFUL.md](AUTOPORT-STATEFUL.md).
- [autoport-request-stock-results.json](proof/autoport-request-stock-results.json):
  actual single two-job request ran Horizon and Sunrise in one process,
  stock checks + builds + pinned independent package fits all succeeded.
  Outputs were official source-only 10,198-byte `.hmod` and 7,423-byte
  `.smod`, respectively. Each retained the newly prepared controlled local
  provenance notice; Horizon added official Cargo.lock/uses.json, Sunrise
  added uses.json only. No compiled binary, gameplay or registry claim.
  All 22 refusal/no-overwrite guards passed.
