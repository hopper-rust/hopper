# Native AST source-coverage gate

The package `hopper.java_coverage` verifies a complete, source-bound
inventory of Java syntax nodes from the pinned native `hopper.java_ast`
parser. It deliberately does not infer eligibility from the generic
converter's translated-statement counts, or certify arbitrary claims
submitted by a caller. This is one stage of a whole-source auto-port gate;
original classfile/metadata/resource verification, target SDK code emission
and compilation are separate requirements.

## Verified API

Namespace `java_coverage`.

- `certify_fabric(files: [java_ast.SourceFile]) -> Result<FabricCertificate, CoverageError> needs { java_ast.ParserC }` parses fresh, independently obtained source bytes and runs the admitted AST shape rules.
- `certify_fabric_ast(project: java_ast.AstProject) -> Result<FabricCertificate, CoverageError>` uses an already parsed, **trusted in-process** AST snapshot. Do not deserialize caller-supplied ASTs for admission.
- `verify_claims(project: java_ast.AstProject, profile: str, claims: [NodeClaim], expected: [SourceFingerprint]) -> Result<CoverageCertificate, CoverageError>` verifies complete inventory and exact source fingerprints from trusted internal recognition rules. It does **not** prove the meaning of arbitrary claim labels.
- `cli_main() -> u8 needs { std.sys.Stdio, java_ast.ParserC }` is a root-app entry helper. There is no package-local FFI provider or `main` in this reusable member.

`FabricCertificate` contains `class_name`, `class_path`, `source_path`,
`messages` and `coverage`. All are derived from actual AST nodes rather
than request fields. The source coverage proof contains the profile name,
per-file exact path/SHA-256/UTF-8 byte count/node count/leaf-covered bytes/
white-space bytes, and a canonical claim for each `(FileId, NodeId)`.
Each claim includes exact kind, field edge, start/end UTF-8 byte offsets,
role and rule ID. File fingerprints are checked against the same bytes
when verifying previous claims; changing the source to a same-length
literal invalidates the old fingerprint even if AST geometry is unchanged.

The AST recognizer claims exact node shapes and token content, checks
field relationships and ordered child counts, and does not skip unknown
named nodes, unused imports, or apparently inert extra declarations.
Only complete parser-produced comments are explicitly claimed by
`java.comment.v1`. The verifier checks that every node is reachable,
unique, correctly linked, non-overlapping with siblings, in range and on a
UTF-8 boundary. Every non-whitespace source byte must occur in a terminal
AST span; gaps must be exactly Java lexical whitespace (space, tab, LF,
CR, form feed). All files must have fingerprints, all nodes must have
exactly one canonical claim. The output flag `source_complete` means
this complete **source inventory** only; it is not an SDK or behavior
certificate, signature, or universal Java conversion guarantee.

## Initial strict profile

`fabric.guarded-literal-chat.v1` admits a single source file whose
package/class name agrees exactly with `src/main/java/<package>/<class>.java`.
It requires precisely the three expected named imports:

- `net.fabricmc.api.ClientModInitializer`
- `net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents`
- `net.minecraft.network.chat.Component`

One public final client initializer class, one public
`@Override void onInitializeClient()` method, one
`ClientTickEvents.END_CLIENT_TICK.register` lambda with a single
untyped receiver binding, one exact null-player early return, followed
by one through sixteen plain ASCII literal system chat messages.
The class name and lambda parameter cannot shadow the authorized API
types/annotation. Extra fields, methods, classes, constructors,
initializers, annotations, imports, statements, other registration syntax,
literal escapes, unsupported dynamic expressions and any syntax recovery
are explicitly rejected. Source Unicode escape preprocessing is rejected
even in comments. The supported literal text is 0–256 printable ASCII
bytes without escape sequences. The strict source profile has a 16 KiB
and 8192-node budget in addition to parser budgets. The QA key-click shape
is **not admitted by this initial profile**, pending independent
registration and original JVM proof.

This is a conservative AST rule set, not a general Java compiler. A valid
AST cannot prove classpath resolution, type semantics, source-to-bytecode
correspondence, permission to copy source, metadata/resource coverage, or
target SDK behavior. A caller may require this proof **alongside** the
original bytecode/admission checks; it must not replace them. In
particular, a successful source certificate alone must never mark a
native mod as complete or publish a .hmod.

## Integration and proof

The foundation already includes `"java-coverage"` in Hopper's Blood workspace. Run `blood --frozen test java-coverage --engine native` from `blood/` after materializing the parser. The package directly
depends on `hopper.java_ast` with `allow_ffi: true`. Run the parser
vendor materializer before compilation. All dependency edges leading to
the parser that need FFI must explicitly allow it. A root-app wrapper is required for the executable proof. The following illustrative standalone wrapper was used by the independent test workspace but is not shipped in part 1; the shipped guard root CLI arrives in part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`):

```blood
Package {
    name: "hopper.java_coverage_app",
    entry: "coverage_app.main",
    deps: [
        Dep { name: "hopper.java_coverage", source: .Path { path: "../java-coverage" }, allow_ffi: true },
        Dep { name: "hopper.java_ast", source: .Path { path: "../java-ast" }, allow_ffi: true }
    ]
}
```

```blood
namespace coverage_app
pub fn main()->u8 needs { std.sys.Stdio } {
    provide { java_ast.ParserC } { java_coverage.cli_main() }
}
```

The profile can be called from an existing native generator that receives
`java_ast.ParserC` through its root's explicit FFI service provider.
When comparing with the current independently checked guard source and
bytecode certificate, compare class name, class path, source path and
message literals exactly; any disagreement must stop admission.

Standalone root test workspace build (Linux x86-64, Blood 0.0.29):

```sh
python3 java-ast/materialize_vendor.py
blood check
blood lint
# Available only after the part 2 Java-app wrapper is present:
blood --frozen build hopper.java_apps.java_coverage.main --release -o /tmp/hopper-java-coverage
blood test --engine native --release
```

The later part 2 native CLI accepts exactly the parser's JSON file-list input and
writes a certificate on success, or structured diagnostic JSON on stderr
and exit 1 with empty stdout on rejection. Test-only adversarial Python
uses native executables, not a Python parser or port implementation:

```sh
python3 java-coverage/adversarial.py \
 --certifier /tmp/hopper-java-coverage \
 --parser /tmp/hopper-java-ast \
 --guard /path/to/qa/fixtures-abi/guard/src/demo/Main.java \
 --key /path/to/qa/fixtures-abi/key/src/demo/Main.java \
 --report java-coverage/adversarial-results.json
```

Actual proof after integration as a direct library dependency:
`blood check` passed, `blood lint` found zero findings, optimized
native root executable built; native tests **11/11** (6 parser and 5
coverage). The independent process QA passed **7 accepted source variants**
and **40 rejected adversarial variants** including all 19 previous
whole-source coverage negative fixtures. The actual guarded chat QA
fixture has 145/145 explicit AST claims, 420 terminal bytes and 84
white-space bytes covering all 504 bytes. Its source SHA-256:
`e604bd8edff1a85767f959c0f4fdf51086ea1bedcf606f6e3ee73003fd92331e`.
The Python QA independently checks every returned claim against native
AST node identity, kind, field, span and source hash, plus leaf coverage
and repeat-output determinism. Native unit tests also reject stale source
fingerprints, forged gaps, unreachable nodes, missing/duplicated/spanned
claims and the use of trivia labels on executable/declaration nodes.

No Rust implementation or runtime is linked into the certifier. The
pinned parser's C dependency and limits are documented by
`java-ast/README.md`. The coverage recognizer itself is Blood. No game
runtime or generated SDK compilation is claimed by this package.
