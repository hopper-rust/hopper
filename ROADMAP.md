# Roadmap

What Hopper can do today, what comes next, and what it won't do. The order can change: if you want something sooner, say so on [Discord](https://discord.gg/kKqTbptz2T) or open an [idea](https://github.com/hopper-rust/hopper/issues/new/choose).

## Done

- **Library:** about 230 mappings from Fabric, NeoForge and Minecraft names to Horizon, each checked against Horizon's SDK and Minecraft 26.3.
- **Checker:** reads Fabric and NeoForge mods. Paste a Modrinth link, get *easy*, *partial* or *needs a person*, on the command line and on [usehopper.dev](https://usehopper.dev). The license is checked first.
- **Generator:** a starting Horizon project that builds, pinned to the Horizon build you pick.
- **Converter:** turns the code inside common Fabric and NeoForge events (client tick, HUD, chat, join and leave, start and stop, and Fabric client commands) into Rust.
- **Finished ports list:** checking a mod someone already ported points you to the finished one.
- **NeoForge mods:** read, mapped and converted like Fabric ones: `@SubscribeEvent` and `addListener` listeners, HUD layers, chat, ticks, and the event's getters.

## Next

### 1. Sunrise as a second target

[Sunrise](https://playsunrise.net) is a fork of Horizon with its own mod format (`.smod`, `sunrise-mod.toml`, the `sunrise-mod-api` crate). It doesn't run Java mods either, so the same porting work applies.

- [x] compare its mod API with Horizon's: the same hooks for nearly everything Hopper maps, with the same event fields,
- [x] the generator and the website make a Sunrise project (`hopper port --target sunrise`, or pick Sunrise next to *Download starter project*); what Sunrise lacks is kept as comments,
- [x] write the Sunrise way of what it does differently: reading key presses (`mod_key_mapping`), client commands (`executes_client`), clipping (`with_scissor`), config files (`config_dir`),
- [ ] check the library's notes against Sunrise.

## All the time

- **Grow the library.** Every *needs a person* report lists names Hopper doesn't know yet: each one is a small library entry anyone can add.
- **Finished ports.** Add mods you ported and tested in game, so the next person finds them.
- **Missing Horizon APIs.** Some things mods do have no Horizon API yet (showing a toast, a detached camera, your own arm under a held item). We ask Horizon for them and update the library when they land.

## Maybe later

- Running the checker in the browser, so the website doesn't need a server.
- Quilt mods, which are close to Fabric ones.

## Not planned

- **Forge mods.** Most Forge modders moved to NeoForge, Forge's fork, and almost every Forge mod on 26.x also has a NeoForge or Fabric version, which Hopper checks instead.
- **Forge and NeoForge before Minecraft 26.1** (1.20.1, 1.21.1...). Their jars use scrambled names that Hopper can't read without extra mapping files, and they're for older versions than Horizon plays.
- **Closed licenses.** Hopper stops at the license for mods that are all rights reserved, have a custom or no license, or are obfuscated. That won't change.
- **AI.** Hopper stays rule-based: a dictionary written by people and a rulebook.
