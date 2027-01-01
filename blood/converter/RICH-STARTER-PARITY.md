# Rich original starter converter parity wave

This adds bounded legacy Java converter functionality required by Hopper's
original `core/examples/starters.rs::KEYS_JAVA`. It **does not certify a complete
mod**, and the example itself is synthetic. The first release's existing
original generator remains unchanged by this slice.

## Scope

- Discover one class-owned static key-mapping field assigned by the straight
  initializer's exact imported `KeyMappingHelper.registerKeyMapping(new
  KeyMapping(...))` or the explicitly represented legacy helper pattern.
  Verify one declaration, one plain assignment, no alternate writes/shadow,
  exact import and constructor type. Map explicit known GLFW/InputConstants
  symbol to the same upstream key string. This is the historical source
  converter path; modern production classfile certified key profiles separately
  require official SDL scancodes, not historical GLFW.
- Resolve a private static final Minecraft singleton in its own top-level
  lexical class, including when a callback also receives a client parameter.
  Reject mutable/wrong initializer, competing/shadowed/nested/foreign names.
  This supports client receiver/player/font/world checks through existing
  original mapping rules, without treating arbitrary app objects as game hosts.
- Do not run general mapped-event fallback after the command-specific parser
  has already handled, or explicitly retained, a registration.
- Preserve the one recognized client-player-presence Brigadier requirement,
  `source -> source.getPlayer() != null`, in an explicit TODO for command
  availability and add an actual local-player-presence guard on execution.
  Unknown permission checks remain entirely inert. This intentionally differs
  from the historical converter's unchecked condition comment and i64 parse:
  Java IntegerArgumentType uses i32, and the execution path does not permit a
  missing local player. Visibility/completion equivalence is **not** claimed.
- Preserve a recognized read-only paused predicate around the original
  nonterminal cancellation TODO if both target translations have no actual
  side-effecting code or returns. No game cancellation or drawing is invented.
  Any mixed executable work still goes through the existing conservative
  rollback. Terminal independently supported cancellation remains untouched.

## Verification

Pinned original Rust converter result: 69 / 72 statements, one kept.
This snapshot's native Blood converter, supplying all 964 real pinned
library event mapping rows from the original library, reports 10 / 26, one
kept. Counts are not directly comparable because opaque retained statement
groups are deliberately counted conservatively. Prior converter with no
library events returned 1 / 15, zero kept. New exact matched original result:
keys/defaults/IDs, settings, first client tick block, client chat block,
documented render_gui_pre TODO block, server_started TODO block, Horizon
register_client_commands block, and initial cross-method tick guard.
Classes, nested own helpers, the mixed numeric state/config block and complete
HUD drawing still differ from the original. No full parity claim.

All **233/233** native converter tests passed (including seven added tests
with multiple adversarial variants). `blood check`, `blood lint` (advice only),
and actual native build passed. Independent proof script
`rich_fixture_proof.py` extracts the original fixture and actual native result.
It then compiles the actual emitted command fragments unchanged against the
publisher-signed SDK dynamic libraries (Rust 1.99.1) and calls real SDK
registrar/dispatcher, with recording hosts. Horizon 8 execution cases and
one registration, Sunrise 6 execution cases and one registration all pass
with empty compiler/runtime stderr. Actual absent player, valid signed i32
boundaries and invalid/wrong/no argument are tested. No real game was launched,
no full archive build or registry installation is claimed.

The exact report contains the original and Blood conversion projections,
selected block assertions, real SDK binary hashes and execution trace. Use
`rich_fixture_proof.py --help` for explicit local input paths. No new shipped
third-party source, SDK binary, JAR/class or generated mod package is included.
