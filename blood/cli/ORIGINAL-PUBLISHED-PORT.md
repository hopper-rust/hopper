# Native original Hopper published port directory

The original source-less published or private starter workflow now has a
separate explicit native mode on verified Linux:

```sh
HOPPER_BLOOD_NATIVE_PORT=published blood/run.sh port my-modrinth-slug \
  --out ./new-port --target sunrise
```

A local JAR known to Modrinth is also admitted through the same mode. The
actual hash lookup must describe the exact JAR SHA-512 and size, or the
remote selected JAR download must independently verify its declared
SHA-512 and size. The registry license counts. Unknown local files belong
to `HOPPER_BLOOD_NATIVE_PORT=local`. The pinned original build catalogue
selects the newest fitting game-specific build, exact named build or the
original newest fallback, and preserves the version-mismatch and known
local `--license` / `--game` messages. A private project copies no original
assets/licenses, fetches no source even when a link exists, and keeps the
original private source note.

The real native original-project generator produces the normal incomplete
Rust-source directory. The independent frontend checks the original mod
ID, pinned SDK/target/game/mixins, Cargo dependency template, source
identity and safe inventory. The published external-resource manifest,
including the exact independently verified original SHA-512, is recomputed
from the native original resource selector and compared byte-for-byte.
An initial raw empty resource directory is not a real file: this CLI route
omits directory entries only in a private generator view, preserving each
actual compressed ZIP file entry. The reported original SHA-512 remains
that of the actual full original JAR. This preserves the original slim
port semantics without changing the renderer's independently tested raw
API. Copied notices/language and the final directory are controlled by the
same exact exclusive source-project publication path as the local route.

A public project linking source code is **not** silently treated as a
source-less project. This phase refuses before generation and reports the
separate source-linked compatibility route boundary. No automatic Rust
fallback, source/license override, complete-mod claim, .hmod/.smod,
compilation, installation or gameplay status. See [ORIGINAL-LOCAL-PORT.md](ORIGINAL-LOCAL-PORT.md).

## Actual differential

[original-published-port-results.json](proof/original-published-port-results.json)
passed 27/27 cases. Twenty strict actual original Rust CLI comparisons
matched stdout/stderr/status, actual fixture request paths, and whole output
member bytes: fourteen real starter directories, 112 exact project files,
including both games, game-specific/newest mismatch, known local JAR,
private and linked-source private, and empty-directory resource edge. Six
original refusals were exact. Four deliberate stronger license or source/local
scope refusals and three forged external SHA/resource-selector/omission
archive guards passed. Actual renderer v2, actual original CLI; only private
loopback identities/downloads supplied synthetic fixture bytes.

Three focused pure VM and native tests each passed: publication digest/size,
compressed-byte preserving raw directory omission, and exact independently
computed external manifest validation. This is bounded original starter
workflow parity rather than arbitrary source conversion or installability.
