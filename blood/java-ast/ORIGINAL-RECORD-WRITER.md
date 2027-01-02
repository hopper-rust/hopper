# Native original immutable record writer

This is an additive AST-native writer reached by the existing `hopper.java_apps.java_converter.main` native converter (or its reusable native service adapter). The pinned Java AST, original class declaration inventory and typed shape fixpoint provide identity, field type and source bounds. The established enum output is reused as a dependency proof; no synthetic Java parser is added. The pure converter remains independently usable.

## Scope

- Original immutable record components and Value shape: no extra static/instance fields, custom/compact constructors, generic/annotated/recovered/untyped declarations, or unsupported method.
- Whole single-return methods: exact source name and overload suffixes, `&self`/static receiver and typed parameters/return; primitive/String components, same-file **independently proved enum** dependencies. Enum field reads use the actual corresponding original-style generated accessor (`self.side.step()`), not a guessed static value. Explicit class-qualified enum constants are identity-resolved and rejected if shadowed.
- Original typed numeric promotion, ordinary optimized Rust addition/subtraction/multiplication, comparisons, bitwise/short-circuit boolean operations, and typed ternary expressions. Integer constant-only arithmetic is conservative: because Java permits overflowing constant expressions that Rust may reject at compile time even in release, this route refuses unproved constant-only arithmetic rather than emitting invalid Rust. Division/remainder/shifts and nonliteral negation are not admitted by this wave. Original optimized arithmetic is checked at integer boundaries against Java in the runtime corpus.
- Original borrowed String ownership: direct field result clones a stored String; a lent literal, enum String field or String parameter becomes `.to_string()` when needed; ternary ownership follows the original.
- Native enum/record fragments are assembled in original reverse `Own` class discovery order within each file. Exact 4 MiB body-only limit is charged cumulatively for the native fragments including the original final blank-line byte, before generated file headings. Existing unrelated legacy module limit remains unchanged.
- Normally augment only modules absent from the legacy result. One closed standalone record exception: exactly one validated file and one original class, one legacy module, all record methods certified, matching class counters, no legacy class leftovers/keeps/draws, hooks/variables/settings/keys/warnings/fragments or custom event/resource selection. In that case select the exact original module text rather than legacy-only synthetic `new`/accessors and rewritten method representation. Never remove an established module that may have other dependent code. The actual native entry point and collision gate are tested. `Converted.complete` remains false.

This is a **bounded partial** implementation of original `classes::method`, `one`, `wanted`, `files`, and `classes/writer::{value,expr,name,field,own_field,operate,pair,as_type,typed,declare,param}` for immutable record shapes and the expressions tested here. It is not a claim that classes lacking a complete proof are converted, nor a claim that every method or class including Path/Panel is already supported. Arbitrary cross-file dependencies, retained object/list state, control-flow bodies, host APIs, object creation, explicit constructors, generic or external type resolution, and stateful mutations require later original-rule ports.

## Observed proof

- 15/15 entire class reports match **actual pinned original Hopper Core** (generated code/module texts plus every class count/flag), including the closed standalone record and nested/multiple classes.
- 15/15 original Java programs compiled with actual OpenJDK 25.0.2 and emitted Rust compiled with pinned Rust 1.101.0 `-O` execute identical traces. Includes wrapping Java int addition and multiplication with MIN/MAX input, overloaded methods, cross-enum field access, primitive promotion, borrowed strings and boolean/bitwise comparisons.
- 20/20 negative/unsupported cases add no unproved record (an independent A may still be admitted in a file whose dependent R remains unsupported). Includes malformed declarations, compact/explicit constructors, annotations, unknown/foreign class types, mutable/static fields, unsafe division and compile-time integer overflow.
- Actual original 203-line rich upstream `KEYS_JAVA` starter: **Mark + Side** are emitted as a contiguous byte-exact tail of original generated `main.rs` (2 methods, 2 statements). The exact original nested Java fragment was extracted and compiled with JDK25; generated native Rust Mark/Side compiled and returned all ten identical traces over both enum values and MIN/-1/0/3/MAX. Original whole classes Path and Panel are still missing from this wave and the enclosing hooks aren't claimed translated.
- Native java-apps tests: 8/8 passed, including previous helper/enum tests and new record tests. Lint 0. Previous enum oracle/runtime/adversarial suite remains exact after record integration.

See `record-differential-results.json` (complete original/native output and traces), `record_differential.py` (embedded reproducible fixtures and actual source extraction), `record-enum-regression-results.json` and original enum proof. The following converter-level proof requires part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`). Build pinned native converter and `enum-oracle` as documented in ORIGINAL-ENUM-WRITER.md. Run:

```sh
python record_differential.py --native /path/to/native-record-converter \
  --enum-native /path/to/previous-enum-converter \
  --rust /path/to/hopper-enum-writer-oracle \
  --rustc /path/to/rustc --jdk /path/to/jdk25 \
  --upstream-fixture /path/to/original-converted.java \
  --library /path/to/pinned/hopper/library --output proof
```

The previous enum binary is used only as a read-only regression fallback reference. No game run, installed mod, JAR-to-native completeness, or arbitrary Java-to-Rust translation guarantee is inferred from these host-free tests.
