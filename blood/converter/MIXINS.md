# Phase 3 converter slice: Mixin injection points

The Blood converter now reads a deliberately bounded subset of real Java Mixin annotations instead of treating every Mixin as unexplained unsupported input. This remains an **opt-in partial converter**; `complete: false` and the Rust fallback are unchanged. Original Java source is never modified.

## Coverage and boundary

- Structural token spans, not substring matching: top-level `@Mixin` with one class literal or one string target; `@Inject` with one method identifier (including JVM owner/descriptor spelling); one `@At` with only its `value` at HEAD, RETURN or TAIL. Conflicting annotation imports and ambiguous class/method targets are refused. Array form is accepted only when it has exactly one target.
- Exact upstream rule subset: Minecraft.tick pre/post, ClientPacketListener.handleLogin post, whole HUD pre/post, and the named HUD layers (crosshair, hotbar, effects, boss overlay, sleep overlay, overlay message, title, chat, scoreboard sidebar, selected item name, vehicle health). Both Horizon and Sunrise derive their emitted lines from the bounded converter.
- CallbackInfo cancellation translates only when the hook supports cancellation, `cancellable=true` is declared, and the call is terminal in its translated block. A terminal guarded cancel uses `return Flow::Cancel;`. Draw parameters are not bound to a hook without a draw context, and conflicting imports/duplicate draw or callback parameters are refused. Minecraft player access requires an explicitly shadowed `LocalPlayer player` field; arbitrary `this` methods are not treated as Minecraft. Imported `Minecraft.getInstance().isPaused()` in recognized Mixin context is supported. No assumptions about an unshadowed `this.player`.
- Original rule-less code remains TODO. Known hook-only associations (e.g. `@WrapMethod` on Minecraft.tick, a non-HEAD/RETURN/TAIL injection in tick, and unsupported food HUD layer) preserve inert source comments with the upstream provenance and increment `kept`, not `converted`. Further unknown targets/methods emit a source-retained warning and no guessed hook.
- Explicit shifts, slices, ambiguous targets or injection points, static/non-void handlers and unsupported annotation shapes are not executable translations. The limit is 128 recognized injections per class. Nested mixin classes, complex annotations, the complete library-based inference, arbitrary interprocedural field mutation and every MixinExtras operation remain unsupported. Callback ordering and complete runtime Mixin semantics are not proved.

## Verification

The differential script calls the compiled **original Rust Hopper CLI** with the original library, and the separately compiled Blood converter with the same synthetic Java inputs. No Java bytecode or game code is executed. Comparison projects the original six CLI fields (hooks, key_defaults, statements, converted, kept, classes). The source is provided inline in `mixin_differential.py`; `mixin-differential-results.json` captures both raw projected outputs, not just counts.

```sh
blood check
BLOOD_NO_VERDICT_CACHE=1 blood test --engine vm
BLOOD_NO_VERDICT_CACHE=1 blood test --engine native --release
blood build hopper.apps.converter.main --release -o hopper-converter
python3 mixin_differential.py --rust /path/to/rust/hopper --blood ./hopper-converter --upstream /path/to/original/hopper
python3 differential.py --rust /path/to/rust/hopper --blood ./hopper-converter --upstream /path/to/original/hopper
```

Verified on Linux x86-64 with Blood 0.0.29 and the original Rust Hopper binary: `check` passed; **37/37 tests passed on the VM and 37/37 natively in release**, with zero skipped or refused; the native CLI built. **14/14 new Mixin CLI fixtures exactly match all six projected Rust fields**, while the previous corpus remains **19/21** (the same two documented gaps). The saved `phase3-regression-results.json` records the previous corpus rerun.

The synthetic cases cover precise tick HEAD/RETURN/TAIL, an explicit shadowed field and null guard, absence of a shadowed field, whole and layer HUD rendering/cancellation, known late login, unknown/kept injection points, and method wrappers. Independent Blood tests additionally confirm that ambiguous target arrays, nonterminal/unsupported or undeclared cancellation, conflicting imports, shifted/sliced locations, and annotation-like text in strings and comments never cause speculative executable translation.

No generated mod was compiled against a real game SDK as part of this slice. This is source-conversion parity on selected fixtures, not proof of full Java runtime parity.
