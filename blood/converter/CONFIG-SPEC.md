# NeoForge client ModConfigSpec holders

The converter now has a bounded native Blood implementation of the held-option
part of the original Rust `core/src/convert/config.rs::spec`. It recognizes
an explicit NeoForge `ModConfigSpec` import (or its fully qualified type), one
top-level class's single static final Builder and Spec, and literal definitions
of BooleanValue, IntValue, DoubleValue and EnumValue holders. Each option must
be defined from that builder before the same builder's final `build()` call.
It can follow a literal field initializer or a single direct static initializer
assignment, and preserves ordered enum labels, bounded range steps, dotted
option-name suffixes and explicit translation keys. Public holders additionally
admit direct `Class.FIELD.get()` boolean reads, numeric comparisons and enum
equality; a literal boolean `Class.FIELD.set(true/false)` uses the existing
Horizon settings write path in a writable hook.

This is deliberately narrower than the original Rust option scanner. It needs
the full supplied source set to lex and a matching direct registration of the
spec as `ModConfig.Type.CLIENT` on a recognized `ModContainer` parameter.
Registrations can be in separate source files. Missing or conflicting authority
is refused: SERVER, COMMON, STARTUP, dynamically resolved spec arguments and
other unknown ownership paths must not turn server/global settings into local
player-owned options by accident. A lookalike config class cannot qualify by name
alone. Unknown builder mutations (including a nested/chained category push),
aliases, invalid/out-of-range defaults, string/custom holders, complex enums,
and arbitrary persistence or holder assignments remain unconverted. Sunrise
settings reads/writes stay Java TODO without a verified equivalent host API.

Port output is still an incomplete Rust starter when an operation has no proven
conversion; no game playability or full SDK/package parity is implied by
recognizing these settings.

## Reproduction

From the `blood/` workspace with pinned Blood 0.0.29 and compatible Clang:

```sh
blood --frozen --all-errors check
blood --frozen test converter -k NeoForge --engine vm
blood --frozen test converter -k NeoForge --engine native
blood --frozen build hopper.apps.converter.main --release -o /tmp/hopper-config-spec
```

Build the existing `config_oracle.rs` against an actual original Hopper checkout
using the instructions in `CONFIG-COMMANDS.md`. The independent differential runner
compares metadata and tick body for synthetic valid, server and refusal fixtures:

```sh
python3 converter/config_spec_differential.py \
  --blood /tmp/hopper-config-spec --oracle /tmp/hopper-config-oracle
```

The negative cases explicitly preserve Java rather than claiming support.
The same-source oracle is original Hopper, not a second Blood implementation.

## Executed evidence

Blood 0.0.29 / Clang 19.1.7: full workspace frozen check passed, nine
NeoForge-filtered tests passed independently with both VM and native engines,
and targeted config lint reported zero findings. The native optimized
`hopper.apps.converter.main` executable and the independently built Rust
oracle from Hopper commit `1b56e8e4c828aed9278654a4b96b7e7e9021c1de`
passed all six differential cases: exact settings and tick-fragment equality
for the known client and server fixtures, and four intentional safe refusals
for missing or unsupported registration, unknown receiver and category
mutation. See [raw output](config-spec-differential-results.json).
This does not establish complete upstream parity or in-game behavior.
