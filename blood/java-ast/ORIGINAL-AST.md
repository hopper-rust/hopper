# Original Hopper AST and declaration/type rules

This module ports original Hopper Rust rules to Blood 0.0.29 over the same pinned native tree-sitter Java grammar. It is not a second parser. The arena stores all named, anonymous, extra and recovery nodes with UTF-8 byte offsets. The C ABI parser holds no Rust runtime, and original Rust is only a differential test oracle.

## Native public API

- `original_ast.blood`: `java_named` (ignore just the two comment kinds), `class_children` (ignore all extras), `class_part` (original field lookup/error text), `class_inner`, `class_all_nodes`, `original_walk` (nonrecursive full preorder), `java_height` (root-inclusive, capped; original 0/1 cap behavior), `java_is_code`, `source_text`, `own_is`, `own_simple`, naming and exact line byte-size helpers.
- `original_layouts.blood`: original declaration discovery and first-look class shape. Reverse top and nested traversal follows `Own::new`; annotations, enum member containers, nested interface classes, initializer blocks, duplicate Java names, Rust spelling collisions, record components, invalid enum names/body and static/mutable fields follow original behavior. Does not claim successful class code generation.
- `original_types.blood`: original import and class-name resolution, including ambiguous names stopping lookup; exact primitive, array, list, set, map, own enum/value and 11 game-value type mappings. `original_typed_classes` implements the original `All::fields` type fixed point, including odd declarator-array dimensions, self-value and propagated unknown-field degradation. Raw and kept type queries expose the difference for lent graphics/poses. The type description carries original structural Debug, emitted Rust type, borrowed form and predicates; `maybe_type` matches the original nullable wrapper.
- `original_probe.blood`: dedicated native diagnostic entry, **not** used to convert untrusted source. Per-node full subtree vectors are intentionally diagnostic-only and restricted to 2,000 nodes per file. Production graph delegates `ast_text`, `ast_field`, and `ast_named` to the shared utilities; changes are isolated in `semantic/ast.blood`.

`code_size` sums UTF-8 bytes plus one per line; `OriginalCodeRoom` reproduces the original 4 MiB admission and saturating charge arithmetic. These standalone helpers do not claim end-to-end registration or class output budget parity. Original listeners may emit one last block crossing the limit; classes::files charges body bytes before generated headers/imports. The existing bounded lexical writer's aggregation is separate.

## Exact differential

The test oracle materializer copies the pinned original `own.rs` verbatim, appending private-field projection accessors only, then extracts exact standalone functions and associated methods from `convert/{mod,java,own,mixin,classes}.rs` and `convert/classes/game.rs`. All exact function source paths, line ranges, SHA-256 and whole source file hashes are recorded in `original-oracle/source-proof.json`. The oracle constructs actual original `Own::new`, calls original `first_look`, and then actual original `All::fields` and `All::ty`. Its projection-only Rust module omits unrelated writer fields, changes Game's module-level visibility for the oracle's module layout, and leaves original compared function bodies untouched. The extended-name discovery and saturating room update are direct source expressions in the oracle driver, not a claim of invoking original `overview`, `listeners`, `kept_registration` or `classes::files` end to end.

Run foundation library checks from `blood/` (materialize the parser vendor inputs first), then compare whole structured results rather than selected matching counts once the root executable arrives in part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`):

```sh
cd blood
python3 java-ast/materialize_vendor.py
blood --frozen check
blood --frozen test java-ast --engine native
blood --frozen test semantic --engine native
```

Deferred to part 2, from the same `blood/` directory:

```sh
blood --frozen build hopper.java_apps.original_ast.main --release -o /tmp/hopper-original-ast
python3 java-ast/original-oracle/materialize.py --upstream /path/to/pinned/hopper
cargo build --manifest-path java-ast/original-oracle/Cargo.toml --locked --offline
python java-ast/original_differential.py --native /tmp/hopper-original-ast \
    --rust /path/to/target/debug/hopper-original-ast-oracle \
    --report differential-results.json
```

Use Blood SDK 0.0.29, Clang/lld 19, tree-sitter 0.25.10 and Java grammar 0.23.5. On the pinned run, all 65 cases matched entire structured results: 5,872 node probes and 221 class inventories; 11/11 native java-ast tests and 39/39 semantic tests passed. Corpus covers malformed/error recovery, comments/extras, Unicode (including Rust Unicode whitespace), nested classes, enums, records, naming collisions, multiple files and inheritance, 64/150 depth boundaries, exact and overrun 4 MiB code size, primitive/array/container types, every mapped game class/alias, ambiguity, and cross-class type fixed points. Tests do not imply total class-writer/Java grammar conversion.

## Deliberate safety boundary

The shared utility API accepts a parser-validated arena. Invalid root index is handled conservatively; application callers must retain parser/arena validation for internal links and subtree bounds. Original Rust Node values cannot have arbitrary forged indices. The native parser's existing source/node/depth budgets remain. Type recursion is capped at 150 in Blood to avoid native-stack overflow on adversarial field types; the original class field type rule has no explicit recursion cap. Inputs beyond that bound remain unsupported (never silently used as a translated type). Existing conservative semantic graph's stricter recovery exclusion is unchanged.
