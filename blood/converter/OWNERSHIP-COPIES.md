# Whole-supplied-source primitive ownership and content copies

See also [retained repeated helper calls and interface constants](RETAINED-FIELD-PARITY.md) for the subsequent checked ownership extension.

This Blood 0.0.29 slice extends Hopper's structural converter, following the
public Rust logic in `core/src/convert/{own.rs,state.rs,copies.rs}` where its
restricted source model can establish the necessary ownership. It is not
a general Java type checker, arbitrary source translator, or native game
runtime. Unsupported code remains Java TODO and `complete` remains false.

## Global primitive-state transaction

The earlier converter could admit a field only when one supplied Java file
and one listener contained all its lexical uses. The new bounded planner
discovers direct primitive field declarations and exact known Fabric client
tick listeners across all successfully lexed supplied sources. It also uses
the established private method-reference resolver, provided that method
has one lexical registration reference and no other observed call.

The admitted field subset is:

- Private/package-static boolean, int and long with default or narrow literal
  initialization. An unrelated successfully parsed Java file no longer
  prevents a private field from being migrated.
- Static final literal boolean/integer/string constants, including public
  constants resolved by explicit class/package/import identity; the preceding
  fixed-width constant folding rules are unchanged.
- A private nonfinal primitive instance field in the exact singleton-like
  `class X implements ClientModInitializer` shape when no direct constructor
  call or constructor reference is seen in the supplied source. This is the
  intentionally narrow Fabric initializer case, not arbitrary object state.
- Exact field references to the same lexical class; exact package-qualified
  or same-package static class references; and explicit unambiguous static
  imports of accessible fields/constants in supplied source. Unknown
  receivers, instance-style access through another object, ambiguous wildcard
  imports, receiver shadowing, inaccessible/private cross-class references,
  inherited-field ambiguity, unsupported modifiers/types and arbitrary
  instance construction are not inferred.
- Multiple admitted tick listeners can share the same field. The generated
  atomics are declared once and deterministically ordered. If two distinct
  retained variables have the same Rust base name, class prefixes and trailing
  underscores resolve the collision, including a field named `ID`.

Before emitting any shared state, every listener using it is preflighted
through the actual native converter for both Horizon and Sunrise. Every
mutable field use must lie inside an eligible listener span; an actual
converted write must be emitted somewhere in the admitted component.
If any preflight leaves an unresolved statement, loses a field declaration,
or has unsafe control flow, the field candidates for that listener are
removed globally and the connected uses rechecked. The converter iterates
this removal until stable within a fixed bound. A field that fails in one
listener cannot keep an executable write in another.

Actual writes outside admitted listener bodies, including through an explicit
static import, wildcard static import or instance-style static reference,
disqualify retained mutable state. Reflection-like source references
(`getDeclaredFields`, `forName`, `getClass`, etc.) and a candidate's class
literal conservatively defeat the proof. The exact
`LoggerFactory.getLogger(Owner.class)` shape is admitted as an ordinary
logger name, not reflective access. With any missing/failed source parse,
the global state proof is disabled. Planning is bounded to 128 sources,
100,000 tokens, fewer than 128 fields and fewer than 128 eligible listeners.

This analysis concerns the supplied source only. It cannot prove absence
of external bytecode, runtime reflection, dynamic class loading, omitted
classes, arbitrary helper method execution, or general Java aliasing. Public
mutable fields, non-tick listeners, arbitrary initializer logic, dynamically
created singleton lookalikes and unsupported state types are not converted.
The per-listener local state/collection transaction remains intact.

## Versioned Java source copies

The existing `one_of_each` selector keeps the original relative source
order, prefers the requested Minecraft version/range, loader and a source
folder, drops other version-specific classes, and preserves the behavior for
unrecognized game versions. A subtle equal-end-span fallback now exactly
matches Rust's ordered-set maximum selection: where no span contains the
requested version, two previous spans with the same end select the one with
the greatest start.

All eleven actual Rust core copy fixtures match, including exact and patch
versions, wide ranges, fallback, equal-end spans, both loader preferences,
version-like package names and mixed folder naming. Rust's actual public
`one_of_each` oracle is used, not a Python approximation.

## Optional text resource/config fragment selection

This is a new, separate native content-selection utility, not an original
Rust Java-copy feature. It uses the same version-folder ranking to select
one *supplied text fragment* per logical path after a `resources/` segment.
The text is returned byte-for-byte at the UTF-8 string level, including
line endings and Unicode. There is no filesystem access, network retrieval,
JSON/TOML rewrite, archive extraction or creation, execution, resource
transformation, or game launch.

Public API: `select_fragments(files, game, loader)`, accepting
`SourceFragment {path, text}` and returning
`SelectedFragment {source_path, path, text}`. The existing converter CLI
JSON accepts optional input:

```json
{
  "files": [],
  "game": "26.4",
  "loader": "fabric",
  "resources": [
    {"path":"src/main/resources/assets/demo/lang/en_us.json","text":"{\"key\":\"base\"}\n"},
    {"path":"versions/26.4/src/main/resources/assets/demo/lang/en_us.json","text":"{\"key\":\"new\"}\n"}
  ]
}
```

The returned `resource_fragments` array identifies both the original
source path and safe logical resource path with the exact selected text.
An explicit recognized game and loader are required; user-supplied
preselected results cannot bypass selection. Only text/config-like extensions
(.json, .toml, .properties, .lang, .mcmeta, .txt, .yaml, .yml) are allowed.
Relative ASCII path segments are required; absolute/drive paths, backslashes,
traversal, controls, Windows reserved device names and unsupported formats
are rejected. The cap is 4096 fragments, 1 MiB text per fragment and a
16 MiB aggregate. The selected text is just data and is not a claim that its
format is valid or that it can be automatically used as HMod assets. Existing
file-array and version-selection requests remain compatible and return an
empty resource-fragment list.

## Verified evidence

| Check | Result |
|---|---:|
| New 22 actual Rust CLI six-field state differential fixtures | 17/22 exact |
| New direct actual Rust core nine-field fixtures (includes variables/settings/Sunrise) | 17/22 exact |
| New actual Rust core Java source-copy fixtures | 11/11 exact |
| Blood package tests in VM | 85/85 |
| Blood package tests in optimized native engine | 85/85 |
| Generated Rust atomic-state fragments compiled and executed | 12/12 |
| Native JSON text resource-copy boundary contracts | 5/5 |
| Prior baseline, Mixin, state, config, event | 17/21, 14/14, 19/29, 12/24, 20/27 (all unchanged) |

The five nonexact new state cases have complete output in
`own-differential-results.json`: two explicit static-import cases now
translate where the upstream converter leaves the references Java; the
constructed singleton case retains a connected state transaction rather than
partially converting one independent-looking statement; public mutable
fields and an incomplete lexical source disable unsafe proof. The latter
three are conscious conservative divergences. The remaining 17 state cases,
including shared state, cross-file qualified references, singleton private
instance fields, duplicate names/reserved ID, external writes, reflection,
logger literals and multi-file private method references, match both actual
Rust projections exactly.

The 12 emitted Rust harnesses compile and execute the actual generated
declarations and hook bodies. They assert shared increments/reset,
read-only listener observation, 32-bit atomics, explicit widening to 64-bit
state, cross-file/imported values, deterministic collision names and private
helper state with the real Rust 1.101.0 implementation. They do not link a
Horizon/Sunrise SDK or execute Minecraft.

The content-copy extension has independent native CLI tests for loader
choice, version choice, exact Unicode and CRLF bytes, unsafe path and
unsupported type omission, missing game/loader rejection, untrusted
preselection and the individual size bound. No equivalent upstream resource
selector is asserted.

## Reproduce

The evidence uses Blood 0.0.29, Clang/LLD 19.1.7 and Rust 1.101.0 with the
pinned upstream Hopper source (phase-three f489b1c). The standalone converter:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native --release
blood build converter.main --release -o /tmp/hopper-converter
```

The small `own_oracle.rs` adapter uses the actual public Rust converter
and `one_of_each` functions. Build it as src/main.rs of a temporary Cargo
package with `hopper-core = { path = "/path/to/pinned/hopper/core",
features = ["convert"] }` and `serde_json = "1"`, using the existing offline
Cargo cache.

```sh
python3 own_differential.py --rust /path/to/hopper --blood /tmp/hopper-converter --oracle /path/to/hopper-own-oracle --upstream /path/to/pinned/hopper > own-differential-results.json
python3 own_generated_rust.py --rustc /path/to/rustc --report own-differential-results.json
python3 fragment_contract.py --blood /tmp/hopper-converter
```

The prior actual CLI/core regression evidence remains separately saved.
No network access, actual game execution or remote publication occurred.
