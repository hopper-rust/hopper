# Library survey

Hopper's checker run on the 17160 most downloaded Fabric and NeoForge mods that run on the client for Minecraft 26.x on Modrinth, on 2026-12-28, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| can't port (license) | 6267 |
| easy | 5164 |
| partial | 3903 |
| hard | 1505 |
| fully portable with Hopper | 164 |
| error | 157 |

## Before and after (since 2026-12-26)

| Verdict | Before | After |
| --- | --- | --- |
| fully portable with Hopper | 0 | 164 |
| easy | 4524 | 5164 |
| partial | 4549 | 3903 |
| hard | 1699 | 1505 |
| can't port (license) | 6210 | 6267 |
| error | 25 | 157 |

Mods whose verdict changed:

- [FerriteCore](https://modrinth.com/mod/ferrite-core): hard → partial
- [Architectury API](https://modrinth.com/mod/architectury-api): partial → hard
- [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features): partial → hard
- [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options): hard → partial
- [Just Enough Items (JEI)](https://modrinth.com/mod/jei): partial → hard
- [Continuity](https://modrinth.com/mod/continuity): partial → easy
- [Text Placeholder API](https://modrinth.com/mod/placeholder-api): partial → hard
- [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port): partial → hard
- [Puzzles Lib](https://modrinth.com/mod/puzzles-lib): partial → hard
- [Konkrete](https://modrinth.com/mod/konkrete): hard → partial
- [No Chat Reports](https://modrinth.com/mod/no-chat-reports): partial → hard
- [BadOptimizations](https://modrinth.com/mod/badoptimizations): partial → easy
- [Bookshelf](https://modrinth.com/mod/bookshelf-lib): partial → easy
- [Clumps](https://modrinth.com/mod/clumps): partial → hard
- [YUNG's API](https://modrinth.com/mod/yungs-api): partial → hard
- [libIPN](https://modrinth.com/mod/libipn): partial → easy
- [Cherished Worlds](https://modrinth.com/mod/cherished-worlds): hard → partial
- [Carry On](https://modrinth.com/mod/carry-on): easy → hard
- [Falling Leaves](https://modrinth.com/mod/fallingleaves): partial → easy
- [Sinytra Connector](https://modrinth.com/mod/connector): hard → partial
- [e4mc](https://modrinth.com/mod/e4mc): hard → error
- [Roughly Enough Items (REI)](https://modrinth.com/mod/rei): partial → easy
- [Athena](https://modrinth.com/mod/athena-ctm): partial → easy
- [spark](https://modrinth.com/mod/spark): partial → hard
- [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims): partial → hard
- [Kiwi 🥝](https://modrinth.com/mod/kiwi): partial → hard
- [Bobby](https://modrinth.com/mod/bobby): partial → hard
- [Chunky](https://modrinth.com/mod/chunky): partial → hard
- [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights): partial → hard
- [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals): hard → partial
- [Fabrishot](https://modrinth.com/mod/fabrishot): hard → partial
- [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements): partial → easy
- [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod): hard → partial
- [Tectonic](https://modrinth.com/mod/tectonic): partial → hard
- [Skyboxify](https://modrinth.com/mod/skyboxify): hard → easy
- [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api): hard → partial
- [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft): partial → hard
- [TxniLib](https://modrinth.com/mod/txnilib): partial → easy
- [Prickle](https://modrinth.com/mod/prickle): partial → easy
- [CraftPresence](https://modrinth.com/mod/craftpresence): partial → hard
- [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone): partial → hard
- [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded): partial → hard
- [Better Block Entities](https://modrinth.com/mod/better-block-entities): hard → partial
- [BCLib](https://modrinth.com/mod/bclib): partial → hard
- [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides): partial → hard
- [Respackopts](https://modrinth.com/mod/respackopts): partial → hard
- [AzureLib](https://modrinth.com/mod/azurelib): hard → partial
- [XaeroPlus](https://modrinth.com/mod/xaeroplus): hard → partial
- [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs): hard → partial
- [Carpet](https://modrinth.com/mod/carpet): partial → hard
- [Paxi](https://modrinth.com/mod/paxi): partial → hard
- [UniLib](https://modrinth.com/mod/unilib): partial → easy
- [Nuit Interop](https://modrinth.com/mod/nuit-interop): hard → partial
- [Iron Furnaces](https://modrinth.com/mod/iron-furnaces): partial → easy
- [Regions Unexplored](https://modrinth.com/mod/regions-unexplored): partial → hard
- [Ambient Environment](https://modrinth.com/mod/ambient-environment): hard → easy
- [bad packets](https://modrinth.com/mod/badpackets): hard → partial
- [VillagersPlus](https://modrinth.com/mod/villagersplus): partial → hard
- [Smooth Swapping](https://modrinth.com/mod/smooth-swapping): partial → easy
- [Noxesium](https://modrinth.com/mod/noxesium): partial → hard
- [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough): partial → easy
- [GPUBooster](https://modrinth.com/mod/gputape): partial → hard
- [Status Effect Bars](https://modrinth.com/mod/status-effect-bars): easy → partial
- [Illager Invasion](https://modrinth.com/mod/illager-invasion): partial → hard
- [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info): hard → partial
- [Kambrik](https://modrinth.com/mod/kambrik): hard → error
- [Drip Sounds](https://modrinth.com/mod/dripsounds): easy → partial
- [Better Selection](https://modrinth.com/mod/better-selection): easy → partial
- [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp): partial → hard
- [AdventureZ](https://modrinth.com/mod/adventurez): partial → hard
- [SmartBrainLib](https://modrinth.com/mod/smartbrainlib): partial → easy
- [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated): hard → partial
- [End Remastered](https://modrinth.com/mod/endrem): easy → hard
- [Held Item Info](https://modrinth.com/mod/held-item-info): partial → easy
- [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge): partial → easy
- [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged): hard → partial
- [Music Notification](https://modrinth.com/mod/music-notification): partial → easy
- [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher): partial → hard
- [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn): partial → easy
- [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric): partial → hard
- [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt): partial → easy
- [Mindful Darkness](https://modrinth.com/mod/mindful-darkness): hard → partial
- [Silk](https://modrinth.com/mod/silk): partial → easy
- [Wraith Waystones](https://modrinth.com/mod/fwaystones): partial → hard
- [Elytra Trims](https://modrinth.com/mod/elytra-trims): partial → easy
- [Chat Tools](https://modrinth.com/mod/chat-tools): partial → hard
- [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader): hard → easy
- [Structure Pool API](https://modrinth.com/mod/structure-pool-api): partial → hard
- [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks): partial → hard
- [Nicer Skies](https://modrinth.com/mod/nicer-skies): hard → easy
- [ToadLib](https://modrinth.com/mod/toadlib): partial → hard
- [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes): partial → hard
- [Storage Drawers](https://modrinth.com/mod/storagedrawers): partial → easy
- [Fast Item Frames](https://modrinth.com/mod/fast-item-frames): partial → hard
- [CraterLib](https://modrinth.com/mod/craterlib): partial → hard
- [Joy of Painting](https://modrinth.com/mod/joy-of-painting): hard → partial
- [TalkBubbles](https://modrinth.com/mod/talkbubbles): partial → easy
- [Lighty](https://modrinth.com/mod/lighty): partial → easy
- [World Play Time](https://modrinth.com/mod/world-play-time): partial → easy
- [Player Animation Library](https://modrinth.com/mod/player-animation-library): hard → partial
- [Building Wands](https://modrinth.com/mod/building-wands): hard → easy
- [Inventory Management](https://modrinth.com/mod/inventory-management): partial → easy
- [Tiny Skeletons](https://modrinth.com/mod/tiny-skeletons): partial → hard
- [Delete Worlds To Trash](https://modrinth.com/mod/delete-worlds-to-trash): hard → easy
- [Concurrent Chunk Management Engine (NeoForge)](https://modrinth.com/mod/c2me-neoforge): hard → partial
- [Async Logger](https://modrinth.com/mod/asynclogger): hard → easy
- [Packed Packs](https://modrinth.com/mod/packed-packs): partial → hard
- [Command Keys](https://modrinth.com/mod/commandkeys): partial → hard
- [Health Indicators](https://modrinth.com/mod/health-indicators): partial → easy
- [Better Animations Collection](https://modrinth.com/mod/better-animations-collection): hard → partial
- [Better End Sky](https://modrinth.com/mod/better-end-sky): hard → easy
- [Ender Dragon Fight Remastered](https://modrinth.com/mod/edf-remastered): hard → fully portable with Hopper
- [Stfu](https://modrinth.com/mod/shuttfup): partial → hard
- [Dark Paintings](https://modrinth.com/mod/dark-paintings): hard → fully portable with Hopper
- [XP Storage](https://modrinth.com/mod/xp-storage): partial → easy
- [Paragliders](https://modrinth.com/mod/paragliders): hard → easy
- [Combat Hitboxes](https://modrinth.com/mod/combat-hitboxes): partial → easy
- [XP Tome](https://modrinth.com/mod/xp-tome): easy → partial
- [Iron Chests](https://modrinth.com/mod/iron-chests): partial → easy
- [More Armor Trims](https://modrinth.com/mod/more-armor-trims): partial → easy
- [Immersive Optimization](https://modrinth.com/mod/immersive-optimization): partial → easy
- [Raised](https://modrinth.com/mod/raised): partial → easy
- [MonoLib](https://modrinth.com/mod/monolib): partial → easy
- [Elytra Physics](https://modrinth.com/mod/elytra-physics): partial → easy
- [Modular Golems](https://modrinth.com/mod/modular-golems): partial → hard
- [PneumonoCore](https://modrinth.com/mod/pneumono_core): partial → easy
- [BactroMod](https://modrinth.com/mod/bactromod): partial → easy
- [Immersive Hotbar](https://modrinth.com/mod/immersive-hotbar): easy → partial
- [Spyglass Astronomy](https://modrinth.com/mod/spyglass-astronomy): hard → partial
- [Bow Infinity Fix](https://modrinth.com/mod/bow-infinity-fix): partial → hard
- [Mythic Upgrades](https://modrinth.com/mod/mythic-upgrades): partial → easy
- [Day Counter (Original)](https://modrinth.com/mod/daycounter): hard → fully portable with Hopper
- [Effect Timer Plus](https://modrinth.com/mod/effecttimerplus): easy → partial
- [XPlus Autofish (Fabric / Forge / NeoForge)](https://modrinth.com/mod/x-plus-autofish): partial → easy
- [Variant Crafting Tables](https://modrinth.com/mod/variant-crafting-tables): partial → easy
- [ZConfig](https://modrinth.com/mod/zconfig): hard → easy
- [Placebo](https://modrinth.com/mod/placebo): partial → easy
- [Sound Controller](https://modrinth.com/mod/sound-controller): partial → easy
- [Bagus Lib](https://modrinth.com/mod/bagus-lib): partial → hard
- [Data Anchor](https://modrinth.com/mod/data-anchor): partial → hard
- [Enderite Mod](https://modrinth.com/mod/enderite-mod): partial → easy
- [NBT Autocomplete](https://modrinth.com/mod/nbt-autocomplete): partial → hard
- [Camerapture](https://modrinth.com/mod/camerapture): hard → partial
- [Player Locator Plus](https://modrinth.com/mod/player-locator-plus): partial → hard
- [ARRP](https://modrinth.com/mod/arrp): partial → easy
- [Horseman](https://modrinth.com/mod/horseman): partial → hard
- [World Weaver](https://modrinth.com/mod/worldweaver): partial → hard
- [Improved Pillager Outpost](https://modrinth.com/mod/improved-pillager-outpost): hard → fully portable with Hopper
- [Renice Shot](https://modrinth.com/mod/renice-shot): hard → partial
- [Pickup Notifications](https://modrinth.com/mod/pickup-notifications): partial → easy
- [Observable](https://modrinth.com/mod/observable): hard → easy
- [Variants-CIT](https://modrinth.com/mod/variants-cit): partial → easy
- [Axolotl Buckets](https://modrinth.com/mod/axolotl-buckets): easy → partial
- [Food Effect Tooltips [Fabric / NeoForge]](https://modrinth.com/mod/foodeffecttooltips): partial → easy
- [Explosive Enhancement: Reforged](https://modrinth.com/mod/explosive-enhancement-forge): partial → easy
- [LightSpeedRe](https://modrinth.com/mod/lightspeedre): hard → partial
- [Unsafe World Random Access Detector](https://modrinth.com/mod/uwrad): hard → error
- [Fish of Thieves](https://modrinth.com/mod/fish-of-thieves): partial → hard
- [Additional Additions: Vanilla+ QoL, Sniffers, Music, Food](https://modrinth.com/mod/addadd): hard → partial
- [Fancy Block Particles - Renewed](https://modrinth.com/mod/fbp-renewed): hard → partial
- [Raided](https://modrinth.com/mod/raided): partial → easy
- [AutoModpack](https://modrinth.com/mod/automodpack): hard → partial
- [Smoke Suppression](https://modrinth.com/mod/smoke-suppression): partial → easy
- [FrozenLib](https://modrinth.com/mod/frozenlib): partial → hard
- [RecipeRemover](https://modrinth.com/mod/reciperemover): partial → easy
- [Elytra Drag](https://modrinth.com/mod/elytra-drag): partial → easy
- [Quad](https://modrinth.com/mod/quad): partial → easy
- [Modern Warp Menu](https://modrinth.com/mod/modern-warp-menu): hard → partial
- [Custom FOV](https://modrinth.com/mod/custom-fov-illusive): partial → easy
- [Tiers](https://modrinth.com/mod/tiers): hard → partial
- [Windy](https://modrinth.com/mod/windy): easy → partial
- [Adaptive Tooltips](https://modrinth.com/mod/adaptive-tooltips): partial → easy
- [Integrated API](https://modrinth.com/mod/integrated-api): partial → hard
- [Constant Music](https://modrinth.com/mod/constant-music): partial → easy
- [RevampedWolf](https://modrinth.com/mod/revampedwolf): partial → easy
- [Better Smithing Table](https://modrinth.com/mod/bettersmithingtable): hard → partial
- [Customizable Elytra](https://modrinth.com/mod/customizable-elytra): partial → easy
- [UI Lib](https://modrinth.com/mod/ui-lib): partial → easy
- [Ears](https://modrinth.com/mod/ears): partial → easy
- [Iris/Oculus Shader Folder](https://modrinth.com/mod/iris-shader-folder): hard → error
- [FleshZ](https://modrinth.com/mod/fleshz): partial → easy
- [More Chests Variants (MCV)](https://modrinth.com/mod/more-chest-variants-lieonlion): partial → easy
- [Skyblock Builder](https://modrinth.com/mod/skyblock-builder): partial → hard
- [Map Distance Fix](https://modrinth.com/mod/map-distance-fix): easy → partial
- [TLib](https://modrinth.com/mod/tlib): partial → easy
- [Gravestones](https://modrinth.com/mod/pneumono_gravestones): partial → hard
- [Vectorientation](https://modrinth.com/mod/vectorientation): partial → easy
- [Fast Server Pings](https://modrinth.com/mod/fastserverpings): partial → easy
- [Oritech](https://modrinth.com/mod/oritech): hard → partial
- [DamageTint (HitColor)](https://modrinth.com/mod/damagetint): hard → partial
- [Achievements Optimizer](https://modrinth.com/mod/achievements-optimizer): partial → easy
- [Backpacks!](https://modrinth.com/mod/vanilla-backpacks): hard → partial
- [Silent Lib](https://modrinth.com/mod/silent-lib): partial → easy
- [Enchantment Glint Outline](https://modrinth.com/mod/enchantment-glint-outline): partial → easy
- [Cold Sweat](https://modrinth.com/mod/cold-sweat): hard → easy
- [SkyBlock Enhancements](https://modrinth.com/mod/skyblock-enhancements): partial → hard
- [FindMe](https://modrinth.com/mod/findme): partial → easy
- [Break Free](https://modrinth.com/mod/breakfree): easy → hard
- [Cryonic Config](https://modrinth.com/mod/cryonicconfig): easy → partial
- [Sodium Core Shader Support](https://modrinth.com/mod/sodium-core-shader-support): partial → hard
- [Better Foliage Renewed](https://modrinth.com/mod/better-foliage-renewed): partial → easy
- [Better Hitreg](https://modrinth.com/mod/betterhitreg): partial → easy
- [Faster Iris Shadow Mapper [FISM]](https://modrinth.com/mod/fism): hard → partial
- [Advancements Search](https://modrinth.com/mod/advancements-search): hard → partial
- [Chat Impressive Animation](https://modrinth.com/mod/chat-impressive-animation): easy → partial
- [Mekanism Additions](https://modrinth.com/mod/mekanism-additions): partial → hard
- [Advancements Reloaded (AdvancementInfo)](https://modrinth.com/mod/advancements-reloaded): partial → easy
- [Glodium](https://modrinth.com/mod/glodium): partial → easy
- [Fast Trading](https://modrinth.com/mod/fast-trading): partial → easy
- [Occultism](https://modrinth.com/mod/occultism): partial → hard
- [Distant Friends](https://modrinth.com/mod/distant-friends): partial → easy
- [Dawn of Time](https://modrinth.com/mod/dawn-of-time): partial → easy
- [EntityJS](https://modrinth.com/mod/entityjs): partial → hard
- [View Model](https://modrinth.com/mod/no-ones-view-model): partial → easy
- [Locator Heads](https://modrinth.com/mod/locator-heads): partial → easy
- [Eternal Nether](https://modrinth.com/mod/eternal-nether): partial → hard
- [RPG-HUD](https://modrinth.com/mod/rpg-hud): partial → easy
- [Stella | Hypixel Skyblock](https://modrinth.com/mod/stella): hard → partial
- [Symbol Chat](https://modrinth.com/mod/symbol-chat): partial → hard
- [Status Effect Bars Reforged](https://modrinth.com/mod/status-effect-bars-reforged): easy → partial
- [MinecraftCapes](https://modrinth.com/mod/minecraftcapes): partial → easy
- [Ice Boat Nerf](https://modrinth.com/mod/ice-boat-nerf): hard → easy
- [WorldEdit CUI](https://modrinth.com/mod/worldedit-cui): hard → partial
- [No Night Vision Flickering](https://modrinth.com/mod/no-night-vision-flickering): easy → partial
- [Kaffee's Dual Ride](https://modrinth.com/mod/kaffees_dual_ride): partial → easy
- [Autototem](https://modrinth.com/mod/autototem): partial → easy
- [Chat Notify](https://modrinth.com/mod/chatnotify): partial → easy
- [McJtyLib](https://modrinth.com/mod/mcjtylib): hard → partial
- [Neo Bee Fix](https://modrinth.com/mod/neo-bee-fix): hard → partial
- [Borderless Mining Updated](https://modrinth.com/mod/borderless-mining-updated): partial → hard
- [Zipline](https://modrinth.com/mod/zipline): partial → hard
- [Cyclops Core](https://modrinth.com/mod/cyclops-core): partial → hard
- [Simply No Shading](https://modrinth.com/mod/simply-no-shading): partial → easy
- [Countered's Smooth F5](https://modrinth.com/mod/countereds-smooth-f5): partial → easy
- [Better Smoke](https://modrinth.com/mod/better-smoke): partial → easy
- [Construction Sticks](https://modrinth.com/mod/construction-sticks): partial → easy
- [Carpet Org Addition](https://modrinth.com/mod/carpet-org-addition): partial → hard
- [Too Many Paintings!](https://modrinth.com/mod/too-many-paintings): hard → fully portable with Hopper
- [Rustic Pancakes](https://modrinth.com/mod/rustic-pancakes): partial → easy
- [Motion Capture](https://modrinth.com/mod/motion-capture): partial → easy
- [Respawning Animals](https://modrinth.com/mod/respawning-animals): partial → hard
- [Lunar](https://modrinth.com/mod/lunar): hard → easy
- [woodwalkers](https://modrinth.com/mod/woodwalkers): partial → hard
- [Advanced Core Info (ACI)](https://modrinth.com/mod/advanced-core-info): partial → easy
- [Attack Through Grass](https://modrinth.com/mod/attack-through-grass): easy → partial
- [Snuffles (Fabric)](https://modrinth.com/mod/snuffles-fabric): partial → easy
- [Chest Tracker (Unofficial port)](https://modrinth.com/mod/chest-tracker-port): hard → partial
- [JeremySeq's Damage Indicator](https://modrinth.com/mod/jeremyseqs-damage-indicator): easy → partial
- [Real Camera](https://modrinth.com/mod/real-camera): partial → easy
- [CursorCentered Fix](https://modrinth.com/mod/cursorcentered-fix): hard → error
- [Genshin Instruments](https://modrinth.com/mod/genshin-instruments): partial → easy
- [Map Tooltip](https://modrinth.com/mod/map-tooltip): partial → easy
- [Better Hypixel Chat](https://modrinth.com/mod/better-hypixel-chat): partial → hard
- [TNT Countdown (TNT Timer)](https://modrinth.com/mod/tntcountdown): hard → partial
- [Scoreboard Tweaks](https://modrinth.com/mod/scoreboardtweaks): partial → easy
- [Iron Chests](https://modrinth.com/mod/ironchest): easy → partial
- [Arrow In The Knee](https://modrinth.com/mod/aitk): partial → easy
- [Too Cheap!](https://modrinth.com/mod/too-cheap): partial → easy
- [Fabric Tailor](https://modrinth.com/mod/fabrictailor): partial → hard
- [X to Xray](https://modrinth.com/mod/x-to-xray): partial → easy
- [Simple Block Overlay](https://modrinth.com/mod/simple-block-overlay): hard → partial
- [Reimagined Intro v4](https://modrinth.com/mod/reimagined-intro): hard → easy
- [Item Alchemy](https://modrinth.com/mod/item-alchemy): hard → error
- [Armored Elytra](https://modrinth.com/mod/elytra-armor): partial → easy
- [Default World Type](https://modrinth.com/mod/defaultworldtype): partial → hard
- [Iris & Oculus Search](https://modrinth.com/mod/irissearch): hard → error
- [Slyde](https://modrinth.com/mod/slyde): hard → partial
- [Tesseract API](https://modrinth.com/mod/tesseract-api): hard → partial
- [No Nametag Render](https://modrinth.com/mod/nonametagrender): easy → partial
- [Medieval Paintings](https://modrinth.com/mod/medieval-paintings): hard → fully portable with Hopper
- [Carpet AMS Addition](https://modrinth.com/mod/carpet-ams-addition): partial → hard
- [Villager In A Bucket](https://modrinth.com/mod/villager-in-a-bucket): partial → easy
- [ExploitPreventer](https://modrinth.com/mod/exploitpreventer): partial → hard
- [Hold That Chunk V2](https://modrinth.com/mod/hold-that-chunk-v2): partial → easy
- [Revelationary](https://modrinth.com/mod/revelationary): partial → easy
- [FlickerFix](https://modrinth.com/mod/flickerfix): easy → partial
- [Ravenclaw's Ping Equalizer](https://modrinth.com/mod/ravenclaws-ping-equalizer): partial → easy
- [VTDownloader](https://modrinth.com/mod/vtdownloader): partial → hard
- [Not Enough Vulkan](https://modrinth.com/mod/not-enough-vulkan): partial → hard
- [Always Eat](https://modrinth.com/mod/always-eat): easy → partial
- [Simple Uncrafting Table](https://modrinth.com/mod/simple-uncrafting-table): hard → error
- [World Play Time Reborn](https://modrinth.com/mod/world-play-time-reborn): partial → easy
- [Server Pack Unlocker](https://modrinth.com/mod/server-pack-unlocker): hard → partial
- [Remember My Txt](https://modrinth.com/mod/remember-my-txt): partial → hard
- [Secure Skins](https://modrinth.com/mod/secureskins): hard → easy
- [Alex's Mobs Continued](https://modrinth.com/mod/alexs-mobs-continued): partial → hard
- [Borderless Windowed Vulkan](https://modrinth.com/mod/borderless-windowed-vulkan): partial → easy
- [Weapons Expanded](https://modrinth.com/mod/weaponsexpanded): partial → easy
- [No Enderman Grief](https://modrinth.com/mod/no-enderman-grief): hard → fully portable with Hopper
- [Map Link  (formerly Remote Player Waypoints for Xaero's Map)](https://modrinth.com/mod/maplink): hard → partial
- [ImproperUI](https://modrinth.com/mod/improperui): hard → easy
- [Simple Nick Hider](https://modrinth.com/mod/simple-nick-hider): partial → easy
- [Potion Bundles](https://modrinth.com/mod/potion-bundles): partial → easy
- [Better Tab Info](https://modrinth.com/mod/bettertabinfo): partial → hard
- [Stackable](https://modrinth.com/mod/stackable127): easy → hard
- [Chunky Border](https://modrinth.com/mod/chunkyborder): hard → partial
- [Super Factory Manager](https://modrinth.com/mod/super-factory-manager): hard → partial
- [CIT Resewn Continuation](https://modrinth.com/mod/cit-resewn-continuation): partial → easy
- [Dark Mode Everywhere](https://modrinth.com/mod/dark-mode-everywhere): easy → partial
- [Confirm Reset Keys](https://modrinth.com/mod/confirmresetkeys): easy → partial
- [Toggle Sprint Display](https://modrinth.com/mod/toggle-sprint-display): easy → partial
- [Chunksmith](https://modrinth.com/mod/chunksmith): partial → hard
- [Craftable Horse Armour & Saddle [CHA&S]](https://modrinth.com/mod/cha-s): hard → fully portable with Hopper
- [Auto Reconnect Reforged](https://modrinth.com/mod/autoreconnectrf): partial → hard
- [Map In Slot](https://modrinth.com/mod/map-in-slot): partial → easy
- [BCLib: New Dawn](https://modrinth.com/mod/bclib-neoforge): partial → hard
- [Hypixel AutoTip](https://modrinth.com/mod/hypixelautotip): easy → hard
- [Enchantments-Plus](https://modrinth.com/mod/enchantments-plus): partial → easy
- [Better Babies](https://modrinth.com/mod/better-babies): hard → fully portable with Hopper
- [Improved Signs](https://modrinth.com/mod/improved-signs): partial → easy
- [Underground Villages](https://modrinth.com/mod/underground-villages): partial → easy
- [Create Optical](https://modrinth.com/mod/create-optical): partial → hard
- [Horse Statistics](https://modrinth.com/mod/horse-statistics): partial → easy
- [SaveMod](https://modrinth.com/mod/savemod): partial → easy
- [Bloxy's Structures](https://modrinth.com/mod/bloxys-structures): partial → easy
- [Boss Checklist](https://modrinth.com/mod/boss-checklist): easy → partial
- [Aggro Indicator](https://modrinth.com/mod/aggroindicator): partial → easy
- [Ender Zoology](https://modrinth.com/mod/ender-zoology): partial → hard
- [ScreenshotToClipboard](https://modrinth.com/mod/screenshottoclipboard): easy → partial
- [S-Lib](https://modrinth.com/mod/s-lib): partial → hard
- [Scannable](https://modrinth.com/mod/scannable): hard → partial
- [Now Playing](https://modrinth.com/mod/now-playing): partial → easy
- [Held Item Tweaks (Custom Viewmodel)](https://modrinth.com/mod/held-item-tweaks): hard → partial
- [Sprint Indicator](https://modrinth.com/mod/sprint-indicator): partial → easy
- [Some More Blocks](https://modrinth.com/mod/some-more-blocks): partial → easy
- [McMouser](https://modrinth.com/mod/mcmouser): easy → partial
- [Not So Essential](https://modrinth.com/mod/notsoessential): hard → error
- [Telepistons](https://modrinth.com/mod/telepistons): partial → easy
- [AlinLib](https://modrinth.com/mod/alinlib): partial → hard
- [SpeedRunIGT](https://modrinth.com/mod/speedrunigt): partial → hard
- [Yet Another World Protector](https://modrinth.com/mod/yawp): partial → hard
- [Tropicraft](https://modrinth.com/mod/tropicraft): partial → hard
- [Not interested!](https://modrinth.com/mod/not-interested): partial → easy
- [Vestiges of the Present](https://modrinth.com/mod/vestiges-of-the-present): partial → hard
- [Clearviews](https://modrinth.com/mod/clearviews): partial → easy
- [Here 'n' There](https://modrinth.com/mod/herenthere): easy → partial
- [Shield Lib](https://modrinth.com/mod/shieldlib): partial → easy
- [Entity Pin Cushions](https://modrinth.com/mod/entity-pin-cushions): partial → easy
- [Cobblemon Effectiveness](https://modrinth.com/mod/cobblemon-effectiveness): hard → error
- [Better Advanced Tooltips](https://modrinth.com/mod/better-advanced-tooltips): easy → partial
- [Terrastorage](https://modrinth.com/mod/terrastorage): partial → easy
- [StepItUp](https://modrinth.com/mod/stepitup): easy → partial
- [HitColor](https://modrinth.com/mod/hitcolor): easy → partial
- [BetterNether: New Dawn](https://modrinth.com/mod/betternether-neoforge): partial → hard
- [Hybrid API [HAPI]](https://modrinth.com/mod/hybrid-api): partial → hard
- [Flowing Fluids](https://modrinth.com/mod/flowing-fluids): partial → hard
- [Talk Balloons](https://modrinth.com/mod/talk-balloons): hard → partial
- [Accessible Step](https://modrinth.com/mod/accessible-step): partial → easy
- [Simple Shulker Preview](https://modrinth.com/mod/simple-shulker-preview): partial → easy
- [Hands-On Delight](https://modrinth.com/mod/handson-delight): partial → hard
- [Potion Cauldron](https://modrinth.com/mod/potion-cauldron): easy → hard
- [Blocky Bubbles](https://modrinth.com/mod/blocky-bubbles): partial → hard
- [StutterFix - Refurbished!](https://modrinth.com/mod/stutterfix-refurbished): partial → easy
- [Balkon's WeaponMod: Legacy](https://modrinth.com/mod/balkons-weaponmod-legacy): partial → easy
- [Nicer Portals](https://modrinth.com/mod/nicer-portals): partial → easy
- [Stormie's Spiders](https://modrinth.com/mod/stormies-spiders): partial → easy
- [Big Sign Writer](https://modrinth.com/mod/bigsignwriter): partial → hard
- [MCMod Splashes PlusPlus](https://modrinth.com/mod/mcmod-splashes-plusplus): partial → easy
- [Technopig](https://modrinth.com/mod/technomodel): partial → easy
- [Nirvana Library](https://modrinth.com/mod/nirvana-library): hard → partial
- [Vehicle Upgrade](https://modrinth.com/mod/vehicle-upgrade): partial → hard
- [5555ff-lib](https://modrinth.com/mod/lib-5555ff): hard → fully portable with Hopper
- [ChickensShed](https://modrinth.com/mod/chickensshed): easy → partial
- [Mishang Urban Construction](https://modrinth.com/mod/mishang-urban-construction): partial → easy
- [OtterLib](https://modrinth.com/mod/otterlib): easy → partial
- [SlashBlade: Refabricated](https://modrinth.com/mod/slashblade-refabricated): partial → hard
- [toNekoMod](https://modrinth.com/mod/tonekomod): partial → hard
- [FuelInfo](https://modrinth.com/mod/fuel-info): partial → easy
- [BandwidthOptimizer](https://modrinth.com/mod/bandwidthoptimizer): partial → hard
- [Squid No Glitch](https://modrinth.com/mod/squid-no-glitch): hard → easy
- [CB Multipart](https://modrinth.com/mod/cb-multipart): partial → hard
- [Faster Shadow Mapper [FSM]](https://modrinth.com/mod/faster-shadow-mapper): hard → partial
- [Villager API](https://modrinth.com/mod/villagerapi): partial → easy
- [Fancy Entity Renderer](https://modrinth.com/mod/fancy-entity-renderer): hard → partial
- [Gunpowder Recipe Mod](https://modrinth.com/mod/gunpowder-recipe-mod): hard → fully portable with Hopper
- [ArdaMaps](https://modrinth.com/mod/ardamaps): hard → partial
- [BucketLib](https://modrinth.com/mod/bucketlib): partial → easy
- [This Rocks! (Forge)](https://modrinth.com/mod/this-rocks-forge): partial → easy
- [squaremap](https://modrinth.com/mod/squaremap): partial → hard
- [Kirin](https://modrinth.com/mod/kirin): partial → easy
- [Signed Paintings](https://modrinth.com/mod/signed-paintings): partial → easy
- [Toggle Toggle Sprint](https://modrinth.com/mod/toggle-toggle-sprint): easy → partial
- [Tab Tweaks](https://modrinth.com/mod/tabtweaks): easy → partial
- [Modify Camera Collision](https://modrinth.com/mod/modify-camera-collision): easy → partial
- [HitBox+](https://modrinth.com/mod/hitboxplus): easy → partial
- [Face of Horror](https://modrinth.com/mod/face-of-horror): partial → hard
- [Animal Pens](https://modrinth.com/mod/animalpens): partial → easy
- [Stronger Skill Tree](https://modrinth.com/mod/stronger-skill-tree-for-pufferfishs-skills): hard → partial
- [Wunderreich](https://modrinth.com/mod/wunderreich): partial → hard
- [My Resource Pack, My Choice](https://modrinth.com/mod/my-resource-pack): partial → hard
- [Enchantment Disabler](https://modrinth.com/mod/enchantment-disabler): hard → partial
- [Modern Networking](https://modrinth.com/mod/modernnetworking): partial → easy
- [Sprint After Death](https://modrinth.com/mod/sprint-after-death): easy → partial
- [elytra Bug Fix](https://modrinth.com/mod/elytrabugfix): easy → partial
- [Modern Dynamics](https://modrinth.com/mod/modern-dynamics): partial → easy
- [Better Boat Movement](https://modrinth.com/mod/better-boat-movement): partial → hard
- [One Click Join](https://modrinth.com/mod/one-click-join): partial → easy
- [ServerAddressSpaceFix](https://modrinth.com/mod/serveraddressspacefix): partial → easy
- [Mod Sets](https://modrinth.com/mod/mod-sets): hard → partial
- [Audio Engine Tweaks](https://modrinth.com/mod/audio-engine-tweaks): partial → easy
- [Inventory Control Tweaks](https://modrinth.com/mod/inventory-control-tweaks): partial → easy
- [Fps Booster Command](https://modrinth.com/mod/fps-booster-command): hard → error
- [Console Advancement Sounds](https://modrinth.com/mod/console-advancement-sounds): easy → partial
- [Better "Add Server"](https://modrinth.com/mod/betteraddserver): partial → easy
- [Datapack/Gamerule Menus](https://modrinth.com/mod/packrule-menus): partial → easy
- [Hey Wiki](https://modrinth.com/mod/hey-wiki): partial → easy
- [AI Player](https://modrinth.com/mod/ai-player): partial → hard
- [Fluid Void Fading](https://modrinth.com/mod/fluidvoidfading): partial → easy
- [Logarithmic Volume Control](https://modrinth.com/mod/logarithmic-volume-control): easy → hard
- [Glow Trims](https://modrinth.com/mod/glow-trims): partial → easy
- [Player Health Indicators (ANIMATED)](https://modrinth.com/mod/healthindicators): hard → partial
- [Countered's Smooth Steps](https://modrinth.com/mod/countereds-smooth-steps): partial → easy
- [OpenBoatUtils](https://modrinth.com/mod/openboatutils): partial → hard
- [Emotecraft Recording Addon](https://modrinth.com/mod/emotecraft-recording-addon): hard → partial
- [Illagers Wear Armor](https://modrinth.com/mod/illagers-wear-armor): partial → easy
- [Cable Facades](https://modrinth.com/mod/cable-facades): partial → hard
- [Armor Stands](https://modrinth.com/mod/armor-stands): partial → easy
- [Fancy Health Bar](https://modrinth.com/mod/fancy-health-bar): partial → easy
- [Volume Fix](https://modrinth.com/mod/volume-fix): easy → partial
- [Smooth Camera](https://modrinth.com/mod/smoothcamera): can't port (license) → easy
- [Ex Deorum](https://modrinth.com/mod/ex-deorum): hard → partial
- [Retraining](https://modrinth.com/mod/retraining): partial → easy
- [Client Maps](https://modrinth.com/mod/client-maps): partial → easy
- [JJElytraSwap](https://modrinth.com/mod/jjelytraswap): easy → partial
- [Neo Origins](https://modrinth.com/mod/neo-origins): partial → hard
- [ReArm: Combat Overhaul](https://modrinth.com/mod/rearm): partial → hard
- [BetterHandBobbing](https://modrinth.com/mod/better-hand-bobbing): easy → partial
- [EssentialClient](https://modrinth.com/mod/essentialclient): partial → hard
- [No Mining Cooldown](https://modrinth.com/mod/no-mining-cooldown): easy → partial
- [A.V.A - Alliance of Valiant Arms Guns](https://modrinth.com/mod/a.v.a-alliance-of-valiant-arms-guns): hard → partial
- [EvilCraft](https://modrinth.com/mod/evilcraft): partial → hard
- [Motion Blur X](https://modrinth.com/mod/motion-blur-x): hard → easy
- [Perspective API](https://modrinth.com/mod/perspective-api): hard → easy
- [Stack Size Tweaks](https://modrinth.com/mod/stacksizetweaks): partial → hard
- [FPS Overlay](https://modrinth.com/mod/fps-overlay): hard → easy
- [Pack Manager](https://modrinth.com/mod/pack-manager): partial → hard
- [Edgeless Chat Screen](https://modrinth.com/mod/edgeless-chat-screen): easy → partial
- [SkyCubed](https://modrinth.com/mod/skycubed): hard → partial
- [Colorful Trims](https://modrinth.com/mod/colorful-trims): hard → fully portable with Hopper
- [Andromeda](https://modrinth.com/mod/andromeda): partial → hard
- [MaceBot](https://modrinth.com/mod/macebot): partial → easy
- [FireHud](https://modrinth.com/mod/firehud): partial → easy
- [Nemo's Woodcutter](https://modrinth.com/mod/nemos-woodcutter): partial → easy
- [Detexturify | Hypixel Skyblock](https://modrinth.com/mod/detexturify): partial → hard
- [Block'oMorph](https://modrinth.com/mod/block-o-morph): partial → hard
- [Discontinuous Beacon Beams](https://modrinth.com/mod/discontinuous-beacon-beams): partial → easy
- [Reply Mod](https://modrinth.com/mod/replymod): partial → easy
- [Rabbit Pathfinding Fixed](https://modrinth.com/mod/rabbit-pathfinding-fix): partial → hard
- [Enhanced Falling Trees](https://modrinth.com/mod/enhanced-falling-trees): easy → partial
- [Exline's Copper Equipment](https://modrinth.com/mod/exlines-copper-equipment): easy → partial
- [Red Bits](https://modrinth.com/mod/red-bits): partial → easy
- [Blabber](https://modrinth.com/mod/blabber): partial → hard
- [Smithing Template Viewer](https://modrinth.com/mod/smithing-template-viewer): partial → easy
- [Progressive Bosses](https://modrinth.com/mod/progressive-bosses): partial → hard
- [Accelerated Recoiling](https://modrinth.com/mod/accelerated-recoiling): partial → hard
- [Unlimited Enchantments](https://modrinth.com/mod/unlimited-enchantments): hard → fully portable with Hopper
- [Spartan Weaponry Unofficial](https://modrinth.com/mod/spartan-weaponry-unofficial): partial → hard
- [Ziplines: Rezipped!](https://modrinth.com/mod/ziplines-rezipped): partial → hard
- [NoSignGUI](https://modrinth.com/mod/disablesigngui): easy → partial
- [No Command Confirm](https://modrinth.com/mod/nocc): partial → easy
- [Visual Health](https://modrinth.com/mod/visualhealth): hard → easy
- [CAD Editor](https://modrinth.com/mod/cad-editor): partial → hard
- [PingNameTags](https://modrinth.com/mod/pingnametags): easy → partial
- [Thorough Keybindings](https://modrinth.com/mod/thorough-keybindings): easy → partial
- [Item Zoomer](https://modrinth.com/mod/itemzoomer): hard → partial
- [Allow Portal GUIs](https://modrinth.com/mod/allow-portal-guis): easy → hard
- [IndyPets - Independent Pets](https://modrinth.com/mod/indypets): partial → easy
- [Button Fix](https://modrinth.com/mod/buttonfix): hard → error
- [OffersHUD](https://modrinth.com/mod/offershud): partial → easy
- [oneaura's CPS Counter](https://modrinth.com/mod/oneauras-cps-counter): partial → easy
- [RemoveHUD](https://modrinth.com/mod/removehud): easy → partial
- [I see you over there!](https://modrinth.com/mod/i-see-you-over-there): easy → partial
- [Cobblebase](https://modrinth.com/mod/cobblebase): hard → error
- [Slash Length](https://modrinth.com/mod/slash-length): easy → hard
- [ExperienceLib](https://modrinth.com/mod/experiencelib): hard → partial
- [Viewmodel Changer](https://modrinth.com/mod/viewmodel): easy → partial
- [Experimentalist](https://modrinth.com/mod/experimentalist): hard → partial
- [Fake Players](https://modrinth.com/mod/fake-players): partial → hard
- [Cleaner Menus](https://modrinth.com/mod/cleaner-menus): easy → partial
- [Solid Mobs](https://modrinth.com/mod/solid_mobs): partial → hard
- [MatLib](https://modrinth.com/mod/matlib): partial → hard
- [No More Purple](https://modrinth.com/mod/no-more-purple): easy → partial
- [Trial Spawner Timer](https://modrinth.com/mod/trial-spawner-timer): partial → easy
- [PartialHearts](https://modrinth.com/mod/partialhearts): hard → easy
- [Tick Sync](https://modrinth.com/mod/tick-sync): partial → easy
- [First Steps](https://modrinth.com/mod/first-step-mod): hard → easy
- [No Input Lag Tick Rate](https://modrinth.com/mod/no-input-lag-tick-rate): easy → partial
- [RFTools Dimensions](https://modrinth.com/mod/rftools-dimensions): hard → partial
- [Dense Ores](https://modrinth.com/mod/dense-ores): partial → easy
- [EnchantWithMob](https://modrinth.com/mod/enchantwithmob): partial → hard
- [Switchy](https://modrinth.com/mod/switchy): partial → hard
- [AE2 Lightning Tech](https://modrinth.com/mod/ae2-lightning-tech): partial → hard
- [Clickthrough 2.0](https://modrinth.com/mod/clickthrough2.0): partial → easy
- [Knot](https://modrinth.com/mod/knot): partial → hard
- [G4mespeed](https://modrinth.com/mod/g4mespeed): partial → hard
- [KeyBind Bundles](https://modrinth.com/mod/keybind-bundles): hard → partial
- [CraftSense](https://modrinth.com/mod/craftsense): partial → easy
- [Cool Elytra Roll](https://modrinth.com/mod/cool-elytra-roll): partial → easy
- [Wet sand](https://modrinth.com/mod/wet-sand): easy → hard
- [The Backrooms](https://modrinth.com/mod/backrooms): partial → easy
- [Anti-Smooth](https://modrinth.com/mod/anti-smooth): hard → partial
- [DualBar](https://modrinth.com/mod/dualbar): hard → easy
- [Shadow Drop](https://modrinth.com/mod/shadow-drop): hard → easy
- [ScreenFX](https://modrinth.com/mod/screenfx): partial → easy
- [Trims Overhaul](https://modrinth.com/mod/trims-overhaul): hard → fully portable with Hopper
- [Vertigo](https://modrinth.com/mod/vertigo): partial → hard
- [Fresh Armor Bar](https://modrinth.com/mod/fresh-armor-bar): hard → easy
- [Custom Client Brand](https://modrinth.com/mod/custom-client-brand): easy → partial
- [Slideshow(Fabric)](https://modrinth.com/mod/slideshow-fabric): hard → partial
- [Primal Magick](https://modrinth.com/mod/primal-magick): partial → hard
- [ExtraPvP](https://modrinth.com/mod/extrapvp): hard → partial
- [One Click Crafting](https://modrinth.com/mod/oneclickcrafting): partial → easy
- [Multiworld](https://modrinth.com/mod/multiworld): hard → error
- [Extended ItemView (EIV)](https://modrinth.com/mod/eiv): hard → partial
- [CyanLib](https://modrinth.com/mod/cyanlib): easy → partial
- [Markdown Manual](https://modrinth.com/mod/markdownmanual): partial → easy
- [IllagerBlabber](https://modrinth.com/mod/illagerblabber): hard → partial
- [Movement In GUI](https://modrinth.com/mod/movement-in-gui): partial → easy
- [Additional Placements](https://modrinth.com/mod/additional-placements): partial → hard
- [BugFixerUpper](https://modrinth.com/mod/bugfixerupper): partial → hard
- [Fishing Rod Fix](https://modrinth.com/mod/fishing-rod-fix): partial → easy
- [Timeless](https://modrinth.com/mod/timeless): partial → hard
- [Ride Together](https://modrinth.com/mod/ride-together): partial → hard
- [Llama Steeds](https://modrinth.com/mod/llama-steeds): hard → partial
- [More Sniffer Flowers](https://modrinth.com/mod/more-sniffer-flowers): partial → hard
- [Solar Apocalypse](https://modrinth.com/mod/solar-apocalypse): partial → hard
- [Reg's More Foods](https://modrinth.com/mod/reg-more-foods): hard → partial
- [BoatCam](https://modrinth.com/mod/boatcam): easy → partial
- [Player Armor Stands](https://modrinth.com/mod/player-armor-stands): hard → partial
- [Text Animator](https://modrinth.com/mod/text-animator): partial → hard
- [More Smoker Variants](https://modrinth.com/mod/more-smoker-variants): partial → easy
- [Reset Keys Confirmation Screen](https://modrinth.com/mod/reset-keys-confirmation-screen): easy → partial
- [Simple Item Editor](https://modrinth.com/mod/simple-item-editor): partial → easy
- [WorldEdit Items](https://modrinth.com/mod/worldedit-items): easy → partial
- [Just Coordinates](https://modrinth.com/mod/just-coordinates): partial → easy
- [Totemic](https://modrinth.com/mod/fenns_totemic): hard → partial
- [Config API](https://modrinth.com/mod/config-api): partial → hard
- [AlphaSkins](https://modrinth.com/mod/alphaskins): hard → easy
- [MixinTrace Reloaded](https://modrinth.com/mod/mixintrace-reloaded): hard → error
- [TipTheScales](https://modrinth.com/mod/tipthescales): hard → partial
- [Immersive Horse Riding](https://modrinth.com/mod/immersive-horse-riding): partial → hard
- [Signs Faster](https://modrinth.com/mod/sf-plus): partial → easy
- [Snowy Weather](https://modrinth.com/mod/snowy-weather): hard → fully portable with Hopper
- [Ametrin API](https://modrinth.com/mod/ametrin): partial → easy
- [Icon Exporter](https://modrinth.com/mod/icon-exporter): hard → partial
- [CList](https://modrinth.com/mod/clist): partial → hard
- [Sensible Stackables](https://modrinth.com/mod/sensible-stackables): partial → hard
- [Yamato Gun](https://modrinth.com/mod/yamato-gun): hard → error
- [Snap Tap](https://modrinth.com/mod/snap-tap): easy → partial
- [Gravity Changer Unofficial Port](https://modrinth.com/mod/gravity-changer-unofficial-port): partial → hard
- [Xaeros playerposition](https://modrinth.com/mod/xaeros-playerposition): easy → partial
- [Amethyst Shield](https://modrinth.com/mod/amethyst-shield): hard → partial
- [elytra pitch helper](https://modrinth.com/mod/elytrapitchhelper): hard → easy
- [UtilitiX](https://modrinth.com/mod/utilitix): partial → hard
- [Inventory Scale Fix](https://modrinth.com/mod/inventoryscalefix): easy → partial
- [WorldComment](https://modrinth.com/mod/world-comment): hard → partial
- [BetterHitSounds](https://modrinth.com/mod/betterhitsounds): easy → partial
- [Mob Variants](https://modrinth.com/mod/fryc-mob-variants): partial → hard
- [Lava Vision Enchantment](https://modrinth.com/mod/lava-vision-enchantment): partial → easy
- [Polaroid Camera ](https://modrinth.com/mod/polaroidcamera): hard → easy
- [Component Viewer](https://modrinth.com/mod/component-viewer): partial → easy
- [totem-highlight](https://modrinth.com/mod/totem-highlight-mod): partial → easy
- [OptiPlus-Anchor](https://modrinth.com/mod/optiplusanchor): hard → partial
- [Big Pony](https://modrinth.com/mod/big-pony): partial → hard
- [Trim Patcher](https://modrinth.com/mod/trim-patcher): hard → partial
- [FixBookGUI](https://modrinth.com/mod/fixbookgui): hard → partial
- [Quick Chat](https://modrinth.com/mod/quick-chat): easy → partial
- [V-Tweaks](https://modrinth.com/mod/v-tweaks): partial → hard
- [Custom Paintings](https://modrinth.com/mod/custom-paintings-mod): hard → easy
- [Heads](https://modrinth.com/mod/heads): partial → easy
- [ToroHealth Damage Indicators Continued](https://modrinth.com/mod/torohealth-continued): partial → easy
- [Ohmega](https://modrinth.com/mod/ohmega): partial → easy
- [Recipe Book Access API](https://modrinth.com/mod/recipe-book-access-api): partial → easy
- [SkinMC: Minecraft Capes](https://modrinth.com/mod/skinmc): partial → easy
- [[IU] Industrial Upgrade](https://modrinth.com/mod/industrialupgrade): hard → partial
- [retiNO](https://modrinth.com/mod/retino): easy → hard
- [EasyVillagerTrade](https://modrinth.com/mod/easyvillagertrade): partial → easy
- [More Tools and Armor](https://modrinth.com/mod/more_tools_and_armor): partial → easy
- [Easy Homes](https://modrinth.com/mod/easy-homes): partial → easy
- [Tropics](https://modrinth.com/mod/tropics): partial → easy
- [Phantasmic Flight](https://modrinth.com/mod/phantasmic-flight): partial → hard
- [Caupona](https://modrinth.com/mod/caupona): hard → easy
- [Ayame PaperDoll](https://modrinth.com/mod/ayame-paperdoll): hard → easy
- [Easy Model Entities](https://modrinth.com/mod/easy-model-entities): hard → partial
- [Fancy Tab Sections](https://modrinth.com/mod/fancytabsections): easy → partial
- [Craft Saddles](https://modrinth.com/mod/craftsaddles): hard → fully portable with Hopper
- [Potatoptimize](https://modrinth.com/mod/potatoptimize): hard → partial
- [Motion Blur](https://modrinth.com/mod/afkz-motion-blur): partial → hard
- [PieChart](https://modrinth.com/mod/piechart): partial → hard
- [Redomesticate](https://modrinth.com/mod/redomesticate): partial → hard
- [Motion Blur](https://modrinth.com/mod/motionblur-plus): hard → easy
- [No Phantoms](https://modrinth.com/mod/bat-membrane): hard → fully portable with Hopper
- [Tor-MC](https://modrinth.com/mod/mcovertor): partial → hard
- [[LDS] Lazy Display System](https://modrinth.com/mod/lazy_display_system): easy → partial
- [DiscCord](https://modrinth.com/mod/disccord): partial → easy
- [Quick Elytra](https://modrinth.com/mod/quickelytra): easy → partial
- [Infinity Item Editor Re](https://modrinth.com/mod/infinity-item-editor-re): easy → partial
- [Happy ghast and ghast origins](https://modrinth.com/mod/origins-happy-and-normal-ghast): hard → partial
- [Carpet IGNY Addition](https://modrinth.com/mod/carpet-igny-addition): partial → hard
- [Reroll-Trades](https://modrinth.com/mod/reroll-trades): partial → easy
- [Invocore (Code Library)](https://modrinth.com/mod/invocore-utility-mod): hard → partial
- [No Build Limit](https://modrinth.com/mod/no-build-limit): hard → fully portable with Hopper
- [ctjs](https://modrinth.com/mod/ctjs): partial → hard
- [HighLightItem](https://modrinth.com/mod/highlightitem): partial → easy
- [Quickcraft](https://modrinth.com/mod/quickcraft): partial → easy
- [Realistic Rowing](https://modrinth.com/mod/realistic-rowing): hard → easy
- [Multi Display Fix](https://modrinth.com/mod/multidisplayfix): easy → partial
- [Let Me Click And Send](https://modrinth.com/mod/let-me-click-and-send): easy → partial
- [Iron's Simple Blood](https://modrinth.com/mod/irons-simple-blood): hard → easy
- [No Crop Trample](https://modrinth.com/mod/nocroptrample): partial → easy
- [I've Spoken](https://modrinth.com/mod/ive-spoken): partial → easy
- [WindowFix](https://modrinth.com/mod/window-fix): hard → partial
- [Gauges, Switches & Modules](https://modrinth.com/mod/rsgauges): partial → easy
- [Legacy Potion Colors](https://modrinth.com/mod/legacy-potion-colors): partial → easy
- [Soft Glow Ores](https://modrinth.com/mod/soft-glow-ores): partial → easy
- [Splasher!](https://modrinth.com/mod/splasher): partial → easy
- [LevelHearts](https://modrinth.com/mod/levelhearts): easy → hard
- [Coordinate Manager](https://modrinth.com/mod/coordinate-manager): hard → easy
- [mixson](https://modrinth.com/mod/mixson): hard → easy
- [Oh My, Meteors! - A meteorites mod](https://modrinth.com/mod/ohmymeteors): partial → hard
- [Angry Mobs](https://modrinth.com/mod/angry-mobs): partial → easy
- [Seamless Trading](https://modrinth.com/mod/seamlesstrading): hard → partial
- [Redstone Multimeter Fabric](https://modrinth.com/mod/redstone-multimeter): partial → hard
- [No Gaps in Yo Items](https://modrinth.com/mod/no-gaps-in-yo-items): hard → partial
- [Will's Farming Tweaks](https://modrinth.com/mod/wills-farming-tweaks): partial → easy
- [Sneaky Curses](https://modrinth.com/mod/sneaky-curses): hard → partial
- [Block Entity Render Distance](https://modrinth.com/mod/block-entity-rd): easy → partial
- [Nemo's Creatures](https://modrinth.com/mod/nemos-creatures): partial → hard
- [Garden Trails](https://modrinth.com/mod/garden-trails): partial → easy
- [Exline's Wool to String](https://modrinth.com/mod/exlines-wool-to-string): hard → fully portable with Hopper
- [More Ladders](https://modrinth.com/mod/moreladders): easy → partial
- [Additional Placements Fabric](https://modrinth.com/mod/additional-placements-fabric): partial → hard
- [RayvaxMod:More Ores](https://modrinth.com/mod/rayvaxmodmore_ores): partial → easy
- [Days Played](https://modrinth.com/mod/daysplayed): easy → partial
- [Atlas Core](https://modrinth.com/mod/atlas-core): partial → easy
- [Better MC Screenshots](https://modrinth.com/mod/better-mc-screenshots): hard → easy
- [Agritech: Evolved (ATE)](https://modrinth.com/mod/agritech-evolved): partial → easy
- [FPS-Sync (FPS Limiter)](https://modrinth.com/mod/fps-sync): partial → easy
- [All The Heads](https://modrinth.com/mod/all-the-heads): hard → partial
- [FIrst Aid New](https://modrinth.com/mod/first-aid-new): hard → easy
- [FastCrystalSpin](https://modrinth.com/mod/fastcrystalspin): easy → partial
- [No Peeking!](https://modrinth.com/mod/nopeeking): easy → partial
- [Stat Tinkerer](https://modrinth.com/mod/stat-tinkerer): partial → easy
- [Breaking Bedrock](https://modrinth.com/mod/breakingbedrock): easy → partial
- [Cozy's Improved Cats](https://modrinth.com/mod/cozys-improved-cats): partial → hard
- [ShulkerPeek](https://modrinth.com/mod/shulkerpeeker): easy → partial
- [Nemo's Vertical Slabs](https://modrinth.com/mod/nemos-vertical-slabs): partial → easy
- [Book Copy](https://modrinth.com/mod/book-copy): easy → partial
- [Litematica-Printer-Hana](https://modrinth.com/mod/litematica-printer-hana): hard → partial
- [Neo Vitae](https://modrinth.com/mod/neovitae): partial → hard
- [Cape Command](https://modrinth.com/mod/cape-command): partial → hard
- [SlimyBoyos](https://modrinth.com/mod/slimyboyos): easy → partial
- [Silent Screenshots](https://modrinth.com/mod/silent-screenshots): easy → partial
- [Tiny Redstone](https://modrinth.com/mod/tiny-redstone): partial → easy
- [The Graveyard (Unofficial Port)](https://modrinth.com/mod/the-graveyard-unofficial-port): partial → hard
- [XDBar](https://modrinth.com/mod/xdbar): partial → easy
- [JsonEM](https://modrinth.com/mod/jsonem): partial → easy
- [Nekoma's Fixed](https://modrinth.com/mod/nekomas-fixed): partial → hard
- [Easy Building](https://modrinth.com/mod/easy-building): easy → partial
- [R3CT Daily Quests & Rewards](https://modrinth.com/mod/r3ct-daily-quests-rewards): partial → easy
- [Bedrock Coordinates](https://modrinth.com/mod/bedrock-coordinates): easy → partial
- [AxolotlClient Rendering](https://modrinth.com/mod/axolotlclient-rendering): hard → partial
- [AfkPlus](https://modrinth.com/mod/afkplus): partial → hard
- [Petting - Tame any mob!](https://modrinth.com/mod/petting): partial → easy
- [No Worldborder Tint](https://modrinth.com/mod/noworldbordertint): hard → easy
- [Create Fly: Steam 'n' Rails Continued](https://modrinth.com/mod/create-fly-steam-n-rails-continued): partial → hard
- [The Sound Of Walking (A.K.A. Presence Footsteps Lite)](https://modrinth.com/mod/the-sound-of-walking): easy → hard
- [Lyrics](https://modrinth.com/mod/lyrics): hard → easy
- [Held item info(Neoforge port)](https://modrinth.com/mod/held-item-info-neoforge): partial → easy
- [Simple Blueprints](https://modrinth.com/mod/simple-blueprints): hard → easy
- [No Nether Portal Overlay](https://modrinth.com/mod/no-nether-portal-overlay): partial → hard
- [Continuity: NeoForged](https://modrinth.com/mod/continuity-neoforged): partial → easy
- [Unfocused](https://modrinth.com/mod/unfocused): partial → hard
- [Many More Banners](https://modrinth.com/mod/many-more-banners): hard → fully portable with Hopper
- [Lighter End](https://modrinth.com/mod/lighterend): partial → hard
- [Flower Map](https://modrinth.com/mod/flowermap): hard → easy
- [Olafs Relatively Placed Blocks](https://modrinth.com/mod/olafs-relatively-placed-blocks): partial → easy
- [!lag](https://modrinth.com/mod/lag): hard → easy
- [MapSyncer-for-XaeroWorldmap](https://modrinth.com/mod/mapsyncer-for-xaeroworldmap): partial → easy
- [Hide Your Armor](https://modrinth.com/mod/hide-armor-mod): partial → easy
- [Sophisticated Backpacks easier upgrade](https://modrinth.com/mod/sophisticated-backpacks-easier-upgrade): hard → partial
- [Burger Mod](https://modrinth.com/mod/burger-mod): partial → easy
- [Resource Trimmer](https://modrinth.com/mod/resource-trimmer): easy → partial
- [Daily Dad](https://modrinth.com/mod/daily-dad): partial → easy
- [ImageFrame Client](https://modrinth.com/mod/imageframeclient): partial → easy
- [Leashable Collars (Unofficial Port)](https://modrinth.com/mod/leashable-collars-unofficial-port): partial → hard
- [NoDynamicFps](https://modrinth.com/mod/nodynamicfps): partial → hard
- [DynamicPack](https://modrinth.com/mod/dynamicpack): partial → hard
- [Sign Edit Lite](https://modrinth.com/mod/signeditlite): easy → partial
- [Tooltip Tweaks](https://modrinth.com/mod/tooltiptweaks): partial → easy
- [Player Radar](https://modrinth.com/mod/player-radar): partial → easy
- [Verticality](https://modrinth.com/mod/verticality): partial → hard
- [Bear Minimum](https://modrinth.com/mod/bear-minimum): partial → easy
- [Human Reborn](https://modrinth.com/mod/human-reborn): partial → easy
- [Death Locator](https://modrinth.com/mod/death-locator-bar): hard → fully portable with Hopper
- [Client Execution](https://modrinth.com/mod/client-execution): easy → partial
- [Glowing-entities](https://modrinth.com/mod/glowing-entities): easy → partial
- [Beginner's Delight](https://modrinth.com/mod/beginners-delight): partial → easy
- [Gouge](https://modrinth.com/mod/gouge): partial → easy
- [AutoHarvest](https://modrinth.com/mod/autoharvest): partial → easy
- [Simple Musket](https://modrinth.com/mod/simple-musket): partial → easy
- [Container Tooltips](https://modrinth.com/mod/container-tooltips): easy → partial
- [Clean F3](https://modrinth.com/mod/cleanf3): easy → partial
- [Preventer](https://modrinth.com/mod/preventer): partial → easy
- [Server Unpacker](https://modrinth.com/mod/server-unpacker): partial → hard
- [Nemo's Campfires](https://modrinth.com/mod/nemos-campfires): easy → partial
- [CaribouStonks • Hypixel SkyBlock](https://modrinth.com/mod/cariboustonks): hard → partial
- [NoDeathAnimations](https://modrinth.com/mod/nodeathanimations): easy → partial
- [VisorEssentials](https://modrinth.com/mod/visoressentials): partial → hard
- [Smooth Motion Blur](https://modrinth.com/mod/smooth-motion-blur): hard → partial
- [Dynamic App Icon](https://modrinth.com/mod/dynamic-app-icon): hard → easy
- [Disable Narrator](https://modrinth.com/mod/disable-narrator): partial → hard
- [Old 2D Items](https://modrinth.com/mod/old-2d-items): partial → easy
- [Ore Veines+](https://modrinth.com/mod/ore-veines-plus): partial → easy
- [Blueprints](https://modrinth.com/mod/blueprints): hard → easy
- [Random Item Speedrun](https://modrinth.com/mod/random-item-speedrun): hard → partial
- [Cozy's Improved Wolves](https://modrinth.com/mod/cozys-improved-wolves): partial → hard
- [MCEF Modern](https://modrinth.com/mod/mcef-modern): hard → partial
- [Precise-gui-scale](https://modrinth.com/mod/precise-gui-scale): hard → easy
- [SplashFox](https://modrinth.com/mod/splashfox): partial → easy
- [NoMoWanderer](https://modrinth.com/mod/nomowanderer): easy → partial
- [Create: Nerfad](https://modrinth.com/mod/create-nerfad): hard → fully portable with Hopper
- [Pochatok](https://modrinth.com/mod/pochatok): hard → easy
- [SpecSpoof](https://modrinth.com/mod/specspoof): partial → hard
- [Super Apple](https://modrinth.com/mod/super-apple): partial → easy
- [NeoToolTipFix](https://modrinth.com/mod/neotooltipfix): partial → easy
- [Assorted Lib](https://modrinth.com/mod/assorted-lib): partial → hard
- [KeyBindProfiles](https://modrinth.com/mod/keybindprofiles): easy → partial
- [Duper's Auto Walk](https://modrinth.com/mod/autowalker): easy → partial
- [Chest Stealer](https://modrinth.com/mod/cheststealer): partial → easy
- [Stenographer](https://modrinth.com/mod/stenographer): easy → partial
- [Level Text Fix](https://modrinth.com/mod/level-text-fix): hard → partial
- [Absolute Order: Custom Chest Auto-Sorter](https://modrinth.com/mod/absolute-order): partial → easy
- [Lifesteal](https://modrinth.com/mod/lifestealmods): partial → easy
- [Combo PvP](https://modrinth.com/mod/combo-pvp): easy → partial
- [TradeHacker](https://modrinth.com/mod/tradehacker): partial → easy
- [The Copper Rail](https://modrinth.com/mod/thecopperrail): partial → easy
- [Is It VERITY?](https://modrinth.com/mod/is-it-verity): partial → easy
- [Oreberries Replanted](https://modrinth.com/mod/oreberries-replanted): partial → easy
- [CIT Resewn fork](https://modrinth.com/mod/cit-resewn-fork): partial → easy
- [JEI / REI Trades](https://modrinth.com/mod/jei-trades): partial → easy
- [LANLock](https://modrinth.com/mod/lanlock): easy → hard
- [ClarityMod](https://modrinth.com/mod/clarity-mod): partial → easy
- [Mapart Helper](https://modrinth.com/mod/mapart-helper): hard → easy
- [Lost Trinkets Renewed](https://modrinth.com/mod/lost-trinkets-renewed): partial → easy
- [Yunbei Urban Construction](https://modrinth.com/mod/yunbeiuc): partial → easy
- [Movement Plus](https://modrinth.com/mod/movement_plus): partial → easy
- [Item Signs](https://modrinth.com/mod/item-signs): partial → hard
- [Configurable Everything](https://modrinth.com/mod/configurable-everything): hard → partial
- [Brick Furnace](https://modrinth.com/mod/brick-furnace): partial → easy
- [Cluttered (Unofficial Fabric Port)](https://modrinth.com/mod/cluttered-unofficial-fabric-port): partial → easy
- [pv-addon-voice-messages](https://modrinth.com/mod/pv-addon-voice-messages): hard → partial
- [Chopt](https://modrinth.com/mod/chopt): easy → partial
- [Auto Sprint Fix](https://modrinth.com/mod/sprint-fix): easy → partial
- [AvoMod](https://modrinth.com/mod/avomod): partial → easy
- [Better Happy Ghast Movement](https://modrinth.com/mod/bhgm): hard → error
- [Cobblemon Mike Skills](https://modrinth.com/mod/cobblemon-mike-skills): hard → error
- [[MTS/IV] Sphase Vehicle Mashup Pack (SVMP)](https://modrinth.com/mod/svmp): hard → partial
- [Hammers by Juix](https://modrinth.com/mod/hammers-by-juix): hard → partial
- [Emerald Equipment](https://modrinth.com/mod/fantazs-emerald-equipment): hard → fully portable with Hopper
- [DaylightChangerStruggle](https://modrinth.com/mod/daylightchangerstruggle): partial → easy
- [Portal Linking Compass](https://modrinth.com/mod/portal-linking-compass): easy → partial
- [Aspects](https://modrinth.com/mod/corrupted-aspects): hard → fully portable with Hopper
- [True Adaptive Music API](https://modrinth.com/mod/trueadaptivemusicapi): hard → error
- [Dangerous Stone Cutter](https://modrinth.com/mod/dangerousstonecutter): partial → easy
- [Inspect Animations](https://modrinth.com/mod/inspect-animations): partial → easy
- [Raid Bar](https://modrinth.com/mod/raid-bar): hard → fully portable with Hopper
- [Overly Realistic](https://modrinth.com/mod/wilos-overly-realistic): hard → partial
- [Wrapped](https://modrinth.com/mod/wrapped): hard → easy
- [Architecture Craft - TridentMC Version](https://modrinth.com/mod/architecture-craft): partial → hard
- [Carbasa: More Vanilla Paintings](https://modrinth.com/mod/carbasa): hard → fully portable with Hopper
- [Dynamic Height](https://modrinth.com/mod/dynamic-height): partial → hard
- [Tiny Flowers](https://modrinth.com/mod/tiny-flowers): partial → easy
- [Enhanced Farming](https://modrinth.com/mod/enhanced-farming): partial → easy
- [Simple Structures: Caves](https://modrinth.com/mod/simple-structures-caves): hard → fully portable with Hopper
- [DynamicHUD](https://modrinth.com/mod/dynamichud): hard → partial
- [Show My Maps](https://modrinth.com/mod/show-my-maps): hard → easy
- [Command Aliases](https://modrinth.com/mod/commandaliases): hard → partial
- [GUI Time](https://modrinth.com/mod/gui-time): easy → partial
- [Effortless Crafting](https://modrinth.com/mod/effortless-crafting): hard → partial
- [InfChest](https://modrinth.com/mod/infchest): easy → partial
- [Fullscreen Tweaks](https://modrinth.com/mod/fullscreen-tweaks): easy → partial
- [Hands-On Furniture](https://modrinth.com/mod/handson-furniture): partial → hard
- [Asahi](https://modrinth.com/mod/asahi): easy → hard
- [MapMipMapMod](https://modrinth.com/mod/mapmipmapmod): hard → partial
- [Fabwork](https://modrinth.com/mod/fabwork): partial → easy
- [Stone Chest](https://modrinth.com/mod/stone-chest): partial → easy
- [HephaesTools](https://modrinth.com/mod/hephaestools): hard → fully portable with Hopper
- [Where Is It (Unofficial Port)](https://modrinth.com/mod/where-is-it-port): hard → partial
- [PVP Hittracking](https://modrinth.com/mod/pvp-hittracking): hard → error
- [DeckedOutOBS](https://modrinth.com/mod/deckedoutobs): partial → easy
- [Show Operator Tab](https://modrinth.com/mod/show-operator-tab): easy → hard
- [Enemy Armor Hud](https://modrinth.com/mod/enemy-armor-hud): hard → error
- [Dungeons Perspective](https://modrinth.com/mod/dungeons-perspective): partial → hard
- [Trusted Clients](https://modrinth.com/mod/trustedclients): partial → easy
- [Better Vanilla F3](https://modrinth.com/mod/bettervanillaf3): partial → hard
- [Two Dimensional: Reloaded](https://modrinth.com/mod/two-dimensional-reloaded): partial → hard
- [Enhanced Quarries](https://modrinth.com/mod/enhancedquarries): hard → error
- [simpletranslation](https://modrinth.com/mod/simpletranslation): partial → hard
- [Horizon](https://modrinth.com/mod/horizon-port): hard → easy
- [Random Crafts](https://modrinth.com/mod/random-crafts): partial → easy
- [Bombs by Juix](https://modrinth.com/mod/bombs-by-juix): hard → partial
- [Clay Soldiers Remake](https://modrinth.com/mod/clay-soldiers-remake): partial → hard
- [CreatureCorner](https://modrinth.com/mod/creaturecorner): partial → hard
- [Lifesteal Utils](https://modrinth.com/mod/lifestealutils): partial → hard
- [Chrono Dawn](https://modrinth.com/mod/chrono-dawn): partial → easy
- [Simple Atlas](https://modrinth.com/mod/simple-atlas): partial → easy
- [Subtly Dungeons](https://modrinth.com/mod/subtly-dungeons): partial → hard
- [AutoTotem](https://modrinth.com/mod/auto-totem-replace): easy → partial
- [Pets Mod](https://modrinth.com/mod/pets-mod): hard → partial
- [Brewin' And Chewin' Fly](https://modrinth.com/mod/brewin-and-chewin-fly): hard → partial
- [Old Shield Animation](https://modrinth.com/mod/old-shield-animation): easy → hard
- [BetterDeco: Vanilla Furniture Mod](https://modrinth.com/mod/better_deco): partial → hard
- [[RPF] Resource Packs Fusion](https://modrinth.com/mod/rpf): hard → partial
- [No Durability](https://modrinth.com/mod/non-durability): easy → hard
- [Elib](https://modrinth.com/mod/elib): partial → easy
- [SmoothMaps](https://modrinth.com/mod/smoothmaps): hard → partial
- [VillagerUnknown's Platform](https://modrinth.com/mod/villagerunknown-platform): partial → easy
- [Persistent Gamemode Switcher](https://modrinth.com/mod/persistentgamemodeswitcher): partial → easy
- [Classic Food](https://modrinth.com/mod/classic-food): easy → partial
- [DonutSMP Streamer Utilitys](https://modrinth.com/mod/donutsmp-streamer-utilitys): hard → partial
- [FastChest Update](https://modrinth.com/mod/fastchest-update): partial → easy
- [Simple Structures: Desert](https://modrinth.com/mod/simple-structures-desert): hard → fully portable with Hopper
- [Spooki's Unique Mobs](https://modrinth.com/mod/unique-mobs): partial → hard
- [VerdantVibes Unofficial Port](https://modrinth.com/mod/verdantvibes-unofficial-port): partial → easy
- [Hot-Reload Resource Packs](https://modrinth.com/mod/hot-reload-resource-packs): hard → error
- [Easy Deepslate Mining](https://modrinth.com/mod/easy-deepslate-mining): easy → partial
- [Ambient Creatures](https://modrinth.com/mod/ambient-creatures): partial → easy
- [Stargate: Wellspring, a The Sift Dimension](https://modrinth.com/mod/mc-stargate): partial → hard
- [SXP](https://modrinth.com/mod/sxp): partial → hard
- [Melee Weapons Extended](https://modrinth.com/mod/melee-weapons-extended): hard → fully portable with Hopper
- [Direbats (Vampire Bats!)](https://modrinth.com/mod/direbats): partial → hard
- [Loot Explorer](https://modrinth.com/mod/lootexplorer): partial → easy
- [The Magic Doorknob](https://modrinth.com/mod/the-magic-doorknob): partial → easy
- [lowonfire[no fire on screen]](https://modrinth.com/mod/proslowonfire): hard → error
- [Ender Christmas Plus](https://modrinth.com/mod/ender-christmas-plus): hard → partial
- [Big Swords R](https://modrinth.com/mod/big-swords-r): partial → easy
- [Fair Freecam](https://modrinth.com/mod/fairfreecam): easy → partial
- [Hudder](https://modrinth.com/mod/hudder): hard → partial
- [Beautify: ReFoxed](https://modrinth.com/mod/beautify-refoxed): partial → easy
- [FSit Continued](https://modrinth.com/mod/fsit-continued): partial → easy
- [Cyberware: Reforged](https://modrinth.com/mod/cyberware-reforged): partial → easy
- [Trident](https://modrinth.com/mod/trident-mcci): partial → hard
- [Doped Horses - Faster, Enchantable & Configurable horses](https://modrinth.com/mod/doped-horses): partial → hard
- [Countered's Accurate Hitboxes](https://modrinth.com/mod/countereds-accurate-hitboxes): partial → easy
- [AnkiNBT](https://modrinth.com/mod/ankinbt): easy → hard
- [Unlimited Stacks Mod](https://modrinth.com/mod/unlimited-stacks-mod): easy → partial
- [Shift-Scroll Fix for macOS](https://modrinth.com/mod/shift-scroll-fix): hard → error
- [Harou's Leashed Fences](https://modrinth.com/mod/harous-leashed-fences): partial → hard
- [OneBar](https://modrinth.com/mod/onebar): easy → hard
- [Easy Brewing](https://modrinth.com/mod/easy-brewing): partial → easy
- [TAM Cobblemon Bridge](https://modrinth.com/mod/tam-cobblemon-bridge): hard → error
- [Hats Renewed](https://modrinth.com/mod/hats-renewed): partial → easy
- [Riptide Depth Strider Fix](https://modrinth.com/mod/riptide-depth-strider-fix): easy → hard
- [converse](https://modrinth.com/mod/converse): easy → hard
- [Humanoid Villagers](https://modrinth.com/mod/humanoid-villagers): hard → fully portable with Hopper
- [Planetarium](https://modrinth.com/mod/planetarium): hard → easy
- [Morphling](https://modrinth.com/mod/morphling): partial → easy
- [More of Yearn: Enchants & Crafts](https://modrinth.com/mod/myec): hard → fully portable with Hopper
- [Disable Lightning Render](https://modrinth.com/mod/disable-lightning-render): partial → hard
- [Azalea Wood Set](https://modrinth.com/mod/azalea-wood-set): partial → easy
- [Faster Copper Golem](https://modrinth.com/mod/faster-copper-golem): partial → easy
- [The Silver Age](https://modrinth.com/mod/the-silver-age): partial → hard
- [Tasty Supplies](https://modrinth.com/mod/tasty-supplies): hard → fully portable with Hopper
- [WesterosContinuity](https://modrinth.com/mod/westeroscontinuity): partial → easy
- [HCsCR](https://modrinth.com/mod/hcscr): partial → easy
- [Better Saved Hotbars Forked](https://modrinth.com/mod/better-saved-hotbars-forked): partial → easy
- [Crystals](https://modrinth.com/mod/crystals): partial → easy
- [Intelium](https://modrinth.com/mod/intelium-mod): partial → hard
- [ChainVeinFabric](https://modrinth.com/mod/chainveinfabric): hard → partial
- [Flatter Entities](https://modrinth.com/mod/flatter-entities): partial → easy
- [Damage Numbers](https://modrinth.com/mod/damage-numbers): easy → hard
- [HasteMod](https://modrinth.com/mod/hastemod): easy → partial
- [SeamlessChunks](https://modrinth.com/mod/schunks): partial → easy
- [Saro´s Fakename Port](https://modrinth.com/mod/saros-fakename-port): easy → partial
- [Just A Raft Mod](https://modrinth.com/mod/just-a-raft-mod): easy → hard
- [Builder's Inventory](https://modrinth.com/mod/builders-inventory): partial → hard
- [Seed Atlas for Xaero's World Map](https://modrinth.com/mod/seed-atlas): hard → partial
- [SimpleCoords](https://modrinth.com/mod/simplecoords): easy → partial
- [PVP Arena](https://modrinth.com/mod/pvp-arena): hard → fully portable with Hopper
- [Chest Search](https://modrinth.com/mod/chestsearch): partial → easy
- [Dense Trees](https://modrinth.com/mod/dense-trees): hard → partial
- [Buried Wrecks](https://modrinth.com/mod/buried-wrecks): partial → easy
- [Bingo](https://modrinth.com/mod/bingo-mod): partial → hard
- [Aki Lib](https://modrinth.com/mod/architects-akilib): partial → easy
- [Fishing Frenzy](https://modrinth.com/mod/fishingfrenzy): partial → easy
- [🛡️ Instant-Shield-Break](https://modrinth.com/mod/instant-shield-break): easy → partial
- [BBL Core](https://modrinth.com/mod/bbl-core): partial → hard
- [Door Jam](https://modrinth.com/mod/door-jam): partial → easy
- [MineBackup](https://modrinth.com/mod/minebackup): partial → hard
- [Durability Visibility Options](https://modrinth.com/mod/durability_visibility_options): easy → partial
- [Ronco Record Vault](https://modrinth.com/mod/record-vault): partial → easy
- [Fake Creative Mode](https://modrinth.com/mod/fake-creative-mode): hard → error
- [PeterWolf’s Planes](https://modrinth.com/mod/peterwolfs-planes): partial → hard
- [Pehkui Rebuilt](https://modrinth.com/mod/pehkui-rebuilt): partial → hard
- [Rally Health](https://modrinth.com/mod/rally-health): easy → partial
- [Drinking Flask](https://modrinth.com/mod/drinking-flask): partial → easy
- [Scannable-Unofficial](https://modrinth.com/mod/scannable-unofficial): hard → easy
- [Resclone](https://modrinth.com/mod/resclone): partial → hard
- [BotArmy](https://modrinth.com/mod/botarmy): partial → hard
- [Useful Carts](https://modrinth.com/mod/useful-carts): easy → hard
- [RedFX (Blood Particle)](https://modrinth.com/mod/redfx-blood-particle): partial → easy
- [Remapped](https://modrinth.com/mod/remapped): partial → easy
- [Pillager’s Gun (Unofficial Port)](https://modrinth.com/mod/pillagers-gun-unofficial-port): easy → partial
- [Greedy Meshing Mod](https://modrinth.com/mod/greedy-meshing-mod): partial → hard
- [EnderDrives](https://modrinth.com/mod/enderdrives): hard → partial
- [Sky TierTagger](https://modrinth.com/mod/sky-tiertagger): hard → error
- [Simple Boats](https://modrinth.com/mod/simple-boats): easy → hard
- [Skinned Carts](https://modrinth.com/mod/skinned-carts): partial → easy
- [AntiDeath-Survival-Assistant](https://modrinth.com/mod/antideath-survival-assistant): partial → hard
- [Death Note](https://modrinth.com/mod/death_note): hard → fully portable with Hopper
- [Lost Worlds LC](https://modrinth.com/mod/lost-worlds-lc): partial → hard
- [Rawnet's Crystal Optimizer](https://modrinth.com/mod/rawnetcrystaloptimizer): easy → partial
- [Musket Mod Reloaded](https://modrinth.com/mod/musket-mod-reloaded): partial → easy
- [ClipboardScreenshot](https://modrinth.com/mod/clipboardscreenshot): hard → easy
- [Villager Reroller](https://modrinth.com/mod/villager-reroller): easy → partial
- [Translate_AllinOne(fork)](https://modrinth.com/mod/translate_allinone-fork): partial → hard
- [Burn in the Sun](https://modrinth.com/mod/burn-in-the-sun): easy → partial
- [Item Transform Helper](https://modrinth.com/mod/item-transform-helper): partial → easy
- [More Spear Enchantments](https://modrinth.com/mod/more-spear-enchantments): partial → easy
- [MobEffectsVFX](https://modrinth.com/mod/mobeffectsvfx): easy → hard
- [Fast Tool Switching](https://modrinth.com/mod/fast-tool-switching): easy → hard
- [Old Walking Animation Reborn](https://modrinth.com/mod/old-walking-animation-reborn): partial → easy
- [BuildCraft Community Edition](https://modrinth.com/mod/buildcraft-community-edition): hard → partial
- [Variant Barrels](https://modrinth.com/mod/variant-barrels): partial → easy
- [Dark Loading Screen Neoforge](https://modrinth.com/mod/dark-loading-screen-neoforge): partial → easy
- [Hendrix's Better Christmas Chests](https://modrinth.com/mod/hendrixs-better-christmas-chests): hard → partial
- [Slab Machines](https://modrinth.com/mod/slab-machines): partial → easy
- [Toast Remover](https://modrinth.com/mod/toast-remover): hard → partial
- [Not Enough Bandwidth Fabric](https://modrinth.com/mod/notenoughbandwidthfabric): partial → hard
- [Simple Structures: Pale Garden](https://modrinth.com/mod/simple-structure-pale-garden): hard → fully portable with Hopper
- [Auroral](https://modrinth.com/mod/auroral): hard → partial
- [Tiny Pickup Animation](https://modrinth.com/mod/tiny-pickup-animation): partial → easy
- [HotbarReplace](https://modrinth.com/mod/hotbarreplace): easy → partial
- [Language Whitelist](https://modrinth.com/mod/language-whitelist): hard → easy
- [CraftEngine Client Mod](https://modrinth.com/mod/craftengine-client-mod): partial → easy
- [Keyboard Wizard CE](https://modrinth.com/mod/keyboard-wizard-ce): easy → partial
- [Custom Recipe](https://modrinth.com/mod/custom-recipes-mod): partial → easy
- [Stackable Trims](https://modrinth.com/mod/stackable-trims): partial → easy
- [Pokeball](https://modrinth.com/mod/pokeball_datapack): hard → fully portable with Hopper
- [TellusCN](https://modrinth.com/mod/telluscn): partial → hard
- [Fast Projectiles](https://modrinth.com/mod/fast-projectiles): partial → easy
- [Head Locator](https://modrinth.com/mod/headlocator): partial → easy
- [Player Health Indicator Plus](https://modrinth.com/mod/playerhealthindicatorplus): easy → partial
- [StickyKeys](https://modrinth.com/mod/stickykeys): partial → easy
- [Advanced Locate](https://modrinth.com/mod/advancedlocate): partial → easy
- [Mortar (and Pastels)](https://modrinth.com/mod/mortar): partial → hard
- [The Bible](https://modrinth.com/mod/the-bible): partial → easy
- [AutoMessage [1.21]](https://modrinth.com/mod/automessage): hard → error
- [2D Minecraft](https://modrinth.com/mod/2d-minecraft): partial → hard
- [OfflineSkins Reloaded](https://modrinth.com/mod/offlineskins-reloaded): partial → easy
- [YetAnotherCarpetAddition](https://modrinth.com/mod/yaca): partial → hard
- [Create Fly: Steam 'n' Rails (Unofficial Port)](https://modrinth.com/mod/create-fly-steam-n-rails-unofficial-port): partial → hard
- [Salt's Animal Farm](https://modrinth.com/mod/salts-animal-farm): partial → easy
- [noresourcepack](https://modrinth.com/mod/noresourcepack): partial → easy
- [Allomancy](https://modrinth.com/mod/allomancy): hard → partial
- [CodeClient](https://modrinth.com/mod/codeclient): partial → hard
- [SpartanWeapons](https://modrinth.com/mod/spartanweapons): easy → partial
- [Spring Lotus](https://modrinth.com/mod/springlotus): partial → hard
- [Create Fly: Bits 'n' Bobs](https://modrinth.com/mod/create-fly-bits-n-bobs-unofficial-port): partial → hard
- [Endium Enhanced](https://modrinth.com/mod/endium-enhanced): partial → easy
- [Mob Heads Collection](https://modrinth.com/mod/mob-heads-collection): hard → fully portable with Hopper
- [Scattered Shards](https://modrinth.com/mod/scattered-shards): hard → partial
- [Robin's Fishery](https://modrinth.com/mod/fishery): easy → partial
- [Vein Pickaxe by Juix](https://modrinth.com/mod/vein-pickaxe-by-juix): hard → partial
- [TNT extension](https://modrinth.com/mod/tnt-extension): hard → fully portable with Hopper
- [Render Distance+](https://modrinth.com/mod/render-distance-plus): hard → partial
- [Beam Be Gone](https://modrinth.com/mod/beam-be-gone): hard → easy
- [Random Loot](https://modrinth.com/mod/randomloot): partial → easy
- [ForceCraft](https://modrinth.com/mod/forcecraft): partial → easy
- [Show My World](https://modrinth.com/mod/show-my-world): hard → partial
- [Better Chunk Borders](https://modrinth.com/mod/better-chunk-borders): easy → partial
- [Proxy Server Updated](https://modrinth.com/mod/proxy-server-updated): easy → hard
- [DeathLog-Fork](https://modrinth.com/mod/deathlog-fork): hard → partial
- [Create Fly: Power Grid (Unofficial Port)](https://modrinth.com/mod/create-fly-power-grid-unofficial-port): partial → hard
- [WraithArmy](https://modrinth.com/mod/wraitharmy): easy → hard
- [Mace Variants](https://modrinth.com/mod/mace-variants): hard → fully portable with Hopper
- [MixinTrace Unofficial-TT-Port](https://modrinth.com/mod/mixintrace-unofficial-tt-port): easy → hard
- [Sniffers Sniffs Delights! (SSD) (A Farmer's Delight Add-on)](https://modrinth.com/mod/sniffers-sniffs-delights): hard → partial
- [More Nuke TNT](https://modrinth.com/mod/more-nuke-tnt): hard → error
- [ToLaserBlade](https://modrinth.com/mod/tolaserblade): partial → easy
- [Attributification [Attribute Unification]](https://modrinth.com/mod/attributification): hard → easy
- [FishyAddons](https://modrinth.com/mod/fishyaddons): partial → easy
- [Modern Minecarts](https://modrinth.com/mod/modern-minecarts): partial → easy
- [Music Player](https://modrinth.com/mod/custom-music-player): hard → partial
- [Craftable Items MOD](https://modrinth.com/mod/craftable-items-mod): hard → fully portable with Hopper
- [Offline Mode Fix](https://modrinth.com/mod/offline-mode-fix): easy → partial
- [Defensive Measures Mod](https://modrinth.com/mod/defensive-measures): partial → easy
- [peterwolf's Splinecart](https://modrinth.com/mod/pw_splinecart): easy → hard
- [World Stripper](https://modrinth.com/mod/world-stripper): partial → hard
- [QuickBinds](https://modrinth.com/mod/quickbinds): partial → easy
- [Space Cube](https://modrinth.com/mod/spacecube): hard → error
- [No First-Person Potion Particles](https://modrinth.com/mod/no-first-person-potion-particles): easy → partial
- [SimpleMainMenu Lib](https://modrinth.com/mod/smm-lib): partial → easy
- [Amethyst Equipment](https://modrinth.com/mod/fantazs-amethyst-equipment): hard → fully portable with Hopper
- [ShareEnderChest](https://modrinth.com/mod/share-ender-chest): easy → partial
- [Floralis](https://modrinth.com/mod/floralis): partial → easy
- [More Affordable Than Ever - Never Too Expensive](https://modrinth.com/mod/more-affordable-than-ever): partial → easy
- [Worldgen Devtools](https://modrinth.com/mod/worldgen-devtools): partial → hard
- [GUI Scale Keys](https://modrinth.com/mod/guiscalekeys): partial → easy
- [Useful Ores](https://modrinth.com/mod/useful-ores): partial → easy
- [Mob Flow Utilities](https://modrinth.com/mod/mob-flow-utilities): easy → partial
- [Grab Villager](https://modrinth.com/mod/grabvillager): easy → hard
- [Vanilla Gun Mod](https://modrinth.com/mod/vanilla-guns-mod): partial → easy
- [Vanilla Paxels](https://modrinth.com/mod/vanilla-paxels): hard → fully portable with Hopper
- [Simple Pocket Machines](https://modrinth.com/mod/pocketmachines): partial → easy
- [Blockify](https://modrinth.com/mod/blockify): partial → easy
- [No Attack Cooldown](https://modrinth.com/mod/no-attack-cooldown): easy → hard
- [Physics Swapping](https://modrinth.com/mod/physics-swapping): hard → easy
- [Tree Axes By Juix](https://modrinth.com/mod/tree-axes-by-juix): hard → partial
- [FancyLoot](https://modrinth.com/mod/fancyloot): hard → error
- [Optis](https://modrinth.com/mod/optis): partial → easy
- [MapStitch](https://modrinth.com/mod/mapstitch): hard → partial
- [TooltipToggles](https://modrinth.com/mod/tooltiptoggles): easy → partial
- [Camo Creepers](https://modrinth.com/mod/camo-creepers): partial → easy
- [Curiosities!](https://modrinth.com/mod/pbcuriosities): partial → hard
- [Lunge Launch](https://modrinth.com/mod/lunge-launch): easy → partial
- [Villager Reroll](https://modrinth.com/mod/villager-reroll): partial → easy
- [Only Zombies Spawn](https://modrinth.com/mod/only-zombies-spawn): partial → easy
- [Chroma Key - Green Screen](https://modrinth.com/mod/chromakey-green-screen): hard → fully portable with Hopper
- [Warden Slayer Enchantment](https://modrinth.com/mod/wardenslayerenchantment): hard → fully portable with Hopper
- [Better Snowy Leaves](https://modrinth.com/mod/better-snowy-leaves): easy → partial
- [Spectator Freecam](https://modrinth.com/mod/spectator-freecam): easy → partial
- [Halfbright](https://modrinth.com/mod/halfbright): hard → partial
- [PulseNet](https://modrinth.com/mod/pulsenet): partial → hard
- [Between Tools](https://modrinth.com/mod/between-tools): hard → error
- [CraftCoreLIB](https://modrinth.com/mod/craftcorelib): partial → easy
- [ProxLib](https://modrinth.com/mod/proxlib): partial → easy
- [Ambient Camera](https://modrinth.com/mod/ambient-camera): hard → easy
- [Lazyboy's No Fire Spread](https://modrinth.com/mod/lazyboys-no-fire-spread): hard → fully portable with Hopper
- [VillagerXP](https://modrinth.com/mod/villagerxp): partial → easy
- [StorageBox for Fabric](https://modrinth.com/mod/storagebox-fabric): easy → partial
- [Option Focus Fix](https://modrinth.com/mod/option-focus-fix): easy → hard
- [MCPFabric](https://modrinth.com/mod/mcpfabric): hard → easy
- [Gunpowder Crafting](https://modrinth.com/mod/gunpowder-crafting): hard → fully portable with Hopper
- [Client Carts](https://modrinth.com/mod/clientcarts): partial → easy
- [Mar Mar's Enhanced Ore Variety](https://modrinth.com/mod/mar-mars-enhanced-ore-variety): partial → easy
- [Durability Tooltip](https://modrinth.com/mod/durability_tooltip): easy → partial
- [GamemodeOverhaul](https://modrinth.com/mod/gamemodeoverhaul): partial → easy
- [Villager Coin](https://modrinth.com/mod/villagercoin): partial → hard
- [Minecraft: Ragebait Edition (AMTJMTGMA)](https://modrinth.com/mod/amtjmtgma): partial → hard
- [Couplings Revamped](https://modrinth.com/mod/couplings-revamped): partial → easy
- [Threateningly Mobs Continued](https://modrinth.com/mod/threateningly-mobs-continued): partial → easy
- [Animal Info](https://modrinth.com/mod/animal-info): partial → easy
- [Grafted Creaking](https://modrinth.com/mod/grafted-creaking): hard → partial
- [I Editor](https://modrinth.com/mod/i-editor): hard → fully portable with Hopper
- [Chunk Editor - MCA-Selector](https://modrinth.com/mod/mca-selector): partial → hard
- [BetterEndCities](https://modrinth.com/mod/betterendcities): hard → fully portable with Hopper
- [Health Indicators Fairplay](https://modrinth.com/mod/health-indicators-fairplay): partial → easy
- [Don't Hide The Tooltip](https://modrinth.com/mod/donthidethetooltip): easy → hard
- [Chunk Animator Plus](https://modrinth.com/mod/chunk-animator-plus): partial → easy
- [Netherited](https://modrinth.com/mod/netherited-fireproof): easy → partial
- [Multi Line Action Bar](https://modrinth.com/mod/multi-line-action-bar): partial → easy
- [KeepThatInventoryOpen](https://modrinth.com/mod/keepthatinventoryopen): partial → easy
- [SleepCycle](https://modrinth.com/mod/sleepcycle): partial → easy
- [Pickup HUD](https://modrinth.com/mod/pickup-hud): hard → easy
- [ServerPingFixer](https://modrinth.com/mod/pingfixer): hard → partial
- [Hendrix's Better Spring to Life](https://modrinth.com/mod/hendrixs-better-spring-to-life): partial → easy
- [Snowy Weaponry](https://modrinth.com/mod/snowy-weaponry): partial → easy
- [Ancient Artifacts](https://modrinth.com/mod/ancient_artifacts): partial → hard
- [WebGUI](https://modrinth.com/mod/webgui): hard → partial
- [Anime Run](https://modrinth.com/mod/anime-run): easy → partial
- [Mob Heads: Powers](https://modrinth.com/mod/mob-heads-powers): hard → fully portable with Hopper
- [Selective Mining](https://modrinth.com/mod/selective-mining): easy → partial
- [View Model Customizer (Animations)](https://modrinth.com/mod/viewmodel-customizer): hard → easy
- [Lazyboy's No Global Sounds](https://modrinth.com/mod/lazyboys-no-global-sounds): hard → fully portable with Hopper
- [Water In Nether](https://modrinth.com/mod/water-in-nether): hard → partial
- [Visible Entities](https://modrinth.com/mod/visible-entities): partial → easy
- [XaeroNav](https://modrinth.com/mod/xaeronav): hard → partial
- [More Redstone Torches](https://modrinth.com/mod/redstone-torch-update): hard → fully portable with Hopper
- [Flight Speed Changer](https://modrinth.com/mod/flight-speed-changer): hard → error
- [Survival Instinct Skills](https://modrinth.com/mod/survival-instinct-skills): hard → partial
- [Eat Bottle](https://modrinth.com/mod/eat-bottle): easy → partial
- [One in the Chamber [MTS/IV] Quick and Powerful Guns!](https://modrinth.com/mod/one-in-the-chamber): hard → partial
- [Datapack Downloader (fork)](https://modrinth.com/mod/datapack-downloader-fork): partial → easy
- [Instrumental Mobs](https://modrinth.com/mod/instrumental-mobs): partial → easy
- [-FakePlayer-](https://modrinth.com/mod/fakeplayer-jfyx2025): partial → hard
- [Pride Craft](https://modrinth.com/mod/pride-craft): partial → easy
- [OptiPlus-Crystal](https://modrinth.com/mod/optipluscrystal): hard → partial
- [Not Enough Pages](https://modrinth.com/mod/not-enough-pages): hard → partial
- [Textualizer](https://modrinth.com/mod/textualizer): hard → partial
- [[FOER] FishOnMC Extras R](https://modrinth.com/mod/fishonmc-extras-r): partial → hard
- [Colorful Lighting](https://modrinth.com/mod/colorful-lighting): partial → hard
- [Better Trialchamber Loot](https://modrinth.com/mod/better-trialchamber-loot): hard → fully portable with Hopper
- [Minimal Status Effect Timer](https://modrinth.com/mod/minimal-effect-timer): easy → partial
- [Imprint](https://modrinth.com/mod/imprint): easy → partial
- [Mining Fatigue 3 Fix](https://modrinth.com/mod/mf3f): easy → partial
- [Hurl: Throwable Maces](https://modrinth.com/mod/hurl): easy → partial
- [1.20 New Panorama](https://modrinth.com/mod/1.20-new-panorama): hard → fully portable with Hopper
- [Locator Border](https://modrinth.com/mod/locator-border): partial → easy
- [HighTide's Hypixel SkyBlock Commands](https://modrinth.com/mod/htsbcommands): partial → easy
- [EarthMC Map Addon](https://modrinth.com/mod/emcmap-addon): hard → partial
- [VerseCraft](https://modrinth.com/mod/versecraft): partial → hard
- [Wallet](https://modrinth.com/mod/wallet): partial → easy
- [Ancestral Archetypes](https://modrinth.com/mod/ancestral-archetypes): partial → hard
- [Ok Zoomer Addon: Spyglass Trinket Slot](https://modrinth.com/mod/spyglass-trinket-slot): hard → partial
- [Chest Boat Patch](https://modrinth.com/mod/chest-boat-patch): partial → easy
- [Fog Toggle](https://modrinth.com/mod/nether-fog-removed): partial → easy
- [Zombie horde](https://modrinth.com/mod/zombie-horde-mod): easy → partial
- [ServerLens](https://modrinth.com/mod/serverlens): partial → hard
- [Simple Structures: Mushroom Fields](https://modrinth.com/mod/simplestructure-mushroom-fields): hard → fully portable with Hopper
- [Stamina!](https://modrinth.com/mod/stamina): hard → fully portable with Hopper
- [Apollo the Parrot · Talking parrots](https://modrinth.com/mod/apollo-the-parrot): easy → partial
- [DonutPlus](https://modrinth.com/mod/donutplus): hard → error
- [Simple Gunpowder](https://modrinth.com/mod/simple-gunpowder): partial → easy
- [Block Counter](https://modrinth.com/mod/block-counter): hard → partial
- [McPvP.com Tier Tagger](https://modrinth.com/mod/mcpvp.com-tier-tagger): hard → error
- [Real Filing Reborn](https://modrinth.com/mod/real-filing-reborn-cabinet-based-item-storage): partial → easy
- [Lucky Break](https://modrinth.com/mod/lucky-break): partial → easy
- [Ancient Debris Tweak(NEED JSON THINGS)](https://modrinth.com/mod/ancient-debris-tweak): hard → partial
- [SitLog](https://modrinth.com/mod/sitlog): partial → easy
- [Assorted Decor](https://modrinth.com/mod/assorted-decor): partial → hard
- [Chunky McChunkFace](https://modrinth.com/mod/chunky-mcchunkface): partial → easy
- [tweak mouse sensitivity](https://modrinth.com/mod/tweak-mouse-sensitivity): partial → easy
- [Dimension Follow](https://modrinth.com/mod/dimension-follow): partial → easy
- [Chalk: Chars](https://modrinth.com/mod/chalk-chars): hard → partial
- [Old Donut SMP Scoreboard](https://modrinth.com/mod/old-donut-smp-scoreboard): easy → partial
- [Better Slabs](https://modrinth.com/mod/better-slabs): easy → partial
- [Voluminous Energy](https://modrinth.com/mod/voluminous_energy): partial → easy
- [MenuKit](https://modrinth.com/mod/menukit): hard → partial
- [Small Stairs Updated](https://modrinth.com/mod/small-stairs119): hard → error
- [Metallics](https://modrinth.com/mod/metallics): partial → easy
- [Ticks](https://modrinth.com/mod/ticks): partial → easy
- [Dark Sky](https://modrinth.com/mod/dark-sky): easy → partial
- [Enhanced Overlay](https://modrinth.com/mod/enhanced-overlay): partial → easy
- [One in 2000 Skeleton](https://modrinth.com/mod/skeleton-running): hard → easy
- [Catppuccin Theme Addon](https://modrinth.com/mod/catppuccin-theme-addon): hard → partial
- [Smart NPC [Fabric & Forge & NeoForge]](https://modrinth.com/mod/smart-npc): partial → hard
- [Elytra Cancel](https://modrinth.com/mod/elytra-cancel): easy → partial
- [Aspects: Reclaimed](https://modrinth.com/mod/corrupted-aspects-reclaimed): hard → partial
- [SeedMapper-CevAPI](https://modrinth.com/mod/seedmapper-cevapi): hard → partial
- [ReMonitor](https://modrinth.com/mod/remonitor): partial → easy
- [Roses](https://modrinth.com/mod/roses-fabric): partial → easy
- [Auto GUI Scale](https://modrinth.com/mod/auto-gui-scale): easy → partial
- [Combat Hitboxes: Players Only](https://modrinth.com/mod/combat-hitboxes-players-only): easy → partial
- [cat ears & meows](https://modrinth.com/mod/cat-ears-n-meows): partial → easy
- [Affogato Core](https://modrinth.com/mod/affogato-core): partial → hard
- [Simple Auto Sprint](https://modrinth.com/mod/simple-auto-sprint): easy → partial
- [Locator Bar Removed](https://modrinth.com/mod/locator-bar-removed): hard → fully portable with Hopper
- [Animated Logo](https://modrinth.com/mod/animated-logo): hard → error
- [Nameplate Line of Sight](https://modrinth.com/mod/nameplate-line-of-sight): easy → partial
- [Useless Upgrade Template](https://modrinth.com/mod/uselessupgradetemplate): hard → fully portable with Hopper
- [The Nether Reactor](https://modrinth.com/mod/nether-reactor): hard → fully portable with Hopper
- [Modern Morph](https://modrinth.com/mod/modern-morph): partial → hard
- [TheZenithSword](https://modrinth.com/mod/thezenithsword): partial → hard
- [Hide HUD in Third-Person View](https://modrinth.com/mod/hide-hud-third-person): easy → partial
- [habitable end mod](https://modrinth.com/mod/habitable-end-mod): partial → hard
- [Real Working Villagers](https://modrinth.com/mod/real-working-villagers): easy → partial
- [ClientCommands](https://modrinth.com/mod/clientcommands): partial → easy
- [The Lead Age](https://modrinth.com/mod/the-lead-age): partial → hard
- [Combind](https://modrinth.com/mod/combind): easy → partial
- [HerosGotMotion](https://modrinth.com/mod/herosgotmotion): easy → hard
- [CISTierTagger](https://modrinth.com/mod/cistiertagger): partial → easy
- [Bygone Fortress Plus](https://modrinth.com/mod/bygone-fortress): partial → easy
- [ChattingEnthusiast](https://modrinth.com/mod/chattingenthusiast): easy → partial
- [Enchantment Calculator](https://modrinth.com/mod/enchantment-calculator): partial → easy
- [fabric Force Lowercase](https://modrinth.com/mod/fabricforcelowercase): easy → hard
- [TrulyRandom](https://modrinth.com/mod/trulyrandom): partial → hard
- [Cheats+](https://modrinth.com/mod/cheats-plus): hard → error
- [FranceTiersTagger](https://modrinth.com/mod/francetierstagger): can't port (license) → easy
- [Yori3o's Relics 'n Jewelry](https://modrinth.com/mod/yori3os-relics): partial → hard
- [Damage Vignette](https://modrinth.com/mod/zenxarch-damage-vignette): easy → partial
- [Config Search](https://modrinth.com/mod/config-search): partial → easy
- [ReFabrishot](https://modrinth.com/mod/refabrishot): hard → partial
- [Unionized Villagers](https://modrinth.com/mod/unionized-villagers): partial → easy
- [Borderless](https://modrinth.com/mod/borderless-client): easy → hard
- [Archive World Downloader](https://modrinth.com/mod/wdl): partial → hard
- [CubesideMod](https://modrinth.com/mod/cubesidemod): partial → hard
- [F34](https://modrinth.com/mod/f34): hard → easy
- [Deep Dark Dimension](https://modrinth.com/mod/deep-dark-dimensions): hard → partial
- [Power Screenshot](https://modrinth.com/mod/panoramic-screenshot): hard → easy
- [The End Update](https://modrinth.com/mod/ritro-the-end-update): partial → hard
- [CatoAPI](https://modrinth.com/mod/catoapi): hard → easy
- [Re-Retro Damage Indicators](https://modrinth.com/mod/re-retro-damage-indicators): easy → partial
- [Centered Inventory](https://modrinth.com/mod/centered-inventory): easy → partial
- [TorchOK](https://modrinth.com/mod/torchok): partial → easy
- [Straw Bed Backport](https://modrinth.com/mod/straw-bed-backport): partial → easy
- [Leashable Collars (Unofficial Port)](https://modrinth.com/mod/leashable-collars-unofficial-port-filmorae): partial → hard
- [Void dimension](https://modrinth.com/mod/void-dimension-fabric): partial → easy
- [O.F.Device (Ore Farming Device)](https://modrinth.com/mod/o-f-device): partial → easy
- [Refined Flow Analytics](https://modrinth.com/mod/refined-flow-analytics): hard → partial
- [Health Indicators Port](https://modrinth.com/mod/health-indicators-port): partial → easy
- [Better Item Frames](https://modrinth.com/mod/better-invisible-item-frames): hard → partial
- [Expandability](https://modrinth.com/mod/expandability): partial → hard
- [Tired](https://modrinth.com/mod/tired): partial → easy
- [Better HUD widgets](https://modrinth.com/mod/hud-better-widgets): hard → easy
- [Deselect](https://modrinth.com/mod/deselect): partial → easy
- [NightVisionAlways](https://modrinth.com/mod/nightvisionalways): hard → error
- [Wool Pressure Plates](https://modrinth.com/mod/wool-pressure-plates): partial → easy
- [Discount Disable™](https://modrinth.com/mod/discount-disable): easy → hard
- [Map Direction](https://modrinth.com/mod/map-direction): hard → easy
- [more gunpowder (creeper)](https://modrinth.com/mod/more-gunpowder-creeper): hard → fully portable with Hopper
- [InstantBreak](https://modrinth.com/mod/instantbreak): easy → partial
- [Tick Rate Players](https://modrinth.com/mod/tick-rate-players): easy → partial
- [Advanced Fake Player](https://modrinth.com/mod/advanced-fake-player): partial → hard
- [Items Stack](https://modrinth.com/mod/items-stack): partial → hard
- [Better Harnesses](https://modrinth.com/mod/better-harnesses): hard → fully portable with Hopper
- [Analog](https://modrinth.com/mod/simple-analog): easy → partial
- [Handy Shulker](https://modrinth.com/mod/handy-shulker): easy → partial
- [Combustible Depths](https://modrinth.com/mod/combustible-depths): easy → partial
- [TrimEffects](https://modrinth.com/mod/trimeffects): hard → fully portable with Hopper
- [Surface Particles](https://modrinth.com/mod/surface-particles): easy → partial
- [Carpet SDK Additon](https://modrinth.com/mod/carpet-sdk-additon): partial → hard
- [Simple Structures: Nostalgia](https://modrinth.com/mod/simple-structure-nostalgia): hard → fully portable with Hopper
- [No Surface Lava](https://modrinth.com/mod/nosurfacelava): hard → fully portable with Hopper
- [WorldTools-update](https://modrinth.com/mod/worldtools-update): partial → hard
- [Origins Legacy: NeoForged](https://modrinth.com/mod/origins-legacy-neoforged): hard → partial
- [Language Translator](https://modrinth.com/mod/language-translator): partial → easy
- [Enhanced Darkness](https://modrinth.com/mod/enhanced-darkness): hard → easy
- [Do Another Barrel Roll](https://modrinth.com/mod/do-another-barrel-roll): partial → hard
- [Antideath-Carpet-addition](https://modrinth.com/mod/antideath-carpet-addition): hard → partial
- [Carpet Shadow Legacy](https://modrinth.com/mod/carpet-shadow-legacy): partial → hard
- [World Downloader²](https://modrinth.com/mod/worlddownloader): partial → hard
- [Crackt](https://modrinth.com/mod/crackt): easy → partial
- [ItemPickupNotifier](https://modrinth.com/mod/itempickupnotifier): hard → error
- [Latitude](https://modrinth.com/mod/latitude): partial → hard
- [StackUpper](https://modrinth.com/mod/stackupper): partial → hard
- [Eido-Flora ( trees and plants )](https://modrinth.com/mod/4vegetation): partial → easy
- [ViveMonkeCraft](https://modrinth.com/mod/vivemonkecraft): easy → hard
- [Rubiks Cube](https://modrinth.com/mod/rubiks-cube): hard → fully portable with Hopper
- [Bomb Disposal Expert](https://modrinth.com/mod/bde): partial → easy
- [Item Framen't](https://modrinth.com/mod/item-frament): hard → partial
- [Remove Reloading Bar](https://modrinth.com/mod/rrlb): hard → easy
- [No Chat Delay](https://modrinth.com/mod/no-chat-delay): partial → easy
- [MCEndgame](https://modrinth.com/mod/mcendgame): hard → partial
- [Sit and Lay](https://modrinth.com/mod/sit-and-lay): easy → hard
- [Sweet Potato Reborn](https://modrinth.com/mod/spmreborn): partial → easy
- [FPV Freecam](https://modrinth.com/mod/fpv-freecam): easy → hard
- [Auto Login](https://modrinth.com/mod/auto-login): easy → partial
- [CHUD - Hypixel Skyblock](https://modrinth.com/mod/chud): hard → partial
- [Auto-Hide Hotbar](https://modrinth.com/mod/autohidehotbar): partial → easy
- [Fcitx5 Enhancer](https://modrinth.com/mod/fcitx5-enhancer): partial → easy
- [Extrabiomes](https://modrinth.com/mod/extrabiome): partial → hard
- [Graceful Packets](https://modrinth.com/mod/graceful-packets): easy → hard
- [Enchantment Freedom](https://modrinth.com/mod/enchantment-freedom): hard → fully portable with Hopper
- [Flight Affinity](https://modrinth.com/mod/flight-affinity): easy → partial
- [RarityGlow](https://modrinth.com/mod/rarityglow): easy → partial
- [Heavy Spear](https://modrinth.com/mod/heavy-spear-lying-ice): easy → partial
- [Crash Guard: Client Recovery](https://modrinth.com/mod/crash-guard-client-recovery): easy → partial
- [Colored Lightning](https://modrinth.com/mod/colored-lightning): hard → partial
- [Shut The Noise Up!](https://modrinth.com/mod/shut-the-noise-up): easy → partial
- [LocalizedWeather](https://modrinth.com/mod/localizedweather): partial → easy
- [Yori3o's Grappling Hooks & Enderite CJ Edition](https://modrinth.com/mod/yori3os-grappling-hooks-enderite-addon): hard → partial
- [Laseredstone](https://modrinth.com/mod/laseredstone): partial → easy
- [Anti Chunkbans](https://modrinth.com/mod/anti-chunkbans): partial → hard
- [Radial Hot Bar](https://modrinth.com/mod/radial-hot-bar): easy → partial
- [Uncraftable No More](https://modrinth.com/mod/uncraftable-no-more): hard → fully portable with Hopper
- [World Playtime](https://modrinth.com/mod/world-playtime): partial → easy
- [Aspects: Filcher's Limbo](https://modrinth.com/mod/corrupted-aspects-filchers-limbo): hard → partial
- [Magical Foods Pack](https://modrinth.com/mod/magicalfoods): hard → fully portable with Hopper
- [Assorted Discoveries](https://modrinth.com/mod/assorted-discoveries): partial → easy
- [LimaCore](https://modrinth.com/mod/limacore): hard → easy
- [Automatic Potion Restocker](https://modrinth.com/mod/automatic-potion-restocker): easy → partial
- [Structure Voidable](https://modrinth.com/mod/structurevoidable): partial → easy
- [WynnStacks](https://modrinth.com/mod/wynnstacks): hard → error
- [viafabricplus-bedrock](https://modrinth.com/mod/viafabricplus-bedrock): partial → hard
- [Extended Beacon Range](https://modrinth.com/mod/extended-beacon-range): partial → easy
- [No Scaffolding Down](https://modrinth.com/mod/no-scaffolding-down): partial → easy
- [FastPipes](https://modrinth.com/mod/fast-pipes): partial → easy
- [Breakable Blocks](https://modrinth.com/mod/breakable-blocks): easy → partial
- [SmoothMenu Reloaded](https://modrinth.com/mod/smoothmenu): hard → partial
- [Ordinary Crook](https://modrinth.com/mod/ordinary-crook): hard → error
- [AcroWield - Dual Wield, Sneak Shield, Parry, Dodge & More](https://modrinth.com/mod/acrowield): partial → easy
- [Slime Buckets](https://modrinth.com/mod/slime-buckets): partial → easy
- [Diorama Maps](https://modrinth.com/mod/diorama-maps): partial → easy
- [Zombie Outbreak](https://modrinth.com/mod/zombie-outbreak): partial → easy
- [Teleporters By Juix](https://modrinth.com/mod/teleporters-by-juix): hard → partial
- [Just Block Shapes](https://modrinth.com/mod/just-block-shapes): easy → partial
- [Did I Get Robbed?](https://modrinth.com/mod/didigetrobbed): easy → hard
- [Prygin's Weapons](https://modrinth.com/mod/prygins-weapons): hard → partial
- [Chowder Express](https://modrinth.com/mod/chowder-express): partial → hard
- [Simple Trash Slot](https://modrinth.com/mod/simple-trash-slot): partial → easy
- [More Cloud Layers](https://modrinth.com/mod/more-cloud-layers): partial → hard
- [Colorful Skies](https://modrinth.com/mod/colorful-skies): hard → easy
- [Fontrast [Text Customization]](https://modrinth.com/mod/fontrast): partial → hard
- [Monsters in the Closet Reborn](https://modrinth.com/mod/monsters-in-the-closet-reborn): partial → easy
- [Lead Break Alert](https://modrinth.com/mod/lead-break-alert): partial → easy
- [Twitch Chat Bridge](https://modrinth.com/mod/twitch-chat-bridge): partial → hard
- [Game Rules](https://modrinth.com/mod/game-rules): partial → easy
- [ClickThroug](https://modrinth.com/mod/clickthroug): hard → error
- [Instant TNT](https://modrinth.com/mod/instant-tnt): hard → fully portable with Hopper
- [Half-Life Menu](https://modrinth.com/mod/halflifemenu): partial → easy
- [Auto Disconnect](https://modrinth.com/mod/auto-disconnect): partial → easy
- [Superflat Plus](https://modrinth.com/mod/superflat-plus-a5ho9999): partial → hard
- [Beds Don't Explode](https://modrinth.com/mod/beds-dont-explode): partial → easy
- [Maglev](https://modrinth.com/mod/maglev): partial → easy
- [Vanilla Expanded: Gadgets](https://modrinth.com/mod/vanilla-expanded-gadgets): hard → fully portable with Hopper
- [Item Finder](https://modrinth.com/mod/item_finder): partial → hard
- [Gedrite Mod](https://modrinth.com/mod/gedrite-mod): partial → easy
- [BetterFishing](https://modrinth.com/mod/betterfishing): easy → partial
- [UCUtils](https://modrinth.com/mod/ucutils): hard → partial
- [Ender Cane](https://modrinth.com/mod/ender-cane): hard → error
- [Quacky's Better Keybinds](https://modrinth.com/mod/quackys-better-keybinds): hard → error
- [Toggleable Pie Chart](https://modrinth.com/mod/toggleablepiechart): partial → hard
- [Kaffee's Dual Ride (Updated)](https://modrinth.com/mod/kaffees_dual_ride_-updated): partial → easy
- [ControlifyEnhanced](https://modrinth.com/mod/controlifyenhanced): hard → error
- [reconfigure](https://modrinth.com/mod/reconfigure): partial → easy
- [Zombification](https://modrinth.com/mod/zombification): partial → easy
- [Item Blocker](https://modrinth.com/mod/item-blocker): partial → hard
- [CamHeads](https://modrinth.com/mod/camera-head): hard → partial
- [ArmorVisibility](https://modrinth.com/mod/armorvisibility): partial → easy
- [Adrift](https://modrinth.com/mod/adrift-sb): hard → partial
- [Anvil on a Stick](https://modrinth.com/mod/anvil-on-a-stick-dp): hard → fully portable with Hopper
- [DeepNull Reforged (DankNull) [NeoForge/Fabric]](https://modrinth.com/mod/deepnull-reforged): hard → partial
- [WEGui](https://modrinth.com/mod/wegui): hard → partial
- [Crosshair Addons But Centered](https://modrinth.com/mod/crosshair-addons-but-centered): hard → partial
- [Scroll2Key](https://modrinth.com/mod/scroll2key): easy → partial
- [Emote](https://modrinth.com/mod/emote): partial → hard
- [Let Me Click And Send for Server](https://modrinth.com/mod/let-me-click-and-send-for-server): partial → easy
- [Banner Capes](https://modrinth.com/mod/banner-capes-reforged): partial → easy
- [TNT Slimes](https://modrinth.com/mod/tnt-slimes): partial → easy
- [Tread Lightly](https://modrinth.com/mod/tread-lightly-aspctt): easy → hard
- [Everything Japanese](https://modrinth.com/mod/everything-japanese): partial → hard
- [Villager Ordinance](https://modrinth.com/mod/villager-ordinance): partial → easy
- [AutoMeow](https://modrinth.com/mod/automeow): hard → partial
- [Network Protocol Error](https://modrinth.com/mod/network-protocol-error): easy → hard
- [Show map Id](https://modrinth.com/mod/show-map-id): partial → easy
- [Radial Offhand](https://modrinth.com/mod/radial-offhand): easy → partial
- [Vibranium](https://modrinth.com/mod/vibranium): partial → easy
- [Villager Trading Predictor](https://modrinth.com/mod/villager-trading-predictor): partial → easy
- [DAG Mod](https://modrinth.com/mod/dag-mod): partial → easy
- [Battle Music](https://modrinth.com/mod/battle-music): partial → hard
- [Forged Lead](https://modrinth.com/mod/forged-lead): partial → hard
- [Jesus' Totem](https://modrinth.com/mod/godly-totem): partial → easy
- [SafeCrystal](https://modrinth.com/mod/safecrystals): easy → partial
- [Steam 'n' Rails Fly](https://modrinth.com/mod/steam-n-rails-fly): partial → hard
- [Phantoms in the End](https://modrinth.com/mod/phantoms-in-the-end): partial → easy
- [Easy Log Stripper](https://modrinth.com/mod/easy-log-stripper): partial → easy
- [Iron Signs](https://modrinth.com/mod/ironsigns): partial → easy
- [APEx - A Proper Equipment expansion](https://modrinth.com/mod/apex-a-proper-equipment-expansion): partial → easy
- [Inventory Size Attributes](https://modrinth.com/mod/inventory-size-attributes): hard → partial
- [Xerca's Kitchen](https://modrinth.com/mod/xercas-kitchen): easy → partial
- [Friendly Fire](https://modrinth.com/mod/friendly-fire-better): easy → partial
- [Endless Stacks](https://modrinth.com/mod/endless-stacks): partial → hard
- [Kxffies TP](https://modrinth.com/mod/kxffies-tp): hard → error
- [CritTweaks](https://modrinth.com/mod/crittweaks): easy → partial
- [Ryan'sRenderingLib](https://modrinth.com/mod/ryansrenderingkit): hard → easy
- [Fireballs by Juix](https://modrinth.com/mod/fireballs-by-juix): hard → partial
- [CTMLib](https://modrinth.com/mod/ctmlib): partial → easy
- [MineVegas Casino](https://modrinth.com/mod/minevegas-casino): easy → partial
- [Simple Gravel Ores](https://modrinth.com/mod/simple-gravel-ores): hard → partial
- [Legacy Itemmodels](https://modrinth.com/mod/legacyitemmodels): partial → easy
- [Assorted World](https://modrinth.com/mod/assorted-world): partial → hard
- [IrisRenderFix](https://modrinth.com/mod/irisrenderfix): hard → partial
- [Coal Nuggets](https://modrinth.com/mod/coal-nuggets): easy → partial
- [unlimitedVault](https://modrinth.com/mod/unlimitedvault): hard → partial
- [speraim](https://modrinth.com/mod/speraim): easy → partial
- [Handy Trader](https://modrinth.com/mod/handy-trader): partial → easy
- [Invasion-Mod (Fork)](https://modrinth.com/mod/invasion-mod-unofficial): partial → hard
- [Better menu buttons](https://modrinth.com/mod/better-menu-buttons): partial → easy
- [splashwrap](https://modrinth.com/mod/splashwrap): easy → partial
- [Hardcore Revive+](https://modrinth.com/mod/hardcore-revive-plus-continued): hard → fully portable with Hopper
- [Better Spawner](https://modrinth.com/mod/better-spawner): hard → error
- [The Wax gourd](https://modrinth.com/mod/the-wax-gourd): partial → easy
- [The Little Guys](https://modrinth.com/mod/the-little-guys): easy → hard
- [Atomics Client](https://modrinth.com/mod/atomics-client): partial → easy
- [Easier Netherite](https://modrinth.com/mod/easiernetherite-mod): easy → partial
- [Nora's Rail Optimization](https://modrinth.com/mod/nora-rail-optimization): easy → partial
- [Handy Bookshelf](https://modrinth.com/mod/handy-bookshelf): easy → partial
- [Trade Reset](https://modrinth.com/mod/tradereset-by-holmityd): partial → easy
- [Tsunderify](https://modrinth.com/mod/tsunderify): easy → partial
- [Storage Tracker](https://modrinth.com/mod/storage-tracker): partial → hard
- [Wooly Trees](https://modrinth.com/mod/wooly-trees): partial → easy
- [PlayerControl++](https://modrinth.com/mod/playercontrol-plus-plus): hard → partial
- [Duck Mod](https://modrinth.com/mod/mcduckmod): partial → hard
- [ForceExitOnShutdown](https://modrinth.com/mod/forceexitonshutdown): partial → hard
- [Invisible Item Frame](https://modrinth.com/mod/invisible-item-frame-recipe): hard → fully portable with Hopper
- [No Infinite Effects in Hud](https://modrinth.com/mod/nieih): easy → partial
- [No Structure Overlap](https://modrinth.com/mod/no-structure-overlap): easy → partial
- [GiveMeSomeLight](https://modrinth.com/mod/givemesomelight): easy → hard
- [Chunklocked](https://modrinth.com/mod/chunk-locked): hard → easy
- [Packet Exception Logger](https://modrinth.com/mod/packet-exception-logger): hard → error
- [Stonks](https://modrinth.com/mod/stonks): partial → easy
- [No Hat For Da Ground](https://modrinth.com/mod/no-hat-for-da-ground): partial → easy
- [Roleplayer's Atlas](https://modrinth.com/mod/roleplayers-atlas): hard → partial
- [PingLess Attack Indicator](https://modrinth.com/mod/pingless-attack-indicator): easy → partial
- [Photography Redeveloped](https://modrinth.com/mod/photography-redeveloped): hard → easy
- [Ageratum](https://modrinth.com/mod/ageratum): partial → hard
- [Horsing Around](https://modrinth.com/mod/horsing-around): easy → partial
- [Modest flint overhaul](https://modrinth.com/mod/modest-flint-overhaul): partial → easy
- [No Border](https://modrinth.com/mod/no-border): hard → partial
- [Spear+CombatHitboxes](https://modrinth.com/mod/spear-plus-combat-hitboxes): partial → easy
- [You Must Have The Rain](https://modrinth.com/mod/you-must-have-the-rain): hard → easy
- [Stack Size Fix](https://modrinth.com/mod/stacksizefix): easy → partial
- [Old Debug Screen](https://modrinth.com/mod/old-debug-screen): hard → partial
- [CommandFallingBlock](https://modrinth.com/mod/commandfallingblock): partial → easy
- [Client-side Custom Music Disc Fix](https://modrinth.com/mod/client-side-custom-music-disc-fix): partial → easy
- [Classic Gamerule](https://modrinth.com/mod/classic-gamerule): partial → easy
- [Bodycam](https://modrinth.com/mod/bodycam-mod): partial → easy
- [JUST SHOW ME MY MAP!](https://modrinth.com/mod/jsmmm): easy → partial
- [Skyblock Ultima Tools](https://modrinth.com/mod/skyblock-ultima-tools): partial → easy
- [No Too Expensive Anvil](https://modrinth.com/mod/no-too-expensive-anvil): hard → partial
- [Pixel Carpet](https://modrinth.com/mod/pixel-carpet): partial → hard
- [Orbit](https://modrinth.com/mod/orbit-key): hard → partial
- [Resource Pandas](https://modrinth.com/mod/resource-pandas): partial → easy
- [EasierCrafting updated](https://modrinth.com/mod/easiercrafting-updated): partial → easy
- [Mob Numerical Indicator](https://modrinth.com/mod/mob-numerical-indicator): partial → hard
- [Effectification [Effect Unification]](https://modrinth.com/mod/effectification): hard → easy
- [Warudo Downloader](https://modrinth.com/mod/warudo-downloader): partial → hard
- [BBL Colors](https://modrinth.com/mod/bbl-colors): partial → hard
- [Sculk Redstone Components](https://modrinth.com/mod/sculkredstonecomponents): partial → easy
- [CBW Chili Peppers and Foods](https://modrinth.com/mod/cbw-chili-peppers-and-foods): partial → easy
- [Eclipse](https://modrinth.com/mod/eclipse_client): hard → easy
- [Oraclium](https://modrinth.com/mod/oraclium): partial → easy
- [Isle of Berk: Fabric Port](https://modrinth.com/mod/isle-of-berk-fabric-port): partial → hard
- [Fishing Indicators](https://modrinth.com/mod/fishing-indicators): partial → easy
- [Cubic Turret](https://modrinth.com/mod/cubicturret): hard → error
- [Diamond Glass](https://modrinth.com/mod/diamond-glass): partial → easy
- [Necromancers Shadow](https://modrinth.com/mod/necromancers-shadow): partial → easy
- [PeterWolfs Boats & Ships](https://modrinth.com/mod/peterwolfs-boats-ships): partial → hard
- [Excavators by Juix](https://modrinth.com/mod/excavators-by-juix): hard → partial
- [Roomopolis](https://modrinth.com/mod/roomopolis): partial → hard
- [Blindspot](https://modrinth.com/mod/blindspot): partial → hard
- [Horse Powered](https://modrinth.com/mod/horse-powered): partial → hard
- [Simple Resourcepack Downloader](https://modrinth.com/mod/simple-resourcepack-downloader): easy → hard
- [Death Logger](https://modrinth.com/mod/death-logger): hard → partial
- [Wisp Minigames](https://modrinth.com/mod/wisp-minigames): hard → easy
- [Streamer Mode](https://modrinth.com/mod/streaming): partial → easy
- [AutoSwap](https://modrinth.com/mod/autoswap-qol): hard → easy
- [IDELogin](https://modrinth.com/mod/idelogin): hard → error
- [Animated GUI](https://modrinth.com/mod/animated-gui): easy → partial
- [Distance Travel](https://modrinth.com/mod/distance-travel): partial → easy
- [AutoSprint Mod](https://modrinth.com/mod/autosprint-mod): hard → partial
- [AhhPvP](https://modrinth.com/mod/ahh-pvp): partial → hard
- [Retrial Key](https://modrinth.com/mod/retrial-key): partial → easy
- [Cape randomizer](https://modrinth.com/mod/cape-randomizer): partial → easy
- [Villager Trade Tweaks](https://modrinth.com/mod/villager-trade-tweaks): partial → easy
- [Hardcore winter](https://modrinth.com/mod/hardcore-winter): partial → easy
- [StrippingToggle](https://modrinth.com/mod/strippingtoggle): easy → partial
- [Titan](https://modrinth.com/mod/titan): hard → partial
- [Item Use Delay Fixer](https://modrinth.com/mod/item-use-delay-fixer): partial → hard
- [Transparent Window](https://modrinth.com/mod/transparent-window): partial → hard
- [Origins: Giant and dwarf](https://modrinth.com/mod/origins-giant-and-dwarf): hard → partial
- [Bigger Boats](https://modrinth.com/mod/bigger-boats): partial → hard
- [Modifier Keybinds](https://modrinth.com/mod/modifier-keybinds): easy → partial
- [Elytra Table Enchantment](https://modrinth.com/mod/elytra-table-enchantment): easy → partial
- [Emerald Isle Flora](https://modrinth.com/mod/emerald-isle-flora): partial → easy
- [Xaero's Biome Filter](https://modrinth.com/mod/xaeros-biome-filter): hard → partial
- [FilloaxLib](https://modrinth.com/mod/filloaxlib): partial → hard
- [Double Ender Chest](https://modrinth.com/mod/real-double-ender-chest): partial → easy
- [Client Functions](https://modrinth.com/mod/clientfunctions): partial → easy
- [Flashback Recording To World](https://modrinth.com/mod/fbr-to-world): partial → hard
- [Pale](https://modrinth.com/mod/pale-mod): easy → partial
- [YANDO's Vorpal Enchantment](https://modrinth.com/mod/vorpal_enchantment): partial → easy
- [PVP helper](https://modrinth.com/mod/pvp-helper): partial → easy
- [PartialIdAutocomplete](https://modrinth.com/mod/partialidautocomplete): partial → easy
- [Fishbone Trehalose](https://modrinth.com/mod/fishbone-trehalose): hard → partial
- [Productive Slimes 2](https://modrinth.com/mod/productive-slimes): partial → hard
- [Hudifyy](https://modrinth.com/mod/hudifyy): partial → easy
- [Graveless](https://modrinth.com/mod/graveless): partial → hard
- [Persistent Options](https://modrinth.com/mod/persistent-options): partial → easy
- [AntiFreeze](https://modrinth.com/mod/anti-freeze): easy → partial
- [Actually Useful Smithing Table](https://modrinth.com/mod/actually-useful-smithing-table): partial → easy
- [Modern Foundry](https://modrinth.com/mod/modern-foundry): partial → hard
- [Harou's Netherite Shulkers](https://modrinth.com/mod/harous-netherite-shulkers): partial → easy
- [Mson](https://modrinth.com/mod/mson): partial → easy
- [Gales&Storms](https://modrinth.com/mod/galesandstorms): partial → easy
- [Chimera Morph](https://modrinth.com/mod/chimera-morph): partial → hard
- [Better Sulfur Cubes](https://modrinth.com/mod/better-sulfur-cubes): partial → hard
- [SPWorlds Pay](https://modrinth.com/mod/spwp): hard → partial
- [Automatic replacement](https://modrinth.com/mod/automatic-replacement): easy → hard
- [InvSee](https://modrinth.com/mod/invsee): easy → partial
- [Diagonal Corners](https://modrinth.com/mod/diagonal-corners): partial → easy
- [Durability Plus (Updated)](https://modrinth.com/mod/durability-plus-updated): easy → partial
- [Debrand](https://modrinth.com/mod/ld-debrand): hard → partial
- [Caged and Boxed](https://modrinth.com/mod/caged-and-boxed): easy → partial
- [Advanced Classroom Furniture](https://modrinth.com/mod/advanced-classroom-furniture): easy → hard
- [It Follows](https://modrinth.com/mod/it-follows-jacobfromnm): partial → easy
- [Grid World Generator](https://modrinth.com/mod/gwg): partial → hard
- [Amethyst Elevator](https://modrinth.com/mod/amethyst-elevator): hard → fully portable with Hopper
- [Sticker Frames](https://modrinth.com/mod/sticker-frames): partial → easy
- [Better Worlds - Map Finder](https://modrinth.com/mod/world): partial → hard
- [Mob Locator](https://modrinth.com/mod/mob-locator): partial → easy
- [Client Chat Channels](https://modrinth.com/mod/client-chat-channels): easy → partial
- [Don't Break Your Tools!](https://modrinth.com/mod/dont-break-your-tools): easy → partial
- [Wearable Lanterns (Unofficial Port)](https://modrinth.com/mod/wearable-lanterns-unofficial-port): hard → partial
- [Facet](https://modrinth.com/mod/facet-fabric): hard → easy
- [SneakSprint Toggle](https://modrinth.com/mod/sneaksprint-toggle): easy → hard
- [Elytra Drag Revitalized](https://modrinth.com/mod/elytra-drag-revitalized): partial → easy
- [Resource Tree](https://modrinth.com/mod/resource-tree-mod): partial → hard
- [shulker_plus](https://modrinth.com/mod/shulker_plus): easy → partial
- [Let it Snow](https://modrinth.com/mod/permasnow): easy → partial
- [Chromatic Subtitles](https://modrinth.com/mod/chromatic-subtitles): partial → easy
- [better brightness setup](https://modrinth.com/mod/better-brightness-setup): partial → easy
- [More Breeze Rods](https://modrinth.com/mod/more-breeze-rods): hard → fully portable with Hopper
- [Additional Small Stairs](https://modrinth.com/mod/additional-small-stairs): hard → error
- [Bunny Boots](https://modrinth.com/mod/bunny-boots): hard → fully portable with Hopper
- [Friendly rabbits](https://modrinth.com/mod/friendly-rabbits): easy → partial
- [ReadStar](https://modrinth.com/mod/readstar): hard → easy
- [FactionApi](https://modrinth.com/mod/factionapi): hard → partial
- [SimpleLoot](https://modrinth.com/mod/simpleloot): partial → easy
- [Hangul 한글](https://modrinth.com/mod/hangul): partial → hard
- [Fletchery Expanded](https://modrinth.com/mod/fletchery-expanded): partial → easy
- [Cool Functions](https://modrinth.com/mod/coolfunctions): hard → partial
- [VPNOnly](https://modrinth.com/mod/vpnonly): partial → easy
- [Instamine](https://modrinth.com/mod/instamine): easy → partial
- [Visual Creative Tab Editor](https://modrinth.com/mod/visual-creative-tab-editor): easy → partial
- [Water World - Atolls](https://modrinth.com/mod/water-world-atolls): easy → hard
- [Toolbot](https://modrinth.com/mod/toolbot): easy → partial
- [Bonemeal Sugarcane](https://modrinth.com/mod/sugarcane-bonemeal): hard → error
- [Bores](https://modrinth.com/mod/bores): hard → easy
- [Steel Got It](https://modrinth.com/mod/steel-got-it): partial → easy
- [Hardcore Revive](https://modrinth.com/mod/hardcorerevive): partial → easy
- [Fullbright No Shading](https://modrinth.com/mod/fullbright-no-shading): easy → partial
- [Hide Server IPs](https://modrinth.com/mod/hide-server-ips): partial → easy
- [PeanutCraft](https://modrinth.com/mod/peanutcraft): partial → easy
- [ArbiterLib](https://modrinth.com/mod/arbiterlib): hard → fully portable with Hopper
- [PingTag](https://modrinth.com/mod/pingtag): partial → easy
- [Cold nether](https://modrinth.com/mod/cold-nether): partial → easy
- [XPlus KeyHints](https://modrinth.com/mod/xplus-keyhints): hard → partial
- [Ice Age](https://modrinth.com/mod/ice-age): hard → partial
- [JMXL](https://modrinth.com/mod/jmxl): hard → partial
- [Tradeloot](https://modrinth.com/mod/tradeloot): partial → easy
- [Countered's Floating Tree Decay](https://modrinth.com/mod/countereds-floating-tree-decay): partial → easy
- [Trident Enchantments Overhaul](https://modrinth.com/mod/tridentenchantmentsoverhaul): partial → easy
- [Cushions Into The Past](https://modrinth.com/mod/cushions-into-the-past): hard → fully portable with Hopper
- [No Hitbox Eye Line](https://modrinth.com/mod/no-hitbox-eye-line): hard → partial
- [The Complete Drop Randomizer Mod](https://modrinth.com/mod/the-complete-drop-randomizer-mod): partial → easy
- [Explosive-Enhancement-plus](https://modrinth.com/mod/explosive-enhancement-plus): easy → partial
- [Devil May Craft](https://modrinth.com/mod/devil-may-craft): easy → hard
- [Lia's media Player](https://modrinth.com/mod/lias-media-player): hard → easy
- [Starlit](https://modrinth.com/mod/starlit-sky): hard → easy
- [Better Crawl Sneaking](https://modrinth.com/mod/better-crawl-sneaking): easy → partial
- [Chalk: Extras](https://modrinth.com/mod/chalk-extras): hard → partial
- [Simple Damage Tint](https://modrinth.com/mod/simpledamagetint): easy → partial
- [Chunkis](https://modrinth.com/mod/chunkis): partial → hard
- [PetPhraseX](https://modrinth.com/mod/petphrasex): hard → error
- [SeedScout](https://modrinth.com/mod/seed-scout): partial → hard
- [Disenchant On Anvil](https://modrinth.com/mod/disenchant-on-anvil): easy → partial
- [Pulsar](https://modrinth.com/mod/pulsar): hard → partial
- [Adabranium](https://modrinth.com/mod/adabranium): partial → easy
- [Show Mob Names](https://modrinth.com/mod/show-mob-names): easy → partial
- [Control Freak](https://modrinth.com/mod/control-freak): hard → partial
- [Toby's Camera](https://modrinth.com/mod/tobys-camera): hard → easy
- [Dyeable Saplings](https://modrinth.com/mod/dyeable-saplings): hard → fully portable with Hopper
- [World of Silence](https://modrinth.com/mod/world-of-silence): partial → easy
- [Marked Goats](https://modrinth.com/mod/marked-goats): hard → partial
- [Allow Chat](https://modrinth.com/mod/allow-chat): easy → hard
- [Rawlands](https://modrinth.com/mod/rawlands): partial → hard
- [MyConnectionMyChoice](https://modrinth.com/mod/myconnectionmychoice): easy → partial
- [Chest Cavity Reborn](https://modrinth.com/mod/chest-cavity-reborn): partial → easy
- [Visually Waxed Golems](https://modrinth.com/mod/visually-waxed-golems): hard → partial
- [Text Effects](https://modrinth.com/mod/text-effects): partial → hard
- [Resource Tracker](https://modrinth.com/mod/resourcetracker): hard → partial
- [Renderra](https://modrinth.com/mod/renderra): hard → partial
- [Coolest Hardcore](https://modrinth.com/mod/coolest-hardcore): partial → easy
- [BindAlias](https://modrinth.com/mod/bind-alias): hard → easy
- [Fabric API MCP Server](https://modrinth.com/mod/fabric-api-mcp-server): hard → partial
- [Mine Prevention](https://modrinth.com/mod/mine-prevention): easy → partial
- [This Matters](https://modrinth.com/mod/this-matters): partial → easy
- [Advancement Multiplier Mod](https://modrinth.com/mod/advancement-multiplier-mod): partial → easy
- [Resin Cookie](https://modrinth.com/mod/resin-cookie): partial → easy
- [Ravengard Plus](https://modrinth.com/mod/ravengardplus): partial → hard
- [Incendium Build Height](https://modrinth.com/mod/incendium-build-height): hard → fully portable with Hopper
- [EatMob](https://modrinth.com/mod/eatmob): hard → partial
- [I See Your Chunks](https://modrinth.com/mod/i-see-your-chunks): hard → partial
- [Sign Fix](https://modrinth.com/mod/sign-fix): partial → easy
- [Simple Tracking Compass](https://modrinth.com/mod/simple-tracking-compass): easy → partial
- [Hide Password](https://modrinth.com/mod/hide-password): easy → partial
- [Vertical Slabs](https://modrinth.com/mod/lexwomy_vertical_slabs): partial → easy
- [Wildcards](https://modrinth.com/mod/wildcards): partial → hard
- [O123456789f](https://modrinth.com/mod/o123456789f): partial → easy
- [Simple Crosshair](https://modrinth.com/mod/simple.crosshair): hard → error
- [Dynamic Trims Updated](https://modrinth.com/mod/dynamic-trims): partial → easy
- [Sanctum](https://modrinth.com/mod/sanctum): partial → hard
- [LCull](https://modrinth.com/mod/lcull): easy → partial
- [No More Gap](https://modrinth.com/mod/no-more-gap): partial → easy
- [Open In Inventory](https://modrinth.com/mod/open-in-inventory): partial → easy
- [Sound Awareness](https://modrinth.com/mod/sound-awareness): partial → easy
- [Knife Lib](https://modrinth.com/mod/knife-lib): hard → easy
- [Coordinated Command Blocks](https://modrinth.com/mod/coordinated-command-blocks): partial → easy
- [Deobfuscator](https://modrinth.com/mod/deobfuscator): easy → partial
- [Villager Trade Reset](https://modrinth.com/mod/villager-trade-reset): partial → easy
- [OldVisuals](https://modrinth.com/mod/oldvisuals): partial → easy
- [New Custom Music Client Side Player](https://modrinth.com/mod/new-custom-music-client-side-player): partial → easy
- [fullbright (Night Vision)](https://modrinth.com/mod/fullbright-night-vision): easy → partial
- [World Templates](https://modrinth.com/mod/world-templates): partial → hard
- [Fantasy DNA](https://modrinth.com/mod/fantasy-dna): partial → hard
- [Windows 11](https://modrinth.com/mod/windows-11): hard → error
- [Saved Commands](https://modrinth.com/mod/savedcommands): partial → easy
- [Third Person Death Continued](https://modrinth.com/mod/thirdpersondeath-continued): partial → easy
- [Nugget](https://modrinth.com/mod/nuggetmod): partial → easy
- [Lattice](https://modrinth.com/mod/lattice): partial → hard
- [Omni Wheel](https://modrinth.com/mod/omni-wheel): hard → easy
- [CrosshairBobbingMod](https://modrinth.com/mod/crosshairbobbingmod): partial → easy
- [No Smithing Template ReFabriced](https://modrinth.com/mod/no-smithing-template-refabriced): partial → easy
- [Nemo's Quartz](https://modrinth.com/mod/nemos-quartz): partial → easy
- [Magnets by Juix](https://modrinth.com/mod/magnets-by-juix): hard → partial
- [Tog yk's cards](https://modrinth.com/mod/tog-yks-cards): partial → easy
- [Iskandert's Utilities](https://modrinth.com/mod/iska-utils): hard → partial
- [Loot Journal](https://modrinth.com/mod/lootjournal): easy → partial
- [Lifetime Stat Tracker](https://modrinth.com/mod/lifetime-stat-tracker): easy → partial
- [TickSound](https://modrinth.com/mod/ticksound): easy → partial
- [PacketInspector](https://modrinth.com/mod/packetinspector): partial → hard
- [HailWall](https://modrinth.com/mod/hailwall): hard → partial
- [RankSpoof](https://modrinth.com/mod/rankspoof): easy → partial
- [AetherTune](https://modrinth.com/mod/aethertune): easy → hard
- [Expanden Inventory](https://modrinth.com/mod/expandedinventory): partial → easy
- [Glint Everything](https://modrinth.com/mod/glint-everything): partial → easy
- [ZundaMod](https://modrinth.com/mod/zundamod): hard → partial
- [TAM Serene Seasons Bridge](https://modrinth.com/mod/tam-serene-seasons-bridge): hard → error
- [Enchantments EX](https://modrinth.com/mod/enchantments-ex): partial → easy
- [LavaSweeper](https://modrinth.com/mod/lavasweeper): hard → partial
- [ScreenshotMetadata](https://modrinth.com/mod/screenshotmetadata): easy → partial
- [MalisisDoorsReforged](https://modrinth.com/mod/malisisdoorsreforged): easy → partial
- [Catify](https://modrinth.com/mod/catify): hard → partial
- [Sleep Healing](https://modrinth.com/mod/sleep-healing): hard → error
- [Auto apply crafter Pattern](https://modrinth.com/mod/crafter-auto-slot-apply): hard → error
- [Cherished Trades](https://modrinth.com/mod/cherished-trades): partial → easy
- [CrosshairTarget Filter](https://modrinth.com/mod/crosshairtarget-filter): hard → easy
- [Auto LAN](https://modrinth.com/mod/auto-lan): partial → easy
- [Place on Path (PoP)](https://modrinth.com/mod/placeonpath-pop): partial → easy
- [Retouch Brush](https://modrinth.com/mod/retouch-brush): partial → easy
- [ScreenAPI](https://modrinth.com/mod/screenapi): easy → hard
- [It's Lit Fam](https://modrinth.com/mod/lit-fam): easy → partial
- [Poem o' Star Wars](https://modrinth.com/mod/poem-of-star-wars): partial → easy
- [Command Q Mod](https://modrinth.com/mod/command-q-mod): easy → partial
- [Mega Beacon Beams](https://modrinth.com/mod/megabeaconbeams): partial → easy
- [Disconnect Timer](https://modrinth.com/mod/disconnect-timer): partial → easy
- [Ultimate AntiCrasher](https://modrinth.com/mod/ultimate-anticrasher): partial → easy
- [ExcaMate](https://modrinth.com/mod/excamate): partial → easy
- [C.I.M.I.H.](https://modrinth.com/mod/cimih): partial → easy
- [TileFinder](https://modrinth.com/mod/tilefinder): hard → partial
- [Version Mod Sorter](https://modrinth.com/mod/version-mod-sorter): hard → easy
- [China Hat](https://modrinth.com/mod/chinahat): hard → easy
- [IbukiGourd](https://modrinth.com/mod/ibukigourd): hard → partial
- [Better Beacon Effects](https://modrinth.com/mod/better-beacon-effects): partial → easy
- [Universal Wrench](https://modrinth.com/mod/universal-wrench): hard → error
- [Emotify](https://modrinth.com/mod/emotify): partial → easy
- [Plague's Noisy Creepers](https://modrinth.com/mod/plagues-noisy-creepers): partial → easy
- [Enchanted Enchanting Table](https://modrinth.com/mod/enchanted-enchanting-table): partial → easy
- [Bushier Flowers Continuation](https://modrinth.com/mod/bushier-flowers-continuation): partial → easy
- [iamzombieq](https://modrinth.com/mod/iamzombieq): partial → hard
- [SquidCraft](https://modrinth.com/mod/squidcraft): partial → easy
- [Annoying Villagers](https://modrinth.com/mod/annoying-villagers): partial → hard
- [Fix-level](https://modrinth.com/mod/fix-level): hard → fully portable with Hopper
- [Luwu's Wayfarer's Capsule](https://modrinth.com/mod/luwus-wayfarers-capsule): hard → fully portable with Hopper
- [JoiningWorldFix](https://modrinth.com/mod/joiningworldfix): easy → partial
- [YT Party](https://modrinth.com/mod/ytparty): hard → partial
- [X-Bar Theory](https://modrinth.com/mod/x-bar-theory): partial → easy
- [noshake](https://modrinth.com/mod/noshake): partial → easy
- [That Makes Sense](https://modrinth.com/mod/that-makes-sense): partial → hard
- [Talk Chat](https://modrinth.com/mod/talkchat): easy → partial
- [Key Filter](https://modrinth.com/mod/key-filter): partial → easy
- [Level 10 Enchantments](https://modrinth.com/mod/level-10-enchantments): partial → easy
- [Chat Remastered](https://modrinth.com/mod/chat-remastered): hard → easy
- [AccountLarp](https://modrinth.com/mod/accountlarp): hard → partial
- [Minecart+](https://modrinth.com/mod/minecart-plus): partial → easy
- [Drop2Inv](https://modrinth.com/mod/drop2inv): partial → easy
- [RealSize](https://modrinth.com/mod/realsize): partial → easy
- [Firewall](https://modrinth.com/mod/firewall): partial → hard
- [SLT's Redstone Golems](https://modrinth.com/mod/redstone-golem): hard → partial
- [Dyeable](https://modrinth.com/mod/dyeable): partial → easy
- [Per Dimension Brightness Control](https://modrinth.com/mod/per-dimension-brightness): easy → partial
- [BetterBundleHUD](https://modrinth.com/mod/betterbundlehud): partial → easy
- [Hardcore Disabled Fix](https://modrinth.com/mod/hardcore_disabled_fix): hard → partial
- [Aeonis](https://modrinth.com/mod/aeonis): partial → hard
- [Cortex](https://modrinth.com/mod/cortex): partial → hard
- [Reverb Compass](https://modrinth.com/mod/reverb-compass): partial → easy
- [Chat Resizer](https://modrinth.com/mod/chat-resizer): easy → partial
- [MCP Server mod](https://modrinth.com/mod/mcp-server-mod): hard → easy
- [Sneaker](https://modrinth.com/mod/sneaker): easy → partial
- [#MyServer](https://modrinth.com/mod/myserver): partial → easy
- [Custom Better Beacon](https://modrinth.com/mod/custom-better-beacons): partial → easy
- [Zeo's Click Bot](https://modrinth.com/mod/zcb-live): partial → easy
- [Wildbound](https://modrinth.com/mod/wildbound): partial → easy
- [useless buttons be gone(ubbg)](https://modrinth.com/mod/ubbg): partial → easy
- [Carpet (Aternos version)](https://modrinth.com/mod/carpet-aternos-version): partial → hard
- [Universal Config](https://modrinth.com/mod/universal-config): easy → hard
- [Cozy Christmas](https://modrinth.com/mod/cozy-christmas): partial → hard
- [Cargo Boats](https://modrinth.com/mod/cargo-boats): easy → partial
- [Elytra Swapper +](https://modrinth.com/mod/elytra-swapper-mrdefault): easy → partial
- [WorldStudios World](https://modrinth.com/mod/worldstudios-world): partial → hard
- [Felixs OrbitalStrike](https://modrinth.com/mod/felixsorbitalstrike): hard → fully portable with Hopper
- [Old Debug Rendering](https://modrinth.com/mod/old-debug-rendering): partial → easy
- [NBT Tools](https://modrinth.com/mod/nbt-tools): easy → partial
- [GulliverLite](https://modrinth.com/mod/gulliverlite): easy → hard
- [Datapack Error Viewer](https://modrinth.com/mod/datapack-error-viewer): hard → partial
- [Simple Animal Pens](https://modrinth.com/mod/simple-animal-pens): hard → fully portable with Hopper
- [Enduring Tools](https://modrinth.com/mod/enduring-tools): easy → partial
- [AmbiClick](https://modrinth.com/mod/ambiclick): partial → easy
- [Grave Robber](https://modrinth.com/mod/grave-robber): hard → error
- [Mod List](https://modrinth.com/mod/mod-list-was-taken): partial → error
- [More Shields and Enchantments](https://modrinth.com/mod/more-shields-and-enchantments): partial → easy
- [Five Duration Swing](https://modrinth.com/mod/five-duration-swing): hard → easy
- [Bank account](https://modrinth.com/mod/bank-account): easy → partial
- [Gokis](https://modrinth.com/mod/gokis): partial → easy
- [Still Chopper](https://modrinth.com/mod/still-chopper): hard → error
- [Vulcade](https://modrinth.com/mod/vulcade): partial → hard
- [Biomes Were Already Plenty](https://modrinth.com/mod/biomes-were-already-plenty): partial → easy
- [Vanilla Expansion](https://modrinth.com/mod/vanilla-expansion1): partial → hard
- [Gamemode Shortener](https://modrinth.com/mod/gamemode-shortener): hard → error
- [CraftcloudClient](https://modrinth.com/mod/craftcloudclient): easy → hard
- [Miner's Market](https://modrinth.com/mod/miners-market): partial → easy
- [Ancient City Renovation Project](https://modrinth.com/mod/ancient-city-renovation-project): hard → fully portable with Hopper
- [Craore](https://modrinth.com/mod/craore): hard → fully portable with Hopper
- [intruder alerts](https://modrinth.com/mod/intruder-alerts): easy → partial
- [Oushii](https://modrinth.com/mod/oushii): partial → easy
- [Glyph](https://modrinth.com/mod/glyph_): partial → easy
- [Stone Craft](https://modrinth.com/mod/stone-craft): partial → easy
- [Hendrix's Better Copper Age](https://modrinth.com/mod/hendrixs-better-copper-age): partial → easy
- [VintageHauled](https://modrinth.com/mod/vhauled): hard → fully portable with Hopper
- [Rooted Trees](https://modrinth.com/mod/rooted-trees): partial → easy
- [Graphene](https://modrinth.com/mod/grapheneui): hard → partial
- [Organize](https://modrinth.com/mod/organize): partial → hard
- [Immersive Worldmap](https://modrinth.com/mod/immersive-worldmap): hard → partial
- [Ladder Sense](https://modrinth.com/mod/ladder-sense): easy → partial
- [Custom Cursor](https://modrinth.com/mod/customcursor): easy → partial
- [Section 31](https://modrinth.com/mod/section-31): partial → hard
- [npc2](https://modrinth.com/mod/npc2): partial → hard
- [Only Flax](https://modrinth.com/mod/only-flax): partial → easy
- [HideTooltip](https://modrinth.com/mod/hidetooltip): easy → partial
- [Mystical Agriculture Plus](https://modrinth.com/mod/mystical-agriculture-plus): hard → partial
- [Disable Animations](https://modrinth.com/mod/disable-animations): easy → partial
- [FlowChat](https://modrinth.com/mod/flowchat): hard → error
- [Village Spirits](https://modrinth.com/mod/village-spirits): partial → easy
- [ModLogs Mod](https://modrinth.com/mod/modlogs-mod): easy → partial
- [Map Rendering Disabler](https://modrinth.com/mod/map-rendering-disabler): hard → easy
- [Obsidian Glass Mod](https://modrinth.com/mod/obsidian-glass-mod): hard → partial
- [Dap ur Homies (unofficially ported)](https://modrinth.com/mod/dap-ur-homies-unofficially-ported): hard → partial
- [InstantXP](https://modrinth.com/mod/instantxp): partial → easy
- [Yama Copper Pressure Plates](https://modrinth.com/mod/yama-copper-pressure-plates): partial → easy
- [Phoenix Wings](https://modrinth.com/mod/phoenix-wings): hard → fully portable with Hopper
- [Unplugged AFK - NeoForge](https://modrinth.com/mod/unplugged-afk-neoforge): partial → easy
- [Spaced Chat](https://modrinth.com/mod/spaced-chat): easy → hard
- [Text Placeholder API (Neoforge edition)](https://modrinth.com/mod/tpan): partial → hard
- [PatPat-everything](https://modrinth.com/mod/patpat-everything): partial → hard
- [Elytra Lock](https://modrinth.com/mod/elytralock): easy → partial
- [Farmer](https://modrinth.com/mod/farmer): hard → error
- [Abloom API](https://modrinth.com/mod/abloom-api): easy → partial
- [Riftbone](https://modrinth.com/mod/riftbone): partial → hard
- [Right click harvester](https://modrinth.com/mod/right-click-harvester): partial → easy
- [Image Viewer](https://modrinth.com/mod/image-viewer): hard → partial
- [better orbital strike cannon](https://modrinth.com/mod/better-orbital-strike-cannon): partial → easy
- [Return By Death Fabric](https://modrinth.com/mod/return-by-death-fabric): partial → hard
- [Village and Pillage Tweaks](https://modrinth.com/mod/village-pillage-tweaks): partial → easy
- [Easy Drop](https://modrinth.com/mod/easy-drop): partial → easy
- [Modset Policy Enforcement (MPE)](https://modrinth.com/mod/modset-policy-enforcement-mpe): partial → error
- [Better Chainmail](https://modrinth.com/mod/better-chainmail): easy → partial
- [Registrar](https://modrinth.com/mod/registrar): partial → easy
- [Extra Chests](https://modrinth.com/mod/extra-chests): partial → easy
- [CarpetSkyAdditions-Reborn-2](https://modrinth.com/mod/carpetskyadditions-reborn-2): partial → hard
- [Batoru Academia](https://modrinth.com/mod/batoru): hard → partial
- [Not Only Stone](https://modrinth.com/mod/notonlystone): hard → fully portable with Hopper
- [Etaerio Eaterie](https://modrinth.com/mod/etaerio-eaterie): partial → easy
- [Bridge Eggs by Juix](https://modrinth.com/mod/bridge-eggs-by-juix): hard → partial
- [Verity Disk](https://modrinth.com/mod/verity-disk): easy → partial
- [ImagineMoreFun](https://modrinth.com/mod/imagine-more-fun): hard → partial
- [Vehicle Reeling](https://modrinth.com/mod/vehicle-reeling): hard → error
- [Uncharted Upgrades](https://modrinth.com/mod/uncharted-upgrades): partial → easy
- [Mob Tactics: Combat AI](https://modrinth.com/mod/mob-tactics-combat-ai): partial → easy
- [Creaking Chopper Enchantment](https://modrinth.com/mod/creakingchopperenchantment): hard → fully portable with Hopper
- [ColorMixing](https://modrinth.com/mod/colormixing): hard → fully portable with Hopper
- [Piglins Like Netherite](https://modrinth.com/mod/piglins-like-netherite): hard → fully portable with Hopper
- [WorldEdit: Numeric IDs Renewed](https://modrinth.com/mod/worldeditnum): easy → partial
- [One in 5000 Elephant Green Screen](https://modrinth.com/mod/one-in-5000-elephant-green-screen): hard → easy
- [Loot Beams Reforged](https://modrinth.com/mod/lb-reforged): hard → easy
- [SuSuFeatures](https://modrinth.com/mod/susufeatures): partial → hard
- [Autofisher Net! 🐟](https://modrinth.com/mod/autofisher): hard → partial
- [Felix's rats](https://modrinth.com/mod/felixs-rats): easy → partial
- [Text Styles](https://modrinth.com/mod/text_styles): easy → hard
- [Insta Grow](https://modrinth.com/mod/insta-grow): hard → fully portable with Hopper
- [Luna's Stackable Flowers](https://modrinth.com/mod/lunas-stackable-flowers): easy → partial
- [Deeper Delvings](https://modrinth.com/mod/deeper-delvings): partial → hard
- [WE Selection Overlay](https://modrinth.com/mod/wg-selection-overlay): hard → partial
- [Locked Villager Trades](https://modrinth.com/mod/locked-villager-trades): partial → easy
- [Simplify Tool Config Lib](https://modrinth.com/mod/simplify-tools-configuration-library): partial → easy
- [Magic Revamped](https://modrinth.com/mod/magic-revamped): partial → easy
- [Super CPVP Practice](https://modrinth.com/mod/super-cpvp-practice): partial → easy
- [QoL 27](https://modrinth.com/mod/qol27): easy → partial
- [Ceketrum Enough Items](https://modrinth.com/mod/ceketrum-enough-items): partial → easy
- [Builder's Paradise](https://modrinth.com/mod/builders-paradise): partial → hard
- [Iron Age Furniture](https://modrinth.com/mod/iron-age-furniture): partial → hard
- [nixStats](https://modrinth.com/mod/nixstats): partial → easy
- [Hostile Mob Better Configuration - HMBC](https://modrinth.com/mod/hostile-mob-better-configuration-hmbc): partial → easy
- [Ol' Foundry](https://modrinth.com/mod/olfoundry): easy → partial
- [AST-Tweaks](https://modrinth.com/mod/ast-tweaks): partial → hard
- [FastMapCodec](https://modrinth.com/mod/fastmapcodec): partial → easy
- [Deepslate Dungeons](https://modrinth.com/mod/deepslate-dungeons): partial → hard
- [Farseek](https://modrinth.com/mod/farseek): partial → hard
- [Magic Conch Shell](https://modrinth.com/mod/magic-conch-shell): partial → easy
- [FlightAssistant Continued](https://modrinth.com/mod/flightassistant-continued): partial → easy
- [Tier It](https://modrinth.com/mod/tier-it): easy → hard
- [VNNhatTruongneee's Armor Hud](https://modrinth.com/mod/vnnhattruongneees-armor-hud): hard → error
- [Streams](https://modrinth.com/mod/streams): partial → hard
- [Retro Tweaks](https://modrinth.com/mod/retro-tweaks): hard → partial
- [BetterDurability[Community]](https://modrinth.com/mod/betterdurabilitycommunity): easy → partial
- [PlayerInfo](https://modrinth.com/mod/playerinfo-mc): easy → partial
- [Proteus](https://modrinth.com/mod/proteus): hard → partial
- [No Hidden Advancements](https://modrinth.com/mod/no-hidden-advancements): easy → hard
- [HoloSigns](https://modrinth.com/mod/holosigns): partial → easy
- [LeaveMyCamera](https://modrinth.com/mod/leavemycamera): hard → error
- [Drop's Flashlight](https://modrinth.com/mod/drops-flashlight): easy → partial
- [Tinker's Continuum](https://modrinth.com/mod/tinkers-continuum): partial → hard
- [Reden Reforged](https://modrinth.com/mod/reden-reforged): partial → hard
- [EasyRottenFleshToLeather](https://modrinth.com/mod/easyrottenfleshtoleather): hard → fully portable with Hopper
- [Smoothie Mod](https://modrinth.com/mod/smoothie-mod): hard → easy
- [Smart Copper Golems](https://modrinth.com/mod/smart-copper-golems): hard → easy
- [Mossy Biomes](https://modrinth.com/mod/mossy-biomes): easy → partial
- [Pridge](https://modrinth.com/mod/pridge): hard → easy
- [The Rettington Companion](https://modrinth.com/mod/the-rettington-companion): hard → partial
- [Minecart-Visualizer](https://modrinth.com/mod/minecart-visualizer): partial → easy
- [Rusted](https://modrinth.com/mod/rusted): easy → partial
- [Viper Proxy](https://modrinth.com/mod/viperproxy): easy → hard
- [Shelf Numbers](https://modrinth.com/mod/shelf-numbers): partial → easy
- [FeaturedBefore](https://modrinth.com/mod/featuredbefore): hard → fully portable with Hopper
- [Better Difficulty](https://modrinth.com/mod/better-difficulty): partial → easy
- [Total Water World](https://modrinth.com/mod/totalwaterworld): hard → fully portable with Hopper
- [Lia's Better Offhand](https://modrinth.com/mod/lias-better-offhand): easy → partial
- [Cursed Coins for Villager Coin](https://modrinth.com/mod/villagercoin-cursedcoins): hard → partial
- [Haven Pebbles](https://modrinth.com/mod/haven-pebbles): partial → easy
- [Screenshot Copy](https://modrinth.com/mod/screenshot-copy): easy → hard
- [Hotbar Presets](https://modrinth.com/mod/hotbar-presets): hard → error
- [More Keybinds](https://modrinth.com/mod/more--keybinds): hard → partial
- [LocateMore](https://modrinth.com/mod/locatemore): partial → hard
- [Firefly in a Bottle](https://modrinth.com/mod/firefly-in-a-bottle): easy → partial
- [Inventory Pets](https://modrinth.com/mod/downloadableduck-inventory-pets): hard → easy
- [Wick](https://modrinth.com/mod/wick-lights): partial → hard
- [Lively Bends](https://modrinth.com/mod/lively_bends): hard → partial
- [Gnome](https://modrinth.com/mod/gnome): partial → easy
- [ArrBrants' Custom Splash Texts](https://modrinth.com/mod/arrbrants-custom-splash-texts): partial → easy
- [HoneyPots](https://modrinth.com/mod/honeypots): partial → easy
- [Ariente World](https://modrinth.com/mod/ariente-world): hard → partial
- [Liroth: Revamped](https://modrinth.com/mod/liroth-revamped): hard → partial
- [DevJG's Fullbright](https://modrinth.com/mod/devjgs-fullbright): easy → hard
- [Reload Looping Sound Fix](https://modrinth.com/mod/reloadloopingsoundfix): easy → partial
- [Tom's Loot](https://modrinth.com/mod/toms-loot): hard → fully portable with Hopper
- [Seasonal: The Wicked Harvest](https://modrinth.com/mod/seasonal-the-wicked-harvest): partial → hard
- [OpenFlares - Flare Guns!](https://modrinth.com/mod/openflares): hard → easy
- [JPG Screenshot](https://modrinth.com/mod/jpgscreenshot): easy → partial
- [Immersive Chests](https://modrinth.com/mod/immersivechests): partial → easy
- [Balanced Anvils](https://modrinth.com/mod/balanced-anvils): partial → easy
- [Gamma Cagadota](https://modrinth.com/mod/gcmod): easy → hard
- [Underbloom](https://modrinth.com/mod/underbloom): partial → hard
- [Bedrock Texture Loader](https://modrinth.com/mod/bedrock-texture-loader): hard → error
- [DonutSMP Balance Tag](https://modrinth.com/mod/donutsmp-balance-tag): hard → error
- [BBL Portals](https://modrinth.com/mod/bbl-portals): partial → hard
- [Temporal Disjunction](https://modrinth.com/mod/temporaldisjunction): partial → hard
- [Persona 3 Reload Menu](https://modrinth.com/mod/persona-3-reload-menu): partial → hard
- [Sky Is Lava](https://modrinth.com/mod/skyislava): easy → partial
- [Item Regex](https://modrinth.com/mod/item-regex): hard → partial
- [Extra Villager Professions - Miner](https://modrinth.com/mod/evp-miner): hard → fully portable with Hopper
- [Stream Tweaks](https://modrinth.com/mod/stream-tweaks): hard → easy
- [WaterLightingFix](https://modrinth.com/mod/waterlightingfix): partial → easy
- [Size shifter/Antman origin](https://modrinth.com/mod/size-shifterantman-origin): hard → partial
- [My Action Bar: Enhanced](https://modrinth.com/mod/my-action-bar-enchanced): easy → partial
- [Blip](https://modrinth.com/mod/blip): easy → partial
- [there is no border](https://modrinth.com/mod/there-is-no-border): partial → hard
- [Tradecycle Finder](https://modrinth.com/mod/tradecycle-finder): easy → partial
- [Ent's Armor Trim Expanded](https://modrinth.com/mod/ents-armor-trim-expanded): partial → easy
- [DeclutterUI](https://modrinth.com/mod/declutterui): partial → hard
- [Extended Weather Radius](https://modrinth.com/mod/extended-weather-radius): easy → partial
- [AnvilCraftDogePlus](https://modrinth.com/mod/anvilcraft_doge_plus): partial → hard
- [ElytraFlow](https://modrinth.com/mod/elytraflow): easy → partial
- [Minecraft but you're a fish](https://modrinth.com/mod/minecraft-but-youre-a-fish): hard → fully portable with Hopper
- [PVP entertaining sounds](https://modrinth.com/mod/pvp-entertaining-sounds): hard → error
- [m2paxel](https://modrinth.com/mod/m2paxel): partial → easy
- [Stellarity x True Ending ~ Patch](https://modrinth.com/mod/stellarity_x_true_ending_patch): hard → partial
- [Friend Creeper](https://modrinth.com/mod/friendcreeper): partial → easy
- [Villager Self Defense](https://modrinth.com/mod/villager-self-defense): partial → easy
- [Shear Pocket](https://modrinth.com/mod/shear-pocket): partial → easy
- [Randomizer](https://modrinth.com/mod/fesuoy-randomizer): hard → partial
- [InvisibleX](https://modrinth.com/mod/invisiblex): partial → easy
- [Iron Oak](https://modrinth.com/mod/iron-oak): partial → easy
- [Neo Hammers](https://modrinth.com/mod/neo-hammers): partial → easy
- [Baobab Tree](https://modrinth.com/mod/baobab-tree): partial → easy
- [HoverBoard](https://modrinth.com/mod/hover-board): easy → hard
- [Craftman's Bows for NeoForge](https://modrinth.com/mod/craftmans-bows): partial → easy
- [HeadPulseSSC](https://modrinth.com/mod/headpulsessc): partial → easy
- [macOS Chat Fixes](https://modrinth.com/mod/macos-chat-fixes): easy → partial
- [ChatFilter](https://modrinth.com/mod/chatfilter_): partial → easy
- [hudified](https://modrinth.com/mod/hudified): partial → hard
- [Exploration Reloaded](https://modrinth.com/mod/exploration-reloaded): partial → hard
- [UniversalWood — Wood Variants](https://modrinth.com/mod/universalwood): partial → easy
- [Builders Bundles](https://modrinth.com/mod/builders-bundles): hard → fully portable with Hopper
- [Fix Shift Twice](https://modrinth.com/mod/fix-shift-twice): partial → easy
- [SPWorlds GPS](https://modrinth.com/mod/spw-gps): easy → partial
- [Elytra HUD (from MFS 2020) Rework](https://modrinth.com/mod/elytra-hud-rework): easy → partial
- [Open To Multiplayer](https://modrinth.com/mod/opentomultiplayer): hard → partial
- [Diamond Rails Fork](https://modrinth.com/mod/diamond-rails-fork): partial → easy
- [True Scale Mobs](https://modrinth.com/mod/true-scale-mobs): easy → partial
- [Functional Spyglass](https://modrinth.com/mod/functional-spyglass): hard → error
- [Kairo's Fire Customizer](https://modrinth.com/mod/kairos-fire-customizer): easy → partial
- [Allay Companion](https://modrinth.com/mod/allay-companion): hard → fully portable with Hopper
- [Leather from Rotten Flesh](https://modrinth.com/mod/leather-from-rotten-flesh): hard → fully portable with Hopper
- [Easier Wood Creations](https://modrinth.com/mod/easier-wood-creations): easy → partial
- [Cull Display Entities](https://modrinth.com/mod/cull-display-entities): hard → partial
- [Doomscroll](https://modrinth.com/mod/doomscrolling): hard → easy
- [MMD OreSpawn](https://modrinth.com/mod/mmd-orespawn): partial → hard
- [SulfurSphere](https://modrinth.com/mod/sulfursphere): partial → easy
- [Second Chance](https://modrinth.com/mod/second-chance): easy → partial
- [Nutritional](https://modrinth.com/mod/nutritional): partial → easy
- [HeadFirework-mod](https://modrinth.com/mod/headfirework-mod): easy → partial
- [Fogxy](https://modrinth.com/mod/fogxy): partial → hard
- [Jesus' Intervention Just Arrived  - JIJA](https://modrinth.com/mod/jija): easy → hard
- [Server list in pause menu](https://modrinth.com/mod/server-list-in-pause-menu): easy → partial
- [Redstone Expansion](https://modrinth.com/mod/redstone-expansion): partial → easy
- [Hold For Perspective](https://modrinth.com/mod/hold-perspective): easy → partial
- [ReviveGraves](https://modrinth.com/mod/revivegraves): partial → easy
- [Simple Woodcutter](https://modrinth.com/mod/zebatek-simple-woodcutter): partial → easy
- [SmoothEat](https://modrinth.com/mod/smootheat): easy → partial
- [Animated health bar](https://modrinth.com/mod/animated-health-bar): hard → easy
- [NearVanilla Shop Directory](https://modrinth.com/mod/nearvanilla-shop-directory): hard → partial
- [KubeUI](https://modrinth.com/mod/kubeui): hard → partial
- [Bedbugs](https://modrinth.com/mod/bedbugs): partial → easy
- [Horse Power](https://modrinth.com/mod/horse-power): partial → easy
- [Craftable Spawn Eggs](https://modrinth.com/mod/craftable-eggs): easy → partial
- [Extra Villager Professions - Pyrotechnician](https://modrinth.com/mod/evp-pyrotechnician): hard → fully portable with Hopper
- [Tick Counter | Smart Counter](https://modrinth.com/mod/smart-counter): partial → easy
- [Baby Model Rewind](https://modrinth.com/mod/ar-baby-model-rewind): hard → partial
- [PreciseMainHandSynchronizationMod](https://modrinth.com/mod/mainhandsynchronization): partial → easy
- [Feeding Trough](https://modrinth.com/mod/feeding-trough): hard → fully portable with Hopper
- [soyaTierTagger](https://modrinth.com/mod/soyatiertagger): easy → partial
- [Tinted Grove](https://modrinth.com/mod/tinted-grove): partial → easy
- [Leadable Villagers](https://modrinth.com/mod/leadable-villagers): easy → partial
- [Offer Flowers Faster](https://modrinth.com/mod/offer-flowers-faster): hard → error
- [Diamond Food](https://modrinth.com/mod/diamond-food): partial → easy
- [Predicted lag overlay](https://modrinth.com/mod/predicted-lag-overlay): partial → easy
- [Game Tweaks](https://modrinth.com/mod/game-tweaks): easy → partial
- [XP Tonic](https://modrinth.com/mod/xp-tonic): partial → easy
- [Rainbow Cushion](https://modrinth.com/mod/rainbowcushion): hard → partial
- [Russian Localization Extended](https://modrinth.com/mod/russian-localization-extended): partial → easy
- [MagicCarpet](https://modrinth.com/mod/brainage-magic-carpet): easy → partial
- [soundcloud player - cloudbeats](https://modrinth.com/mod/cloudbeats-solana): hard → error
- [You Died! (Reborn)](https://modrinth.com/mod/you-died-rb): partial → hard
- [Peekaboo!](https://modrinth.com/mod/peekaboo-disguises): partial → hard
- [Fabulous Birds](https://modrinth.com/mod/fabulous-birds): partial → easy
- [MCAPIBridge](https://modrinth.com/mod/mcapibridge): hard → easy
- [zombie+](https://modrinth.com/mod/laps-zombie-variants): partial → easy
- [Vaulting](https://modrinth.com/mod/vaulting): easy → partial
- [Charcoal+](https://modrinth.com/mod/charcoalplus): partial → easy
- [Steel Progression](https://modrinth.com/mod/steel-progression): partial → can't port (license)
- [Biospheres Renewed](https://modrinth.com/mod/yatta-biospheres): easy → partial
- [Chat Upgrade](https://modrinth.com/mod/chat-upgrade): hard → partial
- [Better Pillager](https://modrinth.com/mod/better-pillager): hard → error
- [Public Teleport](https://modrinth.com/mod/public-teleport): partial → easy
- [VanillaCrafting+](https://modrinth.com/mod/vanillacraftingplus): hard → fully portable with Hopper
- [IronSkellyIronElytra](https://modrinth.com/mod/ironskellyironelytra): hard → fully portable with Hopper
- [Assorted Structures](https://modrinth.com/mod/assorted-structures): partial → hard
- [SoulsCrafter](https://modrinth.com/mod/soulscrafter): partial → easy
- [Super Recipes](https://modrinth.com/mod/super-recipes): partial → easy
- [Pale World](https://modrinth.com/mod/pale-world): hard → fully portable with Hopper
- [Factory Mechanics](https://modrinth.com/mod/factory-mechanics): hard → fully portable with Hopper
- [Quadra Gen](https://modrinth.com/mod/quadra-gen): partial → hard
- [DripStone Recipe FIX](https://modrinth.com/mod/dripstonerecipefix): hard → fully portable with Hopper
- [Countered's Nether Portals](https://modrinth.com/mod/countereds-nether-portals): hard → easy
- [Fast Items Fork](https://modrinth.com/mod/fast-items-26.2): partial → easy
- [Dye Mob Dye](https://modrinth.com/mod/dye-mob-dye): partial → easy
- [Collision Effects](https://modrinth.com/mod/collision-effects): easy → partial
- [AugmaSkyblockFixes](https://modrinth.com/mod/augmaskyblockfixes): hard → easy
- [Mosquito Menace](https://modrinth.com/mod/mosquito-menace): hard → fully portable with Hopper
- [Pakko](https://modrinth.com/mod/pakko): partial → hard
- [burial backups](https://modrinth.com/mod/burial-backups): hard → partial
- [Better Netherite Upgrade Recipe](https://modrinth.com/mod/better-upgrade-template): hard → fully portable with Hopper
- [Name Color Editor](https://modrinth.com/mod/name-color-editor): hard → error
- [Potions Stack](https://modrinth.com/mod/potions-stack): partial → hard
- [Echo Rod](https://modrinth.com/mod/pvaf): partial → easy
- [TNTier / TNT Tier](https://modrinth.com/mod/tntier): partial → easy
- [Waddle PvP Mod](https://modrinth.com/mod/waddle-pvp-mod): partial → easy
- [Critical Crates](https://modrinth.com/mod/critical-crates): partial → easy
- [AutoLogin](https://modrinth.com/mod/autologin_to_server): partial → easy
- [ViewLock](https://modrinth.com/mod/viewlock-fabric): partial → easy
- [Old School Wool](https://modrinth.com/mod/old-school-wool): hard → error
- [Autumn Drop Backport](https://modrinth.com/mod/autumn-drop-backport): partial → easy
- [Edible Coins for Villager Coin](https://modrinth.com/mod/villagercoin-ediblecoins): hard → partial
- [Hebrew Fix](https://modrinth.com/mod/hebrewfix): easy → partial
- [Hostile World](https://modrinth.com/mod/hostile-world): partial → hard
- [Mending Bob](https://modrinth.com/mod/mending-bob): partial → easy
- [MwonMod](https://modrinth.com/mod/mwonmod): hard → easy
- [Easy Monster Spawner](https://modrinth.com/mod/easy-monster-spawner): easy → partial
- [Elytra Without the End](https://modrinth.com/mod/elytra-without-the-end): hard → fully portable with Hopper
- [MCLabs Addons](https://modrinth.com/mod/mclabs-addons): easy → partial
- [Descriptive](https://modrinth.com/mod/descriptive): easy → hard
- [Soyjak Spotter](https://modrinth.com/mod/soyjak-spotter): hard → easy
- [Ally Effect](https://modrinth.com/mod/ally-effect): partial → easy
- [Rougher Environment](https://modrinth.com/mod/rougher-environment): partial → easy
- [Spyglass Zoom 26](https://modrinth.com/mod/spyzoom-26): partial → easy
- [Debug Stick Usage](https://modrinth.com/mod/debug-stick-usage): easy → partial
- [Selective Render](https://modrinth.com/mod/selective-render): hard → partial
- [PlexMod - Mineplex](https://modrinth.com/mod/plexmod): partial → hard
- [Easy Phantom Membrane](https://modrinth.com/mod/easy-phantom-membrane): easy → partial
- [Better Piglin Trades](https://modrinth.com/mod/better-piglin-trades): partial → easy
- [Unlimited Chatbox](https://modrinth.com/mod/unlimited-chatbox): hard → error
- [Weight of Steel](https://modrinth.com/mod/weight-of-steel): hard → error
- [eXc Skyblock Builder](https://modrinth.com/mod/exc-skyblock-builder): partial → easy
- [BeyondNetherite](https://modrinth.com/mod/beyondnetherite): partial → easy
- [Projectile Camera](https://modrinth.com/mod/projectile-camera): partial → easy
- [Villager Chess](https://modrinth.com/mod/villagerchess): easy → partial
- [Clutter and Homes](https://modrinth.com/mod/clutter-and-homes): easy → partial
- [All-powerful_Translator_Mod](https://modrinth.com/mod/all-powerful_translator_mod): partial → easy
- [Better Stacking](https://modrinth.com/mod/better-stacking): partial → easy
- [Quality of Horse](https://modrinth.com/mod/quality-of-horse): hard → error
- [Advanced UI Scale - Continued](https://modrinth.com/mod/ui-scale): hard → partial
- [Stellaria](https://modrinth.com/mod/stellaria-astronomy): hard → easy
- [Coords Action Bar](https://modrinth.com/mod/coords-action-bar): easy → partial
- [FreeCushionPlacement](https://modrinth.com/mod/freecushionplacement): hard → fully portable with Hopper
- [Totem Flight](https://modrinth.com/mod/totem_flight): easy → partial
- [Photographica](https://modrinth.com/mod/photographica): hard → easy
- [Pathwright](https://modrinth.com/mod/pathwright): partial → easy
- [Tuanzi'sMod](https://modrinth.com/mod/tuanzismod): partial → hard
- [Sprint By Default](https://modrinth.com/mod/sprint-by-default): easy → partial
- [Auto Torch Enhanced](https://modrinth.com/mod/auto-torch-enhanced): easy → partial
- [Dummy Items](https://modrinth.com/mod/hyper-dummy-items): partial → easy
- [Netherite Buckets](https://modrinth.com/mod/netherite-buckets-mod): partial → easy
- [Valhalla Echoes](https://modrinth.com/mod/valhalla-echoes): partial → easy
- [SharpnessTooltipFix](https://modrinth.com/mod/sharpnesstooltipfix): easy → partial
- [projectBEA](https://modrinth.com/mod/projectbea): hard → partial
- [Starter Kit: Balanced](https://modrinth.com/mod/starterkit-balanced): hard → fully portable with Hopper
- [Sodium Profiles](https://modrinth.com/mod/sodiumprofiles): hard → partial
- [EnderpearlCrossbow](https://modrinth.com/mod/enderpearlcrossbow): easy → partial
- [Tellurium](https://modrinth.com/mod/tellurium): easy → hard
- [Cobalt Age](https://modrinth.com/mod/cobaltage): partial → hard
- [Server Pack Unpriority](https://modrinth.com/mod/server-pack-unpriority): easy → partial
- [Continue Button Continued](https://modrinth.com/mod/continue-button-continued): partial → easy
- [Jumping Boats](https://modrinth.com/mod/jumping-boats): partial → easy
- [Petal](https://modrinth.com/mod/fabric_petal): partial → hard
- [Rideable Sulphur Cubes](https://modrinth.com/mod/rdsc): partial → easy
- [Actually Amazing Config Screen](https://modrinth.com/mod/actually-amazing-config-screen): hard → easy
- [Tooltips improved](https://modrinth.com/mod/tooltips-improved): partial → easy
- [nobody.jar](https://modrinth.com/mod/nobody.jar): partial → easy
- [HarderCover](https://modrinth.com/mod/hardercover): partial → hard
- [WorldBinder](https://modrinth.com/mod/worldbinder): partial → easy
- [Coloured Hearts](https://modrinth.com/mod/coloured-hearts): partial → easy
- [NoServerSideResPacksMod](https://modrinth.com/mod/noserversiderespacksmod): hard → partial
- [InterChat](https://modrinth.com/mod/interchat): partial → hard
- [Accurate Block Outline](https://modrinth.com/mod/accurate-block-outline): partial → easy
- [Happy Ghast Whistle](https://modrinth.com/mod/happyghastwhistle): partial → easy
- [Coordinates Display HUD](https://modrinth.com/mod/coordinatesdisplay): hard → fully portable with Hopper
- [Foxes & Stuff](https://modrinth.com/mod/foxes-and-stuff): partial → easy
- [Jumping Boat](https://modrinth.com/mod/jumping-boat): partial → easy
- [Resourceful](https://modrinth.com/mod/resource-ful): partial → hard
- [Librarian Insight](https://modrinth.com/mod/librarian-insight): partial → easy
- [Weeping Creeper](https://modrinth.com/mod/weeping-creeper): partial → easy
- [AuthmePasswordHider](https://modrinth.com/mod/authmepasswordhider): hard → error
- [ReLib](https://modrinth.com/mod/relib): partial → easy
- [Improved Inventory Tabs](https://modrinth.com/mod/improved-inventory-tabs): partial → easy
- [Potassium](https://modrinth.com/mod/doves-enderite): partial → hard
- [Bad Ores](https://modrinth.com/mod/bad-ores): partial → easy
- [DNDLN's Wool to Strings](https://modrinth.com/mod/dndlns-wool-to-strings): easy → partial
- [ChristCraft](https://modrinth.com/mod/christcraft): partial → hard
- [Pie Chart Ban](https://modrinth.com/mod/pie-chart-ban): easy → hard
- [Lenient Stack Size](https://modrinth.com/mod/lenient-stack-size): easy → partial
- [Better Resource Pack Menu](https://modrinth.com/mod/better-resource-pack-menu): partial → hard
- [MCAI Assistant](https://modrinth.com/mod/mcai_mod): partial → easy
- [Pronouns On Join](https://modrinth.com/mod/pronouns-on-join): easy → partial
- [Mimicry](https://modrinth.com/mod/mimicry): partial → hard
- [AnvilOrder](https://modrinth.com/mod/anvilorder): partial → easy
- [YANDO's BRUH Mod](https://modrinth.com/mod/bruh): partial → easy
- [Toggleable Clouds](https://modrinth.com/mod/toggleable-clouds): easy → hard
- [Hotbar Inventory Transfer](https://modrinth.com/mod/hotbar-inventory-transfer): easy → partial
- [Patternium](https://modrinth.com/mod/patternium): easy → partial
- [KD Overlay](https://modrinth.com/mod/kd-overlay): easy → partial
- [Redstone overpower](https://modrinth.com/mod/redstone-overpower): partial → easy
- [Ripple Leaf Decay](https://modrinth.com/mod/ripple-leaf-decay): easy → partial
- [Disable Back Perspective](https://modrinth.com/mod/disable-back-perspective): easy → partial
- [PlayerLocatorPlus 26.1 Port](https://modrinth.com/mod/playerlocatorplus-26.1-port): partial → hard
- [Land's Utilities](https://modrinth.com/mod/lands-utilities): partial → hard
- [Hide Pause Menu](https://modrinth.com/mod/hide-pause-menu): easy → partial
- [Scorch](https://modrinth.com/mod/scorch): partial → easy
- [Cheap tnt](https://modrinth.com/mod/easier-tnt): hard → fully portable with Hopper
- [No Rotation Lock](https://modrinth.com/mod/no-rotation-lock): easy → partial
- [Wolf Rules](https://modrinth.com/mod/wolf-rules): easy → hard
- [MonkeyCraft](https://modrinth.com/mod/monkeycraft): hard → partial
- [Advancement Progress Tracker](https://modrinth.com/mod/advancement-progress-tracker): hard → partial
- [Chat Tabs](https://modrinth.com/mod/chat-tabs): easy → partial
- [Sit, Lay & Crawl](https://modrinth.com/mod/sit-lay-crawl): easy → partial
- [Gear Balancer](https://modrinth.com/mod/gear-balancer): partial → easy
- [Uncrackable](https://modrinth.com/mod/uncrackable): partial → easy
- [Space Station Craft 14](https://modrinth.com/mod/space-station-craft-14): hard → partial
- [Optical (Camera Tweaks)](https://modrinth.com/mod/optical): easy → partial
- [Hold to Sprint](https://modrinth.com/mod/hold-to-sprint): easy → partial
- [Restore Mouse Acceleration](https://modrinth.com/mod/restore_mouse_acceleration): partial → hard
- [Merl](https://modrinth.com/mod/downloadableducks-merl): partial → easy
- [golem](https://modrinth.com/mod/golem-ai): partial → easy
- [NeoLoading-Vulkan-Fix](https://modrinth.com/mod/neoloading-vulkan-fix): partial → hard
- [Auto-Elytra-Switch](https://modrinth.com/mod/auto-elytra-switch): easy → partial
- [Snowball on a Stick](https://modrinth.com/mod/snowball-on-a-stick): hard → fully portable with Hopper
- [SleepVote](https://modrinth.com/mod/bedcheck): hard → error
- [Gazetteer](https://modrinth.com/mod/gazetteer): hard → easy
- [Tab+](https://modrinth.com/mod/tabplus): easy → hard
- [Soft Loader](https://modrinth.com/mod/soft-loader): hard → partial
- [Upgradeable Utilities](https://modrinth.com/mod/upgradeable-utilities): partial → easy
- [SeeThrough - Second Person Minecraft](https://modrinth.com/mod/seethrough): partial → easy
- [Better String](https://modrinth.com/mod/better-string): partial → easy
- [Project - New Wind](https://modrinth.com/mod/project-new-wind): partial → easy
- [RealAPI](https://modrinth.com/mod/realapi): partial → hard
- [SplinecartUnlocked](https://modrinth.com/mod/splinecartunlocked): easy → hard
- [T88](https://modrinth.com/mod/t88): partial → hard
- [MovableGUI](https://modrinth.com/mod/movablegui): easy → partial
- [RDPFIX](https://modrinth.com/mod/rdpfix): partial → error
- [Elytra Flight Toggle](https://modrinth.com/mod/elytraflighttoggle): easy → hard
- [Forced Render Distance](https://modrinth.com/mod/forced-render-distance): hard → fully portable with Hopper
- [Sophisticated wolves](https://modrinth.com/mod/sophisticated-wolves): partial → easy
- [AutoComplete](https://modrinth.com/mod/autocomplete-2): easy → partial
- [Tiny Potion](https://modrinth.com/mod/tinypotion): easy → partial
- [BetterMiner](https://modrinth.com/mod/betterminer): easy → partial
- [JUST SHOW ME MY TIME OF DAY!](https://modrinth.com/mod/jsmmtod): easy → partial
- [Command Escape](https://modrinth.com/mod/commandescape): easy → partial
- [Genshin Impact: Lunar Expansion](https://modrinth.com/mod/genshin-impact-lunar-expansion): partial → hard
- [Clientcommands NeoForged](https://modrinth.com/mod/clientcommands-neoforged): partial → hard
- [Auto Backup](https://modrinth.com/mod/auto-backup): partial → easy
- [SkyBlock Item List + Enhanced Storage Compatibility](https://modrinth.com/mod/skyblock-item-list-enhanced-storage-compatibility): partial → easy
- [Return by Death](https://modrinth.com/mod/return-by-death-codecraft): partial → easy
- [Ender Crop: Regrown](https://modrinth.com/mod/ender-crop-regrown): partial → easy
- [Rift Gun](https://modrinth.com/mod/rift-gun): hard → partial
- [PackFixer](https://modrinth.com/mod/packfixer): hard → easy
- [SuperAccessTransformer](https://modrinth.com/mod/superaccesstransformer): hard → error
- [Control Swap](https://modrinth.com/mod/control-swap): partial → hard
- [Whoopee](https://modrinth.com/mod/whoopee): easy → partial
- [Helpful Fletcher](https://modrinth.com/mod/helpful-flecthers): partial → easy
- [Even Faster Happy Ghasts](https://modrinth.com/mod/efhg): partial → easy
- [MineralSeeds](https://modrinth.com/mod/mineralseeds): partial → easy
- [Simple Expanded Crafting Recipes](https://modrinth.com/mod/simple-expanded-crafting-recipes): easy → partial
- [AncientCity Locator](https://modrinth.com/mod/ancientcity-locator): easy → partial
- [corpseorigin](https://modrinth.com/mod/corpseorigin): partial → hard
- [Padlocked](https://modrinth.com/mod/padlocked): partial → easy
- [DialogFix](https://modrinth.com/mod/dialogfix): hard → partial
- [Live Villages](https://modrinth.com/mod/live-villages): partial → hard
- [Beautiful Text](https://modrinth.com/mod/beautiful-text): easy → partial
- [Eternal Render](https://modrinth.com/mod/eternal-render): easy → partial
- [Farlands Nostalgia](https://modrinth.com/mod/farlands-nostalgia): hard → fully portable with Hopper
- [KeepTheFOV](https://modrinth.com/mod/keepmyfov): hard → error
- [Letterboxed](https://modrinth.com/mod/letterboxed): easy → partial
- [Hover Hints](https://modrinth.com/mod/hover-hints): partial → easy
- [No Drift](https://modrinth.com/mod/no-drift): easy → partial
- [Map Maker Utils](https://modrinth.com/mod/map-maker-utils): partial → easy
- [NeoFoxPort](https://modrinth.com/mod/neofoxport): partial → easy
- [Book Extractor](https://modrinth.com/mod/book-extractor): partial → easy
- [Village Doctor](https://modrinth.com/mod/village-doctor): partial → easy
- [Perfectionist](https://modrinth.com/mod/perfectionist): partial → easy
- [Lodestone Warps and Tp](https://modrinth.com/mod/lodestone-warps-and-tp): partial → easy
- [Storage Sacks](https://modrinth.com/mod/storagesacks): partial → easy
- [ZJS](https://modrinth.com/mod/zjs.): partial → hard
- [FootLib](https://modrinth.com/mod/footlib): partial → easy
- [Faster Block Entities](https://modrinth.com/mod/faster-block-entities): partial → easy
- [Friend+](https://modrinth.com/mod/friend-plus): hard → partial
- [Brewing and Baking](https://modrinth.com/mod/brewing-and-baking): partial → easy
- [Sheep Efficiency](https://modrinth.com/mod/sheep-efficiency): hard → partial
- [Classic Notch Apple Recipe](https://modrinth.com/mod/classic-notch-apple-recipe): hard → fully portable with Hopper
- [HideModded Continued](https://modrinth.com/mod/hidemodded-continued): hard → easy
- [CozyBirds](https://modrinth.com/mod/cozybirds): easy → hard
- [TotemLibrary](https://modrinth.com/mod/totemlibrary): easy → hard
- [NCControlUtils](https://modrinth.com/mod/nccontrolutils): easy → partial
- [Juix Resources (mod version)](https://modrinth.com/mod/juix-resources-mod-version): hard → partial
- [PhantomsBegone](https://modrinth.com/mod/phantomsbegone): hard → fully portable with Hopper
- [InstantSleep](https://modrinth.com/mod/instantsleep): partial → easy
- [Way Better Leads](https://modrinth.com/mod/way-better-leads): hard → fully portable with Hopper
- [NoShieldSlot](https://modrinth.com/mod/noshieldslot): partial → easy
- [Display Entity Hitboxes](https://modrinth.com/mod/display-entity-hitboxes): easy → hard
- [Campfire GUI](https://modrinth.com/mod/campfire-gui): easy → partial
- [Tricky Trails: Missing Blocks & Items](https://modrinth.com/mod/tricky-trails-missing-blocks-items): easy → partial
- [TotemSkin](https://modrinth.com/mod/totemskin): hard → easy
- [Ultimate Glass](https://modrinth.com/mod/ultimate-glass): easy → partial
- [Lucky Fishing](https://modrinth.com/mod/lucky-fishing): partial → easy
- [Project Niflheim](https://modrinth.com/mod/project-niflheim): partial → easy
- [Totem Guardian](https://modrinth.com/mod/totem-guardian): easy → partial
- [Hopeful: Enchanting](https://modrinth.com/mod/hopeful-enchanting): partial → easy
- [Health Fixer](https://modrinth.com/mod/healthfixer): partial → easy
- [HealthTag](https://modrinth.com/mod/healthtag): partial → easy
- [GUI Inspector](https://modrinth.com/mod/gui-inspector): hard → partial
- [Chat Calc](https://modrinth.com/mod/chat-calc-updated): easy → partial
- [SplashCycle](https://modrinth.com/mod/splashcycle): partial → easy
- [Bat Friend](https://modrinth.com/mod/bat-friend): partial → easy
- [MC-122477 Fix](https://modrinth.com/mod/mc-122477-fix): partial → easy
- [Anvil MusBox](https://modrinth.com/mod/anvil-musbox): easy → partial
- [SkyUP+](https://modrinth.com/mod/skyupplus): partial → hard
- [Paxi Extra](https://modrinth.com/mod/paxi-extra): partial → hard
- [Give Me Back MC-80476](https://modrinth.com/mod/give-me-back-mc-80476): partial → easy
- [Capey](https://modrinth.com/mod/capey): hard → partial
- [HiRes](https://modrinth.com/mod/hires): hard → partial
- [True Infinity Bow](https://modrinth.com/mod/true-infinity): easy → partial
- [Classic Villagers](https://modrinth.com/mod/classicvillagers): easy → partial
- [Totem of Undying Crafting Recipe](https://modrinth.com/mod/totem-of-undying-crafting-recipe): hard → fully portable with Hopper
- [MapCanvas](https://modrinth.com/mod/mapcanvas): partial → easy
- [Obsidian Compass](https://modrinth.com/mod/obsidian-compass): hard → fully portable with Hopper
- [Mouse Screen Keybinds](https://modrinth.com/mod/mouse-screen-keybinds): partial → easy
- [RealTimeClockUz](https://modrinth.com/mod/realtimeclockuz): partial → error
- [fidgetz](https://modrinth.com/mod/fidgetz): partial → easy
- [Lysten](https://modrinth.com/mod/lysten): partial → easy
- [Chiseled Enchanting Table — Unofficial Port](https://modrinth.com/mod/chiseled-enchanting-table-unofficial-port): partial → easy
- [⎓ᒷ⍊ᒷ∷ ↸∷ᒷᔑᒲ](https://modrinth.com/mod/fever-dream): partial → easy
- [Addity](https://modrinth.com/mod/addity): partial → hard
- [RavenNest](https://modrinth.com/mod/ravennest): hard → partial
- [Essential Mod²](https://modrinth.com/mod/essential-2): partial → hard
- [Discord Chat Link](https://modrinth.com/mod/discord-chat-link): hard → partial
- [RabbitFixMod](https://modrinth.com/mod/rabbitfixmod): partial → easy
- [Enchantment Level Language Patch – Arabic Numerals Addon](https://modrinth.com/mod/ellp-arabic): hard → partial
- [Luminous Wool](https://modrinth.com/mod/luminous-wool): partial → easy
- [RandomlyCutscene](https://modrinth.com/mod/randomlycutscene): easy → partial
- [TeamLifeBind](https://modrinth.com/mod/teamlifebind): partial → easy
- [FlexiBook](https://modrinth.com/mod/flexibook): hard → easy
- [Sign Preview](https://modrinth.com/mod/sign-preview): partial → easy
- [Cabezones!](https://modrinth.com/mod/cabezones): partial → easy
- [AFK Cinematics](https://modrinth.com/mod/afkcinematics): easy → hard
- [Researcher](https://modrinth.com/mod/researcher): hard → partial
- [ChestNet](https://modrinth.com/mod/chestnet): easy → partial
- [Wandering Trades Manager](https://modrinth.com/mod/wandering-trades-manager): hard → easy
- [MirrorMod](https://modrinth.com/mod/mirrormod): partial → easy
- [Acceleration](https://modrinth.com/mod/acceleration): easy → partial
- [DiscJockey (Fork)](https://modrinth.com/mod/discjockey-fork): easy → partial
- [Forced F1](https://modrinth.com/mod/forced-f1): easy → partial
- [The Vanilla Expansion](https://modrinth.com/mod/the-vanilla-expansion): partial → easy
- [SkyTrader](https://modrinth.com/mod/skytrader): partial → easy
- [Advanced GUI Manager](https://modrinth.com/mod/advanced-gui-manager): easy → hard
- [Old Vertical Bobbing](https://modrinth.com/mod/old-vertical-bobbing): partial → easy
- [Ores Renewed](https://modrinth.com/mod/ores-renewed): partial → easy
- [NBTSize](https://modrinth.com/mod/nbtsize): easy → partial
- [Offers+](https://modrinth.com/mod/offersplus): partial → easy
- [Useful TNT](https://modrinth.com/mod/useful_tnt): partial → easy
- [Click Pearl](https://modrinth.com/mod/click-pearl): hard → error
- [CGC Compat: PackLoader](https://modrinth.com/mod/cgc-compat-packloader): partial → easy
- [Quick-Chat](https://modrinth.com/mod/quickchatting): hard → easy
- [Nitroito's MobHeads](https://modrinth.com/mod/nitroito-mobheads): partial → easy
- [Walking Generates The World](https://modrinth.com/mod/walking-generates-the-world-kran101): easy → partial
- [VCoasters](https://modrinth.com/mod/vcoasters): hard → partial
- [MineTuner HUD](https://modrinth.com/mod/minetuner): easy → partial
- [Debug Properties Plus](https://modrinth.com/mod/debug-properties-plus): partial → hard
- [Baby Potion](https://modrinth.com/mod/baby-potion): partial → hard
- [smthsModeration](https://modrinth.com/mod/smthsmoderation): easy → partial
- [AnvilCraft: Lite](https://modrinth.com/mod/anvilcraft-lite): partial → hard
- [Old Crystals](https://modrinth.com/mod/oldcrystals): easy → partial
- [Just Clean F1](https://modrinth.com/mod/just-clean-f1): partial → easy
- [Chat Hider](https://modrinth.com/mod/galactuschathider): hard → error
- [Harpooned](https://modrinth.com/mod/harpooned): partial → easy
- [Bundle Tweak](https://modrinth.com/mod/bundle-tweak): easy → hard
- [Slab Light](https://modrinth.com/mod/slab-light): easy → partial
- [Quick_Start](https://modrinth.com/mod/quick_start): hard → easy
- [Jump Right In!](https://modrinth.com/mod/jump-right-in): hard → partial
- [Simple Changes](https://modrinth.com/mod/simple-changes): partial → easy
- [Jay's Monsters](https://modrinth.com/mod/jays-monsters): partial → easy
- [f3-sides](https://modrinth.com/mod/f3-sides): partial → hard
- [PxIgnis](https://modrinth.com/mod/pxignis): partial → easy
- [Command Runner1](https://modrinth.com/mod/command-runner1): hard → fully portable with Hopper
- [Consistant Crafting](https://modrinth.com/mod/consistant-crafting): hard → fully portable with Hopper
- [Naturalist Patched](https://modrinth.com/mod/naturalist-patched): partial → hard
- [Hidden Beacon HUD And Particles](https://modrinth.com/mod/hbhap): easy → partial
- [Abyssal Catalyst](https://modrinth.com/mod/abyssalcatalyst): hard → easy
- [Wynnrot](https://modrinth.com/mod/wynnrot): partial → hard
- [Kelp Slime Balls](https://modrinth.com/mod/kelp-slime-balls): hard → fully portable with Hopper
- [Server Side Blood Moon](https://modrinth.com/mod/server-side-blood-moon): hard → partial
- [LuxName](https://modrinth.com/mod/luxname): easy → partial
- [Quick Container Insert](https://modrinth.com/mod/quick-container-insert): partial → easy
- [Ash's Biome Blocks](https://modrinth.com/mod/biome-blocks): partial → easy
- [Entity Trajectory](https://modrinth.com/mod/entity-trajectory): hard → error
- [TotemBurst](https://modrinth.com/mod/totemburst): hard → easy
- [Color Apocalypse](https://modrinth.com/mod/color-apocalypse): partial → easy
- [Smoky Firewood](https://modrinth.com/mod/smoky-firewood): partial → easy
- [Craftoholic - Wine, Beer and Spirits](https://modrinth.com/mod/craftoholic): easy → partial
- [Chest deposit](https://modrinth.com/mod/chest-deposit): partial → easy
- [EndPortalRenderFix](https://modrinth.com/mod/endportalrenderfix): easy → partial
- [Eggs For Breakfast](https://modrinth.com/mod/eggs-for-breakfast): easy → partial
- [Asistant](https://modrinth.com/mod/asistant): hard → easy
- [Manhunt Wildcard](https://modrinth.com/mod/manhunt-wildcard): easy → partial
- [Pantry](https://modrinth.com/mod/pantry): partial → hard
- [Enchantment Level Language Patch – Roman Numerals Addon](https://modrinth.com/mod/ellp-roman): hard → partial
- [It's Donuts!](https://modrinth.com/mod/its-donuts): partial → easy
- [SBSShot](https://modrinth.com/mod/sbsshot): hard → easy
- [Solo-Lifesteal](https://modrinth.com/mod/solo-lifesteal): partial → easy
- [Transparent Item Model](https://modrinth.com/mod/transparency-puddingiv): partial → easy
- [RetroConsole](https://modrinth.com/mod/retroconsole): hard → easy
- [OreTracker](https://modrinth.com/mod/oretracker): easy → partial
- [DNDLN's Craftable Cobweb](https://modrinth.com/mod/dndlns-craftable-cobweb): easy → partial
- [Tiny Tasks](https://modrinth.com/mod/tiny-tasks): easy → partial
- [VegiLib](https://modrinth.com/mod/vegilib): partial → hard
- [Phantom Membrane Recipe](https://modrinth.com/mod/phantom-membrane-recipe): hard → fully portable with Hopper
- [Slot Glow](https://modrinth.com/mod/slot-glow): easy → partial
- [Instant Actions](https://modrinth.com/mod/instant-actions): partial → easy
- [Dropvision](https://modrinth.com/mod/dropvision): partial → hard
- [f3 time display](https://modrinth.com/mod/f3-time-display): partial → easy
- [Nickname Manager](https://modrinth.com/mod/nickname-manager): partial → easy
- [Stop Enderman Picking Up Blocks](https://modrinth.com/mod/stop-enderman-picking-up-blocks): hard → fully portable with Hopper
- [Math In chat](https://modrinth.com/mod/math-in-chat): easy → partial
- [CursedAddons](https://modrinth.com/mod/cursedaddons): partial → easy
- [Daniel's Tweaks: Skyblock Mod](https://modrinth.com/mod/daniels-tweaks): hard → easy
- [Starve No More](https://modrinth.com/mod/starve-no-more): partial → easy
- [Fancy Lanterns](https://modrinth.com/mod/fancy-lanterns): partial → easy
- [Random Placement Lite](https://modrinth.com/mod/random-placement-lite): easy → partial
- [ItemsAdderAdvancedTooltip](https://modrinth.com/mod/iaat): easy → partial
- [Improved Crystals](https://modrinth.com/mod/improved-crystals): partial → easy
- [Hide Models](https://modrinth.com/mod/hide-models): partial → easy
- [Uglifier](https://modrinth.com/mod/uglifier): partial → easy
- [SkyNames](https://modrinth.com/mod/skynames): partial → can't port (license)
- [Currents of Trade](https://modrinth.com/mod/currents-of-trade): partial → hard
- [Durability Alerts](https://modrinth.com/mod/durability-alerts-irojas): hard → error
- [Prismarine Trident Recipe](https://modrinth.com/mod/prismarine-trident-recipe): hard → fully portable with Hopper
- [CoVisualiser](https://modrinth.com/mod/covisualiser): hard → easy
- [SimpleQoL](https://modrinth.com/mod/simpleqolmod): hard → easy
- [Panda Genetics](https://modrinth.com/mod/panda-genetics): partial → easy
- [Music Viewer](https://modrinth.com/mod/music-viewer): hard → easy
- [Observing Eyeblossom](https://modrinth.com/mod/observing-eyeblossom): easy → partial
- [Mob Rate](https://modrinth.com/mod/mob-rate): easy → hard
- [No Alt+F4](https://modrinth.com/mod/no-alt-plusf4): easy → partial
- [Wikicraft Spotlight](https://modrinth.com/mod/wikicraft-spotlight): hard → partial
- [Vein Mining modern port](https://modrinth.com/mod/vein-mining-modern-port): hard → error
- [No Reverse Third Person](https://modrinth.com/mod/no-reverse-third-person): easy → partial
- [Applied Flow Analytics](https://modrinth.com/mod/applied-flow-analytics): hard → partial
- [Transportation+](https://modrinth.com/mod/transportation-plus): partial → hard
- [PlaneBirch Coal Tools](https://modrinth.com/mod/planebirch012s-coal-tools): hard → error
- [Sprint Ghast](https://modrinth.com/mod/embin-sprint_ghast): easy → partial
- [No Superflat Slimes](https://modrinth.com/mod/no-superflat-slimes): partial → easy
- [NoInvis](https://modrinth.com/mod/noinvis-yesdev): hard → error
- [Simple Flight Rings](https://modrinth.com/mod/simple-flight-rings): partial → hard
- [Elite Ores](https://modrinth.com/mod/elite-ores): partial → hard
- [hypixel chats](https://modrinth.com/mod/hypixel-chats): easy → partial
- [AuthLoger](https://modrinth.com/mod/authloger): easy → partial
- [Color Correction](https://modrinth.com/mod/color-correction): hard → easy
- [Name History](https://modrinth.com/mod/name-history): partial → error
- [Server Utility Commands](https://modrinth.com/mod/server-utility-commands): partial → hard
- [Chat Selection](https://modrinth.com/mod/chat-selection): easy → partial
- [Slick](https://modrinth.com/mod/slick-ui): partial → easy
- [Potions Addon](https://modrinth.com/mod/potions-addon): partial → easy
- [PGP-Chat](https://modrinth.com/mod/pgp-chat): partial → easy
- [Uncrafting MC](https://modrinth.com/mod/uncrafting-mc): hard → fully portable with Hopper
- [Awesome TNT](https://modrinth.com/mod/awesome-tnt): partial → easy
- [Upfall](https://modrinth.com/mod/upfall): partial → hard
- [Fix Calcite Deepslate and Tuff Rework](https://modrinth.com/mod/fix-calcite-deepslate-and-tuff-rework): hard → fully portable with Hopper
- [WTEM](https://modrinth.com/mod/wtem): partial → hard
- [SplitRightClick](https://modrinth.com/mod/splitrightclick): partial → easy
- [Hastewalk Enchantment](https://modrinth.com/mod/hastewalk-enchantment): hard → fully portable with Hopper
- [Conduit](https://modrinth.com/mod/conduit-connect): partial → easy
- [Peach Crisp (桃酥)](https://modrinth.com/mod/peach-crisp): partial → easy
- [Withered Lands](https://modrinth.com/mod/withered-lands): partial → easy
- [YouDiedReforged](https://modrinth.com/mod/youdiedreforged): partial → easy
- [Asset Browser](https://modrinth.com/mod/asset-browser): partial → easy
- [LiveMIDI](https://modrinth.com/mod/livemidi): partial → easy
- [Boshy's BTE Utils](https://modrinth.com/mod/boshys-bte-utils): hard → easy
- [CraftNotch](https://modrinth.com/mod/craftnotch): hard → error
- [Sophisticated Backpacks: Digital Storage](https://modrinth.com/mod/sophisticated-backpacks-digital-storage): hard → partial
- [InstantQuit](https://modrinth.com/mod/instantquit): partial → easy
- [build below bedrock](https://modrinth.com/mod/build-below-bedrock): easy → partial
- [TruHearts](https://modrinth.com/mod/dnbg-truhearts): easy → partial
- [Sulfur Expansion](https://modrinth.com/mod/sulfur-expansion): hard → partial
- [OregClient](https://modrinth.com/mod/oregclient): partial → hard
- [Just Enough Accidents (JEA)](https://modrinth.com/mod/just-enough-accidents): partial → hard
- [Log Obfuscator](https://modrinth.com/mod/log-obfuscator): partial → easy
- [Makemoney](https://modrinth.com/mod/makemoney): partial → easy
- [Rideable Blazes](https://modrinth.com/mod/rideable-blazes): easy → hard
- [Stunstick](https://modrinth.com/mod/stunstick): hard → error
- [Block Variant Swapper](https://modrinth.com/mod/block-variant-swapper): partial → easy
- [HotbarReplace (Unofficial port)](https://modrinth.com/mod/hotbarreplace-port): easy → partial
- [Fancy Spore Blossom Forked](https://modrinth.com/mod/fancysporeblossom-forked): hard → error
- [Pickpocket](https://modrinth.com/mod/ilove_pickpocket): hard → error
- [RipDeepslate](https://modrinth.com/mod/ripdeepslate): easy → partial
- [Enemy Lock-On](https://modrinth.com/mod/enemy-lock-on): easy → can't port (license)
- [Craft Overhaul](https://modrinth.com/mod/craft-overhaul): partial → easy
- [No Chat Autofocus](https://modrinth.com/mod/nochatautofocus): easy → partial
- [proxy-mod](https://modrinth.com/mod/proxy-mod): partial → hard
- [XandeEnchantments](https://modrinth.com/mod/xandeenchantments): hard → fully portable with Hopper
- [Parrot Sit on ArmorStand](https://modrinth.com/mod/parrot-sit-on-armorstand): partial → hard
- [SmoothChat](https://modrinth.com/mod/smoothchat-kyoroshy): easy → partial
- [BetterLANBroadcaster X](https://modrinth.com/mod/betterlanbroadcaster-x): easy → partial
- [HastyHoppers](https://modrinth.com/mod/hastyhoppers): easy → partial
- [Mount Armor Recipes](https://modrinth.com/mod/mount-armor-recipes): hard → fully portable with Hopper
- [Battery Level](https://modrinth.com/mod/battery-level): easy → partial
- [Echoes](https://modrinth.com/mod/farlands-echoes): partial → hard
- [Anon Chat](https://modrinth.com/mod/anon-chat): partial → easy
- [No Combat Elytra](https://modrinth.com/mod/johnseagull-no-combat-elytra): easy → partial
- [Mini Model](https://modrinth.com/mod/mini-model): easy → partial
- [Patchlator](https://modrinth.com/mod/patchlator): easy → partial
- [CGC Tab Pack](https://modrinth.com/mod/cgc-tab-pack): hard → partial
- [Chat-ulator](https://modrinth.com/mod/chat-ulator): easy → partial
- [Flatulence](https://modrinth.com/mod/flatulence): easy → partial
- [Mice'n Cheese](https://modrinth.com/mod/cheesies): partial → easy
- [Locolourtor](https://modrinth.com/mod/locolourtor): partial → hard
- [Camera Plugin Helper](https://modrinth.com/mod/camera-plugin-helper): hard → partial
- [Needle In A Hay Stack](https://modrinth.com/mod/needle-in-a-hay-stack): easy → partial
- [MC 305535](https://modrinth.com/mod/mc-305535): partial → easy
- [Assorted Mobs](https://modrinth.com/mod/assorted-mobs): partial → hard
- [Boss Rifts](https://modrinth.com/mod/boss-rifts): partial → easy
- [RedCheck](https://modrinth.com/mod/redcheck): partial → easy
- [Arcforge](https://modrinth.com/mod/arcforge): hard → partial
- [CubeCraft Level + Rank](https://modrinth.com/mod/cubecraft-level-rank): partial → easy
- [Dormix's Blocks](https://modrinth.com/mod/dormixs-blocks): partial → easy
- [Screenshot Path](https://modrinth.com/mod/screenshot-path): hard → partial
- [StorageBox Adapter](https://modrinth.com/mod/storagebox-adapter): hard → error
- [The weeping rift](https://modrinth.com/mod/the-weeping-rift): easy → hard
- [Old attack animation](https://modrinth.com/mod/old-attack-animation): partial → easy
- [Frosty's Sorting Depot](https://modrinth.com/mod/frostys-sorting-depot): partial → easy
- [Structurable Void](https://modrinth.com/mod/structurable-void): partial → easy
- [Spyglass key](https://modrinth.com/mod/spyglass-key): easy → partial
- [mTLS](https://modrinth.com/mod/mtls): partial → hard
- [Clearness](https://modrinth.com/mod/clearness): partial → easy
- [bratok-crosshair](https://modrinth.com/mod/bratok-crosshair): hard → error
- [MappyWall](https://modrinth.com/mod/mappywall): easy → hard
- [Vanilla Options API](https://modrinth.com/mod/embin-vanilla_options_api): hard → partial
- [Mo' Milk](https://modrinth.com/mod/mo-milk): partial → easy
- [Shatter Leaves](https://modrinth.com/mod/shatter-leaves): easy → partial
- [Teyvat Cartographia](https://modrinth.com/mod/teyvat-cartographia): hard → partial
- [Assorted Hangeables](https://modrinth.com/mod/assorted-hangeables): partial → hard
- [Input Method Restore](https://modrinth.com/mod/input-method-restore): easy → hard
- [Don't hit me](https://modrinth.com/mod/dont-hit-me-mod): easy → partial
- [Chikem Mod](https://modrinth.com/mod/chikem-mod): easy → partial
- [Improved Tooltips](https://modrinth.com/mod/improved-tooltips): partial → easy
- [Master's Simple Storage Terminal](https://modrinth.com/mod/masters-simple-storage-terminal): easy → partial
- [AI Command](https://modrinth.com/mod/ai-command): easy → partial
- [ServerTabs (TMFS)](https://modrinth.com/mod/servertabs): partial → easy
- [MC-Networking](https://modrinth.com/mod/mc-networking): hard → easy
- [Stallies Totem Counter](https://modrinth.com/mod/stallies-totem-counter): hard → error
- [Repair Command](https://modrinth.com/mod/repair-command): hard → error
- [[SSCL] Smile's Simple Config Library](https://modrinth.com/mod/sscl): partial → easy
- [Millie's Server Additions](https://modrinth.com/mod/useful-fun-server-tweaks): partial → hard
- [Village Stats](https://modrinth.com/mod/village-stats): hard → fully portable with Hopper
- [Hide My Base](https://modrinth.com/mod/hide-my-base): partial → easy
- [Locator Display](https://modrinth.com/mod/locator-display): partial → easy
- [DamageTiltReverter](https://modrinth.com/mod/damagetiltreverter): easy → partial
- [Descriptor](https://modrinth.com/mod/descriptor): partial → easy
- [Portals & Dimensions](https://modrinth.com/mod/portals-dimensions): partial → easy
- [PocketBrowser](https://modrinth.com/mod/pocketbrowser): hard → easy
- [Paritem](https://modrinth.com/mod/paritem): partial → easy
- [PPL Global chat](https://modrinth.com/mod/ppl-global-chat): easy → partial
- [Jabs Fixed Transport](https://modrinth.com/mod/jabs-fixed-transport): partial → hard
- [World Size](https://modrinth.com/mod/world-size): partial → easy
- [Exile Respawn](https://modrinth.com/mod/exile-respawn): partial → easy
- [KaizoMC](https://modrinth.com/mod/kaizomc): partial → easy
- [GameCorruptor9000](https://modrinth.com/mod/gamecorruptor9000): partial → hard
- [Chat History Tracker](https://modrinth.com/mod/chat-history-tracker): partial → easy
- [FusionFix](https://modrinth.com/mod/fusionfix): hard → partial
- [Slow Rockets](https://modrinth.com/mod/slow-rockets): partial → easy
- [RandomSize](https://modrinth.com/mod/randomsize): easy → partial
- [Admin Command Block](https://modrinth.com/mod/admin-command-block): partial → easy
- [Cured Flesh](https://modrinth.com/mod/cured-flesh): hard → partial
- [Ultimate YouTube Mod](https://modrinth.com/mod/ultimate-youtube-mod): hard → easy
- [Anti InstaBreak](https://modrinth.com/mod/anti-instabreak): partial → error
- [RB's Survival Tweaks](https://modrinth.com/mod/rbs-survival-tweaks): partial → easy
- [Ime Warmup](https://modrinth.com/mod/ime-warmup): partial → hard
- [Phantomanta](https://modrinth.com/mod/phantomanta): partial → easy
- [FixMySpawnR](https://modrinth.com/mod/fixmyspawnr): hard → partial
- [Celestial Adventure](https://modrinth.com/mod/celestial_adventure): partial → easy
- [Bloomworks](https://modrinth.com/mod/bloomworks): partial → easy
- [Cytooxien Tooltips](https://modrinth.com/mod/cytooxientooltips): partial → easy
- [Vanilla Plus Enchantments](https://modrinth.com/mod/vanilla-plus-enchantments): partial → easy
- [nullie's FPS Benchmark](https://modrinth.com/mod/nullies-fps-tester): partial → hard
- [Remind Me](https://modrinth.com/mod/remind-me): partial → easy
- [mapsyncer-rebuild](https://modrinth.com/mod/mapsyncer-rebuild): partial → easy
- [NotEnoughPalette](https://modrinth.com/mod/notenoughpalette): hard → partial
- [BongoCube](https://modrinth.com/mod/bongocube): easy → partial
- [SoundSight](https://modrinth.com/mod/soundsight): easy → hard
- [fixpot's Server Playtime](https://modrinth.com/mod/fixpots-server-playtime): partial → hard
- [-DoubleJump-](https://modrinth.com/mod/doublejump): easy → partial
- [Pyro](https://modrinth.com/mod/pyros): partial → easy
- [Bedrock Recipes Arrows](https://modrinth.com/mod/bedrock-recipes): partial → easy
- [ShulkerLayers](https://modrinth.com/mod/shulkerlayers): easy → partial
- [Fast Recipe Crafting](https://modrinth.com/mod/fast-recipe-crafting): easy → partial
- [RetroEra](https://modrinth.com/mod/retroera): hard → fully portable with Hopper
- [Mycelium Leather](https://modrinth.com/mod/mycelium-leather): partial → hard
- [Talking mobs](https://modrinth.com/mod/talking-mobs): hard → easy
- [Bat & Blooms](https://modrinth.com/mod/bat-blooms): partial → easy
- [Laser Excavator](https://modrinth.com/mod/laser-excavator): hard → partial
- [Avali Nexus](https://modrinth.com/mod/avalinexus): partial → hard
- [Seasonal Visuals](https://modrinth.com/mod/seasonal-visuals): easy → partial
- [Lous temperature](https://modrinth.com/mod/lous-temperature): hard → error
- [Ent's Copper Rails](https://modrinth.com/mod/ents-copper-rails): partial → easy
- [Misc Mining](https://modrinth.com/mod/misc-mining): hard → partial
- [Endrise](https://modrinth.com/mod/endrise): partial → easy
- [Anti client crasher](https://modrinth.com/mod/anti-client-crasher): partial → easy
- [Toggleable Lanterns](https://modrinth.com/mod/toggleable-lanterns): easy → partial
- [MineSino](https://modrinth.com/mod/minesino): hard → easy
- [QuickGlance](https://modrinth.com/mod/quickglance): partial → easy
- [Beacon Tinted Glass](https://modrinth.com/mod/beacon-tinted-glass): partial → easy
- [Welcome+](https://modrinth.com/mod/welcomeplus): easy → partial
- [Satiscraftory](https://modrinth.com/mod/satisfactory-mod): hard → partial
- [Witless Additions](https://modrinth.com/mod/witless-additions): partial → easy
- [QuickPing](https://modrinth.com/mod/quickping-ash): hard → error
- [Enchantment Broker](https://modrinth.com/mod/enchantment-broker): partial → easy
- [Falensa Enchants](https://modrinth.com/mod/falensa-enchants): hard → fully portable with Hopper
- [Midi Player: Brass Edition](https://modrinth.com/mod/midi-player-brass-edition): partial → easy
- [Jabs Fixed Enchanting](https://modrinth.com/mod/jabs-fixed-enchanting): partial → hard
- [Rype's Auto Grindstoner](https://modrinth.com/mod/rypes-auto-grindstoner): easy → partial
- [AutoFly](https://modrinth.com/mod/autofly): easy → partial
- [Tab Name Dimmer](https://modrinth.com/mod/tab-name-dimmer): partial → easy
- [LMT](https://modrinth.com/mod/lmt): partial → easy
- [Cozy Campfire](https://modrinth.com/mod/cozy-campfire-sincerelyuq): hard → fully portable with Hopper
- [Custom GUI Resizer](https://modrinth.com/mod/custom-gui-size): hard → easy
- [Custom Locator Color](https://modrinth.com/mod/custom-locator-color): easy → partial
- [Music to my Ears](https://modrinth.com/mod/music-to-my-ears): partial → easy
- [Faerie Realm](https://modrinth.com/mod/faerie-realm): partial → easy
- [Window to Reality](https://modrinth.com/mod/window-to-reality): partial → hard
- [RomanNumeralToNumbers](https://modrinth.com/mod/ixto9): easy → partial
- [More Debug Info!](https://modrinth.com/mod/moref3): partial → hard
- [Super Drag Drop](https://modrinth.com/mod/superdragdrop): partial → easy
- [Alignment Keys](https://modrinth.com/mod/alignment-keys): partial → easy
- [Cukkoo's Quality of Life](https://modrinth.com/mod/cukkoos-quality-of-life): easy → hard
- [API Bridge](https://modrinth.com/mod/api-bridge): hard → easy
- [Pocket Tunes](https://modrinth.com/mod/pocket-tunes): partial → easy
- [Ale_256's custom window title](https://modrinth.com/mod/ale_256s-custom-window-title): easy → partial
- [Missingno Fix](https://modrinth.com/mod/missingno-fix): hard → partial
- [Refreshed Advancements](https://modrinth.com/mod/refreshed-advancements): partial → easy
- [World Share](https://modrinth.com/mod/share-world): partial → easy
- [I hate trophy fishing](https://modrinth.com/mod/i-hate-trophy-fishing): hard → partial
- [Clear Bobber](https://modrinth.com/mod/clear-bobber): partial → easy
- [Mild](https://modrinth.com/mod/mild): easy → partial
- [Miner Creepers](https://modrinth.com/mod/miner-creepers): easy → hard
- [Safer Bed](https://modrinth.com/mod/safer-bed): easy → partial
- [Alphabetized Spawn Eggs](https://modrinth.com/mod/alphabetized-spawn-eggs): easy → partial
- [Jabs Fixed World and UI](https://modrinth.com/mod/jabs-fixed-world-and-ui): partial → hard
- [OldEndGen (end rings)](https://modrinth.com/mod/oldendgen): partial → easy
- [old-gui](https://modrinth.com/mod/old-gui): partial → hard
- [Faster Minecarts 69](https://modrinth.com/mod/faster-minecarts-69): partial → easy
- [Dandruff](https://modrinth.com/mod/dandruff): easy → partial
- [Mending Tracker](https://modrinth.com/mod/mending-tracker): easy → hard
- [No combat Logging](https://modrinth.com/mod/no-combat-logging): easy → partial
- [Leadlight](https://modrinth.com/mod/leadlight): partial → easy
- [Caustics](https://modrinth.com/mod/caustics): hard → partial
- [Hide Downgrade Warning](https://modrinth.com/mod/hide-downgrade-warning): hard → error
- [Villager Connect Four](https://modrinth.com/mod/villagerconnectfour): easy → partial
- [Loot Protection](https://modrinth.com/mod/loot-protection): partial → easy
- [Cheaper glass bottles](https://modrinth.com/mod/cheaper-glass-bottles): hard → fully portable with Hopper
- [CTD Screenie](https://modrinth.com/mod/ctd-screenie): hard → easy
- [Christmas Jolly 2026](https://modrinth.com/mod/xmasjolly26): partial → hard
- [CopyPasteBooks](https://modrinth.com/mod/copypastebooks): partial → easy
- [Random Placement](https://modrinth.com/mod/random-placement): easy → partial
- [Mod Menu Click Sound Fix](https://modrinth.com/mod/mod-menu-click-sound-fix): partial → easy
- [WorldTweaker](https://modrinth.com/mod/worldtweaker): partial → easy
- [FOVEffects+](https://modrinth.com/mod/foveffectsplus): easy → partial
- [Warped Wart](https://modrinth.com/mod/warped-wart): easy → hard
- [MyChatEmotes](https://modrinth.com/mod/mychatemotes): hard → easy
- [Resin Gun](https://modrinth.com/mod/resin-gun): hard → fully portable with Hopper
- [Meshify](https://modrinth.com/mod/meshify): partial → easy
- [Easy Item Positions](https://modrinth.com/mod/easy-item-positions): hard → partial
- [SerendiModGuarder](https://modrinth.com/mod/serendimodguarder): partial → easy
- [Simple Fullbright](https://modrinth.com/mod/simple-fullbright_): easy → partial
- [AutoPlayer](https://modrinth.com/mod/autoplayer): hard → easy
- [Smaller Maps](https://modrinth.com/mod/smaller-maps): partial → easy
- [MicroTimingReplay](https://modrinth.com/mod/microtimingreplay): partial → easy
- [Blacksmith's Library](https://modrinth.com/mod/blacksmiths-library): hard → fully portable with Hopper
- [Cheaper Spyglasses](https://modrinth.com/mod/cheaper-spyglasses): hard → fully portable with Hopper
- [ImproveMyMenus](https://modrinth.com/mod/improvemymenus): partial → hard
- [Clear Chat](https://modrinth.com/mod/clear-chat): easy → partial
- [Aqua Aspect](https://modrinth.com/mod/aqua-aspect): hard → fully portable with Hopper
- [immobilize happy ghast](https://modrinth.com/mod/immobilize-happy-ghast): easy → partial
- [Start Reroll](https://modrinth.com/mod/start-reroll): partial → easy
- [Villager Checkers](https://modrinth.com/mod/villagercheckers): easy → partial
- [Mac Integration](https://modrinth.com/mod/mac-integration): partial → hard
- [Discify](https://modrinth.com/mod/discify-2): partial → easy
- [Zombification Potion](https://modrinth.com/mod/zombification-potion): partial → easy
- [Player Golems](https://modrinth.com/mod/player-golems): partial → easy
- [SimpleEyeLine](https://modrinth.com/mod/simpleeyeline): partial → easy
- [Fab's Server Tweaks](https://modrinth.com/mod/fabs-server-tweaks): partial → hard
- [Emeralds to Rubies](https://modrinth.com/mod/emeralds-to-rubies): hard → error
- [Mistborn Curios](https://modrinth.com/mod/mistborn-curios): hard → partial
- [Subtly Wild](https://modrinth.com/mod/subtly-wild): partial → hard
- [VirtualKeys](https://modrinth.com/mod/virtualkeys): easy → partial
- [Frappé](https://modrinth.com/mod/frappe): hard → partial
- [Axolotl Bucket Fix](https://modrinth.com/mod/axolotl-bucket-fix-enc): partial → easy
- [BetterChat](https://modrinth.com/mod/better_chat): easy → hard
- [Automatic Tools Swapping](https://modrinth.com/mod/automatic-tools-swapping): easy → partial
- [Singleplayer Anticheat](https://modrinth.com/mod/singleplayer-anticheat): partial → easy
- [Tiny Ghasts](https://modrinth.com/mod/tiny-ghasts): partial → hard
- [Craftable Light Blocks](https://modrinth.com/mod/craftable-light-blocks-von_to): partial → easy
- [Vexo](https://modrinth.com/mod/vexo-mod): hard → partial
- [ParticleResizer](https://modrinth.com/mod/particleresizer): partial → error
- [BenchBurner](https://modrinth.com/mod/benchburner): hard → easy
- [Hopper Filter](https://modrinth.com/mod/hopper-filter-1zidy3bc): hard → error
- [QuietFrame](https://modrinth.com/mod/quietframe): easy → hard
- [Inconvenient Inventory](https://modrinth.com/mod/inconvenient-inventory): partial → easy
- [WebP Screenshots](https://modrinth.com/mod/webp-screenshots): easy → hard
- [Connector Recipe Bridge](https://modrinth.com/mod/connector-recipe-bridge): partial → easy
- [Jabs Fixed Mobs and Blocks](https://modrinth.com/mod/jabs-fixed-mobs-and-blocks): partial → hard
- [ClientTime](https://modrinth.com/mod/clienttime_): easy → partial
- [Parley](https://modrinth.com/mod/parley): easy → partial
- [Command Pouch](https://modrinth.com/mod/command-pouch): partial → easy
- [HasteAnimFix](https://modrinth.com/mod/hasteanimfix): easy → hard
- [LegacySneak](https://modrinth.com/mod/legacysneak): partial → hard
- [Shush](https://modrinth.com/mod/shush-mod): easy → partial
- [Day Bed](https://modrinth.com/mod/day_night_bed): partial → easy
- [MCCI Tweaks](https://modrinth.com/mod/mcci-tweaks): partial → easy
- [Hardcore Additions](https://modrinth.com/mod/snakich-hardcore-additions): partial → easy
- [Quick Switch (S,W)](https://modrinth.com/mod/quick-switch-sw): partial → easy
- [Retrospect · Dimensions](https://modrinth.com/mod/retrospect-dimensions): hard → easy
- [Enchanting - Chiseled](https://modrinth.com/mod/enchanting-chiseled): partial → easy
- [Hitbox Focus](https://modrinth.com/mod/hitbox-focus): partial → easy
- [Bricks N' Blocks](https://modrinth.com/mod/bricks-n-blocks): partial → easy
- [Entangled Chests](https://modrinth.com/mod/entangled-chests): partial → easy
- [DoubaoAI](https://modrinth.com/mod/doubaoai): partial → hard
- [Wildercord](https://modrinth.com/mod/wildercord): partial → hard
- [Bucket of Ender Dragon](https://modrinth.com/mod/bucket-of-ender-dragon): partial → easy
- [Snake Game](https://modrinth.com/mod/snake-game): easy → partial
- [ShiftClickFix](https://modrinth.com/mod/shiftclickfix): easy → partial
- [Bodyguard Reinvented](https://modrinth.com/mod/bodyguard-reinvented): partial → easy
- [Maces+](https://modrinth.com/mod/maces-plus): partial → easy
- [VillagersB](https://modrinth.com/mod/villagersb): easy → partial
- [Slime Chunk Manager](https://modrinth.com/mod/slimechunkmanager): easy → partial
- [Doublejump](https://modrinth.com/mod/vanilla-double-jump): easy → partial
- [Heavy Cannonworks](https://modrinth.com/mod/heavy-cannonworks): hard → fully portable with Hopper
- [creative-hit-mod](https://modrinth.com/mod/creative-hit-mod): hard → error
- [Blue...](https://modrinth.com/mod/blue...): partial → easy
- [Craftrock](https://modrinth.com/mod/craftrock): hard → error
- [Spear Skeletons](https://modrinth.com/mod/spear-skeletons): hard → partial
- [Placeable Maps](https://modrinth.com/mod/placeable-maps): partial → easy
- [PlayerActionLogger (PAL)](https://modrinth.com/mod/playeractionlogger): easy → hard
- [Trade School](https://modrinth.com/mod/tradeschool): partial → easy
- [Tradable Discs](https://modrinth.com/mod/tradable-discs): easy → partial
- [Exchange](https://modrinth.com/mod/exchange): partial → hard
- [Fire Sprinkler](https://modrinth.com/mod/fire-sprinkler): easy → partial
- [Loquat Madness](https://modrinth.com/mod/loquat-madness): partial → easy
- [Tepox Trade Cycler](https://modrinth.com/mod/tepox-trade-cycler): partial → easy
- [Block Tales Discs](https://modrinth.com/mod/block-tales-discs): partial → easy
- [Only Silk Touch Ender Chest](https://modrinth.com/mod/only-silk-touch-ender-chest): hard → error
- [Bouncy as a Sulfur Cube](https://modrinth.com/mod/bouncy-as-a-sulfur-cube): hard → fully portable with Hopper
- [Date Your Ponies](https://modrinth.com/mod/dyp): partial → easy
- [Stacked Actionbar Messages](https://modrinth.com/mod/stacked-actionbar-messages): easy → partial
- [Blaze3DLinuxFix](https://modrinth.com/mod/blaze3dlinuxfix): easy → partial
- [Crossy Blocks](https://modrinth.com/mod/crossyblocks): hard → easy
- [Real Axolotl Buckets](https://modrinth.com/mod/real-axolotl-buckets): easy → partial
- [BetterChatReborn](https://modrinth.com/mod/betterchatreborn): partial → hard
- [TitleMenuFix](https://modrinth.com/mod/titlemenufix): partial → easy
- [Lowercase Commands](https://modrinth.com/mod/lowercase-commands): easy → hard
- [No Elytra Flight](https://modrinth.com/mod/better-no-elytra-flight): hard → easy
- [PetMod](https://modrinth.com/mod/petmod): easy → hard
- [Shulker Stalker](https://modrinth.com/mod/shulkerstalker): partial → easy
- [Screenshot Relocator](https://modrinth.com/mod/screenshot-relocator): easy → partial
- [No Gibberish](https://modrinth.com/mod/no-gibberish): easy → partial
- [Brewing Insight](https://modrinth.com/mod/brewing-insight): partial → easy
- [The World Has Achievements](https://modrinth.com/mod/the-world-has-achievements): partial → easy
- [Amber](https://modrinth.com/mod/amber-fork): hard → partial
- [Blast Travel: Enhanced](https://modrinth.com/mod/blast-travel-enhanced): easy → hard
- [Linked Vanilla Chests](https://modrinth.com/mod/linked-vanilla-chests): partial → easy
- [Modern port of ToolTip Fix](https://modrinth.com/mod/modern-port-of-tooltip-fix): partial → easy
- [Intrinsic](https://modrinth.com/mod/intrinsic): hard → easy
- [Resume](https://modrinth.com/mod/resume): hard → easy
- [Tea Paradise](https://modrinth.com/mod/tea-paradise): partial → easy
- [TNT Optimiser](https://modrinth.com/mod/tntoptimiser): partial → easy
- [Better Game Rules](https://modrinth.com/mod/better-game-rules): partial → hard
- [Ghilliesuit](https://modrinth.com/mod/ghilliesuit): easy → partial
- [EdgelessChatScreen rework](https://modrinth.com/mod/ecs-rework): easy → hard
- [Omnixerio Building](https://modrinth.com/mod/omnixerio-building): partial → easy
- [No Mining Without Tools](https://modrinth.com/mod/nmwt): easy → partial
- [Sedq's Invisible Particle Exception](https://modrinth.com/mod/invis-particle-exception): easy → partial
- [Hreturn](https://modrinth.com/mod/hreturn): easy → partial
- [Game Mod](https://modrinth.com/mod/game_mod): hard → error
- [GIF Screenshots](https://modrinth.com/mod/gif-screenshots): hard → easy
- [F3 Editor](https://modrinth.com/mod/f3-editor): partial → hard
- [Minesweeper](https://modrinth.com/mod/mcsweeper): easy → partial
- [NotifReminder](https://modrinth.com/mod/notifreminder): easy → partial
- [Rebased Numbers](https://modrinth.com/mod/rebased_numbers): partial → easy
- [Disable Totems](https://modrinth.com/mod/disable-totems): easy → hard
- [All The Logs](https://modrinth.com/mod/all-the-logs): hard → partial
- [Ghost Sky](https://modrinth.com/mod/ghost-sky): partial → hard
- [Stream Chat Overlay](https://modrinth.com/mod/sco): hard → easy
- [Chat autocomplete](https://modrinth.com/mod/chat-autocomplete): easy → partial
- [Darkness Engine](https://modrinth.com/mod/darkness-engine): partial → easy
- [Dimension Level Weather](https://modrinth.com/mod/dimension-level-weather): partial → easy
- [Death Note MC](https://modrinth.com/mod/death-note-mc): easy → partial
- [Better Than Boats](https://modrinth.com/mod/better_than_boats): partial → easy
- [Europium](https://modrinth.com/mod/europium-mod): easy → partial
- [Sponge Plus](https://modrinth.com/mod/sponge-plus): easy → partial
- [Universal Voice Chat](https://modrinth.com/mod/uvc): partial → easy
- [P&Z x LambDynamicLigths](https://modrinth.com/mod/pz-compatibility-with-lamb): hard → partial
- [Alternate Dimension](https://modrinth.com/mod/alternatedimension): hard → partial
- [Suppressed](https://modrinth.com/mod/suppressed): partial → hard
- [Flight Window](https://modrinth.com/mod/flight-window): easy → partial
- [Biome in a Bottle](https://modrinth.com/mod/biomemancy): partial → easy
- [fishstiz' Game Rules](https://modrinth.com/mod/fishstiz-gamerules): partial → hard
- [Structure Spread Tweaks](https://modrinth.com/mod/structure-spread-tweaks): easy → partial
- [Doublejump enchant](https://modrinth.com/mod/doublejump-enchant): easy → partial
- [NoString](https://modrinth.com/mod/nostrings): partial → easy
- [Auto block crafter](https://modrinth.com/mod/auto-block-crafter-mod): hard → easy
- [Reap](https://modrinth.com/mod/reap): partial → easy
- [Mute on Minimize](https://modrinth.com/mod/mute-on-minimize): easy → partial
- [Pocket Mansion](https://modrinth.com/mod/pocket-mansion): easy → hard
- [Dark Universe](https://modrinth.com/mod/dark-universe): hard → easy
- [Improved Advancements Screen](https://modrinth.com/mod/improved-advancements-screen): partial → easy
- [Invisible Item Frames](https://modrinth.com/mod/invisible-item-frames-von_to): partial → easy
- [Simulated Apothic Spawners](https://modrinth.com/mod/simulated-apothic-spawners): partial → hard
- [Craftable honey bottles](https://modrinth.com/mod/craftable-honey-bottles): hard → fully portable with Hopper
- [Mods Updater](https://modrinth.com/mod/mods_updater): partial → easy
- [FlowRanks](https://modrinth.com/mod/flowranks): hard → error
- [BearMetal Carts](https://modrinth.com/mod/bearmetal-carts): partial → easy
- [enchantments enhanced](https://modrinth.com/mod/enchantments-enhanced): easy → partial
- [Oxaze](https://modrinth.com/mod/oxaze): partial → easy
- [Client Entities Lib](https://modrinth.com/mod/client-entities): partial → easy
- [Mellifera](https://modrinth.com/mod/mellifera): partial → easy
- [Cleanshot, No F1.](https://modrinth.com/mod/cleanshot-no-f1.): hard → error
- [Magic Bell (Terraria's Magic Mirror)](https://modrinth.com/mod/magic-bell-mirror-mod): hard → fully portable with Hopper
- [Configurable Sponge](https://modrinth.com/mod/configurable-sponge): hard → partial
- [Ants, Ants and more Ants](https://modrinth.com/mod/ants-ants-and-more-ants): hard → easy
- [Highlight 'em all](https://modrinth.com/mod/highlight-em-all): partial → easy
- [Graceful Mining](https://modrinth.com/mod/graceful-mining): easy → partial
- [Waypoints Vanillafied](https://modrinth.com/mod/waypoints-vanillafied): partial → easy
- [MChangeHighlighter](https://modrinth.com/mod/mchangehighlighter): hard → easy
- [Keep Me Sprinted!](https://modrinth.com/mod/keep-me-sprinted): easy → partial
- [Soft Curtains](https://modrinth.com/mod/soft-curtains): easy → partial
- [Progression Plus](https://modrinth.com/mod/progressionplusmod): easy → partial
- [QuestBridge](https://modrinth.com/mod/questbridge): partial → easy
- [TCE: Unofficial Port](https://modrinth.com/mod/tce-unofficial-port): hard → fully portable with Hopper
- [Consistent Quartz & Amethyst](https://modrinth.com/mod/consistent-quartz): partial → easy
- [GTB Tab Stats](https://modrinth.com/mod/gtb-tab-stats): partial → easy
- [Ancient Tomes](https://modrinth.com/mod/ancient_tomes): partial → easy
- [The Start Mod](https://modrinth.com/mod/the-start-mod): partial → easy
- [Balance Silverfishes](https://modrinth.com/mod/balance-silverfishes): hard → fully portable with Hopper
- [Locatix](https://modrinth.com/mod/locatix): easy → hard
- [Classic Potion+](https://modrinth.com/mod/classic-potion): hard → error
- [XRush](https://modrinth.com/mod/xrush): partial → hard
- [adaptive advancements](https://modrinth.com/mod/adaptive-advancements): hard → partial
- [Better Safe Bed modern port](https://modrinth.com/mod/better-safe-bed-modern-port): partial → easy
- [True Seed Randomizer](https://modrinth.com/mod/true-seed-randomizer): partial → easy
- [What Is He Doing? (Discord Webhook)](https://modrinth.com/mod/what-is-he-doing): hard → partial
- [Smart Maid](https://modrinth.com/mod/smartmaid): partial → hard
- [Hide filled sulfurcubes](https://modrinth.com/mod/hide-filled-sulfurcubes): hard → fully portable with Hopper
- [Better Blood Moon](https://modrinth.com/mod/better-blood-moon): hard → easy
- [Sound Mixer](https://modrinth.com/mod/sound-mixer): partial → easy
- [RegionCast](https://modrinth.com/mod/regioncast): hard → easy
- [Zap's Model Only Resources](https://modrinth.com/mod/zmor): partial → easy
- [smelting touchs](https://modrinth.com/mod/smelting-touchs): easy → partial
- [Forbidden Portals](https://modrinth.com/mod/forbidden-portals): partial → easy
- [Radium Scoreboard Spoofer](https://modrinth.com/mod/radium-scoreboard-spoofer): partial → easy
- [Elytra Limiter](https://modrinth.com/mod/elytra-limiter): easy → partial
- [Dynamic Chests](https://modrinth.com/mod/dynamic-chests): easy → partial
- [DIfficulty Overhaul](https://modrinth.com/mod/difficulty-overhaul): partial → hard
- [Screenshot Address](https://modrinth.com/mod/screenshotaddress): easy → partial
- [Who Provide This Keybind?](https://modrinth.com/mod/who-provide-this-keybind): partial → easy
- [Frencore's Silkbound](https://modrinth.com/mod/frencores-silkbound): easy → partial
- [NonUpdateReForged](https://modrinth.com/mod/nonupdatereforged): hard → error
- [Pangu Spacing](https://modrinth.com/mod/pangu-spacing): partial → hard
- [Ender Tools](https://modrinth.com/mod/ender-tools): easy → hard
- [Cursed Compass](https://modrinth.com/mod/cursed-compass): partial → easy
- [Biome Grid Viewer](https://modrinth.com/mod/bgv): hard → easy
- [Soft Canopy](https://modrinth.com/mod/soft-canopy): easy → partial
- [Variable Sprint](https://modrinth.com/mod/variablesprint): easy → partial
- [Fool's Barrel](https://modrinth.com/mod/foolsbarrel): hard → fully portable with Hopper
- [Copper Golems: Mend ’Em & Send ’Em](https://modrinth.com/mod/copper-golems-mend-em-send-em): partial → easy
- [I Wanna Spawn There](https://modrinth.com/mod/i-wanna-spawn-there): easy → hard
- [Underground Beacon](https://modrinth.com/mod/underground-beacon): partial → easy
- [ThrowAnything - mod](https://modrinth.com/mod/throwanything-mod): partial → easy
- [RedBandna's Fixed](https://modrinth.com/mod/redbandnas-fixed): partial → hard
- [Flight Potions](https://modrinth.com/mod/flight-potions): easy → partial
- [Arca1n's Pacifist Nightmare](https://modrinth.com/mod/arca1ns-pacifist-nightmare): partial → easy
- [Panorium](https://modrinth.com/mod/panorium): hard → easy
- [Polite Creeper](https://modrinth.com/mod/polite-creeper): easy → hard
- [Tums](https://modrinth.com/mod/tums): partial → hard
- [Gourmand](https://modrinth.com/mod/gourmand): partial → hard
- [Feature Remover](https://modrinth.com/mod/feature-remover): partial → easy
- [Better Trim Tooltips modern port](https://modrinth.com/mod/better-trim-tooltips-modern-port): partial → easy
- [FastCraft](https://modrinth.com/mod/fastcraftmod): partial → easy
- [Frog Eat Any Entity](https://modrinth.com/mod/frog-eat-any-entity): partial → easy
- [Happy Ghast Pro](https://modrinth.com/mod/happy-ghast-pro): partial → easy
- [Notch's Versioning](https://modrinth.com/mod/notchs-versioning): hard → partial
- [Assorted 8-Bit Mobs](https://modrinth.com/mod/assorted-8-bit-mobs): partial → hard
- [Hypixel Old Symbols](https://modrinth.com/mod/hypixel-old-symbols): hard → partial
- [Beacon Blocker](https://modrinth.com/mod/beacon-blocker): partial → easy
- [Solid Cubes](https://modrinth.com/mod/solid-cubes): hard → easy
- [Zoberr's Overhaul](https://modrinth.com/mod/zoberrstoolsandarmour): hard → error
- [SoarBoisterously](https://modrinth.com/mod/soarboisterously): easy → partial
- [Forged In Damasucs (Now on 1.21.1)](https://modrinth.com/mod/forged-in-damasucs): partial → easy
- [Ovomorphosis](https://modrinth.com/mod/ovomorphosis): partial → hard
- [Toggle Chat Mod](https://modrinth.com/mod/toggle-chat-mod): partial → easy
- [Handy Tables](https://modrinth.com/mod/handy-tables): partial → easy
- [Genie Lamp Unofficial  port](https://modrinth.com/mod/genie-lamp-1.21.1-neoforge-port): partial → easy
- [Parallax Panorama](https://modrinth.com/mod/parallax-panorama): easy → partial
- [chikiwapis-economy](https://modrinth.com/mod/chikiwapis-economy): partial → easy
- [Polypore](https://modrinth.com/mod/polypore): partial → easy
- [Shareware Vision](https://modrinth.com/mod/shareware): partial → hard
- [WorldVault](https://modrinth.com/mod/worldvault): partial → easy
- [Inventory Manager](https://modrinth.com/mod/johnseagull-inventory-manager): easy → partial
- [Extra Enchantry](https://modrinth.com/mod/extra-enchantry): partial → easy
- [Disable Command History](https://modrinth.com/mod/disable-command-history): partial → hard
- [See Sign From Far!](https://modrinth.com/mod/see-sign-from-far): easy → partial
- [Ghast Glide](https://modrinth.com/mod/ghast-glide): partial → hard
- [Iron Quarry](https://modrinth.com/mod/iron-quarry): hard → partial
- [Scyap's Fog Begone Mod](https://modrinth.com/mod/scyap-fog-begone-mod): easy → partial
- [Alt Gr(eatness)](https://modrinth.com/mod/alt-greatness): hard → error
- [Winter Wonderland](https://modrinth.com/mod/winter-dimensions): hard → easy
- [Legacy Logo](https://modrinth.com/mod/legacy-logo): partial → easy
- [Block Image Renderer](https://modrinth.com/mod/block-image-renderer): hard → easy
- [Display Shelves](https://modrinth.com/mod/display-shelves): partial → easy
- [Fireside](https://modrinth.com/mod/fireside): partial → easy
- [Skyblock Itemtracker](https://modrinth.com/mod/skyblock-itemtracker): hard → error
- [GBM](https://modrinth.com/mod/gbm): hard → partial
- [Chicharrones](https://modrinth.com/mod/chicharrones): partial → easy
- [Flight Disabler](https://modrinth.com/mod/flight-disabler): easy → partial
- [Despawn Blink](https://modrinth.com/mod/despawn-blink): partial → easy
- [Tater](https://modrinth.com/mod/tater): partial → easy
- [Ender Undertow](https://modrinth.com/mod/ender-undertow): partial → easy
- [Pet Harness](https://modrinth.com/mod/pet-harness): partial → easy
- [VoidWeaverMod](https://modrinth.com/mod/voidweavermod): partial → hard
- [mm fix(mac mouse scroll)](https://modrinth.com/mod/mm-fixmac-mouse-scroll): easy → partial
- [Better Health Indicators](https://modrinth.com/mod/better-health-indicators): hard → easy
- [QuickClock](https://modrinth.com/mod/quickclock): hard → error
- [SpecialModelLoader Updated](https://modrinth.com/mod/specialmodelloader-updated): hard → partial
- [Doze](https://modrinth.com/mod/doze-by-banci): partial → easy
- [No Projectile I-Frames](https://modrinth.com/mod/no-projectile-i-frames): easy → partial
- [Real18](https://modrinth.com/mod/real18): partial → easy
- [Hostility Staff](https://modrinth.com/mod/hostility-staff): hard → easy
- [SpideySense](https://modrinth.com/mod/spideysense): hard → partial
- [SmartScreenshot](https://modrinth.com/mod/smartscreenshot): hard → error
- [deterministic-enchanting](https://modrinth.com/mod/deterministic-enchanting): partial → easy
- [Fortune on Netherite](https://modrinth.com/mod/fortune-on-netherite): easy → partial
- [Insanity Difficulty](https://modrinth.com/mod/insanity-difficulty): partial → hard
- [FitFov](https://modrinth.com/mod/fitfov): easy → partial
- [Clock Mod](https://modrinth.com/mod/clock-mod): easy → partial
- [Map+](https://modrinth.com/mod/mapplus): partial → easy
- [67 Mod](https://modrinth.com/mod/mod-67): partial → hard
- [InfectCraft](https://modrinth.com/mod/infectcraft): partial → easy
- [Reductive](https://modrinth.com/mod/reductive): partial → easy
- [Polychrome](https://modrinth.com/mod/polychrome-terrxrize): hard → easy
- [plants and zombies extension](https://modrinth.com/mod/plants-and-zombies-extension): hard → partial
- [Compass Rework](https://modrinth.com/mod/compass-rework): hard → fully portable with Hopper
- [The OverWiki](https://modrinth.com/mod/the-overwiki): hard → easy
- [old Elytra recipe](https://modrinth.com/mod/old-elytra-recipe): hard → fully portable with Hopper
- [CapeCanvas](https://modrinth.com/mod/capecanvas): hard → easy
- [Durability Percentage](https://modrinth.com/mod/durability-percentage): partial → easy
- [InGameBlocks](https://modrinth.com/mod/ingameblocks): easy → hard
- [MobWalk](https://modrinth.com/mod/mobwalk): hard → partial
- [Bottle o' Ghast](https://modrinth.com/mod/bottle-o-ghast): easy → partial
- [BetterOverworld](https://modrinth.com/mod/betteroverworld): partial → hard
- [Behind The Blood...](https://modrinth.com/mod/behind-the-blood...): hard → easy
- [Living Oceans](https://modrinth.com/mod/living-oceans): partial → easy
- [Harvest Enchantment Mod](https://modrinth.com/mod/harvest-enchantment-mod): easy → partial
- [Crazymotives](https://modrinth.com/mod/crazymotives): partial → easy
- [Enchanted Golden Apple Crafting And Achievement 附魔金苹果合成与成就](https://modrinth.com/mod/egac): hard → fully portable with Hopper
- [Wheelbarrow Forked](https://modrinth.com/mod/wheelbarrow-forked): easy → hard
- [Harvesting Enchantment](https://modrinth.com/mod/harvesting-enchantment): easy → partial
- [BetterImage2Map](https://modrinth.com/mod/betterimage2map): hard → partial
- [XP% (XPPercent)](https://modrinth.com/mod/xppercent): easy → partial
- [Stable Foundation](https://modrinth.com/mod/stable-foundation): partial → easy
- [Snaptapmod](https://modrinth.com/mod/snaptap-for-minecraft): partial → easy
- [Creeper warning](https://modrinth.com/mod/creeper-warning-gtgmc8): easy → hard
- [Player Ping](https://modrinth.com/mod/player.ping): easy → partial
- [Origins of Life](https://modrinth.com/mod/origins-of-life): partial → easy
- [One More Dungeon](https://modrinth.com/mod/one-more-dungeon): partial → easy
- [Cull Me Please!](https://modrinth.com/mod/cull-me-please): hard → fully portable with Hopper
- [Biome Picker](https://modrinth.com/mod/biome-picker): partial → easy
- [Light Suppression Mod](https://modrinth.com/mod/light_suppression_mod): easy → partial
- [Instamine Cooldown](https://modrinth.com/mod/instamine-cooldown): easy → partial
- [mc_mod-hp-output](https://modrinth.com/mod/mc_mod-hp-output): hard → error
- [Medieval Progression](https://modrinth.com/mod/medieval-progression): easy → partial
- [FriendChat](https://modrinth.com/mod/friendchat): easy → partial
- [Marshmallow man](https://modrinth.com/mod/marshmallow-man): partial → easy
- [Portable Jukebox](https://modrinth.com/mod/portablejukebox): partial → easy
- [Growly](https://modrinth.com/mod/growly): partial → easy
- [whops](https://modrinth.com/mod/whops): partial → hard
- [Colossal Furnaces](https://modrinth.com/mod/colossal-furnaces): easy → partial
- [Mercenaries](https://modrinth.com/mod/mercenaries): partial → easy
- [Lost In Time](https://modrinth.com/mod/lostintime): partial → hard
- [Esprits Mod](https://modrinth.com/mod/esprits-mod): partial → easy
- [at://craft](https://modrinth.com/mod/atcraft): easy → partial
- [AutoSoup](https://modrinth.com/mod/autosoup): partial → easy
- [Yonder](https://modrinth.com/mod/yonder): hard → partial
- [Value Unlocker](https://modrinth.com/mod/value-unlocker): partial → hard
- [MC Wiki Mod](https://modrinth.com/mod/minecraft-wiki-mod): hard → partial
- [神界传说 | Legend of Divine Realm](https://modrinth.com/mod/shenjiechuanshuo): hard → easy
- [SimpleChatEmotes](https://modrinth.com/mod/simple-chat-emotes): hard → easy
- [Datapack Viewer](https://modrinth.com/mod/datapack-viewer): partial → hard
- [GeckoBoyArrowTweaks](https://modrinth.com/mod/geckoboyarrowtweaks): partial → easy
- [Journaling](https://modrinth.com/mod/journaling): partial → easy
- [Halcyon map](https://modrinth.com/mod/halcyon-map): hard → partial
- [Deep Pockets Enchant](https://modrinth.com/mod/deep-pockets-enchant): partial → easy
- [Always Show Debug Info](https://modrinth.com/mod/always-show-debug-information): easy → hard
- [Ryzen 4070](https://modrinth.com/mod/ryzen-4070): partial → hard
- [BirbAddons](https://modrinth.com/mod/birbaddons): hard → easy
- [Rusty Badlands](https://modrinth.com/mod/rusty-badlands): partial → easy
- [Sunflower](https://modrinth.com/mod/sunflower-_eeast): partial → easy
- [Evolution Tier Tagger](https://modrinth.com/mod/evolution-tier-tagger): hard → error
- [Skyblock: End Expansion](https://modrinth.com/mod/sbex): easy → partial
- [Chroma Text](https://modrinth.com/mod/chroma-text): partial → hard
- [Client Side Inventory Filter](https://modrinth.com/mod/client-side-inventory-filter): partial → easy
- [Your Colorblindness](https://modrinth.com/mod/your-colorblindness): hard → easy
- [Complete Blindness](https://modrinth.com/mod/complete-blindness): easy → partial
- [Chest Highlighter](https://modrinth.com/mod/chest-highlighter): hard → easy
- [DoomLikeDungeons](https://modrinth.com/mod/doomlikedungeons): partial → easy
- [Magnet Enchant](https://modrinth.com/mod/magnet-enchant): partial → easy
- [QuickCompass](https://modrinth.com/mod/quickcompass): hard → error
- [Hold Your Buttons](https://modrinth.com/mod/hold-your-buttons): easy → partial
- [More Pumpkin Variants](https://modrinth.com/mod/more-pumpkin-variants): partial → easy
- [Precise Cushion Placement](https://modrinth.com/mod/precise-cushion-placement): easy → partial
- [Mod Disabler](https://modrinth.com/mod/mod-disabler): hard → easy
- [Lightbox](https://modrinth.com/mod/lightbox): easy → partial
- [No IME Auto Language Switch](https://modrinth.com/mod/no-ime-auto-language-switch): easy → hard
- [Weirdo-Mod](https://modrinth.com/mod/weirdo-mod): partial → easy
- [City Buses: Automobility Unofficial Port](https://modrinth.com/mod/city-buses-automobility): hard → partial
- [TrashCan Utilities](https://modrinth.com/mod/trashcan-utilities): partial → easy
- [PortalButtons](https://modrinth.com/mod/portalbuttons): partial → easy
- [WoalkLib](https://modrinth.com/mod/woalklib): easy → partial
- [CloseButton](https://modrinth.com/mod/closebutton): partial → easy
- [Death Location +](https://modrinth.com/mod/death-location-plus): partial → easy
- [ChatCalc My first Mod](https://modrinth.com/mod/chatcalc-my-first-mod): easy → partial
- [The Landmine](https://modrinth.com/mod/the-landmine): partial → easy
- [Luminance Enchantment](https://modrinth.com/mod/luminance-enchantment): partial → easy
- [Festive Seasons](https://modrinth.com/mod/festive-seasons): hard → partial
- [Easy Craftable Barriers](https://modrinth.com/mod/easy-craftable-barriers): hard → fully portable with Hopper
- [Snod's slightly more useful Snow Golems](https://modrinth.com/mod/snod-snow-golems): hard → fully portable with Hopper
- [KnolPower Coin Systeem](https://modrinth.com/mod/knolpower-coin-systeem): partial → easy
- [rotationswitcher](https://modrinth.com/mod/rotationswitcher): easy → partial
- [Extravachanted](https://modrinth.com/mod/extravachanted): partial → easy
- [Escortation MC](https://modrinth.com/mod/escortation-mc): partial → hard
- [AEA: TNT CrashFix](https://modrinth.com/mod/aea-tnt-crashfix): easy → hard
- [Hanging Horses](https://modrinth.com/mod/hanginghorses): hard → easy
- [Бурмалдинский Язык](https://modrinth.com/mod/burmaldynskyy): hard → easy
- [Vegan Pledge - No Meat & No Animal Hits! (Client-Side)](https://modrinth.com/mod/vegan-pledge-no-meat-no-animal-hits-client-side): easy → partial
- [Spawner Upgrades](https://modrinth.com/mod/spawnerupgrades): partial → easy
- [Chunk Forward Wind](https://modrinth.com/mod/chunk-forward-wind): partial → easy
- [talium](https://modrinth.com/mod/taliummc): partial → hard
- [Mount Opacity](https://modrinth.com/mod/mount-opacity): partial → easy
- [Matter Manipulator Reborn](https://modrinth.com/mod/matter-manipulator-reborn): hard → partial
- [KarmancosGen 2.5](https://modrinth.com/mod/karmancosgen-2.5): hard → error
- [RoadMap](https://modrinth.com/mod/road-map): hard → easy
- [CHzK](https://modrinth.com/mod/chzk): partial → hard
- [No Boring Arrows](https://modrinth.com/mod/no-boring-arrows): easy → partial
- [MaceQuake](https://modrinth.com/mod/macequake): hard → easy
- [Fishing Loot Helper API](https://modrinth.com/mod/fishing-loot-helper-api): partial → easy
- [Paxelz](https://modrinth.com/mod/paxelz): easy → partial
- [Trusted Links](https://modrinth.com/mod/trusted-links): easy → partial
- [Enderman Head](https://modrinth.com/mod/enderman-head): partial → easy
- [Death Drops](https://modrinth.com/mod/death-drops): partial → easy
- [Quick Belt](https://modrinth.com/mod/quick-belt): partial → easy
- [Fusion_420](https://modrinth.com/mod/fusion_420): partial → easy
- [Ostrich Core (Walruses)](https://modrinth.com/mod/ostrich-core-walruses): easy → partial
- [TinyInfo](https://modrinth.com/mod/tinyinfo): partial → easy
- [Tree Resources](https://modrinth.com/mod/resourcetrees): partial → easy
- [Boat Snap](https://modrinth.com/mod/boat-snap): easy → partial
- [Mattt Donalds - Combined](https://modrinth.com/mod/mattt-donalds-combined): hard → fully portable with Hopper
- [Potions Plus](https://modrinth.com/mod/potions-plus): hard → easy
- [Useful Cotton Candy](https://modrinth.com/mod/useful-cotton-candy): partial → easy
- [Oreo Sushi](https://modrinth.com/mod/oreo-sushi): easy → partial
- [Tanya's EchoDepth](https://modrinth.com/mod/tanyas-echodepth): hard → easy
- [Quit Anvil](https://modrinth.com/mod/quit-anvil): easy → partial
- [Patched](https://modrinth.com/mod/patched-likecapitalism): partial → easy
- [Astria: The Invasion...](https://modrinth.com/mod/astrium): hard → easy
- [Chat Toggles](https://modrinth.com/mod/chat-toggles): easy → partial
- [[HSR] Honkai:Star rail Pause Menu](https://modrinth.com/mod/hsr-pause-menu): partial → easy
- [Hide friends button](https://modrinth.com/mod/hide-friends-button): partial → hard
- [Official Server List](https://modrinth.com/mod/official-server-list): hard → partial
- [Elytra Drag Renewed](https://modrinth.com/mod/elytradragrenewed): partial → easy
- [Auto sprint fixed](https://modrinth.com/mod/auto-sprint-fixed): easy → partial
- [songs-of-threekingdoms](https://modrinth.com/mod/songs-of-threekingdoms): easy → partial
- [Charming Notes](https://modrinth.com/mod/charming-notes): hard → fully portable with Hopper
- [ZonedClimate](https://modrinth.com/mod/zonedclimate): partial → easy
- [Magmatic Fireflies](https://modrinth.com/mod/magmatic-fireflies): partial → hard
- [Panda Paintings](https://modrinth.com/mod/panda-paintings): easy → partial
- [Salvage](https://modrinth.com/mod/salvage): partial → easy
- [Brojang logo](https://modrinth.com/mod/brojang-logo): hard → partial
- [Fireward](https://modrinth.com/mod/fireward): partial → easy
- [BlackStep](https://modrinth.com/mod/blackstep): easy → partial
- [Movable Lodestone](https://modrinth.com/mod/movable-lodestone): easy → partial
- [Custom Treasure Maps](https://modrinth.com/mod/custom-treasure-maps-mixxam): partial → easy
- [Increased Tool Damage](https://modrinth.com/mod/increased-tool-damage): partial → easy
- [Lazy Arm Fix](https://modrinth.com/mod/lazy-arm-fix): hard → easy
- [My Melody & Melorite](https://modrinth.com/mod/my-melody-melorite): easy → hard
- [Qubit Item Patches](https://modrinth.com/mod/qubit-item-patches): partial → easy
- [Simple Elytra Recipe](https://modrinth.com/mod/simple-elytra-recipe): easy → partial
- [Simple dirt tools](https://modrinth.com/mod/simple-dirt-tools): easy → partial
- [Eternal Rage](https://modrinth.com/mod/blegh): partial → easy
- [Better Tooltips: Durability](https://modrinth.com/mod/bettertooltipsdurability): easy → partial
- [Woasts](https://modrinth.com/mod/woasts): easy → partial
- [Gamemode1](https://modrinth.com/mod/gamemode1): partial → easy
- [Rotten Flesh to Leather](https://modrinth.com/mod/rftl): hard → fully portable with Hopper
- [FarmMergeCraft](https://modrinth.com/mod/farmmergecraft): partial → hard
- [Take Show](https://modrinth.com/mod/take-show): partial → easy
- [Potion of Flight](https://modrinth.com/mod/potionofflight): partial → easy
- [Pack Repos](https://modrinth.com/mod/pack-repos): partial → easy
- [Selective Entity Removal (unofficial port)](https://modrinth.com/mod/selective-entity-removal-unofficial-port): easy → partial
- [Spy's Core](https://modrinth.com/mod/spys-core): easy → partial
- [Starquest](https://modrinth.com/mod/starquest): partial → easy
- [Faceland Utils](https://modrinth.com/mod/flutils): partial → easy
- [Nbs Recorder](https://modrinth.com/mod/nbs-recorder): easy → partial
- [Hunters log](https://modrinth.com/mod/hunters-log): hard → easy
- [Send with Shift](https://modrinth.com/mod/send-with-shift): easy → partial
- [SimpleCalc](https://modrinth.com/mod/simple_calc): partial → easy
- [Food Effects+](https://modrinth.com/mod/food-effects-plus-danthegreat78): easy → partial
- [Craft & Block Lock](https://modrinth.com/mod/craft-block-lock): partial → easy
- [Progress Renderer](https://modrinth.com/mod/progress-renderer): hard → easy
- [[RHV] Region History Viewer](https://modrinth.com/mod/region-history-viewer): hard → easy
- [Added support for collapsible creative tabs](https://modrinth.com/mod/added-support-for-collapsible-creative-tabs): easy → partial
- [Nova's Music Mod](https://modrinth.com/mod/novas-music-mod): hard → partial
- [Vanilla Encore](https://modrinth.com/mod/vanilla-encore): hard → easy
- [More Bushes](https://modrinth.com/mod/more-bushes): partial → easy
- [EnhancedInteractions](https://modrinth.com/mod/enhancedinteractions): partial → easy
- [Little Foods](https://modrinth.com/mod/little-foods): easy → partial
- [Fragile!](https://modrinth.com/mod/fragile-pistacj4): easy → partial
- [Riverside Mini: Wooden Trims](https://modrinth.com/mod/riverside-mini-wooden-trims): partial → easy
- [IMELangRestorer](https://modrinth.com/mod/imelangrestorer): easy → hard
- [QuickMessage](https://modrinth.com/mod/quickmessage): easy → partial
- [组合药水](https://modrinth.com/mod/combinablepotion): partial → easy
- [Aechronis Essentials](https://modrinth.com/mod/aechronis-essentials): partial → hard
- [RokxClient](https://modrinth.com/mod/rokxclient): easy → hard
- [Kossman's Renewable Lava](https://modrinth.com/mod/kossmans-renewable-lava): easy → partial
- [PC and Money Super Scam](https://modrinth.com/mod/pc-and-money-super-scam): hard → easy
- [Unobstructive View](https://modrinth.com/mod/unobstructive-view): partial → easy
- [no iron golem poppy drops](https://modrinth.com/mod/no-poppys-anymore-from-golems): easy → partial
- [Progress music disc](https://modrinth.com/mod/progress-music-disc): easy → partial
- [Ravager Warn](https://modrinth.com/mod/ravager-warn): hard → easy
- [CompostableRottenFlesh](https://modrinth.com/mod/compostablerottenflesh): partial → easy
- [Phantom Familiars](https://modrinth.com/mod/phantom-familiars): hard → fully portable with Hopper
- [SnapView](https://modrinth.com/mod/snapview): hard → easy
- [Piano discs](https://modrinth.com/mod/pianodiscs): easy → partial
- [Quick Menu](https://modrinth.com/mod/quickmenu): easy → hard
- [EnyoMod](https://modrinth.com/mod/enyomod): partial → hard
- [ShizeesMod](https://modrinth.com/mod/shizeesmod): partial → easy
- [ShulkerGames](https://modrinth.com/mod/shulkergames): partial → easy
- [Link Encoder](https://modrinth.com/mod/link-encoder): easy → partial
- [no-teleport](https://modrinth.com/mod/no-teleport): easy → partial
- [Brick Notifier](https://modrinth.com/mod/brick-notifier): hard → error
- [Server Grid Layout](https://modrinth.com/mod/server-grid-layout): hard → partial
- [WorldTime](https://modrinth.com/mod/worldtime-suheckii): partial → easy
- [HACKER WOLF](https://modrinth.com/mod/hacker-wolf): hard → easy
- [golden pumpkin pie](https://modrinth.com/mod/golden-pumpkin-pie): easy → partial
- [Super Simple Currency](https://modrinth.com/mod/supersimplecurrency): hard → partial
- [Tourmaline](https://modrinth.com/mod/tourmaline): partial → easy
- [Tab Extractor](https://modrinth.com/mod/tab-extractor): easy → partial
- [Living Lights](https://modrinth.com/mod/living-lights): partial → hard
- [YourCustomHud](https://modrinth.com/mod/yourcustomhud): hard → easy
- [Better Anvils](https://modrinth.com/mod/better-anvils): easy → partial
- [SkyCustomizer](https://modrinth.com/mod/skycustomizer): hard → easy
- [Ether Craft](https://modrinth.com/mod/ether-craft): partial → hard
- [Heliosphere](https://modrinth.com/mod/heliosphere-faileezy): hard → easy
- [InfiniteVersus](https://modrinth.com/mod/infiniteversus): partial → easy
- [Communal Pets](https://modrinth.com/mod/communal-pets): partial → easy
- [bonker's Snowball Fight](https://modrinth.com/mod/bonkers-snowball-fight): partial → easy
- [MCHOL](https://modrinth.com/mod/mchol): hard → easy
- [Pixel Craft Mod](https://modrinth.com/mod/pixel-craft-mod): hard → partial
- [Happy Day!](https://modrinth.com/mod/happy-day): partial → easy
- [Death Details](https://modrinth.com/mod/death-details): easy → hard
- [Seasons](https://modrinth.com/mod/living-seasons): partial → hard
- [Better Geysers](https://modrinth.com/mod/better-geysers): partial → easy
- [Lava Fried Chicken](https://modrinth.com/mod/lava-fried-chicken): partial → easy
- [Sandpaper API](https://modrinth.com/mod/snadpaper-api): easy → hard
- [SuperLead](https://modrinth.com/mod/superlead-zhongbai233): partial → hard
- [Shift Preview](https://modrinth.com/mod/shift-preview): partial → easy
- [MinecartRevolution](https://modrinth.com/mod/minecartrevolution): partial → hard
- [Super Storage](https://modrinth.com/mod/super-storage): partial → easy
- [SkyHarvest](https://modrinth.com/mod/skyharvest): hard → easy
- [Astrocraft: Reborn](https://modrinth.com/mod/astrocraft-reborn): hard → partial
- [Craftulator](https://modrinth.com/mod/craftulator-mod): easy → partial
- [BVengo ModCore](https://modrinth.com/mod/bvengo-modcore): partial → easy
- [Blazing Coal](https://modrinth.com/mod/blazing-coal): partial → easy
- [GuiLogger](https://modrinth.com/mod/guilogger): partial → easy
- [Twinned Effigy](https://modrinth.com/mod/twinned-effigy): partial → easy
- [Slime Minibiome Deobfuscated](https://modrinth.com/mod/slime-minibiome-deobfuscated): partial → easy
- [BetterInvis](https://modrinth.com/mod/betterinvis): partial → easy
- [Friendly Creeper](https://modrinth.com/mod/friendly-creeper-akbaqer): partial → hard
- [CleanCoords](https://modrinth.com/mod/cleancoords): easy → partial
- [Recipe Remainders](https://modrinth.com/mod/recipe-remainders): partial → easy
- [Spookiness](https://modrinth.com/mod/spookiness): partial → hard
- [Farmer's Feet](https://modrinth.com/mod/farmers-feet): easy → partial
- [MintyIRL Planets](https://modrinth.com/mod/mintyirl-planets): partial → easy
- [Bad Creeper, No Griefing!](https://modrinth.com/mod/bad-creeper-no-griefing): hard → easy
- [Taski: Your Personal Productivity Pal](https://modrinth.com/mod/taski): hard → easy
- [Csone Mod](https://modrinth.com/mod/csone-mod): partial → hard
- [Wither Skeleton Tweaks Refabricated](https://modrinth.com/mod/wither-skeleton-tweaks-refabricated): partial → easy
- [Biosphere](https://modrinth.com/mod/biosphere-ecology): easy → partial
- [Mine FM](https://modrinth.com/mod/mine-fm): easy → partial
- [Ardinyo's Dishes](https://modrinth.com/mod/ardinyos-dishes): partial → easy
- [Checkback](https://modrinth.com/mod/checkback): partial → easy
- [Winter Workers](https://modrinth.com/mod/winter-workers): partial → easy
- [Region Packs](https://modrinth.com/mod/region-packs): hard → partial
- [Classic Copy-Cut-Paste](https://modrinth.com/mod/jahus-classic-copy-cut-paste): easy → partial
- [Monitor Timer Remainder](https://modrinth.com/mod/monitor-timer-remainder): partial → easy
- [Premium Eggs](https://modrinth.com/mod/premium-eggs): easy → partial

Unknown classes across all mods: 161958 before, 35838 after (126460 fewer).

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.server.level.ServerPlayer` | 615 | `startRiding` (49), `onClimbable` (35), `resetLastActionTime` (30), `hasCorrectToolForDrops` (29), `isSwimming` (26), `getAttackStrengthScale` (22) |
| `net.minecraft.server.level.ServerLevel` | 377 | `findFreePosition` (48), `containsAnyLiquid` (29), `getStructureManager` (27), `getFreeMapId` (20), `getData` (18), `getRaids` (15) |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 328 | `getAdvancements` (56), `commandSuggestions` (48), `getCommands` (46), `levels` (36), `getLevel` (26), `searchTrees` (25) |
| `net.minecraft.world.level.Level` | 288 | `hasSignal` (31), `noBlockCollision` (26), `containsAnyLiquid` (24), `globalLevelEvent` (14), `isAreaLoaded` (14), `getData` (12) |
| `net.minecraft.server.MinecraftServer` | 262 | `getStructureManager` (32), `sendSystemMessage` (29), `getSingleplayerProfile` (28), `executeIfPossible` (23), `getPlayerNames` (17), `getMotd` (16) |
| `net.minecraft.world.item.Item` | 202 | `mineBlock` (45), `getUseDuration` (25), `getUseAnimation` (24), `getBarColor` (16), `hashCode` (15), `isBarVisible` (15) |
| `net.minecraft.world.entity.PathfinderMob` | 160 | `travel` (26), `canAttack` (16), `getPassengerRidingPosition` (14), `snapTo` (13), `distanceTo` (12), `causeFallDamage` (10) |
| `net.minecraft.world.effect.MobEffect` | 159 | `getColor` (60), `addAttributeModifier` (49), `createModifiers` (22), `isInstantenous` (19), `removeAttributeModifiers` (17), `addAttributeModifiers` (13) |
| `net.minecraft.client.gui.components.AbstractWidget` | 152 | `isVisible` (89), `setRectangle` (27), `isHoveredOrFocused` (18), `getAlpha` (6), `hashCode` (5), `getCurrentFocusPath` (4) |
| `net.minecraft.client.gui.Gui` | 134 | `setOverlayMessage` (53), `setTitle` (18), `getGuiTicks` (14), `extractDeferredSubtitles` (12), `setSubtitle` (12), `setTimes` (12) |
| `net.minecraft.world.item.enchantment.EnchantmentHelper` | 130 | `getDamageProtection` (24), `modifyKnockback` (20), `doPostAttackEffectsWithItemSourceOnBreak` (18), `getFishingLuckBonus` (15), `getFishingTimeReduction` (15), `getEnchantmentCost` (14) |
| `net.minecraft.client.Camera` | 129 | `getViewRotationProjectionMatrix` (31), `getNearPlane` (27), `<init>` (20), `isPanoramicMode` (17), `getViewRotationMatrix` (15), `yaw` (14) |
| `net.minecraft.client.player.AbstractClientPlayer` | 118 | `isRemoved` (17), `isInvisibleTo` (15), `xOld` (13), `yOld` (13), `zOld` (13), `getAttribute` (9) |
| `net.minecraft.client.server.IntegratedServer` | 117 | `submit` (22), `getAverageTickTimeNanos` (12), `isRunning` (11), `setUsesAuthentication` (8), `getPort` (8), `isShutdown` (6) |
| `net.minecraft.world.level.WorldGenLevel` | 112 | `getRandom` (29), `getHeightmapPos` (25), `addFreshEntityWithPassengers` (24), `getCurrentDifficultyAt` (23), `dimensionType` (7), `getBrightness` (5) |
| `net.minecraft.client.gui.Hud` | 107 | `extractDeferredSubtitles` (33), `getDebugOverlay` (22), `setNowPlaying` (14), `getWaypointStyles` (13), `leftHeight` (8), `getCameraPlayer` (5) |
| `net.minecraft.client.model.player.PlayerModel` | 107 | `<init>` (84), `renderToBuffer` (14), `getHead` (8), `translateToHead` (6), `getArm` (6), `renderType` (4) |
| `net.minecraft.client.multiplayer.PlayerInfo` | 103 | `getGameMode` (70), `showHat` (26), `<init>` (14), `getTabListOrder` (12), `setTabListDisplayName` (6), `hasVerifiableChat` (6) |
| `net.minecraft.world.level.chunk.LevelChunk` | 103 | `getInhabitedTime` (19), `findBlocks` (16), `getAllStarts` (15), `getFluidState` (11), `getAllReferences` (11), `getBiome` (10) |
| `net.minecraft.client.animation.KeyframeAnimations` | 102 | `posVec` (102) |
| `net.minecraft.stats.Stats` | 102 | `DAMAGE_DEALT` (13), `WALK_ONE_CM` (12), `DAMAGE_BLOCKED_BY_SHIELD` (9), `DAMAGE_TAKEN` (9), `INSPECT_HOPPER` (9), `PLAYER_KILLS` (8) |
| `net.minecraft.world.level.ServerLevelAccessor` | 100 | `getCurrentDifficultyAt` (38), `canSeeSky` (26), `getBrightness` (24), `getSeaLevel` (15), `getMinY` (12), `getChunk` (10) |
| `net.minecraft.commands.CommandSourceStack` | 95 | `getRotation` (30), `getUnsidedLevel` (27), `enabledFeatures` (8), `checkPermission` (8), `source` (8), `getOnlinePlayerNames` (8) |
| `net.minecraft.client.renderer.LevelRenderer` | 92 | `collectPerFrameRenderThreadGizmos` (16), `hasRenderedAllSections` (14), `setBlocksDirty` (10), `entityRenderDispatcher` (7), `resize` (5), `nearbyVisibleSections` (5) |
| `net.minecraft.world.level.material.Fluid` | 88 | `getFluidType` (51), `<init>` (24), `getLightEmission` (8), `getDescription` (7), `getSound` (6), `getAmount` (5) |
| `net.minecraft.world.level.chunk.ChunkAccess` | 87 | `getBiome` (12), `getInhabitedTime` (12), `setBlockEntity` (11), `removeBlockEntity` (8), `findBlocks` (8), `markPosForPostprocessing` (6) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 82 | `broadcastFullState` (28), `quickMoveStack` (12), `getQuickcraftMask` (11), `checkContainerSize` (9), `getQuickcraftType` (5), `hashCode` (5) |
| `net.minecraft.world.item.BucketItem` | 82 | `getContent` (33), `content` (26), `getEmptySuccessItem` (15), `checkExtraContent` (10), `appendHoverText` (4), `useOn` (4) |
| `net.minecraft.client.player.RemotePlayer` | 81 | `<init>` (69), `setYRot` (6), `yBodyRot` (6), `getEntityData` (6), `setPos` (5), `getSkin` (5) |
| `net.minecraft.world.entity.player.Inventory` | 80 | `getMaxStackSize` (35), `createInventoryUpdatePacket` (14), `save` (9), `getSlot` (8), `spliterator` (4), `stillValid` (4) |
| `net.minecraft.gizmos.GizmoProperties` | 79 | `setAlwaysOnTop` (73), `persistForMillis` (7), `fadeOut` (2) |
| `net.minecraft.client.particle.SingleQuadParticle$Layer` | 76 | `<init>` (34), `bySprite` (19), `textureAtlasLocation` (15), `translucent` (12), `TRANSLUCENT_TERRAIN` (10), `OPAQUE_TERRAIN` (6) |
| `net.minecraft.network.protocol.game.ClientboundSetTitlesAnimationPacket` | 74 | `<init>` (69) |
| `net.minecraft.world.inventory.ContainerInput` | 74 | `ordinal` (50), `name` (14), `equals` (9), `id` (7), `hashCode` (4), `STREAM_CODEC` (2) |
| `net.minecraft.world.level.LevelAccessor` | 73 | `holderOrThrow` (55), `setBlockAndUpdate` (6), `getClass` (4), `containsAnyLiquid` (3), `getSkyDarken` (3), `getUncachedNoiseBiome` (2) |
| `net.minecraft.world.attribute.BedRule` | 72 | `canSleep` (22), `CAN_SLEEP_WHEN_DARK` (17), `destroyOnUse` (15), `explodes` (14), `canSetSpawn` (13), `<init>` (12) |
| `net.minecraft.world.item.enchantment.Enchantment` | 72 | `matchingSlot` (21), `getMaxCost` (17), `equals` (8), `toString` (7), `modifyDamageProtection` (7), `damageContext` (6) |
| `net.minecraft.world.level.block.entity.BlockEntity` | 72 | `getPersistentData` (28), `getData` (9), `setComponents` (8), `hashCode` (6), `setData` (6), `typeHolder` (5) |
| `net.minecraft.world.ticks.LevelTickAccess` | 72 | `hasScheduledTick` (57), `willTickThisTick` (16), `schedule` (7), `count` (2) |
| `net.minecraft.core.particles.DustParticleOptions` | 71 | `REDSTONE` (57), `getColor` (13), `getScale` (7), `REDSTONE_PARTICLE_COLOR` (1) |
| `net.minecraft.world.level.block.entity.BaseContainerBlockEntity` | 69 | `preRemoveSideEffects` (16), `collectImplicitComponents` (12), `applyImplicitComponents` (12), `getBlockPos` (9), `canPlaceItem` (9), `removeComponentsFromTag` (7) |
| `net.minecraft.core.component.DataComponentType` | 68 | `toString` (25), `equals` (24), `streamCodec` (12), `PERSISTENT_CODEC` (4), `VALUE_MAP_CODEC` (4), `getClass` (2) |
| `net.minecraft.world.inventory.InventoryMenu` | 68 | `broadcastFullState` (16), `clicked` (12), `getStateId` (12), `incrementStateId` (6), `findSlot` (5), `resumeRemoteUpdates` (5) |
| `net.minecraft.world.level.levelgen.feature.configurations.OreConfiguration` | 68 | `<init>` (68) |
| `net.minecraft.client.gui.GuiPipeline` | 67 | `of` (45), `pipeline` (35), `END_PORTAL` (2), `hashCode` (1), `getSortKey` (1) |
| `net.minecraft.world.entity.projectile.throwableitemprojectile.Snowball` | 67 | `<init>` (39), `level` (14), `getOwner` (12), `shoot` (9), `setPos` (8), `onHitEntity` (8) |
| `net.minecraft.client.animation.KeyframeAnimation` | 64 | `applyWalk` (63), `applyStatic` (9) |
| `net.minecraft.server.level.ServerChunkCache` | 64 | `sendToTrackingPlayersAndSelf` (30), `addTicket` (9), `removeEntity` (8), `deactivateTicketsOnClosing` (6), `addEntity` (6), `getChunkFutureMainThread` (2) |
| `net.minecraft.client.data.models.blockstates.MultiPartGenerator` | 63 | `multiPart` (63), `with` (61), `create` (2), `block` (1) |
| `net.minecraft.client.gui.components.AbstractSliderButton` | 63 | `setTooltip` (24), `setValue` (22), `visible` (4), `value` (3), `playDownSound` (3), `isValidClickButton` (2) |
| `net.minecraft.core.RegistryAccess` | 63 | `holderOrThrow` (24), `registries` (20), `freeze` (8), `equals` (4), `listRegistryKeys` (3), `getClass` (3) |
| `net.minecraft.core.dispenser.DispenseBehavior` | 63 | `consumeWithRemainder` (13), `dispense` (5), `codec` (3), `playDefaultAnimation` (3), `playAnimation` (1), `playSuccessSound` (1) |
| `net.minecraft.core.dispenser.DispenseBehaviorIds` | 63 | `SPAWN_EGG` (19), `DEFAULT_PROJECTILE` (11), `BOAT` (9), `FILLED_BUCKET` (9), `EQUIPMENT` (8), `SHEARS` (8) |
| `net.minecraft.client.data.models.blockstates.PropertyDispatch$C1` | 62 | `generate` (62), `initial` (1), `getDefinedProperties` (1) |
| `net.minecraft.core.RegistryCodecs` | 62 | `homogeneousList` (62) |
| `net.minecraft.world.scores.Scoreboard` | 61 | `<init>` (31), `getTrackedPlayers` (19), `onObjectiveAdded` (3), `forAllObjectives` (2), `asComponentProvider` (1), `playerScores` (1) |
| `net.neoforged.neoforge.registries.DeferredBlock` | 61 | `key` (33), `toStack` (18), `getKey` (15), `is` (2), `isBound` (1) |
| `net.minecraft.client.gui.screens.options.OptionsSubScreen` | 60 | `removed` (37), `tick` (7), `addTitle` (4), `mouseReleased` (4), `layout` (4), `width` (3) |
| `com.mojang.blaze3d.PrimitiveTopology` | 59 | `QUADS` (45), `TRIANGLES` (16), `LINES` (5), `TRIANGLE_STRIP` (4), `DEBUG_LINES` (4), `TRIANGLE_FAN` (3) |
| `net.fabricmc.fabric.api.client.message.v1.ClientSendMessageEvents` | 58 | `ALLOW_COMMAND` (28), `COMMAND` (21), `MODIFY_COMMAND` (17) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.world.entity.player.Player#tick` | 327 |
| `net.minecraft.world.entity.LivingEntity#tick` | 246 |
| `net.minecraft.world.entity.LivingEntity#hurtServer` | 242 |
| `net.minecraft.world.entity.LivingEntity#applyItemBlocking` | 164 |
| `net.minecraft.world.entity.LivingEntity#causeFallDamage` | 163 |
| `net.minecraft.client.renderer.entity.EntityRenderer#extractRenderState` | 161 |
| `net.minecraft.world.entity.LivingEntity#dropExperience` | 149 |
| `net.minecraft.world.item.ItemStack#useOn` | 145 |
| `net.minecraft.world.entity.player.Player#attack` | 144 |
| `net.minecraft.client.multiplayer.MultiPlayerGameMode#useItemOn` | 140 |
| `net.minecraft.world.entity.player.Player#giveExperiencePoints` | 138 |
| `net.minecraft.client.player.LocalPlayer#aiStep` | 134 |
| `net.minecraft.world.entity.LivingEntity#onItemPickup` | 123 |
| `net.minecraft.client.gui.screens.ChatScreen#extractRenderState` | 111 |
| `net.minecraft.client.multiplayer.MultiPlayerGameMode#attack` | 111 |
| `net.minecraft.client.gui.screens.ChatScreen#init` | 108 |
| `net.minecraft.client.gui.screens.ChatScreen#mouseClicked` | 97 |
| `net.minecraft.world.entity.player.Player#getDestroySpeed` | 94 |
| `net.minecraft.client.gui.screens.Screen#extractRenderStateWithTooltipAndSubtitles` | 93 |
| `net.minecraft.client.multiplayer.MultiPlayerGameMode#startDestroyBlock` | 92 |
| `net.minecraft.world.entity.player.Player#readAdditionalSaveData` | 88 |
| `net.minecraft.client.gui.screens.ChatScreen#keyPressed` | 87 |
| `net.minecraft.client.renderer.LevelRenderer` | 87 |
| `net.minecraft.world.item.ItemStack#getTooltipLines` | 87 |
| `net.minecraft.client.Options#<init>` | 83 |
| `net.minecraft.client.player.LocalPlayer#tick` | 83 |
| `net.minecraft.server.MinecraftServer` | 82 |
| `net.minecraft.client.multiplayer.MultiPlayerGameMode#destroyBlock` | 81 |
| `net.minecraft.world.entity.player.Player#addAdditionalSaveData` | 81 |
| `net.minecraft.world.item.ItemStack#addDetailsToTooltip` | 79 |

## Library mods the ports would depend on

Packages of code from other mods and libraries (config libraries, APIs), by how many mods use them.

| Package | Mods |
| --- | --- |
| `mezz.jei.api` | 384 |
| `snownee.jade.api` | 149 |
| `net.irisshaders.iris` | 123 |
| `fi.dy.masa` | 116 |
| `net.caffeinemc.mods` | 114 |
| `me.shedaniel.rei` | 103 |
| `com.geckolib.renderer` | 95 |
| `dev.isxander.yacl3` | 93 |
| `com.geckolib.animatable` | 91 |
| `fuzs.puzzleslib.common` | 90 |
| `com.geckolib.util` | 89 |
| `com.geckolib.animation` | 83 |
| `eu.pb4.trinkets` | 79 |
| `top.theillusivec4.curios` | 78 |
| `com.geckolib.model` | 74 |
| `com.grim3212.assorted` | 72 |
| `me.shedaniel.clothconfig2` | 68 |
| `com.terraformersmc.modmenu` | 65 |
| `me.fzzyhmstrs.fzzy_config` | 65 |
| `appeng.api.stacks` | 62 |
| `com.geckolib.constant` | 62 |
| `team.reborn.energy` | 59 |
| `appeng.api.networking` | 56 |
| `appeng.api.config` | 52 |
| `folk.sisby.kaleido` | 52 |
| `net.kyori.adventure` | 51 |
| `de.maxhenkel.voicechat` | 50 |
| `appeng.api.storage` | 49 |
| `me.lucko.fabric` | 49 |
| `org.polyfrost.oneconfig` | 48 |
| `cc.cassian.rrv` | 45 |
| `appeng.util` | 42 |
| `net.hypixel.modapi` | 42 |
| `org.ladysnake.cca` | 41 |
| `me.shedaniel.autoconfig` | 39 |
| `appeng.client.gui` | 38 |
| `io.wispforest.owo` | 38 |
| `appeng.menu` | 37 |
| `com.zigythebird.playeranimcore` | 36 |
| `appeng.core.definitions` | 35 |

## Other mods they require

Mods the library doesn't map yet, by their id and how many mods can't run without them.

| Mod id | Mods |
| --- | --- |
| `puzzleslib` | 88 |
| `malilib` | 80 |
| `assortedlib` | 72 |
| `geckolib` | 67 |
| `fzzy_config` | 57 |
| `ae2` | 51 |
| `sodium` | 46 |
| `create` | 32 |
| `carpet` | 30 |
| `litematica` | 30 |
| `hypixel-mod-api` | 29 |
| `oneconfigv1` | 25 |
| `farmersdelight` | 20 |
| `player_animation_library` | 20 |
| `flib` | 19 |
| `refinedstorage` | 19 |
| `terrablender` | 19 |
| `walksylib` | 19 |
| `cyclopscore` | 18 |
| `mcjtylib` | 18 |
| `owo` | 17 |
| `nymnux-bland-ui` | 16 |
| `ukulib` | 16 |
| `voicechat` | 16 |
| `curios` | 15 |
| `prickle` | 15 |
| `trinkets` | 15 |
| `oneconfig` | 12 |
| `asphodel_api` | 11 |
| `balm-fabric` | 11 |
| `bookshelf` | 11 |
| `flashback` | 11 |
| `iris` | 11 |
| `jei` | 11 |
| `plasmovoice` | 11 |
| `anvianslib` | 10 |
| `balm` | 10 |
| `creativecore` | 10 |
| `cucumber` | 10 |
| `trinkets_updated` | 10 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/gpu-commands` | 351 |
| `missing/gpu-backends` | 159 |
| `missing/data-fixers-add-fixers` | 154 |
| `missing/gpu-device-get-device-info` | 149 |
| `types/entity-set-id` | 135 |
| `missing/chunk-storage` | 109 |
| `missing/light-engine-internals` | 103 |
| `types/baked-glyph` | 97 |
| `types/entity-move-function` | 94 |
| `missing/user-get-access-token` | 89 |
| `missing/vanilla-structure-pieces` | 88 |
| `types/entity-is-pushable` | 83 |
| `missing/noise-chunk` | 82 |
| `types/texture-filtering-method` | 78 |
| `types/debug-screen-entry-status` | 69 |
| `types/user-api-service` | 69 |
| `missing/data-fixer-builder` | 67 |
| `missing/connection-pipeline` | 63 |
| `missing/device-limits` | 61 |
| `missing/datafix-schemas` | 57 |

## Mods

The 500 most downloaded; all 17,160 are in `survey.json`.

| Mod | Downloads | Loader | Verdict | Unknown names |
| --- | --- | --- | --- | --- |
| [Fabric API](https://modrinth.com/mod/fabric-api) | 309,417,129 | fabric | hard | 415 |
| [Sodium](https://modrinth.com/mod/sodium) | 270,933,383 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 206,540,341 | fabric | hard | 79 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 204,603,920 |  | can't port (license) | 0 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 199,252,728 | fabric | easy | 2 |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 179,144,197 | fabric | partial | 8 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 173,079,078 | fabric | partial | 0 |
| [Lithium](https://modrinth.com/mod/lithium) | 155,810,674 | fabric | hard | 154 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 148,629,153 | fabric | hard | 16 |
| [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl) | 144,037,433 | fabric | partial | 7 |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | 139,281,227 | fabric | hard | 0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 126,864,432 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 118,899,654 | fabric | hard | 31 |
| [VeinMiner](https://modrinth.com/mod/veinminer) | 118,517,280 | fabric | partial | 6 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | 115,110,389 | fabric | hard | 29 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 115,072,123 | fabric | hard | 20 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 112,668,216 | fabric | hard | 15 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 111,582,885 |  | can't port (license) | 0 |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 105,310,746 | fabric | easy | 2 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 99,797,990 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 94,103,005 | fabric | partial | 0 |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 90,867,760 | fabric | hard | 23 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 89,867,088 |  | can't port (license) | 0 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 89,133,430 | fabric | partial | 1 |
| [ModernFix](https://modrinth.com/mod/modernfix) | 88,868,665 | neoforge | hard | 86 |
| [Continuity](https://modrinth.com/mod/continuity) | 84,492,101 | fabric | easy | 3 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 83,328,515 | fabric | hard | 12 |
| [Text Placeholder API](https://modrinth.com/mod/placeholder-api) | 82,617,866 | fabric | hard | 1 |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | 82,278,644 |  | can't port (license) | 0 |
| [More Culling](https://modrinth.com/mod/moreculling) | 81,516,301 | fabric | partial | 14 |
| [Jade 🔍](https://modrinth.com/mod/jade) | 78,415,084 |  | can't port (license) | 0 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 77,477,293 | fabric | partial | 2 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 77,101,837 | fabric | hard | 7 |
| [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port) | 75,875,559 | fabric | hard | 8 |
| [Collective](https://modrinth.com/mod/collective) | 75,742,692 |  | can't port (license) | 0 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 73,310,291 |  | can't port (license) | 0 |
| [Puzzles Lib](https://modrinth.com/mod/puzzles-lib) | 70,076,222 | fabric | hard | 80 |
| [Konkrete](https://modrinth.com/mod/konkrete) | 69,200,123 | fabric | partial | 6 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 68,986,463 | fabric | easy | 0 |
| [Balm](https://modrinth.com/mod/balm) | 68,344,300 |  | can't port (license) | 0 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 68,246,584 |  | can't port (license) | 0 |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | 65,044,861 | fabric | hard | 23 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 60,154,166 | fabric | partial | 7 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 58,829,658 | fabric | hard | 25 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | 57,372,214 |  | error: no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods | 0 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 56,084,154 | fabric | hard | 11 |
| [Melody](https://modrinth.com/mod/melody) | 56,002,832 | fabric | partial | 8 |
| [oωo (owo-lib)](https://modrinth.com/mod/owo-lib) | 53,604,571 | fabric | hard | 99 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 52,178,428 | fabric | easy | 6 |
| [Essential Mod](https://modrinth.com/mod/essential) | 51,896,825 |  | can't port (license) | 0 |
| [Bookshelf](https://modrinth.com/mod/bookshelf-lib) | 51,419,356 | fabric | easy | 16 |
| [Fzzy Config](https://modrinth.com/mod/fzzy-config) | 48,364,924 |  | can't port (license) | 0 |
| [Krypton](https://modrinth.com/mod/krypton) | 48,074,779 | fabric | hard | 1 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 46,790,781 | fabric | partial | 14 |
| [TerraBlender](https://modrinth.com/mod/terrablender) | 46,087,703 | fabric | hard | 10 |
| [Clumps](https://modrinth.com/mod/clumps) | 45,939,777 | fabric | hard | 0 |
| [Moonlight Lib](https://modrinth.com/mod/moonlight) | 45,807,794 |  | can't port (license) | 0 |
| [Searchables](https://modrinth.com/mod/searchables) | 45,673,112 | fabric | easy | 0 |
| [Controlling](https://modrinth.com/mod/controlling) | 45,560,857 | fabric | partial | 2 |
| [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/mod/c2me-fabric) | 45,274,992 | fabric | hard | 86 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 44,169,208 | fabric | partial | 28 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 44,057,070 | fabric | partial | 20 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 43,191,494 | fabric | partial | 7 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 43,083,403 |  | can't port (license) | 0 |
| [Debugify](https://modrinth.com/mod/debugify) | 42,213,339 | fabric | partial | 28 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 42,030,392 | fabric | partial | 3 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 41,797,598 | fabric | hard | 42 |
| [Distant Horizons](https://modrinth.com/mod/distanthorizons) | 40,457,814 | fabric | hard | 15 |
| [Biomes O' Plenty](https://modrinth.com/mod/biomes-o-plenty) | 40,309,993 |  | can't port (license) | 0 |
| [Iceberg](https://modrinth.com/mod/iceberg) | 39,940,058 |  | can't port (license) | 0 |
| [Resourceful Lib](https://modrinth.com/mod/resourceful-lib) | 39,384,227 | fabric | partial | 4 |
| [Patchouli](https://modrinth.com/mod/patchouli) | 38,824,879 |  | can't port (license) | 0 |
| [YUNG's API](https://modrinth.com/mod/yungs-api) | 38,554,500 | fabric | hard | 21 |
| [libIPN](https://modrinth.com/mod/libipn) | 38,540,527 | fabric | easy | 9 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 38,050,042 | fabric | hard | 6 |
| [Papyrus Config Library](https://modrinth.com/mod/papyrus-config-lib) | 35,875,953 |  | can't port (license) | 0 |
| [Curios API](https://modrinth.com/mod/curios) | 35,755,503 | neoforge | partial | 13 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 35,615,049 | fabric | partial | 11 |
| [CoroUtil](https://modrinth.com/mod/coroutil) | 33,848,294 |  | can't port (license) | 0 |
| [MidnightLib](https://modrinth.com/mod/midnightlib) | 33,533,235 | fabric | easy | 0 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | 33,317,609 | fabric | hard | 14 |
| [Forgified Fabric API](https://modrinth.com/mod/forgified-fabric-api) | 32,438,624 | neoforge | hard | 437 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 32,333,591 | fabric | partial | 13 |
| [Visuality](https://modrinth.com/mod/visuality) | 32,325,895 | fabric | easy | 3 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 31,965,285 | fabric | easy | 0 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 31,619,029 | fabric | hard | 11 |
| [Supplementaries](https://modrinth.com/mod/supplementaries) | 30,635,836 |  | can't port (license) | 0 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 30,354,773 | fabric | hard | 16 |
| [Litematica](https://modrinth.com/mod/litematica) | 30,094,802 | fabric | hard | 26 |
| [Waystones](https://modrinth.com/mod/waystones) | 29,929,891 |  | can't port (license) | 0 |
| [Carry On](https://modrinth.com/mod/carry-on) | 29,670,364 | fabric | hard | 5 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 29,376,909 | fabric | partial | 7 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 29,280,019 | fabric | easy | 12 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 29,111,792 |  | can't port (license) | 0 |
| [Resourceful Config](https://modrinth.com/mod/resourceful-config) | 29,093,663 | fabric | hard | 3 |
| [Nature's Compass](https://modrinth.com/mod/natures-compass) | 29,000,852 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,751,357 | fabric | partial | 4 |
| [Sinytra Connector](https://modrinth.com/mod/connector) | 28,553,061 | neoforge | partial | 39 |
| [e4mc](https://modrinth.com/mod/e4mc) | 28,366,524 |  | error: This jar is for Minecraft 1.21.11 or older: its code uses names that newer versions no longer have (class_124). Check the mod's file for Minecraft 26.1 or later. | 0 |
| [Visual Workbench](https://modrinth.com/mod/visual-workbench) | 28,363,834 | fabric | partial | 0 |
| [Roughly Enough Items (REI)](https://modrinth.com/mod/rei) | 28,360,281 | fabric | easy | 33 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 28,036,976 | fabric | partial | 1 |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 27,740,797 | fabric | hard | 42 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 27,570,738 | fabric | partial | 0 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 27,047,252 | fabric | hard | 63 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,984,830 | fabric | easy | 0 |
| [Let Me Despawn](https://modrinth.com/mod/lmd) | 26,940,627 | fabric | partial | 4 |
| [GlitchCore](https://modrinth.com/mod/glitchcore) | 26,916,855 |  | can't port (license) | 0 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 26,581,363 | fabric | partial | 23 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 26,210,675 | fabric | hard | 5 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 26,091,145 | fabric | easy | 5 |
| [spark](https://modrinth.com/mod/spark) | 26,024,070 | fabric | hard | 4 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,990,036 | fabric | partial | 5 |
| [Capes](https://modrinth.com/mod/capes) | 25,755,596 | fabric | hard | 6 |
| [Comforts](https://modrinth.com/mod/comforts) | 25,598,228 | fabric | partial | 24 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,593,218 | fabric | hard | 0 |
| [Lootr](https://modrinth.com/mod/lootr) | 25,571,256 |  | can't port (license) | 0 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 25,302,899 |  | can't port (license) | 0 |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | 25,101,224 | fabric | hard | 37 |
| [Rhino](https://modrinth.com/mod/rhino) | 24,847,714 | fabric | hard | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 24,765,451 | fabric | partial | 19 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,692,510 |  | can't port (license) | 0 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 24,593,217 | fabric | partial | 18 |
| [AttributeFix](https://modrinth.com/mod/attributefix) | 24,430,438 | fabric | partial | 0 |
| [Kiwi 🥝](https://modrinth.com/mod/kiwi) | 24,281,764 | fabric | hard | 77 |
| [Almanac](https://modrinth.com/mod/almanac) | 24,234,024 | fabric | partial | 3 |
| [KubeJS](https://modrinth.com/mod/kubejs) | 24,027,019 | neoforge | partial | 160 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,708,860 | fabric | hard | 55 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 23,680,337 |  | can't port (license) | 0 |
| [MRU](https://modrinth.com/mod/mru) | 23,180,021 |  | can't port (license) | 0 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 23,133,793 | fabric | hard | 48 |
| [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack) | 22,957,287 | fabric | partial | 35 |
| [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns) | 22,954,304 |  | can't port (license) | 0 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,873,605 | fabric | hard | 18 |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | 22,518,774 |  | can't port (license) | 0 |
| [Sodium Options API](https://modrinth.com/mod/sodium-options-api) | 22,416,612 | fabric | partial | 0 |
| [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage) | 22,286,331 | fabric | partial | 6 |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | 22,074,006 |  | can't port (license) | 0 |
| [Chunky](https://modrinth.com/mod/chunky) | 21,954,995 | fabric | hard | 17 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 21,711,114 |  | can't port (license) | 0 |
| [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights) | 21,396,068 | fabric | hard | 5 |
| [Amendments](https://modrinth.com/mod/amendments) | 21,392,765 |  | can't port (license) | 0 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 21,217,776 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 21,109,687 | fabric | hard | 140 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 21,069,847 | fabric | hard | 1 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 20,987,376 | fabric | partial | 10 |
| [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals) | 20,986,723 | fabric | partial | 6 |
| [Sounds](https://modrinth.com/mod/sound) | 20,949,925 |  | can't port (license) | 0 |
| [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib) | 20,615,105 |  | can't port (license) | 0 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,503,447 | fabric | partial | 1 |
| [Cristel Lib](https://modrinth.com/mod/cristel-lib) | 20,437,371 |  | can't port (license) | 0 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 20,322,979 |  | can't port (license) | 0 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 20,309,523 |  | can't port (license) | 0 |
| [Default Options](https://modrinth.com/mod/default-options) | 20,300,310 |  | can't port (license) | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 20,084,078 | fabric | partial | 0 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 20,082,519 | fabric | partial | 2 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 20,050,021 | fabric | hard | 60 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,888,631 | fabric | easy | 7 |
| [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric) | 19,704,339 | fabric | hard | 23 |
| [Towns and Towers](https://modrinth.com/mod/towns-and-towers) | 19,692,723 |  | can't port (license) | 0 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,687,386 |  | can't port (license) | 0 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 19,433,607 | fabric | easy | 1 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 19,321,003 |  | can't port (license) | 0 |
| [TCDCommons API](https://modrinth.com/mod/tcdcommons) | 18,921,484 |  | can't port (license) | 0 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,836,907 | fabric | partial | 1 |
| [Tectonic](https://modrinth.com/mod/tectonic) | 18,703,376 | fabric | hard | 12 |
| [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib) | 18,673,526 |  | can't port (license) | 0 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,590,953 |  | can't port (license) | 0 |
| [LibJF](https://modrinth.com/mod/libjf) | 18,536,973 | fabric | hard | 0 |
| [Easy Anvils](https://modrinth.com/mod/easy-anvils) | 18,518,415 | fabric | partial | 8 |
| [ScalableLux](https://modrinth.com/mod/scalablelux) | 18,487,140 | fabric | hard | 8 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,435,720 | fabric | partial | 7 |
| [Better Combat](https://modrinth.com/mod/better-combat) | 18,274,350 |  | can't port (license) | 0 |
| [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated) | 17,871,265 | fabric | partial | 37 |
| [Not Enough Crashes](https://modrinth.com/mod/notenoughcrashes) | 17,689,289 | fabric | hard | 16 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 17,482,247 |  | can't port (license) | 0 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 17,404,046 | fabric | partial | 2 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 17,392,280 | fabric | easy | 2 |
| [Yes Steve Model](https://modrinth.com/mod/yes-steve-model) | 17,392,106 |  | can't port (license) | 0 |
| [CICADA](https://modrinth.com/mod/cicada) | 17,332,682 | fabric | partial | 0 |
| [Global Packs](https://modrinth.com/mod/globalpacks) | 17,173,003 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 17,031,596 | fabric | partial | 1 |
| [What Are They Up To (Watut)](https://modrinth.com/mod/what-are-they-up-to) | 16,725,252 |  | can't port (license) | 0 |
| [JamLib](https://modrinth.com/mod/jamlib) | 16,598,630 | fabric | easy | 4 |
| [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api) | 16,581,052 | fabric | partial | 44 |
| [ukulib](https://modrinth.com/mod/ukulib) | 16,537,092 | fabric | partial | 2 |
| [BetterEnd](https://modrinth.com/mod/betterend) | 16,469,188 | fabric | hard | 49 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,445,614 |  | can't port (license) | 0 |
| [JourneyMap](https://modrinth.com/mod/journeymap) | 16,254,990 |  | can't port (license) | 0 |
| [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft) | 16,127,276 | fabric | hard | 16 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 16,003,953 |  | can't port (license) | 0 |
| [TxniLib](https://modrinth.com/mod/txnilib) | 15,918,286 | fabric | easy | 1 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 15,685,268 | fabric | easy | 7 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,614,893 | fabric | partial | 26 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,599,326 | fabric | partial | 3 |
| [Ping Wheel](https://modrinth.com/mod/ping-wheel) | 15,555,391 | fabric | partial | 3 |
| [Nuit](https://modrinth.com/mod/nuit) | 15,383,836 | fabric | hard | 4 |
| [Prickle](https://modrinth.com/mod/prickle) | 15,355,996 | fabric | easy | 0 |
| [ModernFix-mVUS](https://modrinth.com/mod/modernfix-mvus) | 15,342,714 | fabric | hard | 66 |
| [Easy Magic](https://modrinth.com/mod/easy-magic) | 15,160,417 | fabric | partial | 9 |
| [Axiom](https://modrinth.com/mod/axiom) | 15,134,750 |  | can't port (license) | 0 |
| [Artifacts](https://modrinth.com/mod/artifacts) | 15,118,890 | fabric | partial | 49 |
| [Resourcify](https://modrinth.com/mod/resourcify) | 15,043,839 | fabric | hard | 9 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 14,998,180 | fabric | easy | 1 |
| [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie) | 14,711,174 | neoforge | easy | 1 |
| [Guard Villagers](https://modrinth.com/mod/guard-villagers) | 14,484,894 |  | can't port (license) | 0 |
| [CraftPresence](https://modrinth.com/mod/craftpresence) | 14,473,680 | fabric | hard | 5 |
| [Make Bubbles Pop](https://modrinth.com/mod/make_bubbles_pop) | 14,409,517 |  | can't port (license) | 0 |
| [Dynamic Trees](https://modrinth.com/mod/dynamictrees) | 14,379,893 | neoforge | partial | 48 |
| [Smooth Scrolling](https://modrinth.com/mod/smooth-scroll) | 14,278,967 | fabric | hard | 18 |
| [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm) | 14,179,797 | fabric | partial | 16 |
| [BetterNether](https://modrinth.com/mod/betternether) | 14,153,505 | fabric | partial | 59 |
| [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone) | 14,135,563 | fabric | hard | 4 |
| [Flashback](https://modrinth.com/mod/flashback) | 14,113,815 |  | can't port (license) | 0 |
| [RightClickHarvest](https://modrinth.com/mod/rightclickharvest) | 14,068,488 | fabric | partial | 1 |
| [Subtle Effects](https://modrinth.com/mod/subtle-effects) | 14,005,787 |  | can't port (license) | 0 |
| [FallingTree](https://modrinth.com/mod/fallingtree) | 13,797,693 | fabric | easy | 1 |
| [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded) | 13,622,922 | fabric | hard | 25 |
| [Better Block Entities](https://modrinth.com/mod/better-block-entities) | 13,574,758 | fabric | partial | 10 |
| [Sodium Extras](https://modrinth.com/mod/sodium-extras) | 13,566,713 | fabric | partial | 3 |
| [BCLib](https://modrinth.com/mod/bclib) | 13,486,260 | fabric | hard | 30 |
| [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides) | 13,430,929 | fabric | hard | 9 |
| [Connector Extras](https://modrinth.com/mod/connector-extras) | 13,384,964 | neoforge | partial | 2 |
| [Explorer's Compass](https://modrinth.com/mod/explorers-compass) | 13,345,838 |  | can't port (license) | 0 |
| [GraveStone Mod](https://modrinth.com/mod/gravestone-mod) | 13,322,251 |  | can't port (license) | 0 |
| [Villager Names](https://modrinth.com/mod/villager-names-serilum) | 13,258,961 |  | can't port (license) | 0 |
| [Respackopts](https://modrinth.com/mod/respackopts) | 12,935,338 | fabric | hard | 10 |
| [Rebind Narrator](https://modrinth.com/mod/rebind-narrator) | 12,830,323 | fabric | partial | 0 |
| [AzureLib](https://modrinth.com/mod/azurelib) | 12,799,093 | fabric | partial | 21 |
| [Friends&Foes (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes) | 12,775,992 |  | can't port (license) | 0 |
| [XaeroPlus](https://modrinth.com/mod/xaeroplus) | 12,771,083 | fabric | partial | 11 |
| [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs) | 12,705,650 | neoforge | partial | 20 |
| [Carpet](https://modrinth.com/mod/carpet) | 12,463,296 | fabric | hard | 238 |
| [Diagonal Fences](https://modrinth.com/mod/diagonal-fences) | 12,334,386 | fabric | partial | 0 |
| [Macaw's Windows](https://modrinth.com/mod/macaws-windows) | 12,317,794 |  | can't port (license) | 0 |
| [Naturalist](https://modrinth.com/mod/naturalist) | 12,240,719 |  | can't port (license) | 0 |
| [Advanced Netherite](https://modrinth.com/mod/advanced-netherite) | 12,231,984 |  | can't port (license) | 0 |
| [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) | 12,186,752 |  | can't port (license) | 0 |
| [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) | 12,180,003 | fabric | partial | 10 |
| [Blur+](https://modrinth.com/mod/blur-plus) | 12,177,654 | fabric | partial | 14 |
| [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls) | 12,096,021 | fabric | easy | 0 |
| [Paxi](https://modrinth.com/mod/paxi) | 12,013,853 | fabric | hard | 6 |
| [UniLib](https://modrinth.com/mod/unilib) | 11,779,699 | fabric | easy | 3 |
| [Highlight](https://modrinth.com/mod/highlight) | 11,680,796 | fabric | partial | 5 |
| [Cull Leaves](https://modrinth.com/mod/cull-leaves) | 11,618,664 | fabric | partial | 0 |
| [Fast Noise](https://modrinth.com/mod/zfastnoise) | 11,540,502 | fabric | hard | 4 |
| [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud) | 11,520,322 | fabric | partial | 2 |
| [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina) | 11,487,300 | fabric | partial | 8 |
| [Legendary Tooltips](https://modrinth.com/mod/legendary-tooltips) | 11,481,546 |  | can't port (license) | 0 |
| [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated) | 11,361,806 | fabric | easy | 0 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | 11,271,098 |  | can't port (license) | 0 |
| [Neat](https://modrinth.com/mod/neat) | 11,214,878 |  | can't port (license) | 0 |
| [Crafting Tweaks](https://modrinth.com/mod/crafting-tweaks) | 11,166,473 |  | can't port (license) | 0 |
| [Nature's Spirit](https://modrinth.com/mod/natures-spirit) | 11,153,529 |  | can't port (license) | 0 |
| [Starter Kit](https://modrinth.com/mod/starter-kit) | 11,139,979 |  | can't port (license) | 0 |
| [Overflowing Bars](https://modrinth.com/mod/overflowing-bars) | 11,128,174 | fabric | partial | 3 |
| [Client Tweaks](https://modrinth.com/mod/client-tweaks) | 11,100,977 |  | can't port (license) | 0 |
| [Nuit Interop](https://modrinth.com/mod/nuit-interop) | 10,991,294 | fabric | partial | 2 |
| [Better Mods Button](https://modrinth.com/mod/better-mods-button) | 10,947,263 | neoforge | partial | 8 |
| [Fast Paintings](https://modrinth.com/mod/fast-paintings) | 10,906,098 |  | can't port (license) | 0 |
| [Stoneworks](https://modrinth.com/mod/stoneworks) | 10,876,390 | fabric | partial | 0 |
| [Iron Furnaces](https://modrinth.com/mod/iron-furnaces) | 10,708,618 | neoforge | easy | 2 |
| [Hardcore Revival](https://modrinth.com/mod/hardcore-revival) | 10,530,404 |  | can't port (license) | 0 |
| [Regions Unexplored](https://modrinth.com/mod/regions-unexplored) | 10,503,519 | fabric | hard | 42 |
| [AsyncParticles](https://modrinth.com/mod/asyncparticles) | 10,478,602 | fabric | hard | 93 |
| [Ambient Environment](https://modrinth.com/mod/ambient-environment) | 10,362,167 | fabric | easy | 0 |
| [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges) | 10,317,462 |  | can't port (license) | 0 |
| [No Resource Pack Warnings](https://modrinth.com/mod/no-resource-pack-warnings) | 10,197,762 | fabric | hard | 4 |
| [The Bumblezone - Fabric](https://modrinth.com/mod/the-bumblezone-fabric) | 10,086,844 |  | can't port (license) | 0 |
| [Just Enough Effect Descriptions (JEED)](https://modrinth.com/mod/just-enough-effect-descriptions-jeed) | 10,035,398 |  | can't port (license) | 0 |
| [Trading Post](https://modrinth.com/mod/trading-post) | 10,020,157 | fabric | partial | 5 |
| [bad packets](https://modrinth.com/mod/badpackets) | 9,971,056 | fabric | partial | 12 |
| [Chef's Delight - Farmer's Delight Villagers](https://modrinth.com/mod/chefs-delight) | 9,928,991 | fabric | partial | 0 |
| [Traveler's Titles](https://modrinth.com/mod/travelers-titles) | 9,839,844 | fabric | partial | 2 |
| [Immersive Melodies](https://modrinth.com/mod/immersive-melodies) | 9,796,702 | fabric | easy | 9 |
| [Xaero Zoomout](https://modrinth.com/mod/xaero-zoomout) | 9,727,955 | fabric | hard | 0 |
| [Rechiseled](https://modrinth.com/mod/rechiseled) | 9,726,034 |  | can't port (license) | 0 |
| [Stendhal](https://modrinth.com/mod/stendhal) | 9,626,307 |  | can't port (license) | 0 |
| [Villages&Pillages](https://modrinth.com/mod/villages-and-pillages) | 9,597,921 |  | can't port (license) | 0 |
| [VillagersPlus](https://modrinth.com/mod/villagersplus) | 9,593,931 | fabric | hard | 10 |
| [Item Borders](https://modrinth.com/mod/item-borders) | 9,495,312 |  | can't port (license) | 0 |
| [Smooth Swapping](https://modrinth.com/mod/smooth-swapping) | 9,449,618 | fabric | easy | 2 |
| [Particle Effects](https://modrinth.com/mod/particle-effects) | 9,333,486 |  | can't port (license) | 0 |
| [Not Enough Recipe Book [NERB]](https://modrinth.com/mod/notenoughrecipebook) | 9,263,902 |  | can't port (license) | 0 |
| [Enchanting Infuser](https://modrinth.com/mod/enchanting-infuser) | 9,125,278 | fabric | partial | 5 |
| [Noxesium](https://modrinth.com/mod/noxesium) | 9,050,405 | fabric | hard | 97 |
| [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough) | 9,017,864 | fabric | easy | 14 |
| [Magnum Torch](https://modrinth.com/mod/magnum-torch) | 8,982,881 | fabric | partial | 3 |
| [GPUBooster](https://modrinth.com/mod/gputape) | 8,950,807 | fabric | hard | 23 |
| [Config Manager](https://modrinth.com/mod/configmanager) | 8,940,286 | fabric | easy | 0 |
| [Macaw's Doors](https://modrinth.com/mod/macaws-doors) | 8,879,875 | fabric | easy | 0 |
| [AdoraBuild: Structures](https://modrinth.com/mod/adorabuild-structures) | 8,862,350 |  | can't port (license) | 0 |
| [Just Enough Breeding (JEBr)](https://modrinth.com/mod/justenoughbreeding) | 8,832,887 | fabric | partial | 2 |
| [ViaFabricPlus](https://modrinth.com/mod/viafabricplus) | 8,831,519 | fabric | hard | 408 |
| [Ageing Spawners](https://modrinth.com/mod/ageing-spawners) | 8,757,907 | neoforge | easy | 0 |
| [Cool Rain](https://modrinth.com/mod/coolrain) | 8,737,012 |  | can't port (license) | 0 |
| [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs) | 8,733,239 |  | can't port (license) | 0 |
| [Status Effect Bars](https://modrinth.com/mod/status-effect-bars) | 8,706,734 | fabric | partial | 5 |
| [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen) | 8,704,080 | fabric | hard | 1 |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | 8,693,314 | fabric | hard | 30 |
| [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info) | 8,688,554 | fabric | partial | 16 |
| [voxy](https://modrinth.com/mod/voxy) | 8,677,262 |  | can't port (license) | 0 |
| [TslatEntityStatus](https://modrinth.com/mod/tslatentitystatus) | 8,649,348 | fabric | hard | 8 |
| [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic) | 8,641,111 | fabric | partial | 44 |
| [CobbleFurnies](https://modrinth.com/mod/cobblefurnies) | 8,607,629 | fabric | partial | 0 |
| [Custom Villager Trades](https://modrinth.com/mod/custom-villager-trades) | 8,575,209 |  | can't port (license) | 0 |
| [Tweakeroo](https://modrinth.com/mod/tweakeroo) | 8,499,543 | fabric | hard | 109 |
| [Emotecraft](https://modrinth.com/mod/emotecraft) | 8,441,962 | fabric | hard | 49 |
| [Punchy!](https://modrinth.com/mod/punchy-fpa) | 8,406,589 |  | can't port (license) | 0 |
| [FPS Reducer](https://modrinth.com/mod/fps-reducer) | 8,372,362 |  | can't port (license) | 0 |
| [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 8,295,000 |  | can't port (license) | 0 |
| [Kambrik](https://modrinth.com/mod/kambrik) | 8,245,189 |  | error: This jar is for Minecraft 1.21.11 or older: its code uses names that newer versions no longer have (class_1041). Check the mod's file for Minecraft 26.1 or later. | 0 |
| [Crawl](https://modrinth.com/mod/crawl) | 8,220,029 | fabric | partial | 12 |
| [Nyf's Spiders](https://modrinth.com/mod/nyfs-spiders) | 8,157,560 | fabric | partial | 4 |
| [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs) | 8,052,279 |  | can't port (license) | 0 |
| [Library Ferret](https://modrinth.com/mod/library-ferret) | 8,037,523 |  | can't port (license) | 0 |
| [Drip Sounds](https://modrinth.com/mod/dripsounds) | 8,024,968 | fabric | partial | 5 |
| [Full Brightness Toggle](https://modrinth.com/mod/full-brightness-toggle) | 8,007,414 |  | can't port (license) | 0 |
| [Simple Rich Discord Presence](https://modrinth.com/mod/srdp) | 7,994,470 |  | can't port (license) | 0 |
| [WalksyLib](https://modrinth.com/mod/walksylib) | 7,989,351 | fabric | hard | 20 |
| [Immersive Armors](https://modrinth.com/mod/immersive-armors) | 7,933,612 | fabric | easy | 4 |
| [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture) | 7,925,369 |  | can't port (license) | 0 |
| [Better Selection](https://modrinth.com/mod/better-selection) | 7,887,459 | fabric | partial | 3 |
| [Better Archeology](https://modrinth.com/mod/better-archeology) | 7,862,574 | fabric | partial | 17 |
| [Bartering Station](https://modrinth.com/mod/bartering-station) | 7,828,207 | fabric | partial | 1 |
| [Cave Dust](https://modrinth.com/mod/cave-dust) | 7,810,065 | fabric | partial | 0 |
| [Nvidium](https://modrinth.com/mod/nvidium) | 7,786,303 | fabric | hard | 0 |
| [Auth Me](https://modrinth.com/mod/auth-me) | 7,760,906 | fabric | hard | 10 |
| [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp) | 7,760,672 | fabric | hard | 23 |
| [Wakes](https://modrinth.com/mod/wakes) | 7,751,618 | fabric | hard | 3 |
| [Better Compatibility Checker](https://modrinth.com/mod/better-compatibility-checker) | 7,723,430 |  | can't port (license) | 0 |
| [AdventureZ](https://modrinth.com/mod/adventurez) | 7,708,867 | fabric | hard | 44 |
| [Chat Patches](https://modrinth.com/mod/chatpatches) | 7,533,185 | fabric | partial | 22 |
| [Just Enough Resources (JER)](https://modrinth.com/mod/just-enough-resources-jer) | 7,504,706 |  | can't port (license) | 0 |
| [Every Compat (Wood Good)](https://modrinth.com/mod/every-compat) | 7,470,986 |  | can't port (license) | 0 |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | 7,467,712 |  | can't port (license) | 0 |
| [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement) | 7,425,920 | fabric | easy | 2 |
| [Difficulty Lock](https://modrinth.com/mod/difficulty-lock) | 7,422,141 |  | can't port (license) | 0 |
| [Bridging Mod](https://modrinth.com/mod/bridging-mod) | 7,371,601 | fabric | partial | 0 |
| [SmartBrainLib](https://modrinth.com/mod/smartbrainlib) | 7,369,427 | fabric | easy | 16 |
| [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin) | 7,363,042 | fabric | partial | 4 |
| [Dynamic Surroundings](https://modrinth.com/mod/dynamicsurroundingsfabric) | 7,356,049 | fabric | hard | 75 |
| [MiniHUD](https://modrinth.com/mod/minihud) | 7,349,222 | fabric | hard | 43 |
| [Nether Chested](https://modrinth.com/mod/nether-chested) | 7,321,527 | fabric | partial | 3 |
| [Sit](https://modrinth.com/mod/bl4cks-sit) | 7,316,593 | fabric | easy | 0 |
| [Configured Defaults](https://modrinth.com/mod/configured-defaults) | 7,309,160 | fabric | hard | 0 |
| [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster) | 7,300,828 | fabric | easy | 5 |
| [TrashSlot](https://modrinth.com/mod/trashslot) | 7,251,697 |  | can't port (license) | 0 |
| [Jump Over Fences](https://modrinth.com/mod/jump-over-fences) | 7,250,387 | fabric | easy | 1 |
| [Combat Roll](https://modrinth.com/mod/combat-roll) | 7,199,523 | fabric | partial | 10 |
| [Cape Provider](https://modrinth.com/mod/cape-provider) | 7,197,874 | fabric | hard | 7 |
| [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul) | 7,183,718 | fabric | easy | 2 |
| [KleeSlabs](https://modrinth.com/mod/kleeslabs) | 7,105,018 |  | can't port (license) | 0 |
| [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated) | 7,087,275 | fabric | partial | 9 |
| [Gnetum](https://modrinth.com/mod/gnetum) | 7,086,727 | fabric | hard | 17 |
| [Immersive UI](https://modrinth.com/mod/immersive-ui) | 7,067,760 |  | can't port (license) | 0 |
| [Client Sort](https://modrinth.com/mod/clientsort) | 7,043,426 | fabric | easy | 9 |
| [Fast Scrolling](https://modrinth.com/mod/fast-scrolling) | 7,020,765 | fabric | hard | 0 |
| [Sodium Options Mod Compat](https://modrinth.com/mod/sodium-options-mod-compat) | 6,958,072 |  | can't port (license) | 0 |
| [Sawmill](https://modrinth.com/mod/universal-sawmill) | 6,949,487 |  | can't port (license) | 0 |
| [Explorations](https://modrinth.com/mod/explorations) | 6,900,012 |  | can't port (license) | 0 |
| [YUNG's Menu Tweaks](https://modrinth.com/mod/yungs-menu-tweaks) | 6,887,766 | fabric | partial | 5 |
| [Tool Stats](https://modrinth.com/mod/tool-stats) | 6,834,414 | fabric | partial | 1 |
| [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep) | 6,819,586 | fabric | partial | 0 |
| [True Ending - Ender Dragon Overhaul](https://modrinth.com/mod/true-ending) | 6,815,763 |  | can't port (license) | 0 |
| [Create: Enchantment Industry](https://modrinth.com/mod/create-enchantment-industry) | 6,768,747 | fabric | partial | 9 |
| [Sodium Leaf Culling](https://modrinth.com/mod/sodiumleafculling) | 6,711,936 | fabric | partial | 0 |
| [Applied Energistics 2](https://modrinth.com/mod/ae2) | 6,705,598 |  | can't port (license) | 0 |
| [Spell Engine](https://modrinth.com/mod/spell-engine) | 6,676,814 | fabric | hard | 57 |
| [End Remastered](https://modrinth.com/mod/endrem) | 6,636,395 | fabric | hard | 4 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | 6,604,809 | neoforge | hard | 20 |
| [Exordium](https://modrinth.com/mod/exordium) | 6,572,486 | fabric | hard | 0 |
| [Held Item Info](https://modrinth.com/mod/held-item-info) | 6,509,513 | fabric | easy | 10 |
| [Cobweb](https://modrinth.com/mod/cobweb) | 6,480,568 |  | can't port (license) | 0 |
| [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) | 6,409,438 | neoforge | easy | 7 |
| [Hold My Items](https://modrinth.com/mod/hold-my-items) | 6,401,528 |  | can't port (license) | 0 |
| [Spell Power Attributes](https://modrinth.com/mod/spell-power) | 6,398,855 | fabric | partial | 8 |
| [Jade Addons (Neo/Forge)](https://modrinth.com/mod/jade-addons-forge) | 6,398,066 |  | can't port (license) | 0 |
| [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged) | 6,397,757 | fabric | partial | 29 |
| [Simple Hats](https://modrinth.com/mod/simple-hats) | 6,341,373 |  | can't port (license) | 0 |
| [Fadeless](https://modrinth.com/mod/fadeless) | 6,325,223 | fabric | easy | 5 |
| [SecurityCraft](https://modrinth.com/mod/security-craft) | 6,284,109 | neoforge | hard | 97 |
| [Sophisticated Storage](https://modrinth.com/mod/sophisticated-storage) | 6,282,300 |  | can't port (license) | 0 |
| [Music Notification](https://modrinth.com/mod/music-notification) | 6,272,055 | fabric | easy | 10 |
| [From The Fog](https://modrinth.com/mod/from-the-fog) | 6,270,067 |  | can't port (license) | 0 |
| [Camera Utils](https://modrinth.com/mod/camera-utils) | 6,263,104 |  | can't port (license) | 0 |
| [Ecologics](https://modrinth.com/mod/ecologics) | 6,223,076 |  | can't port (license) | 0 |
| [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher) | 6,200,381 | fabric | hard | 9 |
| [Redirected](https://modrinth.com/mod/redirected) | 6,188,639 | fabric | hard | 43 |
| [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes) | 6,114,027 | fabric | partial | 0 |
| [Snowy Spirit](https://modrinth.com/mod/snowy-spirit) | 6,101,219 |  | can't port (license) | 0 |
| [MezzConfig](https://modrinth.com/mod/mezzconfig) | 6,097,244 | fabric | easy | 0 |
| [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings) | 6,089,055 | fabric | easy | 0 |
| [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) | 6,065,263 | neoforge | easy | 8 |
| [Better Days](https://modrinth.com/mod/betterdays) | 6,064,644 | fabric | partial | 4 |
| [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn) | 6,052,000 | fabric | easy | 0 |
| [Better Clouds](https://modrinth.com/mod/better-clouds) | 5,972,004 | fabric | hard | 20 |
| [Just Enough Professions (JEP)](https://modrinth.com/mod/just-enough-professions-jep) | 5,917,589 | fabric | partial | 0 |
| [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod) | 5,911,473 | fabric | easy | 1 |
| [Promenade](https://modrinth.com/mod/promenade) | 5,893,142 |  | can't port (license) | 0 |
| [Wizards (RPG Series)](https://modrinth.com/mod/wizards) | 5,861,734 |  | can't port (license) | 0 |
| [Modpack Update Checker](https://modrinth.com/mod/modpack-update-checker) | 5,819,869 |  | can't port (license) | 0 |
| [Kaleidoscope World Liquor](https://modrinth.com/mod/kaleidoscope-world-liquor) | 5,813,425 |  | can't port (license) | 0 |
| [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric) | 5,804,594 | fabric | hard | 40 |
| [MaFgLib](https://modrinth.com/mod/mafglib) | 5,793,409 | neoforge | hard | 48 |
| [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt) | 5,767,139 | fabric | easy | 11 |
| [Immersive Paintings](https://modrinth.com/mod/immersive-paintings) | 5,753,446 | fabric | partial | 5 |
| [Mindful Darkness](https://modrinth.com/mod/mindful-darkness) | 5,741,118 | fabric | partial | 4 |
| [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer) | 5,740,734 | fabric | easy | 7 |
| [Silk](https://modrinth.com/mod/silk) | 5,735,861 | fabric | easy | 18 |
| [DragonLoot](https://modrinth.com/mod/dragonloot) | 5,713,597 | fabric | easy | 6 |
| [Structure Gel API](https://modrinth.com/mod/structure-gel-api) | 5,711,167 |  | can't port (license) | 0 |
| [Wraith Waystones](https://modrinth.com/mod/fwaystones) | 5,707,195 | fabric | hard | 10 |
| [Elytra Trims](https://modrinth.com/mod/elytra-trims) | 5,665,150 | fabric | easy | 12 |
| [VulkanMod](https://modrinth.com/mod/vulkanmod) | 5,624,505 | fabric | hard | 100 |
| [Chat Tools](https://modrinth.com/mod/chat-tools) | 5,616,822 | fabric | hard | 25 |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked) | 5,608,212 |  | can't port (license) | 0 |
| [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings) | 5,604,617 |  | can't port (license) | 0 |
| [Runes](https://modrinth.com/mod/runes) | 5,570,562 |  | can't port (license) | 0 |
| [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler) | 5,530,886 | fabric | partial | 5 |
| [Mutant Monsters](https://modrinth.com/mod/mutant-monsters) | 5,513,705 | fabric | partial | 24 |
| [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api) | 5,508,175 | fabric | partial | 26 |
| [Skyblocker • Hypixel Skyblock](https://modrinth.com/mod/skyblocker-liap) | 5,498,233 | fabric | hard | 85 |
| [Reacharound](https://modrinth.com/mod/reacharound) | 5,471,191 |  | can't port (license) | 0 |
| [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight) | 5,455,949 | fabric | partial | 0 |
| [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader) | 5,431,080 | fabric | easy | 0 |
| [TotemCounter](https://modrinth.com/mod/totemcounter) | 5,424,994 | fabric | partial | 5 |
| [Friends&Foes (Forge/NeoForge)](https://modrinth.com/mod/friends-and-foes-forge) | 5,405,864 |  | can't port (license) | 0 |
| [Ok Zoomer - It's Zoom!](https://modrinth.com/mod/ok-zoomer) | 5,395,782 |  | can't port (license) | 0 |
| [SkyHanni for Hypixel SkyBlock](https://modrinth.com/mod/skyhanni) | 5,390,500 | fabric | hard | 42 |
| [Towers of the Wild Modded](https://modrinth.com/mod/totw-modded) | 5,372,651 |  | can't port (license) | 0 |
| [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors) | 5,364,793 | fabric | easy | 0 |
| [No Chat Restrictions](https://modrinth.com/mod/no-chat-restrictions) | 5,355,475 | fabric | hard | 3 |
| [FPS - Display](https://modrinth.com/mod/fpsdisplay) | 5,352,741 | fabric | easy | 0 |
| [BedrockIfy](https://modrinth.com/mod/bedrockify) | 5,308,240 |  | can't port (license) | 0 |
| [Structure Pool API](https://modrinth.com/mod/structure-pool-api) | 5,284,884 | fabric | hard | 0 |
| [Shield Statuses](https://modrinth.com/mod/shield-statuses) | 5,230,907 | fabric | partial | 2 |
| [Entity View Distance](https://modrinth.com/mod/entity-view-distance) | 5,208,104 | fabric | easy | 3 |
| [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks) | 5,182,404 | fabric | hard | 9 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | 5,147,530 | fabric | partial | 1 |
| [Yuushya Townscape](https://modrinth.com/mod/yuushya-townscape) | 5,092,096 |  | can't port (license) | 0 |
| [Net Music](https://modrinth.com/mod/net-music) | 5,089,322 |  | can't port (license) | 0 |
| [Corpse](https://modrinth.com/mod/corpse) | 5,079,818 |  | can't port (license) | 0 |
| [Jade Addons (Fabric)](https://modrinth.com/mod/jade-addons-fabric) | 5,077,270 |  | can't port (license) | 0 |
| [VoidZ](https://modrinth.com/mod/voidz) | 5,063,687 | fabric | partial | 7 |
| [Pufferfish's Skills](https://modrinth.com/mod/skills) | 5,036,237 |  | can't port (license) | 0 |
| [Fragmentum](https://modrinth.com/mod/fragmentum) | 5,025,401 |  | can't port (license) | 0 |
| [Toni's Immersive Lanterns](https://modrinth.com/mod/immersive-lanterns) | 5,019,704 |  | can't port (license) | 0 |
| [Man of Many Planes](https://modrinth.com/mod/man-of-many-planes) | 5,011,929 |  | can't port (license) | 0 |
| [Better Tridents](https://modrinth.com/mod/better-tridents) | 5,010,323 | fabric | partial | 3 |
| [Jewelry (RPG Series)](https://modrinth.com/mod/jewelry) | 4,982,013 |  | can't port (license) | 0 |
| [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays) | 4,980,504 |  | can't port (license) | 0 |
| [Thermoo](https://modrinth.com/mod/thermoo) | 4,978,004 | fabric | partial | 27 |
| [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen) | 4,958,875 | fabric | partial | 4 |
| [PlayerRevive](https://modrinth.com/mod/playerrevive) | 4,940,048 | neoforge | hard | 7 |
| [YUNG's Cave Biomes](https://modrinth.com/mod/yungs-cave-biomes) | 4,931,606 |  | can't port (license) | 0 |
| [Move Subtitles](https://modrinth.com/mod/move-subtitles) | 4,931,072 | fabric | easy | 0 |
| [Colorful Hearts](https://modrinth.com/mod/colorful-hearts) | 4,926,597 | fabric | partial | 6 |
| [Common Network](https://modrinth.com/mod/common-network) | 4,925,520 | fabric | easy | 0 |
| [Prefab](https://modrinth.com/mod/prefab) | 4,918,547 | fabric | easy | 4 |
| [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone) | 4,917,963 | fabric | partial | 2 |
| [Polymer](https://modrinth.com/mod/polymer) | 4,909,884 | fabric | hard | 207 |
| [Snow](https://modrinth.com/mod/snow) | 4,902,497 |  | can't port (license) | 0 |
| [Nicer Skies](https://modrinth.com/mod/nicer-skies) | 4,898,002 | fabric | easy | 3 |
| [Carved Wood](https://modrinth.com/mod/carved-wood) | 4,890,362 |  | can't port (license) | 0 |
| [L2 Library](https://modrinth.com/mod/l2library) | 4,848,646 | neoforge | partial | 0 |
| [Frostiful](https://modrinth.com/mod/frostiful) | 4,843,383 | fabric | partial | 65 |
| [Dungeons and Taverns Ancient City Overhaul](https://modrinth.com/mod/dungeons-and-taverns-ancient-city-overhaul) | 4,818,590 |  | can't port (license) | 0 |
| [ToadLib](https://modrinth.com/mod/toadlib) | 4,781,386 | fabric | hard | 8 |
| [Better Than Mending](https://modrinth.com/mod/better-than-mending) | 4,770,486 | fabric | easy | 0 |
| [Status Effect Timer](https://modrinth.com/mod/statuseffecttimer) | 4,724,926 | fabric | easy | 0 |
| [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn) | 4,698,141 | fabric | easy | 5 |
| [Distraction Free Recipes (EMI / REI / JEI)](https://modrinth.com/mod/distraction-free-recipes) | 4,695,116 |  | can't port (license) | 0 |
| [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes) | 4,675,859 | fabric | partial | 2 |
| [Longer Chat History](https://modrinth.com/mod/longer-chat-history) | 4,671,589 |  | can't port (license) | 0 |
| [Moar Concrete](https://modrinth.com/mod/moar-concrete) | 4,665,161 | fabric | easy | 0 |
| [Diagonal Walls](https://modrinth.com/mod/diagonal-walls) | 4,655,028 | fabric | partial | 0 |
| [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes) | 4,636,092 | fabric | hard | 5 |
| [Storage Drawers](https://modrinth.com/mod/storagedrawers) | 4,630,257 | fabric | easy | 3 |
| [Server Pinger Fixer](https://modrinth.com/mod/serverpingerfixer) | 4,599,463 | fabric | hard | 1 |
| [Diagonal Windows](https://modrinth.com/mod/diagonal-windows) | 4,595,923 | fabric | partial | 0 |
| [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps) | 4,560,728 |  | can't port (license) | 0 |
| [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal) | 4,557,829 | fabric | partial | 2 |
| [WTHIT](https://modrinth.com/mod/wthit) | 4,536,723 |  | can't port (license) | 0 |
| [No Telemetry](https://modrinth.com/mod/no-telemetry) | 4,480,888 | fabric | hard | 4 |
| [LibZ](https://modrinth.com/mod/libz) | 4,473,443 | fabric | partial | 4 |
| [BetterHurtCam](https://modrinth.com/mod/betterhurtcam) | 4,416,226 | fabric | partial | 0 |
| [Medieval Buildings](https://modrinth.com/mod/medieval-buildings) | 4,404,678 |  | can't port (license) | 0 |
| [The Bumblezone - NeoForge/Forge](https://modrinth.com/mod/the-bumblezone) | 4,393,976 |  | can't port (license) | 0 |
| [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn) | 4,386,742 | fabric | hard | 86 |
| [Plasmo Voice](https://modrinth.com/mod/plasmo-voice) | 4,359,825 | fabric | partial | 30 |
| [Fast Item Frames](https://modrinth.com/mod/fast-item-frames) | 4,349,805 | fabric | hard | 7 |
| [Grind enchantments](https://modrinth.com/mod/grind-enchantments) | 4,340,806 | fabric | partial | 5 |
| [CraterLib](https://modrinth.com/mod/craterlib) | 4,330,810 | fabric | hard | 11 |
| [Armor Statues](https://modrinth.com/mod/armor-statues) | 4,306,871 | fabric | partial | 0 |
| [Joy of Painting](https://modrinth.com/mod/joy-of-painting) | 4,297,631 | fabric | partial | 5 |
| [Faux Custom Entity Data](https://modrinth.com/mod/faux-custom-entity-data) | 4,271,263 | fabric | easy | 0 |
| [Female Gender Mod](https://modrinth.com/mod/female-gender) | 4,247,735 | fabric | hard | 18 |
| [Better ModList](https://modrinth.com/mod/better-modlist) | 4,240,064 | neoforge | partial | 12 |
| [Autochef's Delight](https://modrinth.com/mod/autochefs-delight) | 4,217,663 |  | can't port (license) | 0 |
