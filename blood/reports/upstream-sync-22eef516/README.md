# Upstream data sync: 188929e → 22eef516

- Previous exact upstream snapshot:
  `188929e16228e38e2281a41d85bcfc52fd59d6f8`
- New exact upstream snapshot:
  `22eef5165614ed58448c5fc0aec937c3d77bcf0a`
- Scope: 751 files changed (663 additions, 88 modifications)
  in the actual upstream Git diff; 9,133 insertions and 172 deletions.
  The only changed areas are 748 library mapping TOMLs, two pinned build
  catalog TOMLs and one line in `server/static/index.html`. No upstream Rust
  function source, target build commit, SDK hook signature or game version changed.

The 751 changed files are enumerated in `upstream-data-sync.json`, with each
old/new raw SHA-256, exact corresponding Git blob SHA-1, mapping entry ID,
target status and normalized per-entry projection SHA. All local archive file
Git blobs were independently checked against the two exact commits. Data patch:
SHA-256 `710e671196dad758a53fc6fe917112fb80cf7f1a887846836ea739e7e329c09e`.

## Mapping and build changes

| Item | Prior | New |
|---|---:|---:|
| Entries | 5,680 | 6,343 |
| Horizon direct | 732 | 751 |
| Horizon partial | 4,902 | 5,546 |
| Horizon missing | 46 | 46 |
| Sunrise direct | 746 | 765 |
| Sunrise partial | 4,843 | 5,486 |
| Sunrise missing | 91 | 92 |
| Known Java classes | 7,912 | 8,107 |
| Unique class/member lookup queries | 25,705 | 26,676 |
| Library event-hook rows | 964 | 993 |
| Distinct catalog missing-availability symbols | 1,041 | 1,073 |

663 entries added (20 Horizon direct, 643 partial), 85 mappings modified and
none removed. On Sunrise the new entries are 19 direct, 643 partial, one
missing. Changes that affect existing mapping statuses:

- `mixins/hud-extract-effects`: direct → partial on both targets.
  A layer callback is not the same as a callback per status effect icon.
- `draw/hud-set-overlay-message`: remains partial on Horizon; partial →
  direct on Sunrise, whose host call exposes the stock colour animation.
- New `mixins/end-crystal-renderer-submit`: partial Horizon, explicitly
  missing Sunrise. The new frontend line lists this unavailable feature.

Lookup keys: +971 new, 8 existing changed, no removed keys and no newly
multi-result keys in calls or either target's mixin lookup. No nonmissing
entry refers to an unknown hook name or to a hook marked missing in its
newest selected target build. This is static catalogue evidence, not a
claim of actual SDK/game functionality or runtime semantics.

Build table identity and ordering remain 16 Horizon and 1 Sunrise pins.
The Horizon historical availability matrices add 180 lacks instances
(34 distinct symbols) and remove 40 (4 distinct symbols). The current
newest Horizon pin is unchanged. Sunrise adds five explicit absent API
names: `entity_fluid_heights`, `hover_name_text`, `level_raids`,
`level_update_from_neighbour_shapes_typed`, `menu_stack_limit`.
No common old/new oldest-with selector result changed; 36 symbols entered
and four left the represented missing-symbol union. The detailed exact
per-build lacks delta, including actual historical pin/dates, is in the
machine-readable manifest.

The legacy CLI/browser/server embedded catalogs regenerate byte-identically
because they embed only stable pins and hook signatures. The new pure browser
full catalog includes actual lacks and was tables, so it was regenerated from
the new exact commit; both full embed and per-file receipts changed. The
data-only sync patch leaves game SDK pins, original converted source artifacts
and native strict certified profiles unchanged.

## Actual independent validation

| Check | Observed result |
|---|---|
| Full original Rust and native Blood library loader/entry/mapping comparison | Exact 6,343 definitions, including both target `Entry.on` projections |
| All actual lookup operations | Exact 26,676 keys × normal calls + Horizon mixins + Sunrise mixins |
| Known classes | Exact 8,107 |
| Catalog builds and actual availability selector | Exact 17 complete build rows and all 1,073 symbols on both targets |
| Previously pinned original Rust and native Blood as independent baseline | Exact all 5,680 definitions, 25,705 keys, 7,912 classes, 17 rows and 1,041 symbols |
| Full unchanged original Rust workspace against new exact data | 338/338 tests passed (6 CLI, 307 core, 21 server, 4 web) |
| Focused native Blood checker/source/browser tests | 53/53 passed |
| Actual original Rust source-project generator vs native Blood renderer | 27/27 projects, 228/228 exact member byte contents |
| Actual original Rust web starter generator vs actual pure Blood wasm32 | 27/27 projects, 222/222 exact members (web source-unavailable route) |
| Actual native HTTP smoke | Passed, independently counted 6,343 mappings and all status counts; X-Hopper-Snapshot is new full upstream ref |
| Real HTTP-served WASM worker call shapes | Passed full 6,343-entry library, exact existing check API, resource and Flow/key source starter routes |

The Rust projection probe calls unchanged original `hopper_core::library`,
`Entry.on`, `find`, `find_mixin`, and `builds::all/oldest_with` functions.
The native Blood probe calls the actual current checker library loader,
mapping, normal/mixin lookup, build catalogue and oldest-with selector.
The normalized complete JSON values are compared exactly before their
canonical receipts are written. Raw projection artifacts are not shipped
with this small data-sync proof; they are reproducible using the included
probe sources and the exact two upstream snapshots. The test fixture
projects use the existing original starter example and the independent
original conversion-projection oracle for generator isolation. The actual
browser tests exercise the same source-unavailable workflow as the original
web. None of these are gameplay, mod release, external-service or complete
Java converter claims.

The survey remains the original unchanged 2026-12-30 survey of 17,404 mods.
`MISSING-API.md`, `missing-api.json`, `missing-api.tsv` and
`unknown-symbols.tsv` in this directory are regenerated for the new exact
data and explicitly retain the old survey date. The existing prior-snapshot
reports are left untouched. The report generator accepts an explicit
original upstream commit for future data and no longer guesses an old commit
from unknown inputs; only the two complete known data fingerprints select
their previous default labels.

## Reproduce

1. Check out/recover both exact upstream Git refs, archive their libraries,
   `core/data` and changed public HTML into separate directories.
2. Put the Rust probe template into a temporary original core example and
   compile the original core with that snapshot's actual `core/data`; for
   a reused Cargo cache force recompilation when switching include_str! data
   by touching the two build catalogs. Run it with the exact library path.
3. Put the Blood checker probe template in a private workspace copy's
   checker package and use the included app wrapper as its root
   `hopper.apps.checker.main`. Build Blood 0.0.29 and run with
   `LIBRARY_DIR CORE_DATA_DIR`. Compare both normalized JSON projections.
4. Re-run the original `starters_fixture_oracle` with new data; compare
   actual renderer using its original projection isolation driver. Build
   the pure browser after running `browser/generate_full_catalog.py`.
   Re-run the original web starter oracle and browser matrix on the
   HTTP-served full library; run native server smoke and worker bridge on
   localhost only.
5. Run `sync_manifest.py` on the proof directories and the exact Git
   refs, and regenerate the missing-API report with the selected new data.

The exact per-test receipts, proof sources and result files are in this
directory. No SDK binaries, JARs, generated full mods or private user
project content are included.
