# Shared HUD drawing scope bridge

This extends the existing deterministic owned HUD translation rule. It continues to require the known Fabric HudElementRegistry callback, exact imported types and a closed-world nested static utility class.

- Uses the original Graphics adapter's `horizontal_line`, `vertical_line`, `outline`, `enable_scissor`, `disable_scissor`, and `contains_point_in_scissor`; each takes the same arguments as in the original class writer.
- Tracks independent clip and matrix stack depths. Both must finish balanced. Nested branch arms inherit the enclosing depths but cannot consume a parent's pushes or change its matrix in place. They must balance their own pushes. A single unproved shared effect, unknown receiver, underflow, escaping branch or malformed sequence retains the callback as Java TODO.
- Uses the same scoped Graphics object for window dimensions and font measurement, including exact private static singleton aliases, direct known Minecraft singleton calls and typed Client/Window parameters in admitted helpers. Uses original zero-sized `classes::Client` and `classes::Font` proxies, not invented game methods.
- A unique earlier drawing helper in the same nested static class is callable by its qualified or unqualified name. A helper cannot leave its pose/clip state open or mutate unowned graphics. No arbitrary recursion, forward calls, overloads, foreign receivers or unproved inheritance. Single-argument scale is admitted only for a proven literal.

## Evidence

Blood 0.0.29 compiler check and eight focused VM tests passed (four new tests, four existing owned HUD regression tests). Actual release standalone Blood converter compared with the original Rust Hopper CLI: 5/5 source fixtures emit all 28 callback statements, four exact Horizon JSON hook blocks. Both targets' emitted Rust bodies and class modules compiled and executed with overflow checking against the **unchanged original Graphics adapter templates** and a deterministic recording host double: all five traces matched original Hopper's emitted Rust on each target. All five original Java fixture classes also compiled and executed under OpenJDK 21's source launcher with a recording Java host double. The 17 drawing records matched both Rust target transcript hashes, including clipping, pose, window and font measurements. Nine adversarial inputs stayed wholly inert. All five actual emitted source/class groups also passed Cargo check against both Horizon source snapshot b7fad5b4222906033b3a3621924169e9256b1eee and Sunrise source snapshot 814d486a73389a36d02a4e5b1e04e43edd13a439 using Rust 1.101.0 (ten source/target typechecks). This is not a game or SDK package-admission proof. See `hud-scope-wave-proof.json`.

Reproduce:
```sh
cd blood
blood test converter --offline --engine vm -k "HUD scope wave"
blood build hopper.apps.converter.main --release -o /tmp/hud-convert
python3 converter/hud_scope_wave_proof.py --blood /tmp/hud-convert --rust-hopper /path/to/original/hopper
```
The JVM check is independently reproducible with `python3 converter/hud_scope_wave_jdk.py`. The same JSON corpus may be replayed through the integrated native Java front door. Optional `--sdk-horizon` and `--sdk-sunrise` run an additional real source-level Cargo check against local SDK snapshot directories.

The original Graphics adapters remain responsible for renderer operations and represent the original project's target semantics, not all of Minecraft's rendering behavior. Hard limits still apply to parser size, nesting, class methods and scope depths.

### Scalar-returning drawing helpers

The reusable `hud_scalar_helpers.blood` extension handles closed, static
drawing helpers which return a proved scalar after rendering, including the
actual original class-writer `line(Graphics, Font, String, int)` case. Later
siblings may invoke an earlier proved scalar helper as a value or discard
its result. Nested arguments are staged left to right into lexical owned
String/Text and scalar temporaries before acquiring the mutable Graphics
borrow. A nested drawing call inside a font-width query similarly completes
before the immutable width borrow. Java integer arithmetic, decimal/hex
int colors, inherited font line-height and scoped font/window size queries
retain their typed meanings. Exact Component imports allow a borrowed
Text argument to the helper.

The dedicated top-level class path admits only uniquely named static helper
members with proved Graphics/Font imports; a static-final exact Minecraft
singleton supplies a local Font alias. Unsupported static fields and whole
methods remain TODO. The legacy nested utility bridge also uses the new rule
when its original bounded method parser cannot emit a scalar-returning
drawing helper. Earlier sibling methods alone are callable; overloaded,
recursive, forward, shadowed/competing and arbitrary external calls, mutable
receiver escape, unsupported texture calls and unscoped/unbalanced pose
operations are not guessed.

The captured original drawing class now emits `line`, not its unproved
texture/unscoped-pose `draw` or `other` methods. A scoped derivative removes
the unsupported texture and open pose operations, preserving the nested
scalar drawing calls, balanced pose/scissor, aliases and measured Text.
This is deterministic class source, not a verified finished mod or a
Minecraft rendering implementation.

The [runtime differential](hud-scalar-helpers-differential-results.json)
checks the actual captured original class (one added method and three
explicit remaining TODOs) and the scoped derivative (two added methods,
zero remaining TODOs). On each target, compiled original and native Rust
produce the same eight-event draw trace, including inner-before-outer
calls, and return 17. Real JVM execution of the scoped Java with recording
API doubles yields those same draw values. A separate nested mutable call
inside font width returns 48 and records one draw, matching real JVM output.
Both generated source variants typecheck against the pinned official
Horizon and Sunrise SDK crates. Nine unsafe/unsupported derivatives retain
their refusals. [Reproducer](hud_scalar_helpers_differential.py).

### Typed hook Graphics receiver and legacy callback

The [receiver resolver](class_graphics_receiver.blood) follows the original
`Hook::graphics` contract on the proved scoped HUD routes: a real Draw role
with no conflicting Rust-normalized local binding obtains canonical
`graphics`. It does not infer a draw context from a method name or rewrite
textual markers. When an ordinary Java local is already normalized to
`graphics`, a distinct earlier-proved native explicit borrower can still be
used; the canonical name is not claimed available. If neither is distinct,
the shared drawing scope remains unconverted. Non-drawing lambda role
parameters are not falsely treated as emitted Rust locals.

The same closed typed helper bridge now also admits the original Fabric
`HudRenderCallback.EVENT.register` draw-role callback, requiring its exact
import/registration, known graphics/font types and a complete supported
scope. Draw replacement, lookalike registrations and unresolved shared
receivers remain refusals. The modern HudElementRegistry route retains
its safe explicit-alias fallback and the class helper's own parameter names.

The [differential](class-graphics-receiver-differential-results.json)
covers seven real-source HUD callbacks and one source-proved screen
render helper. Modern and legacy canonical hooks match the original
rendered code where the canonical name is free. Distinct-alias collisions
preserve the actual original fallback rendering behavior. All eight
runtime traces per target agree with the original compiled Rust and actual
JVM recording API double. Both official SDK source checks use the real
`RenderGuiPostEvent` and `ScreenRenderPostEvent` types. Eight invalid or
unproved receiver/override inputs remain refused. This is scoped helper
and hook-source evidence, not gameplay or complete Minecraft lifecycle.
[Reproducer](class_graphics_receiver_differential.py).
