# Indexed-AST semantic emitter (Blood 0.0.29)

This is a narrow, executable vertical conversion path, not a complete Java
compiler or a whole-project certificate. It consumes `SemanticGraph` from the
pinned native Tree-sitter Java parser rather than matching callback text. The
existing Rust outputs are still Rust target mods; the converter is Blood.

## API

- `emit_graph(g)` / `emit_graph_for_game(g, source_game)`: the AST graph is
  already built and validated. No source-token fallback.
- `emit_sources(files)` / `emit_sources_for_game(files, source_game)`: requires
  `java_ast.ParserC`, calls the real parser, builds the typed owner/binding graph.
- CLI semantic request, stdin JSON:
  `{"mode":"emit","source_game":"26.3","files":[{"path":"Main.java","text":"..."}]}`
  (the graph's original raw-source array and AST report inputs still work).
- Output: original-format hook blocks `hooks`, alternate `sunrise` hook map,
  `converted`, `statements`, `kept`; plus recognized/emitted counts, gap details,
  input source game and always-false `complete`. An unchanged Sunrise hook is
  inherited from Horizon; if any block differs, all blocks of that hook appear
  in the Sunrise override map, in source order.

## Proved subset

Recognizes explicit imported Fabric ClientTickEvents START/END registrations,
HudRenderCallback EVENT, and HudElementRegistry first/last/before/after
registrations. Conditional registration is refused. The role bindings of each
listener parameter are graph binding IDs, not parameter name conventions.
Method references and nested helper calls require graph-resolved exact
methods with compatible parameter types and body. Only exact
class/static references or private/final this/implicit-this methods are
inlined; arbitrary receiver evaluation, constructor expressions, recursion,
unresolved overloads, static initialization and unsupported bodies are not
discarded. Source methods may be in different packages/files and use an
explicit import. Inlined early return uses the original Rust labeled block
convention. A single unsupported statement refuses that entire callback,
rather than emitting a runnable partial body.

Implemented callback-body subset: literal Component text through host chat,
action bar, close screen and send-chat operations; player-null guards, if/else,
unconditional return; HUD literal integer-coordinate fill and literal 32-bit
hex color. No arbitrary Java expressions, local mutation, field state,
aliasing, dynamic dispatch, callback scheduling or unsupported API calls are
guessed. The scan does not prove that a Java method containing a registration
is actually invoked, nor that other project functionality is preserved; this
is the job of a separate whole-source profile/certificate. Strings with
escapes and nonliteral registry IDs are refused.

## Version-qualified HUD

Official Fabric API changes the HudElement SAM between source 26.3 (two
arguments: GuiGraphicsExtractor, DeltaTracker) and 26.4.1 (one argument:
GuiGraphicsExtractor). Explicit `source_game` selects the correct arity. Empty
source_game accepts a unique supported method-reference signature; ambiguous
one/two-argument overloads require an explicit version. Other specified source
versions are unverified for this registry route and refused. The 26.4.1 unary
route is a new verified API shape: the pinned original Rust converter
produces a class but no hook for this exact case. The source-specific
independent QA fixture uses real Fabric and game classes to compile both
versions; no source-game validity is inferred merely from parsing.

ARMOR_BAR collapses to Horizon's grouped `player_health` hook, and Sunrise
uses `armor_level`. This matches the original mapping, but grouped Horizon
layer placement is not a guarantee of exact original Fabric visual order.
Runtime appearance of the actual game is not established by unit or SDK
compile checks.

## Verification

From `blood/` with the materialized parser and pinned Blood 0.0.29, run the foundation library checks:

    blood check semantic --offline
    blood lint semantic --offline
    blood test semantic --engine native --offline

The executable proof requires part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`) and is not runnable as a CLI with the foundation alone:

    blood --frozen build hopper.java_apps.java_semantic.main -o ./hopper-semantic --offline
    python3 semantic/emit_differential.py --blood-bin ./hopper-semantic \
      --rust-bin /path/to/pinned/hopper-full-converter-oracle \
      --output semantic/emit-differential-results.json

In the integrated workspace the semantic CLI is the thin Java-app wrapper
that provides the parser C service, and `semantic.cli_main` needs that service.
The upstream oracle is the existing direct full converter harness (not a
reimplementation): it reports both Horizon and Sunrise hooks before target
packaging. The differential stores original source fixtures, complete output
projections, exact executable SHA-256, 19 exact dual-target hook/count matches,
15 conservative refusals, and 1 version-specific unary API extension with
no corresponding old Rust hook. This is not a whole-program feature-parity
claim. Test-only python/Rust oracle tools are not runtime dependencies.
