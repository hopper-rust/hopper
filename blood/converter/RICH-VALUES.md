# Rich Java hook values and checked SDK reads

This independent Blood overlay extends the previously verified event/hook value translator. It targets original Rust `core/src/convert/java.rs` (`call`, `text_call`, `is_kept_text`, `sets_screen`, `log_line`, `draw_call`, `role`, `is_client`, `is_connection`), `java/kinds.rs` (text-kind and move behavior), and the original typed drawing/text helpers in `convert/classes/game.rs` and `graphics_{horizon,sunrise}.txt`. It does not replace the Java class writer, arbitrary method/overload resolution, or event/control-flow ownership. It is not a complete Java implementation.

## Text, logs and effects

- Known vanilla `Component`/`Text` factories, `literal`, `empty`, `translatable` with bounded component/string/integral/Boolean arguments, `.copy()`, `.append(String|Text)` and exact named formatting constants. Nested and multiple styles preserve the structured `TextStyle`; reset, unresolved styles, arbitrary component object types, floating-text approximation and fake imports remain TODO. A Java component-changing chain is admitted only from a **fresh factory/copy** receiver. Changing a shared/local/received component is not silently translated into a mutation of a Rust clone. Typed `Text`/mutable component locals are tracked and cloned when reused; plain `getString()` invokes the actual target host method. Unresolved text mutation referencing an admitted local rolls back the listener.
- Known unambiguous `static final Logger` fields imported from SLF4J or Log4j, `info`, `warn`, `error`, `debug`, `trace`. Exact `{}` placeholder counts only, no unknown formats/escapes, arbitrary logger objects, or formatting guessed from floating/structured values. Arbitrary logger backend/filter/identity semantics are not recreated. `log::` emission requires the real Rust `log` crate if the fragments are compiled into a generated project, as in the upstream generator.
- Exact local client/connection/player receiver patterns: dynamic string chat and command sending, `setScreen(null)` on the client or GUI, screen-null/playing tests, text chat and non-color-cycling action bar/overlay. These are code conversions, not executed network actions. Sunrise does not expose `show_action_bar` in the pinned API names, so those target statements remain TODO instead of emitting an unavailable host call.
- Local player `getX/getY/getZ`, `getYRot/getXRot`, `isAlive`, and level `getGameTime/getOverworldClockTime` use actual SDK `EntityRef.position/rotation/is_alive/level`, `LevelRef.game_time/day_time`. A missing/stale handle ends the current generated hook (`Flow::Continue` for a flow hook), not a panic or a fabricated zero/time/position. These new getter rules are intentional extensions where the original Rust converter leaves Java TODO; actual SDK signatures are compiled in the proof. No live world values or gameplay behavior are asserted.

## Drawing and rollback

The plain string draw path retains the existing direct SDK call. Rich structured text uses the original target drawing interfaces, `GuiDraw::Text` and `DrawContext.gui_paint` on Horizon; `DrawContext.draw_gui`/`GuiCanvas.text` on Sunrise. Text style/translation is not flattened. A tuple stages arguments in their original order, before a mutable draw borrow. This also handles centered text, verified font width for plain/structured text, and exact `fillGradient`; unknown pose/scissor state, unknown shadow expressions and unverified drawing calls remain TODO. Color-cycle overlay and custom screen reconstruction are deliberately not assumed. The SDK's actual drawing methods and command types, not invented stubs, are used. Reused local names in TODO lines are checked at lexical word boundaries; an unsupported Sunrise-only local reference rolls back the Sunrise body while preserving valid Horizon output. See the earlier `EXPRESSIONS.md` for bounded expression/candidate limits. Logger candidates and translatable/style args are additionally bounded.

## Reproduce and evidence

With Blood 0.0.29 and the unchanged Rust `hopper_core::convert::convert` direct oracle adapter used by the event/expression proof:

```sh
blood --all-errors check
blood --all-errors test --engine native
blood --all-errors test --engine vm
blood --all-errors lint
blood build -o /tmp/hopper-rich-converter
python3 rich-differential.py --blood /tmp/hopper-rich-converter --rust PATH_TO_RUST_ORACLE > rich-differential-results.json
python3 expression_differential.py --blood /tmp/hopper-rich-converter --rust PATH_TO_RUST_ORACLE > rich-expression-regression-results.json
python3 rich_sdk.py --sdk PATH_TO_PINNED_HORIZON_SDK/crates/horizon-mod-api --cargo PATH_TO_CARGO --report rich-differential-results.json > rich-sdk-results.json
```

- The 47 direct Rust core fixture comparisons are all stored. **25/47 complete reports matched exactly**, with **37 supported nonzero cases and 10 fully retained/refused cases**. Differences are reported rather than suppressed: supported new style varargs/translation args/copy, clone-safe ownership and shared-message mutation refusal, invalid foreign Component/unsafe callbacks refusal, unavailable Sunrise action bar, direct rich drawing/size/gradient versus original Graphics wrapper, and new checked local world reads. The prior **46 expression fixtures were all unchanged byte-for-byte in Blood output** (30/46 exact Rust as before).
- **83/83 native and 83/83 VM tests** passed, including six new rich-value tests. Lint exited successfully with advice only (two manual search-loop style advisories and one preexisting state advisory). The real pinned Horizon API crate compiled all **37 supported generated hook fragments** with `cargo check --offline --tests`; **19 SDK-linked Rust tests actually ran and passed**. They execute generated fresh/owned Text components, styles, translations, clone-before-mutation, local logger trace, and actual SDK `DrawContext` trait-backed paint/position/color/gradient observations. Only the proof's runtime observation methods are locally mocked; the API types and signatures are the real installed Horizon SDK. No network, live game host, in-game load or Sunrise SDK compilation is claimed.
- Proof uses one build job and the existing offline dependency cache. No external request or production mod action is involved; all Java fixtures are synthetic. Intentional TODOs and target differences are kept explicit.

See the subsequent [uniquely owned fresh Text mutation proof](OWNED-TEXT-MUTATION.md) for the verified narrow exception: one fresh, nonescaping mutable local, standalone append/style mutations, and one terminal chat observation. Shared receiver changes and repeated observations still remain TODO.
