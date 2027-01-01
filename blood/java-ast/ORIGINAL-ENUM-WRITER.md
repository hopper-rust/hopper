# Original native enum writer

This additive class writer is reached by **the actual** `hopper.java_apps.java_converter.main` native entry point. It consumes the pinned native Java AST and original class/type inventory. The legacy pure Blood converter stays unchanged, including browser/WASM use. The native adapter augments only a module absent from legacy output and never removes existing modules, hooks, variables, settings or prior counts. It does not set `Converted.complete`.

## Implemented original behavior

- Original enum shape/safe variant naming, class declaration and file-local module naming, `ALL`, `name`, source order and reverse original class discovery.
- Original `of_enum` constructor-derived immutable primitive and String field lookup with exact grouped match arms. Require a unique matching constructor by arity, exactly assigned fields or literal initializer, and all evaluated arguments safe literal values even if unused. Refuse extraneous constructors, explicit side effects, instance constant bodies, static fields, annotations, unresolved members and declaration collisions.
- Original enum method signature (including `self`, static methods, enum/bool/numeric/String parameters, original method-name suffixing and field accessor collisions); write a supported whole single-return method. Literal/field/self/constant/parameter/enum-qualified names, boolean logic, numeric promotion/comparison, equality and ternary retain the original exact Rust representation. Both literal numeric arguments are explicitly typed where the original does so. Unsupported whole method prevents this enum augmentation, not a runnable approximation.
- Include an independently useful enum only when a method does work, as the original `wanted` seed does; hook-used-only enums and dependencies on untranslated classes remain missing. Original exact 4 MiB class body budget is enforced cumulatively for new native bodies before their generated per-file headings; the unrelated established lexical class output aggregate safety bound remains. No end-to-end complete budget parity claim.

This is a bounded port of original `classes.rs::of_enum`, `field_method`, `method`, `one`, `wanted`/file naming and original `writer.rs` expression rules, not a full implementation of those functions for arbitrary Java. In particular, complex method bodies, arithmetic statements/overflow, static retained state, game/rendering calls, arbitrary object dependencies, class/module collisions, annotations, Unicode identifiers, and arbitrary Java compiler type checking are not newly admitted. Native parser recovery is refused. The original class writer may support some of these: refusal is a documented safety/feature boundary, not claimed parity for refused input.

## Direct evidence

Actual `hopper_core::convert` pinned Rust oracle (no substitute Java parser or emulated converter) vs actual Blood native converter entry point:

- 17/17 **whole class report** exact, including generated module texts, keeps, draws, methods, statements and left counters.
- All 17 original Java sources compiled with OpenJDK 25.0.2; all 17 emitted Rust outputs compiled with pinned Rust 1.101.0 and executed with the exact same observed traces, including grouping, owned String returns, method/field name collision, overloaded names, nested/multiple enums, wide numeric casts and literal comparisons, and minimum int literals. These are host-free class tests, not live mod/game tests.
- 21/21 adversarial/unsupported fixtures refused, leaving `complete=false`; 5/5 actual native `java-apps` tests (including existing owned-helper bridge) passed. Lint 0.
- Original upstream 203-line rich `KEYS_JAVA` starter fixture: native converter now emits the original `Side` component byte for byte in `main.rs` (one method/one statement). The other original components `Path`, `Panel`, `Mark` and hooks are not claimed implemented by this enum wave. Report includes both actual and full original class outputs.

Reproduce: build the native `hopper.java_apps.java_converter.main` with Blood 0.0.29, pinned tree-sitter Java runtime, Clang/lld 19. Build `enum-oracle/Cargo.toml` after setting its local hopper-core path to the pinned original checkout; use the locked offline dependency cache. Then run `enum_differential.py --native PATH --rust PATH --rustc PATH --jdk JDK25_ROOT --upstream-fixture PATH_TO_ORIGINAL_KEYS_JAVA --library PATH_TO_PINNED_LIBRARY --output DIR`. Exact positive and refusal fixtures and runtime assertions are embedded in the script. `enum-differential-results.json` is the recorded proof.
