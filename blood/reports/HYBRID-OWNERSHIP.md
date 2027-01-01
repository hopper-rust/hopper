# Hybrid ownership & copy selection candidates

Reference Rust revision: 1b56e8e4c828aed9278654a4b96b7e7e9021c1de.
Scope: 26 previously partial Rust ownership declarations and six upgraded
copy-selection declarations. Candidate-only, not production parity. No
already implemented-tested declaration counted.

* `java-ast/owned_index.blood` constructs the actual nested source class graph,
  fields/method groups, method resolution, visibility checks, enclosing
  classes, ConfigHolder handling, declared/object/type/field/reference lookup
  over the project Tree-sitter arena. A defensive recursion ceiling of 128
  bounds nested expression resolution; the original recurses without this cap.
* `java-apps/ownership_index.blood` operates on real Java source files and
  exposes the graph and node-addressed queries; it is a separate native
  component route, not a replacement of production converter dispatch.
* `converter/copies.blood` implements span/version handling and folder winner
  selection in the existing converter path; supports Rust whitespace and plus
  parsing, avoids delimiter-key collision, and preserves source input order.
* Whole Blood workspace frozen check: successful. See check log.
* Native component build produced ownership-index-bin. Native smoke output is
  hybrid-ownership-smoke.json (three actual parsed classes, ambiguity refusal,
  private/static cross-file dispatch). This smoke is not a Rust differential,
  SDK compilation, or gameplay test. No equivalence claim or status promotion.

Second coherent family: five kept-field use/nullable/mutation/initializer
helpers, now integrated into ownership index report for actual AST sources.
Only uses and nullable are exposed by the component report; may_change,
items and is_known are direct reusable helpers pending downstream writer
integration. Workspace frozen check succeeded after these additions.


Third coherent family: eighteen direct candidate game-value declarations in
`java-ast/owned_game.blood` with actual typed value/form/precedence/cast
boundary and route `java-apps/owned_game_values.blood`. Includes style
composition, single-evaluation bindings, primitive numeric list/array
conversion, text construction, exact API constructors/constants/static
factories, graphics selection, drawing/pose calls, evaluation order and value
comparison. The route accepts already-lowered typed inputs; it does not claim
the full original Writer::expr front end, full type context or production
converter replacement. Unsupported inputs are refused. Explicit subset
constraints: changed-text context passed from caller, enum toString context
only on direct text call, and generic arbitrary Maybe coercions are not
implemented. Native/reference semantic verification pending. The original
`Writer::of_game` is not counted or claimed in this phase.
Native game route then built successfully (hybrid-ownership-game-build.log)
and six native queries ran (hybrid-ownership-game-smoke.json). This records
execution only, not a Rust semantic differential or target SDK/game test.

Fourth coherent family: remaining five kept declarations. The ownership route
now constructs typed nullable-field layouts with the actual field-type fixed
point, source-method index, all static field mutation sites, hook refusal,
constant classification and transitive initial dependency rejection. The
output-stage Kept writer emits actual retained static Rust functions for
supported literal/default initializers or a caller-supplied already lowered
initializer of exactly the original node and type, with actual dependency
edges. Unresolved initializers are refused, not substituted with fake defaults.
This is not the full general Java writer or a proof of original parity.
Native ownership/kept route subsequently built successfully
(hybrid-ownership-kept-build.log), and a real Java source fixture exercised
constant and nullable field classification, mutation site dependency,
constructor assignment, and emission of Kept<i32>/Kept<Option<String>>
(hybrid-ownership-kept-smoke.json). No differential or full SDK claim.

Final coherent addition: Writer::of_game typed lowering stage now implemented
and exposed by the isolated game expression route as member. Includes all
pinned block/chunk/vector/direction/id/text/client/font/window/pose/graphics
typed receiver cases, single-evaluation argument binding and unsupported
case refusal. No claim that the generic upstream Writer::expr front-end or
full context is replaced. Also corrected circle diagnostic replacement to
preserve original BTreeMap item-key behavior. Whole workspace check passed.
Native member route built and five actual typed calls executed
(hybrid-ownership-member-build.log, hybrid-ownership-member-smoke.json).
