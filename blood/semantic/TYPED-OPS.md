# Typed Java primitive expressions, local scopes and listener dispatch

This slice extends the existing indexed AST typed IR, without adding a second
parser or a fixture-specific converter. It keeps the same expression and
statement arenas and original-format raw hook blocks. The source-specific
production whole-source/JVM/license/SDK proof remains a separate gate; generic
semantic output still reports `complete:false`.

## Local and control semantics

The official typed-window profile uses one private static int, a direct
guarded client tick callback, two initialized locals, short-circuit comparison
and ordered else:

    int next = ticks + 1;
    boolean reached = next >= 3 && next <= 5;
    if (reached) {
        client.player.sendSystemMessage(Component.literal("Autoport typed"));
        ticks = 0;
    } else {
        ticks = next;
    }

The graph emits the actual operation arena, including exact `field_id` and
`binding_id`, `local_decl` statements, comparison/add/and operations,
and independent `body`/`otherwise` roots. A callback now also carries
`locals:Vec<TypedLocal>`: binding ID, owning method, original graph
variable-declarator AST reference and scope reference, name, type, visible
byte range, and mutable flag. This allows an independently parsed source
certificate to reconcile each binding by identity and source reference.
Initialized multi-declarator local groups execute left to right; a prior
binding is visible to later initializers, while self-reference before
initialization and writes to final locals are refused. Graph scope, not
spelling, decides every read/write. Safe pure tick callbacks also receive typed
arenas where their operation subset is admitted.

## Generic primitive extension

The typed operator table supports:

- Java i32 arithmetic add/sub/mul, div/rem with a statically proved nonzero
  literal divisor, wrapping negation, bit-not and exact decimal/radix literals
  (32-bit hex/binary/octal values interpreted as signed where appropriate).
- Typed integer comparisons, boolean equality/inequality, eager bitwise
  boolean operators and true short-circuit logical and/or, and ternary
  selection. Both ternary branches must have the same proved primitive/text
  type. Unsupported Java promotions/boxing are not guessed.
- Java shift-left, signed right and unsigned right; the count is masked by
  31 after explicit signed-to-unsigned conversion. Negative counts are valid
  Java counts, not unsigned-literal Rust errors.
- Local and static field prefix/postfix increments/decrements as values,
  typed assignment expressions and compound assignment as values. Compound
  mutation captures the old LHS value *before* RHS evaluation, including when
  the RHS mutates that same field/local; a separate expression arena op
  records this. In a short-circuit RHS the mutation only executes if reached.
  Direct simple pure-RHS field increment/store retains the original atomic
  fetch/store syntax; effectful compound RHS is projected to explicit
  old/read/RHS/wrapped-value/store ordering. Atomic state is still scoped to
  proved serialized callback behavior.

The graph rejects dynamic/zero divisor, unsupported mixed types, arbitrary
Java host calls, unknown object aliases, uninitialized locals, unproved field
ownership, arbitrary loops and unsupported class state. Decimal literals with
unsupported spelling are conservative refusals. Generic primitive operations
do not by themselves certify a whole mod.

## Multiple registration semantics

Raw `hooks` and `sunrise` retain one separate HookBlock per recognized
callback, in source registration order. The new `tick_dispatch` and
`sunrise_tick_dispatch` maps are safe flattened tick projections, using
the original generate.rs label rule: a non-last listener with an early
`return;` is enclosed in a labeled block, and its return becomes a break
to its own label rather than exiting the whole target hook. The latter map
uses the target-specific Sunrise alternate blocks when present. A direct
multi-listener JVM proof covers an absent-player return in an earlier END
callback while the later END callback still mutates separately owned state.

No production generator source is changed by this slice. A target generator
can consume the raw blocks with its own existing label handling or the
checked tick projection, subject to independent source, license, original
JVM, SDK and lifecycle proof.

## Verification

From `blood/`, after materializing the pinned native Java parser, test the foundation with pinned Blood 0.0.29:

    blood test semantic --engine native --offline
    blood test semantic --engine vm --offline -k "Typed arena pure" -k "Primitive operation projector pure"

The CLI comparison requires part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`). In that later checkout, from `blood/`:

    blood check java-apps --offline
    blood lint java-apps --offline
    blood --frozen build hopper.java_apps.java_semantic.main -o ./hopper-semantic --offline

`semantic/typed_ops_differential.py` accepts the actual native semantic
binary, pinned original Rust converter oracle, Rust compiler, verified JDK25
bin directory, independent actual typed/window fixture directory, and an
output filename. It independently checks SHA-512 and source/class/archive
correspondence and executes actual graph-generated Rust in debug.

- Four official API/JDK source fixtures (26.3 / 26.4.1, one/three ordered
  messages): graph-generated Rust debug execution exactly matches all four
  recorded JVM traces, including both ends of the inclusive range,
  false branch, absent player, static field across factory and instrumented
  i32 MAX-to-MIN wrap. Original converter variable declarations/counts/
  metadata match; local names and explicit wrapping are intentional target
  lowering differences. The original emitted Rust also matches all four
  traces when compiled with overflow checks off. Its debug build actually
  traps at the injected MAX addition; the graph debug build explicitly wraps,
  preserving Java arithmetic independent of Rust build mode. The injection
  is a test, not a normal gameplay claim.
- Four additional independent real JDK25 primitive programs match actual
  graph-generated Rust debug traces, covering short-circuit side effects,
  pre/post updates and compound assignment read-before-RHS, ternary,
  radix literals, division/remainder MIN/-1, negative masked shift counts,
  eager boolean bit operations, and three registered callbacks with
  listener-local return isolation. Their original converter outputs are
  retained for comparison, not falsely labeled exact old source equality.
- All 39 native semantic tests and 2 pure VM tests passed; check and lint
  passed with zero findings. Earlier 35-case callback differential, six
  official key/cross-tick case differential, and six official typed counter
  differential rerun unchanged.

The recording harnesses use actual emitted Rust code and actual JDK source
execution. They do not replace stock SDK admission or prove live Minecraft
gameplay. The official source fixtures are publisher-API-compiled and execute
against independent recording API doubles. Generic primitive programs run
plain Java with equivalent direct host-recording operations; they are not
certified Fabric mods.
