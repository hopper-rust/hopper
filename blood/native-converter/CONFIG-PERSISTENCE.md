# Source-owned config persistence

The original `Translator::saves_config` suppresses a Java save because Hopper renders a successful settings write to persistent host settings. Its broad `getConfigHolder` name shortcut is insufficient evidence by itself. The native AST bridge now requires an owned configuration declaration, explicit real AutoConfig and ConfigData imports, a source-defined public/static getter returning that exact class's AutoConfig holder, and a public primitive Boolean field. A source-defined save wrapper must have the exact ordinary public/static no-argument body calling that same holder's save. Alternatively the listener can call the holder directly with the explicit AutoConfig import and the identical class literal.

A pair must be a closed direct Fabric start/end client tick lambda, with exactly two adjacent statements: literal Boolean assignment to that getter's field followed by the matching save. The proof uses project-local owner IDs and rejects ambiguous/shadowed class names, private/unsupported fields and unrelated receiver spellings. Missing or malformed source, observable save/load listener registrations, validation hooks, custom AutoConfig serializer registrations and unresolved wrapper effects are not admitted. Direct known Gson/Jankson/Toml serializer constructor registrations using their verified imports may be present. This is a bounded analysis of supplied source, not proof of unseen external Java callbacks or files.

The bridge removes only an existing exact Java TODO after independently verifying the actual native converter's setting metadata, the matching generated `host.set_setting(ID, key, value)` and the unique exact original source correspondence. It increments the Horizon converted count by one and retains the original two TODOs in Sunrise. This matches the original converter's Sunrise refusal policy; it is not a declaration that the Sunrise SDK lacks a settings API. No new host symbol is emitted. No game or SDK runtime persistence behavior is asserted here.

The remaining original forms (config aliases, nested fields, dynamic values, generic holder types, MidnightConfig/NeoForge save routes, custom serializers, complex control flow and arbitrary own wrappers) stay unclaimed. A partial converter report never implies a finished mod.

## Verified replay

[config-persistence-results.json](config-persistence-results.json) records 18 actual source replays through the independent linked Blood converter, the unchanged c3d1454 native Blood CLI and the original Rust CLI/core (including the original core's variable, settings and Sunrise projections). All four positive cases now convert 2/2 statements, up from 1/2, and match the original core in all nine fields. All fourteen negative cases preserve the prior native CLI's full six-field report. The integrated current release default CLI reproduces the linked backend projection for all 18/18 inputs with no original Rust fallback available. The original Rust converter can erase some of these negative saves; the additional ownership/side-effect checks are deliberate more conservative differences rather than asserted parity. The receipt fingerprints the binaries and individual source payloads. The direct AST predicate test and the positive/negative native converter test groups all pass in the native release engine (3/3).

Reproduce with the previous and current release tools and original reference binaries:

```sh
python3 blood/native-converter/config_persistence_replay.py \
  --baseline /path/to/c3d1454/hopper-blood \
  --blood blood/bin/hopper-blood --backend blood/bin/hopper-converter \
  --reference target/debug/hopper --oracle /path/to/hopper-owned-reference
```

The independent Rust core oracle is the existing `blood/converter/own_oracle.rs`. Omit `--blood` to run the standalone route before the integrated CLI is built.
