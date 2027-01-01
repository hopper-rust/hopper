# Converter — experimental Java → Rust translator in Blood 0.0.29

This package ports part of Hopper's **real** `core/src/convert/` logic to Blood. It produces **Rust source for Horizon/Sunrise**, not stand-alone Blood mods. The package does not replace the full Rust converter: every JSON result contains `complete: false`. Explicitly opt in to the Blood path; the full `hopper port` currently retains the original Rust converter as a fallback. Never present partial conversion as a completed mod.

## Run

The only dependency is the Blood standard library. The compiler is pinned to 0.0.29. From the package directory:

```sh
blood --version
blood check
blood test --engine vm
blood test --engine native --release
blood build hopper.apps.converter.main --release -o hopper-converter
printf '%s\n' '[{"path":"A.java","text":"import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class A { void init() { ClientTickEvents.END_CLIENT_TICK.register(client -> { client.player.sendSystemMessage(Component.literal(\"Hi\")); }); } }"}]' | ./hopper-converter
```

The program reads an array of JSON objects with string fields `path` and `text` from stdin. It writes one JSON object to stdout. Malformed requests, input above 32 MiB or I/O failures produce a diagnostic on stderr and exit code 1. The internal structure corresponds to the original Converted (hooks, sunrise, key_defaults, key_ids, keys, variables, settings, classes, statements, converted, kept), with additional warnings and complete fields. The Rust CLI prints only six fields (classes as a list of files, hooks, key_defaults, statements, converted, kept). Comparisons and adapters need the appropriate projection; do not drop warnings without separately signaling them.

Public APIs: `converter.convert(files: Vec<converter.JavaFile>) -> converter.Converted`, `converter.snake`, `converter.variable`, `converter.key_id`, `converter.glfw_key_name`, `converter.version`, `converter.span`, `converter.holds`, and `converter.one_of_each(files, game, loader)`. The latter selects source variants as copies.rs does when the caller knows the Minecraft version. The CLI still accepts an array of preselected files. Alternatively, send an object `{"files":[...],"game":"26.4","loader":"fabric"}`: for up to 4096 files, one_of_each runs before conversion, and the output format remains unchanged.

## Phase 2

This continuation improves the same explicit opt-in converter; the Rust fallback and `complete: false` contract remain unchanged. New structural command translation lives in `commands.blood`, bounded toggle discovery in `config.blood`. The old 16-fixture comparison improved from 12 exact matches to 14; five additional fixtures were tested and matched exactly, producing **19/21** exact six-field comparisons overall. The test runner now executes 29 tests in both VM and native modes.

The actual Rust converter is the comparison oracle, not the Java runtime. In particular, its Horizon integer argument grammar uses i64 parsing and its generated command return conventions are retained. A result matching the six-field Rust CLI projection still does not establish exact behaviour for every Java input, nor does it prove game execution. Unknown or potentially overlapping command branches remain inert TODOs rather than executing speculative code.

## Actual coverage

| Original Hopper component | Blood implementation |
|---|---|
| Java lexer replacing tree-sitter-java | Bounded tokenizer for strings, character literals, comments, matched brackets and byte offsets. Ambiguous Unicode escapes, Java text blocks, unclosed constructs and exceeded limits are refused. This is not a complete Java grammar. |
| Fabric event listeners | Nine known events (tick pre/post, HUD render, chat GAME/ALLOW_GAME, join/disconnect, setup/stopping); import-based discovery, lambda expression/block, unique this::method, simple parameters. |
| HudElementRegistry | addFirst/Last and attachElementBefore/After on known layers, layer guard, separate Horizon/Sunrise mappings. |
| NeoForge listeners | @SubscribeEvent with import/explicit type; addListener with a class argument or typed lambda; tick, render, GUI layers, chat, login/logout. Unique same-file this::method subscriptions with a known typed event resolve, and subscriptions and direct registrations of that same method are deduplicated. Ambiguous or cross-file references remain unconverted. |
| Key mappings | Direct KeyMapping/KeyBinding fields and the exact Lazy.of(() -> new KeyMapping(...)) form, GLFW/InputConstants names, base IDs with collision handling, sorted language keys, while consumeClick/wasPressed. Other registration mechanisms are not covered. |
| Java statements | Simple if/else, role null checks, return, Flow::Cancel for allow_game and terminal NeoForge cancellation; key-click while; narrow int/++/compound-assignment subset and immutable boolean local bindings/cancellation. Mutated parameters, unresolved conditions, unknown exits, and ambiguous references remain TODOs. |
| Known game calls | Basic host.chat_line/show_action_bar, send_chat/command, close_screen, is_paused, local_player guard; literal/translatable/empty Text/Component; simple string + known int; draw.fill/text with restricted literal arguments/colour; direct Minecraft.getInstance/getGuiGraphics aliases with mutation checks; a simple Text/Component color style from ChatFormatting/Formatting. Unknown effects do not execute. |
| Source variants | version/span/holds/one_of_each; version ranges, nearest previous version, loader/source-folder rank, class+package. |
| commands.rs | Structural ClientCommands.literal/argument/then/executes trees with bounded recursion and disjoint paths; integer, word and greedy text argument bindings, literal text feedback/error and return success; actual generated Horizon registration + command handlers and Sunrise executes_client callbacks. Quoted arguments preserve original Brigadier parsing as TODOs; overlapping paths, requires guards, bounded arguments, unknown actions, unsupported builder methods and unsupported argument types remain inert. |
| classes.rs / writer / kept / game | Arbitrary own classes/methods, ownership graph, field semantics, lifetimes and auto-generated class modules **are not ported**. Empty classes does not establish an absence of Java classes. |
| config.rs | Narrow, unannotated public instance boolean fields of an exact top-level ConfigData class with a single trivial typed public static get() accessor; same-package or explicitly imported unique setting; emits Toggle metadata and Horizon host.setting_bool / literal set_setting calls. Sunrise settings remain Java. Ambiguous, static/final/transient, nested, enum, ranged, holder and annotated settings are not supported. |
| state.rs, mixin.rs, own.rs, Library matching | Full state fields, mixin injection, cross-file method resolution, symbol table, Library-only events and matching are not implemented. variables remain empty; unknown mixins produce a warning. |
| Complex expressions | Arbitrary parser AST, casts, complete Java numeric promotion/overflow semantics, Java escape strings, generic types, arbitrary loops, complex style formatting, unsafe/static imports, aliasing, interprocedural mutation and dataflow are not supported. |

Limits: up to 1 MiB per source file, 150,000 tokens and 256 levels of matched delimiters, 64 transformation levels, and 16 MiB total Java source. True Java name-resolution semantics are not established. Strings are restricted to literals without Java escape sequences; untranslated Unicode or complex symbols remain in the original. Do not use on arbitrary large untrusted corpora without external CPU/time and memory limits: file selection and registration discovery have quadratic worst cases. Command trees are limited to 16 nesting levels and 128 recognized uses per registration; setting discovery is bounded at 200 options. Cross-file symbol resolution and the full Java/Brigadier name and dispatch semantics remain incomplete. The source files are never changed. Only known operations generate Rust; the rest within recognized listener blocks remain `// TODO (Java):`, including outer conditional guards. After an unknown exit, subsequent operations may also remain TODOs (deliberately more conservative than upstream Rust).

## Verification

Linux x86-64, Blood 0.0.29. `blood check`: pass. `blood test --engine vm`: 29 of 29. `blood test --engine native --release`: 29 of 29. `blood build hopper.apps.converter.main --release`: pass. The CLI was independently executed and its results compared with the built original Rust CLI on 20 named upstream raw Java fixtures and one two-file reconstruction of the upstream config test.

`differential-results.json` contains the saved results. `differential.py` is the reproducible local script (requires the original Hopper source tree, original binary and Blood binary; no network needed):

```sh
python3 differential.py --rust /path/to/rust/hopper --blood ./hopper-converter --upstream /path/to/original/hopper
```

**19/21** exact matches across six Rust CLI output fields: classes, hooks, key_defaults, statements, converted and kept. Two discrepancies are explicitly preserved in the JSON: hud_elements_by_layer (an unsupported early return makes following draw code remain TODO; upstream emits the draw with a warning) and more_client_rules (now translates the safe alias/key/style segment, but leaves scheduling and time/Objects.equals unresolved). In particular a Java Long compared via Objects.equals to an Integer need not have the numeric-equality semantics of Rust, so no guessed translation is emitted. Partial results do not count as matches. Sunrise-specific HUD, command callback and setting behavior, quoted/overlapping command rejection, and unsupported configuration checks are separately included in the 29 Blood tests. Whole real Java mods, runtime behaviour of resulting Rust mods, networking, macOS and Windows were not tested. Generated Rust fragments were checked against the existing converter's output, not compiled against real game SDKs.

Keep original Java source and the original Rust converter for unsupported input rather than attempting a risky replacement of Hopper. Full parity is a prerequisite.
