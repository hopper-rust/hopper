# Exact Mixin identity and closed tick/cancellation scopes

This extension augments the original Java converter's Mixin path. It is
not arbitrary Mixin lowering or a replacement for the Mixin JVM runtime.

* The lexer already retains legal Java dollar-sign method names. They now
  reach the exact Mixin handler route instead of being rejected as Rust
  identifiers. New dollar-sign handlers must resolve the actual
  SpongePowered annotations and Minecraft target and captured argument
  types, with the single supported injection point and method selector.
  Qualified owner descriptors are checked without stripping identity.
* Official Minecraft 26.3 and 26.4.1 declaration tables supply the bounded
  method descriptors. A wrong owner, wildcard, wrong overload, unexpected
  annotation argument, ordinal, arbitrary INVOKE, or missing type import
  on a newly admitted handler cannot authorize execution.
* Minecraft tick hooks can carry private instance `@Unique` int, long and
  boolean state only when the singleton owner, field references, shadow
  declaration, helper call graph and complete body are proved closed.
  The exact same-object cast `(Minecraft)(Object)this` can inline a private
  uniquely bound helper. Player feedback needs a proven live player.
  Early exits are local labeled Rust breaks, not returns from the shared
  callback containing additional independent listeners.
* The real Sunrise SDK exposes `set_right_click_delay(u32)` on the client
  input host. It works at verified tick scope for nonnegative exact int
  literals when the source shadow and player guard are proven. Horizon
  does not provide this tick setter; the line stays TODO. Its click-input
  replacement has a different phase/contract and is not substituted.
* For exact layer injection identities the actual vanilla layer string
  is used, not suffix matching. Pure bounded cancellation-only callbacks
  preserve the callback's flag and local-return order. A Java return
  without cancellation does not suppress another registered Rust block.
  A replacement whole-HUD HEAD callback with drawing before/after cancel
  is left TODO when there is no whole-HUD pre-draw context. Whole-HUD
  noncancelling HEAD drawing is not translated into a crosshair draw.

The raw original converter's Mixin capture 110 and HEAD capture 111 omit
SpongePowered and field type imports. Those incomplete source inputs stay
inert; the proof also exercises corrected imports without pretending the
raw source was valid. The arbitrary INVOKE capture remains inert. The
original Horizon tick supports 8/9 statements; the new route preserves
the known atomic/chat/helper projection and leaves the genuine Horizon
delay gap while emitting the Sunrise setter. A balanced delay-free
variant exercises both exact targets.

Proof command: run `mixin_exact_scope_proof.py --help`. The reproducible
receipt uses actual prior/release converter outputs, JDK recording
source-method execution with a surrogate woven receiver, Rust emitted
snippet recording, official Minecraft class-file declaration metadata
(no class bytecode decompilation), and source checks against both pinned
SDKs. This is not actual Minecraft transformation, live gameplay or
package admission. Unsupported injection modes, unrestricted field
access, reflection, ambiguous dispatch, other game mutations, arbitrary
HUD replacement, Mixin local capture, multi-target injections, and
unresolved APIs remain explicit TODOs; no full Mixin parity claim.

## Reproduced evidence

Native release proof receipt `mixin-exact-scope-proof.json`:

| Corrected source fixture | Previous Blood | Current Horizon | Current Sunrise | Original Hopper Horizon |
| --- | ---: | ---: | ---: | ---: |
| Tick RETURN, guarded state and same-owner helper | 0 | 8/9 | 9/9 | 8/9 |
| Tick HEAD, named point + priority | 0 | 8/9 | 9/9 | 5/8 |
| Exact owner, balanced helper-local exit | 0 | 9/9 | 9/9 | 9/9 |
| Crosshair cancellation with local early return | 0 | 3/3 | 3/3 | 3/3 |

The JDK recording source-method oracle executed 38 cases. Actual emitted
Rust matched 92 observations: 40 per native target and 12 original
Horizon known-projection cases. The extra native HUD observations include
a different layer with the same suffix and checks that a following
callback still runs when not cancelled. All four fixture functions
typechecked against each pinned SDK (eight checks). Ten unsafe-identity/
body guards and three raw original invalid-capture controls remained
inert. The isolated converter's entire Mixin filter and the added
two-listener test passed (18 distinct tests). Horizon delay comparisons
explicitly use the documented unchanged-delay projection.
