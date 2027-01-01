# Owned Cloth Config alias and nested setting hook

This bounded route addresses actual original corpus input
`6cc13d192f9c69f8df53463cfa61aba12f095648a8ddffe6b72184dde2a946f0`:
a local `ModConfig c = ModConfig.get()`, a conditional write to
`c.hideCrosshair`, an inverted nested `c.hud.shown` write, and
`ModConfig.save()`. The raw captured source has unresolved library imports
and the config class's public filename is not valid standalone Java. The
new route refuses that raw text. Imported, registered equivalents retain
the same callback and config fields.

The proof requires actual explicit Cloth Config `ConfigData` and
`AutoConfig` identities, exact public static getter and save wrappers,
a real Fabric tick registration in a sole ClientModInitializer method
following an exact standard GsonConfigSerializer registration, and a single
fresh owned nested config instance. Config field uses are resolved to their
actual source class/field IDs and the callback local's exact binding ID.
The nested field must not be excluded/transient/volatile; nested options
are independent boolean defaults, and optional private metadata getters
must be ordinary field-only getters. Enum metadata classes must contain
inert constants only. There are no unrelated callback calls, escaped or
reassigned config aliases, additional instances, foreign field effects,
custom serializers, side-effecting save wrappers or unknown initialization.
The final save is accepted only after at least one unconditional setting
write.

The native report must already contain the matching original direct root
settings metadata. The route adds only the nested bool options with exact
qualified Java field identity, keys, labels and language names, refusing
ambiguous/colliding keys. The entire previously inert hook source is
accounted for using actual AST statement spans (including an exact legacy
continuation diagnostic only at its source if-statement); no partially
translated callback or existing unrelated class/hook/variable output is
replaced. Horizon emits the known string-keyed `setting_bool` and
`set_setting` API, whose latter write persists the value. The redundant
plain save then has no additional configuration effect in this supported
profile. Sunrise remains the actual original's explicit Java TODO sequence:
its stock SDK expects registered owner-bound SettingKey/SettingValue values,
not Horizon names. No Sunrise settings operation is claimed.

The differential harness uses unchanged original core and default CLI,
native backend and default CLI, and compares all relevant full projections
(settings, classes, hooks/Sunrise, variables, counters). The actual
fully-imported Java source is compiled with minimal Cloth/Fabric registration
and persistence stubs, and actual generated Rust callbacks are compiled
against a deterministic settings-state observer. The JVM verifies a plain
save once per tick and the state snapshots after user changes; target
persistence is represented by the host setting writes rather than a claimed
identical filesystem/save callback. Separate stock Horizon SDK type-checks
use the exact emitted settings operations. The Sunrise type-check is an
explicit TODO-only projection, not a functioning configuration port.

## Final measured receipts

`config-alias-hook-proof.json` records integrated CLI SHA-256
`c229422fe0b1f96158a5b9477fa49c7337406a250bab7afb19085762932c1345`
and integrated backend SHA-256
`cab771461259e34ee6a14e6c83077962fb4768adb2bc8b44995e42a5f59e6729`.
Three imported/registered variants have exact original default CLI full
reports and exact original full core projections (including Horizon and
Sunrise hooks, settings metadata, classes, variables and counters).
All three convert 5/5 source operations and emit the five original settings,
including nested `Hud.shown` and `Hud.big`. The native and original emitted
Rust callbacks match actual JVM state across 15,003 observations, 5,001
each. The raw missing-import source and seventeen additional visibility,
ownership, initialization, side-effect, unknown receiver or serializer
controls retain their full prior CLI/core reports unchanged.

`config-alias-hook-sdk.json` records successful stock Horizon SDK
type-check of all three actual emitted setting access/update hooks and
stock Sunrise SDK type-check of their explicit TODO-only projections.
The SDK configuration interface source hashes are preserved. This is
not a claim of working Sunrise configuration or in-game verification.

`config-alias-hook-regression.json` records all 77 earlier standalone,
nested, cross-stateful, multifile and linked-class source reports unchanged,
with all 10 prior exact original reports preserved, and all 18 previous
configuration persistence default CLI/full-core reports unchanged.
All four previous persistence positives still match the original full
core settings/Sunrise projection. Three final isolated native tests
passed with the exact final source-identity guard and both additional
configuration variants.
