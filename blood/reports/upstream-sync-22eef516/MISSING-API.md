# Register of missing and unverified APIs

Original data: hopper-rust/hopper, commit `22eef5165614ed58448c5fc0aec937c3d77bcf0a`. Modrinth survey dated 2026-12-30: 17404 mods.

These are the original Hopper records, not a new SDK audit. `missing` denotes an explicit library entry; unknown symbols are not treated as proven missing. The minor flag belongs to the original entry and does not guarantee it can safely be ignored in every mod.

| Target | direct | partial | missing | Names including aliases for missing entries |
|---|---:|---:|---:|---:|
| Horizon | 751 | 5546 | 46 | 717 |
| Sunrise | 765 | 5486 | 92 | 874 |

## Most frequent confirmed missing Horizon APIs

| Entry ID | Number of mods in survey |
|---|---:|
| `missing/gpu-backends` | 159 |
| `missing/data-fixers-add-fixers` | 156 |
| `missing/gpu-device-get-device-info` | 152 |
| `types/entity-set-id` | 141 |
| `missing/chunk-storage` | 111 |
| `missing/light-engine-internals` | 104 |
| `types/baked-glyph` | 101 |
| `types/entity-move-function` | 96 |
| `missing/vanilla-structure-pieces` | 91 |
| `missing/user-get-access-token` | 90 |
| `missing/noise-chunk` | 82 |
| `types/entity-is-pushable` | 82 |
| `types/texture-filtering-method` | 78 |
| `types/user-api-service` | 69 |
| `missing/data-fixer-builder` | 68 |
| `missing/connection-pipeline` | 64 |
| `missing/device-limits` | 60 |
| `missing/datafix-schemas` | 57 |
| `types/server-pack-manager` | 56 |
| `types/cloud-status` | 53 |
| `types/blender-empty` | 50 |
| `gui/pack-selection-model` | 44 |
| `types/world-loader` | 44 |
| `missing/realms` | 40 |
| `types/profile-key-pair-manager` | 40 |
| `missing/file-fixes` | 34 |
| `missing/empty-light-engine` | 27 |
| `types/profile-key` | 26 |
| `mixins/command-suggestions-list-extract-render-state` | 25 |
| `missing/material-rule-context` | 24 |

## Files

- `missing-api.tsv`, `missing-api.json`: exact records for both targets with aliases, original notes and source paths.
- `unknown-symbols.tsv`: unknown names and third-party dependencies, not evidence of a missing API.

Do not add empty hooks or claim a mod is ready based on a single status. Every actual mod port requires verification of its license, source code, selected SDK, compilation and in-game behavior.
