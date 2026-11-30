<p align="center"><img src="assets/logo.png" alt="Hopper logo" width="128"></p>

# Hopper

Hopper helps port Fabric and NeoForge client mods (Java/Kotlin) to [Horizon](https://github.com/horizon-rust/horizon) and [Sunrise](https://playsunrise.net) native mods (Rust).

**Try it: [usehopper.dev](https://usehopper.dev)** · **Chat: [Discord](https://discord.gg/kKqTbptz2T)**

> **Hopper is not an official Horizon or Sunrise project.** It is made by mod authors, for mod authors, and is not endorsed by the Horizon or Sunrise teams.

## What it does

Hopper keeps a **library** of mappings, each one saying "this Fabric or NeoForge thing is this Horizon thing":

| Fabric or NeoForge | Horizon |
| --- | --- |
| `HudRenderCallback.EVENT` | `render_gui_post` hook |
| `ClientTickEvents.END_CLIENT_TICK` | `client_tick_post` hook |
| `ClientTickEvent.Post` (NeoForge) | `client_tick_post` hook |
| `KeyBindingHelper.registerKeyBinding` | `register_key_mapping` |
| `DrawContext.fill` | `draw.fill` |
| drawing your own body in first person | no Horizon API yet |

On top of the library, Hopper has:

1. **Checker:** paste a Modrinth link. Hopper checks the license, looks at what the mod uses, and says which parts map to Horizon and Sunrise and which don't: *easy*, *partial* or *needs a person*.
2. **Generator:** makes the Horizon mod project (`Cargo.toml`, `horizon-mod.toml`, hooks, settings, key binds, lang file, credits), with TODOs where the logic goes. It can also make a [Sunrise](https://playsunrise.net) project (`sunrise-mod.toml`), Sunrise being a fork of Horizon with the same kind of mod API.
3. **Converter:** turns common Java patterns inside those hooks into Rust, from the mod's public source code. It only converts what it has a rule for, and grows rule by rule.

4. **Finished ports:** a list of Fabric and NeoForge mods someone already ported, tested and published on the Horizon registry. Checking one of them points you to the finished mod ([ports/](ports/README.md)).

**Status:** early, and working.

- The library has about 1,000 mappings (Fabric, NeoForge and Minecraft): about 360 written by hand and the rest generated from the SDKs, each checked against Horizon's and Sunrise's SDKs and Minecraft 26.3.
- The checker reads Fabric and NeoForge jars, and works on the command line and as a website: [usehopper.dev](https://usehopper.dev) (`server/`).
- The generator writes a starting project that builds against Horizon's SDK, or Sunrise's (`--target sunrise`), with TODOs where the logic goes. Where Sunrise does it differently from Horizon (reading key presses, client commands, clipping, config files), a Sunrise project gets the Sunrise way.
- The converter reads the mod's public source code (GitHub, open licenses only) and turns the code inside the Fabric and NeoForge events it knows (client tick, HUD drawing and HUD layers, chat messages, Fabric client commands with their arguments, joining and leaving a server, game start and close) into Rust, one statement at a time. What it can't convert stays as a `// TODO (Java):` comment.

**What's next:** see the [roadmap](ROADMAP.md).

```sh
cargo run -q -p hopper-cli -- check https://modrinth.com/mod/commandkeys
cargo run -q -p hopper-cli -- port https://modrinth.com/mod/commandkeys --out commandkeys-horizon
cargo run -q -p hopper-cli -- convert path/to/mod/src   # try the converter's rules on Java source
```

## No AI inside

Everything in Hopper is rule-based: the library is plain files written by people, and the tools only match and fill in. Nothing is sent to an AI model, and the output never pretends to be more finished than it is.

## Rules

- **License first.** Hopper never helps port a mod that is all rights reserved, has no license, or is obfuscated. Mods under a copyleft license (GPL, LGPL, MPL...) are flagged: a port that reuses their code must keep that license.
- **Credit the original.** Every generated project credits the mod it came from, in `horizon-mod.toml` and the README.
- **Source code only when allowed.** The checker reads only the names a mod uses, never decompiling it. The converter reads a mod's public source code, and only for licenses that allow porting.
- **Honest output.** Hopper always says what was not ported. A generated project with TODOs is a starting point, not a finished mod.
- **Test in game.** A ported mod must be tested in game before it goes to the Horizon mod registry.

## Contributing

The easiest way to help is adding a library entry: one small TOML file. Converter rules and finished ports are welcome too. Start with [CONTRIBUTING.md](CONTRIBUTING.md), and come say hi on [Discord](https://discord.gg/kKqTbptz2T).

## License

[MIT](LICENSE).
