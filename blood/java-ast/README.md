# Pinned native Java AST front end

This package is the parser-first gate for Hopper's Java-to-Horizon/Sunrise
auto-porter. It is **not** a Java type checker or the automatic porter itself.
It obtains the same complete syntax tree that original Hopper's
`core/src/convert/mod.rs` obtains from Tree-sitter. The semantic and code
generation phases must separately prove their supported API, ownership,
control-flow and emitted SDK behavior before admitting a port.

## Implementation and provenance

The implementation is Blood 0.0.29 and a narrow C ABI to the original
Tree-sitter engine and generated Java grammar. The native executable does not
start, link to, or require the original Rust converter or Rust bindings.
The separate `oracle/` program uses Rust exclusively to verify parser output.

These C sources are pinned to the exact versions in Hopper's original
`Cargo.lock`, not a later grammar:

| Dependency | Version | Original upstream commit | SHA-256 of crate archive |
|---|---|---|---|
| [tree-sitter](https://github.com/tree-sitter/tree-sitter/tree/da6fe9beb4f7f67beb75914ca8e0d48ae48d6406) | 0.25.10 | da6fe9beb4f7f67beb75914ca8e0d48ae48d6406 | 78f873475d258561b06f1c595d93308a7ed124d9977cb26b148c2084a4a3cc87 |
| [tree-sitter-java](https://github.com/tree-sitter/tree-sitter-java/tree/94703d5a6bed02b98e438d7cad1136c01a60ba2c) | 0.23.5 | 94703d5a6bed02b98e438d7cad1136c01a60ba2c | 0aa6cbcdc8c679b214e616fd3300da67da0e492e066df01bcf5a5921a71e90d6 |

The original top-level MIT notices are in
`vendor/tree-sitter/LICENSE` and `vendor/java/LICENSE`; Unicode/ICU's
separate license notice is in `vendor/tree-sitter/src/unicode/LICENSE`.
The exact selected native source inputs and licenses are also in the
deterministic gzip archive `vendor-sources.tar.gz`; its SHA-256 is
`690ab9e1a1afc20d263b1d6ee657b99c4b403f5d3701e844ccd20049ee1f2711`.
The source file inventory and per-file SHA-256 checksums are in
`vendor-files.sha256`. No Rust code from either crate is bundled in the
native source archive. The runtime C sources are unmodified.

`parser_shim.c` creates a Tree-sitter parser per call, parses UTF-8 with the
pinned Java grammar, and iteratively traverses the complete tree using
TSTreeCursor. It produces stable preorder indices and C scalar metadata;
the shim has no Java semantic rules. Blood copies all nodes, flags, field
names, child lists and source strings into a snapshot, verifies bounds, parent
and sibling consistency, and releases the C handle. No C pointer is exposed
through the returned AST types. The low-level `ParserC` service is an internal
trusted FFI boundary; consumers must use the high-level parse functions.
The C parser's root, child and field ordering is preserved; no AST nodes are
filtered or invented.

## Build and offline materialization

From the `blood/` workspace, with the pinned `blood 0.0.29` and a supported native C
toolchain (verified Linux x86-64):

```sh
python3 java-ast/materialize_vendor.py
python3 java-ast/materialize_vendor.py --verify-only
blood --frozen check
blood --frozen test java-ast --engine native
```

Materialization needs only Python's standard library. It validates the
compressed archive hash and every expected file before compiling. It works
offline in a clean checkout. If the bundle is unavailable, the script can
use exact crate archives from a local cache; when not present locally, the
only network downloads are pinned crates from static.crates.io, verified
against both lockfile and per-file hashes.

```sh
python3 java-ast/materialize_vendor.py --crate-dir /path/to/registry/cache/index.crates.io-1949cf8c6b5b557f
```

The deterministic bundle was created as follows:

```sh
(cd java-ast && tar --sort=name --format=ustar --mtime=@0 --owner=0 --group=0 --numeric-owner -cf - vendor | gzip -n -9 > vendor-sources.tar.gz)
sha256sum java-ast/vendor-sources.tar.gz
```

The foundation already includes `java-ast` in its workspace. Run
`python3 java-ast/materialize_vendor.py` from `blood/` before package
resolution, compilation or verification. It exposes a library and `cli_main`,
not a runnable root executable in this part. The standalone CLI wrapper arrives in part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`).
After that part, from `blood/` run
`blood --frozen build hopper.java_apps.java_ast.main --release -o /tmp/hopper-java-ast`. Direct dependents
must explicitly allow its four native FFI symbols:

```blood
Dep { name: "hopper.java_ast", source: .Path { path: "../java-ast" }, allow_ffi: true }
```

An apps/root-entry wrapper may invoke the package CLI with:

```blood
pub fn main() -> u8 needs { std.sys.Stdio } {
    provide { java_ast.ParserC } { java_ast.cli_main() }
}
```

Blood VM cannot execute the external C service; the native test engine is
required. No Rust compiler is needed to build or use this parser, although
the original Rust toolchain is needed for the test-only differential oracle.
Cross-target, WASM and game-runtime portability are **not verified** here.

## Normalized API

Namespace `java_ast`; package `hopper.java_ast`.

- `SourceFile { path: str, text: str }`
- `AstProject { files: Vec<AstFile> }`
- `AstFile { path: str, text: str, root: u64, nodes: Vec<AstNode> }`
- `AstNode { kind: str, start: u64, end: u64, field: Option<str>, children: Vec<u64>, parent: Option<u64>, named: bool, extra: bool, error: bool, missing: bool, has_error: bool }`
- `parse_java(path: str, text: str) -> Result<AstFile, str> needs { ParserC }`
- `parse_project(files: [SourceFile]) -> Result<AstProject, str> needs { ParserC }`
- `child_by_field(file: AstFile, node: u64, field: str) -> Option<u64>`
- `named_children(file: AstFile, node: u64) -> Vec<u64>`
- `node_text(file: AstFile, node: u64) -> Option<str>`

The FileId is the index in `AstProject.files`. The NodeId is the index in
that file's `nodes`; its root is always 0. IDs are scoped to one snapshot,
not valid for another revision. All offsets are UTF-8 byte positions
(`start` inclusive, `end` exclusive); Unicode is not converted to
codepoint or UTF-16 offsets. Text is preserved verbatim, including CRLF.
All children, including anonymous punctuation and comments, are in parser
order. The `field` belongs to the edge from its parent and can repeat
(e.g., `declarator`). JSON null denotes missing field or root parent.
These are owned read-only snapshots by API convention, not an editable tree.
The semantic layer must not use source positions as global NodeIds.

A recovery tree is returned for malformed Java; look at `root.has_error`,
not success of the parse call alone. The complete raw recovery data is useful
for diagnostics, but it does not prove source eligibility for code emission.
As in pinned Rust Tree-sitter, `child_by_field` returns no match on an
`ERROR` node even when that node's cursor children have inherited edge
labels. Source that is syntactically valid can still fail Java type checking,
be outside verified SDK mappings, or be unsupported in conversion.

After the Java-app wrapper is available in part 2, the CLI reads a JSON list from standard input and writes an AstProject.
Malformed JSON or rejected resource constraints return exit 1, diagnostic
on stderr, and no project on stdout:

```sh
printf '%s' '[{"path":"p/Demo.java","text":"package p; class Demo { int x=1; }"}]' | /tmp/hopper-java-ast
```

## Bounds and responsibility

- 8 MiB UTF-8 source per file, 32 MiB combined project source, 4096 files,
  1,000,000 visible nodes per file and per project, maximum tree depth 2048
  edges; duplicate logical paths rejected.
- A pinned Tree-sitter timeout of 5 seconds per file rejects unfinished
  parsing. The CLI also caps JSON input at 64 MiB.
- Parse timeout, invalid parser status, traversal limits or arena allocation
  failure return an explicit error; no partial AST is returned.
- These constraints guard the adapter and its output. They are not a hard
  process RSS cap, operating-system sandbox, total project deadline, or
  formal memory-safety proof of Tree-sitter C. Run untrusted source analysis
  with separate process/memory/time restrictions appropriate to deployment.
- This parser intentionally does not resolve imported symbols, overloads,
  Java types, ownership/borrows, Minecraft mapping semantics, or SDK
  behavior. No actual Horizon/Sunrise .hmod runtime claim follows from AST
  equality. Generated native mods remain Rust; the parser runtime does not.

## Evidence and reproduction

The following executable comparison requires the part 2 Java-app wrapper described above. The direct oracle uses the same Rust-facing APIs and exact pinned
Tree-sitter dependencies as the original Hopper. With the original Rust
checkout available from this directory at `../..`, build the oracle and
run the differential comparison:

```sh
cargo build --locked --manifest-path oracle/Cargo.toml
python3 differential.py --blood /tmp/hopper-java-ast \
  --rust oracle/target/debug/hopper-java-ast-oracle \
  --upstream ../.. --report differential-results.json
```

Use the actual Cargo target directory if `CARGO_TARGET_DIR` is set. The
`--extra-java DIRECTORY` flag may be repeated for additional authored or
licensed Java fixture source trees. The stored report includes the QA key
and guard source projects in addition to synthetic language edge cases
and verbatim raw Java examples extracted from the original Hopper Rust
converter tests. The recorded comparison covered:

- 91/91 files, 13,621 nodes, 15 recovering roots (27 authored synthetic,
  42 original upstream raw-string snippets, 22 QA project Java files).
- Byte-identical complete normalized JSON, SHA-256
  `6c87d08bc80d04ab676ac0f2d1693db098e909067e02a599c06664d7cf27ea89`,
  including flags, ranges, all child indices and all source text.
- Deterministic repeat invocation. Rust node-index and named-child checks
  matched cursor traversal; ordinary direct field lookup matched first
  field child. Four expected direct-field differences on ERROR nodes
  are handled explicitly by the Blood helper.
- Oversized source, duplicate paths and excessive depth rejected with
  exit 1, no stdout.
- Native unit tests cover empty file, Unicode byte ranges, anonymous nodes,
  recovery trees, comments/repeated fields, projects/duplicate paths and
  direct field lookup on ERROR. The VM reports these FFI tests as refused,
  not passed. Standalone lint's only findings are unwired public AST
  helpers; the semantic graph is their intended production consumer.

The proof report is `differential-results.json`. The synthetic corpus
includes generics with nested bounds and wildcards, imports, Fabric/NeoForge
callbacks, Mixin annotations, lambdas, method references, records, sealed
classes, switch (ordinary/modern), labeled loops, exceptions, Unicode
identifiers/string literals, CRLF, NUL, comments and malformed Java.
This is evidence for the parser layer only.
