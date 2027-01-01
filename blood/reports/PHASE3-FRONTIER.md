# CLI, worker, port and generator: audited native boundaries

This is a source-declaration inventory, not a completion percentage or line estimate. Each eligible native claim retains its specific proof. “Implemented-tested” is scoped to its cases; “partial” is unresolved for general parity. The conventional launcher still uses Rust for unsupported routes. All four audited originals are from the unchanged checkout; hashes follow below.

## cli/src/main.rs

4 implemented-tested | 1 not-ported | 7 partial.

**not-ported**: `convert`.

**partial**: `args`, `library_dir`, `print`, `run`, `check_local`, `port`, `main`.

SHA-256: bf6cbec139a8a1afbeea9918ae7eaeb135fae15b64087449f60e37779c66f2aa

## cli/src/worker.rs

4 partial.

**partial**: `run`, `wait_for_long_job`, `answer`, `save`.

SHA-256: 9f724b164bf62f566c479e020fefa85ea4d1ed263acc5e42361e06e9c291e54d

## core/src/port.rs

4 implemented-tested | 7 partial.

**partial**: `port`, `check_jar`, `check_file`, `closed_license_file`, `port_jar`, `read_source`, `generate_for`.

SHA-256: 4f8b1ed48c9f82ba0ac4ee5b85033b7df9bbca760c04307a8c0fc0b53fcdd7ff

## core/src/generate.rs

30 implemented-tested | 2 not-ported | 9 partial.

**not-ported**: `setting`, `variables`.

**partial**: `Project::zip`, `for_build`, `metadata`, `generate`, `porting_md`, `cargo_toml`, `manifest`, `lib_rs`, `readme`.

SHA-256: 213391960bd0cc585aca7287443df379accd120474e5caad974bd87f3700f707

## What the highest-value gaps mean

- The normal CLI convert folder path still hands off to Rust: the separate native converter takes JSON input, accepts bounded hook/class subsets and intentionally retains unsupported Java. It is not a replacement for recursive file traversal or the original human and JSON serializers.
- Full port generation is unresolved for arbitrary Java, reservations about source ownership, private ports, unrestricted resource schemas, package-specific targets and SDK/runtime behavior. End users still build code-bearing mods in Rust. A verified data-only package for an admitted resource subset is materially different from an incomplete Rust starter.
- The original setting registration renderer is still missing: language-key matching, toggle/range/choice expression interpolation and exact floating range output all need evidence. Config discovery alone does not generate those calls.
- Hosted child cancellation, explicit networking policies, worker exit and cache constraints are deliberately scoped; no always-on production server parity is inferred.
- In contrast, native generator missing-API requirements/notes were directly checked against 5,680 mapping IDs, 17 pins, 842 requirement sets and 18,919 build-aware descriptions. A missing mapping, a symbol absent from one build, and an unknown Java class are separate outcomes.

The accompanying TSV contains every exact source line, canonical qualified declaration, status, primary native symbol, evidence and limitation. The class module has a separate 194-AST-row audit plus six intentionally retained Rust template helpers.
