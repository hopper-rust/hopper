# Hybrid converter candidate evidence

These are **compile-only candidates**, not graduated implementation-tested
functions and not proof of complete Java source or mod behavior. They expand
actual existing Blood converter routes and deliberately preserve unsupported
Java as TODO. No production checkout was changed.

Compiler: Blood 0.0.29, the existing pinned toolchain. Command:
`blood check converter --offline` from the candidate blood workspace.
See [compiler receipt](hybrid-converter-check.txt). Targeted authored fixtures
are in `blood/converter/hybrid_converter_tests.blood`; these are not an
exhaustive Rust/native differential or game/SDK proof.

| Original Rust declaration | Native Blood candidate | Actual new boundary |
|---|---|---|
| `core/src/convert/commands.rs:41::Tried::order` | `command_routing.blood::command_order` | Actual parent/name trie and stable runtime dispatch order. |
| `core/src/convert/commands.rs:107::part` | `commands.blood::part_at` | Verified FloatArgumentType literal bounds and exact widened f32 values for DoubleArgumentType. |
| `core/src/convert/commands.rs:161::has_quoted` | `command_routing.blood::command_has_quoted` | Source-defined quoted branch detection used in preflight block closure. |
| `core/src/convert/commands.rs:168::exposed` | `command_routing.blood::command_exposed` | Directional literal/argument sibling exposure comparison incl bound identity. |
| `core/src/convert/commands.rs:186::needs_java` | `command_routing.blood::command_blocked` | Transitive same-root blocked closure and additional conservative ambiguous pair veto. |
| `core/src/convert/commands.rs:278::commands` | `commands.blood::command_block` | Stable trie-sorted executable command branches, blocked/unsupported disjoint path retention without discarding independent root. |
| `core/src/convert/config.rs:39::words` | `config.blood::config_label` | Original underscore/hyphen/dot title-case normalization with first Unicode scalar. |
| `core/src/convert/config.rs:52::number` | `config.blood::config_number` | Finite scientific notation, separator validation, actual f32 finite checks and existing integer width guard. |
| `core/src/convert/config.rs:58::current_name` | `config.blood::old_config` | Numeric legacy suffix trims preceding underscores exactly. |
| `core/src/convert/config.rs:68::range` | `config.blood::config_range_step` | Shared finite range/default/step policy on actual config providers; rejects overflow width. |
| `core/src/convert/config.rs:79::bounds` | `config.blood::bounds_at` | Bounded min/max annotation values use expanded validated scientific/underscore numeric parser. |
| `core/src/convert/config.rs:89::Config::new` | `config.blood::scan_toggles` | Direct and registered provider settings now admit broader numeric inputs using shared range policy. |
| `core/src/convert/config.rs:239::Config::leave_old` | `config.blood::named_toggles` | Current Config_VN-style class normalization now filters obsolete variant. |
| `core/src/convert/config.rs:293::spec` | `config.blood::spec_option` | Registered NeoForge literal numeric spec options share validated wider number/range policy. |
| `core/src/convert/mixin.rs:62::all` | `mixins.blood::annotation_values` | Bounded recursive annotation array and class/method string list handling. |
| `core/src/convert/mixin.rs:133::kept` | `mixins.blood::kept_mixin` | Actual supplied library hook lookup and allowed pre/post counterpart; inert TODO only. |
| `core/src/convert/mixin.rs:145::injected` | `mixins.blood::convert_injections` | Multi-target/method association, wrapped At and simple nonvoid handlers retained inert; known executable exact single-target path unchanged. |
| `core/src/convert/mod.rs:627::convert` | `converter.blood::convert_with_hooks` | Actual event map is now threaded into the Mixin discovery and retained hook generation path. |
| `core/src/convert/state.rs:80::value` | `state.blood::state_init` | Mutable known integral initializers no longer restricted to two lexical tokens; full-width and hex constant folding. |
| `core/src/convert/state.rs:125::whole` | `state.blood::const_integer` | Recursive signed/hex/underscore Java literal arithmetic with exact int/long wrapping and unary negation. |
| `core/src/convert/state.rs:170::State::new` | `state.blood::state_candidates` | Expanded admitted lexical static initializers flow into actual state declarations; single known listener ownership still bounded. |

## Remaining boundaries

- Existing ownership, unknown Java body and host API refusal rules are unchanged;
  finite arithmetic expansion does not infer arbitrary static values, symbolic
  evaluation, reflection, floating atomic state or arbitrary source graphs.
- Config numbers are lexically validated and finite; unsupported nested
  settings objects, arbitrary config libraries and settings persistence remain
  partial. The converter still preserves its incomplete status.
- Command routing preserves TODO for ambiguous/quoted or unsupported actions;
  it does not claim complete Brigadier dispatch or argument/UI registration
  bounds. Actual native SDK integration and runtime comparison are still needed.
- Multi-target/method mixins never execute automatically. Their valid hook
  associations are inert TODO comments; an exact single-target known injection
  remains the only executable admitted form. Unsupported types and ambiguous
  hook mappings are not guessed.
