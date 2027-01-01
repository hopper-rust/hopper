# Native original Hopper local-JAR port directory

For a local file Modrinth does **not** identify, the original `port` command
has an explicit native Blood mode on the verified Linux environment:

```sh
HOPPER_BLOOD_NATIVE_PORT=local blood/run.sh port original.jar \
  --out ./new-port --license MIT --target horizon --yes
```

Use the corresponding `--target sunrise`, optional original `--build` commit
or prefix, and original explicit `--private` option. The launcher uses the
native `hopper-generator upstream-project` backend, which the normal Blood
build/run scripts configure. Set `HOPPER_BLOOD_CORE_DATA_DIR` only when the
pinned repository's core/data directory cannot be discovered automatically.

The actual original local JAR is read once for authoritative hash identity,
license/report checks and native generation; the exact checked bytes are
passed to the native renderer in temporary storage. The source-less original
project is rendered privately before confirmation, preserving original
same-ID warning, explicit license consent, differing-license override prompt,
`--game` unused note, selected target build, report text, source note, and
file count. The independent frontend binds the normalized output root to the
original JAR metadata and checks the selected pinned target/game/mixins,
license, exact Cargo template/dependency shape, incomplete Rust source
identity, ZIP path/file types, and the original source-less file inventory.
Local unknown files never get a published external JAR reference. A private
port has neither copied language nor license files. No final user directory
is created before confirmed admission and consent.

Final directory creation is exclusive and files are created without
overwriting. The original starter project is in `--out`, not nested under an
extra archive folder. An I/O failure after exclusive output creation may
leave a partial directory (as in original Hopper); it is not claimed as
success and unrelated user files are never removed. This is an **incomplete
Rust-source starter**, not a mod package, SDK compile, install or gameplay
proof. No source repository is fetched in this lane. A file that Modrinth
identifies or a remote target is explicitly refused by native local mode
rather than bypassing its original published source workflow. Use the
explicit Rust compatibility lane for unfinished routes; there is no silent
Rust fallback following native refusal.

## Actual differential evidence

[original-local-port-results.json](proof/original-local-port-results.json):
30/30 pass. Twenty-one original Rust CLI cases compare status, complete
stdout/stderr after output-directory normalization, request paths, and every
project member byte. Twelve actual source directories, 105 project members
matched exactly (ordinary both target builds, historical Horizon, rich
language and notices, private no-copy, code-only, explicit same-ID consent).
Nine exact original refusal/no-write cases, two deliberate published/remote
scope refusals and seven forged-provider refusal cases also pass. Mock
providers are negative guards only, including wrong target pin/root, unsafe
path, extra build script/dependencies and empty Rust source.

Native archive and exclusive directory writer tests passed 2/2; pure VM
archive test 1/1. Final nonsemantic parent-path allocation cleanup is
covered by the direct native directory writer regression. The full actual
comparison is with the independently verified native original starter
renderer v2 and actual original Rust CLI, with only private loopback
Modrinth identity transport redirected. See [the renderer's original parity
proof](../generator/UPSTREAM-PROJECT.md). Arbitrary published source
acquisition, Java conversion, other platforms, and gameplay remain outside
this local lane.
