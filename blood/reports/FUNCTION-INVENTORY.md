# Which upstream functions still need work?

[function-inventory.tsv](function-inventory.tsv) is a declaration-by-declaration ledger, not a percentage estimate. It names the upstream path, line, qualified function (including methods and trait implementations), native Blood implementation if reviewed, status, evidence path and limitations. Filter on `status != implemented-tested` for the conservative remaining queue. A small unit and a large converter pass each count as one declaration; declaration counts do not measure effort.

At this checkpoint (pinned upstream commit `188929e16228e38e2281a41d85bcfc52fd59d6f8`, fork starting at `f489b1c` plus rolling native checker, transport, converter, generator, HTTP and browser changes), the Rust AST yields **831** non-test function/method declarations. Counts are reproduced by the script rather than used to guess a percentage.

- **implemented-tested**: an identified implementation and a named direct or integration test/evidence artifact exercise this behavior. This is not a proof over all valid inputs or a claim of runtime/launcher compatibility.
- **partial**: the identified native function implements a subset or changes a meaningful boundary; the stated limitation is open.
- **not-ported**: a reviewed gap in this baseline. A Rust fallback, another component with a similar name or an available SDK function does not count.
- **unverified**: no individually reviewed mapping is on record. Some of these functions may overlap an existing subset. No implementation or absence is inferred from similar names or line counts.

Scope: all feature-gated Rust in `core/src`, `core/examples`, `cli/src`, `web/src`, `server/src`, and `server/build.rs`. It includes the preview server and browser binding declarations, methods, traits, and nested named functions; it excludes test-only modules/functions and standalone `tests.rs` files, closures, macro expansions, Cargo dependencies, and non-Rust code. Python/JavaScript/shell tooling and in-game integration are separate work, not declared complete.

The parser uses Rust's `syn` syntax tree, not regular expressions that would mistake a generated Rust template or a string in a fixture for an upstream definition. To update: edit [function-evidence.tsv](function-evidence.tsv) only against code and observed evidence, then run `python3 blood/reports/make_function_inventory.py` at the fork root. Use `--check` in CI. The generator verifies target paths, native symbol declarations, and that every reviewed source symbol is present. Use an existing Cargo registry cache for offline builds, or fetch the audit tool's locked dependencies beforehand.

## Final rolling-wave audit

All **831** pinned non-test Rust declarations now have an individually reviewed status: **355 implemented-tested**, **476 partial**, **0 not ported**, **0 unverified**. The first category is bounded to the stated evidence, not mathematical proof, and a reviewed absence or partial is not a complete port. See [front-door and generator gaps](PHASE3-FRONTIER.md), [class-writer evidence](../converter/CLASSES-EVIDENCE.md), and the full TSV. Retained original Rust template helpers are not counted as Blood-native implementations.

Current ledger also includes exact AST/type utilities, native starter fixture/generator rendering, native default CLI and worker comparisons, original browser/private starter expansions, and bounded counted-reader evidence. The [conveyor](CONVEYOR.md) plans the outstanding work from this ledger; the separate upstream data-sync branch is tracked in [upstream-sync.json](upstream-sync.json).

The 2027-01-01 late integration review moved two previously recorded absences (class-writer color and formatting) to partial based on actual native class entry, byte-exact original modules and executable comparisons. Additional evidence expands existing partial converter, retained state, source-order and embedded-server records; no full-parity promotion.

The next graphics/class-hook wave moves seven reviewed absences to scoped partial status: class drawing/graphics, contextual hook graphics, grouped drawing and wrappers, proven configuration persistence, and typed class fallback. See [wave proof](PARITY-WAVE-2027-01-01-GRAPHICS.md). No declaration is promoted to fully implemented-tested in this wave.

The linked-class, scoped inheritance, lexical lifetimes, and grouping wave reviews eight remaining absent declarations: six become bounded partial and two small original helpers (end_of_text and can_be_typed) become implemented-tested with direct and actual converter evidence. This does not prove arbitrary original functionality or near-completion; 475 reviewed rows remain partial. See [wave proof](PARITY-WAVE-2027-01-01-LINKED.md).

Wave 9 verifies the original generic reason-bearing class rejection helper and a scoped canonical collision-safe Graphics receiver. The former is exact and production wired; the latter remains partial. No declaration remains entirely unported in this ledger, but 476 partials still require broader parity and verification. See [receipts](PARITY-WAVE-2027-01-01-RECEIVERS.md).
