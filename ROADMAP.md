# Roadmap

What Hopper can do today, what comes next, and what it won't do. The order can change: if you want something sooner, say so on [Discord](https://discord.gg/kKqTbptz2T) or open an [idea](https://github.com/hopper-rust/hopper/issues/new/choose).

## Done

- **Library:** about 1,480 mappings, searchable on [usehopper.dev/library](https://usehopper.dev/library), from Fabric, NeoForge and Minecraft names to Horizon and Sunrise, each checked against their SDKs and Minecraft 26.3.
- **Checker:** reads Fabric and NeoForge mods. Paste a Modrinth link, get *easy*, *partial* or *needs a person*, on the command line and on [usehopper.dev](https://usehopper.dev). The license is checked first.
- **Generator:** a starting Horizon project that builds, pinned to the Horizon build you pick.
- **Converter:** turns the code inside common Fabric and NeoForge events (client tick, HUD, chat, join and leave, start and stop, and Fabric client commands) into Rust.
- **Finished ports list:** checking a mod someone already ported points you to the finished one.
- **NeoForge mods:** read, mapped and converted like Fabric ones: `@SubscribeEvent` and `addListener` listeners, HUD layers, chat, ticks, and the event's getters.
- **Library from real mods:** a survey runs the checker on the 100 most downloaded Fabric and NeoForge client mods for 26.x and lists what Hopper doesn't know yet ([survey/README.md](https://github.com/hopper-rust/hopper/blob/main/survey/README.md)). Entries written from it, and about 660 generated from the SDKs by `scripts/generate_library.py`, took those mods from 0 *easy* and 5 *partial* to 4 *easy* and 13 *partial*, with *needs a person* down from 69 to 57 (26 can't be ported because of their license). As for converter rules: measured on the source of 72 of those mods, the event listeners the converter reads hold only about 100 statements in all, since mods keep their code in their own classes and in mixins. So the converter isn't where the next gains are.
- **The big survey:** the checker ran on all 16,368 Fabric and NeoForge mods for 26.x that run on the client, on Hopper's server ([survey/all/README.md](https://github.com/hopper-rust/hopper/blob/main/survey/all/README.md)). The ninth run (2026-12-16), with the library as of PR #141 and Horizon's 7ec3f5b nightly: 2,459 *easy*, 4,484 *partial*, 3,463 *needs a person* and 5,934 stopped by their license. *Needs a person* went up because names the library didn't know before, like the GPU device and the mouse cursor's shape, are now known to have no Horizon API, and one of those is enough for that verdict. The eighth run (2026-12-14), with the library as of PR #133, had 2,038 *easy*, 5,157 *partial* and 3,189 *needs a person*. The seventh run (2026-12-11), with the library as of PR #122, had 1,948 *easy*, 5,014 *partial* and 3,368 *needs a person*. The sixth run (2026-12-09), with the library as of PR #99, had 1,625 *easy*, 5,101 *partial* and 3,555 *needs a person*. The fifth run (2026-12-09), with the library as of PR #87, had 1,495 *easy*, 5,085 *partial* and 3,692 *needs a person*. The fourth run (2026-12-08) had 1,389 *easy*, 4,974 *partial* and 3,901 *needs a person*. The third run (2026-12-07) had 1,273 *easy*, 5,149 *partial* and 3,843 *needs a person*. The second run (2026-12-03) had 1,151 *easy*, 5,161 *partial* and 3,856 *needs a person*. The first run (2026-12-02) had 453 *easy*, 2,739 *partial* and 6,975 *needs a person*. It ranks the names Hopper doesn't know by how many mods use them.
- **Checks and starter projects in the browser:** on usehopper.dev the visitor's browser asks Modrinth and reads the jar itself, with the same code as the command line (built to WebAssembly from `web/`), so a check costs Hopper's server nothing. Starter projects are made in the browser too, without the converter: it reads the mod's source code, which `hopper port` on the command line still does.
- **Sunrise as a second target:** [Sunrise](https://playsunrise.net), a fork of Horizon, gets starter projects too (`hopper port --target sunrise`, or pick Sunrise next to *Download starter project*). They do it the Sunrise way where it differs (key presses, client commands, clipping, config files, HUD layers, toasts), and every library note was checked against Sunrise's SDK.

## Next

### 1. Mixin targets

Most client mods change the game with mixins: 60 of the 72 open-source mods in the survey use them, 1,641 mixin classes in all. A mixin target the library maps to a hook tells the porter where that code goes on Horizon and Sunrise. The survey lists the unknown mixin targets that come up most often; the big survey's first batches cover the top ones (`MinecraftServer.loadLevel`, container screen clicks and keys, anvils, bone meal, experience orbs, typed commands), and a second batch adds 23 more (the HUD's food row and item name, the Tab list, player saving and leaving, mob spawns, menu clicks, view bobbing, glowing, the burning overlay and others).

- [x] library entries for the most common mixin targets, checked against Horizon's and Sunrise's SDKs,
- [x] the survey's before and after for them: on all 15,921 mods of the new survey, the second batch moves 24 out of *needs a person* (20 to partial, 4 to easy) and 15 more from partial to easy,
- [x] mixins into other mods' classes (patches for when that mod is installed too) are listed apart and no longer count against the verdict, just as references to other mods' code didn't.
- [x] the big survey run again with the new library, its results on the survey page,
- [ ] the next batch picked from what still blocks the most mods.

## All the time

- **Grow the library.** Every *needs a person* report lists names Hopper doesn't know yet: each one is a small library entry anyone can add.
- **Finished ports.** Add mods you ported and tested in game, so the next person finds them.
- **Missing Horizon APIs.** Some things mods do have no Horizon API yet (showing a toast, a detached camera, your own arm under a held item). We ask Horizon for them and update the library when they land.

## Maybe later

- Quilt mods, which are close to Fabric ones.

## Not planned

- **Forge mods.** Most Forge modders moved to NeoForge, Forge's fork, and almost every Forge mod on 26.x also has a NeoForge or Fabric version, which Hopper checks instead.
- **Forge and NeoForge before Minecraft 26.1** (1.20.1, 1.21.1...). Their jars use scrambled names that Hopper can't read without extra mapping files, and they're for older versions than Horizon plays.
- **Closed licenses.** Hopper stops at the license for mods that are all rights reserved, have a custom or no license, or are obfuscated. That won't change. The one exception: for a custom or unknown license, you can read it yourself and ask for a *private port*, for your own use only. It copies nothing from the mod, and must never be published.
- **AI.** Hopper stays rule-based: a dictionary written by people or generated from the SDKs, and a rulebook.
