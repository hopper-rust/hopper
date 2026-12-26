# Library survey

Hopper's checker run on the 17007 most downloaded Fabric and NeoForge mods that run on the client for Minecraft 26.x on Modrinth, on 2026-12-26, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| can't port (license) | 6210 |
| partial | 4549 |
| easy | 4524 |
| hard | 1699 |
| error | 25 |

## Before and after (since 2026-12-22)

| Verdict | Before | After |
| --- | --- | --- |
| easy | 3879 | 4524 |
| partial | 3523 | 4549 |
| hard | 3219 | 1699 |
| can't port (license) | 6112 | 6210 |
| error | 22 | 25 |

Mods whose verdict changed:

- [Cloth Config API](https://modrinth.com/mod/cloth-config): hard → easy
- [Mod Menu](https://modrinth.com/mod/modmenu): hard → partial
- [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl): hard → partial
- [Architectury API](https://modrinth.com/mod/architectury-api): hard → partial
- [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features): hard → partial
- [AppleSkin](https://modrinth.com/mod/appleskin): partial → easy
- [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client): easy → partial
- [Continuity](https://modrinth.com/mod/continuity): hard → partial
- [Text Placeholder API](https://modrinth.com/mod/placeholder-api): hard → partial
- [More Culling](https://modrinth.com/mod/moreculling): hard → partial
- [Zoomify (Zoom)](https://modrinth.com/mod/zoomify): hard → partial
- [Dynamic FPS](https://modrinth.com/mod/dynamic-fps): easy → hard
- [Puzzles Lib](https://modrinth.com/mod/puzzles-lib): hard → partial
- [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks): partial → easy
- [No Chat Reports](https://modrinth.com/mod/no-chat-reports): hard → partial
- [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered): hard → partial
- [Debugify](https://modrinth.com/mod/debugify): hard → partial
- [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions): easy → partial
- [Resourceful Lib](https://modrinth.com/mod/resourceful-lib): hard → partial
- [YUNG's API](https://modrinth.com/mod/yungs-api): hard → partial
- [libIPN](https://modrinth.com/mod/libipn): hard → partial
- [Curios API](https://modrinth.com/mod/curios): hard → partial
- [MidnightLib](https://modrinth.com/mod/midnightlib): hard → easy
- [Visuality](https://modrinth.com/mod/visuality): partial → easy
- [More Chat History](https://modrinth.com/mod/morechathistory): partial → easy
- [Carry On](https://modrinth.com/mod/carry-on): hard → easy
- [Roughly Enough Items (REI)](https://modrinth.com/mod/rei): hard → partial
- [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks): hard → partial
- [Athena](https://modrinth.com/mod/athena-ctm): hard → partial
- [Comforts](https://modrinth.com/mod/comforts): hard → partial
- [Freecam](https://modrinth.com/mod/freecam): hard → partial
- [Particle Rain](https://modrinth.com/mod/particle-rain): hard → partial
- [AttributeFix](https://modrinth.com/mod/attributefix): easy → partial
- [Kiwi 🥝](https://modrinth.com/mod/kiwi): hard → partial
- [KubeJS](https://modrinth.com/mod/kubejs): hard → partial
- [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack): hard → partial
- [Sodium Options API](https://modrinth.com/mod/sodium-options-api): easy → partial
- [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage): hard → partial
- [Chunky](https://modrinth.com/mod/chunky): hard → partial
- [Particle Core](https://modrinth.com/mod/particle-core): hard → partial
- [Cut Through](https://modrinth.com/mod/cut-through): easy → partial
- [InvMove](https://modrinth.com/mod/invmove): hard → partial
- [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated): hard → partial
- [CICADA](https://modrinth.com/mod/cicada): easy → partial
- [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters): easy → partial
- [JamLib](https://modrinth.com/mod/jamlib): hard → easy
- [ukulib](https://modrinth.com/mod/ukulib): hard → partial
- [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft): hard → partial
- [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils): hard → easy
- [First-person Model](https://modrinth.com/mod/first-person-model): hard → partial
- [Easy Magic](https://modrinth.com/mod/easy-magic): hard → partial
- [Artifacts](https://modrinth.com/mod/artifacts): hard → partial
- [Dynamic Trees](https://modrinth.com/mod/dynamictrees): hard → partial
- [BetterNether](https://modrinth.com/mod/betternether): hard → partial
- [FallingTree](https://modrinth.com/mod/fallingtree): partial → easy
- [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded): hard → partial
- [BCLib](https://modrinth.com/mod/bclib): hard → partial
- [Connector Extras](https://modrinth.com/mod/connector-extras): easy → partial
- [Rebind Narrator](https://modrinth.com/mod/rebind-narrator): easy → partial
- [Carpet](https://modrinth.com/mod/carpet): hard → partial
- [Diagonal Fences](https://modrinth.com/mod/diagonal-fences): easy → partial
- [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll): hard → partial
- [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls): hard → easy
- [Highlight](https://modrinth.com/mod/highlight): hard → partial
- [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina): hard → partial
- [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud): easy → partial
- [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated): partial → easy
- [Traveler's Titles](https://modrinth.com/mod/travelers-titles): easy → partial
- [Immersive Melodies](https://modrinth.com/mod/immersive-melodies): hard → easy
- [Smooth Swapping](https://modrinth.com/mod/smooth-swapping): hard → partial
- [Noxesium](https://modrinth.com/mod/noxesium): hard → partial
- [Illager Invasion](https://modrinth.com/mod/illager-invasion): hard → partial
- [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic): hard → partial
- [CobbleFurnies](https://modrinth.com/mod/cobblefurnies): easy → partial
- [Crawl](https://modrinth.com/mod/crawl): hard → partial
- [Immersive Armors](https://modrinth.com/mod/immersive-armors): partial → easy
- [Bartering Station](https://modrinth.com/mod/bartering-station): hard → partial
- [Cave Dust](https://modrinth.com/mod/cave-dust): easy → partial
- [AdventureZ](https://modrinth.com/mod/adventurez): hard → partial
- [Chat Patches](https://modrinth.com/mod/chatpatches): hard → partial
- [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement): partial → easy
- [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin): hard → partial
- [SmartBrainLib](https://modrinth.com/mod/smartbrainlib): hard → partial
- [Bridging Mod](https://modrinth.com/mod/bridging-mod): easy → partial
- [Nether Chested](https://modrinth.com/mod/nether-chested): hard → partial
- [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster): partial → easy
- [Client Sort](https://modrinth.com/mod/clientsort): hard → easy
- [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep): easy → partial
- [End Remastered](https://modrinth.com/mod/endrem): partial → easy
- [Spell Power Attributes](https://modrinth.com/mod/spell-power): hard → partial
- [Fadeless](https://modrinth.com/mod/fadeless): partial → easy
- [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher): hard → partial
- [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes): easy → partial
- [Visuality: Reforged](https://modrinth.com/mod/visuality-forge): partial → easy
- [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn): hard → partial
- [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod): hard → easy
- [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt): hard → partial
- [Immersive Paintings](https://modrinth.com/mod/immersive-paintings): easy → partial
- [Silk](https://modrinth.com/mod/silk): hard → partial
- [DragonLoot](https://modrinth.com/mod/dragonloot): partial → easy
- [Elytra Trims](https://modrinth.com/mod/elytra-trims): hard → partial
- [Chat Tools](https://modrinth.com/mod/chat-tools): hard → partial
- [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler): hard → partial
- [Mutant Monsters](https://modrinth.com/mod/mutant-monsters): hard → partial
- [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api): hard → partial
- [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight): easy → partial
- [Entity View Distance](https://modrinth.com/mod/entity-view-distance): hard → easy
- [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed): easy → partial
- [VoidZ](https://modrinth.com/mod/voidz): easy → partial
- [Prefab](https://modrinth.com/mod/prefab): partial → easy
- [Common Network](https://modrinth.com/mod/common-network): hard → easy
- [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone): easy → partial
- [Frostiful](https://modrinth.com/mod/frostiful): hard → partial
- [L2 Library](https://modrinth.com/mod/l2library): easy → partial
- [ToadLib](https://modrinth.com/mod/toadlib): hard → partial
- [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn): hard → easy
- [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes): easy → partial
- [Diagonal Walls](https://modrinth.com/mod/diagonal-walls): easy → partial
- [Diagonal Windows](https://modrinth.com/mod/diagonal-windows): easy → partial
- [BetterHurtCam](https://modrinth.com/mod/betterhurtcam): easy → partial
- [Plasmo Voice](https://modrinth.com/mod/plasmo-voice): hard → partial
- [Fast Item Frames](https://modrinth.com/mod/fast-item-frames): hard → partial
- [Better ModList](https://modrinth.com/mod/better-modlist): hard → partial
- [SeasonHud-Fabric](https://modrinth.com/mod/seasonhud-fabric): easy → partial
- [Create: Dragons Plus](https://modrinth.com/mod/create-dragons-plus): hard → partial
- [ItemPhysic Lite](https://modrinth.com/mod/itemphysic-lite): hard → partial
- [Emoji Type](https://modrinth.com/mod/emoji-type): partial → easy
- [Inventory Management](https://modrinth.com/mod/inventory-management): hard → partial
- [Tooltip Scroll](https://modrinth.com/mod/tooltip-scroll): easy → partial
- [Inventory Sorting](https://modrinth.com/mod/inventory-sorting): hard → partial
- [Optimized Block Entities [OBE]](https://modrinth.com/mod/obe): hard → partial
- [Boids](https://modrinth.com/mod/boids): easy → partial
- [Tier Tagger](https://modrinth.com/mod/tiertagger): hard → partial
- [HerdsPanic](https://modrinth.com/mod/herdspanic): hard → partial
- [PatPat [Mod & Plugin]](https://modrinth.com/mod/patpat): hard → partial
- [Fishing Real](https://modrinth.com/mod/fishing-real): partial → easy
- [Simple Discord RPC](https://modrinth.com/mod/simple-discord-rpc): easy → partial
- [Crosshair Indicator](https://modrinth.com/mod/crosshair-indicator): partial → easy
- [Leave My Bars Alone](https://modrinth.com/mod/leave-my-bars-alone): easy → partial
- [Lightman's Currency](https://modrinth.com/mod/lightmans-currency): hard → partial
- [Packed Packs](https://modrinth.com/mod/packed-packs): hard → partial
- [Just Hammers](https://modrinth.com/mod/just-hammers): hard → partial
- [Health Indicators](https://modrinth.com/mod/health-indicators): hard → partial
- [ItemPhysic](https://modrinth.com/mod/itemphysic): hard → partial
- [Creeper Firework](https://modrinth.com/mod/creeper-firework): partial → easy
- [Refined Storage](https://modrinth.com/mod/refined-storage): hard → partial
- [Litematica Printer](https://modrinth.com/mod/litematica-printer): hard → partial
- [Spyglass Improvements](https://modrinth.com/mod/spyglass-improvements): hard → partial
- [Rustic Delight](https://modrinth.com/mod/rustic-delight): hard → partial
- [Scholar](https://modrinth.com/mod/scholar): hard → partial
- [Stfu](https://modrinth.com/mod/shuttfup): hard → partial
- [IJM's Tweaks](https://modrinth.com/mod/ijm-tweaks): hard → partial
- [More Armor Trims](https://modrinth.com/mod/more-armor-trims): hard → partial
- [Friendly Fire](https://modrinth.com/mod/friendly-fire): easy → partial
- [Modular Golems](https://modrinth.com/mod/modular-golems): hard → partial
- [A Good Place](https://modrinth.com/mod/a-good-place): partial → easy
- [PneumonoCore](https://modrinth.com/mod/pneumono_core): hard → partial
- [Passable Foliage 🌳](https://modrinth.com/mod/passable-foliage): hard → partial
- [BactroMod](https://modrinth.com/mod/bactromod): hard → partial
- [Items Displayed [Fabric]](https://modrinth.com/mod/items-displayed): partial → easy
- [Tax Free Levels](https://modrinth.com/mod/tax-free-levels): partial → easy
- [Block Runner](https://modrinth.com/mod/block-runner): easy → partial
- [Mythic Upgrades](https://modrinth.com/mod/mythic-upgrades): hard → partial
- [Powah!](https://modrinth.com/mod/powah): hard → partial
- [Effect Timer Plus](https://modrinth.com/mod/effecttimerplus): hard → easy
- [ElevatorMod](https://modrinth.com/mod/elevatormod): hard → easy
- [Terrestria](https://modrinth.com/mod/terrestria): hard → partial
- [SeasonHud](https://modrinth.com/mod/seasonhud): easy → partial
- [Immersive Tips](https://modrinth.com/mod/immersive-tips): easy → partial
- [MCPitanLib](https://modrinth.com/mod/mcpitanlibarch): hard → partial
- [PolySprint (Toggle Sprint / Sneak)](https://modrinth.com/mod/polysprint): easy → partial
- [ClickThrough Plus](https://modrinth.com/mod/clickthrough-plus): easy → partial
- [Placebo](https://modrinth.com/mod/placebo): hard → partial
- [Pro Placer](https://modrinth.com/mod/pro-placer): hard → partial
- [Bookshelf Inspector](https://modrinth.com/mod/bookshelf-inspector): easy → partial
- [Data Anchor](https://modrinth.com/mod/data-anchor): hard → partial
- [Storage Delight](https://modrinth.com/mod/storage-delight): partial → easy
- [Construction Wand (Fabric)](https://modrinth.com/mod/construction-wand-fabric): hard → partial
- [Adorn](https://modrinth.com/mod/adorn): hard → partial
- [NBT Autocomplete](https://modrinth.com/mod/nbt-autocomplete): hard → partial
- [Poly+ (PolyPlus)](https://modrinth.com/mod/polyplus): hard → can't port (license)
- [Horse Expert](https://modrinth.com/mod/horse-expert): hard → partial
- [Untitled Duck Mod](https://modrinth.com/mod/untitled-duck-mod): hard → partial
- [Horseman](https://modrinth.com/mod/horseman): hard → partial
- [Arthropod Phobia Expansions + Horror Bosses / Arachnophobia](https://modrinth.com/mod/arphex): hard → can't port (license)
- [World Weaver](https://modrinth.com/mod/worldweaver): easy → partial
- [Fancy Toasts | Better Advancements](https://modrinth.com/mod/fancy-toasts): hard → partial
- [Deimos](https://modrinth.com/mod/deimos): partial → easy
- [Dehydration](https://modrinth.com/mod/dehydration): hard → partial
- [Dark Utilities](https://modrinth.com/mod/dark-utilities): hard → partial
- [Universal Enchants](https://modrinth.com/mod/universal-enchants): hard → partial
- [FootprintParticle](https://modrinth.com/mod/footprintparticle): partial → easy
- [MedievalWeapons](https://modrinth.com/mod/medievalweapons): hard → partial
- [Underlay](https://modrinth.com/mod/underlay): hard → partial
- [SkinsRestorer](https://modrinth.com/mod/skinsrestorer): hard → partial
- [Centered Crosshair](https://modrinth.com/mod/centered-crosshair): partial → easy
- [Axolotl Buckets](https://modrinth.com/mod/axolotl-buckets): partial → easy
- [ME Requester](https://modrinth.com/mod/merequester): easy → partial
- [Fish of Thieves](https://modrinth.com/mod/fish-of-thieves): hard → partial
- [Effortless Building](https://modrinth.com/mod/effortless-building): hard → partial
- [Smoke Suppression](https://modrinth.com/mod/smoke-suppression): easy → partial
- [Extended AE](https://modrinth.com/mod/extended-ae): hard → partial
- [FrozenLib](https://modrinth.com/mod/frozenlib): hard → partial
- [Auto HUD](https://modrinth.com/mod/autohud): hard → partial
- [PotionCounter](https://modrinth.com/mod/potioncounter): easy → partial
- [Liteminer](https://modrinth.com/mod/liteminer): hard → partial
- [Windy](https://modrinth.com/mod/windy): partial → easy
- [Soft Imprints](https://modrinth.com/mod/snow-imprints): hard → easy
- [Integrated API](https://modrinth.com/mod/integrated-api): hard → partial
- [EnvironmentZ](https://modrinth.com/mod/environmentz): hard → partial
- [Armor of the Ages](https://modrinth.com/mod/armor-of-the-ages): hard → easy
- [Nameplate](https://modrinth.com/mod/nameplate): easy → partial
- [Pig Pen Cipher](https://modrinth.com/mod/pig-pen-cipher): easy → partial
- [Scale Me](https://modrinth.com/mod/scaleme): hard → partial
- [Beyond storage addon](https://modrinth.com/mod/beyond_storage_addon): easy → partial
- [Chiseled Bookshelf Visualizer](https://modrinth.com/mod/chiseled-bookshelf-visualizer): easy → partial
- [Ears](https://modrinth.com/mod/ears): hard → partial
- [Jukebox Custom Disc Fix](https://modrinth.com/mod/jukebox-custom-disc-fix): hard → partial
- [Fullbright](https://modrinth.com/mod/fullbright): easy → partial
- [Chalk (Fabric)](https://modrinth.com/mod/chalk): hard → easy
- [PartyAddon](https://modrinth.com/mod/partyaddon): easy → partial
- [More Totems of Undying](https://modrinth.com/mod/more-totems-of-undying): partial → easy
- [NutritionZ](https://modrinth.com/mod/nutritionz): easy → partial
- [FleshZ](https://modrinth.com/mod/fleshz): easy → partial
- [Mystical Agriculture](https://modrinth.com/mod/mystical-agriculture): hard → partial
- [Revive](https://modrinth.com/mod/revive): hard → partial
- [Cinderscapes](https://modrinth.com/mod/cinderscapes): hard → partial
- [Reconnectible Chains](https://modrinth.com/mod/reconnectible-chains): hard → easy
- [ExtraSounds](https://modrinth.com/mod/extrasounds): hard → partial
- [Map Distance Fix](https://modrinth.com/mod/map-distance-fix): partial → easy
- [Birds | Boids Addon](https://modrinth.com/mod/birds-boids-addon): easy → partial
- [Cursors Extended](https://modrinth.com/mod/minecraft-cursor): hard → partial
- [Nyctophobia](https://modrinth.com/mod/nyctophobia): hard → partial
- [Achievements Optimizer](https://modrinth.com/mod/achievements-optimizer): hard → partial
- [Mythic Metals](https://modrinth.com/mod/mythicmetals): hard → partial
- [Effectual](https://modrinth.com/mod/effectual): easy → partial
- [TravelerZ](https://modrinth.com/mod/travelerz): easy → partial
- [WelcomeScreen](https://modrinth.com/mod/welcomescreen): hard → easy
- [Leaf Me Alone](https://modrinth.com/mod/leaf-me-alone): partial → easy
- [Silent Lib](https://modrinth.com/mod/silent-lib): hard → partial
- [Enchantment Glint Outline](https://modrinth.com/mod/enchantment-glint-outline): hard → partial
- [Silicon](https://modrinth.com/mod/silicons): easy → hard
- [SkyBlock Enhancements](https://modrinth.com/mod/skyblock-enhancements): hard → partial
- [Cryonic Config](https://modrinth.com/mod/cryonicconfig): partial → easy
- [ScamScreener for Hypixel SkyBlock](https://modrinth.com/mod/scamscreener): hard → partial
- [Reliable Recipe Viewer (RRV)](https://modrinth.com/mod/rrv): hard → partial
- [Feesh](https://modrinth.com/mod/feesh): hard → partial
- [Chat Impressive Animation](https://modrinth.com/mod/chat-impressive-animation): partial → easy
- [MapFrontiers](https://modrinth.com/mod/mapfrontiers): hard → partial
- [Trample No More](https://modrinth.com/mod/trample-no-more): easy → partial
- [Beyond Dimensions](https://modrinth.com/mod/beyonddimensions): hard → partial
- [Better Screens](https://modrinth.com/mod/better-screens): hard → partial
- [JourneyMap Integration](https://modrinth.com/mod/journeymap-integration): easy → partial
- [Industrial Foregoing](https://modrinth.com/mod/industrial-foregoing): hard → partial
- [AsteorBar](https://modrinth.com/mod/asteorbar): easy → partial
- [MarketGuard for Hypixel SkyBlock](https://modrinth.com/mod/marketguard): hard → partial
- [Glodium](https://modrinth.com/mod/glodium): hard → partial
- [Occultism](https://modrinth.com/mod/occultism): hard → partial
- [CraftedCore](https://modrinth.com/mod/crafted-core): partial → easy
- [Dawn of Time](https://modrinth.com/mod/dawn-of-time): hard → partial
- [Heart Crystals](https://modrinth.com/mod/heart-crystals): partial → easy
- [EntityJS](https://modrinth.com/mod/entityjs): hard → partial
- [View Model](https://modrinth.com/mod/no-ones-view-model): easy → partial
- [Better Night Vision](https://modrinth.com/mod/betternightvision): hard → easy
- [Eternal Nether](https://modrinth.com/mod/eternal-nether): hard → partial
- [Bounced](https://modrinth.com/mod/bounced): hard → partial
- [Armor Poser](https://modrinth.com/mod/armor-poser): partial → easy
- [Sooty Chimneys](https://modrinth.com/mod/sooty-chimneys): easy → partial
- [Configuration](https://modrinth.com/mod/configuration): partial → easy
- [MinecraftCapes](https://modrinth.com/mod/minecraftcapes): hard → partial
- [BoxLib](https://modrinth.com/mod/boxlib): hard → easy
- [Overlay Tweaks](https://modrinth.com/mod/overlaytweaks): hard → partial
- [Easy NPC: Core](https://modrinth.com/mod/easy-npc-core): hard → partial
- [BtrBz](https://modrinth.com/mod/btrbz): hard → partial
- [Replay Voice Chat](https://modrinth.com/mod/replay-voice-chat): easy → partial
- [Render Tweaks](https://modrinth.com/mod/rendertweaks): hard → partial
- [Mount Opacity](https://modrinth.com/mod/mountopacity): hard → partial
- [Confirm Disconnect](https://modrinth.com/mod/confirm-disconnect): partial → easy
- [Server Country Flags](https://modrinth.com/mod/server-country-flags): partial → easy
- [Enhanced SkyRecipes](https://modrinth.com/mod/enhanced-skyrecipes): hard → partial
- [Glowing Trims Mod](https://modrinth.com/mod/glowing-trims-mod): hard → easy
- [Paper Doll](https://modrinth.com/mod/paper-doll): easy → partial
- [Cyclops Core](https://modrinth.com/mod/cyclops-core): hard → partial
- [Easy NPC: Config UI](https://modrinth.com/mod/easy-npc-config-ui): hard → partial
- [EarthMobs](https://modrinth.com/mod/earthmobs): hard → partial
- [Freelook (Perspective Mod)](https://modrinth.com/mod/freelook-oneconfig): easy → partial
- [Countered's Smooth F5](https://modrinth.com/mod/countereds-smooth-f5): easy → partial
- [ItemPhysic Lite Config](https://modrinth.com/mod/itemphysicliteconfig): hard → partial
- [Carpet Org Addition](https://modrinth.com/mod/carpet-org-addition): hard → partial
- [Rustic Pancakes](https://modrinth.com/mod/rustic-pancakes): easy → partial
- [Scoreboard Overhaul](https://modrinth.com/mod/scoreboard-overhaul): hard → easy
- [Carbon Config](https://modrinth.com/mod/carbon-config): hard → partial
- [Cosy Critters & Creepy Crawlies](https://modrinth.com/mod/cosy-critters): hard → easy
- [The Immersive Music Mod](https://modrinth.com/mod/immersivemusicmod): partial → easy
- [Durability Viewer Updated](https://modrinth.com/mod/durability-viewer-updated): partial → easy
- [ImmersiveMC](https://modrinth.com/mod/immersivemc): hard → partial
- [SoundTweaks](https://modrinth.com/mod/soundtweaks): partial → can't port (license)
- [woodwalkers](https://modrinth.com/mod/woodwalkers): hard → partial
- [Oracle Index](https://modrinth.com/mod/oracle-index): hard → partial
- [AdvancedAE](https://modrinth.com/mod/advancedae): hard → partial
- [NoWheel](https://modrinth.com/mod/nowheel): easy → partial
- [Dropped Item Tweaks](https://modrinth.com/mod/droppeditemtweaks): hard → partial
- [No Death Animation](https://modrinth.com/mod/no-death-animation): easy → partial
- [EMF Compat: Core](https://modrinth.com/mod/emf-compat-core): easy → partial
- [Screencopy](https://modrinth.com/mod/screencopy): easy → partial
- [Real Camera](https://modrinth.com/mod/real-camera): hard → partial
- [Low Fire Reborn](https://modrinth.com/mod/low-fire-reborn): easy → partial
- [Better Hypixel Chat](https://modrinth.com/mod/better-hypixel-chat): hard → partial
- [REI Search Bar Calculations](https://modrinth.com/mod/rei-search-bar-calculations): easy → partial
- [Scoreboard Tweaks](https://modrinth.com/mod/scoreboardtweaks): hard → partial
- [The Splash Milk](https://modrinth.com/mod/the-splash-milk): partial → easy
- [Compacting](https://modrinth.com/mod/compacting): hard → partial
- [Fabric Tailor](https://modrinth.com/mod/fabrictailor): hard → partial
- [X to Xray](https://modrinth.com/mod/x-to-xray): hard → partial
- [Kaf's Valentine Special](https://modrinth.com/mod/kafs-valentine-special): hard → partial
- [Sign Copy](https://modrinth.com/mod/signcopy): partial → easy
- [Client Kits](https://modrinth.com/mod/client-kits): easy → partial
- [Default World Type](https://modrinth.com/mod/defaultworldtype): hard → partial
- [Chat Block](https://modrinth.com/mod/chatblock): easy → partial
- [Additional Enchanted Miner](https://modrinth.com/mod/additional-enchanted-miner): hard → partial
- [TouchController](https://modrinth.com/mod/touchcontroller): hard → partial
- [One Enough Item](https://modrinth.com/mod/one-enough-item): easy → partial
- [Black Bar Concealer](https://modrinth.com/mod/black-bar-concealer): partial → easy
- [Carpet AMS Addition](https://modrinth.com/mod/carpet-ams-addition): hard → partial
- [More Mouse Tweaks](https://modrinth.com/mod/moremousetweaks): hard → partial
- [Better Gamma (Fullbright / Gamma)](https://modrinth.com/mod/bettergamma): hard → partial
- [FlickerFix](https://modrinth.com/mod/flickerfix): partial → easy
- [Silent Gear](https://modrinth.com/mod/silent-gear): hard → partial
- [HitRange](https://modrinth.com/mod/hitrange): easy → partial
- [Additional Banners](https://modrinth.com/mod/additional-banners): easy → partial
- [Smart Particles](https://modrinth.com/mod/smart-particles): hard → easy
- [VTDownloader](https://modrinth.com/mod/vtdownloader): hard → partial
- [I See My Armored Hand](https://modrinth.com/mod/ismah): hard → partial
- [Not Enough Vulkan](https://modrinth.com/mod/not-enough-vulkan): hard → partial
- [Trinkets Updated](https://modrinth.com/mod/trinkets-updated): hard → partial
- [Immersive Overlays](https://modrinth.com/mod/immersive-overlays): easy → partial
- [No Double Sneak](https://modrinth.com/mod/no-double-sneak): partial → easy
- [钠-汉化模组（Sodium Chinese Localization Mod）](https://modrinth.com/mod/mc1.16.5-sodium-chinese-localization-pack): easy → partial
- [Head in the Clouds](https://modrinth.com/mod/head-in-the-clouds): partial → easy
- [Favorita (Slot Locking / Favorite Slots)](https://modrinth.com/mod/favorita): hard → partial
- [Guide-API VP](https://modrinth.com/mod/guide-api): partial → easy
- [Alex's Mobs Continued](https://modrinth.com/mod/alexs-mobs-continued): hard → partial
- [Weapons Expanded](https://modrinth.com/mod/weaponsexpanded): hard → partial
- [Traverse](https://modrinth.com/mod/traverse): hard → partial
- [Simple Resource Loader](https://modrinth.com/mod/simple-resource-loader): hard → partial
- [Even More Instruments!](https://modrinth.com/mod/evenmoreinstruments): hard → partial
- [Show Durability](https://modrinth.com/mod/show-durability): hard → easy
- [Collision Fix](https://modrinth.com/mod/collision-fix): easy → partial
- [Better Tab Info](https://modrinth.com/mod/bettertabinfo): hard → partial
- [CookeyMod](https://modrinth.com/mod/cookeymod): hard → partial
- [Stackable](https://modrinth.com/mod/stackable127): hard → easy
- [Voxy Extra](https://modrinth.com/mod/voxy-extra): easy → partial
- [WATERMeDIA: Platform Extension](https://modrinth.com/mod/watermedia-platform-extension): easy → partial
- [Jasione](https://modrinth.com/mod/jasione): easy → partial
- [Lanterns Belong on Walls](https://modrinth.com/mod/lanterns-bow): partial → easy
- [RFTools Base](https://modrinth.com/mod/rftools-base): easy → partial
- [Reliable Remover](https://modrinth.com/mod/reliable-remover): hard → partial
- [Horse Stats Vanilla](https://modrinth.com/mod/horsestatsvanilla): partial → easy
- [NoExpensive](https://modrinth.com/mod/noexpensive): easy → partial
- [Elytra Pitch](https://modrinth.com/mod/elytrapitch): easy → partial
- [Dark Mode Everywhere](https://modrinth.com/mod/dark-mode-everywhere): partial → easy
- [Armor Hider](https://modrinth.com/mod/zannaghs-armor-hider): hard → partial
- [Toggle Sprint Display](https://modrinth.com/mod/toggle-sprint-display): partial → easy
- [Third Person Maps](https://modrinth.com/mod/third-person-maps): partial → easy
- [Optimal Aim](https://modrinth.com/mod/optimal-aim): partial → easy
- [Auto Reconnect Reforged](https://modrinth.com/mod/autoreconnectrf): hard → partial
- [Map In Slot](https://modrinth.com/mod/map-in-slot): hard → partial
- [Chunksmith](https://modrinth.com/mod/chunksmith): hard → partial
- [WorldWeaver: New Dawn](https://modrinth.com/mod/worldweaver-neoforge): easy → hard
- [Arda Paths](https://modrinth.com/mod/arda-paths): hard → partial
- [Lava Fishing](https://modrinth.com/mod/lavafishing): hard → partial
- [Projectile Trajectory Preview [PTP]](https://modrinth.com/mod/ptp): easy → partial
- [BCLib: New Dawn](https://modrinth.com/mod/bclib-neoforge): hard → partial
- [Enchantments-Plus](https://modrinth.com/mod/enchantments-plus): hard → partial
- [Secret Routes Mod](https://modrinth.com/mod/secret-routes-mod): hard → partial
- [Underground Villages](https://modrinth.com/mod/underground-villages): hard → partial
- [Underground Village, Stoneholm](https://modrinth.com/mod/underground-village-stoneholm): hard → partial
- [Xaero's Maps x Waystones](https://modrinth.com/mod/xaeros-maps-x-waystones): easy → partial
- [Create Optical](https://modrinth.com/mod/create-optical): hard → partial
- [Better Search](https://modrinth.com/mod/bettersearch): hard → partial
- [Factory Blocks](https://modrinth.com/mod/factory-blocks): easy → partial
- [Player Health Indicators Invisible Support](https://modrinth.com/mod/player-health-indicators-invisible-support): hard → easy
- [RFTools Utility](https://modrinth.com/mod/rftools-utility): hard → partial
- [AE2 Import Export Card](https://modrinth.com/mod/ae2-import-export-card): easy → partial
- [Better Snow Coverage](https://modrinth.com/mod/better-snow-coverage): easy → partial
- [Boss Checklist](https://modrinth.com/mod/boss-checklist): hard → easy
- [Homeostatic](https://modrinth.com/mod/homeostatic): hard → partial
- [Ender Zoology](https://modrinth.com/mod/ender-zoology): hard → partial
- [EXP Counter](https://modrinth.com/mod/exp-counter): easy → partial
- [ScreenshotToClipboard](https://modrinth.com/mod/screenshottoclipboard): partial → easy
- [Sound Culling](https://modrinth.com/mod/sound-culling): partial → easy
- [Lightweight Inventory Sorting](https://modrinth.com/mod/lightweight-inventory-sorting): hard → easy
- [Yori3o's Grappling Hooks](https://modrinth.com/mod/yori3os-grappling-hooks): easy → partial
- [Easy Mob Farm](https://modrinth.com/mod/easy-mob-farm): hard → partial
- [Oof Mod (Kill Sounds)](https://modrinth.com/mod/oofmod): easy → partial
- [Now Playing](https://modrinth.com/mod/now-playing): hard → partial
- [LootBeams (Fabric)](https://modrinth.com/mod/lootbeams-manorrahamim): hard → partial
- [Modular Routers](https://modrinth.com/mod/modular-routers): hard → partial
- [YAML Config](https://modrinth.com/mod/yaml-config): easy → partial
- [Portable Hole](https://modrinth.com/mod/portable-hole): hard → partial
- [Create: Synthetic Pressure](https://modrinth.com/mod/create-synthetic-pressure): easy → partial
- [Chest Search Bar](https://modrinth.com/mod/chest-search-bar): hard → easy
- [McMouser](https://modrinth.com/mod/mcmouser): partial → easy
- [Desired Servers](https://modrinth.com/mod/desired-servers): partial → easy
- [One Key Miner](https://modrinth.com/mod/onekeyminer): hard → partial
- [Librarian Trade Finder](https://modrinth.com/mod/librarian-trade-finder): partial → easy
- [Custom Portals](https://modrinth.com/mod/custom-portals): hard → partial
- [Universal Grid](https://modrinth.com/mod/universal-grid): easy → partial
- [Infinity Cave](https://modrinth.com/mod/infinity-cave): hard → partial
- [Sky GUIs](https://modrinth.com/mod/sky-guis): easy → partial
- [Cinematic Zoom (Fabric)](https://modrinth.com/mod/cinematic-zoom-fabric): hard → easy
- [Stacked Blocks: Farmer's Delight](https://modrinth.com/mod/stacked-blocks-farmers-delight): easy → partial
- [PackagedAuto](https://modrinth.com/mod/packagedauto): hard → partial
- [NetMusic: LoginNeed](https://modrinth.com/mod/netmusic-loginneed): easy → partial
- [VM Translation Utility](https://modrinth.com/mod/vmtu): hard → easy
- [AlinLib](https://modrinth.com/mod/alinlib): hard → partial
- [SpeedRunIGT](https://modrinth.com/mod/speedrunigt): hard → partial
- [Actually Harvest](https://modrinth.com/mod/actually-harvest): hard → partial
- [Extended Crafting](https://modrinth.com/mod/extended-crafting): easy → partial
- [Yet Another World Protector](https://modrinth.com/mod/yawp): hard → partial
- [Tropicraft](https://modrinth.com/mod/tropicraft): hard → partial
- [Vestiges of the Present](https://modrinth.com/mod/vestiges-of-the-present): hard → partial
- [Armor Model API](https://modrinth.com/mod/armor-model-api): hard → partial
- [ModListMemory](https://modrinth.com/mod/modlistmemory): hard → easy
- [Clearviews](https://modrinth.com/mod/clearviews): hard → partial
- [VanitySlots](https://modrinth.com/mod/vanity): easy → partial
- [Here 'n' There](https://modrinth.com/mod/herenthere): hard → easy
- [Obsidian Equipment](https://modrinth.com/mod/obsidian-equipment): partial → easy
- [Arc Lib](https://modrinth.com/mod/arc): hard → partial
- [HitColor](https://modrinth.com/mod/hitcolor): partial → easy
- [Sort It Out!](https://modrinth.com/mod/sort-it-out): easy → partial
- [Mystical Customization](https://modrinth.com/mod/mystical-customization): easy → partial
- [Better Advanced Tooltips](https://modrinth.com/mod/better-advanced-tooltips): partial → easy
- [Animated Mojang Logo](https://modrinth.com/mod/animated-mojang-logo): easy → partial
- [Cook your food](https://modrinth.com/mod/cook-your-food): partial → easy
- [Wilder Flowers](https://modrinth.com/mod/wilder-flowers): hard → partial
- [Screenshot Message Enhancer](https://modrinth.com/mod/screenshotmessageenhancer): easy → partial
- [Contagion - A Zombie Infection / Infectious Mod](https://modrinth.com/mod/contagion): hard → partial
- [Better Client](https://modrinth.com/mod/better-client-enc): hard → partial
- [Hybrid API [HAPI]](https://modrinth.com/mod/hybrid-api): hard → partial
- [Dynamic Fullbright](https://modrinth.com/mod/dynamic-fullbright): easy → partial
- [Carry On Extend](https://modrinth.com/mod/carry-on-extend): easy → partial
- [Blocky Bubbles](https://modrinth.com/mod/blocky-bubbles): hard → partial
- [Critical Strike](https://modrinth.com/mod/critical-strike): hard → partial
- [Plonk](https://modrinth.com/mod/plonk): hard → partial
- [Balkon's WeaponMod: Legacy](https://modrinth.com/mod/balkons-weaponmod-legacy): hard → partial
- [Stormie's Spiders](https://modrinth.com/mod/stormies-spiders): hard → partial
- [Big Sign Writer](https://modrinth.com/mod/bigsignwriter): hard → partial
- [OPAC-UI](https://modrinth.com/mod/opac-ui): easy → partial
- [AEInfinityBooster](https://modrinth.com/mod/aeinfinitybooster): easy → partial
- [Slabbed](https://modrinth.com/mod/slabbed): hard → partial
- [Theurgy](https://modrinth.com/mod/theurgy): hard → partial
- [Quickjoin](https://modrinth.com/mod/quickjoin): easy → partial
- [Display Delight Fabric](https://modrinth.com/mod/display-delight-fabric): hard → partial
- [SkyCofl - Hypixel Skyblock AH&bazaar](https://modrinth.com/mod/skycofl): hard → partial
- [Blockus](https://modrinth.com/mod/blockus): hard → partial
- [Resource Library](https://modrinth.com/mod/resource-library): partial → easy
- [Mishang Urban Construction](https://modrinth.com/mod/mishang-urban-construction): hard → partial
- [Ipla (item placer 2)](https://modrinth.com/mod/ipla): hard → partial
- [Traveler's Compass](https://modrinth.com/mod/travelers-compass): partial → easy
- [OtterLib](https://modrinth.com/mod/otterlib): hard → easy
- [SlashBlade: Refabricated](https://modrinth.com/mod/slashblade-refabricated): hard → partial
- [toNekoMod](https://modrinth.com/mod/tonekomod): hard → partial
- [HyInfo](https://modrinth.com/mod/hyinfo): hard → partial
- [Sword Blocking Mechanics](https://modrinth.com/mod/sword-blocking-mechanics): hard → partial
- [JourneyMap Teams](https://modrinth.com/mod/journeymap-teams): easy → partial
- [Damage Engine](https://modrinth.com/mod/damage-engine): hard → partial
- [Hide Item Frame](https://modrinth.com/mod/hide-item-frame): easy → partial
- [BandwidthOptimizer](https://modrinth.com/mod/bandwidthoptimizer): hard → partial
- [Shrink](https://modrinth.com/mod/shrink): easy → partial
- [Villager API](https://modrinth.com/mod/villagerapi): hard → partial
- [Widgets](https://modrinth.com/mod/widgets): partial → easy
- [Glore](https://modrinth.com/mod/glore): partial → easy
- [Refined Storage - JEI Integration](https://modrinth.com/mod/refined-storage-jei-integration): easy → partial
- [Better Library](https://modrinth.com/mod/better-library): hard → easy
- [Bedrock Miner](https://modrinth.com/mod/next-fabric-bedrock-miner): hard → easy
- [Point Blank: Recipe](https://modrinth.com/mod/point-blank-recipe): hard → partial
- [BucketLib](https://modrinth.com/mod/bucketlib): hard → partial
- [Resource Gamma Util / Fullbright](https://modrinth.com/mod/resource-gamma-utils): easy → partial
- [squaremap](https://modrinth.com/mod/squaremap): hard → partial
- [Puddles & Floods](https://modrinth.com/mod/puddles-floods): hard → partial
- [Perspective Nametag](https://modrinth.com/mod/perspectivenametag): hard → easy
- [Toggle Toggle Sprint](https://modrinth.com/mod/toggle-toggle-sprint): hard → easy
- [Tab Tweaks](https://modrinth.com/mod/tabtweaks): hard → easy
- [HitBox+](https://modrinth.com/mod/hitboxplus): partial → easy
- [Simple Update Checker](https://modrinth.com/mod/simple-update-checker): hard → partial
- [Health Bars](https://modrinth.com/mod/new-health-bars): hard → partial
- [Headpat a Friend!](https://modrinth.com/mod/headpat): hard → partial
- [Face of Horror](https://modrinth.com/mod/face-of-horror): hard → partial
- [Compact Chat](https://modrinth.com/mod/compact-chat): hard → easy
- [Resource Config API](https://modrinth.com/mod/resource-config-api): partial → easy
- [Enchantment Lore](https://modrinth.com/mod/enchantment-lore): partial → easy
- [Void Fog](https://modrinth.com/mod/void-fog): hard → partial
- [Take a Seat!](https://modrinth.com/mod/tas): easy → partial
- [Modern Networking](https://modrinth.com/mod/modernnetworking): hard → partial
- [Modern Dynamics](https://modrinth.com/mod/modern-dynamics): hard → partial
- [Better Boat Movement](https://modrinth.com/mod/better-boat-movement): hard → partial
- [Vanilla Keybind Manager](https://modrinth.com/mod/vkm): easy → partial
- [Immersive Storms](https://modrinth.com/mod/immersive-storms): hard → partial
- [Coal Explosion](https://modrinth.com/mod/coal-explosion): partial → easy
- [Hardcover](https://modrinth.com/mod/hardcover): hard → partial
- [Sophisticated Sorter](https://modrinth.com/mod/sophisticated-sorter): easy → partial
- [Track API](https://modrinth.com/mod/track-api): partial → easy
- [Eclipse's Tweakeroo Additions](https://modrinth.com/mod/eclipses-tweakeroo-additions): hard → partial
- [PVP Essentials](https://modrinth.com/mod/drypted-pvp-essentials): easy → partial
- [Hey Wiki](https://modrinth.com/mod/hey-wiki): hard → partial
- [Easy Install](https://modrinth.com/mod/easy-install): hard → partial
- [Put A Plug In it! (PAPI)](https://modrinth.com/mod/put-a-plug-in-it): hard → partial
- [Immersive Damage Indicators](https://modrinth.com/mod/immersive-damage-indicators): easy → partial
- [Custom Cursor](https://modrinth.com/mod/custom-cursor): hard → easy
- [Bronze](https://modrinth.com/mod/bronze): hard → partial
- [Energized Power](https://modrinth.com/mod/energized-power): hard → partial
- [Potion Stacking](https://modrinth.com/mod/potion-stacking): partial → easy
- [Countered's Smooth Steps](https://modrinth.com/mod/countereds-smooth-steps): easy → partial
- [RFTools Power](https://modrinth.com/mod/rftools-power): easy → partial
- [Elemental enchantments](https://modrinth.com/mod/elemental-enchantments): hard → partial
- [Many More Ores and Crafts](https://modrinth.com/mod/many-more-ores-and-crafts): partial → easy
- [Cable Facades](https://modrinth.com/mod/cable-facades): hard → partial
- [Construction Wand - KOTS](https://modrinth.com/mod/construction-wand-kots): easy → partial
- [InventoryTweak](https://modrinth.com/mod/inventorytweak): easy → partial
- [Tech Reborn](https://modrinth.com/mod/techreborn): hard → partial
- [MrCrayfish's Furniture Mod Tools: Refurbished](https://modrinth.com/mod/mrcrayfishs-furniture-mod-tools-refurbished): easy → partial
- [Phase's Discord Rich Presence](https://modrinth.com/mod/phases-discord-rich-presence): easy → partial
- [FastChest Revived](https://modrinth.com/mod/fastchest-revived): hard → partial
- [Volume Fix](https://modrinth.com/mod/volume-fix): partial → easy
- [Inventive Inventory](https://modrinth.com/mod/inventive-inventory): partial → easy
- [Reality City Construction](https://modrinth.com/mod/reality-city-construction): partial → easy
- [Decorative Blocks Reborn](https://modrinth.com/mod/decorative-blocks-reborn): partial → easy
- [Dive in](https://modrinth.com/mod/dive-in): easy → partial
- [Client Maps](https://modrinth.com/mod/client-maps): hard → partial
- [Take It Out — Minecraft Mod (Shulker Picking + Easy Place)](https://modrinth.com/mod/takeitout): easy → partial
- [Neo Origins](https://modrinth.com/mod/neo-origins): hard → partial
- [MyLuckyBlock](https://modrinth.com/mod/myluckyblock): partial → easy
- [Water Resistance Potion](https://modrinth.com/mod/water-resistance-potion): hard → partial
- [ReArm: Combat Overhaul](https://modrinth.com/mod/rearm): hard → partial
- [EssentialClient](https://modrinth.com/mod/essentialclient): hard → partial
- [BetterHandBobbing](https://modrinth.com/mod/better-hand-bobbing): partial → easy
- [lazyyyyy](https://modrinth.com/mod/lazyyyyy): easy → partial
- [PackagedExCrafting](https://modrinth.com/mod/packagedexcrafting): easy → partial
- [SeedMapper](https://modrinth.com/mod/seedmapper): hard → partial
- [MT Random Block Placement](https://modrinth.com/mod/random-block-placement): easy → partial
- [RarityCore](https://modrinth.com/mod/raritycore): partial → easy
- [EvilCraft](https://modrinth.com/mod/evilcraft): hard → partial
- [Custom End Crystals](https://modrinth.com/mod/custom-end-crystals): hard → partial
- [Bibliocraft Legacy](https://modrinth.com/mod/bibliocraft-legacy): hard → partial
- [Trinkets Continued](https://modrinth.com/mod/trinkets-continued): hard → partial
- [Stack Size Tweaks](https://modrinth.com/mod/stacksizetweaks): hard → partial
- [Integrated Dynamics](https://modrinth.com/mod/integrated-dynamics): hard → partial
- [Totem Pop Chams](https://modrinth.com/mod/totem-pop-chams): hard → partial
- [Tiny Mob Farm Remastered](https://modrinth.com/mod/tiny-mob-farm-remastered): easy → partial
- [Mica](https://modrinth.com/mod/mica): hard → partial
- [More Composter Variants](https://modrinth.com/mod/more-composter-variants): partial → easy
- [FireHud](https://modrinth.com/mod/firehud): hard → partial
- [MaceBot](https://modrinth.com/mod/macebot): hard → partial
- [Vignette Tweaks (Damage Tint + More)](https://modrinth.com/mod/vignettetweaks): hard → partial
- [Smelting Touch](https://modrinth.com/mod/smeltingtouch): partial → easy
- [Block'oMorph](https://modrinth.com/mod/block-o-morph): hard → partial
- [Masa Gadget Dev](https://modrinth.com/mod/masa-gadget-dev): hard → partial
- [Keystroke GUI Exit](https://modrinth.com/mod/keystroke-gui-exit): partial → easy
- [RideHud](https://modrinth.com/mod/ridehud): easy → partial
- [Rabbit Pathfinding Fixed](https://modrinth.com/mod/rabbit-pathfinding-fix): hard → partial
- [Cooked Carrots](https://modrinth.com/mod/cooked-carrots): easy → partial
- [Open Soundboard](https://modrinth.com/mod/opensoundboard): hard → partial
- [FTB Ultimine Rewind](https://modrinth.com/mod/ultimine-rewind): easy → partial
- [Global XP](https://modrinth.com/mod/global-xp): easy → partial
- [Better Frost Walker](https://modrinth.com/mod/better-frost-walker): easy → partial
- [Exline's Copper Equipment](https://modrinth.com/mod/exlines-copper-equipment): partial → easy
- [Terracart Reloaded](https://modrinth.com/mod/terracart-reloaded): partial → easy
- [VeinMine](https://modrinth.com/mod/veinmine): hard → easy
- [PackDisabler for Hypixel Skyblock](https://modrinth.com/mod/packdisabler-for-hypixel-skyblock): hard → easy
- [Jobs+ Tools](https://modrinth.com/mod/jobsplustools): hard → partial
- [Occultism KubeJS](https://modrinth.com/mod/occultism-kubejs): easy → partial
- [Accelerated Recoiling](https://modrinth.com/mod/accelerated-recoiling): hard → partial
- [Spartan Weaponry Unofficial](https://modrinth.com/mod/spartan-weaponry-unofficial): hard → partial
- [Slot Cycler](https://modrinth.com/mod/slot-cycler): easy → partial
- [VR Throwing Extensions](https://modrinth.com/mod/vr-throwing-extensions): hard → partial
- [Ziplines: Rezipped!](https://modrinth.com/mod/ziplines-rezipped): hard → partial
- [NoSignGUI](https://modrinth.com/mod/disablesigngui): partial → easy
- [Custom Capes](https://modrinth.com/mod/custom-capes): partial → hard
- [CAD Editor](https://modrinth.com/mod/cad-editor): hard → partial
- [OmniCrossbow](https://modrinth.com/mod/omnicrossbow): hard → partial
- [SmoothTextureFix](https://modrinth.com/mod/smoothtexturefix): hard → easy
- [Legacy Skyblock](https://modrinth.com/mod/legacyskyblock): easy → partial
- [Interdimensional Wireless Transmitter](https://modrinth.com/mod/interdimensional-wireless-transmitter): easy → partial
- [Simple Soundboard](https://modrinth.com/mod/simplesoundboard): easy → partial
- [Common Capabilities](https://modrinth.com/mod/common-capabilities): hard → partial
- [True Adaptive Music](https://modrinth.com/mod/true-adaptive-music): hard → partial
- [MiddleKeyPing](https://modrinth.com/mod/middle-key-ping): hard → partial
- [RemoveHUD](https://modrinth.com/mod/removehud): hard → easy
- [ME Placement Tool](https://modrinth.com/mod/me-placement-tool): hard → partial
- [CyanSetHome](https://modrinth.com/mod/cyansethome): easy → partial
- [Options Profiles](https://modrinth.com/mod/options-profiles): easy → partial
- [Carpet Extra Extras](https://modrinth.com/mod/carpet-extra-extras): hard → partial
- [Pickle Tweaks](https://modrinth.com/mod/pickle-tweaks): easy → partial
- [Viewmodel Changer](https://modrinth.com/mod/viewmodel): partial → easy
- [Ancient Structures](https://modrinth.com/mod/ancient-structures): easy → partial
- [Sodium/Embeddium Device Check 钠/铷-设备检测](https://modrinth.com/mod/sodium-device-check): easy → partial
- [RFTools Storage](https://modrinth.com/mod/rftools-storage): easy → partial
- [NoTextureRotations](https://modrinth.com/mod/notexturerotations): easy → partial
- [ClientID](https://modrinth.com/mod/client-id): easy → partial
- [No Input Lag Tick Rate](https://modrinth.com/mod/no-input-lag-tick-rate): partial → easy
- [Convenient Effects](https://modrinth.com/mod/convenient-effects): hard → partial
- [RpgZ](https://modrinth.com/mod/rpgz): partial → easy
- [StarHUD](https://modrinth.com/mod/starhud): hard → easy
- [MatLib](https://modrinth.com/mod/matlib): hard → partial
- [EnchantWithMob](https://modrinth.com/mod/enchantwithmob): hard → partial
- [More Concrete](https://modrinth.com/mod/more-concrete): partial → easy
- [Nanite Library](https://modrinth.com/mod/nanite-library): easy → partial
- [Cell⁴](https://modrinth.com/mod/cell4): hard → partial
- [AE2 Lightning Tech](https://modrinth.com/mod/ae2-lightning-tech): hard → partial
- [Slot Customization API](https://modrinth.com/mod/slot-customization-api): hard → partial
- [Text Tunnels](https://modrinth.com/mod/text-tunnels): partial → easy
- [Cool Elytra Roll](https://modrinth.com/mod/cool-elytra-roll): easy → partial
- [JEI / REI / EMI WorldGen](https://modrinth.com/mod/jei-worldgen): hard → partial
- [Polymorph+](https://modrinth.com/mod/polymorph_plus): hard → partial
- [Concerto](https://modrinth.com/mod/concerto): hard → easy
- [CraftGR](https://modrinth.com/mod/craftgr): hard → partial
- [Kiss a Friend!](https://modrinth.com/mod/kiss-a-friend): easy → partial
- [Pretty Pipes](https://modrinth.com/mod/pretty-pipes): hard → partial
- [Wet sand](https://modrinth.com/mod/wet-sand): partial → easy
- [ScreenFX](https://modrinth.com/mod/screenfx): hard → partial
- [DawnGuiReader](https://modrinth.com/mod/dawnguireader): partial → easy
- [UsefulFood Reborn](https://modrinth.com/mod/usefulfood-reborn): partial → easy
- [Too Many Shortcuts](https://modrinth.com/mod/too-many-shortcuts): easy → partial
- [Glow Sticks](https://modrinth.com/mod/glow-sticks): hard → easy
- [Raw Input Buffer](https://modrinth.com/mod/raw-input-buffer): easy → partial
- [Abyssal Decor](https://modrinth.com/mod/abyssal-decor): partial → easy
- [Primal Magick](https://modrinth.com/mod/primal-magick): hard → partial
- [Voxy Server](https://modrinth.com/mod/voxyserver): hard → partial
- [Netherite Compass](https://modrinth.com/mod/netherite-compass): partial → easy
- [Enchantment Reveal](https://modrinth.com/mod/enchantment-reveal): partial → easy
- [Tag Tooltips](https://modrinth.com/mod/tag-tooltips): partial → easy
- [Attract to Sound ([NEO]Forge/Fabric): Sound & Stealth.](https://modrinth.com/mod/attract-to-sound): hard → partial
- [Markdown Manual](https://modrinth.com/mod/markdownmanual): easy → partial
- [Movement In GUI](https://modrinth.com/mod/movement-in-gui): hard → partial
- [KnockbackSync](https://modrinth.com/mod/knockbacksync): hard → partial
- [Firorize](https://modrinth.com/mod/firorize): hard → partial
- [Shulker / Ender Chest tooltip](https://modrinth.com/mod/shulker-echest-tooltip): partial → easy
- [Overgeared](https://modrinth.com/mod/overgeared): hard → easy
- [Simple World Downloader](https://modrinth.com/mod/simple-world-downloader): partial → hard
- [Mace Hitboxes](https://modrinth.com/mod/mace-hitboxes): partial → easy
- [EasyPlaceFix](https://modrinth.com/mod/easyplacefix-fork): hard → partial
- [Refined Storage - Quartz Arsenal](https://modrinth.com/mod/refined-storage-quartz-arsenal): easy → partial
- [Timeless](https://modrinth.com/mod/timeless): hard → partial
- [Saturation Plus](https://modrinth.com/mod/saturation-plus): partial → easy
- [ChunkDebug](https://modrinth.com/mod/chunk-debug): hard → partial
- [Axolotl Bucket Fix](https://modrinth.com/mod/axolotl-bucket-fix): hard → partial
- [Subtitle Mod](https://modrinth.com/mod/subtitlemod): easy → partial
- [More Sniffer Flowers](https://modrinth.com/mod/more-sniffer-flowers): hard → partial
- [More Tools (Polymer)](https://modrinth.com/mod/more-tools): hard → partial
- [RTS building: Build From Above](https://modrinth.com/mod/rts-building-build-from-above): hard → easy
- [Integrated Tunnels](https://modrinth.com/mod/integrated-tunnels): hard → partial
- [HitColor X](https://modrinth.com/mod/hitcolorx): partial → easy
- [Solar Apocalypse](https://modrinth.com/mod/solar-apocalypse): hard → partial
- [Tier Tagger](https://modrinth.com/mod/tiertests): hard → easy
- [Colossal Chests](https://modrinth.com/mod/colossal-chests): hard → partial
- [macu lib](https://modrinth.com/mod/macu-lib): partial → hard
- [Structure Compass](https://modrinth.com/mod/structure-compass): partial → easy
- [Asphodel API](https://modrinth.com/mod/asphodel-api): hard → partial
- [VR Swing Sprint](https://modrinth.com/mod/vr-swing-sprint): easy → partial
- [Splash Changer](https://modrinth.com/mod/splash-changer): easy → partial
- [Integrated Terminals](https://modrinth.com/mod/integrated-terminals): hard → partial
- [Anisum](https://modrinth.com/mod/anisum): hard → partial
- [Spice of Life: Fabric Flavor](https://modrinth.com/mod/sol2f): easy → partial
- [Applied Cooking](https://modrinth.com/mod/applied-cooking): easy → partial
- [Villagers Drop Emeralds on Death](https://modrinth.com/mod/villagers-drop-emeralds-on-death): easy → hard
- [Immersive Gateways](https://modrinth.com/mod/immersive-gateways): partial → easy
- [Input Optimizer](https://modrinth.com/mod/inputoptimizer): partial → easy
- [Crate Delight: Croptopia](https://modrinth.com/mod/crate-delight-croptopia): easy → partial
- [Cave Fog Stabilizer](https://modrinth.com/mod/cave-fog-stabilizer): hard → partial
- [Skniro's Nether and End Ores](https://modrinth.com/mod/skniros-nether-end-ores): partial → easy
- [Sodium/Embeddium Leaf Culling](https://modrinth.com/mod/se-leafculling): easy → partial
- [Config API](https://modrinth.com/mod/config-api): hard → partial
- [Replication](https://modrinth.com/mod/replication): hard → partial
- [Just Coordinates](https://modrinth.com/mod/just-coordinates): easy → partial
- [[VSE]Visual Set Edit](https://modrinth.com/mod/visual-set-edit): hard → partial
- [TIS-3D](https://modrinth.com/mod/tis3d): hard → partial
- [Tweaks Delight](https://modrinth.com/mod/tweaks-delight): easy → partial
- [Scavenger](https://modrinth.com/mod/scavenger-mod): hard → partial
- [TeamTasks: TodoList](https://modrinth.com/mod/todolist): partial → easy
- [Snapper](https://modrinth.com/mod/snapper): partial → hard
- [Armor HUD Percentages](https://modrinth.com/mod/armor-hud-percentages): easy → partial
- [Not Enough Wands](https://modrinth.com/mod/not-enough-wands): hard → partial
- [Optimized Cushions](https://modrinth.com/mod/optimized-cushions): hard → partial
- [Stamina](https://modrinth.com/mod/staminaz): hard → partial
- [Statues](https://modrinth.com/mod/statues): hard → partial
- [Click Signs](https://modrinth.com/mod/clicksigns): hard → partial
- [Enchantment Custom Table](https://modrinth.com/mod/enchantment-custom-table): partial → easy
- [Aviator Dreams Reloaded](https://modrinth.com/mod/aviator-dreams-reloaded): easy → partial
- [Sensible Stackables](https://modrinth.com/mod/sensible-stackables): hard → partial
- [More Feeding Trough Variants](https://modrinth.com/mod/more-feeding-trough-variants): easy → partial
- [Bacterium](https://modrinth.com/mod/bacteriums): partial → easy
- [Universal Enchantment Info (JEI/REI/EMI/RRV)](https://modrinth.com/mod/uei): easy → partial
- [Shearable Vines](https://modrinth.com/mod/shearable-vines): partial → easy
- [Deer Mod](https://modrinth.com/mod/deermod): partial → easy
- [Glowing Eyeblossom](https://modrinth.com/mod/glowing-eyeblossom): easy → partial
- [Hardcore Torches](https://modrinth.com/mod/hardcore-torches): hard → partial
- [Reliable Gliders](https://modrinth.com/mod/reliable-gliders): hard → partial
- [Utilize](https://modrinth.com/mod/utilize): easy → partial
- [KeybindHider](https://modrinth.com/mod/keybindhider): easy → partial
- [ Bedrock Plus](https://modrinth.com/mod/bedrock-plus): easy → partial
- [HyLobby](https://modrinth.com/mod/hylobby): easy → partial
- [Combat Hitboxes+](https://modrinth.com/mod/combat-hitboxes-plus): partial → easy
- [Refined Wireless Upgrades](https://modrinth.com/mod/refined-wireless-upgrades): easy → partial
- [Distant thunders](https://modrinth.com/mod/distant-thunders): easy → partial
- [One World Folder](https://modrinth.com/mod/one-world-folder): hard → partial
- [Blocks You Need](https://modrinth.com/mod/blocks-you-need): partial → easy
- [Bundle Upgrade](https://modrinth.com/mod/bundle-upgrade): easy → partial
- [Armor Quick Swap](https://modrinth.com/mod/armor-quick-swap): easy → partial
- [HyBedWars](https://modrinth.com/mod/hybedwars): hard → partial
- [Alive Well](https://modrinth.com/mod/alive-well): hard → partial
- [ReAnimated](https://modrinth.com/mod/re-animated): hard → partial
- [Flower Patch](https://modrinth.com/mod/flower-patch): hard → easy
- [Ohmega](https://modrinth.com/mod/ohmega): can't port (license) → partial
- [SkinMC: Minecraft Capes](https://modrinth.com/mod/skinmc): hard → partial
- [Carry Me](https://modrinth.com/mod/carry-me): easy → partial
- [Mine Menu](https://modrinth.com/mod/mine-menu): hard → partial
- [Kaleidoscope Nether Refabricated](https://modrinth.com/mod/kaleidoscope-nether-refabricated): hard → partial
- [AE2 WCWT](https://modrinth.com/mod/ae2-wcwt): hard → partial
- [PVP Tweaks](https://modrinth.com/mod/pvptweak): hard → partial
- [Spear Effects](https://modrinth.com/mod/spear-effects): hard → partial
- [Easy Homes](https://modrinth.com/mod/easy-homes): easy → partial
- [Show Keybinds](https://modrinth.com/mod/showkeybinds): hard → easy
- [Simple-Warp-Tpa-Home-Back](https://modrinth.com/mod/ziy-swthb): partial → easy
- [Theurgy KubeJS](https://modrinth.com/mod/theurgy-kubejs): easy → partial
- [Wooden Bucket](https://modrinth.com/mod/wooden-bucket): easy → partial
- [Simple Fullbright](https://modrinth.com/mod/fullbright-simple): easy → partial
- [PieChart](https://modrinth.com/mod/piechart): easy → partial
- [CarpetGUI](https://modrinth.com/mod/carpetgui): hard → partial
- [Xaero's Maps: Multiplayer+](https://modrinth.com/mod/xaeros-maps-multiplayer-plus): easy → partial
- [Exline's Fishing](https://modrinth.com/mod/exlines-fishing): easy → partial
- [Death Sound Mod](https://modrinth.com/mod/death-sound-mod): hard → easy
- [Block Outline Customizer](https://modrinth.com/mod/block-outline-customizer): hard → easy
- [Tor-MC](https://modrinth.com/mod/mcovertor): hard → partial
- [Remote Detonators](https://modrinth.com/mod/remote-detonators): partial → easy
- [[LDS] Lazy Display System](https://modrinth.com/mod/lazy_display_system): hard → easy
- [Infinity Item Editor Re](https://modrinth.com/mod/infinity-item-editor-re): partial → easy
- [Carpet IGNY Addition](https://modrinth.com/mod/carpet-igny-addition): hard → partial
- [ImagineBook](https://modrinth.com/mod/imaginebook): partial → easy
- [Apec](https://modrinth.com/mod/apec): hard → partial
- [Spoiled](https://modrinth.com/mod/spoiled): hard → easy
- [The Ghast Cow](https://modrinth.com/mod/the-ghast-cow): partial → easy
- [Fancy Tab Sections](https://modrinth.com/mod/fancytabsections): partial → easy
- [F-Tech: Core](https://modrinth.com/mod/f-tech-core): easy → partial
- [Don't Punch My TACZ](https://modrinth.com/mod/dont-punch-my-tacz): partial → easy
- [Convenient Curios Container](https://modrinth.com/mod/convenient_curios_container): easy → partial
- [ctjs](https://modrinth.com/mod/ctjs): hard → partial
- [KeybindsGalore Plus](https://modrinth.com/mod/keybindsgaloreplus): hard → partial
- [Experience Bottler](https://modrinth.com/mod/experience-bottler): partial → easy
- [Action Bar Info](https://modrinth.com/mod/abi): easy → partial
- [Rewithered](https://modrinth.com/mod/rewithered): hard → partial
- [Thunderbolt Core](https://modrinth.com/mod/thunderbolt-core): easy → partial
- [Repeater Sound](https://modrinth.com/mod/repeater-sound): partial → easy
- [Combatify](https://modrinth.com/mod/combatify): hard → partial
- [Gauges, Switches & Modules](https://modrinth.com/mod/rsgauges): hard → partial
- [HyBridge](https://modrinth.com/mod/hybridge): easy → partial
- [Elytra Autopilot](https://modrinth.com/mod/elytra-autopilot): easy → partial
- [Texture Builder](https://modrinth.com/mod/texture-builder): partial → easy
- [Redomesticate](https://modrinth.com/mod/redomesticate): hard → partial
- [Trade Uses](https://modrinth.com/mod/trade-uses): partial → easy
- [WindowFix](https://modrinth.com/mod/window-fix): easy → hard
- [Pickup Animations: Subtle, Tiny, Satisfying Inventory Item QoL](https://modrinth.com/mod/pickupanimations): partial → easy
- [Basic Storage](https://modrinth.com/mod/basicstorage): partial → easy
- [World Alive: Ambient birds and wildlife](https://modrinth.com/mod/world-alive): hard → partial
- [Visual Keymap](https://modrinth.com/mod/visual-keymap): easy → partial
- [Noteable (Sticky Notes / Notepad)](https://modrinth.com/mod/noteable): easy → partial
- [Genetics: Resequenced](https://modrinth.com/mod/genetics-resequenced): hard → partial
- [Armored Foes](https://modrinth.com/mod/armored-foes): hard → partial
- [Redstone Multimeter Fabric](https://modrinth.com/mod/redstone-multimeter): hard → partial
- [Chorus Links](https://modrinth.com/mod/chorus-links): easy → partial
- [More Ladders](https://modrinth.com/mod/moreladders): partial → easy
- [Garden Trails](https://modrinth.com/mod/garden-trails): hard → partial
- [EconomyCraft](https://modrinth.com/mod/economycraft): hard → partial
- [Excavar](https://modrinth.com/mod/excavar): hard → easy
- [Item Drops](https://modrinth.com/mod/item-drops): hard → easy
- [EMF Compat: Carry On](https://modrinth.com/mod/emf-compat-carry-on): hard → partial
- [Defaulted](https://modrinth.com/mod/defaulted): hard → partial
- [Shelves](https://modrinth.com/mod/shelf-mod): easy → partial
- [Hitbox+](https://modrinth.com/mod/hitbox-plus): partial → easy
- [Homeostatic Seasons](https://modrinth.com/mod/homeostatic-seasons): hard → partial
- [Hammers 3x3!](https://modrinth.com/mod/superior-hammers): can't port (license) → easy
- [Herd Mentality](https://modrinth.com/mod/herd-mentality): easy → partial
- [Free camera API](https://modrinth.com/mod/free-camera-api): hard → easy
- [Wooden Hopper](https://modrinth.com/mod/wooden-hopper): partial → easy
- [Hit Color](https://modrinth.com/mod/no-ones-hit-color): hard → easy
- [Player Emotes](https://modrinth.com/mod/player-emotes): hard → easy
- [Simplest Paxels](https://modrinth.com/mod/simplest-paxels): partial → easy
- [Resource Bar API](https://modrinth.com/mod/resource-bar-api): easy → partial
- [Durability Viewer Continuation](https://modrinth.com/mod/durability-viewer-continuation): easy → partial
- [Endless Inventory](https://modrinth.com/mod/endless-inventory): hard → partial
- [BBBoatHud](https://modrinth.com/mod/bb_boat_hud): easy → partial
- [Zombie Improvements](https://modrinth.com/mod/zombieimprovements): hard → partial
- [Fire Extinguisher 🧯](https://modrinth.com/mod/fire-extinguisher): hard → easy
- [Cozy's Improved Cats](https://modrinth.com/mod/cozys-improved-cats): hard → partial
- [Handycam](https://modrinth.com/mod/handycam): partial → easy
- [Universal Vein Miner](https://modrinth.com/mod/universal-vein-miner): partial → easy
- [Mekanism Turrets](https://modrinth.com/mod/mekanism-turrets): hard → partial
- [Xaero Head Tracker](https://modrinth.com/mod/xaero-head-tracker): easy → partial
- [Revive Me! - Player Revival Mod](https://modrinth.com/mod/revive-me): hard → partial
- [Cape Command](https://modrinth.com/mod/cape-command): hard → partial
- [No Chat Clear](https://modrinth.com/mod/no-chat-clear): hard → easy
- [autodrop](https://modrinth.com/mod/autodrop): hard → partial
- [Auto Feeder Helmet](https://modrinth.com/mod/auto-feeder-helmet): partial → easy
- [AlinPerspective](https://modrinth.com/mod/alinperspective): easy → partial
- [OverpoweredMending](https://modrinth.com/mod/overpoweredmending): partial → easy
- [MoreVanillaTools](https://modrinth.com/mod/morevanillatools): easy → partial
- [Tiny Redstone](https://modrinth.com/mod/tiny-redstone): hard → partial
- [Cosy Critters & Creepy Crawlies [Neo]](https://modrinth.com/mod/cosy-critters-creepy-crawlies-neo): hard → easy
- [Neo Vitae](https://modrinth.com/mod/neovitae): hard → partial
- [Stardew Fishing Fabric](https://modrinth.com/mod/stardew-fishing-fabric): partial → easy
- [Memory Usage Title](https://modrinth.com/mod/memory-usage-title): partial → easy
- [Plague's Chat Timestamps](https://modrinth.com/mod/plagues-chat-timestamps): hard → easy
- [MoreOres+ [Fabric]](https://modrinth.com/mod/moreores-plus-fabric): hard → partial
- [Nekoma's Fixed](https://modrinth.com/mod/nekomas-fixed): hard → partial
- [Translator++](https://modrinth.com/mod/translatorpp): hard → partial
- [DonutAuctions - DonutSMP Mod](https://modrinth.com/mod/donut_auctions): easy → partial
- [XaeroShare](https://modrinth.com/mod/xaeroshare): easy → partial
- [Block Variants](https://modrinth.com/mod/block-variants): hard → partial
- [Functional Armor Trims](https://modrinth.com/mod/functional_trims): partial → easy
- [Entity Freezer & Limit breeding](https://modrinth.com/mod/blockdynamics_mod): partial → easy
- [Simple Voice Chat TTS](https://modrinth.com/mod/svctts): easy → partial
- [Scope (Zoom)](https://modrinth.com/mod/scope): hard → easy
- [Petting - Tame any mob!](https://modrinth.com/mod/petting): hard → partial
- [Health Levels](https://modrinth.com/mod/health-levels): easy → partial
- [The Sound Of Walking (A.K.A. Presence Footsteps Lite)](https://modrinth.com/mod/the-sound-of-walking): partial → easy
- [Block HightlightFX](https://modrinth.com/mod/block-hightlightfx): easy → partial
- [CloudSettings](https://modrinth.com/mod/cloudsettings): partial → hard
- [Create Fly: Steam 'n' Rails Continued](https://modrinth.com/mod/create-fly-steam-n-rails-continued): hard → partial
- [SpinMyCrystals](https://modrinth.com/mod/spinmycrystals): partial → easy
- [Closes recipe book](https://modrinth.com/mod/closes-recipe-book): hard → partial
- [Flex HUD](https://modrinth.com/mod/flexhud): hard → partial
- [No Nether Portal Overlay](https://modrinth.com/mod/no-nether-portal-overlay): easy → partial
- [Hoofprint](https://modrinth.com/mod/hoofprint): easy → partial
- [Bren [Bin's Guns Workshop]](https://modrinth.com/mod/bren-bin-fork): hard → easy
- [Cobblestone Generator](https://modrinth.com/mod/cobblestone-generator): partial → easy
- [Immersive Pillagers](https://modrinth.com/mod/immersive-pillagers): partial → easy
- [Lyrics](https://modrinth.com/mod/lyrics): easy → hard
- [Continuity: NeoForged](https://modrinth.com/mod/continuity-neoforged): hard → partial
- [Lighter End](https://modrinth.com/mod/lighterend): hard → partial
- [Redstone Tools](https://modrinth.com/mod/redstone-tools): hard → partial
- [Glow Tools](https://modrinth.com/mod/glowtools): hard → partial
- [Useful Hats](https://modrinth.com/mod/useful-hats): easy → partial
- [Olafs Relatively Placed Blocks](https://modrinth.com/mod/olafs-relatively-placed-blocks): hard → partial
- [Inventory Item Groups](https://modrinth.com/mod/inventory-item-groups): hard → partial
- [Enchantments Unbound](https://modrinth.com/mod/enchantments-unbound): partial → easy
- [Refined Storage - Curios Integration](https://modrinth.com/mod/refined-storage-curios-integration): easy → partial
- [Trade Picker: Choose Your Villager Trades](https://modrinth.com/mod/trade-picker): partial → easy
- [Yukami's Sophisticated Backpack Tab](https://modrinth.com/mod/yukamis-sophisticated-backpack-tab): easy → partial
- [Animal  Weights](https://modrinth.com/mod/animal-weight): hard → easy
- [Hand Shaker](https://modrinth.com/mod/hand-shaker): easy → partial
- [Item Editor - Component & NBT](https://modrinth.com/mod/item-editor): hard → partial
- [Sign Edit Lite](https://modrinth.com/mod/signeditlite): partial → easy
- [Always Snow](https://modrinth.com/mod/always-snow): partial → easy
- [[ASW] Adaptive Skin Weathering](https://modrinth.com/mod/adaptive-skin-weathering): partial → easy
- [Player Radar](https://modrinth.com/mod/player-radar): easy → partial
- [Item Tooltips](https://modrinth.com/mod/item-tooltips): easy → partial
- [Chest Colorizer](https://modrinth.com/mod/chest-colorizer): partial → easy
- [Holo Damage Indicator](https://modrinth.com/mod/holo-damage-indicator): easy → partial
- [Croparia](https://modrinth.com/mod/croparia): partial → easy
- [Custom BattleRoyale](https://modrinth.com/mod/custom-battleroyale): hard → partial
- [Free Camera](https://modrinth.com/mod/free-camera): hard → easy
- [Beginner's Delight](https://modrinth.com/mod/beginners-delight): easy → partial
- [Container Tooltips](https://modrinth.com/mod/container-tooltips): partial → easy
- [Crossbow & Bow Optimizer](https://modrinth.com/mod/crossbow-bow-optimizer): partial → easy
- [Millager (Village Defenders)](https://modrinth.com/mod/millager): hard → partial
- [Server Unpacker](https://modrinth.com/mod/server-unpacker): hard → partial
- [Gouge](https://modrinth.com/mod/gouge): easy → partial
- [Microphone Text Input](https://modrinth.com/mod/mcmti): easy → partial
- [Nemo's Campfires](https://modrinth.com/mod/nemos-campfires): partial → easy
- [Mod Sound Volume Options](https://modrinth.com/mod/mod-volume-options): easy → partial
- [VisorEssentials](https://modrinth.com/mod/visoressentials): hard → partial
- [Litematica Container Filler](https://modrinth.com/mod/litematica-container-filler): hard → partial
- [Reconnect](https://modrinth.com/mod/reconnect-mod-reloaded): partial → easy
- [Mining Helmet (Now Dyable)](https://modrinth.com/mod/mining-helmet-fabric): easy → partial
- [Reliable Recount](https://modrinth.com/mod/o123456789-backport): hard → easy
- [Simple Hammers](https://modrinth.com/mod/simplehammers): easy → partial
- [FTB Quest Translator](https://modrinth.com/mod/ftb-quest-translator): easy → partial
- [EffectMC](https://modrinth.com/mod/effectmc): partial → hard
- [Old 2D Items](https://modrinth.com/mod/old-2d-items): hard → partial
- [Entity Player Compat](https://modrinth.com/mod/entity-player-compat): hard → partial
- [SecondChat](https://modrinth.com/mod/secondchat): hard → partial
- [veinminer++](https://modrinth.com/mod/veinminer-plus-plus): hard → easy
- [Disable Narrator](https://modrinth.com/mod/disable-narrator): hard → partial
- [ChatUtils](https://modrinth.com/mod/chatutils): easy → partial
- [FreeCam by Zergatul](https://modrinth.com/mod/freecam-by-zergatul): partial → easy
- [Perspective Enhancements](https://modrinth.com/mod/perspective-enhancements): partial → easy
- [LoTAS-Light](https://modrinth.com/mod/lotas-light): hard → partial
- [The Murk - Darkness Consumes](https://modrinth.com/mod/murk): easy → partial
- [Colored Crosshair](https://modrinth.com/mod/colored-crosshair): hard → easy
- [Pearl Trajectories](https://modrinth.com/mod/pearl-trajectories): hard → easy
- [Secret Blocks (multi-loader)](https://modrinth.com/mod/secret-rooms-fabric): hard → partial
- [Extended Compressor](https://modrinth.com/mod/extended-compressor): easy → partial
- [NoMoWanderer](https://modrinth.com/mod/nomowanderer): partial → easy
- [Agritech (AT2)](https://modrinth.com/mod/agritech): easy → partial
- [Ceramic Bucket](https://modrinth.com/mod/ceramic-bucket): easy → partial
- [Xander's Sodium Options: Continued](https://modrinth.com/mod/xso): hard → partial
- [guita's Woodworks](https://modrinth.com/mod/guitas-woodworks): hard → partial
- [Not Enough Calculator](https://modrinth.com/mod/notenoughcalculator): easy → partial
- [Instant Feedback](https://modrinth.com/mod/instant-feedback): hard → partial
- [Frozen Bound Backport](https://modrinth.com/mod/falldropbackport): hard → partial
- [Voice chat visualizer](https://modrinth.com/mod/voice-chat-visualizer): easy → partial
- [Assorted Lib](https://modrinth.com/mod/assorted-lib): hard → partial
- [Skin Grabber](https://modrinth.com/mod/skin-grabber): hard → easy
- [KeyBindProfiles](https://modrinth.com/mod/keybindprofiles): hard → easy
- [Don't Surf Through Cutscenes!](https://modrinth.com/mod/dont-surf-through-cutscenes): easy → partial
- [Spell Checker](https://modrinth.com/mod/spell-checker): easy → partial
- [Cardinal Ice Boats](https://modrinth.com/mod/cardinalboats): easy → partial
- [Absolute Order: Custom Chest Auto-Sorter](https://modrinth.com/mod/absolute-order): hard → partial
- [Villager Trade Reroller](https://modrinth.com/mod/villager-trade-reroller): partial → easy
- [Dimension Based Shader Switch](https://modrinth.com/mod/dimension-based-shaders): easy → partial
- [Creeper Confetti](https://modrinth.com/mod/creeper-confetti): partial → easy
- [Sneaky Sodium](https://modrinth.com/mod/sneaky-sodium): easy → partial
- [JEI / REI Trades](https://modrinth.com/mod/jei-trades): hard → partial
- [Highly Customizable Damage Numbers](https://modrinth.com/mod/hicudan): partial → easy
- [Integrated Scripting](https://modrinth.com/mod/integrated-scripting): hard → partial
- [Over The Limits for Female Gender Mod](https://modrinth.com/mod/over-limits-fgm): hard → partial
- [LANLock](https://modrinth.com/mod/lanlock): partial → easy
- [Lost Trinkets Renewed](https://modrinth.com/mod/lost-trinkets-renewed): hard → partial
- [Movement Plus](https://modrinth.com/mod/movement_plus): easy → partial
- [Yunbei Urban Construction](https://modrinth.com/mod/yunbeiuc): hard → partial
- [LiteminerConfig+](https://modrinth.com/mod/liteminerconfigplus): easy → partial
- [AvoMod](https://modrinth.com/mod/avomod): hard → partial
- [Claim Points](https://modrinth.com/mod/claimpoints): hard → partial
- [SeymourAnalyzer](https://modrinth.com/mod/seymouranalyzer): hard → easy
- [Blocky Outline](https://modrinth.com/mod/blocky-outline): partial → easy
- [TerraMath](https://modrinth.com/mod/terra-math): hard → partial
- [JourneyMap Waypoint Syncing (JMWS)](https://modrinth.com/mod/journeymap-waypoint-syncing): easy → partial
- [Entity Crosshair](https://modrinth.com/mod/entitycrosshair): easy → partial
- [Better Melon](https://modrinth.com/mod/better-melon): hard → can't port (license)
- [More Leaf Particles](https://modrinth.com/mod/more-leaf-particles): hard → partial
- [PepeLand Helper](https://modrinth.com/mod/ppl-helper): hard → partial
- [DaylightChangerStruggle](https://modrinth.com/mod/daylightchangerstruggle): hard → partial
- [Portal Linking Compass](https://modrinth.com/mod/portal-linking-compass): partial → easy
- [OP Tools](https://modrinth.com/mod/op-tools): partial → easy
- [Dangerous Stone Cutter](https://modrinth.com/mod/dangerousstonecutter): hard → partial
- [Inspect Animations](https://modrinth.com/mod/inspect-animations): hard → partial
- [BBL Routers](https://modrinth.com/mod/bbl-routers): hard → partial
- [MCA: Romantic Expansion](https://modrinth.com/mod/mca-romantic-expansion): easy → partial
- [MPKMod 2](https://modrinth.com/mod/mpkmod-2): easy → partial
- [Dynamic Height](https://modrinth.com/mod/dynamic-height): hard → partial
- [Florum Sporum](https://modrinth.com/mod/florum-sporum): hard → partial
- [Mystical Automation](https://modrinth.com/mod/mystical-automation): hard → partial
- [Client Projectiles](https://modrinth.com/mod/client-projectiles): hard → partial
- [Legacy Display](https://modrinth.com/mod/legacy-display): hard → partial
- [InfChest](https://modrinth.com/mod/infchest): partial → easy
- [Reload Server List](https://modrinth.com/mod/reload-server-list): easy → partial
- [Asahi](https://modrinth.com/mod/asahi): hard → easy
- [Dimensional Paintings](https://modrinth.com/mod/dimensional-paintings): partial → easy
- [Fabwork](https://modrinth.com/mod/fabwork): hard → partial
- [Lucky Block](https://modrinth.com/mod/luckyblock): hard → partial
- [schrumbos Inventory HUD](https://modrinth.com/mod/schrumbohud): easy → partial
- [More Than Apples](https://modrinth.com/mod/more-than-apples): hard → partial
- [Kaleidoscope Hodgepodge](https://modrinth.com/mod/kaleidoscope-hodgepodge): hard → partial
- [CrosshairFX](https://modrinth.com/mod/crosshairfx): easy → partial
- [Keybind Bug Fixes](https://modrinth.com/mod/keybindbugfixes): hard → partial
- [Online PatPat](https://modrinth.com/mod/online-patpat): easy → partial
- [Show Operator Tab](https://modrinth.com/mod/show-operator-tab): hard → easy
- [GrowableOres Extension](https://modrinth.com/mod/growableores-extension): easy → partial
- [SlashBlade: Finale Blade Sanctum](https://modrinth.com/mod/slashblade-finale-blade-sanctum): easy → partial
- [Dungeons Perspective](https://modrinth.com/mod/dungeons-perspective): hard → partial
- [Player Visibility](https://modrinth.com/mod/player-visibility): hard → partial
- [Crystal Tools](https://modrinth.com/mod/crystal-tools): hard → partial
- [Custom Chest Menus](https://modrinth.com/mod/custom-chest-menus): partial → easy
- [AE2LT Packaged Pattern Provider](https://modrinth.com/mod/ae2lt-packaged-pattern-provider): hard → partial
- [Two Dimensional: Reloaded](https://modrinth.com/mod/two-dimensional-reloaded): hard → partial
- [Interactic Renewed](https://modrinth.com/mod/interactic-renewed): hard → partial
- [AE Wireless Transceiver](https://modrinth.com/mod/ae-wireless-transceiver): easy → partial
- [Thirst Was Taken 2](https://modrinth.com/mod/thirst-was-taken-2): hard → partial
- [Unique Tiers and Attributes Items (Tiered Z Rework)](https://modrinth.com/mod/unique-tiers-and-attributes-items): partial → easy
- [Skill Proficiencies](https://modrinth.com/mod/skill-proficiencies): partial → easy
- [Vanilib](https://modrinth.com/mod/vanilib): hard → easy
- [Clay Soldiers Remake](https://modrinth.com/mod/clay-soldiers-remake): hard → partial
- [CreatureCorner](https://modrinth.com/mod/creaturecorner): hard → partial
- [Elytra Revamped](https://modrinth.com/mod/elytra-revamped): easy → partial
- [Extra Damage Enchantments](https://modrinth.com/mod/extra-damage-enchantments): hard → partial
- [Clear Head](https://modrinth.com/mod/clearhead): hard → partial
- [Polysit](https://modrinth.com/mod/polysit): hard → partial
- [Cooldown Trick Notifier](https://modrinth.com/mod/ctn): easy → partial
- [Rosetta](https://modrinth.com/mod/rosetta-lib): easy → partial
- [Lifesteal Utils](https://modrinth.com/mod/lifestealutils): hard → partial
- [Customizable Brightness – Fullbright & Gamma Contro](https://modrinth.com/mod/customizable-brightness): hard → easy
- [Copper Extension](https://modrinth.com/mod/copper-extension): partial → easy
- [Subtly Dungeons](https://modrinth.com/mod/subtly-dungeons): hard → partial
- [Better loading screen](https://modrinth.com/mod/better-loading-screen-mod): easy → partial
- [Public GUI Announcement](https://modrinth.com/mod/public-gui-announcement): hard → partial
- [Map.png](https://modrinth.com/mod/map.png): partial → easy
- [Spear Hitboxes](https://modrinth.com/mod/spear-hitboxes): partial → easy
- [Metal Fences](https://modrinth.com/mod/metal-fences): partial → easy
- [DyeAddons](https://modrinth.com/mod/dyeaddons): hard → partial
- [Troll Commands](https://modrinth.com/mod/troll-commands): easy → partial
- [FASTJSON2 Serializer for YACL](https://modrinth.com/mod/fastjson4yacl): hard → partial
- [Hero of the Village Plus - Better Villagers and Extra Trades](https://modrinth.com/mod/hero-of-the-village-plus-better-villagers-and-extra-trades): partial → easy
- [BoxHud](https://modrinth.com/mod/boxhud): hard → partial
- [Tiny Gates](https://modrinth.com/mod/tiny-gates): easy → partial
- [Simplest Hammers](https://modrinth.com/mod/simplest-hammers): partial → easy
- [Potions Re-Glint](https://modrinth.com/mod/potions-re-glint): partial → easy
- [Not Enough Keybinds](https://modrinth.com/mod/not-enough-keybinds): partial → easy
- [Ranged Pumps](https://modrinth.com/mod/ranged-pumps): partial → easy
- [SXP](https://modrinth.com/mod/sxp): hard → partial
- [Reliable Requiem](https://modrinth.com/mod/reliable-requiem): easy → partial
- [Pale Garden Effects](https://modrinth.com/mod/palegardenfx): easy → partial
- [Nyctography](https://modrinth.com/mod/nyctography): easy → partial
- [MT Inventory Weight](https://modrinth.com/mod/inventory-weight): easy → partial
- [Spyglass Astronomy Sync](https://modrinth.com/mod/spyglass-astronomy-sync): easy → partial
- [Ender IO - Endergy](https://modrinth.com/mod/enderio-endergy): easy → partial
- [Better Sign Edit](https://modrinth.com/mod/better-sign-edit): partial → easy
- [Stargate: Wellspring, a The Sift Dimension](https://modrinth.com/mod/mc-stargate): hard → partial
- [Item Count Background](https://modrinth.com/mod/item-count-background): hard → easy
- [SimpleOres Recontinued](https://modrinth.com/mod/simpleores-recontinued): hard → partial
- [SimpleAutoSprint](https://modrinth.com/mod/simpleautosprint): partial → easy
- [Direbats (Vampire Bats!)](https://modrinth.com/mod/direbats): hard → partial
- [HQTiers](https://modrinth.com/mod/hqtiers): hard → partial
- [Hittable](https://modrinth.com/mod/hittable): partial → easy
- [Reaping](https://modrinth.com/mod/reaping): easy → partial
- [Easy Navigator](https://modrinth.com/mod/easynavigator): partial → easy
- [Fair Freecam](https://modrinth.com/mod/fairfreecam): hard → easy
- [Stick It!](https://modrinth.com/mod/stick-it): hard → partial
- [Solar Cooker](https://modrinth.com/mod/solar-cooker): partial → easy
- [Drop Highlighter](https://modrinth.com/mod/drop-highlighter): easy → partial
- [Embedded Computer](https://modrinth.com/mod/embeddedcomputer): easy → partial
- [Cyberware: Reforged](https://modrinth.com/mod/cyberware-reforged): hard → partial
- [Trident](https://modrinth.com/mod/trident-mcci): hard → partial
- [SickSheet's Practice Bot](https://modrinth.com/mod/sicksheets-practice-bot): easy → partial
- [Modpack Core Essentials](https://modrinth.com/mod/modpack-core-essentials): hard → easy
- [AnkiNBT](https://modrinth.com/mod/ankinbt): partial → easy
- [Infinite Saved Hotbars](https://modrinth.com/mod/infinite-saved-hotbars): partial → easy
- [Unlimited Stacks Mod](https://modrinth.com/mod/unlimited-stacks-mod): hard → easy
- [Orbital Strike Cannon](https://modrinth.com/mod/orbital-strike-cannon-original): partial → easy
- [Waystones pets addon](https://modrinth.com/mod/waystones-pets-addon): easy → partial
- [Crowmap](https://modrinth.com/mod/crowmap): easy → partial
- [Elib](https://modrinth.com/mod/elib): hard → partial
- [Resource Cracker/Tools](https://modrinth.com/mod/resource-cracker): easy → partial
- [lv wings](https://modrinth.com/mod/lv-wings): partial → easy
- [Simple Backpacks](https://modrinth.com/mod/simple-backpacks-by-jupresson): partial → easy
- [OneBar](https://modrinth.com/mod/onebar): partial → easy
- [converse](https://modrinth.com/mod/converse): hard → easy
- [Magic Mod](https://modrinth.com/mod/jcs-magic-mod): hard → easy
- [ReplayMod Audio Render](https://modrinth.com/mod/replaymod-audio-render): hard → partial
- [Simplest Excavators](https://modrinth.com/mod/simplest-excavators): hard → easy
- [Additional Enchantments](https://modrinth.com/mod/additional-enchantments): hard → partial
- [GottschCore](https://modrinth.com/mod/gottschcore): partial → easy
- [UPDATEd Timber Mod (Client Side)](https://modrinth.com/mod/timber-mod-by-mycf): easy → partial
- [Morphling](https://modrinth.com/mod/morphling): hard → partial
- [EMF Compat: Take a Seat](https://modrinth.com/mod/emf-compat-take-a-seat): hard → partial
- [Sheep Squeak](https://modrinth.com/mod/sheep-squeak): partial → easy
- [Voice+](https://modrinth.com/mod/voiceplus): easy → partial
- [NotifMod](https://modrinth.com/mod/notifmod): partial → easy
- [AntiFreecam](https://modrinth.com/mod/antifreecam): partial → easy
- [More Nemo's Woodcutter Variants](https://modrinth.com/mod/more-nemos-woodcutter-variants): easy → partial
- [Better Saved Hotbars Forked](https://modrinth.com/mod/better-saved-hotbars-forked): hard → partial
- [Step Crafter](https://modrinth.com/mod/step-crafter): easy → partial
- [Explosive Enhancement (NeoForge)](https://modrinth.com/mod/explosive-enhancement-neoforge): partial → easy
- [PlayerTracker](https://modrinth.com/mod/playertracker): partial → easy
- [Artemis' Laboratory Blocks](https://modrinth.com/mod/artemis-laboratory-blocks): easy → partial
- [Island Menu](https://modrinth.com/mod/island-menu): easy → partial
- [Combat Control](https://modrinth.com/mod/combat-control): hard → partial
- [Head Browser](https://modrinth.com/mod/headbrowser): partial → hard
- [Immersive Minimaps](https://modrinth.com/mod/immersive-minimaps): easy → partial
- [Intelium](https://modrinth.com/mod/intelium-mod): easy → partial
- [Flatter Entities](https://modrinth.com/mod/flatter-entities): hard → partial
- [Dynamic Tooltips](https://modrinth.com/mod/dynamic-tooltips): easy → partial
- [WesterosContinuity](https://modrinth.com/mod/westeroscontinuity): hard → partial
- [FBI And SWAT Armors](https://modrinth.com/mod/fbi-and-swat-armors): easy → partial
- [Better Withered Mobs](https://modrinth.com/mod/better-withered-mobs): hard → partial
- [Damage Numbers](https://modrinth.com/mod/damage-numbers): hard → easy
- [Just A Raft Mod](https://modrinth.com/mod/just-a-raft-mod): partial → easy
- [Saro´s Fakename Port](https://modrinth.com/mod/saros-fakename-port): partial → easy
- [Carpet-FGA-Addition](https://modrinth.com/mod/carpet-fga-addition): hard → partial
- [Builder's Inventory](https://modrinth.com/mod/builders-inventory): hard → partial
- [Astolfo Mod](https://modrinth.com/mod/astolfo-mod): partial → easy
- [Structure Void Toggle](https://modrinth.com/mod/structure-void-toggle): hard → partial
- [AE2 Utility](https://modrinth.com/mod/ae2utility): easy → partial
- [Nether Archives](https://modrinth.com/mod/nether-archives): hard → partial
- [HotbarCycle](https://modrinth.com/mod/hotbarcycle): easy → partial
- [Logistics: Automation](https://modrinth.com/mod/logistics): hard → partial
- [Chest Search](https://modrinth.com/mod/chestsearch): easy → partial
- [Immersive Walk](https://modrinth.com/mod/immersive-walk): partial → easy
- [Bingo](https://modrinth.com/mod/bingo-mod): hard → partial
- [VitalStats](https://modrinth.com/mod/vitalstats): hard → easy
- [MineBackup](https://modrinth.com/mod/minebackup): hard → partial
- [BBL Core](https://modrinth.com/mod/bbl-core): hard → partial
- [CatSkinC](https://modrinth.com/mod/catskinc): partial → hard
- [Durability Visibility Options](https://modrinth.com/mod/durability_visibility_options): partial → easy
- [wood plus](https://modrinth.com/mod/wood-plus): hard → partial
- [Fiw Bosses](https://modrinth.com/mod/fiw-bosses): partial → easy
- [Polymorphic Refined Storage](https://modrinth.com/mod/polymorphic-refined-storage): hard → partial
- [EMF Compat: Gliders](https://modrinth.com/mod/emf-compat-gliders): easy → partial
- [Invariable Paintings](https://modrinth.com/mod/invariable-paintings): partial → easy
- [Kyanite Portals](https://modrinth.com/mod/kyanite-portals): hard → partial
- [Transformable Items](https://modrinth.com/mod/transformableitems): hard → easy
- [gatekeep](https://modrinth.com/mod/gatekeep): hard → easy
- [CombatRadar](https://modrinth.com/mod/combatradar): hard → partial
- [PeterWolf’s Planes](https://modrinth.com/mod/peterwolfs-planes): easy → partial
- [BankSystem](https://modrinth.com/mod/kroia_banksystem): easy → partial
- [Bauble Mounts](https://modrinth.com/mod/bauble-mounts): easy → partial
- [Resclone](https://modrinth.com/mod/resclone): hard → partial
- [Moonlight Core](https://modrinth.com/mod/wgc-moonlight-core): hard → partial
- [Voxelized Furniture](https://modrinth.com/mod/voxelized-furniture): partial → easy
- [Bobby Share](https://modrinth.com/mod/bobby-share): hard → partial
- [Pehkui Rebuilt](https://modrinth.com/mod/pehkui-rebuilt): hard → partial
- [Useful Carts](https://modrinth.com/mod/useful-carts): hard → easy
- [Villager Trading Overhaul](https://modrinth.com/mod/villager-trading-overhaul): partial → easy
- [Wayback Stone](https://modrinth.com/mod/wayback-stone): easy → partial
- [Area Lib](https://modrinth.com/mod/area_lib): partial → easy
- [Litematica EasyPlaceFixPlus](https://modrinth.com/mod/easyplacefixplus): hard → partial
- [Greedy Meshing Mod](https://modrinth.com/mod/greedy-meshing-mod): hard → partial
- [Spotify Lyrics](https://modrinth.com/mod/spotify-lyrics): easy → partial
- [BotArmy](https://modrinth.com/mod/botarmy): easy → partial
- [Pillager’s Gun (Unofficial Port)](https://modrinth.com/mod/pillagers-gun-unofficial-port): partial → easy
- [Build Better](https://modrinth.com/mod/build-better): hard → partial
- [CTD Core](https://modrinth.com/mod/ctd-core): partial → easy
- [Totem No Shading](https://modrinth.com/mod/totem-no-shading): hard → partial
- [Translate_AllinOne(fork)](https://modrinth.com/mod/translate_allinone-fork): hard → partial
- [Musket Mod Reloaded](https://modrinth.com/mod/musket-mod-reloaded): hard → partial
- [ClearVision](https://modrinth.com/mod/clearvision): hard → partial
- [WhatI'mPressing](https://modrinth.com/mod/whatimpressing): hard → easy
- [Enbeon's Custom Books](https://modrinth.com/mod/enbeons-custom-books): partial → easy
- [AntiDeath-Survival-Assistant](https://modrinth.com/mod/antideath-survival-assistant): hard → partial
- [Kiss Mod[Mod & Plugin]](https://modrinth.com/mod/kiss-mod): easy → partial
- [Breeze Bounce](https://modrinth.com/mod/breeze-bounce): partial → easy
- [AE2 Tangible Bookmarks](https://modrinth.com/mod/ae2-tangible-bookmarks): easy → partial
- [Simple Football](https://modrinth.com/mod/simple-football): partial → easy
- [Mob Civil War](https://modrinth.com/mod/mob-civil-war): partial → easy
- [Easy Waypoints](https://modrinth.com/mod/easywaypoints): easy → partial
- [MobEffectsVFX](https://modrinth.com/mod/mobeffectsvfx): partial → easy
- [Transparent Nametags](https://modrinth.com/mod/transparent-nametags): hard → partial
- [Old Walking Animation Reborn](https://modrinth.com/mod/old-walking-animation-reborn): hard → partial
- [Variant-Decoration](https://modrinth.com/mod/variant-decoration): hard → partial
- [Custom Model Data Viewer](https://modrinth.com/mod/cmdv): hard → easy
- [Carpet Variants](https://modrinth.com/mod/carpet-variants): easy → partial
- [Remote Resource Pack](https://modrinth.com/mod/remote-resource-pack): hard → partial
- [Supplemental Tools](https://modrinth.com/mod/sptools): hard → partial
- [Item Counts](https://modrinth.com/mod/item-counts): hard → easy
- [Pride Land (LGBTQIA+)](https://modrinth.com/mod/pride-land): partial → easy
- [Arcana Novum](https://modrinth.com/mod/arcana-novum): hard → partial
- [StickyKeys](https://modrinth.com/mod/stickykeys): easy → partial
- [Paintings++](https://modrinth.com/mod/paintings-plus-plus): easy → partial
- [Mortar (and Pastels)](https://modrinth.com/mod/mortar): hard → partial
- [Player Health Indicator Plus](https://modrinth.com/mod/playerhealthindicatorplus): hard → easy
- [Punchy Moves Unofficial Add-on: Better Lanterns](https://modrinth.com/mod/pmuaddon-better-lanterns): easy → partial
- [Player Animation Library More Rotation](https://modrinth.com/mod/playeranimationlibrarymorerotation): hard → partial
- [Minecraft Access](https://modrinth.com/mod/minecraft-access): hard → partial
- [Create Fly: Crafts & Additions](https://modrinth.com/mod/create-fly-crafts-additions-unofficial-port): hard → partial
- [Disable Lightning Render](https://modrinth.com/mod/disable-lightning-render): easy → partial
- [AutoTune FPS](https://modrinth.com/mod/autotune-fps): easy → partial
- [Forager Bow Enchantment](https://modrinth.com/mod/forager-bow-enchantment): partial → easy
- [Create big cannons - Explosive TNT](https://modrinth.com/mod/create-tnt): partial → easy
- [Nbt Editor Port](https://modrinth.com/mod/nbteditor-port): hard → partial
- [Donut Hoppers](https://modrinth.com/mod/donut-hoppers): partial → easy
- [YetAnotherCarpetAddition](https://modrinth.com/mod/yaca): hard → partial
- [RSRequestify: Reforged](https://modrinth.com/mod/rsrreforged): easy → partial
- [Simple Stronghold Finder](https://modrinth.com/mod/simple-stronghold-finder): partial → easy
- [Pipe Connector](https://modrinth.com/mod/pipe-connector): hard → partial
- [Core Companion - AI Player](https://modrinth.com/mod/core-companion): hard → can't port (license)
- [Salt's Animal Farm](https://modrinth.com/mod/salts-animal-farm): hard → partial
- [Energized Power - Biomes O' Plenty](https://modrinth.com/mod/energized-power-bop): easy → partial
- [c418only](https://modrinth.com/mod/c418only): partial → can't port (license)
- [Construction Wands Revived](https://modrinth.com/mod/construction-wands-revived): easy → partial
- [SpartanWeapons](https://modrinth.com/mod/spartanweapons): partial → easy
- [Spring Lotus](https://modrinth.com/mod/springlotus): hard → partial
- [OfflineSkins Reloaded](https://modrinth.com/mod/offlineskins-reloaded): hard → partial
- [Creative Crafting Menus](https://modrinth.com/mod/creativecraftingmenus): hard → partial
- [Create Fly: Steam 'n' Rails (Unofficial Port)](https://modrinth.com/mod/create-fly-steam-n-rails-unofficial-port): hard → partial
- [Indicatia](https://modrinth.com/mod/indicatia): hard → partial
- [Energetic Sheep](https://modrinth.com/mod/energetic-sheep): hard → partial
- [Scattered Shards](https://modrinth.com/mod/scattered-shards): partial → hard
- [Litematica Bobby Fix Fork](https://modrinth.com/mod/litematica-bobby-fix-fork): easy → partial
- [NarrativeCraft](https://modrinth.com/mod/narrativecraft): hard → partial
- [Net Music: Advanced Player](https://modrinth.com/mod/net-music-advanced-player): easy → partial
- [HideHUD](https://modrinth.com/mod/hidehud): hard → partial
- [Ballotbox](https://modrinth.com/mod/ballotbox): hard → partial
- [Signfinder](https://modrinth.com/mod/signfinder): hard → easy
- [enhanced-movement](https://modrinth.com/mod/enhanced-movement): hard → easy
- [Heirlooms](https://modrinth.com/mod/heirlooms): easy → partial
- [Create Fly: Bits 'n' Bobs](https://modrinth.com/mod/create-fly-bits-n-bobs-unofficial-port): hard → partial
- [Random Loot](https://modrinth.com/mod/randomloot): hard → partial
- [ForceCraft](https://modrinth.com/mod/forcecraft): hard → partial
- [BrowserMCEF](https://modrinth.com/mod/browsermod): hard → partial
- [Applied Construction Sticks](https://modrinth.com/mod/applied-construction-sticks): easy → partial
- [Enchanting Reimagined](https://modrinth.com/mod/enchanting-reimagined): easy → partial
- [Johannes's Renaissance：Musket Rebirth](https://modrinth.com/mod/johanness-renaissancerebirth): partial → easy
- [Undertale HealthBars](https://modrinth.com/mod/undertale-healthbars): hard → easy
- [Simple Excavators](https://modrinth.com/mod/simpleexcavators): easy → partial
- [Another Liquid Milk](https://modrinth.com/mod/another-liquid-milk): partial → easy
- [Proxy Server Updated](https://modrinth.com/mod/proxy-server-updated): partial → easy
- [Homabric](https://modrinth.com/mod/homabric): easy → partial
- [Brick Hopper](https://modrinth.com/mod/brick-hopper): partial → easy
- [Create: Sensors](https://modrinth.com/mod/create-sensors): easy → partial
- [FishyAddons](https://modrinth.com/mod/fishyaddons): hard → partial
- [MixinTrace Unofficial-TT-Port](https://modrinth.com/mod/mixintrace-unofficial-tt-port): hard → easy
- [WraithArmy](https://modrinth.com/mod/wraitharmy): hard → easy
- [Create Fly: Power Grid (Unofficial Port)](https://modrinth.com/mod/create-fly-power-grid-unofficial-port): hard → partial
- [Peterwolfs Realistic Tree Felling](https://modrinth.com/mod/peterwolfs-realistic-tree-felling): partial → easy
- [Offline Mode Fix](https://modrinth.com/mod/offline-mode-fix): partial → easy
- [NBT Viewer](https://modrinth.com/mod/nbt-viewer-utility): partial → easy
- [MultiScoreboard](https://modrinth.com/mod/multiscoreboard): hard → partial
- [Enderscape's Delight](https://modrinth.com/mod/enderscapes-delight): easy → partial
- [Barricade](https://modrinth.com/mod/barricade): hard → partial
- [Hovering Hotbar](https://modrinth.com/mod/hovering-hotbar): easy → partial
- [Client Side Give](https://modrinth.com/mod/client-side-give): partial → easy
- [QuickBinds](https://modrinth.com/mod/quickbinds): hard → partial
- [Sweaters](https://modrinth.com/mod/sweaters): hard → partial
- [peterwolf's Splinecart](https://modrinth.com/mod/pw_splinecart): partial → easy
- [Quick menu Renewed](https://modrinth.com/mod/quick-menu-renewed): easy → partial
- [Create Fly: Connected (Unofficial Port)](https://modrinth.com/mod/create-fly-connected-unofficial-port): hard → partial
- [Kinetic Minecart](https://modrinth.com/mod/kinetic-minecart): partial → easy
- [Liteminer Extra Shapes](https://modrinth.com/mod/liteminer-extra-shapes): easy → partial
- [Locked In Slots](https://modrinth.com/mod/locked-in-slots): hard → partial
- [Captcha](https://modrinth.com/mod/captcha): hard → easy
- [Worldgen Devtools](https://modrinth.com/mod/worldgen-devtools): hard → partial
- [TelePastries](https://modrinth.com/mod/telepastries): hard → partial
- [Show Me Your Skin! (Neoforge Port)](https://modrinth.com/mod/show-me-your-skin-neoforge-port): partial → easy
- [LCMC](https://modrinth.com/mod/lcmc): hard → easy
- [AnvilCraft: PigsPlus](https://modrinth.com/mod/anvilcraftpigsplus): hard → partial
- [Just Enough Backups (JEB)](https://modrinth.com/mod/justenoughbackups-jeb): hard → partial
- [Mob Flow Utilities](https://modrinth.com/mod/mob-flow-utilities): partial → easy
- [Blockify](https://modrinth.com/mod/blockify): easy → partial
- [Vanilla Gun Mod](https://modrinth.com/mod/vanilla-guns-mod): hard → partial
- [Grab Villager](https://modrinth.com/mod/grabvillager): hard → easy
- [Backpack Attribute](https://modrinth.com/mod/backpack-attribute): easy → partial
- [Useful Ores](https://modrinth.com/mod/useful-ores): hard → partial
- [simpleskills](https://modrinth.com/mod/simpleskills): partial → easy
- [Create Fly: Diesel Generators (Unofficial Port)](https://modrinth.com/mod/create-fly-diesel-generators-unofficial-port): hard → partial
- [Create Fly: Blocks & Bogies (Unofficial Port)](https://modrinth.com/mod/create-fly-blocks-bogies-unofficial-port): easy → partial
- [Simplified Backpacks](https://modrinth.com/mod/simplified-backpacks): easy → partial
- [Auto Third Person](https://modrinth.com/mod/auto-third-person-official): partial → easy
- [Once Upon A Stroll](https://modrinth.com/mod/once-upon-a-stroll): partial → easy
- [SurvivalPlusPlus](https://modrinth.com/mod/survival-plus-plus): hard → partial
- [Better Snowy Leaves](https://modrinth.com/mod/better-snowy-leaves): partial → easy
- [Ping It!](https://modrinth.com/mod/pingit): hard → easy
- [StorageBox for Fabric](https://modrinth.com/mod/storagebox-fabric): hard → easy
- [Option Focus Fix](https://modrinth.com/mod/option-focus-fix): hard → easy
- [Breed Parrots With Seeds](https://modrinth.com/mod/breed-parrots-with-seeds): hard → partial
- [Villager Coin](https://modrinth.com/mod/villagercoin): hard → partial
- [Chiseled](https://modrinth.com/mod/chiseled-mod): hard → partial
- [TotemCounterV2](https://modrinth.com/mod/totemcounterv2): easy → partial
- [OcelotSign - 豹猫指示牌](https://modrinth.com/mod/ocelotsignmod): hard → partial
- [Minecraft: Ragebait Edition (AMTJMTGMA)](https://modrinth.com/mod/amtjmtgma): hard → partial
- [Auto Trade](https://modrinth.com/mod/auto-trade): partial → easy
- [Carpet Ice Addition](https://modrinth.com/mod/carpet-ice-addition): hard → partial
- [Don't Hide The Tooltip](https://modrinth.com/mod/donthidethetooltip): hard → easy
- [Discord Presence](https://modrinth.com/mod/discordpresence): hard → partial
- [Presence (An Ambient Horror Mod)](https://modrinth.com/mod/presence-an-ambient-horror-mod): partial → easy
- [Withered Bone Meal](https://modrinth.com/mod/withered-bone-meal): hard → partial
- [Chunk Editor - MCA-Selector](https://modrinth.com/mod/mca-selector): hard → partial
- [Clean View](https://modrinth.com/mod/clean-view): hard → easy
- [TorchBowMod](https://modrinth.com/mod/torchbowmod): partial → easy
- [Health Indicators Fairplay](https://modrinth.com/mod/health-indicators-fairplay): hard → partial
- [Dynamic Hitboxes](https://modrinth.com/mod/dynamic-hitboxes): partial → easy
- [Eva's Scroll Tweaks](https://modrinth.com/mod/evascrolltweaks): partial → easy
- [Item Counter](https://modrinth.com/mod/item-counter-fx): easy → partial
- [Litematica Quick-Share Addon](https://modrinth.com/mod/llitematica-quick-share-addon): easy → partial
- [Netherited](https://modrinth.com/mod/netherited-fireproof): partial → easy
- [Simple Health Indicators](https://modrinth.com/mod/simple.health.indicators): hard → easy
- [Enhanced Operator Utilities](https://modrinth.com/mod/enhanced-operator-utilities): partial → easy
- [Pickup HUD](https://modrinth.com/mod/pickup-hud): easy → hard
- [[KSE] Keyboard Sound Effects](https://modrinth.com/mod/kse-keyboard-sound-effects): easy → partial
- [Archaeological_Research：Exploration](https://modrinth.com/mod/archaeological_research_exploration): hard → partial
- [Ancient Artifacts](https://modrinth.com/mod/ancient_artifacts): hard → partial
- [Vertical slabs](https://modrinth.com/mod/hearthian-vertical-slabs): partial → easy
- [Snowy Weaponry](https://modrinth.com/mod/snowy-weaponry): easy → partial
- [Scarecrows](https://modrinth.com/mod/scarecrows): partial → easy
- [RPG Health Overhaul](https://modrinth.com/mod/rpg-health-overhaul): partial → easy
- [NekoMusic Client](https://modrinth.com/mod/nekomusic-client): easy → partial
- [MinigamesMod](https://modrinth.com/mod/minigamesmod): easy → partial
- [ExoConfig](https://modrinth.com/mod/exoconfig): hard → easy
- [[RPT] Resource Packs Tweaks](https://modrinth.com/mod/rpt): hard → partial
- [Litematica Printer 4th](https://modrinth.com/mod/litematica-printer-4th): hard → partial
- [Carpets Core](https://modrinth.com/mod/carpets-core): hard → easy
- [Modpack Shipped Servers](https://modrinth.com/mod/modpack-shipped-servers): hard → partial
- [Portable Storage](https://modrinth.com/mod/portable-storage): hard → partial
- [Valleyman's bean](https://modrinth.com/mod/valleymans-bean): hard → easy
- [Nickname Detector](https://modrinth.com/mod/nickname-detector): easy → partial
- [GlowUp](https://modrinth.com/mod/glowup): easy → partial
- [Bedrock Tools76](https://modrinth.com/mod/bedrock-tools76): easy → partial
- [Animals Plus](https://modrinth.com/mod/animals-plus): partial → easy
- [Extra Animations](https://modrinth.com/mod/extra-animations): easy → partial
- [AlfinoLib](https://modrinth.com/mod/alfinolib): partial → easy
- [Eat Bottle](https://modrinth.com/mod/eat-bottle): partial → easy
- [Colorful Redstone Lamps](https://modrinth.com/mod/colorful-redstone-lamps): partial → easy
- [Create Fly: Bells & Whistles (Unofficial Port)](https://modrinth.com/mod/create-fly-bells-whistles-unofficial-port): easy → partial
- [Toxic Creaking](https://modrinth.com/mod/toxic-creaking): hard → easy
- [WHAT (Spyglass meme)](https://modrinth.com/mod/what-spyglass-mod): hard → partial
- [Wilder Delights](https://modrinth.com/mod/wilder-delights): easy → partial
- [-FakePlayer-](https://modrinth.com/mod/fakeplayer-jfyx2025): hard → partial
- [[FOER] FishOnMC Extras R](https://modrinth.com/mod/fishonmc-extras-r): hard → partial
- [MCCI Compact Fishing Message](https://modrinth.com/mod/mcci-compact-fishing-message): hard → easy
- [Flashback Essentials Compatibility](https://modrinth.com/mod/flashback-essentials-compatibility): easy → partial
- [ChromaAnvils](https://modrinth.com/mod/chromaanvils): easy → partial
- [MineboxAdditions](https://modrinth.com/mod/mineboxadditions): partial → hard
- [Hex](https://modrinth.com/mod/hex): hard → easy
- [Better Snowball](https://modrinth.com/mod/better-snowball): partial → easy
- [Minesweeper In Game](https://modrinth.com/mod/minesweeper-in-game): hard → easy
- [Fixed Levels](https://modrinth.com/mod/fixed-levels): easy → partial
- [Hurl: Throwable Maces](https://modrinth.com/mod/hurl): partial → easy
- [VillagerGPT](https://modrinth.com/mod/villagergpt): partial → easy
- [All In One Apocalipse [AIOA]](https://modrinth.com/mod/aioa): easy → partial
- [Imprint](https://modrinth.com/mod/imprint): hard → easy
- [Close My Screen](https://modrinth.com/mod/close-my-screen): easy → partial
- [EX Pluralis](https://modrinth.com/mod/several-things): hard → easy
- [Vesper's Compatibility Compendium](https://modrinth.com/mod/vescompatcomp): easy → partial
- [NoCapes](https://modrinth.com/mod/nocapes): hard → easy
- [Embers and Icicles](https://modrinth.com/mod/embers-and-icicles): hard → partial
- [Villager PLUS](https://modrinth.com/mod/villager-plus): partial → easy
- [HighTide's Hypixel SkyBlock Commands](https://modrinth.com/mod/htsbcommands): hard → partial
- [Wallet](https://modrinth.com/mod/wallet): easy → partial
- [Block Previewer](https://modrinth.com/mod/blocks-previewer): hard → partial
- [EasyNPC x FTB Quests Compat](https://modrinth.com/mod/easynpc-x-ftb-quests-compat): easy → partial
- [Toggle Visualize](https://modrinth.com/mod/toggle-visualize): partial → easy
- [Mo' Glowstone](https://modrinth.com/mod/mo-glowstone): easy → partial
- [Better Camera](https://modrinth.com/mod/better-camera): hard → easy
- [Snitch Mod](https://modrinth.com/mod/snitch-mod): hard → easy
- [DebugGUIScale](https://modrinth.com/mod/debugguiscale): easy → partial
- [Melodix Music Player](https://modrinth.com/mod/imac2007-music-player): hard → partial
- [Quick Resource Pack](https://modrinth.com/mod/quick-resource-pack): hard → easy
- [HB's Foundation](https://modrinth.com/mod/hbs-foundation): hard → partial
- [PatPatFix](https://modrinth.com/mod/patpatfix): easy → partial
- [Dirigo](https://modrinth.com/mod/dirigo): easy → partial
- [Real Filing Reborn](https://modrinth.com/mod/real-filing-reborn-cabinet-based-item-storage): easy → partial
- [MarvelOres](https://modrinth.com/mod/marvelores): partial → easy
- [Ectoluminescence](https://modrinth.com/mod/ectoluminescence): hard → partial
- [Charm of Undying: Reborn](https://modrinth.com/mod/charm-of-undying-reborn): easy → partial
- [EasyFind](https://modrinth.com/mod/easyfind): easy → partial
- [Visual Item Edit](https://modrinth.com/mod/visual-item-edit): easy → partial
- [SitLog](https://modrinth.com/mod/sitlog): hard → partial
- [Assorted Decor](https://modrinth.com/mod/assorted-decor): hard → partial
- [Dimension Follow](https://modrinth.com/mod/dimension-follow): easy → partial
- [Bundle Weight Counter](https://modrinth.com/mod/bundle-weight-counter): hard → easy
- [Floating Damage Indicators](https://modrinth.com/mod/floating-damage-indicators): hard → easy
- [Old Donut SMP Scoreboard](https://modrinth.com/mod/old-donut-smp-scoreboard): hard → easy
- [ZambieLib](https://modrinth.com/mod/zambielib): hard → easy
- [Qualia Carpet Addition](https://modrinth.com/mod/qca): easy → partial
- [Create: Cannon Destroying Block](https://modrinth.com/mod/cannon-destroying-block): easy → partial
- [Metallics](https://modrinth.com/mod/metallics): hard → partial
- [HyperlightDrifta's Mod Menu](https://modrinth.com/mod/hyperlightdriftas-mod-menu): partial → easy
- [More Than A Foxbox](https://modrinth.com/mod/more_than_a_foxbox): partial → easy
- [Treasure Map Coordinates](https://modrinth.com/mod/treasure-map-coordinates): partial → easy
- [Spawning Overhaul](https://modrinth.com/mod/spawning-overhaul): easy → partial
- [Xerca's Tools & Weapons](https://modrinth.com/mod/xercas-tools): partial → easy
- [Elytra-Slot](https://modrinth.com/mod/elytraslot): hard → easy
- [Combat Hitboxes: Players Only](https://modrinth.com/mod/combat-hitboxes-players-only): partial → easy
- [Simple Mod Sync (SMS)](https://modrinth.com/mod/simple-mod-sync): partial → easy
- [Open Parties and Claims: Warfare](https://modrinth.com/mod/open-parties-and-claims-warfare): hard → partial
- [Affogato Core](https://modrinth.com/mod/affogato-core): hard → partial
- [Villager Phrases](https://modrinth.com/mod/villager-phrases): partial → easy
- [Mountools for Axiom](https://modrinth.com/mod/mountools_for_axiom): easy → partial
- [Just Enough Recipe Sharing (JERS)](https://modrinth.com/mod/just-enough-recipe-sharing): easy → partial
- [SugarCane++](https://modrinth.com/mod/sugarcane-plus-plus): partial → easy
- [Archery Things](https://modrinth.com/mod/archery-things): easy → partial
- [Teamviewer](https://modrinth.com/mod/teamviewer): hard → partial
- [Food Overhaul](https://modrinth.com/mod/food-overhaul): easy → partial
- [Da Bomb](https://modrinth.com/mod/da-bomb): partial → easy
- [Archive Downloader](https://modrinth.com/mod/archive-downloader): hard → partial
- [Smart Feeding Troughs](https://modrinth.com/mod/smart-feeding-troughs): easy → partial
- [Blocks Booster](https://modrinth.com/mod/blocks-booster): partial → easy
- [Better Rockets](https://modrinth.com/mod/better-rockets): partial → easy
- [habitable end mod](https://modrinth.com/mod/habitable-end-mod): hard → partial
- [Milk Lib](https://modrinth.com/mod/milk-lib): hard → partial
- [Hide HUD in Third-Person View](https://modrinth.com/mod/hide-hud-third-person): partial → easy
- [TheZenithSword](https://modrinth.com/mod/thezenithsword): hard → partial
- [ClientCommands](https://modrinth.com/mod/clientcommands): hard → partial
- [Real Working Villagers](https://modrinth.com/mod/real-working-villagers): partial → easy
- [Collins Fabric](https://modrinth.com/mod/collins-fabric): easy → partial
- [Replanter Forked](https://modrinth.com/mod/replanterforked): partial → easy
- [Advancement Tracker](https://modrinth.com/mod/advancement-tracker): partial → easy
- [CISTierTagger](https://modrinth.com/mod/cistiertagger): hard → partial
- [The Lead Age](https://modrinth.com/mod/the-lead-age): hard → partial
- [ChattingEnthusiast](https://modrinth.com/mod/chattingenthusiast): hard → easy
- [AE2 Auto Pattern Upload](https://modrinth.com/mod/ae2-auto-pattern-upload): easy → partial
- [Bygone Fortress Plus](https://modrinth.com/mod/bygone-fortress): hard → partial
- [TrulyRandom](https://modrinth.com/mod/trulyrandom): hard → partial
- [Olympus!](https://modrinth.com/mod/olympus): hard → partial
- [Smart NPC [Fabric & Forge & NeoForge]](https://modrinth.com/mod/smart-npc): hard → partial
- [Assorted Tools](https://modrinth.com/mod/assorted-tools): hard → partial
- [JourneyMap Shared Maps](https://modrinth.com/mod/journeymap-shared-maps): easy → partial
- [Tenite's PvP Client](https://modrinth.com/mod/tenites-pvp-client): hard → easy
- [Nopo Mod](https://modrinth.com/mod/nopo-mod): hard → partial
- [ProxySwitcher](https://modrinth.com/mod/proxyswitcher): partial → easy
- [Horses With Chests](https://modrinth.com/mod/horses-with-chests): hard → partial
- [Damage Vignette](https://modrinth.com/mod/zenxarch-damage-vignette): partial → easy
- [Marathon • Better Toggle Sprint](https://modrinth.com/mod/marathon): easy → partial
- [Illegal Building](https://modrinth.com/mod/illegal-building): partial → easy
- [CC: RJ45](https://modrinth.com/mod/ccrj45): hard → partial
- [Sound Visualizer](https://modrinth.com/mod/sound-visualizer): hard → easy
- [Unionized Villagers](https://modrinth.com/mod/unionized-villagers): hard → partial
- [Yori3o's Relics 'n Jewelry](https://modrinth.com/mod/yori3os-relics): hard → partial
- [CubesideMod](https://modrinth.com/mod/cubesidemod): hard → partial
- [[Hypixel] DailyRewards](https://modrinth.com/mod/hypixel-dailyrewards): easy → partial
- [Armor HUD](https://modrinth.com/mod/armor-hud-mod): easy → partial
- [Modern Morph](https://modrinth.com/mod/modern-morph): hard → partial
- [Fabric-Bedrock-Miner](https://modrinth.com/mod/fabric-bedrock-miner): hard → partial
- [Villager Lock](https://modrinth.com/mod/villagerlock): partial → easy
- [The End Update](https://modrinth.com/mod/ritro-the-end-update): hard → partial
- [TorchOK](https://modrinth.com/mod/torchok): easy → partial
- [TitleChanger Next](https://modrinth.com/mod/titlechanger-next): hard → partial
- [ResourcePackExtractor](https://modrinth.com/mod/resourcepackextractor): partial → easy
- [BiggerHotbar](https://modrinth.com/mod/biggerhotbar): partial → easy
- [Fuzzy Autocomplete](https://modrinth.com/mod/fuzzy-autocomplete): hard → partial
- [Build Bugs](https://modrinth.com/mod/build-bugs): easy → partial
- [Void dimension](https://modrinth.com/mod/void-dimension-fabric): hard → partial
- [Archive World Downloader](https://modrinth.com/mod/wdl): hard → partial
- [Gentle Hurt Cam](https://modrinth.com/mod/gentlehurtcam): easy → partial
- [Assorted Tech](https://modrinth.com/mod/assorted-tech): hard → partial
- [SoundboardPlus](https://modrinth.com/mod/soundboardplus): hard → partial
- [styled renaming](https://modrinth.com/mod/styled-renaming): easy → partial
- [Subtitles+](https://modrinth.com/mod/subtitles-plus): partial → easy
- [The True Paxels](https://modrinth.com/mod/thetruepaxels): easy → partial
- [Better Crash Reports](https://modrinth.com/mod/better-crash-reports): hard → partial
- [Legendary Arsenal](https://modrinth.com/mod/legendary-arsenal): partial → easy
- [Expandability](https://modrinth.com/mod/expandability): hard → partial
- [AE2 QoL Client](https://modrinth.com/mod/ae2-qol-client): easy → partial
- [FogBeGone](https://modrinth.com/mod/fogbegone): partial → easy
- [Discount Disable™](https://modrinth.com/mod/discount-disable): hard → easy
- [ae2helpers](https://modrinth.com/mod/ae2helpers): easy → partial
- [SkillExpNotifier](https://modrinth.com/mod/skillexpnotifier): easy → partial
- [Gravestone mod - Graves](https://modrinth.com/mod/gravestone-mod-graves): partial → easy
- [Cullify](https://modrinth.com/mod/cullify): partial → easy
- [CS - Complementary Structures](https://modrinth.com/mod/complementary-structures): hard → easy
- [Fable-Mod](https://modrinth.com/mod/fable-mod): hard → partial
- [Scythes Vanilla Mod](https://modrinth.com/mod/scythes-vanilla): partial → easy
- [Tick Rate Players](https://modrinth.com/mod/tick-rate-players): partial → easy
- [TheMCBrosLib](https://modrinth.com/mod/themcbroslib): partial → easy
- [Manic Miner](https://modrinth.com/mod/manic-miner): hard → easy
- [Health Indicators Port](https://modrinth.com/mod/health-indicators-port): hard → partial
- [Robin's Smithery](https://modrinth.com/mod/smithery): partial → easy
- [TP Command Not Need To Permission(TP无需权限)](https://modrinth.com/mod/tp-command-not-need-to-permission): hard → partial
- [St'ructure Tools Continued (Building Gadget)](https://modrinth.com/mod/structure-tools-continued-building-gadget): hard → partial
- [Gray’s Veins: Customizable Ore Visuals](https://modrinth.com/mod/graysveins): easy → partial
- [Handy Shulker](https://modrinth.com/mod/handy-shulker): partial → easy
- [Combustible Depths](https://modrinth.com/mod/combustible-depths): partial → easy
- [All the Simple Challenges](https://modrinth.com/mod/all-the-simple-challenges): partial → easy
- [Litematica Inventory Highlight](https://modrinth.com/mod/litematica-inventory-highlight): easy → partial
- [SpawnGuard](https://modrinth.com/mod/spawnguard): hard → easy
- [OpenMineMap](https://modrinth.com/mod/openminemap): hard → easy
- [Colorful Anvils Unoffical Port](https://modrinth.com/mod/colorful-anvils-unoffical-port): easy → partial
- [Tech Extensions](https://modrinth.com/mod/tech-extensions): hard → partial
- [Surface Particles](https://modrinth.com/mod/surface-particles): partial → easy
- [HudFabric](https://modrinth.com/mod/hudfabric): hard → easy
- [Computerpc](https://modrinth.com/mod/computerpc): easy → partial
- [Enchanting-Plus+](https://modrinth.com/mod/enchanting-plus-plus): hard → partial
- [Carpet SDK Additon](https://modrinth.com/mod/carpet-sdk-additon): hard → partial
- [Flags That Represent](https://modrinth.com/mod/flags-that-represent): partial → easy
- [Simply Pots](https://modrinth.com/mod/simply-pots): partial → easy
- [Hexxit Gear R](https://modrinth.com/mod/hexxit-gear-r): partial → easy
- [Sophisticated Ping](https://modrinth.com/mod/sophisticatedping): easy → partial
- [StackUpper](https://modrinth.com/mod/stackupper): hard → partial
- [Speed Cap](https://modrinth.com/mod/speed-cap): hard → partial
- [Professional Villagers](https://modrinth.com/mod/professional-villagers): partial → easy
- [Better Shulker Boxes](https://modrinth.com/mod/better-shulker-boxes): hard → easy
- [Immersive Weapons Compatibility Bridge](https://modrinth.com/mod/immersive-weapons-compatibility-bridge): easy → partial
- [CarryBabyAnimals](https://modrinth.com/mod/carrybabyanimals): hard → partial
- [Better Intro](https://modrinth.com/mod/better-intro): easy → partial
- [Dark Title Bar For Minecraft](https://modrinth.com/mod/darktitlebar-forminecraft): easy → partial
- [Do Another Barrel Roll](https://modrinth.com/mod/do-another-barrel-roll): hard → partial
- [Bobber Begone Next](https://modrinth.com/mod/bobber-begone-next): easy → partial
- [Knarfy's Terrible PvP](https://modrinth.com/mod/terrible-pvp): hard → easy
- [Super Factory Manager Retro](https://modrinth.com/mod/super-factory-manager-retro): easy → partial
- [Chat Waypoint](https://modrinth.com/mod/chatwaypoint): easy → partial
- [Double Doors [Fabric] – Lightweight](https://modrinth.com/mod/double-doors-fabric): partial → easy
- [Yet Another Thirst](https://modrinth.com/mod/yet-another-thirst): partial → easy
- [Note This!](https://modrinth.com/mod/note-this): hard → easy
- [Fcitx5 Enhancer](https://modrinth.com/mod/fcitx5-enhancer): hard → partial
- [FPV Freecam](https://modrinth.com/mod/fpv-freecam): hard → easy
- [Auto Login](https://modrinth.com/mod/auto-login): partial → easy
- [Ji Zoom Cinematic](https://modrinth.com/mod/ji-zoom-cinematic): hard → easy
- [Giant Tree](https://modrinth.com/mod/giant-tree): partial → easy
- [AntiFreecam-evolved](https://modrinth.com/mod/antifreecam-evolved): hard → easy
- [Better Equipment Smithing](https://modrinth.com/mod/better-equipment-smithing): partial → easy
- [Embellish Chat](https://modrinth.com/mod/embellish-chat): hard → partial
- [Graceful Packets](https://modrinth.com/mod/graceful-packets): partial → easy
- [Sit and Lay](https://modrinth.com/mod/sit-and-lay): hard → easy
- [Bind Quit](https://modrinth.com/mod/bindquit): partial → easy
- [Mo' Glowstone Lamps](https://modrinth.com/mod/mo-glowstone-lamps): easy → partial
- [Auto Torch](https://modrinth.com/mod/auto-torch-skr): hard → partial
- [Wandering Wildlife](https://modrinth.com/mod/wandering-wildlife): partial → easy
- [Player Statues](https://modrinth.com/mod/player-statues): hard → partial
- [Resource Pack Menu (RPM)](https://modrinth.com/mod/resource-pack-menu-rpm): hard → easy
- [Donut Orders](https://modrinth.com/mod/donut-order): partial → easy
- [Tiny Pipes](https://modrinth.com/mod/tiny-pipes): hard → partial
- [International Food - A Farmer's Delight Addon](https://modrinth.com/mod/international-food): easy → partial
- [Crash Guard: Client Recovery](https://modrinth.com/mod/crash-guard-client-recovery): partial → easy
- [Essential Localizer](https://modrinth.com/mod/essential-ru): easy → partial
- [Scalable](https://modrinth.com/mod/downloadableduck-scalable): easy → partial
- [Watdad](https://modrinth.com/mod/watdad): easy → partial
- [Allium](https://modrinth.com/mod/allium): easy → partial
- [[BSL] Better Server List](https://modrinth.com/mod/better-server-list): hard → partial
- [Modular Drones](https://modrinth.com/mod/modular-drones): hard → partial
- [Heavy Spear](https://modrinth.com/mod/heavy-spear-lying-ice): partial → easy
- [Skyblock Simple Chat](https://modrinth.com/mod/skyblocksimplechat): partial → easy
- [SignTastic](https://modrinth.com/mod/signtastic): hard → partial
- [Extrabiomes](https://modrinth.com/mod/extrabiome): hard → partial
- [MineChromium](https://modrinth.com/mod/minechromium): hard → partial
- [Secure Trade](https://modrinth.com/mod/secure-trade): easy → partial
- [Noob's Container Searcher](https://modrinth.com/mod/noobs-container-searcher): hard → partial
- [Cores](https://modrinth.com/mod/cores): hard → partial
- [Border Limit Xaero's](https://modrinth.com/mod/border-limit-xaeros): hard → partial
- [Autototem](https://modrinth.com/mod/auto-totem): partial → easy
- [Tiny Multiblock Lib](https://modrinth.com/mod/tiny-multiblock-lib): hard → partial
- [Create Train Track Updated](https://modrinth.com/mod/create-train-track-updated): easy → partial
- [Eating Animation (Updated)](https://modrinth.com/mod/eating-animation-updated): partial → easy
- [CMD + Delete](https://modrinth.com/mod/cmd-delete): partial → easy
- [Adaptive Slot Cursor](https://modrinth.com/mod/adaptive-slot-cursor): partial → easy
- [Tool Trinkets](https://modrinth.com/mod/tool_trinkets): easy → partial
- [Simple Locks](https://modrinth.com/mod/simple-locks): hard → easy
- [MacroFactory](https://modrinth.com/mod/macrofactory): easy → partial
- [Stellaris Extra](https://modrinth.com/mod/stellaris-extra): easy → partial
- [Spyglass Only HUD](https://modrinth.com/mod/spyglass-only-hud): hard → easy
- [FriendLink](https://modrinth.com/mod/friendlink): partial → hard
- [No Scaffolding Down](https://modrinth.com/mod/no-scaffolding-down): hard → partial
- [Drops Backport](https://modrinth.com/mod/drops-backport): hard → partial
- [hypixel skyblock npc and items translate](https://modrinth.com/mod/hypixel-npc-and-items-translate): hard → easy
- [Slime Buckets](https://modrinth.com/mod/slime-buckets): easy → partial
- [ShulkerBoxUtils](https://modrinth.com/mod/shulkerboxutils): easy → partial
- [Archetypes: RPG Classes & Skill Trees](https://modrinth.com/mod/archetypes): hard → partial
- [EarlyToBed](https://modrinth.com/mod/earlytobed): partial → easy
- [viafabricplus-bedrock](https://modrinth.com/mod/viafabricplus-bedrock): hard → partial
- [Cinematic Cookery](https://modrinth.com/mod/cinematic-cookery): easy → partial
- [Dynamitez](https://modrinth.com/mod/throwabletnt): partial → easy
- [Wool Buttons](https://modrinth.com/mod/wool-buttons): partial → easy
- [Phonon](https://modrinth.com/mod/phonon): partial → easy
- [Just Block Shapes](https://modrinth.com/mod/just-block-shapes): partial → easy
- [Chowder Express](https://modrinth.com/mod/chowder-express): hard → partial
- [Simple Trash Slot](https://modrinth.com/mod/simple-trash-slot): hard → partial
- [Refined Construction Sticks](https://modrinth.com/mod/refined-construction-sticks): hard → partial
- [TrashSlot Blacklist Addon](https://modrinth.com/mod/trashslot-blacklist): easy → partial
- [MCDR-Command-Suggestion](https://modrinth.com/mod/mcdrcmdsuggest): partial → easy
- [Silana (Vein Miner)](https://modrinth.com/mod/silana): partial → easy
- [BetterExperience](https://modrinth.com/mod/betterexperience): hard → easy
- [Just enough weapons](https://modrinth.com/mod/just-enough-weapons): easy → partial
- [Way Bigger Stacks](https://modrinth.com/mod/way-bigger-stacks): hard → easy
- [Invariable Paintings: Collector's Stockbook](https://modrinth.com/mod/invarpaint-stockbook): easy → partial
- [Sharper Than Steel](https://modrinth.com/mod/sharper-than-steel): hard → partial
- [Easy Enchant](https://modrinth.com/mod/easy-enchant): hard → easy
- [Experience Obliterator](https://modrinth.com/mod/experience-obliterator): partial → easy
- [Realistic Inventory](https://modrinth.com/mod/realistic-inventory): hard → partial
- [FullbrightUtils](https://modrinth.com/mod/fullbrightutils): hard → partial
- [Default Gamemode](https://modrinth.com/mod/default-gamemode): partial → easy
- [Health Indicator +](https://modrinth.com/mod/health-indicator-ygd0ng7s): hard → easy
- [Item Finder](https://modrinth.com/mod/item_finder): hard → partial
- [Critter Mod](https://modrinth.com/mod/critter-mod): hard → partial
- [Tweak Click](https://modrinth.com/mod/tweak-click): easy → hard
- [RandomTeleporter](https://modrinth.com/mod/randomteleporter): partial → easy
- [Mace Roulette Companion](https://modrinth.com/mod/macecompanion): hard → easy
- [Particle Mimicry](https://modrinth.com/mod/particle-mimicry): partial → easy
- [LegendWatch](https://modrinth.com/mod/legendwatch): hard → easy
- [No More Potion Particles](https://modrinth.com/mod/no-more-potion-particles): partial → easy
- [Zombification](https://modrinth.com/mod/zombification): hard → partial
- [OpenLetters](https://modrinth.com/mod/alphaes-letters): partial → easy
- [Item Blocker](https://modrinth.com/mod/item-blocker): hard → partial
- [GanKura](https://modrinth.com/mod/gankura): hard → partial
- [AdvancedAE Addon](https://modrinth.com/mod/advancedae-addon): easy → partial
- [Auto Connect](https://modrinth.com/mod/auto-connect): partial → easy
- [ItaTiers](https://modrinth.com/mod/itatiers): hard → easy
- [Ultimate Compression](https://modrinth.com/mod/ultimate-compression): partial → easy
- [advancedchat-next](https://modrinth.com/mod/advancedchat-next): hard → partial
- [Trashed](https://modrinth.com/mod/trashed): partial → easy
- [ParaMax](https://modrinth.com/mod/paramax): partial → easy
- [Shared Life](https://modrinth.com/mod/gimme-shared-life): partial → easy
- [Pickpocket](https://modrinth.com/mod/pickpocket): partial → easy
- [Camouflage Blocks](https://modrinth.com/mod/camouflage-blocks): partial → easy
- [Health Vignette](https://modrinth.com/mod/healthvignette): easy → partial
- [Dirt Deco](https://modrinth.com/mod/dirt-deco): partial → easy
- [Tilted](https://modrinth.com/mod/tilted): hard → easy
- [Emote](https://modrinth.com/mod/emote): hard → partial
- [Chisel 3](https://modrinth.com/mod/chisel-3): hard → error
- [Everything Japanese](https://modrinth.com/mod/everything-japanese): hard → partial
- [Audio Hotkeys](https://modrinth.com/mod/audio-hotkeys): easy → partial
- [Spotifier](https://modrinth.com/mod/spotifier): hard → partial
- [Plasmo Voice Messages](https://modrinth.com/mod/plasmo-voice-messages): easy → partial
- [Flat Items](https://modrinth.com/mod/flat-items): hard → easy
- [ReBuilder](https://modrinth.com/mod/rebuilder): hard → partial
- [Visual Villager Trade Edit](https://modrinth.com/mod/visual-villager-trade-edit): partial → easy
- [Radial Offhand](https://modrinth.com/mod/radial-offhand): partial → easy
- [Jesus' Totem](https://modrinth.com/mod/godly-totem): hard → partial
- [DAG Mod](https://modrinth.com/mod/dag-mod): hard → partial
- [Show Me Your Ponies!](https://modrinth.com/mod/show-me-your-ponies): easy → partial
- [Tools, Armor and Shields](https://modrinth.com/mod/tools-armor-and-shields): hard → easy
- [Annoying Stuff Remover](https://modrinth.com/mod/annoying-stuff-remover): hard → partial
- [Resourceful Bees](https://modrinth.com/mod/resourceful-bees): hard → partial
- [Tread Lightly](https://modrinth.com/mod/tread-lightly-aspctt): partial → easy
- [Herbcraft_Cuisine|百草可食：膳房分册](https://modrinth.com/mod/herbcraft_cuisine): easy → partial
- [Zombies Utils](https://modrinth.com/mod/zombies-utils): hard → partial
- [LibAnalog](https://modrinth.com/mod/libanalog): partial → easy
- [Guaranteed Profit](https://modrinth.com/mod/guaranteed-profit): hard → easy
- [Virtual Motion Capture for Minecraft](https://modrinth.com/mod/virtual-motion-capture-for-minecraft): easy → partial
- [RemoveAmbientFOV](https://modrinth.com/mod/removeambientfov): easy → partial
- [Mumble Link (Fabric)](https://modrinth.com/mod/mumble-link-fabric): easy → partial
- [We Get it You Vape](https://modrinth.com/mod/wgiyv): easy → partial
- [Steam 'n' Rails Fly](https://modrinth.com/mod/steam-n-rails-fly): hard → partial
- [AutoReplants](https://modrinth.com/mod/autoreplants): partial → easy
- [MysticalMissingItems](https://modrinth.com/mod/mysticalmissingitems): easy → partial
- [Hammers and Excavators Miners dream](https://modrinth.com/mod/hammers-and-excavators-miners-dream): hard → easy
- [SimpleRepair](https://modrinth.com/mod/simplerepair): easy → partial
- [CraftyAI](https://modrinth.com/mod/craftyai): partial → easy
- [More Capes](https://modrinth.com/mod/more-capes): partial → hard
- [XtremeUtilities](https://modrinth.com/mod/xtremeutilities): partial → easy
- [DodoSpyglass [Spyglass Curios Compat]](https://modrinth.com/mod/dodospyglass-spyglass-curios-compat): easy → partial
- [Skyblock Translator](https://modrinth.com/mod/skyblock-translator): hard → easy
- [Simple Grinder](https://modrinth.com/mod/simplegrinder): partial → easy
- [Builder's Shulkers](https://modrinth.com/mod/builders-shulkers): hard → partial
- [Globalization](https://modrinth.com/mod/globalization): easy → partial
- [Energized Power - Regions Unexplored](https://modrinth.com/mod/energized-power-ru): easy → partial
- [Friend Api](https://modrinth.com/mod/friend-api): easy → partial
- [TR PVP TierTagger](https://modrinth.com/mod/trtierlisttiertagger): hard → easy
- [Ruined Dappled Forest](https://modrinth.com/mod/ruined-dappled-forest): partial → easy
- [Yet Another Bingo - Team Chest](https://modrinth.com/mod/yab-teamchest): easy → partial
- [CritTweaks](https://modrinth.com/mod/crittweaks): partial → easy
- [SkyFall for Hypixel Skyblock](https://modrinth.com/mod/skyfall): hard → partial
- [FancyIceCream](https://modrinth.com/mod/fancyicecream): partial → easy
- [Meticulous](https://modrinth.com/mod/meticulous): easy → partial
- [Pride Update](https://modrinth.com/mod/pride-update): partial → easy
- [Registry Blocker](https://modrinth.com/mod/registry-blocker): easy → hard
- [RinLib](https://modrinth.com/mod/rinlib): partial → easy
- [CTMLib](https://modrinth.com/mod/ctmlib): hard → partial
- [BetterF3 - Spark Module](https://modrinth.com/mod/betterf3-spark-module): easy → partial
- [Smore'd](https://modrinth.com/mod/smored): can't port (license) → easy
- [Fluid Pipes](https://modrinth.com/mod/fluidpipes): partial → easy
- [Endless Stacks](https://modrinth.com/mod/endless-stacks): hard → partial
- [MeeCreeps](https://modrinth.com/mod/meecreeps): hard → partial
- [Herbcraft_Alchemy|百草可食：炼金分册](https://modrinth.com/mod/herbcraft_alchemy): hard → partial
- [Fancy Notify | Better Toasts](https://modrinth.com/mod/fancy-notify): hard → partial
- [MCA Reborn x Easy Villagers Compat](https://modrinth.com/mod/mca-reborn-x-easy-villagers-compat): easy → partial
- [Villager Inventory Viewer](https://modrinth.com/mod/villagerviewer): partial → easy
- [splashwrap](https://modrinth.com/mod/splashwrap): partial → easy
- [Refined Fluid Substitution](https://modrinth.com/mod/refined-fluid-substitution): easy → partial
- [Kaf HUD](https://modrinth.com/mod/kaf-hud): easy → partial
- [RecursiveAE2PatternProvider](https://modrinth.com/mod/recursiveae2patternprovider): easy → partial
- [Invasion-Mod (Fork)](https://modrinth.com/mod/invasion-mod-unofficial): hard → partial
- [Lumina](https://modrinth.com/mod/lumina-fullbright): easy → partial
- [Litematica Backup](https://modrinth.com/mod/litematica-backup): hard → partial
- [The Little Guys](https://modrinth.com/mod/the-little-guys): partial → easy
- [Atomics Client](https://modrinth.com/mod/atomics-client): hard → partial
- [Iron Jetpacks Refabricated](https://modrinth.com/mod/iron-jetpacks-refabricated): hard → partial
- [Iron Tanks](https://modrinth.com/mod/iron-tanks): easy → partial
- [Ent's Flags](https://modrinth.com/mod/ents-flags): hard → easy
- [Nora's Rail Optimization](https://modrinth.com/mod/nora-rail-optimization): partial → easy
- [speraim](https://modrinth.com/mod/speraim): partial → easy
- [Bring Blocking Back](https://modrinth.com/mod/bring-blocking-back): hard → easy
- [Universal Settings](https://modrinth.com/mod/universal-settings): partial → hard
- [OmniCompass](https://modrinth.com/mod/omnicompass): partial → easy
- [MoeMusic](https://modrinth.com/mod/moemusic): hard → partial
- [ClickThrough Forge](https://modrinth.com/mod/clickthrough-forge): partial → easy
- [Meret](https://modrinth.com/mod/meret): easy → partial
- [customfence](https://modrinth.com/mod/customfence): partial → easy
- [Artemis' Thin Logs](https://modrinth.com/mod/artemis-thin-logs): hard → partial
- [Arrow pointers](https://modrinth.com/mod/arrow-pointers): hard → easy
- [Ignition](https://modrinth.com/mod/ignition): partial → easy
- [ForceExitOnShutdown](https://modrinth.com/mod/forceexitonshutdown): hard → partial
- [Cannibal's Delight](https://modrinth.com/mod/cannibalsdelight): easy → partial
- [Configurable LabPBR Player Armor](https://modrinth.com/mod/configurable-labpbr-player-armor): easy → partial
- [Experience Skills](https://modrinth.com/mod/experience-skills): hard → partial
- [Jungdab's Turrets](https://modrinth.com/mod/jungdabs-turrets): easy → partial
- [No Hat For Da Ground](https://modrinth.com/mod/no-hat-for-da-ground): hard → partial
- [No Structure Overlap](https://modrinth.com/mod/no-structure-overlap): partial → easy
- [Team Heart Color](https://modrinth.com/mod/team-heart-color): partial → easy
- [BingoSplashCommunity](https://modrinth.com/mod/bingosplashcommunity): hard → partial
- [Notches Currency](https://modrinth.com/mod/notches-currency): hard → partial
- [Message Encryption](https://modrinth.com/mod/message-encryption): partial → hard
- [Modest flint overhaul](https://modrinth.com/mod/modest-flint-overhaul): hard → partial
- [Create: Polyphony](https://modrinth.com/mod/createpolyphony): easy → partial
- [Quick Info Panel](https://modrinth.com/mod/quick-info-panel): partial → easy
- [More Concretes](https://modrinth.com/mod/more-c): easy → error
- [Happy Ghast Improvements](https://modrinth.com/mod/happyghastimprovements): easy → partial
- [Beyond and More](https://modrinth.com/mod/beyond-and-more): hard → error
- [OnTime](https://modrinth.com/mod/ontime): hard → partial
- [Inventory Slots](https://modrinth.com/mod/inventory-slots): hard → easy
- [Bouquet](https://modrinth.com/mod/bouquet): hard → partial
- [Block Beams](https://modrinth.com/mod/block-beams): easy → partial
- [Screenshot Manager Enhanced](https://modrinth.com/mod/screenshot-manager-enhanced): hard → easy
- [Create Fly: Deco (Unofficial Port)](https://modrinth.com/mod/create-fly-deco): easy → partial
- [Scroll Bindings](https://modrinth.com/mod/scroll-bindings): partial → easy
- [Monster Eggs](https://modrinth.com/mod/monster-eggs): partial → easy
- [Better Glass](https://modrinth.com/mod/petbyte-better-glass): partial → easy
- [Horsing Around](https://modrinth.com/mod/horsing-around): partial → easy
- [Flashback Recording Indicator](https://modrinth.com/mod/flashback-recording-indicator): easy → partial
- [AmaTweaks](https://modrinth.com/mod/amatweaks): hard → partial
- [Pixel Carpet](https://modrinth.com/mod/pixel-carpet): hard → partial
- [Focus Revolution](https://modrinth.com/mod/focus-revolution): easy → partial
- [DevAuth Neo](https://modrinth.com/mod/dev-auth-neo): hard → partial
- [Expansion Cores](https://modrinth.com/mod/expansion-cores): easy → partial
- [JUST SHOW ME MY MAP!](https://modrinth.com/mod/jsmmm): partial → easy
- [Expanded Brewery](https://modrinth.com/mod/expandedbrewery): hard → easy
- [Just Tiers](https://modrinth.com/mod/just-tiers): hard → partial
- [LinguaChat](https://modrinth.com/mod/linguachat): easy → partial
- [Villager Trading Helper](https://modrinth.com/mod/villager-trading-helper): partial → easy
- [MineVegas Casino](https://modrinth.com/mod/minevegas-casino): hard → easy
- [Skyblock Ultima Tools](https://modrinth.com/mod/skyblock-ultima-tools): easy → partial
- [Better Harvest Levels](https://modrinth.com/mod/better-harvest-levels): easy → partial
- [Bodycam](https://modrinth.com/mod/bodycam-mod): hard → partial
- [shadertranslator_Chinese](https://modrinth.com/mod/shadertranslator_chinese): easy → partial
- [Warudo Downloader](https://modrinth.com/mod/warudo-downloader): hard → partial
- [Momentum for Automobility: Unofficial Port](https://modrinth.com/mod/momentum-for-automobility-unofficial-port): easy → partial
- [Pack Branding](https://modrinth.com/mod/packbranding): hard → easy
- [Unsettling](https://modrinth.com/mod/unsettling): hard → easy
- [Trails - Paw Prints and Particles](https://modrinth.com/mod/pawtrails): hard → easy
- [Shader Profiles](https://modrinth.com/mod/shader-profiles): easy → partial
- [Better Material Lists](https://modrinth.com/mod/better-material-lists): easy → partial
- [SuperPickaxe](https://modrinth.com/mod/superpickaxemod): partial → easy
- [oraclium](https://modrinth.com/mod/oraclium): hard → partial
- [Fishing Indicators](https://modrinth.com/mod/fishing-indicators): easy → partial
- [SprintFix](https://modrinth.com/mod/sprintfix): hard → partial
- [Advantimations [Animation Cancelling]](https://modrinth.com/mod/advantimations): hard → partial
- [HotSwap](https://modrinth.com/mod/hotswap): easy → partial
- [Roomopolis](https://modrinth.com/mod/roomopolis): hard → partial
- [Ranged Wireless Redstone](https://modrinth.com/mod/ranged-wireless-redstone): easy → partial
- [[SWG] Simple Waystones Groups](https://modrinth.com/mod/swg-simple-waystones-groups): easy → partial
- [Player Stats](https://modrinth.com/mod/player_stats): hard → easy
- [CC - Complementary Core](https://modrinth.com/mod/cc-complementary-core): partial → easy
- [自动化时代 AutomationEra](https://modrinth.com/mod/automationera): hard → partial
- [Arsenal+](https://modrinth.com/mod/arsenal-plus): hard → partial
- [Simple Resourcepack Downloader](https://modrinth.com/mod/simple-resourcepack-downloader): partial → easy
- [Coupons](https://modrinth.com/mod/coupons): partial → easy
- [Simple Compass](https://modrinth.com/mod/simple-compass): easy → partial
- [MprisCustomHud](https://modrinth.com/mod/mpriscustomhud): easy → partial
- [Animated GUI](https://modrinth.com/mod/animated-gui): partial → easy
- [Horse Powered](https://modrinth.com/mod/horse-powered): hard → partial
- [Distance Travel](https://modrinth.com/mod/distance-travel): easy → partial
- [Isle of Berk: Fabric Port](https://modrinth.com/mod/isle-of-berk-fabric-port): hard → partial
- [AhhPvP](https://modrinth.com/mod/ahh-pvp): hard → partial
- [Voxy ReplayMod Compat](https://modrinth.com/mod/voxy-replaymod-compat): easy → partial
- [ConfigLib TXF](https://modrinth.com/mod/configlib-txf): hard → easy
- [RobloxSafechat](https://modrinth.com/mod/robloxsafechat): hard → easy
- [Transparent Window](https://modrinth.com/mod/transparent-window): hard → partial
- [StrippingToggle](https://modrinth.com/mod/strippingtoggle): partial → easy
- [Simple Voice Chat Better Groups](https://modrinth.com/mod/simple-voice-chat-better-groups): easy → partial
- [Hilt](https://modrinth.com/mod/hilt): hard → partial
- [Simple Traveler Packs](https://modrinth.com/mod/simple-traveler-packs): easy → partial
- [Cloud Save Manager](https://modrinth.com/mod/cloud-save-manager): hard → partial
- [TheElementGuy's More Metals and Ores](https://modrinth.com/mod/theelementguys-more-metals): easy → partial
- [Item Use Delay Fixer](https://modrinth.com/mod/item-use-delay-fixer): hard → partial
- [Ancient Creature](https://modrinth.com/mod/ancient-creature): hard → partial
- [BreakTheMod](https://modrinth.com/mod/breakthemod): easy → partial
- [Mod Menu for Neoforge](https://modrinth.com/mod/mod-menu-for-neoforge): hard → partial
- [Absolut Revive](https://modrinth.com/mod/absolut-revive): partial → easy
- [Pale](https://modrinth.com/mod/pale-mod): partial → easy
- [Revive Through Grass! [PlayerRevive add-on]](https://modrinth.com/mod/revive-through-grass): easy → partial
- [ShadowTrace](https://modrinth.com/mod/shadowtrace): easy → partial
- [Ticket of Eternal Keep](https://modrinth.com/mod/ticket-of-eternal-keep): partial → easy
- [PartialIdAutocomplete](https://modrinth.com/mod/partialidautocomplete): hard → partial
- [Persistent Chat](https://modrinth.com/mod/persistent-chat): hard → easy
- [Insoluble Concrete](https://modrinth.com/mod/insoluble-concrete): hard → partial
- [Solid Bar](https://modrinth.com/mod/solid-bar): easy → partial
- [Grid Inventory](https://modrinth.com/mod/gridinventory): hard → easy
- [Persistent Options](https://modrinth.com/mod/persistent-options): easy → partial
- [Even Better Moon and Sun](https://modrinth.com/mod/even-better-moon-sun): partial → easy
- [Blindspot](https://modrinth.com/mod/blindspot): hard → partial
- [SenseESP](https://modrinth.com/mod/senseesp): partial → easy
- [Vwoops](https://modrinth.com/mod/vwoops): easy → partial
- [Inventory Plus](https://modrinth.com/mod/inventory-plus-trevlar): hard → partial
- [Gales&Storms](https://modrinth.com/mod/galesandstorms): hard → partial
- [Carpet PRY Addition](https://modrinth.com/mod/carpet-pry-addition): hard → partial
- [Fiw Custom Items](https://modrinth.com/mod/fiw-custom-items): partial → easy
- [Bulk Villager Trading](https://modrinth.com/mod/bulk-trade): hard → partial
- [ProtocolExtension](https://modrinth.com/mod/protocolextension): hard → partial
- [Music player](https://modrinth.com/mod/music_player): partial → easy
- [Salt's Inventory Update](https://modrinth.com/mod/salts-inventory-update): hard → partial
- [Graveless](https://modrinth.com/mod/graveless): hard → partial
- [Combat Numbers](https://modrinth.com/mod/combat-numbers): partial → easy
- [Immersive Tree Chop](https://modrinth.com/mod/immersive-tree-chop): hard → partial
- [⛏️ Pickaxe game](https://modrinth.com/mod/pickaxe-mod): hard → easy
- [DayZ Inventory](https://modrinth.com/mod/dayz-inventory): partial → easy
- [MenuTune](https://modrinth.com/mod/menutune): partial → easy
- [Modern Foundry](https://modrinth.com/mod/modern-foundry): hard → partial
- [Beacon Waypoints](https://modrinth.com/mod/beacon-waypoints): easy → partial
- [Distant Decorations](https://modrinth.com/mod/distant-decorations): partial → easy
- [InvSee](https://modrinth.com/mod/invsee): partial → easy
- [Advanced Classroom Furniture](https://modrinth.com/mod/advanced-classroom-furniture): partial → easy
- [Grid World Generator](https://modrinth.com/mod/gwg): hard → partial
- [AllMusic_Lyrics](https://modrinth.com/mod/allmusic_lyrics): easy → partial
- [ Server Friendly Looting](https://modrinth.com/mod/server-friendly-looting): partial → easy
- [Better Combat Disabler](https://modrinth.com/mod/better-combat-disabler): easy → partial
- [Disc Jockey Plus](https://modrinth.com/mod/disc-jockey-plus): partial → easy
- [CC: Tweaked Unicode Support](https://modrinth.com/mod/cc-tweaked-unicode-support): easy → partial
- [Cloth Cloaks](https://modrinth.com/mod/cloth-cloaks): hard → easy
- [Better Lore](https://modrinth.com/mod/better-lore): hard → partial
- [Colored Nether Portals](https://modrinth.com/mod/colored-nether-portals): hard → easy
- [Custom Music Disc](https://modrinth.com/mod/custom-music-disc-cmd): partial → easy
- [SneakSprint Toggle](https://modrinth.com/mod/sneaksprint-toggle): partial → easy
- [JAOPCA Extras](https://modrinth.com/mod/jaopca-extras): easy → partial
- [Better Worlds - Map Finder](https://modrinth.com/mod/world): hard → partial
- [Better Villager Trades](https://modrinth.com/mod/villager-coin): partial → easy
- [Mob Locator](https://modrinth.com/mod/mob-locator): hard → partial
- [Fireball Predictor](https://modrinth.com/mod/fireball-predictor): hard → partial
- [No Stack Limit](https://modrinth.com/mod/no-stack-limit): hard → easy
- [Backup (Straw) Beds](https://modrinth.com/mod/backup-straw-beds): partial → easy
- [shulker_plus](https://modrinth.com/mod/shulker_plus): hard → easy
- [Fertile Grounds](https://modrinth.com/mod/fertile-grounds): partial → easy
- [Resource Pack Profiles](https://modrinth.com/mod/resource-pack-profiles): hard → partial
- [Minescript HUD Addon](https://modrinth.com/mod/minescript-hud-addon): easy → partial
- [Resource Tree](https://modrinth.com/mod/resource-tree-mod): hard → partial
- [Better Carpet Bots](https://modrinth.com/mod/better-carpet-bots): easy → partial
- [Smart Trading](https://modrinth.com/mod/smart-trading): partial → easy
- [better brightness setup](https://modrinth.com/mod/better-brightness-setup): easy → partial
- [Pumpkin Spice Latte](https://modrinth.com/mod/pumpkin-spice-latte): easy → partial
- [LTB](https://modrinth.com/mod/ltb): partial → easy
- [InventoryWizard](https://modrinth.com/mod/inventorywizard): partial → easy
- [Probability Pattern](https://modrinth.com/mod/probability-pattern): easy → partial
- [Let it Snow](https://modrinth.com/mod/permasnow): partial → easy
- [MoreTrees](https://modrinth.com/mod/moretrees): partial → easy
- [Friendly rabbits](https://modrinth.com/mod/friendly-rabbits): partial → easy
- [Logic Gate](https://modrinth.com/mod/logic-gate): partial → easy
- [LaserBlade-Tools](https://modrinth.com/mod/laserblade-tools): hard → easy
- [Infinite Potion Drinking](https://modrinth.com/mod/infinitepotiondrinking): partial → easy
- [Padoru](https://modrinth.com/mod/padoru): partial → easy
- [Yumemigusa](https://modrinth.com/mod/yumemigusa): hard → partial
- [Hangul 한글](https://modrinth.com/mod/hangul): hard → partial
- [Water World - Atolls](https://modrinth.com/mod/water-world-atolls): partial → easy
- [Climbing Claws](https://modrinth.com/mod/climbing-claws): partial → easy
- [Open Quests API](https://modrinth.com/mod/open-quests-api): easy → partial
- [Visual Creative Tab Editor](https://modrinth.com/mod/visual-creative-tab-editor): hard → easy
- [Mending Armor HUD](https://modrinth.com/mod/mending-armor-hud): easy → partial
- [Rare Fish Finder](https://modrinth.com/mod/rare-fish-finder): hard → partial
- [OpenPortals](https://modrinth.com/mod/openportals): hard → easy
- [ScheduledTickVisualizer](https://modrinth.com/mod/scheduledtickvisualizer): partial → easy
- [Skull Graves](https://modrinth.com/mod/skull-graves): partial → easy
- [Fullbright No Shading](https://modrinth.com/mod/fullbright-no-shading): partial → easy
- [Helpful Armorers](https://modrinth.com/mod/helpful-armorers): partial → easy
- [Aroma Affect](https://modrinth.com/mod/aroma-affect): hard → partial
- [Locked & Loaded](https://modrinth.com/mod/locked-loaded): hard → partial
- [MCLLM](https://modrinth.com/mod/mcllm): easy → partial
- [Countered's Floating Tree Decay](https://modrinth.com/mod/countereds-floating-tree-decay): easy → partial
- [Shields](https://modrinth.com/mod/shields4betterplay): partial → easy
- [The Witch](https://modrinth.com/mod/the-witch): partial → easy
- [Inventory Tabs Next](https://modrinth.com/mod/inventory-tabs-next): hard → easy
- [Extended Time Potion](https://modrinth.com/mod/extended_time_potion): hard → easy
- [Explosive-Enhancement-plus](https://modrinth.com/mod/explosive-enhancement-plus): partial → easy
- [Boris Lib](https://modrinth.com/mod/boris-lib): hard → partial
- [Coin Banks for Villager Coin](https://modrinth.com/mod/villagercoin-coinbanks): hard → partial
- [Devil May Craft](https://modrinth.com/mod/devil-may-craft): hard → easy
- [Chunkis](https://modrinth.com/mod/chunkis): hard → partial
- [Coin Stacks for Villager Coin](https://modrinth.com/mod/villagercoin-coinstacks): easy → partial
- [BlockTuner_Continue](https://modrinth.com/mod/blocktuner_continue): partial → easy
- [Tunnel & Trench](https://modrinth.com/mod/tunnel-trench): hard → easy
- [Adabranium](https://modrinth.com/mod/adabranium): hard → partial
- [Per Minecart Max Speed Customiser](https://modrinth.com/mod/per-minecart-max-speed-customiser): easy → partial
- [Simple Damage Tint](https://modrinth.com/mod/simpledamagetint): partial → easy
- [Useful Foundation](https://modrinth.com/mod/useful-foundation): easy → partial
- [OBS Recording Monitor](https://modrinth.com/mod/obs-recording-monitor): hard → easy
- [MyConnectionMyChoice](https://modrinth.com/mod/myconnectionmychoice): partial → easy
- [MinersAdvantage](https://modrinth.com/mod/minersadvantage): hard → easy
- [Functional Storage Fabric](https://modrinth.com/mod/functional-storage-fabric): partial → easy
- [Litematica Filter](https://modrinth.com/mod/litematica-filter): easy → partial
- [Headlight](https://modrinth.com/mod/headlight): partial → easy
- [Gnomed](https://modrinth.com/mod/gnomed): partial → easy
- [KoHs Inventory Tweaks](https://modrinth.com/mod/kohs-inv-cursor): hard → partial
- [Better Spectate Player Highlighting](https://modrinth.com/mod/better-spectate-player-highlighting): partial → easy
- [LUMP: Less Ugly Mob Proofing](https://modrinth.com/mod/lump): partial → easy
- [ThisMouth](https://modrinth.com/mod/thismouth): easy → partial
- [Golden Potions](https://modrinth.com/mod/golden-potions): hard → partial
- [Simple Fishing Overhaul](https://modrinth.com/mod/simple-fishing-overhaul): hard → partial
- [Better Litematica Materials List](https://modrinth.com/mod/better-litematica-materials-list): easy → partial
- [Jerry's Mod](https://modrinth.com/mod/jerrys-mod): partial → easy
- [AcousticKey](https://modrinth.com/mod/acoustickey): hard → easy
- [Baby Mob Fix](https://modrinth.com/mod/babymodfix): hard → partial
- [Windblown](https://modrinth.com/mod/windblown): hard → can't port (license)
- [DonutSMP Streamer Tools](https://modrinth.com/mod/donutsmp-streamer-tools): hard → easy
- [Resin Cookie](https://modrinth.com/mod/resin-cookie): hard → partial
- [Mine Prevention](https://modrinth.com/mod/mine-prevention): partial → easy
- [Journey Creative](https://modrinth.com/mod/journey-creative): hard → easy
- [Advancement Multiplier Mod](https://modrinth.com/mod/advancement-multiplier-mod): hard → partial
- [Better Bees](https://modrinth.com/mod/better-bees): hard → partial
- [[WATF]Why Are They Fighting?](https://modrinth.com/mod/watf): partial → easy
- [BTETerraRenderer](https://modrinth.com/mod/bte-terrarenderer): hard → partial
- [Mod Credits](https://modrinth.com/mod/modcredits): easy → partial
- [Tiny Terrors](https://modrinth.com/mod/tiny-terrors): hard → partial
- [EltrasHud](https://modrinth.com/mod/eltrashud): hard → easy
- [MimicWorld](https://modrinth.com/mod/mimicworld): partial → easy
- [Webcommands](https://modrinth.com/mod/webcommands): hard → easy
- [Tiny Item Counters](https://modrinth.com/mod/tiny-item-counters): hard → easy
- [O123456789f](https://modrinth.com/mod/o123456789f): hard → partial
- [NoPotionSwirls](https://modrinth.com/mod/nopotionswirls): easy → partial
- [No More Gap](https://modrinth.com/mod/no-more-gap): hard → partial
- [Better Recipes & Trades for Superflat](https://modrinth.com/mod/better-recipes-for-superflat): partial → easy
- [Bland UI](https://modrinth.com/mod/bland-ui): partial → easy
- [Completed Blocksets](https://modrinth.com/mod/completed-blocksets): partial → easy
- [Sanctum](https://modrinth.com/mod/sanctum): hard → partial
- [Servarium](https://modrinth.com/mod/servarium): hard → partial
- [Evasive Items](https://modrinth.com/mod/evasive-items): partial → easy
- [Visor Holster](https://modrinth.com/mod/visor-holster): easy → partial
- [Sound Awareness](https://modrinth.com/mod/sound-awareness): easy → partial
- [Open In Inventory](https://modrinth.com/mod/open-in-inventory): easy → partial
- [Wildcards](https://modrinth.com/mod/wildcards): hard → partial
- [Links In Chat](https://modrinth.com/mod/links-in-chat): partial → easy
- [OldVisuals](https://modrinth.com/mod/oldvisuals): hard → partial
- [I Have a Crush on a Creeper?!?](https://modrinth.com/mod/creeper-crush): easy → partial
- [Who I Am](https://modrinth.com/mod/whoiam): partial → easy
- [WebDisplay Revived](https://modrinth.com/mod/webdisplay-revived): easy → partial
- [AdvancedFurnaceY](https://modrinth.com/mod/advancedfurnacey): partial → easy
- [SpeedBuildersHelper](https://modrinth.com/mod/speedbuildershelper): hard → easy
- [Explosion Wands](https://modrinth.com/mod/explosion-wands): partial → easy
- [unofficial-tails](https://modrinth.com/mod/unofficial-tails): partial → easy
- [Compressed Wooden Sword](https://modrinth.com/mod/cws_mod): hard → easy
- [Fantasy DNA](https://modrinth.com/mod/fantasy-dna): hard → partial
- [Botanic Magic](https://modrinth.com/mod/botanicmagic): easy → partial
- [Just A Few Pickaxes](https://modrinth.com/mod/a-few-pickaxes): partial → easy
- [New Custom Music Client Side Player](https://modrinth.com/mod/new-custom-music-client-side-player): hard → partial
- [Ravengard Plus](https://modrinth.com/mod/ravengardplus): hard → partial
- [Helg](https://modrinth.com/mod/helg): partial → easy
- [Paperclippy](https://modrinth.com/mod/paperclippy): partial → easy
- [Rich Ore Vein](https://modrinth.com/mod/rich-ore-vein): partial → easy
- [Vein n' Timber](https://modrinth.com/mod/vein-n-timber): hard → easy
- [Ultimate Mob Farms](https://modrinth.com/mod/ultimate-mob-farms): hard → partial
- [Arcane Relics](https://modrinth.com/mod/arcane-relics): easy → partial
- [xaero-world-map-bridge](https://modrinth.com/mod/xaero-world-map-bridge): easy → partial
- [TickTweak](https://modrinth.com/mod/ticktweak): partial → easy
- [RankSpoof](https://modrinth.com/mod/rankspoof): partial → easy
- [InvSearch](https://modrinth.com/mod/itemsearch): easy → partial
- [[AdvancedChatCore] Simply Updated](https://modrinth.com/mod/advancedchatcore-simply-updated): hard → partial
- [SlotKit](https://modrinth.com/mod/slotkit): hard → partial
- [Sable Tool](https://modrinth.com/mod/sable-tool): hard → partial
- [Torrential](https://modrinth.com/mod/torrential): hard → easy
- [Cripple Player](https://modrinth.com/mod/cripple-player): hard → partial
- [Block To Display](https://modrinth.com/mod/block-to-display): partial → easy
- [ThirstWasTaken-UnofficialFabric](https://modrinth.com/mod/thirstwastaken-unofficialfabric): partial → easy
- [Color Pointers](https://modrinth.com/mod/colorpointers): hard → easy
- [Ren'mi](https://modrinth.com/mod/renmi): hard → partial
- [Automated Materials Index (AMI)](https://modrinth.com/mod/automatedmaterialsindex): hard → partial
- [yyz's backpack slot](https://modrinth.com/mod/yyzs-backpack-slot): easy → partial
- [librarianroller](https://modrinth.com/mod/librarianroller): partial → easy
- [Ely4Everyone](https://modrinth.com/mod/ely4everyone): partial → hard
- [Nokia Phone](https://modrinth.com/mod/nokia-phone): partial → easy
- [Vanilla Tooltips](https://modrinth.com/mod/vanilla-tooltips): hard → partial
- [Distant Beacons](https://modrinth.com/mod/distant-beacons): easy → partial
- [Expanden Inventory](https://modrinth.com/mod/expandedinventory): hard → partial
- [PullUp+](https://modrinth.com/mod/pullup-plus): easy → partial
- [Yori3o's Explosives](https://modrinth.com/mod/yori3os-explosives): hard → easy
- [Place on Path (PoP)](https://modrinth.com/mod/placeonpath-pop): easy → partial
- [NhatJS's Enhanced Furniture Mod](https://modrinth.com/mod/nhatjs-ef): partial → easy
- [HoloGui](https://modrinth.com/mod/hologui): hard → partial
- [RPG Enchanting](https://modrinth.com/mod/rpg-enchanting): hard → partial
- [MalisisDoorsReforged](https://modrinth.com/mod/malisisdoorsreforged): hard → easy
- [Voice Chat Mic Indicator](https://modrinth.com/mod/voice-chat-mic-indicator): easy → partial
- [Speech To Text Accessibility](https://modrinth.com/mod/stta): easy → partial
- [Tech Reborn New Upgrades](https://modrinth.com/mod/tech-reborn-new-upgrades): easy → partial
- [Cloud Glass](https://modrinth.com/mod/cloud-glass): partial → easy
- [Hide Armor](https://modrinth.com/mod/hide-armor-nymnux): easy → partial
- [Better Beacon Effects](https://modrinth.com/mod/better-beacon-effects): hard → partial
- [No Invalid Session ID](https://modrinth.com/mod/no-invalid-session-id): hard → easy
- [Adaptivecaps](https://modrinth.com/mod/adaptivecaps): hard → easy
- [WebScreen](https://modrinth.com/mod/webscreen): easy → partial
- [C.I.M.I.H.](https://modrinth.com/mod/cimih): hard → partial
- [Emotify](https://modrinth.com/mod/emotify): hard → partial
- [Numerical HUD](https://modrinth.com/mod/numerical-hud): partial → easy
- [SnakePlayer](https://modrinth.com/mod/snakeplayer): partial → easy
- [iamzombieq](https://modrinth.com/mod/iamzombieq): hard → partial
- [PermaClicker](https://modrinth.com/mod/permaclicker-mod): easy → partial
- [Camera Entity Fade](https://modrinth.com/mod/camera-entity-fade): hard → partial
- [PingOverlay](https://modrinth.com/mod/pingoverlay): partial → easy
- [Soft Foliage](https://modrinth.com/mod/soft-foliage): hard → easy
- [Eat Absolutely Everything](https://modrinth.com/mod/eat-absolutely-everything): hard → easy
- [LitematicaSync](https://modrinth.com/mod/litematicasync): easy → partial
- [ClickGuard](https://modrinth.com/mod/clickguard): partial → easy
- [No Idle Animation](https://modrinth.com/mod/no-idle-animation): hard → easy
- [Gems and Crystals](https://modrinth.com/mod/gems-and-crystals): partial → easy
- [Redstone-chan's Void Dimension](https://modrinth.com/mod/redstone-chans-void-dimension): partial → easy
- [Item Alchemy Expansion](https://modrinth.com/mod/item-alchemy-expansion): hard → partial
- [Torch Optimizer](https://modrinth.com/mod/torch-optimizer): hard → easy
- [Attuned](https://modrinth.com/mod/attuned-mod): partial → easy
- [Click. (Inspired by the film "Hereditary")](https://modrinth.com/mod/click-inspired-by-the-film-hereditary): hard → easy
- [Nether Invader](https://modrinth.com/mod/nether-invader): hard → partial
- [armor insight hub](https://modrinth.com/mod/armor-insight-hub): easy → partial
- [Kral’s Spooky Decors](https://modrinth.com/mod/kral-s-spooky-decors): partial → easy
- [Open Persistence](https://modrinth.com/mod/open-persistence): partial → easy
- [Silent Gear: Shuriken Addon](https://modrinth.com/mod/silentgearaddon_shuriken): easy → partial
- [Dyeable](https://modrinth.com/mod/dyeable): hard → partial
- [Adventurers Cookbook](https://modrinth.com/mod/adventurers-cookbook): hard → easy
- [Create: Restone (link) Funktions and Colored Pixels](https://modrinth.com/mod/create-restone-funktions): hard → partial
- [Aeonis](https://modrinth.com/mod/aeonis): hard → partial
- [Replay Mod Cinematics: Camera Paths for ReForgedPlay](https://modrinth.com/mod/replaymodcinematics): hard → partial
- [Brewing recipes menu & brewing guide](https://modrinth.com/mod/brew-recipes-menu): easy → can't port (license)
- [Cinewolf Autodirector](https://modrinth.com/mod/cinewolf-autodirector): hard → partial
- [Nomen Dubium](https://modrinth.com/mod/nomen-dubium): partial → easy
- [Flingshot - More Than Just a Slingshot](https://modrinth.com/mod/flingshot): partial → easy
- [Booyah!](https://modrinth.com/mod/booyah): hard → partial
- [Carbonfast](https://modrinth.com/mod/carbonfast): hard → partial
- [Dynamic Trims Mod](https://modrinth.com/mod/dynamic-trims-mod): easy → partial
- [You are here](https://modrinth.com/mod/you-are-here): partial → easy
- [Directional Melons](https://modrinth.com/mod/directional_melons): partial → easy
- [Decorative Blocks Rewalked](https://modrinth.com/mod/decorative-blocks-rewalked): partial → easy
- [Universal Config](https://modrinth.com/mod/universal-config): partial → easy
- [pvp-utility-mod](https://modrinth.com/mod/pvp-utility-mod): hard → easy
- [Fast Masa Config UI](https://modrinth.com/mod/fast-masa-configui): hard → partial
- [Advanced Valuables](https://modrinth.com/mod/advanced-valuables): hard → partial
- [Cargo Boats](https://modrinth.com/mod/cargo-boats): hard → easy
- [Conveyors & Automation](https://modrinth.com/mod/conveyors-automation): hard → easy
- [Carpet (Aternos version)](https://modrinth.com/mod/carpet-aternos-version): hard → partial
- [Zombies Utils Core](https://modrinth.com/mod/zombies-utils-core): hard → partial
- [ShockCraft](https://modrinth.com/mod/shockcraft): easy → partial
- [Nolann's Player Health Indicator](https://modrinth.com/mod/nolann-playerhealthindicator): partial → easy
- [Simple Text Chat](https://modrinth.com/mod/simple-text-chat): hard → partial
- [Inventory/Container Search+](https://modrinth.com/mod/inventorysearch): partial → easy
- [WorldStudios World](https://modrinth.com/mod/worldstudios-world): hard → partial
- [Chronos Carpet Addons](https://modrinth.com/mod/chronos-carpet-addons): hard → partial
- [GulliverLite](https://modrinth.com/mod/gulliverlite): hard → easy
- [Enduring Tools](https://modrinth.com/mod/enduring-tools): partial → easy
- [(AI Mod) FBX Player Models](https://modrinth.com/mod/fbx-player-models): easy → partial
- [AmbiClick](https://modrinth.com/mod/ambiclick): hard → partial
- [Annoying Villagers](https://modrinth.com/mod/annoying-villagers): hard → partial
- [Time In A Bottle Charger](https://modrinth.com/mod/time-in-a-bottle-charger): hard → partial
- [Tweelix](https://modrinth.com/mod/tweelix): hard → partial
- [hypixel skyblock storage gui](https://modrinth.com/mod/hypixel-skyblock-storage-gui): partial → easy
- [InvChat](https://modrinth.com/mod/invchat): partial → easy
- [스티브갤 새글 알리미](https://modrinth.com/mod/newpost): easy → partial
- [Cozy Christmas](https://modrinth.com/mod/cozy-christmas): hard → partial
- [Better Update Suppression](https://modrinth.com/mod/better-update-suppression): easy → partial
- [hiirosakura](https://modrinth.com/mod/hiirosakura): hard → partial
- [CommanDeck](https://modrinth.com/mod/commandeck): hard → easy
- [Infinity Nexus Core](https://modrinth.com/mod/infinity-nexus-core): hard → partial
- [Music Player Extended](https://modrinth.com/mod/music-player-extended): hard → partial
- [Archery Gimmicks](https://modrinth.com/mod/archery-gimmicks): hard → partial
- [InfiniteStack](https://modrinth.com/mod/infinitestack): hard → easy
- [Chat Resizer](https://modrinth.com/mod/chat-resizer): partial → easy
- [Mo' Glowstone Plus](https://modrinth.com/mod/mo-glowstone-plus): easy → partial
- [Vanilla Expansion](https://modrinth.com/mod/vanilla-expansion1): hard → partial
- [Gokis](https://modrinth.com/mod/gokis): easy → partial
- [FancyName](https://modrinth.com/mod/fancyname): easy → hard
- [Minecraft Reworked (DesgoldGD's version)](https://modrinth.com/mod/minecraft-reworked-desgoldgds-version): hard → easy
- [Wands of Combat](https://modrinth.com/mod/wandsofcombat): hard → easy
- [NPC Invasion](https://modrinth.com/mod/npc-invasion): partial → easy
- [Miner's Market](https://modrinth.com/mod/miners-market): easy → partial
- [Auto Portal Waypoints](https://modrinth.com/mod/auto-portal-waypoints): easy → partial
- [CraftcloudClient](https://modrinth.com/mod/craftcloudclient): hard → easy
- [UsefulDecor: Interactive Craft](https://modrinth.com/mod/usefuldecor-interactive-craft): partial → easy
- [Blocksmith - Voxel Weapons](https://modrinth.com/mod/blocksmith): hard → easy
- [Advanced Door Bells](https://modrinth.com/mod/advanced-door-bells): easy → partial
- [Dream Equipment / 圆梦装备](https://modrinth.com/mod/dream-equipment-): partial → easy
- [Clear View](https://modrinth.com/mod/clearview-better-visibility): hard → easy
- [Big Bundles](https://modrinth.com/mod/big-bundles): partial → easy
- [Create: Connected (Fly Port)](https://modrinth.com/mod/create-connected-fly-port): hard → partial
- [Galapagos](https://modrinth.com/mod/galapagos): hard → partial
- [Bed Benefits [Fork]](https://modrinth.com/mod/bed-benefits-fork): partial → easy
- [Server List on Pause Screen](https://modrinth.com/mod/server-list-on-pause-screen): partial → easy
- [Section 31](https://modrinth.com/mod/section-31): hard → partial
- [Challenge Hub](https://modrinth.com/mod/challenge-hub): partial → easy
- [npc2](https://modrinth.com/mod/npc2): hard → partial
- [Organize](https://modrinth.com/mod/organize): hard → partial
- [AdvancedChatCore Reforged](https://modrinth.com/mod/advancedchatcore-reforged): hard → partial
- [ModLogs Mod](https://modrinth.com/mod/modlogs-mod): partial → easy
- [World Size Display Continued](https://modrinth.com/mod/world-size-display-continued): hard → partial
- [RulerMod](https://modrinth.com/mod/rulermod): partial → easy
- [PlayerSizeMod](https://modrinth.com/mod/playersizemod): easy → partial
- [Juvenile Preserve](https://modrinth.com/mod/juvenile-preserve): hard → easy
- [Jammy Furniture](https://modrinth.com/mod/jammy-furniture): easy → partial
- [God Mode](https://modrinth.com/mod/god-mode): partial → easy
- [InOr](https://modrinth.com/mod/inor): partial → easy
- [Easy Sort](https://modrinth.com/mod/easy-sort): hard → partial
- [Hotdognald's](https://modrinth.com/mod/hotdognalds): hard → partial
- [REI+](https://modrinth.com/mod/rei-plus): easy → partial
- [Jukebox GUI](https://modrinth.com/mod/jukebox-gui): hard → easy
- [Jobify](https://modrinth.com/mod/jobify): partial → easy
- [OP pickaxes](https://modrinth.com/mod/op-pickaxes): easy → partial
- [Radial Macros](https://modrinth.com/mod/radialmacros): partial → easy
- [Text Placeholder API (Neoforge edition)](https://modrinth.com/mod/tpan): hard → partial
- [Music Regions](https://modrinth.com/mod/music-regions): partial → easy
- [Extended Vanilla Endgame](https://modrinth.com/mod/extended-vanilla-endgame): partial → easy
- [Draw In Books](https://modrinth.com/mod/draw-in-books): partial → easy
- [Custom Cursor](https://modrinth.com/mod/customcursor): hard → easy
- [Eva's Random Placement](https://modrinth.com/mod/evarp): easy → partial
- [Abloom API](https://modrinth.com/mod/abloom-api): hard → easy
- [Dual Stance](https://modrinth.com/mod/dual-stance): partial → easy
- [Return By Death Fabric](https://modrinth.com/mod/return-by-death-fabric): easy → partial
- [VoiceChatModerator](https://modrinth.com/mod/voicechatmoderator): easy → partial
- [Useless Things](https://modrinth.com/mod/uselessthings): partial → easy
- [Nodeworks](https://modrinth.com/mod/nodeworks): hard → partial
- [PianoLib](https://modrinth.com/mod/pianolib): easy → partial
- [Dimensional ItemGate](https://modrinth.com/mod/dimensional-itemgate): easy → partial
- [better orbital strike cannon](https://modrinth.com/mod/better-orbital-strike-cannon): hard → partial
- [CarpetSkyAdditions-Reborn-2](https://modrinth.com/mod/carpetskyadditions-reborn-2): hard → partial
- [Etaerio Eaterie](https://modrinth.com/mod/etaerio-eaterie): hard → partial
- [Durability Alert](https://modrinth.com/mod/durability-alert-azz_9): partial → easy
- [Nocturne Lanterns](https://modrinth.com/mod/nocturne_lanterns): partial → easy
- [NeoVillagers-Lumberjack](https://modrinth.com/mod/neovillagers-lumberjack): partial → easy
- [Easy Drop](https://modrinth.com/mod/easy-drop): hard → partial
- [Night Hunters](https://modrinth.com/mod/night-hunters): partial → easy
- [Munch](https://modrinth.com/mod/munch): partial → easy
- [Emerald Tools n Armor](https://modrinth.com/mod/emerald-tools-n-armor): partial → easy
- [Book Eater](https://modrinth.com/mod/book-eater): partial → easy
- [Muddy World](https://modrinth.com/mod/muddy-world): hard → easy
- [Resource Replicator](https://modrinth.com/mod/resource-replicator): hard → easy
- [Pumps & Pistons](https://modrinth.com/mod/pumps-and-pistons): hard → partial
- [Industrial Elixir](https://modrinth.com/mod/industrial-elixir): hard → partial
- [ToolTip Pro](https://modrinth.com/mod/tooltip-pro): easy → partial
- [HoloInventory Reloaded](https://modrinth.com/mod/holoinventory-reloaded): easy → partial
- [pyke-lib](https://modrinth.com/mod/pyke-lib): partial → easy
- [Skin Wardrobe](https://modrinth.com/mod/skin-wardrobe-mod): hard → easy
- [Felix's rats](https://modrinth.com/mod/felixs-rats): partial → easy
- [Better Selective Combat](https://modrinth.com/mod/better-selective-combat): easy → partial
- [Sniffer period](https://modrinth.com/mod/sniffer-period): partial → easy
- [IMS Bridge](https://modrinth.com/mod/ims-bridge): easy → partial
- [AE2 Pattern Restocker](https://modrinth.com/mod/ae2-pattern-restocker): easy → partial
- [Text Styles](https://modrinth.com/mod/text_styles): partial → easy
- [Custom Login Messages](https://modrinth.com/mod/custom-login-messages): partial → easy
- [Storage Organizer](https://modrinth.com/mod/ae2-organizer): easy → partial
- [Holiday Cosmetics](https://modrinth.com/mod/holiday-cosmetics): easy → hard
- [DougDoug MugMug ModMod](https://modrinth.com/mod/dougdoug-mugmug-modmod): easy → partial
- [Enchantment Preview](https://modrinth.com/mod/enchantment-preview): partial → easy
- [Woodcutter](https://modrinth.com/mod/balancedwoodcutter): partial → easy
- [PermanentSnow](https://modrinth.com/mod/permanentsnow): partial → easy
- [BetterMob](https://modrinth.com/mod/bettermob): easy → partial
- [SimpleScrollToolTips](https://modrinth.com/mod/simplescrolltooltips): partial → easy
- [no berry damage](https://modrinth.com/mod/no-berry-damage): partial → easy
- [Applied History](https://modrinth.com/mod/applied-history): easy → partial
- [Digital Clocks](https://modrinth.com/mod/digitalclocks): partial → easy
- [StreamChatBridge](https://modrinth.com/mod/stream-chat-bridge): hard → easy
- [OmniBuild Wand](https://modrinth.com/mod/omni-build-wand): easy → partial
- [Echoing Sculk Sensors](https://modrinth.com/mod/echoing-sculk-sensors): partial → easy
- [Builder's Paradise](https://modrinth.com/mod/builders-paradise): hard → partial
- [Lockkey](https://modrinth.com/mod/lockkey): partial → easy
- [QoL 27](https://modrinth.com/mod/qol27): partial → easy
- [Ol' Foundry](https://modrinth.com/mod/olfoundry): partial → easy
- [double-doors-lite](https://modrinth.com/mod/double-doors-lite): partial → easy
- [Stallium](https://modrinth.com/mod/stallium): partial → easy
- [Flow Sort](https://modrinth.com/mod/flow-sort): hard → easy
- [Server Performance HUD](https://modrinth.com/mod/server-performance-hud): partial → easy
- [FURC (Fabric/Forge Universal Remote Control)](https://modrinth.com/mod/furc): easy → partial
- [Abnormal Zombies](https://modrinth.com/mod/abnormal-zombies): partial → easy
- [Assorted Appetizers](https://modrinth.com/mod/assorted-appetizers): partial → easy
- [Tier It](https://modrinth.com/mod/tier-it): partial → easy
- [FastMapCodec](https://modrinth.com/mod/fastmapcodec): hard → partial
- [Tupenter](https://modrinth.com/mod/tupenter): hard → partial
- [AST-Tweaks](https://modrinth.com/mod/ast-tweaks): hard → partial
- [Hostile Mob Better Configuration - HMBC](https://modrinth.com/mod/hostile-mob-better-configuration-hmbc): hard → partial
- [Yap Chat](https://modrinth.com/mod/yap-chat): hard → easy
- [Cape Over Elytra](https://modrinth.com/mod/cape-over-elytra): partial → easy
- [Iron Age Furniture](https://modrinth.com/mod/iron-age-furniture): hard → partial
- [BetterDurability[Community]](https://modrinth.com/mod/betterdurabilitycommunity): partial → easy
- [HTSL Reborn](https://modrinth.com/mod/htslreborn): easy → partial
- [No Hidden Advancements](https://modrinth.com/mod/no-hidden-advancements): hard → easy
- [Farseek](https://modrinth.com/mod/farseek): hard → partial
- [Sodium Zoom](https://modrinth.com/mod/sodium-zoom): easy → partial
- [Mossy Biomes](https://modrinth.com/mod/mossy-biomes): partial → easy
- [FlightAssistant Continued](https://modrinth.com/mod/flightassistant-continued): hard → partial
- [Streams](https://modrinth.com/mod/streams): hard → partial
- [Collectable Coins for Villager Coin](https://modrinth.com/mod/villagercoin-collectablecoins): easy → partial
- [MineTranslator](https://modrinth.com/mod/minetranslator): easy → partial
- [Tinker's Continuum](https://modrinth.com/mod/tinkers-continuum): hard → partial
- [Viper Proxy](https://modrinth.com/mod/viperproxy): partial → easy
- [hcapi](https://modrinth.com/mod/hcapi): hard → partial
- [NoBob](https://modrinth.com/mod/nobob): partial → easy
- [U-API](https://modrinth.com/mod/u-api): easy → partial
- [DuraPing](https://modrinth.com/mod/duraping): easy → partial
- [PyFish (python)](https://modrinth.com/mod/pyfish-python): partial → easy
- [Metal Wolf Solid: Wolf Armor & Stand](https://modrinth.com/mod/metal-wolf-solid-wolf-armor): easy → partial
- [Handy Indicator](https://modrinth.com/mod/handy-indicator): hard → partial
- [Old Mob Hit Ranges](https://modrinth.com/mod/old-hit-ranges): hard → partial
- [MCVersionRenamer](https://modrinth.com/mod/mcversionrenamer): hard → partial
- [EasySort](https://modrinth.com/mod/shulkerseasysort): partial → easy
- [PreventBuild](https://modrinth.com/mod/preventbuild): hard → partial
- [JustUtils](https://modrinth.com/mod/justutils): partial → easy
- [Reden Reforged](https://modrinth.com/mod/reden-reforged): hard → partial
- [SimpleChestLocker](https://modrinth.com/mod/simplechestlocker): partial → easy
- [PatPat-everything](https://modrinth.com/mod/patpat-everything): hard → partial
- [Compresso](https://modrinth.com/mod/compresso): easy → partial
- [The Leveling](https://modrinth.com/mod/the-leveling): easy → partial
- [Assorted Building Blocks](https://modrinth.com/mod/assorted-building-blocks): hard → partial
- [Spamton](https://modrinth.com/mod/spamton): partial → easy
- [Gnome](https://modrinth.com/mod/gnome): hard → partial
- [Deeper Delvings](https://modrinth.com/mod/deeper-delvings): hard → partial
- [LibZ Reafabricated](https://modrinth.com/mod/libz-reafabricated): easy → partial
- [Treasure2](https://modrinth.com/mod/treasure2): hard → partial
- [CobClear](https://modrinth.com/mod/cobclear): easy → partial
- [Enamel](https://modrinth.com/mod/enamel): easy → partial
- [Bookkeeping for Villager Coin](https://modrinth.com/mod/villagercoin-bookkeeping): easy → partial
- [Continuum Core](https://modrinth.com/mod/continuum-mantle): hard → partial
- [InSearchOfNames-Book-Writer](https://modrinth.com/mod/insearchofnames-book-writer): easy → partial
- [Malt's Villager Menu](https://modrinth.com/mod/malts-villager-menu): easy → partial
- [LocateMore](https://modrinth.com/mod/locatemore): hard → partial
- [Easy Storage](https://modrinth.com/mod/easy-storage): hard → easy
- [Iskandert's Library](https://modrinth.com/mod/iska-lib): hard → partial
- [DreamersDeluxe [BedWars+]](https://modrinth.com/mod/dreamersdeluxe): easy → partial
- [Gamma Cagadota](https://modrinth.com/mod/gcmod): partial → easy
- [OMWH (On My Way Home)](https://modrinth.com/mod/omwh): hard → easy
- [InvCatalogue](https://modrinth.com/mod/invcatalogue): easy → partial
- [Absolute Furnace](https://modrinth.com/mod/furnace): partial → easy
- [See Your Trajectory!](https://modrinth.com/mod/see-your-trajectory): easy → partial
- [Seasonal: The Wicked Harvest](https://modrinth.com/mod/seasonal-the-wicked-harvest): hard → partial
- [Reload Looping Sound Fix](https://modrinth.com/mod/reloadloopingsoundfix): partial → easy
- [The Useful Tools Mod](https://modrinth.com/mod/theusefultoolsmod): partial → easy
- [VanillaPlus +](https://modrinth.com/mod/vanillaplus-plus): partial → easy
- [Temporal Disjunction](https://modrinth.com/mod/temporaldisjunction): hard → partial
- [Wacky Weaponry](https://modrinth.com/mod/wacky-weaponry): easy → partial
- [Persona 3 Reload Menu](https://modrinth.com/mod/persona-3-reload-menu): hard → partial
- [LazyTrade](https://modrinth.com/mod/lazytrade): partial → easy
- [Sky Is Lava](https://modrinth.com/mod/skyislava): partial → easy
- [Hazardous](https://modrinth.com/mod/hazardous): easy → partial
- [Effigies](https://modrinth.com/mod/effigies): easy → partial
- [Omniscience Awakened](https://modrinth.com/mod/omniscience-awakened): hard → partial
- [Parkour Practice](https://modrinth.com/mod/parkourpractice): hard → partial
- [Trade & Transport](https://modrinth.com/mod/trade-transport): partial → easy
- [Underbloom](https://modrinth.com/mod/underbloom): hard → partial
- [JDT Time Accelerators](https://modrinth.com/mod/jdt-time-accelerators): easy → partial
- [pv-LazoBoombox](https://modrinth.com/mod/lazoboombox): easy → partial
- [RPdepent](https://modrinth.com/mod/rpdepent): easy → partial
- [CrosshairUtils](https://modrinth.com/mod/crosshairutils): easy → partial
- [Name History](https://modrinth.com/mod/namehistory): easy → partial
- [Chat Tabs](https://modrinth.com/mod/mc-chat-tabs): hard → easy
- [LitematicaMatReplace (LMR)](https://modrinth.com/mod/litematicamatreplace-lmr): easy → partial
- [Assembler Matrix Prioritization](https://modrinth.com/mod/assembler-matrix-prioritization): easy → partial
- [ResourcePack to Mod Lib (RPtMLib)](https://modrinth.com/mod/rptmlib): hard → easy
- [FindMe Again](https://modrinth.com/mod/findme-again): partial → easy
- [SimpleCoords](https://modrinth.com/mod/simple-coords): easy → partial
- [VTL TierTagger](https://modrinth.com/mod/vtl-tiertagger): hard → partial
- [Storage Container Labels](https://modrinth.com/mod/storage-container-labels): partial → easy
- [Eat everything](https://modrinth.com/mod/johnseagull-eat-everything): partial → easy
- [SOUL ASCENSION](https://modrinth.com/mod/soul-ascension): easy → partial
- [Dispenser Spear](https://modrinth.com/mod/dispenser-spear): partial → easy
- [No More Ender Pearl Damage](https://modrinth.com/mod/no-more-ender-pearl-damage): partial → easy
- [Ragium](https://modrinth.com/mod/ragium): hard → partial
- [AnvilCraftDogePlus](https://modrinth.com/mod/anvilcraft_doge_plus): hard → partial
- [DeclutterUI](https://modrinth.com/mod/declutterui): hard → partial
- [ClickManaita: Hopperable](https://modrinth.com/mod/clickmanaita-hopperable): hard → partial
- [Herzium](https://modrinth.com/mod/herzium): hard → easy
- [Kibss](https://modrinth.com/mod/kibss): hard → easy
- [Baobab Tree](https://modrinth.com/mod/baobab-tree): hard → partial
- [Villager Self Defense](https://modrinth.com/mod/villager-self-defense): hard → partial
- [AllSee](https://modrinth.com/mod/allsee): partial → easy
- [Lisa (Inspired by the interactive teaser "P.T.")](https://modrinth.com/mod/lisa-inspired-by-the-interactive-teaser-p.t.): hard → easy
- [hudified](https://modrinth.com/mod/hudified): hard → partial
- [Potion of Caring](https://modrinth.com/mod/potion-of-caring): hard → partial
- [Animal Pens Expansion – Alex's Caves](https://modrinth.com/mod/animal-pens-expansion-alexs-caves): easy → partial
- [SPWorlds GPS](https://modrinth.com/mod/spw-gps): partial → easy
- [Gilded Netherite for Fabric](https://modrinth.com/mod/gilded-netherite-for-fabric): partial → easy
- [HeadPulseSSC](https://modrinth.com/mod/headpulsessc): hard → partial
- [eXc Jackpot](https://modrinth.com/mod/exc-jackpot): partial → easy
- [Exploration Reloaded](https://modrinth.com/mod/exploration-reloaded): hard → partial
- [quickly](https://modrinth.com/mod/quickly): hard → easy
- [FPC - FixPlaceContainer](https://modrinth.com/mod/fpc-fixplacecontainer): hard → easy
- [Farming](https://modrinth.com/mod/farming-hsg): easy → partial
- [Craftable Capes ReForge](https://modrinth.com/mod/craftable-capes-reforge): easy → partial
- [InvisibleX](https://modrinth.com/mod/invisiblex): hard → partial
- [HotbarPriorityChanger](https://modrinth.com/mod/hotbarprioritychanger): easy → partial
- [Protomod](https://modrinth.com/mod/protomod): hard → partial
- [Village Lens](https://modrinth.com/mod/village-lens): hard → easy
- [Pancake Mod](https://modrinth.com/mod/pancakemod): hard → easy
- [PublicSkinTotems](https://modrinth.com/mod/publicskintotems): partial → easy
- [BoomTNT](https://modrinth.com/mod/boomtnt): partial → easy
- [Second Chance](https://modrinth.com/mod/second-chance): partial → easy
- [SulfiDish Radio](https://modrinth.com/mod/sulfidishradio): easy → partial
- [Chronoclones](https://modrinth.com/mod/chronoclones): hard → easy
- [Glider](https://modrinth.com/mod/glider-haguu): hard → easy
- [Fancy some client tweaks?](https://modrinth.com/mod/fancy-some-client-tweaks): hard → partial
- [Netherite Anvil & More Enchantments!](https://modrinth.com/mod/netherite-anvil): partial → easy
- [OmniChest](https://modrinth.com/mod/omnichest): partial → easy
- [Flora Expansion](https://modrinth.com/mod/flora-expansion): hard → partial
- [Disappeared](https://modrinth.com/mod/disappeared): hard → partial
- [Recycling Arrow](https://modrinth.com/mod/recycling-arrow): partial → easy
- [Colorful Water](https://modrinth.com/mod/colorful-water): partial → easy
- [Jesus' Intervention Just Arrived  - JIJA](https://modrinth.com/mod/jija): partial → easy
- [HeadFirework-mod](https://modrinth.com/mod/headfirework-mod): partial → easy
- [Server list in pause menu](https://modrinth.com/mod/server-list-in-pause-menu): partial → easy
- [GPU Land](https://modrinth.com/mod/gpuland): hard → partial
- [BetterTimer](https://modrinth.com/mod/bettertimer): partial → easy
- [Build Blueprint Preview](https://modrinth.com/mod/build-blueprint-overlay): hard → partial
- [AttireCraft](https://modrinth.com/mod/attire-craft): partial → easy
- [Redstone Expansion](https://modrinth.com/mod/redstone-expansion): hard → partial
- [Hold For Perspective](https://modrinth.com/mod/hold-perspective): partial → easy
- [Occult Cooking](https://modrinth.com/mod/occult-cooking): easy → partial
- [hud designer](https://modrinth.com/mod/hud-designer): partial → easy
- [Simple Woodcutter](https://modrinth.com/mod/zebatek-simple-woodcutter): easy → partial
- [Dynamic Outlines](https://modrinth.com/mod/dynamic-outlines): hard → partial
- [More Totem](https://modrinth.com/mod/more-totem): partial → easy
- [Iris Shaders FPS Limiter](https://modrinth.com/mod/iris-shaders-fps-limiter): easy → partial
- [Glideplate](https://modrinth.com/mod/glideplate): partial → easy
- [Starlib](https://modrinth.com/mod/starlib): hard → partial
- [Explorer's Ender Chest](https://modrinth.com/mod/explorers-ender-chest): partial → easy
- [Keep Walking](https://modrinth.com/mod/keep-walking): partial → easy
- [soyaTierTagger](https://modrinth.com/mod/soyatiertagger): partial → easy
- [Game Tweaks](https://modrinth.com/mod/game-tweaks): partial → easy
- [Magic Particles Lib](https://modrinth.com/mod/magic-particles-lib): hard → partial
- [Waystones Player-to-player TP](https://modrinth.com/mod/waystonesplayerptpt): easy → partial
- [Bell of Companions](https://modrinth.com/mod/bell-of-companions): easy → partial
- [Predicted lag overlay](https://modrinth.com/mod/predicted-lag-overlay): hard → partial
- [MMD OreSpawn](https://modrinth.com/mod/mmd-orespawn): hard → partial
- [Diamond Food](https://modrinth.com/mod/diamond-food): hard → partial
- [B4's Pre-Damage Indicator](https://modrinth.com/mod/b4s-pre-damage-indicator): partial → easy
- [ModKrowd](https://modrinth.com/mod/modkrowd): hard → partial
- [Tinted Grove](https://modrinth.com/mod/tinted-grove): hard → partial
- [Talents](https://modrinth.com/mod/talents): easy → partial
- [Fishing Crate](https://modrinth.com/mod/fishing-crate): hard → easy
- [Transparent AE2](https://modrinth.com/mod/transparent-ae2): easy → partial
- [Eelytra Slot](https://modrinth.com/mod/eelytra-slot): hard → easy
- [BlockStop](https://modrinth.com/mod/blockstop): easy → partial
- [Simple Ores](https://modrinth.com/mod/simple-ores-official): hard → partial
- [Easy Building](https://modrinth.com/mod/easybuilding): hard → partial
- [XP Tonic](https://modrinth.com/mod/xp-tonic): hard → partial
- [FortniteBuildMod](https://modrinth.com/mod/fortnitebuildmod): hard → easy
- [Stack 67](https://modrinth.com/mod/stack67): partial → easy
- [zombie+](https://modrinth.com/mod/laps-zombie-variants): hard → partial
- [Hiiragi Core](https://modrinth.com/mod/hiiragi-core): hard → partial
- [Fletcher](https://modrinth.com/mod/the-fletcher): easy → partial
- [Biospheres Renewed](https://modrinth.com/mod/yatta-biospheres): partial → easy
- [Leadable Villagers](https://modrinth.com/mod/leadable-villagers): partial → easy
- [Music Player [PORT]](https://modrinth.com/mod/music-player-port): partial → easy
- [SoulsCrafter](https://modrinth.com/mod/soulscrafter): hard → partial
- [Food API](https://modrinth.com/mod/food-api): easy → partial
- [Momentum (parkour)](https://modrinth.com/mod/momentum-parkour): easy → partial
- [IronTanks Community Edition](https://modrinth.com/mod/irontanks-community-edition): hard → partial
- [Chat Filters](https://modrinth.com/mod/chatfilters): easy → partial
- [Raid Aftermath](https://modrinth.com/mod/raid-aftermath): hard → partial
- [Just Enough Swords [JES]](https://modrinth.com/mod/jes): partial → easy
- [Weighted Inventory](https://modrinth.com/mod/weighted-inventory): partial → easy
- [WorldExplorer](https://modrinth.com/mod/worldexplorermod): hard → partial
- [The Flatworld](https://modrinth.com/mod/the-flatworld): partial → easy
- [bHold easyPlace](https://modrinth.com/mod/bhold-easy-place): easy → partial
- [No Op Spawn Protection](https://modrinth.com/mod/no-op-spawn-protection): partial → easy
- [UniLink](https://modrinth.com/mod/unilink): easy → partial
- [Autofish Extended](https://modrinth.com/mod/autofish-light): partial → easy
- [ChattyTimestamps](https://modrinth.com/mod/chattytimestamps): easy → partial
- [NTRDeal's Items](https://modrinth.com/mod/ntrdeals-items): hard → partial
- [ISSOnScreenDisplay](https://modrinth.com/mod/issonscreendisplay): easy → partial
- [Null's Armory](https://modrinth.com/mod/nulls-armory): easy → partial
- [NameHider](https://modrinth.com/mod/namehider): partial → easy
- [Serene Seasons Color Addon](https://modrinth.com/mod/serene-seasons-color-addon): easy → partial
- [Roleplay Slot](https://modrinth.com/mod/roleplay-slot): easy → partial
- [Quadra Gen](https://modrinth.com/mod/quadra-gen): hard → partial
- [Kairo's Totem Customizer](https://modrinth.com/mod/kairos-totem-customizer): hard → easy
- [Lucid Enchants [Enchantment Description]](https://modrinth.com/mod/lucid-enchants): can't port (license) → easy
- [Arrow Indicator](https://modrinth.com/mod/arrow-indicator): hard → easy
- [Fast Items Fork](https://modrinth.com/mod/fast-items-26.2): hard → partial
- [Bountiful Botany](https://modrinth.com/mod/bountiful-botany): hard → partial
- [MCLabs Addons](https://modrinth.com/mod/mclabs-addons): hard → easy
- [PWrideperspective](https://modrinth.com/mod/pwrideperspective): hard → easy
- [Ally Effect](https://modrinth.com/mod/ally-effect): hard → partial
- [Intangible Effect](https://modrinth.com/mod/intangible-effect): hard → easy
- [Descriptive](https://modrinth.com/mod/descriptive): partial → easy
- [Servermatica](https://modrinth.com/mod/servermatica): easy → partial
- [Blocking Overhaul](https://modrinth.com/mod/blocking-overhaul): easy → partial
- [NMBCT Football](https://modrinth.com/mod/nmbct-football): partial → easy
- [Waddle PvP Mod](https://modrinth.com/mod/waddle-pvp-mod): hard → partial
- [Iris Player Depth Fix](https://modrinth.com/mod/iris-player-depth-fix): hard → partial
- [GeyserTPC](https://modrinth.com/mod/geysertpc): easy → partial
- [ChatAddons](https://modrinth.com/mod/chatlookup): hard → partial
- [concrete-mixer](https://modrinth.com/mod/concrete-mixer-lite): partial → easy
- [[AdvancedChatLog] Simply Updated](https://modrinth.com/mod/advancedchatlog-simply-updated): easy → partial
- [Hostile World](https://modrinth.com/mod/hostile-world): hard → partial
- [jays-ores](https://modrinth.com/mod/jays-ores): partial → easy
- [Voxel Particles](https://modrinth.com/mod/voxelparticles): hard → partial
- [Named Redstone Links (Create Fly)](https://modrinth.com/mod/named-redstone-links-create-fly): easy → partial
- [PrideSpecial Reborn](https://modrinth.com/mod/pridespecial): easy → partial
- [Map Art Preview](https://modrinth.com/mod/map-art-preview): partial → easy
- [AdvancedChatMacros Reforged](https://modrinth.com/mod/advancedchatmacros-reforged): easy → partial
- [ZoomUtils](https://modrinth.com/mod/zoomutils): easy → partial
- [Custom Jukebox Discs](https://modrinth.com/mod/custom-jukebox-discs): hard → partial
- [JMC-Codespace](https://modrinth.com/mod/jmc-codespace): partial → easy
- [All-powerful_Translator_Mod](https://modrinth.com/mod/all-powerful_translator_mod): hard → partial
- [Dummy Items](https://modrinth.com/mod/hyper-dummy-items): easy → partial
- [Rick Portal Gun](https://modrinth.com/mod/rick-portal-gun): partial → easy
- [Valhalla Echoes](https://modrinth.com/mod/valhalla-echoes): hard → partial
- [Hypixel FancyRank](https://modrinth.com/mod/hypixel-fancyrank): hard → easy
- [Tuanzi'sMod](https://modrinth.com/mod/tuanzismod): hard → partial
- [Retrorama](https://modrinth.com/mod/retrorama): partial → easy
- [More And More End Rods](https://modrinth.com/mod/more-and-more-end-rods): partial → easy
- [TrUtils](https://modrinth.com/mod/trutils): hard → partial
- [FairCount](https://modrinth.com/mod/faircount): partial → easy
- [One Password Auth](https://modrinth.com/mod/one-password-auth): partial → easy
- [Now Spinning!](https://modrinth.com/mod/now-spinning): partial → easy
- [Sound Tweaks](https://modrinth.com/mod/sound-tweaks): hard → easy
- [CGC Config Addon](https://modrinth.com/mod/cgc-config-addon): easy → partial
- [GeometryHUD](https://modrinth.com/mod/geometryhud): partial → easy
- [Server Pack Unpriority](https://modrinth.com/mod/server-pack-unpriority): hard → easy
- [Configory](https://modrinth.com/mod/configory): partial → easy
- [Chronicle Reminders](https://modrinth.com/mod/chronicle-reminders): hard → partial
- [Cinnamoroll friends](https://modrinth.com/mod/cinnamoroll-friends-halloween-update): hard → partial
- [Storage Finder](https://modrinth.com/mod/storage-finder): hard → easy
- [Level = Block](https://modrinth.com/mod/level-block-nekomycore): hard → easy
- [Pig villages](https://modrinth.com/mod/pig-villages): hard → easy
- [Tiered Tridents](https://modrinth.com/mod/tiered-tridents): partial → easy
- [Icarus Reborn](https://modrinth.com/mod/icarus-reborn): partial → easy
- [Copy Chat](https://modrinth.com/mod/copy-chat): easy → partial
- [Left Hanging](https://modrinth.com/mod/left-hanging): easy → partial
- [BlxckoutFX](https://modrinth.com/mod/blxckoutfx): hard → partial
- [Redstone Wire](https://modrinth.com/mod/redstone-wire): hard → easy
- [Eymistaken's Potion HUD](https://modrinth.com/mod/eymistakens-potion-hud): easy → partial
- [MC Chat TTS Korean](https://modrinth.com/mod/mc-chat-tts-kr): easy → partial
- [Peaceful Aura](https://modrinth.com/mod/peaceful-aura): hard → partial
- [Hudifine](https://modrinth.com/mod/hudifine): hard → easy
- [Coloured Hearts](https://modrinth.com/mod/coloured-hearts): hard → partial
- [WorldBinder](https://modrinth.com/mod/worldbinder): hard → partial
- [Prompt Overlay | Hypixel Skyblock](https://modrinth.com/mod/prompt-overlay): hard → partial
- [Quick Replant](https://modrinth.com/mod/quick-replant): partial → easy
- [Glaze](https://modrinth.com/mod/glaze): easy → hard
- [boundless-botany](https://modrinth.com/mod/boundless-botany): hard → partial
- [Bad Ores](https://modrinth.com/mod/bad-ores): hard → partial
- [Spyglass Enhancements](https://modrinth.com/mod/spyenh): hard → easy
- [Server Info Panel](https://modrinth.com/mod/serverinfopanel): partial → easy
- [Invisibility+](https://modrinth.com/mod/invisibility-plus): hard → partial
- [RPG Difficulty Remastered](https://modrinth.com/mod/rpg-difficulty-remastered): partial → easy
- [ChristCraft](https://modrinth.com/mod/christcraft): hard → partial
- [Pronouns On Join](https://modrinth.com/mod/pronouns-on-join): partial → easy
- [Roofify](https://modrinth.com/mod/roofify): partial → easy
- [Coord Manager](https://modrinth.com/mod/coord-manager): partial → easy
- [KD Overlay](https://modrinth.com/mod/kd-overlay): hard → easy
- [AnyPack](https://modrinth.com/mod/anypack): partial → easy
- [Rocket Squids](https://modrinth.com/mod/rocket-squids): easy → partial
- [Bedrock Flight](https://modrinth.com/mod/bedrock-flight): easy → partial
- [TechReborn Jetpacks](https://modrinth.com/mod/jetpacks-techreborn): easy → partial
- [Totem Villagers](https://modrinth.com/mod/totem-villagers-workforce): hard → partial
- [Darker Sky](https://modrinth.com/mod/darker-sky): partial → easy
- [Legions Utils](https://modrinth.com/mod/legions-utils): hard → easy
- [Autovend](https://modrinth.com/mod/autovend): partial → easy
- [Land's Utilities](https://modrinth.com/mod/lands-utilities): hard → partial
- [Hotbar Pockets](https://modrinth.com/mod/hotbar-pockets): easy → partial
- [Andonium Offical Continued](https://modrinth.com/mod/andonium2): easy → partial
- [Omni Chest](https://modrinth.com/mod/omni-chest): partial → easy
- [Hikari-Tweaks](https://modrinth.com/mod/hikari-tweaks): easy → partial
- [BBL Shops](https://modrinth.com/mod/bbl-shops): easy → partial
- [Accurate Block Outline](https://modrinth.com/mod/accurate-block-outline): hard → partial
- [PowerRocket](https://modrinth.com/mod/powerrocket): hard → easy
- [OldMenu](https://modrinth.com/mod/oldmenu): hard → partial
- [Entity Selector Tools](https://modrinth.com/mod/entityselectortools): hard → partial
- [Mimicry](https://modrinth.com/mod/mimicry): hard → partial
- [Wolf Rules](https://modrinth.com/mod/wolf-rules): partial → easy
- [Chat Tabs](https://modrinth.com/mod/chat-tabs): hard → easy
- [Fragile Torches](https://modrinth.com/mod/fragile-torches): easy → partial
- [custom_disc](https://modrinth.com/mod/custom_disc): partial → can't port (license)
- [Optical (Camera Tweaks)](https://modrinth.com/mod/optical): hard → easy
- [Image Overlay](https://modrinth.com/mod/reference-image-overlay): easy → partial
- [Guide Lib - ガイドライブラリ](https://modrinth.com/mod/ogata-mizuki-guide-lib): easy → partial
- [EconomyMc](https://modrinth.com/mod/economymc): hard → partial
- [ChestMaster](https://modrinth.com/mod/chestmaster): easy → partial
- [SonicPulse](https://modrinth.com/mod/sonicpulse): hard → partial
- [Moss Addon](https://modrinth.com/mod/moss-addon): easy → partial
- [Hollow Vale](https://modrinth.com/mod/hollow-vale): hard → partial
- [Climatic Plants](https://modrinth.com/mod/climatic-plants): partial → easy
- [Tab+](https://modrinth.com/mod/tabplus): hard → easy
- [Quartermaster](https://modrinth.com/mod/quartermaster): hard → partial
- [Restore Mouse Acceleration](https://modrinth.com/mod/restore_mouse_acceleration): hard → partial
- [Spawn Ward](https://modrinth.com/mod/spawn-ward): partial → easy
- [SeeThrough - Second Person Minecraft](https://modrinth.com/mod/seethrough): hard → partial
- [Better Farmlife](https://modrinth.com/mod/better-farmlife): partial → easy
- [Eddy's Heart Containers](https://modrinth.com/mod/ehc): partial → easy
- [RealAPI](https://modrinth.com/mod/realapi): hard → partial
- [Better Pause](https://modrinth.com/mod/betterpause): partial → easy
- [T88](https://modrinth.com/mod/t88): hard → partial
- [Wireless Terminal Color!](https://modrinth.com/mod/wireless-terminal-color): easy → partial
- [Project - New Wind](https://modrinth.com/mod/project-new-wind): hard → partial
- [Chat Actions](https://modrinth.com/mod/chat-actions): partial → easy
- [MovableGUI](https://modrinth.com/mod/movablegui): partial → easy
- [Better String](https://modrinth.com/mod/better-string): hard → partial
- [AutoComplete](https://modrinth.com/mod/autocomplete-2): partial → easy
- [QuickTrigger](https://modrinth.com/mod/quicktrigger): hard → easy
- [Tiny Potion](https://modrinth.com/mod/tinypotion): partial → easy
- [thewatcher.jar](https://modrinth.com/mod/thewatcher.jar): partial → easy
- [HerobrineHUD](https://modrinth.com/mod/herobrinehud): easy → partial
- [Echoed Remnants](https://modrinth.com/mod/echoedremnants): hard → partial
- [Tab List Animation](https://modrinth.com/mod/tab-list-animation): hard → partial
- [Weather Cycler](https://modrinth.com/mod/weather-cycler): partial → easy
- [Sophisticated wolves](https://modrinth.com/mod/sophisticated-wolves): hard → partial
- [Last Seen Message](https://modrinth.com/mod/last-seen-message): partial → easy
- [JUST SHOW ME MY TIME OF DAY!](https://modrinth.com/mod/jsmmtod): partial → easy
- [Spellgems](https://modrinth.com/mod/spellgems): hard → easy
- [Tutla's ClickCrystals Script Editor](https://modrinth.com/mod/ccs-editor): easy → partial
- [Elytra Flight Toggle](https://modrinth.com/mod/elytraflighttoggle): hard → easy
- [SkyBlock Item List + Enhanced Storage Compatibility](https://modrinth.com/mod/skyblock-item-list-enhanced-storage-compatibility): easy → partial
- [Jirniy's Biome Additions](https://modrinth.com/mod/jirbiomes): hard → partial
- [CraftMusic](https://modrinth.com/mod/craftmusic): hard → easy
- [Fish Trap](https://modrinth.com/mod/fishtrap): partial → easy
- [ProximiChat](https://modrinth.com/mod/proximichat): easy → partial
- [Chat Channels](https://modrinth.com/mod/chat-channels): easy → partial
- [Partcore](https://modrinth.com/mod/partcore): partial → easy
- [Rotation Locker: Relocked](https://modrinth.com/mod/rotation-locker-relocked): hard → easy
- [AnyBind](https://modrinth.com/mod/anybind): partial → easy
- [Whoopee](https://modrinth.com/mod/whoopee): partial → easy
- [Pattern Uploader](https://modrinth.com/mod/pattern-uploader): easy → partial
- [Agonia Atlas](https://modrinth.com/mod/agonia-atlas): easy → partial
- [corpseorigin](https://modrinth.com/mod/corpseorigin): hard → partial
- [Night Vision Goggles](https://modrinth.com/mod/night-goggles): hard → easy
- [Axis tiertagger](https://modrinth.com/mod/axis-tiertagger): hard → easy
- [Item Progression](https://modrinth.com/mod/itemprogression): partial → easy
- [Dont Break crops that are not grown yet](https://modrinth.com/mod/cropguard): partial → easy
- [Improved Rotten Flesh](https://modrinth.com/mod/improved-rotten-flesh): hard → easy
- [CTD Mint](https://modrinth.com/mod/ctd-mint): easy → partial
- [Haste Potion](https://modrinth.com/mod/haste-potion-v2): hard → easy
- [Enchiridion](https://modrinth.com/mod/enchiridion): hard → partial
- [路径绳-Path Rope](https://modrinth.com/mod/pathrope): partial → easy
- [Map Maker Utils](https://modrinth.com/mod/map-maker-utils): hard → partial
- [PotionWarner](https://modrinth.com/mod/potionwarner): easy → partial
- [Happy Ghast Overdrive](https://modrinth.com/mod/happy-ghast-overdrive): partial → easy
- [HexHopper](https://modrinth.com/mod/hexhopper): partial → easy
- [Clientcommands NeoForged](https://modrinth.com/mod/clientcommands-neoforged): hard → partial
- [ZoomPlus](https://modrinth.com/mod/zoomplus): hard → easy
- [Unboundle](https://modrinth.com/mod/unboundle): hard → partial
- [CNTrafficSymbols 0.0](https://modrinth.com/mod/cntrafficsymbols-0.0): hard → partial
- [Even Faster Happy Ghasts](https://modrinth.com/mod/efhg): easy → partial
- [Lidless](https://modrinth.com/mod/lidless): hard → easy
- [Helpful Fletcher](https://modrinth.com/mod/helpful-flecthers): hard → partial
- [mc翻译器](https://modrinth.com/mod/mc-maxluof): partial → easy
- [Storage Sacks](https://modrinth.com/mod/storagesacks): hard → partial
- [Hide Minimega Leaderboards](https://modrinth.com/mod/hide-minimega-leaderboards): easy → partial
- [OpenZiti MC](https://modrinth.com/mod/openziti-mc): hard → partial
- [Faster Block Entities](https://modrinth.com/mod/faster-block-entities): hard → partial
- [ZJS](https://modrinth.com/mod/zjs.): hard → partial
- [Unlimited Chat History](https://modrinth.com/mod/unlimited-chat-history): partial → easy
- [eXc ColoredElytra](https://modrinth.com/mod/exc-coloredelytra): partial → easy
- [SmoupRCT](https://modrinth.com/mod/smouprct): hard → easy
- [Better Auto-Jump](https://modrinth.com/mod/better-auto-jump): hard → easy
- [Two Items | Knarfy's One Item addon](https://modrinth.com/mod/two-items-knarfy-addon): easy → partial
- [Hammers Galore](https://modrinth.com/mod/hammers-galore): partial → easy
- [Baby Zombie and villager old model restorer](https://modrinth.com/mod/baby-zombie-and-villager-old-model-restorer): hard → partial
- [Good ol Immortal Snail](https://modrinth.com/mod/good-ol-immortal-snail): easy → partial
- [StatsReader](https://modrinth.com/mod/statsreader): easy → hard
- [simple magic](https://modrinth.com/mod/simple-magic): hard → easy
- [TotemLibrary](https://modrinth.com/mod/totemlibrary): partial → easy
- [GtbStructures](https://modrinth.com/mod/gtbstructures): hard → partial
- [PureVanilla](https://modrinth.com/mod/purevanilla): hard → partial
- [NiChat](https://modrinth.com/mod/nichat): partial → easy
- [Brewing and Baking](https://modrinth.com/mod/brewing-and-baking): hard → partial
- [Voice Subtitles](https://modrinth.com/mod/voice-subtitles): hard → partial
- [Biome Extractor](https://modrinth.com/mod/biome-extractor): hard → easy
- [Vanilla wood Variations](https://modrinth.com/mod/vanilla-wood-variations): partial → easy
- [Project Niflheim](https://modrinth.com/mod/project-niflheim): hard → partial
- [Tricky Trails: Missing Blocks & Items](https://modrinth.com/mod/tricky-trails-missing-blocks-items): partial → easy
- [GUI Inspector](https://modrinth.com/mod/gui-inspector): partial → hard
- [Soul Shard](https://modrinth.com/mod/soul-shard): easy → partial
- [Ultimate Glass](https://modrinth.com/mod/ultimate-glass): hard → easy
- [VR Dual Mine](https://modrinth.com/mod/vr-dual-mine): easy → partial
- [Dusk's Pixel Accurate Signs](https://modrinth.com/mod/pixel-accurate-signs): hard → partial
- [Display Entity Hitboxes](https://modrinth.com/mod/display-entity-hitboxes): partial → easy
- [Zombie Sieges](https://modrinth.com/mod/zombie-sieges): partial → easy
- [Health Fixer](https://modrinth.com/mod/healthfixer): hard → partial
- [Colorful Blocks](https://modrinth.com/mod/colorful-blocks): hard → easy
- [Totem on Death](https://modrinth.com/mod/totem-on-death): hard → easy
- [ReplayMod-Pose-Fix](https://modrinth.com/mod/replaymode-pose-fix): hard → partial
- [Don't Drop It! Revivied](https://modrinth.com/mod/dont-drop-it-revived): partial → easy
- [SkyUP+](https://modrinth.com/mod/skyupplus): hard → partial
- [Auto Sprint](https://modrinth.com/mod/auto-sprint-nymnux): easy → partial
- [List my Mods](https://modrinth.com/mod/list-my-mods): hard → easy
- [Anvil MusBox](https://modrinth.com/mod/anvil-musbox): partial → easy
- [GuessTheUtils Revived](https://modrinth.com/mod/guesstheutils-revived): hard → easy
- [Better Friends Button](https://modrinth.com/mod/better-friends-button): hard → partial
- [Dynamic Motion](https://modrinth.com/mod/dynamicmotion): partial → easy
- [Mercy's Scythes](https://modrinth.com/mod/mercys-scythes): partial → easy
- [AdvancedChatFilters Reforged](https://modrinth.com/mod/advancedchatfilters-reforged): hard → partial
- [Loot Rewind](https://modrinth.com/mod/loot-rewind): hard → easy
- [VoxasVoice](https://modrinth.com/mod/voxasvoice): easy → partial
- [Way too many binds](https://modrinth.com/mod/waytoomanybinds): easy → partial
- [Autotip](https://modrinth.com/mod/autotip-port): easy → hard
- [Utilitary](https://modrinth.com/mod/utilitary): easy → partial
- [GamesAI](https://modrinth.com/mod/gamesai): easy → partial
- [Chiseled Enchanting Table — Unofficial Port](https://modrinth.com/mod/chiseled-enchanting-table-unofficial-port): hard → partial
- [⎓ᒷ⍊ᒷ∷ ↸∷ᒷᔑᒲ](https://modrinth.com/mod/fever-dream): hard → partial
- [CozyBirds](https://modrinth.com/mod/cozybirds): partial → easy
- [SerialCraft](https://modrinth.com/mod/serialcraft): easy → partial
- [Paxi Extra](https://modrinth.com/mod/paxi-extra): hard → partial
- [Lysten](https://modrinth.com/mod/lysten): hard → partial
- [TotemNexus](https://modrinth.com/mod/totem-nexus): hard → partial
- [Essential Mod²](https://modrinth.com/mod/essential-2): easy → partial
- [LiveVA Hypixel Skyblock](https://modrinth.com/mod/liveva): hard → easy
- [FreeDesktop Tea](https://modrinth.com/mod/freedesktop-tea): easy → partial
- [Dragon Ball Daima Mod](https://modrinth.com/mod/dragon-ball-daima-mod): partial → easy
- [TotemAlchemy](https://modrinth.com/mod/totem-alchemy): hard → partial
- [HappyGhastUtils](https://modrinth.com/mod/happyghastutils): easy → partial
- [TeamLifeBind](https://modrinth.com/mod/teamlifebind): hard → partial
- [Indextras](https://modrinth.com/mod/indextras): partial → easy
- [Screenshot Location](https://modrinth.com/mod/screenshot-location): easy → partial
- [No Tree Punching](https://modrinth.com/mod/no-log-punch): easy → partial
- [Auto Planting Forests](https://modrinth.com/mod/auto-plant): easy → partial
- [Fall Potion](https://modrinth.com/mod/fall-potion): hard → partial
- [Wandering traders selling car insurance](https://modrinth.com/mod/wandering-traders-selling-car-insurance): easy → partial
- [Survival Fabric](https://modrinth.com/mod/survival-fabric): partial → easy
- [LiquidSource](https://modrinth.com/mod/liquidsource): partial → easy
- [Wandering Trader Fix](https://modrinth.com/mod/wtraderfix): partial → easy
- [Visual Inputs](https://modrinth.com/mod/visual-inputs): easy → partial
- [Ores Renewed](https://modrinth.com/mod/ores-renewed): hard → partial
- [Carpet-VisualFix](https://modrinth.com/mod/carpet-visualfix): hard → partial
- [DiscJockey (Fork)](https://modrinth.com/mod/discjockey-fork): hard → easy
- [Bedrock Coordinates Display](https://modrinth.com/mod/bedrock-coordinates-display): easy → partial
- [Advanced GUI Manager](https://modrinth.com/mod/advanced-gui-manager): hard → easy
- [Path Tracer](https://modrinth.com/mod/path-tracer): easy → partial
- [AppleSkin Recolored](https://modrinth.com/mod/appleskin-recolored): partial → easy
- [Bully](https://modrinth.com/mod/bully1): partial → easy
- [Nitroito's MobHeads](https://modrinth.com/mod/nitroito-mobheads): hard → partial
- [DH Carry Helper](https://modrinth.com/mod/dh-carry-helper): hard → partial
- [Chest Thief](https://modrinth.com/mod/chest-thief): hard → partial
- [TNT Knock-BACK](https://modrinth.com/mod/tnt-knock-back): partial → easy
- [Craft-Animation](https://modrinth.com/mod/craft-animation): hard → easy
- [Music Together](https://modrinth.com/mod/music-together): easy → partial
- [FoxyFriends](https://modrinth.com/mod/foxyfriends): hard → partial
- [Mod Disable](https://modrinth.com/mod/mod-disable): partial → easy
- [Aedans Unicorns](https://modrinth.com/mod/aedans-unicorns): hard → partial
- [Fairy Souls](https://modrinth.com/mod/fairy-souls): hard → easy
- [CGC Compat: PackLoader](https://modrinth.com/mod/cgc-compat-packloader): hard → partial
- [OverGreen](https://modrinth.com/mod/overgreen): easy → partial
- [Totemizer](https://modrinth.com/mod/totemizer): hard → easy
- [Cloud Storage](https://modrinth.com/mod/cloudstorage): hard → easy
- [Quick-Chat](https://modrinth.com/mod/quickchatting): can't port (license) → hard
- [Just Loot Bundles](https://modrinth.com/mod/just-loot-bundles): partial → easy
- [Baby Potion](https://modrinth.com/mod/baby-potion): hard → partial
- [Vuurkrab’s Tweaks](https://modrinth.com/mod/vuurkrabs-tweaks): hard → partial
- [Customizable Totem Pop](https://modrinth.com/mod/customizable-totem-pop): hard → easy
- [Fluid Pipes Mini](https://modrinth.com/mod/fluidpipesmini): partial → easy
- [Pomidor](https://modrinth.com/mod/pomidor): easy → partial
- [TotemRemnant](https://modrinth.com/mod/totem-remnant): hard → partial
- [Old Crystals](https://modrinth.com/mod/oldcrystals): partial → easy
- [Best Armor](https://modrinth.com/mod/best-armor): partial → easy
- [Chromium Browser](https://modrinth.com/mod/chromium-browser-mc): easy → partial
- [Assorted Pokeball](https://modrinth.com/mod/assorted-pokeball): easy → partial
- [BoomBow](https://modrinth.com/mod/boom-bow): partial → easy
- [AdvancedChatLog Reforged](https://modrinth.com/mod/advancedchatlog-reforged): easy → partial
- [Vergil Lawn Chair - Devil May Cry](https://modrinth.com/mod/vergil-lawn-chair-devil-may-cry): easy → partial
- [Just SYBAU](https://modrinth.com/mod/just-sybau): hard → easy
- [Identify](https://modrinth.com/mod/identify-comedy01): partial → easy
- [Nifte Mod](https://modrinth.com/mod/nifte): hard → partial
- [Handshaker-rebuilt](https://modrinth.com/mod/handshaker-rebuilt): easy → partial
- [WeatherStucture](https://modrinth.com/mod/weatherstucture): easy → partial
- [Chest deposit](https://modrinth.com/mod/chest-deposit): hard → partial
- [Purple Torches](https://modrinth.com/mod/purple-torches): partial → easy
- [fixpot's Armor HUD](https://modrinth.com/mod/fixpots-armor-hud): easy → partial
- [Keybind Sync](https://modrinth.com/mod/keybind-sync): partial → easy
- [Batman Capes](https://modrinth.com/mod/batman-capes): easy → partial
- [Naturalist Patched](https://modrinth.com/mod/naturalist-patched): hard → partial
- [ChatTweaker](https://modrinth.com/mod/chattweaker): partial → easy
- [Horizontal Scrolling Fix](https://modrinth.com/mod/horizontal-scrolling-fix): easy → partial
- [PxIgnis](https://modrinth.com/mod/pxignis): hard → partial
- [Kid Survival](https://modrinth.com/mod/kid-survival): hard → easy
- [网络音乐机：更好的登录FA](https://modrinth.com/mod/net-music-better-loginfa): easy → partial
- [Manhunt Wildcard](https://modrinth.com/mod/manhunt-wildcard): hard → easy
- [Underwater Torch](https://modrinth.com/mod/underwater-torch): hard → partial
- [Sunset Torch](https://modrinth.com/mod/sunset-torch): partial → easy
- [Dedicated Musket](https://modrinth.com/mod/dedicated-musket): hard → easy
- [JEI: Chain Crafts](https://modrinth.com/mod/jei-chain-crafts): easy → partial
- [Reliable Recipe Viewer Addons](https://modrinth.com/mod/rrv-addons): easy → partial
- [Nearby Inventories](https://modrinth.com/mod/nearby-inventories): partial → easy
- [Winter Enchantments](https://modrinth.com/mod/winter-enchantments): partial → easy
- [VoidQuit](https://modrinth.com/mod/voidquit): partial → easy
- [No Render XP](https://modrinth.com/mod/no-render-xp): hard → partial
- [MistyRadio mc](https://modrinth.com/mod/mistyradio-mc): hard → partial
- [Panda's Decor](https://modrinth.com/mod/pandas-decor): partial → easy
- [Smoky Firewood](https://modrinth.com/mod/smoky-firewood): hard → partial
- [ConvenientCrafting](https://modrinth.com/mod/convenientcrafting): partial → easy
- [Atlas Companion](https://modrinth.com/mod/atlas-companion): hard → easy
- [Transparent Item Model](https://modrinth.com/mod/transparency-puddingiv): hard → partial
- [OreTracker](https://modrinth.com/mod/oretracker): hard → easy
- [Slot Glow](https://modrinth.com/mod/slot-glow): partial → easy
- [Totemvt](https://modrinth.com/mod/totem-vanilla-tweaks): hard → partial
- [Prison Industries HUD](https://modrinth.com/mod/prison-industries-hud): partial → easy
- [Walking Generates The World](https://modrinth.com/mod/walking-generates-the-world-kran101): partial → easy
- [Shulker Toolkit](https://modrinth.com/mod/shulker-toolkit): hard → partial
- [Cinderscapes: Forged Dawn](https://modrinth.com/mod/cinderscapes-forged-dawn): hard → partial
- [Banner Alphabet](https://modrinth.com/mod/banner-alphabet): hard → easy
- [Create: Display Regex](https://modrinth.com/mod/create-display-regex): easy → partial
- [Instant Actions](https://modrinth.com/mod/instant-actions): hard → partial
- [Portable Jukebox](https://modrinth.com/mod/portable_jukebox): partial → easy
- [Fade](https://modrinth.com/mod/fade): hard → easy
- [Assorted Lights](https://modrinth.com/mod/assorted-lights): easy → partial
- [RealDeath](https://modrinth.com/mod/realdeath): partial → easy
- [Katton](https://modrinth.com/mod/katton): hard → partial
- [Uglifier](https://modrinth.com/mod/uglifier): hard → partial
- [SkyWeeb](https://modrinth.com/mod/skyweeb): hard → partial
- [AFK Cinematics](https://modrinth.com/mod/afkcinematics): hard → easy
- [yuri spoofer](https://modrinth.com/mod/yuri-spoofer): partial → easy
- [Assorted Crates](https://modrinth.com/mod/assorted-crates): easy → partial
- [uuidswap](https://modrinth.com/mod/uuidswap): partial → easy
- [AdvancedChatHUD Reforged](https://modrinth.com/mod/advancedchathud-reforged): hard → partial
- [Dropvision](https://modrinth.com/mod/dropvision): hard → partial
- [Hide Mob Nametags](https://modrinth.com/mod/hide-mob-nametags): partial → easy
- [zNBTEditor](https://modrinth.com/mod/znbteditor): partial → easy
- [Better Effect HUD](https://modrinth.com/mod/better-effect-hud): hard → easy
- [New Better dropped items](https://modrinth.com/mod/new-better-dropped-items): hard → easy
- [Stupid Horse Stand Still](https://modrinth.com/mod/stupid-horse-stand-still): easy → partial
- [Nickname Manager](https://modrinth.com/mod/nickname-manager): easy → partial
- [Diamond Banking](https://modrinth.com/mod/diamond-banking): partial → easy
- [RiaToriiFind](https://modrinth.com/mod/riatoriifind): easy → partial
- [Small Logic Tweaks](https://modrinth.com/mod/small-logic-tweaks): partial → easy
- [Observing Eyeblossom](https://modrinth.com/mod/observing-eyeblossom): partial → easy
- [Currents of Trade](https://modrinth.com/mod/currents-of-trade): hard → partial
- [Craftulator](https://modrinth.com/mod/craftulator-coolerpromc): easy → partial
- [MPlay](https://modrinth.com/mod/mplay): easy → partial
- [No Alt+F4](https://modrinth.com/mod/no-alt-plusf4): partial → easy
- [Music Viewer](https://modrinth.com/mod/music-viewer): easy → hard
- [Dappled Forest Drop 26.3](https://modrinth.com/mod/dappled-forest-drop-26.3): partial → easy
- [Cartridge](https://modrinth.com/mod/cartridge): hard → partial
- [Predictable Crafting](https://modrinth.com/mod/predictable-crafting): partial → easy
- [Mob Rate](https://modrinth.com/mod/mob-rate): partial → easy
- [Elite Ores](https://modrinth.com/mod/elite-ores): hard → partial
- [Blocky Stone Doors](https://modrinth.com/mod/blocky-doors): easy → partial
- [Chat Selection](https://modrinth.com/mod/chat-selection): partial → easy
- [Item Finder](https://modrinth.com/mod/finder): hard → easy
- [TabChannel](https://modrinth.com/mod/tabchannel): easy → partial
- [Did You Unpause?](https://modrinth.com/mod/did-you-unpause): easy → partial
- [Potions Addon](https://modrinth.com/mod/potions-addon): hard → partial
- [Villager Apprentice](https://modrinth.com/mod/villager-apprentice): partial → easy
- [Mortem](https://modrinth.com/mod/mortem): hard → partial
- [Pale Pumpkins](https://modrinth.com/mod/pale-pumpkins): partial → easy
- [Log Dialog](https://modrinth.com/mod/log-dialog): partial → easy
- [Convenient Additions](https://modrinth.com/mod/convenient-additions): hard → easy
- [Assorted Gear Sets](https://modrinth.com/mod/assorted-gear-sets): easy → partial
- [SkyNames](https://modrinth.com/mod/skynames): hard → partial
- [Sound Mimicry](https://modrinth.com/mod/sound-mimicry): partial → easy
- [Daylite](https://modrinth.com/mod/daylite): partial → easy
- [Conduit](https://modrinth.com/mod/conduit-connect): hard → partial
- [Blake's FNaF Mod](https://modrinth.com/mod/blakes-fnaf-mod): partial → easy
- [reiner2009's morningstar mod](https://modrinth.com/mod/reiner2009s-morningstar-mod): partial → easy
- [Invisible Item Frames](https://modrinth.com/mod/invisible-item-frames-mod): partial → easy
- [FixLib](https://modrinth.com/mod/fixlib-imthefixpot): hard → partial
- [Rephrase](https://modrinth.com/mod/rephrase): partial → easy
- [Withered Lands](https://modrinth.com/mod/withered-lands): hard → partial
- [lands-visual-accessibility](https://modrinth.com/mod/lands-visual-accessibility): partial → easy
- [Upfall](https://modrinth.com/mod/upfall): hard → partial
- [build below bedrock](https://modrinth.com/mod/build-below-bedrock): partial → easy
- [DankHelper](https://modrinth.com/mod/dankhelper): hard → easy
- [Ench Tell](https://modrinth.com/mod/ench-tell): easy → partial
- [World Expand](https://modrinth.com/mod/world-expand): easy → partial
- [Excel on a Stick](https://modrinth.com/mod/excel-on-a-stick): easy → partial
- [Ae2 CraftCore](https://modrinth.com/mod/ae2-craftcore): hard → partial
- [Creative Shulkers](https://modrinth.com/mod/creative-shulkers): partial → easy
- [Player Ladder](https://modrinth.com/mod/playerladder): easy → partial
- [WTEM](https://modrinth.com/mod/wtem): hard → partial
- [Duels (Kits PvP)](https://modrinth.com/mod/duels-kits-pvp): partial → easy
- [Chest Profile](https://modrinth.com/mod/chest-profile): hard → easy
- [Perspective API Compat](https://modrinth.com/mod/perspective-api-compat): easy → partial
- [Simple Stronghold Finder](https://modrinth.com/mod/simple_stronghold_finder): partial → easy
- [GPS & Last Death](https://modrinth.com/mod/gps): hard → easy
- [The Next Generation](https://modrinth.com/mod/thenextgeneration): hard → partial
- [DoctorPat's Traps](https://modrinth.com/mod/doctorpats-traps): hard → easy
- [CustomTweaks](https://modrinth.com/mod/customtweaks): hard → partial
- [Elytra Only Cape](https://modrinth.com/mod/elytra-only-cape): partial → easy
- [Server Utility Commands](https://modrinth.com/mod/server-utility-commands): hard → partial
- [Backpack Keybinds](https://modrinth.com/mod/backpack-keybinds): easy → partial
- [Beckon](https://modrinth.com/mod/beckon-loot-beams): hard → easy
- [Loading Protection](https://modrinth.com/mod/loading-protection): partial → easy
- [Fighterz](https://modrinth.com/mod/fighterz): partial → easy
- [Bouncing Projectiles(PBOSB for Fabric)](https://modrinth.com/mod/bouncing-projectiles-pbosb-for-fabric): partial → easy
- [Guild+](https://modrinth.com/mod/guild-plus): hard → partial
- [Misaka's better experience](https://modrinth.com/mod/misaka-mod): hard → easy
- [Recipe-search](https://modrinth.com/mod/recipe-search): hard → easy
- [Ghost Crews](https://modrinth.com/mod/ghost-crews): partial → easy
- [Rideable Blazes](https://modrinth.com/mod/rideable-blazes): partial → easy
- [Anvil Evolution](https://modrinth.com/mod/anvil-evolution): partial → easy
- [Just Enough Accidents (JEA)](https://modrinth.com/mod/just-enough-accidents): hard → partial
- [SmoothChat](https://modrinth.com/mod/smoothchat-kyoroshy): hard → easy
- [Jacob's Audio Tapes](https://modrinth.com/mod/jacobs-audio-tapes): partial → easy
- [Random Events](https://modrinth.com/mod/random_events): partial → easy
- [Adventurer's Respawns](https://modrinth.com/mod/adventurers-respawns): partial → easy
- [[UNOFFICIAL] LittleTiles 26.2 Port](https://modrinth.com/mod/unofficial-littletiles-26.2-port): easy → partial
- [A Seedless Place](https://modrinth.com/mod/a-seedless-place): hard → easy
- [Pretty Hitboxes Updated](https://modrinth.com/mod/pretty-hitboxes-updated): partial → easy
- [Have a Bad Day](https://modrinth.com/mod/have-a-bad-day): easy → partial
- [Solitude](https://modrinth.com/mod/solitude): hard → partial
- [No Combat Elytra](https://modrinth.com/mod/johnseagull-no-combat-elytra): partial → easy
- [proxy-mod](https://modrinth.com/mod/proxy-mod): easy → partial
- [Mouse Hold](https://modrinth.com/mod/mouse-hold): easy → partial
- [Waypoint](https://modrinth.com/mod/waypoint-plugin): easy → partial
- [Mahoraga Wheel](https://modrinth.com/mod/mahoragawheel): hard → easy
- [Bigger Inventory](https://modrinth.com/mod/bigger-inventory-mod): hard → partial
- [Triggerless](https://modrinth.com/mod/triggerless): partial → easy
- [Item Searchbar](https://modrinth.com/mod/item-searchbar): hard → easy
- [Vanilla Enhancements Tooltips](https://modrinth.com/mod/vanilla-enhancements-tooltips): partial → easy
- [Better Maps Mod](https://modrinth.com/mod/better-maps-mod): partial → easy
- [Vanilla extra Variations](https://modrinth.com/mod/vanilla-extra-variations): partial → easy
- [Mini Model](https://modrinth.com/mod/mini-model): partial → easy
- [AuraTip](https://modrinth.com/mod/auratip): hard → partial
- [Omni-breaker](https://modrinth.com/mod/omni-breaker): easy → partial
- [Altitude Fog](https://modrinth.com/mod/altitude-fog): hard → easy
- [Statify](https://modrinth.com/mod/statify-mod): hard → partial
- [Downmatica](https://modrinth.com/mod/downmatica): easy → partial
- [BlockScanner](https://modrinth.com/mod/blockscanner): hard → easy
- [Mice'n Cheese](https://modrinth.com/mod/cheesies): hard → partial
- [Death Back](https://modrinth.com/mod/death_back): partial → easy
- [a grappling hook](https://modrinth.com/mod/a-grappling-hook): easy → partial
- [Frosty's Sorting Depot](https://modrinth.com/mod/frostys-sorting-depot): easy → partial
- [SmartTriggers](https://modrinth.com/mod/smarttriggers): hard → easy
- [SimpleIRC](https://modrinth.com/mod/simpleirc): easy → partial
- [Litematica Bigger Render Distance](https://modrinth.com/mod/litematica-bigger-render-distance): easy → partial
- [Simple Auto Farm](https://modrinth.com/mod/simple-auto-farm): hard → partial
- [Turn It Down](https://modrinth.com/mod/turn-it-down): easy → partial
- [Command Signs](https://modrinth.com/mod/command-signs): partial → easy
- [Assorted Roads](https://modrinth.com/mod/assorted-roads): easy → partial
- [The Lost Friend: 2014](https://modrinth.com/mod/the-lost-friend-2014): partial → easy
- [The weeping rift](https://modrinth.com/mod/the-weeping-rift): partial → easy
- [MappyWall](https://modrinth.com/mod/mappywall): partial → easy
- [Slick](https://modrinth.com/mod/slick-ui): hard → partial
- [Restrictive Farming](https://modrinth.com/mod/restrictive-farming): partial → easy
- [Mo' Milk](https://modrinth.com/mod/mo-milk): hard → partial
- [Bottled Light](https://modrinth.com/mod/bottled-light): hard → easy
- [Mewsic-Bridge](https://modrinth.com/mod/mewsic-bridge): partial → easy
- [Block Layering](https://modrinth.com/mod/block-layers): easy → partial
- [Master's Simple Storage Terminal](https://modrinth.com/mod/masters-simple-storage-terminal): hard → easy
- [Assorted Graves](https://modrinth.com/mod/assorted-graves): easy → partial
- [Compatibility layer for VoiceMessages and ChatAnimation](https://modrinth.com/mod/compatibility-layer-for-voicemessages-and-chatanimation): hard → partial
- [Shatter Leaves](https://modrinth.com/mod/shatter-leaves): partial → easy
- [TT-StreamChat](https://modrinth.com/mod/tiktok-streamchat): easy → partial
- [EzBonemeal](https://modrinth.com/mod/ezbonemeal): partial → easy
- [Mob Tracing](https://modrinth.com/mod/mob-tracing): partial → easy
- [Flame Potions](https://modrinth.com/mod/flame-potions): hard → partial
- [Overture](https://modrinth.com/mod/overture): easy → partial
- [Assorted Extruder](https://modrinth.com/mod/assorted-extruder): easy → partial
- [Reinforced furnaces](https://modrinth.com/mod/reinforced-furnaces): partial → easy
- [KrepAPI (Mod)](https://modrinth.com/mod/krepapi): easy → partial
- [Export Language Keys for Compasses](https://modrinth.com/mod/export-language-keys-for-compasses): easy → partial
- [Wolves Hunt Enemies](https://modrinth.com/mod/wolves-hunt-enemies): partial → easy
- [Meridian](https://modrinth.com/mod/meridian-sb): hard → easy
- [Mounted Pearl - Bring your mount along when you enderpearl](https://modrinth.com/mod/mounted-pearl-bring-your-mount-along-when-you): easy → partial
- [ExplodeOnDie](https://modrinth.com/mod/explodeondie): partial → easy
- [Showoff](https://modrinth.com/mod/showoffminecraft): partial → easy
- [Locator Display](https://modrinth.com/mod/locator-display): hard → partial
- [Portals & Dimensions](https://modrinth.com/mod/portals-dimensions): hard → partial
- [Color Accurate Maps](https://modrinth.com/mod/color-accurate-maps): partial → easy
- [Wicked Hands](https://modrinth.com/mod/wicked-hands): easy → partial
- [Paritem](https://modrinth.com/mod/paritem): hard → partial
- [GameCorruptor9000](https://modrinth.com/mod/gamecorruptor9000): hard → partial
- [Bedrock-Tools-Armour](https://modrinth.com/mod/bedrock-tools-armour): partial → easy
- [Assorted Containers](https://modrinth.com/mod/assorted-containers): easy → partial
- [Reduced Elytra Firework](https://modrinth.com/mod/reduced-elytra-firework): partial → easy
- [ToolSwapper](https://modrinth.com/mod/toolswapper): hard → easy
- [EasyPlaceWind](https://modrinth.com/mod/easyplacewind): easy → partial
- [Skyblock Multi](https://modrinth.com/mod/skyblock-multi): hard → partial
- [Vibranite](https://modrinth.com/mod/vibranite): partial → easy
- [Phantomanta](https://modrinth.com/mod/phantomanta): hard → partial
- [the lost crab](https://modrinth.com/mod/the-lost-crab): partial → easy
- [Symmetry](https://modrinth.com/mod/symmetric): easy → partial
- [Easy Config](https://modrinth.com/mod/easy-config): easy → partial
- [Jabs Fixed Transport](https://modrinth.com/mod/jabs-fixed-transport): hard → partial
- [Celestial Adventure](https://modrinth.com/mod/celestial_adventure): hard → partial
- [Ime Warmup](https://modrinth.com/mod/ime-warmup): hard → partial
- [Another Quarries](https://modrinth.com/mod/another-quarries): hard → partial
- [Map Collector](https://modrinth.com/mod/mapcollector): easy → partial
- [Fading Night Vision](https://modrinth.com/mod/fading-night-vision): hard → easy
- [Impossiblecore: Hardcore Ascended](https://modrinth.com/mod/impossiblecore-hardcore-ascended): hard → easy
- [Assorted Item Replacer](https://modrinth.com/mod/assorted-item-replacer): easy → partial
- [TotemAutomata](https://modrinth.com/mod/totem-automata): hard → partial
- [SoundSight](https://modrinth.com/mod/soundsight): partial → easy
- [Bedrock Obfuscator](https://modrinth.com/mod/bedrock-obfuscator): easy → partial
- [Card Stand Packs](https://modrinth.com/mod/card-stand-packs): partial → easy
- [ViveCraft Back Server](https://modrinth.com/mod/vivecraft-back-server): easy → partial
- [Pyro](https://modrinth.com/mod/pyros): hard → partial
- [nullie's FPS Benchmark](https://modrinth.com/mod/nullies-fps-tester): hard → partial
- [Highlight fixed](https://modrinth.com/mod/highlight-fixed): hard → partial
- [Assorted Boomerangs](https://modrinth.com/mod/assorted-boomerangs): easy → partial
- [mTLS](https://modrinth.com/mod/mtls): hard → partial
- [Petstone](https://modrinth.com/mod/petstone): partial → easy
- [CGC Compat: LegacyItem](https://modrinth.com/mod/cgc-compat-legacyitem): easy → partial
- [ShulkerLayers](https://modrinth.com/mod/shulkerlayers): partial → easy
- [Crystallized: OmegaTools](https://modrinth.com/mod/tryinc-omegatools): easy → partial
- [Wildy Wheat](https://modrinth.com/mod/wildy-wheat): partial → easy
- [Arconia](https://modrinth.com/mod/arconia): hard → partial
- [The Food Experience](https://modrinth.com/mod/the-food-experience): partial → easy
- [RoadChina-Unoffical](https://modrinth.com/mod/rcn_unoffical): easy → partial
- [ShardHud](https://modrinth.com/mod/shardhud): hard → easy
- [Shareware Filter](https://modrinth.com/mod/shareware-filter): partial → easy
- [Forever World Portals](https://modrinth.com/mod/forever-world-portals): partial → easy
- [Creatures & Features+](https://modrinth.com/mod/useless-mobs-overhaul): hard → partial
- [Zee's Web Integration](https://modrinth.com/mod/zees-web-integration): easy → partial
- [CS - Complementary Structures: Towers](https://modrinth.com/mod/cs-towers): easy → partial
- [Breathtaking Aconitum](https://modrinth.com/mod/breathtaking-aconitum): hard → easy
- [Assorted Alarm](https://modrinth.com/mod/assorted-alarm): easy → partial
- [華麥小幫手 HwamaiHelper](https://modrinth.com/mod/hwamaihelper): hard → partial
- [Hendrix's Better Chaos Cubed](https://modrinth.com/mod/hendrixs-better-chaos-cubed): hard → partial
- [Lwib](https://modrinth.com/mod/lwib): easy → partial
- [CubeCraft AutoVote](https://modrinth.com/mod/cubecraft-autovote): hard → easy
- [Where Did I Put That](https://modrinth.com/mod/where-did-i-put-that): easy → partial
- [Toggleable Lanterns](https://modrinth.com/mod/toggleable-lanterns): partial → easy
- [Villagers Customized](https://modrinth.com/mod/villagers-customized): partial → easy
- [Scraps and Shards](https://modrinth.com/mod/scraps-and-shards): easy → partial
- [Fast Recipe Crafting](https://modrinth.com/mod/fast-recipe-crafting): partial → easy
- [Miku's Leek Ryouri](https://modrinth.com/mod/mikus-leek-ryouri): hard → easy
- [Avali Nexus](https://modrinth.com/mod/avalinexus): hard → partial
- [Better Bundles](https://modrinth.com/mod/better-bundles-spicato-spicato): hard → easy
- [Rype's Auto Grindstoner](https://modrinth.com/mod/rypes-auto-grindstoner): partial → easy
- [Assorted Level Upgrades](https://modrinth.com/mod/assorted-level-upgrades): easy → partial
- [QuickGlance](https://modrinth.com/mod/quickglance): easy → partial
- [BBL Ability Lock](https://modrinth.com/mod/bbl-ability-lock): easy → partial
- [Better Gateways](https://modrinth.com/mod/better-gateways): easy → partial
- [Tab Name Dimmer](https://modrinth.com/mod/tab-name-dimmer): hard → partial
- [Actually Useful Fletching Table](https://modrinth.com/mod/actually-useful-fletching-table): partial → easy
- [Reload Everything](https://modrinth.com/mod/reload-everything): partial → easy
- [Phlox](https://modrinth.com/mod/phlox): partial → easy
- [Moody Ghasts](https://modrinth.com/mod/moody-ghasts-mod): partial → easy
- [Window to Reality](https://modrinth.com/mod/window-to-reality): hard → partial
- [Alignment Keys](https://modrinth.com/mod/alignment-keys): easy → partial
- [Nico's Super Mods [NSM]](https://modrinth.com/mod/nsm): hard → partial
- [Liminalia](https://modrinth.com/mod/liminalia): hard → easy
- [Ale_256's custom window title](https://modrinth.com/mod/ale_256s-custom-window-title): partial → easy
- [Item Organizer](https://modrinth.com/mod/item-organizer): partial → easy
- [TransLLMate](https://modrinth.com/mod/transllmate): partial → easy
- [Merl Effect](https://modrinth.com/mod/merl-effect): hard → easy
- [Super Drag Drop](https://modrinth.com/mod/superdragdrop): hard → partial
- [Copper Ledgers](https://modrinth.com/mod/copper_ledgers): hard → easy
- [Mild](https://modrinth.com/mod/mild): partial → easy
- [Enchantment Conflict](https://modrinth.com/mod/enchantment-conflict): easy → partial
- [Item Splitter](https://modrinth.com/mod/item-splitter): hard → easy
- [Solace](https://modrinth.com/mod/solace-mod): partial → easy
- [Gizmo's Client Tweaks](https://modrinth.com/mod/gizmos-client-tweaks): hard → partial
- [Skipping Stone](https://modrinth.com/mod/skipping-stone): hard → partial
- [Groovy Mobs](https://modrinth.com/mod/groovy-mobs): hard → easy
- [Dial](https://modrinth.com/mod/dial): easy → partial
- [Dandruff](https://modrinth.com/mod/dandruff): hard → easy
- [MagicChants](https://modrinth.com/mod/magicchants): partial → easy
- [old-gui](https://modrinth.com/mod/old-gui): hard → partial
- [Verdant Harvest](https://modrinth.com/mod/verdant-harvest): partial → easy
- [Void Inputs Are No More](https://modrinth.com/mod/void-inputs-are-no-more): partial → easy
- [MaxFastBuild](https://modrinth.com/mod/maxfastbuild): partial → easy
- [MeowConfig](https://modrinth.com/mod/meowconfig): easy → partial
- [AE2 Storage Warnings](https://modrinth.com/mod/ae2-storage-warnings): easy → partial
- [Emacs Input](https://modrinth.com/mod/emacsinput): hard → partial
- [Mega Breaker Tools](https://modrinth.com/mod/mega-breaker-tools): hard → partial
- [AnyTranslation](https://modrinth.com/mod/anytranslation): hard → easy
- [Command R](https://modrinth.com/mod/command-r): hard → partial
- [RaindayFanFeatures](https://modrinth.com/mod/raindayfanfeatures): hard → easy
- [Easy Mod Commands (EMC)](https://modrinth.com/mod/easy-mod-commands): easy → partial
- [Machine Metrics](https://modrinth.com/mod/machine-metrics): easy → partial
- [Mending Tracker](https://modrinth.com/mod/mending-tracker): partial → easy
- [Deplete Tell](https://modrinth.com/mod/deplete-tell): easy → partial
- [Jabs Fixed Combat](https://modrinth.com/mod/jabs-fixed-combat): hard → partial
- [Adrenalin](https://modrinth.com/mod/adrenalin): partial → easy
- [No combat Logging](https://modrinth.com/mod/no-combat-logging): partial → easy
- [Safe Offhand](https://modrinth.com/mod/safeoffhand): partial → easy
- [Fabristrate](https://modrinth.com/mod/fabristrate): partial → easy
- [Mitra's Auto Sprinter](https://modrinth.com/mod/mitrasautosprinter): easy → partial
- [KeyDisable](https://modrinth.com/mod/keydisable): hard → partial
- [Untitled Duck Mod x Pets Mod](https://modrinth.com/mod/untitledduckmod-x-pets-mod): easy → partial
- [New Treasure Maps](https://modrinth.com/mod/new-treasure-maps): hard → easy
- [Warped Wart](https://modrinth.com/mod/warped-wart): partial → easy
- [new dimension](https://modrinth.com/mod/newdimension): partial → easy
- [Hopeful: Evenly](https://modrinth.com/mod/hopeful-evenly): partial → easy
- [Shulker Palette](https://modrinth.com/mod/shulker-palette): hard → partial
- [Loot Protection](https://modrinth.com/mod/loot-protection): easy → partial
- [Pj's Enhanced Gold](https://modrinth.com/mod/pjs-enhanced-gold): partial → easy
- [TrackView](https://modrinth.com/mod/trackview): easy → partial
- [Mnazz's Quality of Life](https://modrinth.com/mod/mqol): easy → partial
- [Show & Tell](https://modrinth.com/mod/show-and-tell): easy → partial
- [Assorted Colorizer](https://modrinth.com/mod/assorted-colorizer): hard → partial
- [Client Auto Respawn](https://modrinth.com/mod/client-auto-respawn): partial → easy
- [Mod Menu Click Sound Fix](https://modrinth.com/mod/mod-menu-click-sound-fix): hard → partial
- [wet-sand-dedicated-server-fix](https://modrinth.com/mod/wet-sand-dedicated-server-fix): partial → easy
- [eXc SolarCraft](https://modrinth.com/mod/exc-solarcraft): hard → easy
- [Simple Fullbright](https://modrinth.com/mod/simple-fullbright_): partial → easy
- [Nicephore](https://modrinth.com/mod/nicephore): easy → partial
- [Assorted Hammers](https://modrinth.com/mod/assorted-hammers): easy → partial
- [Paintbrush](https://modrinth.com/mod/paintbrushmod): partial → easy
- [Hoe Enchants+](https://modrinth.com/mod/hoe-enchants): hard → easy
- [MCGit](https://modrinth.com/mod/mcgit): easy → partial
- [BTL Potion of Haste](https://modrinth.com/mod/btl-potion-of-haste): hard → easy
- [MicroTimingReplay](https://modrinth.com/mod/microtimingreplay): hard → partial
- [Piku](https://modrinth.com/mod/piku): hard → partial
- [Clear Chat](https://modrinth.com/mod/clear-chat): hard → easy
- [Pointless Piglins](https://modrinth.com/mod/pointless-piglins): partial → easy
- [Container Search](https://modrinth.com/mod/container-search-vethre): hard → easy
- [immobilize happy ghast](https://modrinth.com/mod/immobilize-happy-ghast): partial → easy
- [DreamVoice](https://modrinth.com/mod/dreamvoice): hard → partial
- [Custom totems](https://modrinth.com/mod/custom-totems-uxine): easy → partial
- [QuickStacks](https://modrinth.com/mod/quickstacks): partial → easy
- [Alphastic Skies](https://modrinth.com/mod/alphastic-skies): partial → easy
- [mc-traffic-control](https://modrinth.com/mod/mc-traffic-control): hard → partial
- [Smart Item Highlight](https://modrinth.com/mod/smart-item-highlight): hard → easy
- [Discify](https://modrinth.com/mod/discify-2): easy → partial
- [Qubit Anvil](https://modrinth.com/mod/qubit-anvil): partial → easy
- [MatchHUD](https://modrinth.com/mod/matchhud): hard → easy
- [Large Chests on Boats!](https://modrinth.com/mod/large-chests-on-boats): partial → easy
- [Anvil Insight](https://modrinth.com/mod/anvil-insights): partial → easy
- [Zombification Potion](https://modrinth.com/mod/zombification-potion): hard → partial
- [Mitchell's Sunflowers](https://modrinth.com/mod/mitchells-sunflowers): partial → easy
- [Fab's Server Tweaks](https://modrinth.com/mod/fabs-server-tweaks): hard → partial
- [Dynamic Crates](https://modrinth.com/mod/dynamic-crates): easy → partial
- [Crop Sentinel](https://modrinth.com/mod/crop-sentinel): partial → easy
- [Ballistics](https://modrinth.com/mod/ballistics): hard → easy
- [Ironman Profit Tracker](https://modrinth.com/mod/ironman-profit-tracker): easy → partial
- [Dynamic Fire Visuals](https://modrinth.com/mod/dynamic-fire-visuals): partial → easy
- [Sweetmilk](https://modrinth.com/mod/sweetmilk): partial → easy
- [Hide Me](https://modrinth.com/mod/hide-me): easy → partial
- [Frequent Block Picker](https://modrinth.com/mod/frequent-block-picker): hard → easy
- [HappyLink](https://modrinth.com/mod/happylink): hard → easy
- [Inventory Wallpaper](https://modrinth.com/mod/inventory-wallpaper): hard → easy
- [Assorted Spikes](https://modrinth.com/mod/assorted-spikes): easy → partial
- [BetterChat](https://modrinth.com/mod/better_chat): hard → easy
- [An Adventure for Two](https://modrinth.com/mod/an-adventure-for-two): easy → partial
- [Map Face](https://modrinth.com/mod/map-face): partial → easy
- [Assorted Staffs](https://modrinth.com/mod/assorted-staffs): hard → partial
- [Swappy](https://modrinth.com/mod/swappy): partial → easy
- [QuietFrame](https://modrinth.com/mod/quietframe): partial → easy
- [Assorted Fan](https://modrinth.com/mod/assorted-fan): easy → partial
- [Star Orbs](https://modrinth.com/mod/star-orbs): hard → easy
- [Oogabooga: The Terminator](https://modrinth.com/mod/oogabooga-the-terminator): hard → easy
- [Quick Shulker modern port](https://modrinth.com/mod/quick-shulker-modern-port): partial → easy
- [Let Me Here](https://modrinth.com/mod/let-me-here): hard → partial
- [Connector Recipe Bridge](https://modrinth.com/mod/connector-recipe-bridge): hard → partial
- [Vanilla Block Variants](https://modrinth.com/mod/vanilla-block-variants): partial → easy
- [kLib](https://modrinth.com/mod/klib): partial → easy
- [Twill](https://modrinth.com/mod/twill): hard → partial
- [Assorted Sensors](https://modrinth.com/mod/assorted-sensors): hard → partial
- [Parley](https://modrinth.com/mod/parley): hard → easy
- [Freecam (MoonVale)](https://modrinth.com/mod/freecam-moonvale): hard → partial
- [ZWHelper](https://modrinth.com/mod/zwhelper): hard → partial
- [Jabs Fixed Mobs and Blocks](https://modrinth.com/mod/jabs-fixed-mobs-and-blocks): hard → partial
- [Ez Coordinates](https://modrinth.com/mod/ez-coordinates): easy → partial
- [LegacySneak](https://modrinth.com/mod/legacysneak): hard → partial
- [Lost Souls](https://modrinth.com/mod/lost-souls-talek): partial → easy
- [Grounds Connect](https://modrinth.com/mod/grounds-connect): hard → partial
- [AirWebDisplay](https://modrinth.com/mod/airwebdisplay): easy → partial
- [Assorted Paint](https://modrinth.com/mod/assorted-paint): easy → partial
- [MCA Reborn:Supermarket Life](https://modrinth.com/mod/mca-rebornsupermarket-life): easy → partial
- [Overworld Obtainable Ores](https://modrinth.com/mod/overworld-obtainable-ores): partial → easy
- [Plurify](https://modrinth.com/mod/plurify): partial → hard
- [Immortal Snail Mod](https://modrinth.com/mod/immortal-snail-mod): hard → easy
- [Meshify](https://modrinth.com/mod/meshify): hard → partial
- [Cobbled Stone & Mixed Blocks (Cobblestoney)](https://modrinth.com/mod/cobblestoney): easy → partial
- [Block Outline](https://modrinth.com/mod/block-outline-nymnux): easy → partial
- [RTN`s PALM Auth](https://modrinth.com/mod/rtns-palm-auth): easy → partial
- [VoidBeam](https://modrinth.com/mod/voidbeam): partial → easy
- [RS Storage Wanings](https://modrinth.com/mod/rs-storage-wanings): easy → partial
- [ShiftClickFix](https://modrinth.com/mod/shiftclickfix): partial → easy
- [Re:JAOPCA Singularities](https://modrinth.com/mod/re-jaopca-singularities): easy → partial
- [F3 Spec Changer](https://modrinth.com/mod/f3-spec-changer): partial → easy
- [Descent into the Realm, Forsaken](https://modrinth.com/mod/descent-into-the-realm-forsaken): partial → easy
- [Book Scroll](https://modrinth.com/mod/book-scroll-enc): hard → easy
- [CrispScale](https://modrinth.com/mod/crispscale): partial → hard
- [Craftable Light Blocks](https://modrinth.com/mod/craftable-light-blocks-von_to): hard → partial
- [Echo Relics](https://modrinth.com/mod/echo-relics): partial → easy
- [VillagersB](https://modrinth.com/mod/villagersb): partial → easy
- [Journey Creative Back2Fabric](https://modrinth.com/mod/journey-creative-back2fabric): hard → easy
- [Auto Music](https://modrinth.com/mod/auto-music): easy → partial
- [DoubaoAI](https://modrinth.com/mod/doubaoai): hard → partial
- [Assorted Portable Workbench](https://modrinth.com/mod/assorted-portable-workbench): easy → partial
- [byDennyys Mod](https://modrinth.com/mod/bydennyys-mod): partial → hard
- [3D Printer](https://modrinth.com/mod/3dprinter): partial → easy
- [Push and Punch](https://modrinth.com/mod/push-and-punch): hard → easy
- [NES Via Bridge](https://modrinth.com/mod/nes-via-bridge): easy → partial
- [SmashCraft](https://modrinth.com/mod/smashcraft): hard → easy
- [Most Important Question](https://modrinth.com/mod/most-important-question): easy → partial
- [[BW] Better Whispers](https://modrinth.com/mod/better-whispers): partial → easy
- [BetterShearing](https://modrinth.com/mod/bettershearing): partial → easy
- [Traveller's Titles](https://modrinth.com/mod/travellers-titles): partial → easy
- [Waste Not](https://modrinth.com/mod/waste-not): partial → easy
- [Bucket Fixes](https://modrinth.com/mod/bucket-fixes): partial → easy
- [Fire Sprinkler](https://modrinth.com/mod/fire-sprinkler): partial → easy
- [Override Time](https://modrinth.com/mod/override-time): partial → easy
- [PlayerActionLogger (PAL)](https://modrinth.com/mod/playeractionlogger): partial → easy
- [e4steam Friends](https://modrinth.com/mod/e4steam-friends): easy → partial
- [Phantom](https://modrinth.com/mod/phantom-addon): easy → partial
- [Bodyguard Reinvented](https://modrinth.com/mod/bodyguard-reinvented): hard → partial
- [Warping Ocular](https://modrinth.com/mod/warping-ocular): hard → easy
- [Block Furnace](https://modrinth.com/mod/block-furnace): partial → easy
- [Donation Alerts: Integrated!](https://modrinth.com/mod/da-integration): hard → partial
- [BetterChatReborn](https://modrinth.com/mod/betterchatreborn): hard → partial
- [Raw Ice Ether](https://modrinth.com/mod/raw-ice-ether): partial → easy
- [Stacked Actionbar Messages](https://modrinth.com/mod/stacked-actionbar-messages): partial → easy
- [Enchanting Runes](https://modrinth.com/mod/enchanting-runes): easy → partial
- [Shulker Stalker](https://modrinth.com/mod/shulkerstalker): easy → partial
- [Inventory++](https://modrinth.com/mod/inventory): hard → easy
- [Mouse 4 as back](https://modrinth.com/mod/mouse-4-as-back): partial → easy
- [TinyDebug](https://modrinth.com/mod/tinydebug): partial → easy
- [No MineStrator Ads](https://modrinth.com/mod/no-minestrator-ads): partial → easy
- [The World Has Achievements](https://modrinth.com/mod/the-world-has-achievements): hard → partial
- [BSCM](https://modrinth.com/mod/bscm): easy → partial
- [Assorted Damage Numbers](https://modrinth.com/mod/assorted-damage-numbers): easy → partial
- [Sulfur Cubed](https://modrinth.com/mod/sulfur-cubed): partial → easy
- [Brewing Recipes](https://modrinth.com/mod/brewingrecipes): hard → easy
- [Argus](https://modrinth.com/mod/olympus-argus): easy → partial
- [Keyed Bundles](https://modrinth.com/mod/keyed-bundles): partial → easy
- [Applied Smelting](https://modrinth.com/mod/appliedsmelting): hard → partial
- [Illuminate](https://modrinth.com/mod/illuminate-rgb): hard → partial
- [Assorted Time](https://modrinth.com/mod/assorted-time): easy → partial
- [Tea Paradise](https://modrinth.com/mod/tea-paradise): hard → partial
- [BetterIRC](https://modrinth.com/mod/betterirc): easy → partial
- [Complete Slab](https://modrinth.com/mod/complete-slab): partial → easy
- [Assorted Gravity](https://modrinth.com/mod/assorted-gravity): easy → partial
- [Dynamo](https://modrinth.com/mod/dynamo): easy → partial
- [Kossman's Offhand Fix](https://modrinth.com/mod/kossmans-offhand-fix): partial → easy
- [More Sulfur Stuff](https://modrinth.com/mod/more-sulfur-stuff): partial → easy
- [The Banhammer](https://modrinth.com/mod/the-banhammer): hard → easy
- [Hreturn](https://modrinth.com/mod/hreturn): partial → easy
- [KittyMod](https://modrinth.com/mod/kittymod): easy → partial
- [Electron](https://modrinth.com/mod/electron_wheatbread11): partial → easy
- [PotionView](https://modrinth.com/mod/potionview): easy → partial
- [Ghilliesuit](https://modrinth.com/mod/ghilliesuit): partial → easy
- [a_mod](https://modrinth.com/mod/a_mod-cleaned): hard → easy
- [NotifReminder](https://modrinth.com/mod/notifreminder): partial → easy
- [Flap](https://modrinth.com/mod/flap): easy → partial
- [Chat Channel](https://modrinth.com/mod/chat-channel): easy → partial
- [Ghost Sky](https://modrinth.com/mod/ghost-sky): hard → partial
- [Rebased Numbers](https://modrinth.com/mod/rebased_numbers): hard → partial
- [Kursive](https://modrinth.com/mod/kursive): hard → partial
- [TablistPlus](https://modrinth.com/mod/tablistpins): hard → easy
- [Death Note MC](https://modrinth.com/mod/death-note-mc): partial → easy
- [ChestDiff](https://modrinth.com/mod/chestdiff): partial → easy
- [Fabled Red Dragon](https://modrinth.com/mod/fabled-red-dragon): partial → easy
- [Carpet's Trims & More](https://modrinth.com/mod/carpets-random-stuff): partial → easy
- [Sorter](https://modrinth.com/mod/sorter): hard → easy
- [Arc's Dutiful Armor](https://modrinth.com/mod/arcs-dutiful-armor): partial → easy
- [Haven't I Seen This Before?](https://modrinth.com/mod/histb): easy → partial
- [GhostBulb](https://modrinth.com/mod/ghostbulb): hard → partial
- [Etchrara](https://modrinth.com/mod/etchrara): easy → partial
- [Chat autocomplete](https://modrinth.com/mod/chat-autocomplete): partial → easy
- [Tool Angel](https://modrinth.com/mod/toolangel): hard → easy
- [Europium](https://modrinth.com/mod/europium-mod): partial → easy
- [The Twelve Talismans](https://modrinth.com/mod/the-twelve-talismans): partial → easy
- [WhenThePigsFly](https://modrinth.com/mod/whenthepigsfly): partial → easy
- [Chest Frame+](https://modrinth.com/mod/chest-frame-plus): partial → easy
- [Villager Enhanced](https://modrinth.com/mod/villager-enhanced): partial → easy
- [Ophiopogon Wooden Anvil](https://modrinth.com/mod/ophiopogon-wooden-anvil): partial → easy
- [Click Ignoring](https://modrinth.com/mod/click-ignoring): partial → easy
- [Woalk's Glass Doors](https://modrinth.com/mod/woalk-glass-doors): partial → easy
- [Sponge Plus](https://modrinth.com/mod/sponge-plus): partial → easy
- [PeterWolf's Replay Orbit Camera](https://modrinth.com/mod/peterwolfs-replay-orbit-camera): easy → partial
- [JMCC Value Converter](https://modrinth.com/mod/jmccvalueconverter): partial → easy
- [New Super Player Ladder](https://modrinth.com/mod/nsplmc): easy → partial
- [fishstiz' Game Rules](https://modrinth.com/mod/fishstiz-gamerules): hard → partial
- [Starter Pearl](https://modrinth.com/mod/starterpearl): partial → easy
- [Enhanced Elytras](https://modrinth.com/mod/enhanced-elytras): partial → easy
- [Dimension Spawn](https://modrinth.com/mod/dimension-spawn): partial → easy
- [Woalk Datafixer](https://modrinth.com/mod/woalk-datafixer): hard → partial
- [The Blue Forest](https://modrinth.com/mod/the-blue-forest): partial → easy
- [Compass Improvements](https://modrinth.com/mod/compass-improvements): partial → easy
- [MidiChat](https://modrinth.com/mod/midichat): easy → partial
- [Cube infection](https://modrinth.com/mod/cube-infection-hypotenuse): hard → partial
- [Mob Loot Rebalance](https://modrinth.com/mod/mob_loot_rebalance): partial → easy
- [JEI Groups](https://modrinth.com/mod/jei-groups): easy → partial
- [Rhizome](https://modrinth.com/mod/rhizome-hsg): easy → partial
- [Bricks Plus](https://modrinth.com/mod/bricksplus): partial → easy
- [Mods Updater](https://modrinth.com/mod/mods_updater): hard → partial
- [CheapAway](https://modrinth.com/mod/cheapaway): easy → partial
- [Invisible Item Frames](https://modrinth.com/mod/invisible-item-frames-von_to): hard → partial
- [All Hostile Mobs](https://modrinth.com/mod/all-hostile-mobs): partial → easy
- [Mossy Mayhem](https://modrinth.com/mod/mossy-mayhem): partial → easy
- [Box Outlines Api](https://modrinth.com/mod/box-outlines-api): easy → partial
- [Shift Click Villager Trading](https://modrinth.com/mod/shift-click-villager-trading): easy → partial
- [HereBeDoragons](https://modrinth.com/mod/herebedoragons): partial → easy
- [Mellifera](https://modrinth.com/mod/mellifera): hard → partial
- [The Chroma Grove](https://modrinth.com/mod/the-chroma-grove): partial → easy
- [Progression Plus](https://modrinth.com/mod/progressionplusmod): partial → easy
- [Introspective Comparator](https://modrinth.com/mod/introspective-comparator): partial → easy
- [Styhidden](https://modrinth.com/mod/styhidden): hard → easy
- [NetMusic:CD Preview](https://modrinth.com/mod/netmusiccd-preview): easy → partial
- [PPL PYKA](https://modrinth.com/mod/ppl-pyka): partial → easy
- [World Date Formatter](https://modrinth.com/mod/world-date-formatter): hard → partial
- [Titlescreen Fixer](https://modrinth.com/mod/titlescreenfixer): hard → partial
- [LPCCarpetAddition](https://modrinth.com/mod/lpccarpetaddition): hard → partial
- [Soul Tracker](https://modrinth.com/mod/soul-tracker): partial → easy
- [Crystallized: Sapphire](https://modrinth.com/mod/tryinc-sapphire): easy → partial
- [Locatix](https://modrinth.com/mod/locatix): partial → easy
- [XRush](https://modrinth.com/mod/xrush): hard → partial
- [Magnetized](https://modrinth.com/mod/magnetized-from-maxitaxi1): easy → partial
- [TurtlesAndMore](https://modrinth.com/mod/turtles-and-more): partial → easy
- [Tungsten Construction](https://modrinth.com/mod/tungsten-construction): partial → easy
- [Sighte Addons](https://modrinth.com/mod/sighteaddons): hard → partial
- [Milkable Ghast](https://modrinth.com/mod/milkable-ghast): easy → partial
- [Directional Beacon Beams](https://modrinth.com/mod/directional-beacon-beams): partial → easy
- [No Terminal Tooltips](https://modrinth.com/mod/notermtooltip): easy → partial
- [chest caravan](https://modrinth.com/mod/chest-caravan): partial → easy
- [AE Dynamics](https://modrinth.com/mod/ae-dynamics): hard → partial
- [Smart Inventory](https://modrinth.com/mod/smart-inventory): hard → easy
- [Quick Sort](https://modrinth.com/mod/kerlos-quick-sort): partial → easy
- [Peakagens](https://modrinth.com/mod/peakagens): hard → easy
- [Chat Indolence](https://modrinth.com/mod/chat-indolence): easy → partial
- [Sprint n' Sneak HUD](https://modrinth.com/mod/sprint-n-sneak-hud): partial → easy
- [Hunger Reborn](https://modrinth.com/mod/hungerreborn): partial → easy
- [Voice Messages Transcriber](https://modrinth.com/mod/voicemessagestranscriber): hard → partial
- [Bird's Backpacks](https://modrinth.com/mod/birds-backpacks): partial → easy
- [Cactus-Clickgui](https://modrinth.com/mod/cactus-clickgui): easy → partial
- [New Horizons Coins](https://modrinth.com/mod/new-horizons-coins): partial → easy
- [Zero Inmunity](https://modrinth.com/mod/zero-inmunity): easy → partial
- [Dynamic Chests](https://modrinth.com/mod/dynamic-chests): partial → easy
- [Defalt's AutoTorch Reforged](https://modrinth.com/mod/defalts-autotorch-reforged): easy → partial
- [Netherwart Guardian](https://modrinth.com/mod/netherwart-guardian): partial → easy
- [Radium Scoreboard Spoofer](https://modrinth.com/mod/radium-scoreboard-spoofer): hard → partial
- [Frencore's Silkbound](https://modrinth.com/mod/frencores-silkbound): partial → easy
- [Visible Librarian Trades](https://modrinth.com/mod/visible-librarian-trades): partial → easy
- [Arrow Railgun](https://modrinth.com/mod/arrow-railgun): partial → easy
- [JourneyMap Land Registry](https://modrinth.com/mod/journeymap-land-registry): easy → partial
- [Protoncracker Engine](https://modrinth.com/mod/protoncracker-engine): hard → easy
- [Wheelboat](https://modrinth.com/mod/wheelboat): partial → easy
- [Flight Potions](https://modrinth.com/mod/flight-potions): hard → easy
- [End Portal Calculator](https://modrinth.com/mod/endportalcalculator): partial → easy
- [Crystal Components](https://modrinth.com/mod/crystal-components): partial → easy
- [GemCraft](https://modrinth.com/mod/gemcraft): partial → easy
- [Music Notifications](https://modrinth.com/mod/musicnotifications): partial → easy
- [Polite Creeper](https://modrinth.com/mod/polite-creeper): partial → easy
- [SealyMod](https://modrinth.com/mod/sealymod): easy → partial
- [Soups & Sandwiches!](https://modrinth.com/mod/soups-sandwiches): partial → easy
- [Nature Reborn](https://modrinth.com/mod/nature_reborn): partial → easy
- [EnchView](https://modrinth.com/mod/enchview): hard → easy
- [TGZJDV'S Chat](https://modrinth.com/mod/tgzjdvs-chat): partial → easy
- [Forged In Damasucs (Now on 1.21.1)](https://modrinth.com/mod/forged-in-damasucs): hard → partial
- [SOI (Splash Of Ideas)](https://modrinth.com/mod/soi-splash-of-ideas): partial → easy
- [Chaos Size](https://modrinth.com/mod/chaos-size): hard → easy
- [Genie Lamp Unofficial  port](https://modrinth.com/mod/genie-lamp-1.21.1-neoforge-port): easy → partial
- [Polypore](https://modrinth.com/mod/polypore): hard → partial
- [Brewing Extension](https://modrinth.com/mod/brewing-extension): hard → easy
- [GG Aura](https://modrinth.com/mod/gg-aura): hard → easy
- [RMC Server Mod](https://modrinth.com/mod/rmc-server-mod): partial → easy
- [Inventory Manager](https://modrinth.com/mod/johnseagull-inventory-manager): partial → easy
- [Chekushka (Only Rus)](https://modrinth.com/mod/chekushka-only-rus): partial → easy
- [Vertumnalia](https://modrinth.com/mod/vertumnalia): partial → easy
- [Disable Command History](https://modrinth.com/mod/disable-command-history): hard → partial
- [Dab](https://modrinth.com/mod/dab-mod): partial → easy
- [Extra Potions](https://modrinth.com/mod/extra-potions): hard → partial
- [Scyap's Fog Begone Mod](https://modrinth.com/mod/scyap-fog-begone-mod): partial → easy
- [Elytra flight plugin (CraftAttack)](https://modrinth.com/mod/elytra-flight-plugin-craftattack): partial → easy
- [Make Me A Block](https://modrinth.com/mod/make-me-a-block): partial → easy
- [Ledger for singleplayer](https://modrinth.com/mod/ledger-for-singleplayer): hard → partial
- [AltCraft](https://modrinth.com/mod/altcraft): partial → easy
- [ThrowAnything - mod](https://modrinth.com/mod/throwanything-mod): hard → partial
- [Extend ruby](https://modrinth.com/mod/extend-ruby): partial → easy
- [Swimcraft](https://modrinth.com/mod/swimcraft): easy → partial
- [Smart Maid](https://modrinth.com/mod/smartmaid): hard → partial
- [Ghast Glide](https://modrinth.com/mod/ghast-glide): hard → partial
- [Minecraft Dungeons 2 style note blocks](https://modrinth.com/mod/minecraft-dungeons-2-style-note-blocks): partial → easy
- [Enchanted UI](https://modrinth.com/mod/enchanted-ui): partial → easy
- [FloofyCloud](https://modrinth.com/mod/floofycloud): hard → easy
- [Sodiboost](https://modrinth.com/mod/sodiboost): partial → easy
- [Colored Obsidian Plus](https://modrinth.com/mod/colored-obsidian-plus): partial → easy
- [mm fix(mac mouse scroll)](https://modrinth.com/mod/mm-fixmac-mouse-scroll): partial → easy
- [Ravenfart](https://modrinth.com/mod/ravenfart): hard → easy
- [Zero Day Mod](https://modrinth.com/mod/zero-day-mod): partial → easy
- [VoidWeaverMod](https://modrinth.com/mod/voidweavermod): hard → partial
- [TacticalTorch-Shoot, Strike, and Ignite Enemies.](https://modrinth.com/mod/tacticaltorch-shoot-strike-and-ignite-enemies.): partial → easy
- [SAKChat](https://modrinth.com/mod/sakchat): hard → easy
- [Tater](https://modrinth.com/mod/tater): easy → partial
- [whois](https://modrinth.com/mod/who_is): partial → easy
- [Elemental-ish](https://modrinth.com/mod/elemental-ish): partial → easy
- [Material Preparer](https://modrinth.com/mod/material-preparer): partial → easy
- [Paxton's Stuff](https://modrinth.com/mod/paxtons-stuff): hard → partial
- [Mysli](https://modrinth.com/mod/mysli): hard → easy
- [IgnoreX](https://modrinth.com/mod/ignorex): partial → easy
- [MathCraft](https://modrinth.com/mod/mathcraft): hard → easy
- [LazyBaller](https://modrinth.com/mod/lazyballer): hard → easy
- [CGC Compat: Revive](https://modrinth.com/mod/cgc-compat-revive): easy → partial
- [Dziobakowsky Pack - Ores](https://modrinth.com/mod/dziobakowsky-pack-ores): partial → easy
- [Reassurance Bucket](https://modrinth.com/mod/reassurance-bucket): partial → easy
- [Simple Web Shooter](https://modrinth.com/mod/simple-web-shooter): hard → easy
- [EasyRPC](https://modrinth.com/mod/easyrpc): easy → partial
- [Clock Mod](https://modrinth.com/mod/clock-mod): partial → easy
- [Dimesktop Icon](https://modrinth.com/mod/dimesktop-icon): partial → easy
- [Void Sky fix](https://modrinth.com/mod/void-sky-fix): partial → easy
- [Nana's More Tools](https://modrinth.com/mod/nanas-more-tools): partial → easy
- [Chicken Wars](https://modrinth.com/mod/chickenwars): partial → easy
- [InfectCraft](https://modrinth.com/mod/infectcraft): hard → partial
- [Open Logs Button](https://modrinth.com/mod/open-logs-button): hard → easy
- [67 Mod](https://modrinth.com/mod/mod-67): hard → partial
- [Configurable Reconnect](https://modrinth.com/mod/configurable-reconnect): partial → easy
- [Camera Circles](https://modrinth.com/mod/camera-circles): easy → partial
- [A Few More Axes](https://modrinth.com/mod/a-few-more-axes): hard → easy
- [FitFov](https://modrinth.com/mod/fitfov): partial → easy
- [candy world](https://modrinth.com/mod/candyworld): partial → easy
- [Prospecting](https://modrinth.com/mod/prospecting): partial → easy
- [NULLPOINTER HORROR](https://modrinth.com/mod/nullpointer-horror): partial → easy
- [Gardnercraft Mod](https://modrinth.com/mod/gardnercraft-mod): easy → partial
- [ReallyBouncyBalls](https://modrinth.com/mod/reallybouncyballs): partial → easy
- [Pat Potion](https://modrinth.com/mod/pat-potion): hard → partial
- [MC-307012-Fix (Legacy)](https://modrinth.com/mod/mc-307012-fix): hard → partial
- [Turtle World Name](https://modrinth.com/mod/turtle-world-name): partial → easy
- [Frogite Ore Expansion](https://modrinth.com/mod/frogite-ore-expansion): partial → easy
- [Everyone Is a Creeper](https://modrinth.com/mod/everyone-is-a-creeper): partial → easy
- [StablePortal](https://modrinth.com/mod/stableportal): partial → easy
- [PunchList](https://modrinth.com/mod/punchlist): easy → partial
- [Bottle o' Ghast](https://modrinth.com/mod/bottle-o-ghast): partial → easy
- [Overlay Stats (Original)](https://modrinth.com/mod/overlay-stats): hard → easy
- [InGameBlocks](https://modrinth.com/mod/ingameblocks): hard → easy
- [SSCapezz](https://modrinth.com/mod/sscapezz): partial → easy
- [Veyl](https://modrinth.com/mod/veyl): partial → easy
- [Ore's O' Plenty](https://modrinth.com/mod/ores-o-plenty): partial → easy
- [MINONWERE](https://modrinth.com/mod/minonwere): partial → easy
- [Potato Bread](https://modrinth.com/mod/potato-bread): easy → partial
- [Seamly's Enderite Mod](https://modrinth.com/mod/enderite-mod-seamly): partial → easy
- [Action Regulator](https://modrinth.com/mod/actionregulator): easy → partial
- [Wheelbarrow Forked](https://modrinth.com/mod/wheelbarrow-forked): hard → easy
- [ChatTranslator](https://modrinth.com/mod/chattranslator-hushfox): hard → easy
- [Food Vendors](https://modrinth.com/mod/food-vendors): partial → easy
- [Wacky Enchantments](https://modrinth.com/mod/wacky-enchants): hard → easy
- [More Terracotta](https://modrinth.com/mod/more-terracotta): partial → easy
- [XP% (XPPercent)](https://modrinth.com/mod/xppercent): partial → easy
- [KotlinMCUI-Backend (Port)](https://modrinth.com/mod/kotlinmcui-backend-port): easy → partial
- [Both Hands at a Time](https://modrinth.com/mod/bothhandsatatime): partial → easy
- [Trapdoor Helper](https://modrinth.com/mod/trapdoor-helper): hard → easy
- [Vanilla Helper](https://modrinth.com/mod/vanilla-helper): hard → easy
- [One More Dungeon](https://modrinth.com/mod/one-more-dungeon): hard → partial
- [FriendChat](https://modrinth.com/mod/friendchat): hard → easy
- [Tepox Cosmetic Armor](https://modrinth.com/mod/tepox-cosmetic-armor): hard → easy
- [Strange weapons](https://modrinth.com/mod/strange-weapons): partial → easy
- [Big Tooltip Window](https://modrinth.com/mod/big-tooltip-window): easy → partial
- [EMF - Elements More Features](https://modrinth.com/mod/emf-elements-more-features): hard → partial
- [Lost In Time](https://modrinth.com/mod/lostintime): hard → partial
- [Moku Treasure Hunt](https://modrinth.com/mod/moku-treasure-hunt): partial → easy
- [Value Unlocker](https://modrinth.com/mod/value-unlocker): hard → partial
- [Sweeping View](https://modrinth.com/mod/sweeping-view): partial → easy
- [Mercenaries](https://modrinth.com/mod/mercenaries): hard → partial
- [Chat Utils](https://modrinth.com/mod/chat-utils): hard → easy
- [BookImages](https://modrinth.com/mod/bookimages): partial → easy
- [Elytra Cape Item Mod](https://modrinth.com/mod/elytra-cape-item-mod): hard → easy
- [Another Dynamics](https://modrinth.com/mod/another-dynamics): hard → partial
- [Strippable Mushroom Blocks](https://modrinth.com/mod/strippable-mushroom-blocks): easy → partial
- [Always Show Debug Info](https://modrinth.com/mod/always-show-debug-information): hard → easy
- [Animal Weights](https://modrinth.com/mod/animal-weights): partial → easy
- [NoString](https://modrinth.com/mod/nostrings): hard → partial
- [Sunflower](https://modrinth.com/mod/sunflower-_eeast): hard → partial
- [helpinghand](https://modrinth.com/mod/helpinghand): hard → easy
- [Jobs+ Harvest Addon](https://modrinth.com/mod/jobs-harvest-addon): easy → partial
- [Bottomless Ocean mod](https://modrinth.com/mod/bottomless-ocean-mod): hard → easy
- [BIG DOG！-大狗！](https://modrinth.com/mod/big-dog-): partial → easy
- [DiamondChat](https://modrinth.com/mod/diamondchat): hard → partial
- [Horizontal Completions](https://modrinth.com/mod/horizontal-completions): hard → partial
- [The Pirates Islands](https://modrinth.com/mod/the-pirate-islands): can't port (license) → easy
- [Playtime Enhanced](https://modrinth.com/mod/playtime-enhanced): easy → partial
- [The Star Wars Mod](https://modrinth.com/mod/tswm): hard → partial
- [Skyblock: End Expansion](https://modrinth.com/mod/sbex): partial → easy
- [NikiBroPol Vanilla Plus (nbpvanillaplus)](https://modrinth.com/mod/nikibropol-vanilla-plus): hard → partial
- [EvenBetterVoiceGroups](https://modrinth.com/mod/evenbettervoicegroups): easy → partial
- [BetterOverworld](https://modrinth.com/mod/betteroverworld): hard → partial
- [Sculk Horde Updated (Unofficial)](https://modrinth.com/mod/sculk-horde-updated): hard → partial
- [Colorful Glowsticks](https://modrinth.com/mod/colorful-glowsticks): easy → partial
- [DisplaySomethingCool](https://modrinth.com/mod/displaysomethingcool): easy → partial
- [ales' Magma Walker](https://modrinth.com/mod/ales-magma-walker): partial → easy
- [Ku's Missions](https://modrinth.com/mod/kus-missions): partial → easy
- [BetraWarp: Compass](https://modrinth.com/mod/betrawarp-compass): easy → partial
- [AreaX](https://modrinth.com/mod/areax): easy → partial
- [Dragon's Corpse](https://modrinth.com/mod/dragonscorpse): partial → easy
- [Lightbox](https://modrinth.com/mod/lightbox): partial → easy
- [SeeU Extra](https://modrinth.com/mod/seeu-extra): easy → partial
- [TrashCan Utilities](https://modrinth.com/mod/trashcan-utilities): easy → partial
- [PM Messenge](https://modrinth.com/mod/pm-messenge): hard → easy
- [Golden Frontier](https://modrinth.com/mod/golden-frontier): hard → easy
- [MYPer](https://modrinth.com/mod/my-personality): partial → easy
- [Bossborn](https://modrinth.com/mod/bossborn): easy → partial
- [Villager Deeds](https://modrinth.com/mod/villager-deeds): partial → easy
- [Mono Jukebox](https://modrinth.com/mod/mono-jukebox): partial → easy
- [minecraft mob path](https://modrinth.com/mod/minecraft-mob-path): partial → easy
- [ClanCraft Tjifty](https://modrinth.com/mod/clancraft-tjifty): easy → partial
- [CapeCanvas](https://modrinth.com/mod/capecanvas): easy → hard
- [WoalkLib](https://modrinth.com/mod/woalklib): partial → easy
- [Please Crash My Game](https://modrinth.com/mod/please-crash-my-game): partial → easy
- [Packet Catcher](https://modrinth.com/mod/packetcatcher): hard → partial
- [ControllerPlus](https://modrinth.com/mod/controllerplus): easy → partial
- [Trashy deltarune mod](https://modrinth.com/mod/trashy-deltarune-mod): partial → easy
- [Broken Compass Tooltip](https://modrinth.com/mod/broken-compass-tooltip): partial → easy
- [Chemicraft](https://modrinth.com/mod/che-mi-craft): partial → easy
- [MiniTips](https://modrinth.com/mod/minitips): partial → easy
- [AnkiCraft](https://modrinth.com/mod/ankicraft): easy → partial
- [Cooler Tools](https://modrinth.com/mod/coolertools): partial → easy
- [ModSync](https://modrinth.com/mod/modsyncer): partial → easy
- [Simple TPP](https://modrinth.com/mod/simple-tpp): easy → partial
- [vanilias](https://modrinth.com/mod/vanilias): hard → easy
- [LifeLedger](https://modrinth.com/mod/lifeledger): partial → easy
- [Kuudra Block Appearance](https://modrinth.com/mod/kuudra-block-appearance): hard → easy
- [Additional arrows](https://modrinth.com/mod/additional-arrows): partial → easy
- [Netherite Extended](https://modrinth.com/mod/netherite-extended): partial → easy
- [Binding Hands](https://modrinth.com/mod/plasmapuffs-binding-hands): partial → easy
- [One Item](https://modrinth.com/mod/plasmapuffs-one-item): hard → easy
- [Voice Inject](https://modrinth.com/mod/voice-inject): easy → partial
- [better tool](https://modrinth.com/mod/better-tool): partial → easy
- [Obukhovskaya Mineral Water](https://modrinth.com/mod/obukhovskaya-mineral-water): partial → easy
- [More Golden Foods](https://modrinth.com/mod/more-golden-foods): partial → easy
- [Dirt Dirt](https://modrinth.com/mod/dirt-dirt): partial → easy
- [RedPaw's Cookies & More!](https://modrinth.com/mod/redpaws-cookies-more): partial → easy
- [Trusted Links](https://modrinth.com/mod/trusted-links): hard → easy
- [Better AE Cables](https://modrinth.com/mod/better-ae-cables): easy → partial
- [Paxelz](https://modrinth.com/mod/paxelz): partial → easy
- [Speed Grow](https://modrinth.com/mod/speed-grow): partial → easy
- [Ural Mod](https://modrinth.com/mod/ural-mod): partial → easy
- [SYLA (Staining Your Life Away)](https://modrinth.com/mod/syla-staining-your-life-away): partial → easy
- [Lan Server Version](https://modrinth.com/mod/lan-server-version): hard → partial
- [Xibao Fly](https://modrinth.com/mod/xibao-fly): partial → easy
- [Infinities' UI Lib](https://modrinth.com/mod/infinity-ui): hard → partial
- [Ostrich Core (Walruses)](https://modrinth.com/mod/ostrich-core-walruses): partial → easy
- [Just Pick](https://modrinth.com/mod/just-pick): partial → easy
- [hypfix307012fix](https://modrinth.com/mod/hypfix307012fix): hard → partial
- [Player Tasks](https://modrinth.com/mod/player-tasks): hard → easy
- [HyMod-Client](https://modrinth.com/mod/hymod-client): hard → easy
- [RecipeSync](https://modrinth.com/mod/recipesync): partial → easy
- [Dimensional Traders](https://modrinth.com/mod/dimensional-traders): partial → easy
- [Za-Killer Vosk Fabric](https://modrinth.com/mod/za-killer-vosk-fabric): easy → partial
- [Boat Snap](https://modrinth.com/mod/boat-snap): partial → easy
- [Wintery's Dynamic Damage](https://modrinth.com/mod/winterys-dynamic-damage): hard → easy
- [No Inventory Facility](https://modrinth.com/mod/no-inventory-facility): partial → easy
- [more crash [冰冰冰]](https://modrinth.com/mod/crash-crash-crash): partial → easy
- [Noob Warrior](https://modrinth.com/mod/noob-warrior): hard → easy
- [QuickCommandShorcuts (QCS)](https://modrinth.com/mod/qcs): partial → easy
- [SoundLog](https://modrinth.com/mod/soundlog): partial → easy
- [Transdimensional](https://modrinth.com/mod/transdimensional): partial → hard
- [Flashback Iris Hands](https://modrinth.com/mod/flashback-iris-hands): easy → partial
- [Patched](https://modrinth.com/mod/patched-likecapitalism): hard → partial
- [[HSR] Honkai:Star rail Pause Menu](https://modrinth.com/mod/hsr-pause-menu): hard → partial
- [Creative Essential](https://modrinth.com/mod/creative-essential): partial → easy
- [Resonant Weaponry](https://modrinth.com/mod/resonant-weaponry): easy → partial
- [Forceload Tools](https://modrinth.com/mod/forceload-tools): easy → partial
- [Magmatic Fireflies](https://modrinth.com/mod/magmatic-fireflies): hard → partial
- [Life Copy](https://modrinth.com/mod/life-copy): easy → partial
- [Linus Addons](https://modrinth.com/mod/linus-addons): hard → partial
- [songs-of-threekingdoms](https://modrinth.com/mod/songs-of-threekingdoms): partial → easy
- [Auxilio](https://modrinth.com/mod/auxilio): hard → easy
- [Résine Update](https://modrinth.com/mod/rsine-update): partial → easy
- [Funny! Modelified](https://modrinth.com/mod/funny-modelified): partial → easy
- [BiomeTunes](https://modrinth.com/mod/biometunes): partial → easy
- [Capez](https://modrinth.com/mod/capez): partial → easy
- [Woodcutter Block](https://modrinth.com/mod/woodcutter-block): partial → easy
- [Wing Depo](https://modrinth.com/mod/wingdepo): partial → easy
- [HLTBO](https://modrinth.com/mod/hltbo): partial → easy
- [Player Look Indicator](https://modrinth.com/mod/player-look-indicator): partial → easy
- [Real Clock Seasons](https://modrinth.com/mod/real-clock-seasons): partial → easy
- [DYLA (Dyeing Your Life Away)](https://modrinth.com/mod/dyla-dyeing-your-life-away): partial → easy
- [NdRz's weapons](https://modrinth.com/mod/ndrzs-weapons): easy → partial
- [Jokes On you](https://modrinth.com/mod/jokes-on-you): partial → easy
- [Shards & Pieces](https://modrinth.com/mod/shards-pieces): partial → easy
- [Nubert block](https://modrinth.com/mod/nubert-block): partial → easy
- [Resonant Instruments](https://modrinth.com/mod/resonant-instruments): easy → partial
- [Cobblestone Armor](https://modrinth.com/mod/cobblestone-armor-kapioza66): partial → easy
- [Potion Processing](https://modrinth.com/mod/potion-processing): hard → partial
- [Shark Servers](https://modrinth.com/mod/shark-servers): hard → easy
- [End Relay](https://modrinth.com/mod/end-relay): partial → easy
- [NekoJS CSV](https://modrinth.com/mod/nekojs-csv): easy → partial
- [FilesNJS](https://modrinth.com/mod/files-njs): easy → partial
- [Camaell](https://modrinth.com/mod/camaell): hard → easy
- [GinormousTablist](https://modrinth.com/mod/ginormoustablist): hard → partial
- [OreFood](https://modrinth.com/mod/orefood): partial → easy
- [Viewer's Nonsense](https://modrinth.com/mod/viewers-nonsense): partial → easy
- [FarmMergeCraft](https://modrinth.com/mod/farmmergecraft): hard → partial
- [Potion of Flight](https://modrinth.com/mod/potionofflight): hard → partial
- [dragon lore](https://modrinth.com/mod/dragon-lore): partial → easy
- [Lazy Arm Fix](https://modrinth.com/mod/lazy-arm-fix): easy → hard
- [Pack Repos](https://modrinth.com/mod/pack-repos): hard → partial
- [MineFeed](https://modrinth.com/mod/minefeed): hard → easy
- [Starquest](https://modrinth.com/mod/starquest): easy → partial
- [Sam & Sophia: The Mod](https://modrinth.com/mod/sam-and-sophia): partial → easy
- [363changelog](https://modrinth.com/mod/363changelog): hard → easy
- [Blockberg Terminal](https://modrinth.com/mod/blockberg-terminal): partial → easy
- [Submerged Blocks](https://modrinth.com/mod/submerged-blocks): hard → partial
- [Observer](https://modrinth.com/mod/hoppou-observer): hard → partial
- [Nbs Recorder](https://modrinth.com/mod/nbs-recorder): partial → easy
- [SimpleCalc](https://modrinth.com/mod/simple_calc): easy → partial
- [Skyblock Fall Protection](https://modrinth.com/mod/skyblock-fall-protection): partial → easy
- [Isograph](https://modrinth.com/mod/isograph): easy → partial
- [Added support for collapsible creative tabs](https://modrinth.com/mod/added-support-for-collapsible-creative-tabs): partial → easy
- [Spy's Core](https://modrinth.com/mod/spys-core): partial → easy
- [Essor - Revamped](https://modrinth.com/mod/essor-revamped): partial → easy
- [More Ores For Everyone](https://modrinth.com/mod/more-ores-for-everyone): partial → easy
- [Shield Sync](https://modrinth.com/mod/shield-sync-mod): partial → easy
- [Landgrab](https://modrinth.com/mod/landgrab): partial → easy
- [carpet-pg-addition](https://modrinth.com/mod/carpet-pg-addition): easy → partial
- [Modern AI: Overview](https://modrinth.com/mod/modern-ai-overview): partial → easy
- [PlasmoOverModflared](https://modrinth.com/mod/plasmoovermodflared): easy → partial
- [Unobstructive View](https://modrinth.com/mod/unobstructive-view): hard → partial
- [FTB Quests RRV](https://modrinth.com/mod/ftbrrv): easy → partial
- [Custom Frame Model](https://modrinth.com/mod/custom-frame-model): partial → easy
- [Redstonoscope](https://modrinth.com/mod/redstonoscope): partial → easy
- [RokxClient](https://modrinth.com/mod/rokxclient): hard → easy
- [SkyblockBlue](https://modrinth.com/mod/skyblockblue): hard → partial
- [Through The Frames!](https://modrinth.com/mod/through-the-frames): easy → partial
- [No Farlands Fluid Generation (NFLFG)](https://modrinth.com/mod/nflfg): hard → partial
- [Saphir](https://modrinth.com/mod/saphir): partial → easy
- [ATOM MOD](https://modrinth.com/mod/atom-mod): partial → easy
- [Super Sargasso Sea](https://modrinth.com/mod/sargasso): hard → partial
- [EnyoMod](https://modrinth.com/mod/enyomod): hard → partial
- [Dwok's Capture the Flag Utilites](https://modrinth.com/mod/dwoks-capture-the-flag-utilites): partial → easy
- [Link Encoder](https://modrinth.com/mod/link-encoder): partial → easy
- [Crates Mod](https://modrinth.com/mod/crates-mod): partial → easy
- [Old Pack Loader](https://modrinth.com/mod/old-pack-loader): hard → partial
- [More uses for emerald](https://modrinth.com/mod/more-uses-for-emerald): partial → easy
- [copper furnaces](https://modrinth.com/mod/copper-furnaces): hard → easy
- [More Bushes](https://modrinth.com/mod/more-bushes): hard → partial
- [TinyAdditions](https://modrinth.com/mod/tinyadditions): partial → hard
- [ruh eşyalarıh-soul items](https://modrinth.com/mod/ruh-eyalarh-soul-items): partial → easy
- [Mia's XPerience XPanded](https://modrinth.com/mod/xperience-xpanded): hard → partial
- [Dynamic Kabegami](https://modrinth.com/mod/dynamic-kabegami): partial → easy
- [Tessel](https://modrinth.com/mod/tessel): partial → easy
- [Rubis](https://modrinth.com/mod/rubis-noahboos): partial → easy
- [Ether Craft](https://modrinth.com/mod/ether-craft): hard → partial
- [Quick Menu](https://modrinth.com/mod/quickmenu): partial → easy
- [Better Anvils](https://modrinth.com/mod/better-anvils): partial → easy
- [Fungal Footing](https://modrinth.com/mod/fungal-footing): partial → easy
- [Voice Ramp](https://modrinth.com/mod/voice-ramp): easy → partial
- [CraftyTML](https://modrinth.com/mod/ctml): can't port (license) → partial
- [Fortune Trades](https://modrinth.com/mod/fortune-trades): partial → easy
- [Money Tracker - MysticMC](https://modrinth.com/mod/money-tracker-mysticmc): hard → easy
- [Industrial Elixir Energy Convert](https://modrinth.com/mod/industrial-elixir-energy-convert): easy → partial
- [Baby Creeper](https://modrinth.com/mod/baby-creeper-ghosti): partial → easy
- [Better Geysers](https://modrinth.com/mod/better-geysers): hard → partial
- [Ku's Spiders](https://modrinth.com/mod/kus-spiders): partial → easy
- [Death Details](https://modrinth.com/mod/death-details): partial → easy
- [Spy's Fishing](https://modrinth.com/mod/spys-fishing): easy → partial
- [Hides & Handcrafts](https://modrinth.com/mod/hides-handcrafts): partial → easy
- [MCSTRAY](https://modrinth.com/mod/mcstray): partial → easy
- [SuperLead](https://modrinth.com/mod/superlead-zhongbai233): hard → partial
- [CNDL_chat-plus](https://modrinth.com/mod/cndl_chat-plus): hard → easy
- [NetheritiumMCC](https://modrinth.com/mod/netheritiummcc): partial → easy
- [Fix Block Interaction Desync](https://modrinth.com/mod/fixblockinteractiondesync): partial → easy
- [Need More Gameplay](https://modrinth.com/mod/need-more-gameplay): partial → easy
- [Stash and Restock](https://modrinth.com/mod/stash-and-restock): partial → easy
- [Shift Preview](https://modrinth.com/mod/shift-preview): hard → partial
- [Did you know?](https://modrinth.com/mod/did-you-know): easy → partial
- [Valahia](https://modrinth.com/mod/valahia): partial → easy
- [Stackable Totems](https://modrinth.com/mod/stackabletotems): partial → easy
- [GuiLogger](https://modrinth.com/mod/guilogger): hard → partial
- [Super Storage](https://modrinth.com/mod/super-storage): easy → partial
- [More Potions](https://modrinth.com/mod/more-potions-fliofluigi): hard → easy
- [Spy's Mining](https://modrinth.com/mod/spys-mining): easy → partial
- [No reducedDebugInfo](https://modrinth.com/mod/noreduceddebuginfo): partial → easy
- [Trim Attributes](https://modrinth.com/mod/trim-attributes): partial → easy
- [Butter Fly](https://modrinth.com/mod/butter-fly): partial → easy
- [Spookiness](https://modrinth.com/mod/spookiness): hard → partial
- [Custom Outlines](https://modrinth.com/mod/custom-outlines): hard → easy
- [MintyIRL Planets](https://modrinth.com/mod/mintyirl-planets): hard → partial
- [Sandpaper API](https://modrinth.com/mod/snadpaper-api): partial → easy
- [Better Fishing](https://modrinth.com/mod/better-fishing-gospi): partial → easy
- [CBubblechat](https://modrinth.com/mod/cbubblechat): partial → easy
- [Timber](https://modrinth.com/mod/timber-newgen): partial → easy
- [Spooky Friends](https://modrinth.com/mod/spooky-friends): hard → easy
- [Tough as Nails -  RRV compat](https://modrinth.com/mod/tan-rrv): easy → partial
- [PingMe](https://modrinth.com/mod/pingme): easy → partial
- [Csone Mod](https://modrinth.com/mod/csone-mod): hard → partial
- [Real Life Seasons](https://modrinth.com/mod/real-life-seasons): easy → partial
- [Time Controller Key](https://modrinth.com/mod/time-controller-key): partial → easy
- [Dynamic Trees - Drops Backport](https://modrinth.com/mod/dynamictrees-dropsbackport): hard → partial
- [Spark and Sift](https://modrinth.com/mod/spark-and-sift): partial → easy
- [Display Extensions](https://modrinth.com/mod/display-extensions): hard → easy
- [Food +](https://modrinth.com/mod/foodplus_k7ngb0tz): partial → easy

Unknown classes across all mods: 243416 before, 161958 after (87702 fewer).

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.server.level.ServerPlayer` | 1185 | `swing` (70), `<init>` (69), `getStringUUID` (69), `getLastClientInput` (66), `distanceTo` (64), `setYRot` (64) |
| `net.minecraft.server.level.ServerLevel` | 871 | `getLevelData` (69), `getStructureTemplateManager` (49), `findFreePosition` (48), `getCapability` (47), `getScoreboard` (46), `getWeatherData` (46) |
| `net.minecraft.world.level.Level` | 830 | `isUnobstructed` (70), `getLevelData` (64), `getScoreboard` (62), `getBlockTicks` (61), `getLightEngine` (61), `getBlockCollisions` (61) |
| `net.minecraft.server.MinecraftServer` | 740 | `getDataStorage` (88), `schedule` (71), `getPackRepository` (64), `clockManager` (53), `halt` (48), `getStructureTemplateManager` (43) |
| `net.minecraft.client.renderer.rendertype.RenderTypes` | 550 | `text` (94), `outline` (51), `debugFilledBox` (49), `armorCutoutNoCullGlint` (41), `lightning` (38), `beaconBeam` (37) |
| `net.minecraft.world.item.Item` | 517 | `CODEC` (60), `getId` (59), `interactLivingEntity` (51), `mineBlock` (45), `getDestroySpeed` (41), `isEnabled` (39) |
| `net.minecraft.world.entity.player.Inventory` | 380 | `iterator` (57), `removeItemNoUpdate` (45), `getSlotWithRemainingSpace` (40), `EQUIPMENT_SLOT_MAPPING` (36), `getMaxStackSize` (34), `<init>` (25) |
| `net.minecraft.client.gui.components.AbstractWidget` | 373 | `isVisible` (86), `isHovered` (65), `playButtonClickSound` (51), `onClick` (41), `setAlpha` (28), `setRectangle` (27) |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 372 | `getAdvancements` (56), `getCommands` (48), `commandSuggestions` (46), `getWaypointManager` (36), `levels` (35), `searchTrees` (25) |
| `net.minecraft.network.chat.Component` | 353 | `toString` (77), `object` (58), `translatableEscape` (53), `visitUnbounded` (45), `tryCollapseToString` (38), `toFlatList` (38) |
| `net.minecraft.world.item.enchantment.EnchantmentHelper` | 346 | `doPostAttackEffectsWithItemSource` (41), `getTridentSpinAttackStrength` (40), `enchantItem` (39), `hasTag` (37), `hasAnyEnchantments` (29), `pickHighestLevel` (28) |
| `net.minecraft.world.level.block.BaseEntityBlock` | 335 | `useItemOn` (65), `createBlockStateDefinition` (64), `neighborChanged` (56), `onPlace` (51), `getDrops` (49), `useWithoutItem` (41) |
| `net.minecraft.world.entity.item.ItemEntity` | 333 | `remove` (33), `setNoGravity` (30), `isInWater` (26), `setGlowingTag` (25), `setPermanentlyInvulnerable` (17), `getPersistentData` (16) |
| `net.minecraft.world.level.chunk.LevelChunk` | 327 | `getSection` (79), `getSectionYFromSectionIndex` (58), `markUnsaved` (52), `getSectionIndex` (44), `isEmpty` (43), `getSectionIndexFromSectionY` (39) |
| `net.minecraft.world.item.enchantment.Enchantment` | 319 | `dynamicCost` (82), `getMinLevel` (66), `effects` (47), `getAnvilCost` (44), `constantCost` (41), `getMinCost` (36) |
| `net.minecraft.client.Camera` | 312 | `isInitialized` (71), `leftVector` (68), `getFov` (65), `upVector` (63), `getCullFrustum` (44), `getViewRotationProjectionMatrix` (30) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 312 | `canTakeItemForPickAll` (62), `getType` (58), `sendAllDataToRemote` (42), `getItems` (36), `broadcastFullState` (28), `incrementStateId` (26) |
| `com.mojang.blaze3d.systems.RenderSystem` | 297 | `getProjectionType` (95), `setShaderFog` (58), `getProjectionMatrixBuffer` (46), `tryGetDevice` (45), `getShaderFog` (42), `queueFencedTask` (42) |
| `net.minecraft.server.level.ServerChunkCache` | 271 | `blockChanged` (63), `getChunk` (37), `getGeneratorState` (32), `sendToTrackingPlayersAndSelf` (30), `move` (26), `sendToTrackingPlayers` (25) |
| `net.minecraft.world.entity.animal.Animal` | 266 | `createAnimalAttributes` (60), `addAdditionalSaveData` (54), `readAdditionalSaveData` (54), `tick` (50), `isInLove` (47), `getAge` (44) |
| `net.minecraft.world.entity.projectile.arrow.AbstractArrow` | 264 | `readAdditionalSaveData` (65), `addAdditionalSaveData` (61), `defineSynchedData` (60), `doKnockback` (49), `shoot` (45), `level` (44) |
| `net.minecraft.world.entity.monster.Monster` | 260 | `die` (67), `dropCustomDeathLoot` (65), `customServerAiStep` (62), `startSeenByPlayer` (58), `stopSeenByPlayer` (57), `doHurtTarget` (42) |
| `net.minecraft.client.renderer.state.level.LevelRenderState` | 259 | `skyRenderState` (56), `blockOutlineRenderState` (48), `entityRenderStates` (46), `worldPartialTicks` (32), `setRenderData` (28), `getRenderData` (27) |
| `net.minecraft.world.level.chunk.ChunkAccess` | 259 | `setBlockState` (62), `getSection` (36), `getOrCreateHeightmapUnprimed` (36), `getBlockEntity` (33), `getAllReferences` (32), `getPersistedStatus` (29) |
| `net.minecraft.world.inventory.InventoryMenu` | 255 | `getCraftSlots` (78), `EMPTY_ARMOR_SLOT_CHESTPLATE` (48), `EMPTY_ARMOR_SLOT_BOOTS` (47), `EMPTY_ARMOR_SLOT_HELMET` (47), `EMPTY_ARMOR_SLOT_LEGGINGS` (47), `EMPTY_ARMOR_SLOT_SHIELD` (43) |
| `net.minecraft.world.entity.PathfinderMob` | 253 | `die` (56), `position` (55), `registerGoals` (55), `mobInteract` (54), `dropCustomDeathLoot` (34), `onSyncedDataUpdated` (27) |
| `net.minecraft.client.player.AbstractClientPlayer` | 251 | `level` (38), `isModelPartShown` (27), `yBodyRot` (25), `getScoreboardName` (23), `onGround` (23), `isScoping` (21) |
| `net.minecraft.client.renderer.SubmitNodeCollector` | 245 | `submitNameTag` (76), `submitBlockModel` (67), `submitMovingBlock` (60), `submitItem` (31), `submitBreakingBlockModel` (25), `submitLeash` (19) |
| `net.minecraft.world.entity.npc.villager.Villager` | 232 | `getBrain` (60), `getRandom` (41), `position` (38), `getInventory` (32), `getGossips` (28), `setOffers` (27) |
| `net.minecraft.world.level.WorldGenLevel` | 231 | `isEmptyBlock` (81), `getSeed` (70), `getBiome` (70), `getChunk` (56), `getFluidState` (51), `scheduleTick` (41) |
| `net.minecraft.client.renderer.state.level.CameraRenderState` | 229 | `cullFrustum` (65), `initialized` (61), `yRot` (52), `blockPos` (44), `xRot` (43), `entityRenderState` (38) |
| `net.minecraft.client.renderer.item.ItemStackRenderState` | 228 | `newLayer` (77), `setAnimated` (76), `usesBlockLight` (57), `getModelBoundingBox` (51), `pickParticleMaterial` (33), `layers` (15) |
| `net.minecraft.commands.CommandSourceStack` | 228 | `withPermission` (73), `withLevel` (43), `withPosition` (36), `getRotation` (30), `withEntity` (29), `getUnsidedLevel` (27) |
| `net.minecraft.world.effect.MobEffect` | 228 | `getColor` (60), `isInstantaneous` (55), `addAttributeModifier` (49), `applyInstantaneousEffect` (35), `onEffectStarted` (25), `createModifiers` (22) |
| `net.minecraft.commands.Commands` | 227 | `getDispatcher` (70), `sendCommands` (48), `LEVEL_ADMINS` (46), `LEVEL_OWNERS` (34), `LEVEL_ALL` (25), `LEVEL_MODERATORS` (20) |
| `net.minecraft.world.SimpleContainer` | 226 | `getItems` (79), `clearContent` (71), `addItem` (68), `removeItem` (61), `removeItemNoUpdate` (54), `canAddItem` (23) |
| `net.minecraft.client.renderer.LevelRenderer` | 225 | `getLightCoords` (43), `visibleSections` (25), `invalidateCompiledGeometry` (24), `allChanged` (22), `viewArea` (18), `sectionRenderDispatcher` (17) |
| `net.minecraft.client.gui.Hud` | 224 | `getMobEffectSprite` (66), `getTabList` (49), `extractDeferredSubtitles` (31), `getDebugOverlay` (22), `setNowPlaying` (13), `getWaypointStyles` (13) |
| `net.minecraft.client.resources.model.geometry.BakedQuad$MaterialInfo` | 223 | `itemRenderType` (95), `lightEmission` (90), `<init>` (89), `isTinted` (76), `shadeDirectionOverride` (71), `itemGlintRenderType` (48) |
| `net.minecraft.world.inventory.Slot$Section` | 213 | `CONTAINER` (129), `INVENTORY` (105), `HOTBAR` (99), `INPUT` (91), `RESULT` (66), `SECOND_INPUT` (29) |
| `com.mojang.renderpearl.api.commands.CommandEncoder` | 212 | `clearColorAndDepthTextures` (72), `writeToTexture` (64), `copyTextureToTexture` (58), `copyTextureToBuffer` (56), `clearColorTexture` (52), `submit` (33) |
| `net.minecraft.server.network.ServerGamePacketListenerImpl` | 206 | `<init>` (41), `latency` (37), `isAcceptingMessages` (29), `hasChannel` (22), `resetPosition` (18), `chunkSender` (16) |
| `net.minecraft.world.Container` | 197 | `clearContent` (99), `removeItemNoUpdate` (83), `getClass` (19), `iterator` (18), `hasAnyMatching` (18), `canTakeItem` (17) |
| `net.minecraft.client.gui.Gui` | 189 | `setOverlayMessage` (51), `setOverlay` (34), `setTitle` (18), `splashManager` (15), `getGuiTicks` (14), `openChatScreen` (13) |
| `net.minecraft.client.gui.components.AbstractSliderButton` | 183 | `onRelease` (61), `onDrag` (47), `onClick` (33), `extractWidgetRenderState` (28), `setTooltip` (23), `setValue` (22) |
| `net.minecraft.world.entity.decoration.ArmorStand` | 182 | `<init>` (61), `getCustomName` (42), `position` (39), `setInvisible` (38), `isInvisible` (37), `setShowArms` (36) |
| `net.minecraft.client.model.player.PlayerModel` | 179 | `<init>` (81), `rightSleeve` (56), `leftSleeve` (55), `leftPants` (44), `rightPants` (44), `jacket` (40) |
| `net.minecraft.world.item.crafting.Ingredient` | 179 | `getValues` (57), `OPTIONAL_CONTENTS_STREAM_CODEC` (42), `getCustomIngredient` (30), `equals` (27), `isCustom` (22), `testOptionalIngredient` (22) |
| `net.minecraft.client.renderer.state.gui.GuiRenderState` | 178 | `<init>` (47), `addBlitToCurrentLayer` (46), `addText` (35), `addItem` (28), `reset` (26), `isHudHidden` (26) |
| `net.minecraft.client.renderer.entity.EntityRenderDispatcher` | 177 | `camera` (87), `getPackedLightCoords` (26), `distanceToSqr` (21), `crosshairPickEntity` (20), `options` (20), `prepare` (16) |
| `net.minecraft.client.multiplayer.ServerData` | 176 | `isRealm` (64), `isLan` (40), `motd` (39), `ping` (33), `getIconBytes` (29), `players` (23) |
| `net.minecraft.client.sounds.SoundManager` | 176 | `getSoundEvent` (60), `playDelayed` (24), `addListener` (21), `soundEngine` (18), `reload` (14), `EMPTY_SOUND` (14) |
| `net.minecraft.server.level.ChunkMap` | 176 | `getPlayers` (83), `getDistanceManager` (17), `read` (17), `entityMap` (12), `resendBiomesForChunks` (12), `getUpdatingChunkIfPresent` (8) |
| `net.minecraft.world.level.LevelAccessor` | 176 | `holderOrThrow` (55), `getDifficulty` (28), `getSeaLevel` (22), `getHeight` (18), `getRawBrightness` (18), `hasChunk` (13) |
| `net.minecraft.world.item.BlockItem` | 174 | `setBlockEntityData` (43), `getName` (39), `updatePlacementContext` (27), `updateCustomBlockEntityTag` (25), `canPlace` (15), `inventoryTick` (11) |
| `net.minecraft.world.entity.Avatar` | 173 | `<init>` (44), `level` (21), `isUsingItem` (19), `getVehicle` (15), `getUsedItemHand` (10), `getMainArm` (10) |
| `net.minecraft.client.renderer.texture.TextureAtlas` | 172 | `missingSprite` (46), `LOCATION_ITEMS` (44), `location` (37), `LOCATION_PARTICLES` (37), `getTexture` (22), `<init>` (11) |
| `net.minecraft.world.inventory.ResultContainer` | 172 | `setRecipeUsed` (82), `getItem` (71), `awardUsedRecipes` (40), `removeItemNoUpdate` (37), `clearContent` (19), `getRecipeUsed` (10) |
| `net.minecraft.world.item.context.BlockPlaceContext` | 171 | `replacingClickedOnBlock` (66), `isSecondaryUseActive` (60), `getRotation` (47), `at` (25), `getNearestLookingVerticalDirection` (15), `isInside` (7) |
| `net.minecraft.client.renderer.rendertype.RenderType` | 170 | `format` (72), `primitiveTopology` (52), `prepare` (47), `hasBlending` (46), `sortOnUpload` (37), `pipeline` (33) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.client.renderer.rendertype.RenderType` | 89 |
| `net.minecraft.client.renderer.LevelRenderer` | 88 |
| `net.minecraft.server.MinecraftServer` | 82 |
| `net.minecraft.world.level.Level` | 70 |
| `net.minecraft.server.level.ChunkMap` | 65 |
| `net.minecraft.client.Camera` | 64 |
| `net.minecraft.client.gui.Hud` | 64 |
| `net.minecraft.client.renderer.item.ItemStackRenderState` | 64 |
| `net.minecraft.client.renderer.entity.LivingEntityRenderer` | 62 |
| `net.minecraft.server.level.ServerLevel` | 62 |
| `net.minecraft.client.renderer.texture.SpriteContents` | 56 |
| `net.minecraft.server.level.ServerPlayer` | 54 |
| `net.minecraft.world.entity.projectile.arrow.AbstractArrow` | 53 |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 53 |
| `net.minecraft.client.gui.screens.inventory.AbstractRecipeBookScreen` | 52 |
| `net.minecraft.client.sounds.SoundManager` | 51 |
| `net.minecraft.client.gui.Gui` | 50 |
| `net.minecraft.client.gui.components.BossHealthOverlay` | 50 |
| `net.minecraft.network.Connection` | 45 |
| `net.minecraft.server.network.ServerCommonPacketListenerImpl` | 45 |
| `net.minecraft.world.item.Item` | 45 |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 43 |
| `net.minecraft.client.gui.components.PlayerTabOverlay` | 42 |
| `net.minecraft.client.gui.render.GuiRenderer#draw` | 42 |
| `net.minecraft.client.gui.components.AbstractWidget` | 39 |
| `net.minecraft.client.particle.ParticleEngine` | 38 |
| `net.minecraft.world.entity.item.ItemEntity` | 36 |
| `net.minecraft.client.renderer.PostChain` | 35 |
| `net.minecraft.world.entity.player.Inventory` | 34 |
| `net.minecraft.world.level.block.entity.BlockEntity` | 34 |

## Library mods the ports would depend on

Packages of code from other mods and libraries (config libraries, APIs), by how many mods use them.

| Package | Mods |
| --- | --- |
| `mezz.jei.api` | 452 |
| `snownee.jade.api` | 157 |
| `dev.isxander.yacl3` | 134 |
| `net.irisshaders.iris` | 123 |
| `dev.architectury.event` | 122 |
| `net.caffeinemc.mods` | 118 |
| `fi.dy.masa` | 116 |
| `me.shedaniel.rei` | 111 |
| `dev.architectury.registry` | 100 |
| `com.geckolib.renderer` | 91 |
| `fuzs.puzzleslib.common` | 90 |
| `com.geckolib.animatable` | 87 |
| `com.geckolib.util` | 85 |
| `com.geckolib.animation` | 80 |
| `dev.architectury.platform` | 80 |
| `eu.pb4.trinkets` | 79 |
| `eu.midnightdust.lib` | 77 |
| `top.theillusivec4.curios` | 76 |
| `com.grim3212.assorted` | 72 |
| `me.shedaniel.clothconfig2` | 72 |
| `com.geckolib.model` | 71 |
| `com.electronwill.nightconfig` | 70 |
| `com.terraformersmc.modmenu` | 65 |
| `me.fzzyhmstrs.fzzy_config` | 65 |
| `appeng.api.stacks` | 62 |
| `team.reborn.energy` | 60 |
| `com.geckolib.constant` | 58 |
| `appeng.api.networking` | 56 |
| `folk.sisby.kaleido` | 53 |
| `net.kyori.adventure` | 53 |
| `appeng.api.config` | 51 |
| `appeng.api.storage` | 49 |
| `dev.architectury.networking` | 49 |
| `me.lucko.fabric` | 49 |
| `de.maxhenkel.voicechat` | 48 |
| `org.polyfrost.oneconfig` | 48 |
| `cc.cassian.rrv` | 47 |
| `appeng.util` | 42 |
| `dev.architectury.utils` | 42 |
| `net.hypixel.modapi` | 42 |

## Other mods they require

Mods the library doesn't map yet, by their id and how many mods can't run without them.

| Mod id | Mods |
| --- | --- |
| `architectury` | 132 |
| `puzzleslib` | 88 |
| `malilib` | 80 |
| `assortedlib` | 72 |
| `geckolib` | 66 |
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
| `ukulib` | 18 |
| `owo` | 17 |
| `nymnux-bland-ui` | 16 |
| `voicechat` | 16 |
| `curios` | 15 |
| `prickle` | 15 |
| `trinkets` | 15 |
| `midnightlib` | 14 |
| `iris` | 13 |
| `oneconfig` | 12 |
| `asphodel_api` | 11 |
| `balm-fabric` | 11 |
| `bookshelf` | 11 |
| `flashback` | 11 |
| `jei` | 11 |
| `plasmovoice` | 11 |
| `anvianslib` | 10 |
| `balm` | 10 |
| `creativecore` | 10 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/render-system-get-device` | 869 |
| `missing/data-fixers-add-fixers` | 153 |
| `missing/gpu-device-get-device-info` | 143 |
| `missing/user-get-access-token` | 89 |
| `mixins/command-suggestions-list-extract-render-state` | 26 |

## Mods

The 500 most downloaded; all 17,007 are in `survey.json`.

| Mod | Downloads | Loader | Verdict | Unknown names |
| --- | --- | --- | --- | --- |
| [Fabric API](https://modrinth.com/mod/fabric-api) | 308,102,656 | fabric | hard | 824 |
| [Sodium](https://modrinth.com/mod/sodium) | 269,823,137 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 205,803,279 | fabric | hard | 365 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 203,675,549 |  | can't port (license) | 0 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 198,399,603 | fabric | easy | 14 |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 178,391,254 | fabric | hard | 19 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 172,378,761 | fabric | partial | 10 |
| [Lithium](https://modrinth.com/mod/lithium) | 155,057,725 | fabric | hard | 352 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 147,912,290 | fabric | hard | 73 |
| [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl) | 143,491,036 | fabric | partial | 25 |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | 138,769,851 | fabric | hard | 0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 126,475,932 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 118,449,053 | fabric | hard | 110 |
| [VeinMiner](https://modrinth.com/mod/veinminer) | 117,631,241 | fabric | partial | 11 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | 114,701,668 | fabric | partial | 116 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 114,590,938 | fabric | hard | 77 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 112,240,428 | fabric | partial | 93 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 111,228,858 |  | can't port (license) | 0 |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 104,901,169 | fabric | easy | 9 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 99,472,431 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 93,783,410 | fabric | hard | 8 |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 90,547,184 | fabric | partial | 140 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 89,529,573 |  | can't port (license) | 0 |
| [ModernFix](https://modrinth.com/mod/modernfix) | 88,562,972 | neoforge | hard | 268 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 88,336,752 | fabric | partial | 10 |
| [Continuity](https://modrinth.com/mod/continuity) | 84,217,850 | fabric | partial | 47 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 82,965,356 | fabric | hard | 64 |
| [Text Placeholder API](https://modrinth.com/mod/placeholder-api) | 82,144,521 | fabric | partial | 42 |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | 81,918,542 |  | can't port (license) | 0 |
| [More Culling](https://modrinth.com/mod/moreculling) | 81,114,328 | fabric | partial | 71 |
| [Jade 🔍](https://modrinth.com/mod/jade) | 78,126,562 |  | can't port (license) | 0 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 77,178,238 | fabric | partial | 9 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 76,793,744 | fabric | hard | 14 |
| [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port) | 75,604,190 | fabric | partial | 20 |
| [Collective](https://modrinth.com/mod/collective) | 75,462,493 |  | can't port (license) | 0 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 73,134,116 |  | can't port (license) | 0 |
| [Puzzles Lib](https://modrinth.com/mod/puzzles-lib) | 69,874,715 | fabric | partial | 320 |
| [Konkrete](https://modrinth.com/mod/konkrete) | 69,000,992 | fabric | hard | 4 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 68,709,575 | fabric | easy | 4 |
| [Balm](https://modrinth.com/mod/balm) | 68,085,574 |  | can't port (license) | 0 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 67,969,355 |  | can't port (license) | 0 |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | 64,876,855 | fabric | partial | 63 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 59,957,337 | fabric | partial | 20 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 58,650,911 | fabric | hard | 69 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | 57,213,204 |  | error: no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods | 0 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 55,882,865 | fabric | hard | 24 |
| [Melody](https://modrinth.com/mod/melody) | 55,840,145 | fabric | partial | 5 |
| [oωo (owo-lib)](https://modrinth.com/mod/owo-lib) | 53,468,905 | fabric | hard | 177 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 51,930,024 | fabric | partial | 21 |
| [Essential Mod](https://modrinth.com/mod/essential) | 51,701,271 |  | can't port (license) | 0 |
| [Bookshelf](https://modrinth.com/mod/bookshelf-lib) | 51,277,674 | fabric | partial | 50 |
| [Fzzy Config](https://modrinth.com/mod/fzzy-config) | 48,109,480 |  | can't port (license) | 0 |
| [Krypton](https://modrinth.com/mod/krypton) | 47,910,780 | fabric | hard | 20 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 46,648,442 | fabric | partial | 29 |
| [TerraBlender](https://modrinth.com/mod/terrablender) | 45,904,118 | fabric | hard | 37 |
| [Clumps](https://modrinth.com/mod/clumps) | 45,750,704 | fabric | partial | 10 |
| [Moonlight Lib](https://modrinth.com/mod/moonlight) | 45,675,891 |  | can't port (license) | 0 |
| [Searchables](https://modrinth.com/mod/searchables) | 45,487,225 | fabric | easy | 0 |
| [Controlling](https://modrinth.com/mod/controlling) | 45,368,310 | fabric | partial | 8 |
| [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/mod/c2me-fabric) | 45,051,378 | fabric | hard | 424 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 44,008,768 | fabric | partial | 53 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 43,950,950 | fabric | partial | 41 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 43,085,584 | fabric | partial | 12 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 42,988,058 |  | can't port (license) | 0 |
| [Debugify](https://modrinth.com/mod/debugify) | 42,019,900 | fabric | partial | 91 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 41,898,969 | fabric | partial | 0 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 41,620,652 | fabric | hard | 183 |
| [Distant Horizons](https://modrinth.com/mod/distanthorizons) | 40,278,677 | fabric | hard | 158 |
| [Biomes O' Plenty](https://modrinth.com/mod/biomes-o-plenty) | 40,200,181 |  | can't port (license) | 0 |
| [Iceberg](https://modrinth.com/mod/iceberg) | 39,828,216 |  | can't port (license) | 0 |
| [Resourceful Lib](https://modrinth.com/mod/resourceful-lib) | 39,272,236 | fabric | partial | 39 |
| [Patchouli](https://modrinth.com/mod/patchouli) | 38,717,327 |  | can't port (license) | 0 |
| [YUNG's API](https://modrinth.com/mod/yungs-api) | 38,445,081 | fabric | partial | 111 |
| [libIPN](https://modrinth.com/mod/libipn) | 38,425,718 | fabric | partial | 48 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 37,959,543 | fabric | hard | 36 |
| [SuperMartijn642's Config Lib](https://modrinth.com/mod/supermartijn642s-config-lib) | 35,764,398 |  | can't port (license) | 0 |
| [Curios API](https://modrinth.com/mod/curios) | 35,621,158 | neoforge | partial | 66 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 35,524,551 | fabric | hard | 32 |
| [CoroUtil](https://modrinth.com/mod/coroutil) | 33,760,761 |  | can't port (license) | 0 |
| [MidnightLib](https://modrinth.com/mod/midnightlib) | 33,375,269 | fabric | easy | 10 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | 33,199,370 | fabric | hard | 21 |
| [Forgified Fabric API](https://modrinth.com/mod/forgified-fabric-api) | 32,343,110 | neoforge | hard | 760 |
| [Visuality](https://modrinth.com/mod/visuality) | 32,245,833 | fabric | easy | 9 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 32,181,166 | fabric | partial | 8 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 31,858,065 | fabric | easy | 0 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 31,512,754 | fabric | hard | 47 |
| [Supplementaries](https://modrinth.com/mod/supplementaries) | 30,558,784 |  | can't port (license) | 0 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 30,243,027 | fabric | hard | 61 |
| [Litematica](https://modrinth.com/mod/litematica) | 29,957,619 | fabric | hard | 185 |
| [Waystones](https://modrinth.com/mod/waystones) | 29,798,581 |  | can't port (license) | 0 |
| [Carry On](https://modrinth.com/mod/carry-on) | 29,570,239 | fabric | easy | 17 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 29,283,494 | fabric | partial | 23 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 29,209,298 | fabric | partial | 22 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 29,021,959 |  | can't port (license) | 0 |
| [Resourceful Config](https://modrinth.com/mod/resourceful-config) | 28,944,785 | fabric | hard | 20 |
| [Nature's Compass](https://modrinth.com/mod/natures-compass) | 28,911,928 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,691,872 | fabric | partial | 13 |
| [Sinytra Connector](https://modrinth.com/mod/connector) | 28,473,719 | neoforge | hard | 58 |
| [Roughly Enough Items (REI)](https://modrinth.com/mod/rei) | 28,302,649 | fabric | partial | 116 |
| [Visual Workbench](https://modrinth.com/mod/visual-workbench) | 28,290,889 | fabric | partial | 11 |
| [e4mc](https://modrinth.com/mod/e4mc) | 28,281,079 | fabric | hard | 53 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 27,899,952 | fabric | partial | 1 |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 27,612,156 | fabric | hard | 254 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 27,416,965 | fabric | partial | 2 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 26,943,998 | fabric | hard | 175 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,890,583 | fabric | easy | 1 |
| [Let Me Despawn](https://modrinth.com/mod/lmd) | 26,857,567 | fabric | partial | 9 |
| [GlitchCore](https://modrinth.com/mod/glitchcore) | 26,786,985 |  | can't port (license) | 0 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 26,504,227 | fabric | partial | 22 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 26,142,791 | fabric | hard | 7 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 26,012,824 | fabric | partial | 44 |
| [spark](https://modrinth.com/mod/spark) | 25,909,739 | fabric | partial | 13 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,904,127 | fabric | partial | 0 |
| [Capes](https://modrinth.com/mod/capes) | 25,714,116 | fabric | hard | 14 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,546,160 | fabric | hard | 0 |
| [Comforts](https://modrinth.com/mod/comforts) | 25,508,022 | fabric | partial | 54 |
| [Lootr](https://modrinth.com/mod/lootr) | 25,484,667 |  | can't port (license) | 0 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 25,265,176 |  | can't port (license) | 0 |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | 25,026,776 | fabric | partial | 120 |
| [Rhino](https://modrinth.com/mod/rhino) | 24,776,817 | fabric | hard | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 24,675,151 | fabric | partial | 16 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,619,837 |  | can't port (license) | 0 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 24,489,304 | fabric | partial | 40 |
| [AttributeFix](https://modrinth.com/mod/attributefix) | 24,361,601 | fabric | partial | 0 |
| [Kiwi 🥝](https://modrinth.com/mod/kiwi) | 24,209,126 | fabric | partial | 137 |
| [Almanac](https://modrinth.com/mod/almanac) | 24,140,623 | fabric | partial | 2 |
| [KubeJS](https://modrinth.com/mod/kubejs) | 23,955,752 | neoforge | partial | 350 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,685,957 | fabric | hard | 100 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 23,550,720 |  | can't port (license) | 0 |
| [MRU](https://modrinth.com/mod/mru) | 23,096,303 |  | can't port (license) | 0 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 23,076,617 | fabric | hard | 120 |
| [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns) | 22,913,474 |  | can't port (license) | 0 |
| [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack) | 22,889,286 | fabric | partial | 138 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,825,880 | fabric | partial | 37 |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | 22,412,093 |  | can't port (license) | 0 |
| [Sodium Options API](https://modrinth.com/mod/sodium-options-api) | 22,333,755 | fabric | partial | 0 |
| [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage) | 22,220,239 | fabric | partial | 63 |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | 21,961,103 |  | can't port (license) | 0 |
| [Chunky](https://modrinth.com/mod/chunky) | 21,843,098 | fabric | partial | 36 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 21,641,553 |  | can't port (license) | 0 |
| [Amendments](https://modrinth.com/mod/amendments) | 21,327,324 |  | can't port (license) | 0 |
| [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights) | 21,292,374 | fabric | partial | 16 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 21,155,236 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 21,035,642 | fabric | hard | 240 |
| [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals) | 20,943,719 | fabric | hard | 17 |
| [Sounds](https://modrinth.com/mod/sound) | 20,890,988 |  | can't port (license) | 0 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 20,837,118 | fabric | partial | 16 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 20,748,248 | fabric | hard | 300 |
| [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib) | 20,525,640 |  | can't port (license) | 0 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,474,121 | fabric | hard | 1 |
| [Cristel Lib](https://modrinth.com/mod/cristel-lib) | 20,369,022 |  | can't port (license) | 0 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 20,262,507 |  | can't port (license) | 0 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 20,257,718 |  | can't port (license) | 0 |
| [Default Options](https://modrinth.com/mod/default-options) | 20,239,814 |  | can't port (license) | 0 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 20,021,763 | fabric | partial | 0 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 20,017,552 | fabric | hard | 158 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 19,990,957 | fabric | partial | 16 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,826,547 | fabric | partial | 16 |
| [Towns and Towers](https://modrinth.com/mod/towns-and-towers) | 19,637,935 |  | can't port (license) | 0 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,637,241 |  | can't port (license) | 0 |
| [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric) | 19,591,836 | fabric | hard | 75 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 19,361,223 | fabric | easy | 1 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 19,264,033 |  | can't port (license) | 0 |
| [TCDCommons API](https://modrinth.com/mod/tcdcommons) | 18,852,517 |  | can't port (license) | 0 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,792,784 | fabric | hard | 1 |
| [Tectonic](https://modrinth.com/mod/tectonic) | 18,642,572 | fabric | partial | 41 |
| [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib) | 18,604,895 |  | can't port (license) | 0 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,546,021 |  | can't port (license) | 0 |
| [Easy Anvils](https://modrinth.com/mod/easy-anvils) | 18,464,385 | fabric | partial | 21 |
| [LibJF](https://modrinth.com/mod/libjf) | 18,449,964 | fabric | hard | 0 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,391,816 | fabric | partial | 30 |
| [ScalableLux](https://modrinth.com/mod/scalablelux) | 18,354,780 | fabric | hard | 48 |
| [Better Combat](https://modrinth.com/mod/better-combat) | 18,228,353 |  | can't port (license) | 0 |
| [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated) | 17,814,885 | fabric | partial | 204 |
| [Not Enough Crashes](https://modrinth.com/mod/notenoughcrashes) | 17,611,107 | fabric | hard | 31 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 17,384,880 |  | can't port (license) | 0 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 17,360,275 | fabric | partial | 10 |
| [Yes Steve Model](https://modrinth.com/mod/yes-steve-model) | 17,354,069 |  | can't port (license) | 0 |
| [CICADA](https://modrinth.com/mod/cicada) | 17,288,827 | fabric | partial | 0 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 17,281,466 | fabric | hard | 8 |
| [Global Packs](https://modrinth.com/mod/globalpacks) | 17,126,471 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 16,974,656 | fabric | partial | 1 |
| [What Are They Up To (Watut)](https://modrinth.com/mod/what-are-they-up-to) | 16,679,170 |  | can't port (license) | 0 |
| [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api) | 16,545,006 | fabric | hard | 88 |
| [JamLib](https://modrinth.com/mod/jamlib) | 16,544,493 | fabric | easy | 9 |
| [BetterEnd](https://modrinth.com/mod/betterend) | 16,437,847 | fabric | hard | 195 |
| [ukulib](https://modrinth.com/mod/ukulib) | 16,436,810 | fabric | partial | 10 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,398,945 |  | can't port (license) | 0 |
| [JourneyMap](https://modrinth.com/mod/journeymap) | 16,207,589 |  | can't port (license) | 0 |
| [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft) | 16,094,888 | fabric | partial | 30 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 15,950,715 |  | can't port (license) | 0 |
| [TxniLib](https://modrinth.com/mod/txnilib) | 15,852,561 | fabric | partial | 4 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 15,624,460 | fabric | easy | 6 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,560,503 | fabric | partial | 21 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,559,988 | fabric | partial | 9 |
| [Ping Wheel](https://modrinth.com/mod/ping-wheel) | 15,494,384 | fabric | partial | 16 |
| [Nuit](https://modrinth.com/mod/nuit) | 15,346,276 | fabric | hard | 24 |
| [Prickle](https://modrinth.com/mod/prickle) | 15,288,024 | fabric | partial | 6 |
| [Easy Magic](https://modrinth.com/mod/easy-magic) | 15,120,522 | fabric | partial | 24 |
| [Axiom](https://modrinth.com/mod/axiom) | 15,086,368 |  | can't port (license) | 0 |
| [Artifacts](https://modrinth.com/mod/artifacts) | 15,070,136 | fabric | partial | 73 |
| [ModernFix-mVUS](https://modrinth.com/mod/modernfix-mvus) | 15,049,431 | fabric | hard | 187 |
| [Resourcify](https://modrinth.com/mod/resourcify) | 14,969,990 | fabric | hard | 54 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 14,963,011 | fabric | easy | 1 |
| [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie) | 14,684,634 | neoforge | easy | 6 |
| [Guard Villagers](https://modrinth.com/mod/guard-villagers) | 14,441,243 |  | can't port (license) | 0 |
| [CraftPresence](https://modrinth.com/mod/craftpresence) | 14,437,930 | fabric | partial | 14 |
| [Make Bubbles Pop](https://modrinth.com/mod/make_bubbles_pop) | 14,379,910 |  | can't port (license) | 0 |
| [Dynamic Trees](https://modrinth.com/mod/dynamictrees) | 14,348,457 | neoforge | partial | 171 |
| [Smooth Scrolling](https://modrinth.com/mod/smooth-scroll) | 14,222,332 | fabric | hard | 14 |
| [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm) | 14,140,908 | fabric | partial | 30 |
| [BetterNether](https://modrinth.com/mod/betternether) | 14,124,832 | fabric | partial | 188 |
| [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone) | 14,097,742 | fabric | partial | 16 |
| [Flashback](https://modrinth.com/mod/flashback) | 14,049,854 |  | can't port (license) | 0 |
| [RightClickHarvest](https://modrinth.com/mod/rightclickharvest) | 14,021,260 | fabric | partial | 6 |
| [Subtle Effects](https://modrinth.com/mod/subtle-effects) | 13,941,608 |  | can't port (license) | 0 |
| [FallingTree](https://modrinth.com/mod/fallingtree) | 13,755,576 | fabric | easy | 5 |
| [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded) | 13,580,555 | fabric | partial | 47 |
| [Sodium Extras](https://modrinth.com/mod/sodium-extras) | 13,521,060 | fabric | partial | 5 |
| [Better Block Entities](https://modrinth.com/mod/better-block-entities) | 13,457,977 | fabric | hard | 91 |
| [BCLib](https://modrinth.com/mod/bclib) | 13,453,723 | fabric | partial | 98 |
| [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides) | 13,384,725 | fabric | partial | 11 |
| [Connector Extras](https://modrinth.com/mod/connector-extras) | 13,347,191 | neoforge | partial | 6 |
| [Explorer's Compass](https://modrinth.com/mod/explorers-compass) | 13,297,261 |  | can't port (license) | 0 |
| [GraveStone Mod](https://modrinth.com/mod/gravestone-mod) | 13,274,959 |  | can't port (license) | 0 |
| [Villager Names](https://modrinth.com/mod/villager-names-serilum) | 13,223,117 |  | can't port (license) | 0 |
| [Respackopts](https://modrinth.com/mod/respackopts) | 12,868,453 | fabric | partial | 25 |
| [Rebind Narrator](https://modrinth.com/mod/rebind-narrator) | 12,795,156 | fabric | partial | 0 |
| [AzureLib](https://modrinth.com/mod/azurelib) | 12,766,890 | fabric | hard | 47 |
| [XaeroPlus](https://modrinth.com/mod/xaeroplus) | 12,745,874 | fabric | hard | 44 |
| [Friends&Foes (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes) | 12,744,060 |  | can't port (license) | 0 |
| [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs) | 12,666,773 | neoforge | hard | 108 |
| [Carpet](https://modrinth.com/mod/carpet) | 12,421,249 | fabric | partial | 485 |
| [Diagonal Fences](https://modrinth.com/mod/diagonal-fences) | 12,298,253 | fabric | partial | 0 |
| [Macaw's Windows](https://modrinth.com/mod/macaws-windows) | 12,278,654 |  | can't port (license) | 0 |
| [Naturalist](https://modrinth.com/mod/naturalist) | 12,202,954 |  | can't port (license) | 0 |
| [Advanced Netherite](https://modrinth.com/mod/advanced-netherite) | 12,196,662 |  | can't port (license) | 0 |
| [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) | 12,154,730 | fabric | partial | 10 |
| [Blur+](https://modrinth.com/mod/blur-plus) | 12,138,467 | fabric | partial | 10 |
| [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) | 12,126,004 |  | can't port (license) | 0 |
| [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls) | 12,058,003 | fabric | easy | 1 |
| [Paxi](https://modrinth.com/mod/paxi) | 11,976,131 | fabric | partial | 9 |
| [UniLib](https://modrinth.com/mod/unilib) | 11,722,625 | fabric | partial | 15 |
| [Highlight](https://modrinth.com/mod/highlight) | 11,654,296 | fabric | partial | 34 |
| [Cull Leaves](https://modrinth.com/mod/cull-leaves) | 11,581,939 | fabric | partial | 1 |
| [Legendary Tooltips](https://modrinth.com/mod/legendary-tooltips) | 11,451,994 |  | can't port (license) | 0 |
| [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina) | 11,433,599 | fabric | partial | 30 |
| [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud) | 11,432,555 | fabric | partial | 4 |
| [Fast Noise](https://modrinth.com/mod/zfastnoise) | 11,422,963 | fabric | hard | 33 |
| [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated) | 11,327,438 | fabric | easy | 8 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | 11,224,534 |  | can't port (license) | 0 |
| [Neat](https://modrinth.com/mod/neat) | 11,185,686 |  | can't port (license) | 0 |
| [Nature's Spirit](https://modrinth.com/mod/natures-spirit) | 11,136,911 |  | can't port (license) | 0 |
| [Crafting Tweaks](https://modrinth.com/mod/crafting-tweaks) | 11,131,076 |  | can't port (license) | 0 |
| [Starter Kit](https://modrinth.com/mod/starter-kit) | 11,119,136 |  | can't port (license) | 0 |
| [Overflowing Bars](https://modrinth.com/mod/overflowing-bars) | 11,094,648 | fabric | partial | 5 |
| [Client Tweaks](https://modrinth.com/mod/client-tweaks) | 11,074,945 |  | can't port (license) | 0 |
| [Nuit Interop](https://modrinth.com/mod/nuit-interop) | 10,957,884 | fabric | hard | 10 |
| [Better Mods Button](https://modrinth.com/mod/better-mods-button) | 10,918,126 | neoforge | partial | 21 |
| [Fast Paintings](https://modrinth.com/mod/fast-paintings) | 10,867,966 |  | can't port (license) | 0 |
| [Stoneworks](https://modrinth.com/mod/stoneworks) | 10,849,399 | fabric | partial | 5 |
| [Iron Furnaces](https://modrinth.com/mod/iron-furnaces) | 10,676,910 | neoforge | partial | 13 |
| [Hardcore Revival](https://modrinth.com/mod/hardcore-revival) | 10,502,162 |  | can't port (license) | 0 |
| [Regions Unexplored](https://modrinth.com/mod/regions-unexplored) | 10,480,766 | fabric | partial | 139 |
| [AsyncParticles](https://modrinth.com/mod/asyncparticles) | 10,438,904 | fabric | hard | 140 |
| [Ambient Environment](https://modrinth.com/mod/ambient-environment) | 10,334,279 | fabric | hard | 6 |
| [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges) | 10,280,904 |  | can't port (license) | 0 |
| [No Resource Pack Warnings](https://modrinth.com/mod/no-resource-pack-warnings) | 10,171,502 | fabric | hard | 4 |
| [The Bumblezone - Fabric](https://modrinth.com/mod/the-bumblezone-fabric) | 10,073,940 |  | can't port (license) | 0 |
| [Just Enough Effect Descriptions (JEED)](https://modrinth.com/mod/just-enough-effect-descriptions-jeed) | 10,005,731 |  | can't port (license) | 0 |
| [Trading Post](https://modrinth.com/mod/trading-post) | 9,993,318 | fabric | partial | 15 |
| [bad packets](https://modrinth.com/mod/badpackets) | 9,951,262 | fabric | hard | 22 |
| [Chef's Delight - Farmer's Delight Villagers](https://modrinth.com/mod/chefs-delight) | 9,898,144 | fabric | partial | 5 |
| [Traveler's Titles](https://modrinth.com/mod/travelers-titles) | 9,820,915 | fabric | partial | 4 |
| [Immersive Melodies](https://modrinth.com/mod/immersive-melodies) | 9,771,592 | fabric | easy | 18 |
| [Xaero Zoomout](https://modrinth.com/mod/xaero-zoomout) | 9,704,688 | fabric | hard | 0 |
| [Rechiseled](https://modrinth.com/mod/rechiseled) | 9,687,798 |  | can't port (license) | 0 |
| [Stendhal](https://modrinth.com/mod/stendhal) | 9,605,096 |  | can't port (license) | 0 |
| [Villages&Pillages](https://modrinth.com/mod/villages-and-pillages) | 9,572,196 |  | can't port (license) | 0 |
| [VillagersPlus](https://modrinth.com/mod/villagersplus) | 9,566,862 | fabric | partial | 30 |
| [Item Borders](https://modrinth.com/mod/item-borders) | 9,469,313 |  | can't port (license) | 0 |
| [Smooth Swapping](https://modrinth.com/mod/smooth-swapping) | 9,409,349 | fabric | partial | 11 |
| [Particle Effects](https://modrinth.com/mod/particle-effects) | 9,266,463 |  | can't port (license) | 0 |
| [Not Enough Recipe Book [NERB]](https://modrinth.com/mod/notenoughrecipebook) | 9,228,514 |  | can't port (license) | 0 |
| [Enchanting Infuser](https://modrinth.com/mod/enchanting-infuser) | 9,075,159 | fabric | partial | 27 |
| [Noxesium](https://modrinth.com/mod/noxesium) | 9,042,829 | fabric | partial | 126 |
| [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough) | 8,994,750 | fabric | partial | 32 |
| [Magnum Torch](https://modrinth.com/mod/magnum-torch) | 8,958,582 | fabric | partial | 4 |
| [GPUBooster](https://modrinth.com/mod/gputape) | 8,892,297 | fabric | partial | 21 |
| [Config Manager](https://modrinth.com/mod/configmanager) | 8,874,211 | fabric | easy | 0 |
| [Macaw's Doors](https://modrinth.com/mod/macaws-doors) | 8,846,664 | fabric | easy | 0 |
| [AdoraBuild: Structures](https://modrinth.com/mod/adorabuild-structures) | 8,825,337 |  | can't port (license) | 0 |
| [Just Enough Breeding (JEBr)](https://modrinth.com/mod/justenoughbreeding) | 8,811,222 | fabric | partial | 3 |
| [ViaFabricPlus](https://modrinth.com/mod/viafabricplus) | 8,803,667 | fabric | hard | 465 |
| [Ageing Spawners](https://modrinth.com/mod/ageing-spawners) | 8,734,714 | neoforge | easy | 5 |
| [Cool Rain](https://modrinth.com/mod/coolrain) | 8,716,567 |  | can't port (license) | 0 |
| [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs) | 8,700,866 |  | can't port (license) | 0 |
| [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen) | 8,679,737 | fabric | hard | 11 |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | 8,669,827 | fabric | partial | 110 |
| [Status Effect Bars](https://modrinth.com/mod/status-effect-bars) | 8,661,238 | fabric | easy | 1 |
| [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info) | 8,650,686 | fabric | hard | 363 |
| [TslatEntityStatus](https://modrinth.com/mod/tslatentitystatus) | 8,625,413 | fabric | hard | 38 |
| [voxy](https://modrinth.com/mod/voxy) | 8,624,193 |  | can't port (license) | 0 |
| [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic) | 8,604,427 | fabric | partial | 86 |
| [CobbleFurnies](https://modrinth.com/mod/cobblefurnies) | 8,581,251 | fabric | partial | 8 |
| [Custom Villager Trades](https://modrinth.com/mod/custom-villager-trades) | 8,553,019 |  | can't port (license) | 0 |
| [Tweakeroo](https://modrinth.com/mod/tweakeroo) | 8,465,918 | fabric | hard | 121 |
| [Emotecraft](https://modrinth.com/mod/emotecraft) | 8,416,215 | fabric | hard | 124 |
| [FPS Reducer](https://modrinth.com/mod/fps-reducer) | 8,349,698 |  | can't port (license) | 0 |
| [Punchy!](https://modrinth.com/mod/punchy-fpa) | 8,327,310 |  | can't port (license) | 0 |
| [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 8,256,052 |  | can't port (license) | 0 |
| [Kambrik](https://modrinth.com/mod/kambrik) | 8,222,020 | fabric | hard | 135 |
| [Crawl](https://modrinth.com/mod/crawl) | 8,202,909 | fabric | partial | 8 |
| [Nyf's Spiders](https://modrinth.com/mod/nyfs-spiders) | 8,133,459 | fabric | partial | 21 |
| [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs) | 8,026,837 |  | can't port (license) | 0 |
| [Drip Sounds](https://modrinth.com/mod/dripsounds) | 8,012,036 | fabric | easy | 2 |
| [Library Ferret](https://modrinth.com/mod/library-ferret) | 7,994,791 |  | can't port (license) | 0 |
| [Full Brightness Toggle](https://modrinth.com/mod/full-brightness-toggle) | 7,974,508 |  | can't port (license) | 0 |
| [Simple Rich Discord Presence](https://modrinth.com/mod/srdp) | 7,967,326 |  | can't port (license) | 0 |
| [Immersive Armors](https://modrinth.com/mod/immersive-armors) | 7,921,686 | fabric | easy | 10 |
| [WalksyLib](https://modrinth.com/mod/walksylib) | 7,906,299 | fabric | hard | 48 |
| [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture) | 7,894,132 |  | can't port (license) | 0 |
| [Better Selection](https://modrinth.com/mod/better-selection) | 7,852,763 | fabric | easy | 0 |
| [Better Archeology](https://modrinth.com/mod/better-archeology) | 7,842,013 | fabric | partial | 59 |
| [Bartering Station](https://modrinth.com/mod/bartering-station) | 7,805,470 | fabric | partial | 8 |
| [Cave Dust](https://modrinth.com/mod/cave-dust) | 7,797,653 | fabric | partial | 0 |
| [Nvidium](https://modrinth.com/mod/nvidium) | 7,772,628 | fabric | hard | 16 |
| [Auth Me](https://modrinth.com/mod/auth-me) | 7,748,708 | fabric | hard | 24 |
| [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp) | 7,736,351 | fabric | partial | 49 |
| [Wakes](https://modrinth.com/mod/wakes) | 7,729,377 | fabric | hard | 12 |
| [Better Compatibility Checker](https://modrinth.com/mod/better-compatibility-checker) | 7,698,139 |  | can't port (license) | 0 |
| [AdventureZ](https://modrinth.com/mod/adventurez) | 7,690,250 | fabric | partial | 135 |
| [Chat Patches](https://modrinth.com/mod/chatpatches) | 7,521,509 | fabric | partial | 27 |
| [Just Enough Resources (JER)](https://modrinth.com/mod/just-enough-resources-jer) | 7,484,821 |  | can't port (license) | 0 |
| [Every Compat (Wood Good)](https://modrinth.com/mod/every-compat) | 7,448,703 |  | can't port (license) | 0 |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | 7,436,499 |  | can't port (license) | 0 |
| [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement) | 7,407,253 | fabric | easy | 7 |
| [Difficulty Lock](https://modrinth.com/mod/difficulty-lock) | 7,399,640 |  | can't port (license) | 0 |
| [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin) | 7,355,044 | fabric | partial | 12 |
| [Dynamic Surroundings](https://modrinth.com/mod/dynamicsurroundingsfabric) | 7,348,905 | fabric | hard | 150 |
| [SmartBrainLib](https://modrinth.com/mod/smartbrainlib) | 7,346,841 | fabric | partial | 75 |
| [Bridging Mod](https://modrinth.com/mod/bridging-mod) | 7,345,566 | fabric | partial | 5 |
| [MiniHUD](https://modrinth.com/mod/minihud) | 7,319,238 | fabric | hard | 136 |
| [Nether Chested](https://modrinth.com/mod/nether-chested) | 7,303,643 | fabric | partial | 32 |
| [Sit](https://modrinth.com/mod/bl4cks-sit) | 7,298,008 | fabric | easy | 3 |
| [Configured Defaults](https://modrinth.com/mod/configured-defaults) | 7,284,014 | fabric | hard | 0 |
| [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster) | 7,283,569 | fabric | easy | 14 |
| [Jump Over Fences](https://modrinth.com/mod/jump-over-fences) | 7,238,894 | fabric | easy | 1 |
| [TrashSlot](https://modrinth.com/mod/trashslot) | 7,215,644 |  | can't port (license) | 0 |
| [Combat Roll](https://modrinth.com/mod/combat-roll) | 7,180,301 | fabric | partial | 8 |
| [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul) | 7,159,084 | fabric | easy | 2 |
| [Cape Provider](https://modrinth.com/mod/cape-provider) | 7,133,451 | fabric | hard | 20 |
| [KleeSlabs](https://modrinth.com/mod/kleeslabs) | 7,091,966 |  | can't port (license) | 0 |
| [Immersive UI](https://modrinth.com/mod/immersive-ui) | 7,050,212 |  | can't port (license) | 0 |
| [Client Sort](https://modrinth.com/mod/clientsort) | 7,008,428 | fabric | easy | 15 |
| [Fast Scrolling](https://modrinth.com/mod/fast-scrolling) | 7,000,260 | fabric | hard | 0 |
| [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated) | 6,994,832 | fabric | hard | 5 |
| [Gnetum](https://modrinth.com/mod/gnetum) | 6,950,753 | fabric | hard | 37 |
| [Sodium Options Mod Compat](https://modrinth.com/mod/sodium-options-mod-compat) | 6,935,718 |  | can't port (license) | 0 |
| [Sawmill](https://modrinth.com/mod/universal-sawmill) | 6,925,604 |  | can't port (license) | 0 |
| [Explorations](https://modrinth.com/mod/explorations) | 6,878,407 |  | can't port (license) | 0 |
| [YUNG's Menu Tweaks](https://modrinth.com/mod/yungs-menu-tweaks) | 6,867,808 | fabric | partial | 3 |
| [Tool Stats](https://modrinth.com/mod/tool-stats) | 6,819,421 | fabric | partial | 1 |
| [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep) | 6,808,765 | fabric | partial | 2 |
| [True Ending - Ender Dragon Overhaul](https://modrinth.com/mod/true-ending) | 6,802,424 |  | can't port (license) | 0 |
| [Create: Enchantment Industry](https://modrinth.com/mod/create-enchantment-industry) | 6,737,097 | fabric | partial | 38 |
| [Sodium Leaf Culling](https://modrinth.com/mod/sodiumleafculling) | 6,698,966 | fabric | partial | 2 |
| [Applied Energistics 2](https://modrinth.com/mod/ae2) | 6,681,533 |  | can't port (license) | 0 |
| [Spell Engine](https://modrinth.com/mod/spell-engine) | 6,660,525 | fabric | hard | 110 |
| [End Remastered](https://modrinth.com/mod/endrem) | 6,619,784 | fabric | easy | 13 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | 6,588,296 | neoforge | hard | 43 |
| [Exordium](https://modrinth.com/mod/exordium) | 6,557,327 | fabric | hard | 3 |
| [Held Item Info](https://modrinth.com/mod/held-item-info) | 6,493,179 | fabric | partial | 19 |
| [Cobweb](https://modrinth.com/mod/cobweb) | 6,465,603 |  | can't port (license) | 0 |
| [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) | 6,387,680 | neoforge | partial | 16 |
| [Hold My Items](https://modrinth.com/mod/hold-my-items) | 6,382,510 |  | can't port (license) | 0 |
| [Spell Power Attributes](https://modrinth.com/mod/spell-power) | 6,381,942 | fabric | partial | 11 |
| [Jade Addons (Neo/Forge)](https://modrinth.com/mod/jade-addons-forge) | 6,374,389 |  | can't port (license) | 0 |
| [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged) | 6,350,212 | fabric | hard | 43 |
| [Simple Hats](https://modrinth.com/mod/simple-hats) | 6,330,754 |  | can't port (license) | 0 |
| [Fadeless](https://modrinth.com/mod/fadeless) | 6,306,947 | fabric | easy | 5 |
| [SecurityCraft](https://modrinth.com/mod/security-craft) | 6,260,396 | neoforge | hard | 355 |
| [Camera Utils](https://modrinth.com/mod/camera-utils) | 6,254,269 |  | can't port (license) | 0 |
| [Music Notification](https://modrinth.com/mod/music-notification) | 6,250,405 | fabric | partial | 29 |
| [From The Fog](https://modrinth.com/mod/from-the-fog) | 6,248,669 |  | can't port (license) | 0 |
| [Sophisticated Storage](https://modrinth.com/mod/sophisticated-storage) | 6,247,743 |  | can't port (license) | 0 |
| [Ecologics](https://modrinth.com/mod/ecologics) | 6,209,166 |  | can't port (license) | 0 |
| [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher) | 6,176,741 | fabric | partial | 23 |
| [Redirected](https://modrinth.com/mod/redirected) | 6,162,126 | fabric | hard | 52 |
| [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes) | 6,094,938 | fabric | partial | 0 |
| [Snowy Spirit](https://modrinth.com/mod/snowy-spirit) | 6,086,803 |  | can't port (license) | 0 |
| [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings) | 6,065,774 | fabric | easy | 0 |
| [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) | 6,052,826 | neoforge | easy | 11 |
| [Better Days](https://modrinth.com/mod/betterdays) | 6,030,298 | fabric | partial | 11 |
| [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn) | 6,026,210 | fabric | partial | 1 |
| [Better Clouds](https://modrinth.com/mod/better-clouds) | 5,954,874 | fabric | hard | 53 |
| [MezzConfig](https://modrinth.com/mod/mezzconfig) | 5,886,037 | fabric | easy | 1 |
| [Just Enough Professions (JEP)](https://modrinth.com/mod/just-enough-professions-jep) | 5,882,603 | fabric | partial | 3 |
| [Promenade](https://modrinth.com/mod/promenade) | 5,878,614 |  | can't port (license) | 0 |
| [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod) | 5,867,593 | fabric | easy | 0 |
| [Wizards (RPG Series)](https://modrinth.com/mod/wizards) | 5,848,744 |  | can't port (license) | 0 |
| [Modpack Update Checker](https://modrinth.com/mod/modpack-update-checker) | 5,800,862 |  | can't port (license) | 0 |
| [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric) | 5,794,704 | fabric | partial | 172 |
| [MaFgLib](https://modrinth.com/mod/mafglib) | 5,774,616 | neoforge | hard | 197 |
| [Kaleidoscope World Liquor](https://modrinth.com/mod/kaleidoscope-world-liquor) | 5,765,337 |  | can't port (license) | 0 |
| [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt) | 5,754,465 | fabric | partial | 56 |
| [Immersive Paintings](https://modrinth.com/mod/immersive-paintings) | 5,734,631 | fabric | partial | 13 |
| [Silk](https://modrinth.com/mod/silk) | 5,725,118 | fabric | partial | 57 |
| [Mindful Darkness](https://modrinth.com/mod/mindful-darkness) | 5,723,487 | fabric | hard | 21 |
| [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer) | 5,718,490 | fabric | easy | 8 |
| [DragonLoot](https://modrinth.com/mod/dragonloot) | 5,702,174 | fabric | easy | 18 |
| [Structure Gel API](https://modrinth.com/mod/structure-gel-api) | 5,695,186 |  | can't port (license) | 0 |
| [Wraith Waystones](https://modrinth.com/mod/fwaystones) | 5,692,913 | fabric | partial | 25 |
| [Elytra Trims](https://modrinth.com/mod/elytra-trims) | 5,649,080 | fabric | partial | 52 |
| [VulkanMod](https://modrinth.com/mod/vulkanmod) | 5,610,341 | fabric | hard | 202 |
| [Chat Tools](https://modrinth.com/mod/chat-tools) | 5,595,002 | fabric | partial | 34 |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked) | 5,593,938 |  | can't port (license) | 0 |
| [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings) | 5,588,148 |  | can't port (license) | 0 |
| [Runes](https://modrinth.com/mod/runes) | 5,557,524 |  | can't port (license) | 0 |
| [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler) | 5,512,669 | fabric | partial | 11 |
| [Mutant Monsters](https://modrinth.com/mod/mutant-monsters) | 5,494,270 | fabric | partial | 131 |
| [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api) | 5,492,889 | fabric | partial | 29 |
| [Skyblocker • Hypixel Skyblock](https://modrinth.com/mod/skyblocker-liap) | 5,480,081 | fabric | hard | 309 |
| [Reacharound](https://modrinth.com/mod/reacharound) | 5,455,546 |  | can't port (license) | 0 |
| [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight) | 5,435,064 | fabric | partial | 0 |
| [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader) | 5,417,750 | fabric | hard | 6 |
| [TotemCounter](https://modrinth.com/mod/totemcounter) | 5,400,885 | fabric | partial | 10 |
| [Friends&Foes (Forge/NeoForge)](https://modrinth.com/mod/friends-and-foes-forge) | 5,391,779 |  | can't port (license) | 0 |
| [SkyHanni for Hypixel SkyBlock](https://modrinth.com/mod/skyhanni) | 5,371,945 | fabric | hard | 226 |
| [Ok Zoomer - It's Zoom!](https://modrinth.com/mod/ok-zoomer) | 5,367,373 |  | can't port (license) | 0 |
| [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors) | 5,338,082 | fabric | easy | 0 |
| [Towers of the Wild Modded](https://modrinth.com/mod/totw-modded) | 5,336,264 |  | can't port (license) | 0 |
| [FPS - Display](https://modrinth.com/mod/fpsdisplay) | 5,330,376 | fabric | easy | 0 |
| [BedrockIfy](https://modrinth.com/mod/bedrockify) | 5,303,700 |  | can't port (license) | 0 |
| [No Chat Restrictions](https://modrinth.com/mod/no-chat-restrictions) | 5,301,068 | fabric | hard | 5 |
| [Structure Pool API](https://modrinth.com/mod/structure-pool-api) | 5,270,366 | fabric | partial | 4 |
| [Entity View Distance](https://modrinth.com/mod/entity-view-distance) | 5,188,822 | fabric | easy | 10 |
| [Shield Statuses](https://modrinth.com/mod/shield-statuses) | 5,179,962 | fabric | partial | 9 |
| [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks) | 5,162,434 | fabric | partial | 15 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | 5,102,998 | fabric | partial | 2 |
| [Net Music](https://modrinth.com/mod/net-music) | 5,078,514 |  | can't port (license) | 0 |
| [Yuushya Townscape](https://modrinth.com/mod/yuushya-townscape) | 5,074,825 |  | can't port (license) | 0 |
| [Corpse](https://modrinth.com/mod/corpse) | 5,058,024 |  | can't port (license) | 0 |
| [Jade Addons (Fabric)](https://modrinth.com/mod/jade-addons-fabric) | 5,056,917 |  | can't port (license) | 0 |
| [VoidZ](https://modrinth.com/mod/voidz) | 5,050,574 | fabric | partial | 10 |
| [Pufferfish's Skills](https://modrinth.com/mod/skills) | 5,015,913 |  | can't port (license) | 0 |
| [Fragmentum](https://modrinth.com/mod/fragmentum) | 5,002,243 |  | can't port (license) | 0 |
| [Man of Many Planes](https://modrinth.com/mod/man-of-many-planes) | 5,000,855 |  | can't port (license) | 0 |
| [Better Tridents](https://modrinth.com/mod/better-tridents) | 4,997,152 | fabric | partial | 17 |
| [Toni's Immersive Lanterns](https://modrinth.com/mod/immersive-lanterns) | 4,996,779 |  | can't port (license) | 0 |
| [Jewelry (RPG Series)](https://modrinth.com/mod/jewelry) | 4,969,508 |  | can't port (license) | 0 |
| [Thermoo](https://modrinth.com/mod/thermoo) | 4,967,926 | fabric | partial | 49 |
| [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays) | 4,961,631 |  | can't port (license) | 0 |
| [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen) | 4,947,309 | fabric | partial | 11 |
| [PlayerRevive](https://modrinth.com/mod/playerrevive) | 4,932,112 | neoforge | hard | 18 |
| [Colorful Hearts](https://modrinth.com/mod/colorful-hearts) | 4,918,245 | fabric | partial | 13 |
| [Prefab](https://modrinth.com/mod/prefab) | 4,914,051 | fabric | easy | 33 |
| [YUNG's Cave Biomes](https://modrinth.com/mod/yungs-cave-biomes) | 4,913,615 |  | can't port (license) | 0 |
| [Move Subtitles](https://modrinth.com/mod/move-subtitles) | 4,911,449 | fabric | easy | 0 |
| [Common Network](https://modrinth.com/mod/common-network) | 4,904,430 | fabric | easy | 1 |
| [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone) | 4,895,928 | fabric | partial | 4 |
| [Snow](https://modrinth.com/mod/snow) | 4,889,346 |  | can't port (license) | 0 |
| [Nicer Skies](https://modrinth.com/mod/nicer-skies) | 4,887,414 | fabric | hard | 9 |
| [Polymer](https://modrinth.com/mod/polymer) | 4,886,777 | fabric | hard | 400 |
| [Carved Wood](https://modrinth.com/mod/carved-wood) | 4,869,667 |  | can't port (license) | 0 |
| [Frostiful](https://modrinth.com/mod/frostiful) | 4,833,587 | fabric | partial | 156 |
| [L2 Library](https://modrinth.com/mod/l2library) | 4,823,581 | neoforge | partial | 0 |
| [Dungeons and Taverns Ancient City Overhaul](https://modrinth.com/mod/dungeons-and-taverns-ancient-city-overhaul) | 4,805,612 |  | can't port (license) | 0 |
| [Better Than Mending](https://modrinth.com/mod/better-than-mending) | 4,754,458 | fabric | easy | 1 |
| [ToadLib](https://modrinth.com/mod/toadlib) | 4,753,264 | fabric | partial | 19 |
| [Status Effect Timer](https://modrinth.com/mod/statuseffecttimer) | 4,699,232 | fabric | easy | 0 |
| [Distraction Free Recipes (EMI / REI / JEI)](https://modrinth.com/mod/distraction-free-recipes) | 4,671,602 |  | can't port (license) | 0 |
| [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn) | 4,669,317 | fabric | easy | 6 |
| [Longer Chat History](https://modrinth.com/mod/longer-chat-history) | 4,662,365 |  | can't port (license) | 0 |
| [Moar Concrete](https://modrinth.com/mod/moar-concrete) | 4,645,562 | fabric | easy | 0 |
| [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes) | 4,638,235 | fabric | partial | 2 |
| [Diagonal Walls](https://modrinth.com/mod/diagonal-walls) | 4,636,077 | fabric | partial | 0 |
| [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes) | 4,608,472 | fabric | partial | 9 |
| [Storage Drawers](https://modrinth.com/mod/storagedrawers) | 4,594,629 | fabric | partial | 43 |
| [Diagonal Windows](https://modrinth.com/mod/diagonal-windows) | 4,582,964 | fabric | partial | 0 |
| [Server Pinger Fixer](https://modrinth.com/mod/serverpingerfixer) | 4,579,210 | fabric | hard | 1 |
| [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal) | 4,546,192 | fabric | partial | 20 |
| [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps) | 4,537,677 |  | can't port (license) | 0 |
| [WTHIT](https://modrinth.com/mod/wthit) | 4,525,894 |  | can't port (license) | 0 |
| [LibZ](https://modrinth.com/mod/libz) | 4,467,785 | fabric | partial | 5 |
| [No Telemetry](https://modrinth.com/mod/no-telemetry) | 4,462,782 | fabric | hard | 8 |
| [BetterHurtCam](https://modrinth.com/mod/betterhurtcam) | 4,398,683 | fabric | partial | 0 |
| [Medieval Buildings](https://modrinth.com/mod/medieval-buildings) | 4,394,915 |  | can't port (license) | 0 |
| [The Bumblezone - NeoForge/Forge](https://modrinth.com/mod/the-bumblezone) | 4,389,709 |  | can't port (license) | 0 |
| [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn) | 4,376,480 | fabric | hard | 320 |
| [Plasmo Voice](https://modrinth.com/mod/plasmo-voice) | 4,346,613 | fabric | partial | 93 |
| [Grind enchantments](https://modrinth.com/mod/grind-enchantments) | 4,332,379 | fabric | partial | 15 |
| [Fast Item Frames](https://modrinth.com/mod/fast-item-frames) | 4,324,719 | fabric | partial | 27 |
| [CraterLib](https://modrinth.com/mod/craterlib) | 4,311,482 | fabric | partial | 36 |
| [Armor Statues](https://modrinth.com/mod/armor-statues) | 4,288,500 | fabric | partial | 4 |
| [Joy of Painting](https://modrinth.com/mod/joy-of-painting) | 4,285,112 | fabric | hard | 16 |
| [Faux Custom Entity Data](https://modrinth.com/mod/faux-custom-entity-data) | 4,252,815 | fabric | easy | 0 |
| [Female Gender Mod](https://modrinth.com/mod/female-gender) | 4,235,806 | fabric | hard | 73 |
| [Better ModList](https://modrinth.com/mod/better-modlist) | 4,224,874 | neoforge | partial | 26 |
| [Autochef's Delight](https://modrinth.com/mod/autochefs-delight) | 4,203,240 |  | can't port (license) | 0 |
