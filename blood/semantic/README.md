# Native semantic Java graph

This is the semantic front end for Hopper's future AST-driven autoporter. It
consumes the immutable indexed AST from the pinned native Tree-sitter C Java
parser rather than reparsing Java text into ad-hoc token structures. Both input
surfaces use the same graph builder: an array of Java source files (in-process
native parsing), or the parser's normalized AST JSON project.

## API and evidence

- Package: semantic, dependency hopper.java_ast (pinned C parser, no Rust
  runtime backend).
- analyze_sources(files) parses in process, validates AST structure, constructs
  the graph and returns an explicit SemanticReport.
- build(project) accepts exactly the same immutable java_ast.AstProject.
- resolve_class / resolve_type provide nested/source-qualified type identity.
- context / visible_binding distinguish method/class/lexical local scopes.
- resolve_call / resolve_reference / resolve_constructor give the exact
  source declaration, receiver kind, argument arity/types and a proof or reason
  for refusal. Method references accept an optional arity from future target
  callback mapping.
- resolved_field and collect_field_uses classify direct reads, writes,
  element updates and conservative receiver effects.
- effects provides direct and transitive own-method field write edges with
  unknown external/receiver effects flagged. It is **not yet** the original
  full State::stale converted-hook cross-pass: the emitter must supply actual
  converted and unconverted regions before using these observations as a
  retained state publication proof.

The graph records explicit imports, packages, nested class/interface/enum/
record declarations, fields, record components, enum constants, methods,
constructors, annotations, modifiers, argument and return type declarations,
scope bindings (params, local variables, enhanced foreach, lambda params,
catch scopes), visible source class IDs, and known subclass/anonymous override
edges. Exact static/private/final or concrete constructed receiver paths are
proved when their source declarations exist. A non-open class can be treated
as closed only over the complete supplied, syntactically parsed source graph;
this is a bounded assumption like the original converter, not a whole Java
classpath proof. Unresolved overloads, wildcard imports, anonymous/local
owners, inaccessible members, Mixin Shadow, malformed source and unknown
dispatch are explicit reasons, not runnable placeholders.

The implementation checks the immutable AST's root, parent/child links, byte
span containment, UTF-8 boundaries, duplicate paths and structural bounds.
Malformed parser recovery projects exclude broken files from semantic proof
and mark complete_sources=false. Scope and graph bounds are explicit:
512 files, 16 MiB source, 300,000 AST nodes, 4096 classes, 50,000 fields/methods,
100,000 bindings, 48 expression depth and 64 transitive-effect passes. Unknown
or incomplete effect propagation remains conservative.

## Reproduction (offline)

From the Blood workspace with packages semantic and java-ast:

    blood check semantic --offline
    blood test semantic --engine native --offline
    blood lint semantic --offline

The CLI differential requires part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`); it is not available in the foundation. From the same directory in that later part:

    blood --frozen build hopper.java_apps.java_semantic.main -o hopper-semantic --offline
    printf '%s' '[{"path":"Demo.java","text":"class Demo { int x; void f(){x++;} }"}]' | ./hopper-semantic

For direct Rust semantic differential, materialize the small test-only
oracle from the pinned original source:

    python3 semantic/oracle/materialize.py --upstream /path/to/pinned/hopper
    cargo build --offline --manifest-path semantic/oracle/Cargo.toml
    python3 semantic/differential.py --semantic ./hopper-semantic --parser /path/to/hopper-java-ast --oracle /path/to/hopper-semantic-own-oracle --hopper /path/to/original/hopper --upstream /path/to/pinned/hopper

The Rust oracle compiles the original own.rs byte-for-byte plus standalone
original Finder/variables/import/type/name/AST traversal and annotation
helpers. The driver projects declaration source coordinates only; it is not a
production fallback. source-proof.json records the input hashes. The test
also runs the actual original production Hopper converter for every fixture.

Observed results:
- Blood 0.0.29 semantic package check, native build and 10 parser-backed
  unit tests pass. Native executable links only libc and the ELF loader.
- 14 nontrivial source fixtures. Direct source input and normalized AST input
  produce identical semantic reports in all fixtures.
- All declared class and ordinary method source coordinates match the original
  Rust Own; 22/26 method call/reference targets and 6/9 field references match
  directly. The four call and three field differences are explicitly asserted:
  typed local instance receiver, exact constructed receiver, strict explicit
  import/private access refusal, lexical shadowed field scope, and record
  component uses. They are not counted as original parity.
- The original production Hopper converter was actually run for every
  fixture, including a cross-file Fabric callback fixture with six converted
  statements. There is no claim that this graph itself emits those statements.

## Remaining vertical work

This package is a semantic substrate, not a complete Java-to-Horizon/Sunrise
autoporter. The emitter must consume the proved graph targets and AST spans,
map real target SDK hooks and host values, lower statement/expression IR,
connect owned methods and retained field effects, validate Rust code against
each exact SDK, and reject unsupported mod behavior before publication.
General Java overload resolution, whole classpath inheritance, mutable
aliasing, template/record constructor semantics, pattern-flow inference,
generic type inference and exception semantics remain incomplete. No in-game
loading claim is made.
