# Library survey

Hopper's checker run on the 16755 most downloaded Fabric and NeoForge mods that run on the client for Minecraft 26.x on Modrinth, on 2026-12-22, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| can't port (license) | 6112 |
| easy | 3879 |
| partial | 3523 |
| hard | 3219 |
| error | 22 |

## Before and after (since 2026-12-16)

| Verdict | Before | After |
| --- | --- | --- |
| easy | 2459 | 3879 |
| partial | 4484 | 3523 |
| hard | 3463 | 3219 |
| can't port (license) | 5934 | 6112 |
| error | 28 | 22 |

Mods whose verdict changed:

- [Just Enough Items (JEI)](https://modrinth.com/mod/jei): hard → partial
- [Text Placeholder API](https://modrinth.com/mod/placeholder-api): partial → hard
- [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered): partial → hard
- [BadOptimizations](https://modrinth.com/mod/badoptimizations): hard → partial
- [Bookshelf](https://modrinth.com/mod/bookshelf-lib): hard → partial
- [Language Reload](https://modrinth.com/mod/language-reload): hard → partial
- [Clumps](https://modrinth.com/mod/clumps): hard → partial
- [Resourceful Lib](https://modrinth.com/mod/resourceful-lib): partial → hard
- [MidnightLib](https://modrinth.com/mod/midnightlib): partial → hard
- [OptiGUI](https://modrinth.com/mod/optigui): hard → partial
- [Puzzle](https://modrinth.com/mod/puzzle): hard → partial
- [FastQuit](https://modrinth.com/mod/fastquit): hard → partial
- [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation): hard → partial
- [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims): hard → partial
- [Freecam](https://modrinth.com/mod/freecam): partial → hard
- [AttributeFix](https://modrinth.com/mod/attributefix): partial → easy
- [Bobby](https://modrinth.com/mod/bobby): hard → partial
- [Chunky](https://modrinth.com/mod/chunky): partial → hard
- [BetterGrassify](https://modrinth.com/mod/bettergrassify): hard → partial
- [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements): hard → partial
- [Tectonic](https://modrinth.com/mod/tectonic): hard → partial
- [Easy Anvils](https://modrinth.com/mod/easy-anvils): hard → partial
- [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils): partial → hard
- [Easy Magic](https://modrinth.com/mod/easy-magic): partial → hard
- [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie): partial → easy
- [CraftPresence](https://modrinth.com/mod/craftpresence): error → partial
- [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone): hard → partial
- [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded): partial → hard
- [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides): hard → partial
- [Respackopts](https://modrinth.com/mod/respackopts): hard → partial
- [Paxi](https://modrinth.com/mod/paxi): hard → partial
- [UniLib](https://modrinth.com/mod/unilib): hard → partial
- [Highlight](https://modrinth.com/mod/highlight): partial → hard
- [Cull Leaves](https://modrinth.com/mod/cull-leaves): hard → partial
- [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated): hard → partial
- [Iron Furnaces](https://modrinth.com/mod/iron-furnaces): hard → partial
- [Regions Unexplored](https://modrinth.com/mod/regions-unexplored): hard → partial
- [Traveler's Titles](https://modrinth.com/mod/travelers-titles): partial → easy
- [VillagersPlus](https://modrinth.com/mod/villagersplus): hard → partial
- [Smooth Swapping](https://modrinth.com/mod/smooth-swapping): partial → hard
- [GPUBooster](https://modrinth.com/mod/gputape): hard → partial
- [Ageing Spawners](https://modrinth.com/mod/ageing-spawners): partial → easy
- [Status Effect Bars](https://modrinth.com/mod/status-effect-bars): partial → easy
- [CobbleFurnies](https://modrinth.com/mod/cobblefurnies): hard → easy
- [Drip Sounds](https://modrinth.com/mod/dripsounds): partial → easy
- [Better Archeology](https://modrinth.com/mod/better-archeology): hard → partial
- [Cave Dust](https://modrinth.com/mod/cave-dust): partial → easy
- [Bartering Station](https://modrinth.com/mod/bartering-station): partial → hard
- [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp): hard → partial
- [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin): partial → hard
- [Bridging Mod](https://modrinth.com/mod/bridging-mod): partial → easy
- [Nether Chested](https://modrinth.com/mod/nether-chested): partial → hard
- [Sit](https://modrinth.com/mod/bl4cks-sit): partial → easy
- [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul): partial → easy
- [Client Sort](https://modrinth.com/mod/clientsort): partial → hard
- [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep): partial → easy
- [End Remastered](https://modrinth.com/mod/endrem): hard → partial
- [Spell Power Attributes](https://modrinth.com/mod/spell-power): partial → hard
- [Music Notification](https://modrinth.com/mod/music-notification): hard → partial
- [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric): hard → partial
- [Immersive Paintings](https://modrinth.com/mod/immersive-paintings): partial → easy
- [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer): partial → easy
- [FPS - Display](https://modrinth.com/mod/fpsdisplay): partial → easy
- [Entity View Distance](https://modrinth.com/mod/entity-view-distance): partial → hard
- [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks): hard → partial
- [VoidZ](https://modrinth.com/mod/voidz): partial → easy
- [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed): hard → easy
- [Thermoo](https://modrinth.com/mod/thermoo): hard → partial
- [Prefab](https://modrinth.com/mod/prefab): hard → partial
- [Common Network](https://modrinth.com/mod/common-network): partial → hard
- [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone): partial → easy
- [Better Than Mending](https://modrinth.com/mod/better-than-mending): partial → easy
- [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn): partial → hard
- [Moar Concrete](https://modrinth.com/mod/moar-concrete): partial → easy
- [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes): partial → easy
- [Storage Drawers](https://modrinth.com/mod/storagedrawers): hard → partial
- [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal): hard → partial
- [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn): error → hard
- [CraterLib](https://modrinth.com/mod/craterlib): hard → partial
- [Joy of Painting](https://modrinth.com/mod/joy-of-painting): partial → hard
- [Screenshot Viewer](https://modrinth.com/mod/screenshot-viewer): hard → partial
- [Smooth Scrolling Refurbished](https://modrinth.com/mod/smooth-scrolling-refurbished): hard → partial
- [Create: Dragons Plus](https://modrinth.com/mod/create-dragons-plus): partial → hard
- [Ube's Delight](https://modrinth.com/mod/ubes-delight): hard → partial
- [Emoji Type](https://modrinth.com/mod/emoji-type): hard → partial
- [ItemPhysic Lite](https://modrinth.com/mod/itemphysic-lite): partial → hard
- [Inventory Management](https://modrinth.com/mod/inventory-management): partial → hard
- [Tiny Skeletons](https://modrinth.com/mod/tiny-skeletons): hard → partial
- [Tooltip Scroll](https://modrinth.com/mod/tooltip-scroll): partial → easy
- [AAA Particles](https://modrinth.com/mod/aaa-particles): partial → hard
- [Boids](https://modrinth.com/mod/boids): partial → easy
- [Command Keys](https://modrinth.com/mod/commandkeys): hard → partial
- [Just Hammers](https://modrinth.com/mod/just-hammers): partial → hard
- [Health Indicators](https://modrinth.com/mod/health-indicators): partial → hard
- [ItemPhysic](https://modrinth.com/mod/itemphysic): partial → hard
- [Scribble](https://modrinth.com/mod/scribble): hard → partial
- [Spyglass Improvements](https://modrinth.com/mod/spyglass-improvements): partial → hard
- [Extended Drawers](https://modrinth.com/mod/extended-drawers): hard → partial
- [IJM's Tweaks](https://modrinth.com/mod/ijm-tweaks): partial → hard
- [XP Tome](https://modrinth.com/mod/xp-tome): partial → easy
- [Iron Chests](https://modrinth.com/mod/iron-chests): hard → partial
- [Friendly Fire](https://modrinth.com/mod/friendly-fire): partial → easy
- [Tom's Trading Network](https://modrinth.com/mod/toms-trading-network): hard → easy
- [PneumonoCore](https://modrinth.com/mod/pneumono_core): partial → hard
- [Passable Foliage 🌳](https://modrinth.com/mod/passable-foliage): partial → hard
- [BactroMod](https://modrinth.com/mod/bactromod): partial → hard
- [Immersive Hotbar](https://modrinth.com/mod/immersive-hotbar): partial → easy
- [Music Maker](https://modrinth.com/mod/music-maker-mod): hard → partial
- [Block Runner](https://modrinth.com/mod/block-runner): partial → easy
- [Mythic Upgrades](https://modrinth.com/mod/mythic-upgrades): partial → hard
- [Smooth Skies](https://modrinth.com/mod/smooth-skies): partial → easy
- [Powah!](https://modrinth.com/mod/powah): partial → hard
- [Mob Sunscreen](https://modrinth.com/mod/mob-sunscreen): partial → easy
- [Effect Timer Plus](https://modrinth.com/mod/effecttimerplus): partial → hard
- [ElevatorMod](https://modrinth.com/mod/elevatormod): partial → hard
- [Immersive Tips](https://modrinth.com/mod/immersive-tips): partial → easy
- [Pro Placer](https://modrinth.com/mod/pro-placer): easy → hard
- [Bookshelf Inspector](https://modrinth.com/mod/bookshelf-inspector): partial → easy
- [Storage Delight](https://modrinth.com/mod/storage-delight): hard → partial
- [Construction Wand (Fabric)](https://modrinth.com/mod/construction-wand-fabric): partial → hard
- [Better Biome Blend](https://modrinth.com/mod/better-biome-blend): hard → partial
- [Horse Expert](https://modrinth.com/mod/horse-expert): partial → hard
- [ExtraSounds Next](https://modrinth.com/mod/extrasoundsforge): hard → partial
- [ARRP](https://modrinth.com/mod/arrp): hard → partial
- [Untitled Duck Mod](https://modrinth.com/mod/untitled-duck-mod): partial → hard
- [ItemSwapper](https://modrinth.com/mod/itemswapper): hard → partial
- [Horseman](https://modrinth.com/mod/horseman): partial → hard
- [Dark Utilities](https://modrinth.com/mod/dark-utilities): partial → hard
- [Transmog](https://modrinth.com/mod/transmog): partial → easy
- [Variants-CIT](https://modrinth.com/mod/variants-cit): hard → partial
- [SkinsRestorer](https://modrinth.com/mod/skinsrestorer): partial → hard
- [Underlay](https://modrinth.com/mod/underlay): partial → hard
- [ME Requester](https://modrinth.com/mod/merequester): partial → easy
- [Effortless Building](https://modrinth.com/mod/effortless-building): partial → hard
- [Amber](https://modrinth.com/mod/amber): partial → hard
- [Smoke Suppression](https://modrinth.com/mod/smoke-suppression): partial → easy
- [Auto HUD](https://modrinth.com/mod/autohud): partial → hard
- [Titanium](https://modrinth.com/mod/titanium): hard → partial
- [Liteminer](https://modrinth.com/mod/liteminer): partial → hard
- [Spiky Spikes](https://modrinth.com/mod/spiky-spikes): hard → partial
- [Magic Mirror](https://modrinth.com/mod/qds-magic-mirror): partial → easy
- [Nameplate](https://modrinth.com/mod/nameplate): partial → easy
- [Customizable Elytra](https://modrinth.com/mod/customizable-elytra): hard → partial
- [Startup Time](https://modrinth.com/mod/startup-time): hard → easy
- [Pig Pen Cipher](https://modrinth.com/mod/pig-pen-cipher): partial → easy
- [EarlyStage](https://modrinth.com/mod/earlystage): hard → partial
- [Scale Me](https://modrinth.com/mod/scaleme): partial → hard
- [UI Lib](https://modrinth.com/mod/ui-lib): hard → partial
- [Chalk (Fabric)](https://modrinth.com/mod/chalk): easy → hard
- [NutritionZ](https://modrinth.com/mod/nutritionz): partial → easy
- [FleshZ](https://modrinth.com/mod/fleshz): hard → easy
- [Alloyed](https://modrinth.com/mod/create-alloyed): hard → partial
- [Reconnectible Chains](https://modrinth.com/mod/reconnectible-chains): partial → hard
- [Birds | Boids Addon](https://modrinth.com/mod/birds-boids-addon): partial → easy
- [Gravestones](https://modrinth.com/mod/pneumono_gravestones): hard → partial
- [Easy NPC](https://modrinth.com/mod/easy-npc): error → hard
- [TravelerZ](https://modrinth.com/mod/travelerz): partial → easy
- [Effectual](https://modrinth.com/mod/effectual): partial → easy
- [2D Projectiles ➵](https://modrinth.com/mod/twod_projectiles): hard → partial
- [Silent Lib](https://modrinth.com/mod/silent-lib): partial → hard
- [Simple Armor Hud](https://modrinth.com/mod/simple-armor-hud): partial → easy
- [Simple Fog Control](https://modrinth.com/mod/simplefog): partial → easy
- [Chalk](https://modrinth.com/mod/chalk-mod): hard → partial
- [Sodium Core Shader Support](https://modrinth.com/mod/sodium-core-shader-support): hard → partial
- [Distinct Potions](https://modrinth.com/mod/distinct-potions): hard → partial
- [MapFrontiers](https://modrinth.com/mod/mapfrontiers): partial → hard
- [Audio Improvements](https://modrinth.com/mod/audio-improvements): hard → partial
- [Advancements Reloaded (AdvancementInfo)](https://modrinth.com/mod/advancements-reloaded): hard → partial
- [JourneyMap Integration](https://modrinth.com/mod/journeymap-integration): partial → easy
- [AsteorBar](https://modrinth.com/mod/asteorbar): partial → easy
- [Moves Like Mafuyu](https://modrinth.com/mod/moves-like-mafuyu): partial → easy
- [MarketGuard for Hypixel SkyBlock](https://modrinth.com/mod/marketguard): easy → hard
- [Glodium](https://modrinth.com/mod/glodium): partial → hard
- [Simple HUD Enhanced](https://modrinth.com/mod/simple-hud-enhanced): partial → easy
- [CraftedCore](https://modrinth.com/mod/crafted-core): hard → partial
- [Completionist's Index](https://modrinth.com/mod/completionists-index): hard → partial
- [View Model](https://modrinth.com/mod/no-ones-view-model): partial → easy
- [Delight Lib](https://modrinth.com/mod/delight-lib): hard → partial
- [Straw Statues](https://modrinth.com/mod/straw-statues): hard → partial
- [Symbol Chat](https://modrinth.com/mod/symbol-chat): hard → partial
- [Armor Poser](https://modrinth.com/mod/armor-poser): hard → partial
- [Sooty Chimneys](https://modrinth.com/mod/sooty-chimneys): partial → easy
- [WorldEdit CUI](https://modrinth.com/mod/worldedit-cui): partial → hard
- [Better Night Vision](https://modrinth.com/mod/betternightvision): partial → hard
- [Easy NPC: Core](https://modrinth.com/mod/easy-npc-core): error → hard
- [Real Arrow Tip](https://modrinth.com/mod/real-arrow-tip): hard → partial
- [Chat Notify](https://modrinth.com/mod/chatnotify): hard → partial
- [Borderless Mining Updated](https://modrinth.com/mod/borderless-mining-updated): hard → partial
- [Hunter's Return](https://modrinth.com/mod/hunters-return): hard → partial
- [Net Music: Better Experience](https://modrinth.com/mod/net-music-play-list): can't port (license) → partial
- [Paper Doll](https://modrinth.com/mod/paper-doll): partial → easy
- [Easy NPC: Config UI](https://modrinth.com/mod/easy-npc-config-ui): error → hard
- [Mount Opacity](https://modrinth.com/mod/mountopacity): partial → hard
- [Scoreboard Overhaul](https://modrinth.com/mod/scoreboard-overhaul): partial → hard
- [Cosy Critters & Creepy Crawlies](https://modrinth.com/mod/cosy-critters): partial → hard
- [Oracle Index](https://modrinth.com/mod/oracle-index): partial → hard
- [Sodium Fullbright](https://modrinth.com/mod/sodium-fullbright): hard → partial
- [AdvancedAE](https://modrinth.com/mod/advancedae): partial → hard
- [Hopper Gadgetry](https://modrinth.com/mod/hopper-gadgetry): hard → partial
- [NoWheel](https://modrinth.com/mod/nowheel): partial → easy
- [No Death Animation](https://modrinth.com/mod/no-death-animation): partial → easy
- [Map Tooltip](https://modrinth.com/mod/map-tooltip): hard → partial
- [Simple Modpack Update Checker](https://modrinth.com/mod/smuc): hard → easy
- [Rescale (Aspect Ratio)](https://modrinth.com/mod/rescale): partial → easy
- [BindCommands](https://modrinth.com/mod/bindcommands): partial → easy
- [Umbrellas](https://modrinth.com/mod/pneumono_umbrellas): hard → partial
- [Scoreboard Tweaks](https://modrinth.com/mod/scoreboardtweaks): partial → hard
- [Iron Chests](https://modrinth.com/mod/ironchest): partial → easy
- [Compacting](https://modrinth.com/mod/compacting): partial → hard
- [Coordinates Display](https://modrinth.com/mod/coordinates-display): hard → partial
- [Shake Tweaks](https://modrinth.com/mod/shaketweaks): partial → easy
- [Kaf's Valentine Special](https://modrinth.com/mod/kafs-valentine-special): partial → hard
- [X to Xray](https://modrinth.com/mod/x-to-xray): partial → hard
- [Reliable Advancements](https://modrinth.com/mod/reliable-advancements): hard → partial
- [Totally Lit](https://modrinth.com/mod/totally-lit): hard → partial
- [Numeral Ping](https://modrinth.com/mod/numeral-ping): partial → easy
- [Craft Config Lib](https://modrinth.com/mod/craft-config): partial → easy
- [One Enough Item](https://modrinth.com/mod/one-enough-item): partial → easy
- [Measurements](https://modrinth.com/mod/measurements): partial → easy
- [Recipe Book is Pain](https://modrinth.com/mod/rbip): hard → partial
- [More Mouse Tweaks](https://modrinth.com/mod/moremousetweaks): partial → hard
- [Revelationary](https://modrinth.com/mod/revelationary): hard → partial
- [HitRange](https://modrinth.com/mod/hitrange): partial → easy
- [Inventory Buttons](https://modrinth.com/mod/inventory-buttons): partial → easy
- [TPS HUD](https://modrinth.com/mod/tps-hud): hard → easy
- [Additional Banners](https://modrinth.com/mod/additional-banners): partial → easy
- [Countered's Terrain Slabs](https://modrinth.com/mod/countereds-terrain-slabs): hard → partial
- [VTDownloader](https://modrinth.com/mod/vtdownloader): partial → hard
- [Vanilla Notebook ](https://modrinth.com/mod/notebook): partial → easy
- [Basic Weapons](https://modrinth.com/mod/basicweapons): hard → partial
- [Always Eat](https://modrinth.com/mod/always-eat): partial → easy
- [Trinkets Updated](https://modrinth.com/mod/trinkets-updated): partial → hard
- [Voices Of Wynn](https://modrinth.com/mod/vow): hard → partial
- [Immersive Overlays](https://modrinth.com/mod/immersive-overlays): partial → easy
- [No Double Sneak](https://modrinth.com/mod/no-double-sneak): hard → partial
- [Head in the Clouds](https://modrinth.com/mod/head-in-the-clouds): hard → partial
- [Numerical Enchantments](https://modrinth.com/mod/numerical-enchantments): partial → easy
- [Sherds API](https://modrinth.com/mod/sherdsapi): hard → partial
- [Map Link  (formerly Remote Player Waypoints for Xaero's Map)](https://modrinth.com/mod/maplink): partial → hard
- [Even More Instruments!](https://modrinth.com/mod/evenmoreinstruments): partial → hard
- [Online Emotes](https://modrinth.com/mod/online-emotes): hard → partial
- [Enhanced Sound Control](https://modrinth.com/mod/enhanced-sound-control): easy → partial
- [Show Durability](https://modrinth.com/mod/show-durability): partial → hard
- [FiveHead](https://modrinth.com/mod/5head): hard → easy
- [Collision Fix](https://modrinth.com/mod/collision-fix): partial → easy
- [Stackable](https://modrinth.com/mod/stackable127): partial → hard
- [Better Tab Info](https://modrinth.com/mod/bettertabinfo): partial → hard
- [RFTools Base](https://modrinth.com/mod/rftools-base): partial → easy
- [BetterGamma](https://modrinth.com/mod/bettergamma): partial → hard
- [NoExpensive](https://modrinth.com/mod/noexpensive): partial → easy
- [Perspektive](https://modrinth.com/mod/perspektive): partial → easy
- [Dark Mode Everywhere](https://modrinth.com/mod/dark-mode-everywhere): hard → partial
- [Item interactions mod](https://modrinth.com/mod/item-interactions-mod): hard → partial
- [YANDO's Villager Names](https://modrinth.com/mod/villager-names): hard → partial
- [Arda Paths](https://modrinth.com/mod/arda-paths): partial → hard
- [yyz's backpack](https://modrinth.com/mod/yyzs-backpack): hard → partial
- [Enchantments-Plus](https://modrinth.com/mod/enchantments-plus): partial → hard
- [Secret Routes Mod](https://modrinth.com/mod/secret-routes-mod): partial → hard
- [SmoothHud](https://modrinth.com/mod/smooth-hud): hard → easy
- [Chunksmith](https://modrinth.com/mod/chunksmith): partial → hard
- [Xaero's Maps x Waystones](https://modrinth.com/mod/xaeros-maps-x-waystones): hard → easy
- [Create Optical](https://modrinth.com/mod/create-optical): partial → hard
- [Diggus Maximus Reborn](https://modrinth.com/mod/diggus-maximus-reborn): partial → easy
- [Crosshair Tweaks](https://modrinth.com/mod/crosshairtweaks): partial → easy
- [SaveMod](https://modrinth.com/mod/savemod): hard → partial
- [Netherite Tweaks](https://modrinth.com/mod/netherite_tweaks): partial → easy
- [Bloxy's Structures](https://modrinth.com/mod/bloxys-structures): hard → partial
- [Player Health Indicators Invisible Support](https://modrinth.com/mod/player-health-indicators-invisible-support): partial → hard
- [RFTools Utility](https://modrinth.com/mod/rftools-utility): partial → hard
- [AE2 Import Export Card](https://modrinth.com/mod/ae2-import-export-card): partial → easy
- [CMDCam](https://modrinth.com/mod/cmdcam): hard → partial
- [Better Snow Coverage](https://modrinth.com/mod/better-snow-coverage): partial → easy
- [Homeostatic](https://modrinth.com/mod/homeostatic): partial → hard
- [Boss Checklist](https://modrinth.com/mod/boss-checklist): partial → hard
- [Confirm Reset Keys](https://modrinth.com/mod/confirmresetkeys): partial → easy
- [ScreenshotToClipboard](https://modrinth.com/mod/screenshottoclipboard): hard → partial
- [Lightweight Inventory Sorting](https://modrinth.com/mod/lightweight-inventory-sorting): partial → hard
- [Better Search](https://modrinth.com/mod/bettersearch): partial → hard
- [View Bobbing Options](https://modrinth.com/mod/viewboboptions): partial → easy
- [TipTapShow](https://modrinth.com/mod/tiptapshow): hard → easy
- [Easy Mob Farm](https://modrinth.com/mod/easy-mob-farm): partial → hard
- [S-Lib](https://modrinth.com/mod/s-lib): hard → partial
- [Yori3o's Grappling Hooks](https://modrinth.com/mod/yori3os-grappling-hooks): hard → easy
- [Portable Hole](https://modrinth.com/mod/portable-hole): partial → hard
- [NewNeoBlåhaj](https://modrinth.com/mod/newneoblhaj): partial → easy
- [Modular Routers](https://modrinth.com/mod/modular-routers): partial → hard
- [YAML Config](https://modrinth.com/mod/yaml-config): partial → easy
- [Favorita](https://modrinth.com/mod/favorita): partial → hard
- [Translucent Glass](https://modrinth.com/mod/translucent-glass): hard → easy
- [Chest Search Bar](https://modrinth.com/mod/chest-search-bar): partial → hard
- [Desired Servers](https://modrinth.com/mod/desired-servers): hard → partial
- [Some More Blocks](https://modrinth.com/mod/some-more-blocks): hard → partial
- [One Key Miner](https://modrinth.com/mod/onekeyminer): partial → hard
- [Custom Portals](https://modrinth.com/mod/custom-portals): partial → hard
- [Sky GUIs](https://modrinth.com/mod/sky-guis): partial → easy
- [Universal Grid](https://modrinth.com/mod/universal-grid): hard → easy
- [Quality Food](https://modrinth.com/mod/quality-food): hard → partial
- [Creative Fly](https://modrinth.com/mod/creative-fly): partial → easy
- [VM Translation Utility](https://modrinth.com/mod/vmtu): partial → hard
- [CB: Compressed Blocks](https://modrinth.com/mod/cb-compressed-blocks): partial → easy
- [Cinematic Zoom (Fabric)](https://modrinth.com/mod/cinematic-zoom-fabric): easy → hard
- [Actually Harvest](https://modrinth.com/mod/actually-harvest): partial → hard
- [Extended Crafting](https://modrinth.com/mod/extended-crafting): hard → easy
- [Dont Drop Your Compass](https://modrinth.com/mod/ddyc): partial → easy
- [ModListMemory](https://modrinth.com/mod/modlistmemory): partial → hard
- [VanitySlots](https://modrinth.com/mod/vanity): partial → easy
- [Here 'n' There](https://modrinth.com/mod/herenthere): easy → hard
- [Arc Lib](https://modrinth.com/mod/arc): partial → hard
- [LootBeams (Fabric)](https://modrinth.com/mod/lootbeams-manorrahamim): partial → hard
- [Sort It Out!](https://modrinth.com/mod/sort-it-out): partial → easy
- [GrowableOres](https://modrinth.com/mod/growableores): partial → easy
- [VillagersTradingPlus](https://modrinth.com/mod/villagerstradingplus): hard → partial
- [Mystical Customization](https://modrinth.com/mod/mystical-customization): partial → easy
- [Animated Mojang Logo](https://modrinth.com/mod/animated-mojang-logo): partial → easy
- [Beltborne Lanterns](https://modrinth.com/mod/beltborne-lanterns): partial → easy
- [BetterNether: New Dawn](https://modrinth.com/mod/betternether-neoforge): hard → partial
- [Wilder Flowers](https://modrinth.com/mod/wilder-flowers): partial → hard
- [Contagion - A Zombie Infection / Infectious Mod](https://modrinth.com/mod/contagion): partial → hard
- [Better Client](https://modrinth.com/mod/better-client-enc): partial → hard
- [Info Overlay](https://modrinth.com/mod/fpsoverlay): partial → easy
- [Greenlight](https://modrinth.com/mod/greenlight): partial → easy
- [Dynamic Fullbright](https://modrinth.com/mod/dynamic-fullbright): partial → easy
- [Carry On Extend](https://modrinth.com/mod/carry-on-extend): partial → easy
- [Potion Cauldron](https://modrinth.com/mod/potion-cauldron): partial → easy
- [Plonk](https://modrinth.com/mod/plonk): partial → hard
- [Hybrid API [HAPI]](https://modrinth.com/mod/hybrid-api): partial → hard
- [Critical Strike](https://modrinth.com/mod/critical-strike): partial → hard
- [Balkon's WeaponMod: Legacy](https://modrinth.com/mod/balkons-weaponmod-legacy): partial → hard
- [Item Restrictions](https://modrinth.com/mod/item-restrictions): hard → partial
- [Stormie's Spiders](https://modrinth.com/mod/stormies-spiders): partial → hard
- [StutterFix - Refurbished!](https://modrinth.com/mod/stutterfix-refurbished): hard → partial
- [Skin Changer](https://modrinth.com/mod/skin-changer): partial → easy
- [Display Delight Fabric](https://modrinth.com/mod/display-delight-fabric): partial → hard
- [Ipla (item placer 2)](https://modrinth.com/mod/ipla): partial → hard
- [Jobs+](https://modrinth.com/mod/jobsplus): hard → partial
- [Crystal Carpet Addition](https://modrinth.com/mod/crystalcarpetaddition): hard → partial
- [Time & Weather Changer](https://modrinth.com/mod/time-weather-changer): partial → easy
- [HyInfo](https://modrinth.com/mod/hyinfo): partial → hard
- [Shrink](https://modrinth.com/mod/shrink): partial → easy
- [Hide Item Frame](https://modrinth.com/mod/hide-item-frame): partial → easy
- [AutoTools](https://modrinth.com/mod/minecraft_autotools): hard → partial
- [Omni-Hopper](https://modrinth.com/mod/omnihopper): hard → partial
- [Bedrock Miner](https://modrinth.com/mod/next-fabric-bedrock-miner): partial → hard
- [Widgets](https://modrinth.com/mod/widgets): hard → partial
- [Ambience](https://modrinth.com/mod/ambience-v2): hard → partial
- [Refined Storage - JEI Integration](https://modrinth.com/mod/refined-storage-jei-integration): partial → easy
- [Point Blank: Recipe](https://modrinth.com/mod/point-blank-recipe): easy → hard
- [Better Library](https://modrinth.com/mod/better-library): partial → hard
- [Kirin](https://modrinth.com/mod/kirin): hard → partial
- [Tab Tweaks](https://modrinth.com/mod/tabtweaks): partial → hard
- [squaremap](https://modrinth.com/mod/squaremap): partial → hard
- [Puddles & Floods](https://modrinth.com/mod/puddles-floods): partial → hard
- [JAOPCA](https://modrinth.com/mod/jaopca): hard → partial
- [BiomeInfo](https://modrinth.com/mod/biomeinfo): partial → easy
- [HitBox+](https://modrinth.com/mod/hitboxplus): hard → partial
- [Zombie Apocalypse Drops](https://modrinth.com/mod/zombie-apocalypse-drops): partial → easy
- [Simple Update Checker](https://modrinth.com/mod/simple-update-checker): partial → hard
- [Health Bars](https://modrinth.com/mod/new-health-bars): partial → hard
- [Compact Chat](https://modrinth.com/mod/compact-chat): partial → hard
- [Wunderreich](https://modrinth.com/mod/wunderreich): hard → partial
- [GeOre](https://modrinth.com/mod/geore): hard → partial
- [Animal Pens](https://modrinth.com/mod/animalpens): hard → partial
- [Void Fog](https://modrinth.com/mod/void-fog): partial → hard
- [My Resource Pack, My Choice](https://modrinth.com/mod/my-resource-pack): hard → partial
- [Extended block shapes](https://modrinth.com/mod/extshape): hard → partial
- [Modern Dynamics](https://modrinth.com/mod/modern-dynamics): partial → hard
- [Better Boat Movement](https://modrinth.com/mod/better-boat-movement): partial → hard
- [Command Block IDE](https://modrinth.com/mod/command-block-ide): hard → partial
- [Mod Sets](https://modrinth.com/mod/mod-sets): partial → hard
- [WayGL](https://modrinth.com/mod/waygl): hard → partial
- [Industrial Foregoing: Souls](https://modrinth.com/mod/industrial-foregoing-souls): hard → partial
- [GUI Scaler](https://modrinth.com/mod/auto-gui-scaler): partial → easy
- [Console Advancement Sounds](https://modrinth.com/mod/console-advancement-sounds): partial → easy
- [Resource Backpack's](https://modrinth.com/mod/resource-backpacks): hard → partial
- [Toggle Nametags](https://modrinth.com/mod/hidetags): partial → easy
- [AI Player](https://modrinth.com/mod/ai-player): hard → partial
- [Potentials](https://modrinth.com/mod/potentials): hard → partial
- [Auto Attack](https://modrinth.com/mod/auto-attack): partial → easy
- [Enchantment Transfer](https://modrinth.com/mod/enchantment-transfer): partial → easy
- [Immersive Damage Indicators](https://modrinth.com/mod/immersive-damage-indicators): partial → easy
- [Eunomia](https://modrinth.com/mod/eunomia): hard → partial
- [RFTools Power](https://modrinth.com/mod/rftools-power): partial → easy
- [Indestructible Blocks](https://modrinth.com/mod/indestructible-blocks): partial → easy
- [MezzConfigGUI](https://modrinth.com/mod/mezzconfiggui): hard → partial
- [Illagers Wear Armor](https://modrinth.com/mod/illagers-wear-armor): hard → partial
- [Armor Stands](https://modrinth.com/mod/armor-stands): hard → partial
- [Cable Facades](https://modrinth.com/mod/cable-facades): partial → hard
- [Reality City Construction](https://modrinth.com/mod/reality-city-construction): hard → partial
- [Construction Wand - KOTS](https://modrinth.com/mod/construction-wand-kots): partial → easy
- [Spanish Delight Refabricated](https://modrinth.com/mod/spanish-delight-refabricated): hard → partial
- [Anvil Repairing](https://modrinth.com/mod/anvil-repairing): hard → partial
- [Natural Waters](https://modrinth.com/mod/natural-waters): hard → partial
- [Tech Reborn](https://modrinth.com/mod/techreborn): partial → hard
- [No LAN Cheating](https://modrinth.com/mod/nolancheating): hard → partial
- [ReArm: Combat Overhaul](https://modrinth.com/mod/rearm): partial → hard
- [Neo Origins](https://modrinth.com/mod/neo-origins): partial → hard
- [Take It Out — Minecraft Mod (Shulker Picking + Easy Place)](https://modrinth.com/mod/takeitout): partial → easy
- [Am I Up To Date?](https://modrinth.com/mod/aiutd): hard → partial
- [SeedMapper](https://modrinth.com/mod/seedmapper): partial → hard
- [Combat+ Core](https://modrinth.com/mod/combatplus-core): hard → partial
- [Trinkets Continued](https://modrinth.com/mod/trinkets-continued): partial → hard
- [Sushi Go Crafting](https://modrinth.com/mod/sushigocrafting): hard → partial
- [Stack Size Tweaks](https://modrinth.com/mod/stacksizetweaks): partial → hard
- [Pack Manager](https://modrinth.com/mod/pack-manager): hard → partial
- [Tiny Mob Farm Remastered](https://modrinth.com/mod/tiny-mob-farm-remastered): partial → easy
- [Totem Pop Chams](https://modrinth.com/mod/totem-pop-chams): partial → hard
- [Mica](https://modrinth.com/mod/mica): partial → hard
- [Fantastic Wings](https://modrinth.com/mod/fantastic-wings): hard → partial
- [Andromeda](https://modrinth.com/mod/andromeda): hard → partial
- [FireHud](https://modrinth.com/mod/firehud): partial → hard
- [Nemo's Woodcutter](https://modrinth.com/mod/nemos-woodcutter): hard → partial
- [MaceBot](https://modrinth.com/mod/macebot): partial → hard
- [Detexturify | Hypixel Skyblock](https://modrinth.com/mod/detexturify): hard → partial
- [Discontinuous Beacon Beams](https://modrinth.com/mod/discontinuous-beacon-beams): hard → partial
- [Automatic Tool Swap](https://modrinth.com/mod/automatic-tool-swap): partial → easy
- [Global XP](https://modrinth.com/mod/global-xp): partial → easy
- [Vignette Tweaks (Damage Tint + More)](https://modrinth.com/mod/vignettetweaks): partial → hard
- [Enhanced Falling Trees](https://modrinth.com/mod/enhanced-falling-trees): partial → easy
- [Advanced Reach Display](https://modrinth.com/mod/advanced-reach-display): partial → easy
- [Silent's Gems](https://modrinth.com/mod/silents-gems): hard → partial
- [Progressive Bosses](https://modrinth.com/mod/progressive-bosses): hard → partial
- [PackDisabler for Hypixel Skyblock](https://modrinth.com/mod/packdisabler-for-hypixel-skyblock): partial → hard
- [Jobs+ Tools](https://modrinth.com/mod/jobsplustools): partial → hard
- [HUD Manager](https://modrinth.com/mod/hud-manager): hard → partial
- [Custom Totem Particles](https://modrinth.com/mod/custom-totem-particles): hard → partial
- [Spartan Weaponry Unofficial](https://modrinth.com/mod/spartan-weaponry-unofficial): partial → hard
- [Title Tweaks](https://modrinth.com/mod/titletweaks): partial → easy
- [VR Throwing Extensions](https://modrinth.com/mod/vr-throwing-extensions): partial → hard
- [Shut Up Dead Entities](https://modrinth.com/mod/shut-up-dead-entities): hard → partial
- [Easy Auto Cycler](https://modrinth.com/mod/easy-auto-cycler): partial → easy
- [Custom Capes](https://modrinth.com/mod/custom-capes): hard → partial
- [Origins: Legacy](https://modrinth.com/mod/origins-legacy): hard → partial
- [Thorough Keybindings](https://modrinth.com/mod/thorough-keybindings): partial → easy
- [Game Disc Plus](https://modrinth.com/mod/game-disc-plus): partial → easy
- [enchant-golden-apple-reborn](https://modrinth.com/mod/enchant-golden-apple-reborn): hard → partial
- [SmoothTextureFix](https://modrinth.com/mod/smoothtexturefix): partial → hard
- [SuperFancyClouds: Refabricated](https://modrinth.com/mod/superfancyclouds-refabricated): partial → hard
- [MiddleKeyPing](https://modrinth.com/mod/middle-key-ping): partial → hard
- [SettingsManagerLib](https://modrinth.com/mod/settingsmanagerlib): partial → easy
- [CyanSetHome](https://modrinth.com/mod/cyansethome): partial → easy
- [ME Placement Tool](https://modrinth.com/mod/me-placement-tool): easy → hard
- [I see you over there!](https://modrinth.com/mod/i-see-you-over-there): partial → easy
- [pv-addon-groups](https://modrinth.com/mod/pv-addon-groups): hard → partial
- [Just Enough Book](https://modrinth.com/mod/justenoughbook): hard → partial
- [Carpet Extra Extras](https://modrinth.com/mod/carpet-extra-extras): partial → hard
- [Pickle Tweaks](https://modrinth.com/mod/pickle-tweaks): partial → easy
- [Slash Length](https://modrinth.com/mod/slash-length): partial → easy
- [Ancient Structures](https://modrinth.com/mod/ancient-structures): partial → easy
- [Cleaner Menus](https://modrinth.com/mod/cleaner-menus): partial → easy
- [WaterVision](https://modrinth.com/mod/water-vision): hard → partial
- [Fake Players](https://modrinth.com/mod/fake-players): hard → partial
- [No Fog + FullBright](https://modrinth.com/mod/no-fog-plus-fullbright): partial → easy
- [Plane Advancements](https://modrinth.com/mod/plane-advancements): hard → partial
- [PartialHearts](https://modrinth.com/mod/partialhearts): partial → hard
- [RFTools Storage](https://modrinth.com/mod/rftools-storage): partial → easy
- [Wynncraft Dynamic Weather](https://modrinth.com/mod/wynncraft-dynamic-weather): partial → easy
- [Flat Lighting](https://modrinth.com/mod/flat-lighting): hard → partial
- [ClientID](https://modrinth.com/mod/client-id): partial → easy
- [Enhanced Block Entities Reloaded](https://modrinth.com/mod/ebe-reloaded): hard → partial
- [StarHUD](https://modrinth.com/mod/starhud): partial → hard
- [Clean Keystrokes](https://modrinth.com/mod/clean-keystrokes): partial → easy
- [Convenient Effects](https://modrinth.com/mod/convenient-effects): partial → hard
- [Switchy](https://modrinth.com/mod/switchy): hard → partial
- [G4mespeed](https://modrinth.com/mod/g4mespeed): hard → partial
- [Double Hotbar](https://modrinth.com/mod/double-hotbar): partial → easy
- [Wider Tab](https://modrinth.com/mod/wider-tab): hard → easy
- [Knot](https://modrinth.com/mod/knot): hard → partial
- [Cell⁴](https://modrinth.com/mod/cell4): partial → hard
- [Slot Customization API](https://modrinth.com/mod/slot-customization-api): partial → hard
- [The Backrooms](https://modrinth.com/mod/backrooms): hard → partial
- [Pretty Pipes](https://modrinth.com/mod/pretty-pipes): partial → hard
- [Kiss a Friend!](https://modrinth.com/mod/kiss-a-friend): partial → easy
- [ScreenFX](https://modrinth.com/mod/screenfx): partial → hard
- [UsefulFood Reborn](https://modrinth.com/mod/usefulfood-reborn): hard → partial
- [Audition](https://modrinth.com/mod/audition): partial → easy
- [Glow Sticks](https://modrinth.com/mod/glow-sticks): partial → hard
- [Polymorph+](https://modrinth.com/mod/polymorph_plus): partial → hard
- [Abyssal Decor](https://modrinth.com/mod/abyssal-decor): hard → partial
- [Voxy Server](https://modrinth.com/mod/voxyserver): partial → hard
- [Raw Input Buffer](https://modrinth.com/mod/raw-input-buffer): hard → easy
- [adventure-platform-mod](https://modrinth.com/mod/adventure-platform-mod): hard → partial
- [Immersive Crafting](https://modrinth.com/mod/immersive-crafting): partial → easy
- [Chat Sounds](https://modrinth.com/mod/chatsounds): partial → easy
- [FixMCStats](https://modrinth.com/mod/fixmcstats): hard → partial
- [CyanLib](https://modrinth.com/mod/cyanlib): partial → easy
- [FOVU - FOV Unbound!](https://modrinth.com/mod/fovu): hard → partial
- [Attract to Sound ([NEO]Forge/Fabric): Sound & Stealth.](https://modrinth.com/mod/attract-to-sound): partial → hard
- [Movement In GUI](https://modrinth.com/mod/movement-in-gui): partial → hard
- [Firorize](https://modrinth.com/mod/firorize): partial → hard
- [KnockbackSync](https://modrinth.com/mod/knockbacksync): partial → hard
- [Additional Placements](https://modrinth.com/mod/additional-placements): hard → partial
- [Fishing Rod Fix](https://modrinth.com/mod/fishing-rod-fix): hard → partial
- [BugFixerUpper](https://modrinth.com/mod/bugfixerupper): hard → partial
- [ChunkDebug](https://modrinth.com/mod/chunk-debug): partial → hard
- [Rose Bush](https://modrinth.com/mod/rose-bush): partial → easy
- [Pet Frogs and More!](https://modrinth.com/mod/frog-petting): partial → easy
- [More Tools (Polymer)](https://modrinth.com/mod/more-tools): easy → hard
- [WindChime Unofficial Continued](https://modrinth.com/mod/windchime-unofficial-continued): hard → easy
- [Solar Apocalypse](https://modrinth.com/mod/solar-apocalypse): partial → hard
- [RTS building: Build From Above](https://modrinth.com/mod/rts-building-build-from-above): partial → hard
- [Integrated Tunnels](https://modrinth.com/mod/integrated-tunnels): partial → hard
- [Reg's More Foods](https://modrinth.com/mod/reg-more-foods): error → hard
- [Tier Tagger](https://modrinth.com/mod/tiertests): partial → hard
- [Splash Changer](https://modrinth.com/mod/splash-changer): partial → easy
- [Sprint/Sneak Indicator](https://modrinth.com/mod/spreak): partial → easy
- [Day Counter](https://modrinth.com/mod/mc-day-counter): partial → easy
- [EMF Compat: Create](https://modrinth.com/mod/create-emf-compat-skyhook): hard → partial
- [Anisum](https://modrinth.com/mod/anisum): partial → hard
- [Text Animator](https://modrinth.com/mod/text-animator): hard → partial
- [Villagers Drop Emeralds on Death](https://modrinth.com/mod/villagers-drop-emeralds-on-death): partial → easy
- [Restore Chat Links](https://modrinth.com/mod/restore-chat-links): hard → partial
- [Hidden Armour](https://modrinth.com/mod/hidden-armour): partial → easy
- [Reset Keys Confirmation Screen](https://modrinth.com/mod/reset-keys-confirmation-screen): partial → easy
- [Simple Item Editor](https://modrinth.com/mod/simple-item-editor): hard → partial
- [QuickBackupMulti](https://modrinth.com/mod/quickbackupmulti): hard → partial
- [Cave Fog Stabilizer](https://modrinth.com/mod/cave-fog-stabilizer): partial → hard
- [Replication](https://modrinth.com/mod/replication): partial → hard
- [[VSE]Visual Set Edit](https://modrinth.com/mod/visual-set-edit): partial → hard
- [No XP Anvils](https://modrinth.com/mod/no-xp-anvils): partial → easy
- [Patched](https://modrinth.com/mod/patched): hard → partial
- [Input Optimizer](https://modrinth.com/mod/inputoptimizer): hard → partial
- [Sodium/Embeddium Leaf Culling](https://modrinth.com/mod/se-leafculling): partial → easy
- [Tweaks Delight](https://modrinth.com/mod/tweaks-delight): partial → easy
- [TeamTasks: TodoList](https://modrinth.com/mod/todolist): hard → partial
- [Snapper](https://modrinth.com/mod/snapper): hard → partial
- [Large Fluid Tank](https://modrinth.com/mod/large-fluid-tank): hard → partial
- [Not Enough Wands](https://modrinth.com/mod/not-enough-wands): partial → hard
- [Ametrin API](https://modrinth.com/mod/ametrin): hard → partial
- [Penchant](https://modrinth.com/mod/penchant): hard → partial
- [CList](https://modrinth.com/mod/clist): hard → partial
- [Sensible Stackables](https://modrinth.com/mod/sensible-stackables): partial → hard
- [Stamina](https://modrinth.com/mod/staminaz): partial → hard
- [RPG Inventory](https://modrinth.com/mod/rpg-inventory): hard → partial
- [Mob Variants](https://modrinth.com/mod/fryc-mob-variants): hard → partial
- [GoogleChat](https://modrinth.com/mod/google-chat): hard → partial
- [Inventory Scale Fix](https://modrinth.com/mod/inventoryscalefix): partial → easy
- [Component Viewer](https://modrinth.com/mod/component-viewer): hard → partial
- [Lava Vision Enchantment](https://modrinth.com/mod/lava-vision-enchantment): hard → partial
- [Quick Chat](https://modrinth.com/mod/quick-chat): partial → easy
- [Spoorn Armor Attributes](https://modrinth.com/mod/spoorn-armor-attributes): partial → easy
- [Blocks You Need](https://modrinth.com/mod/blocks-you-need): hard → partial
- [Flower Patch](https://modrinth.com/mod/flower-patch): partial → hard
- [Rose Gold Equipment](https://modrinth.com/mod/rose-gold-equipment): partial → easy
- [Armor Quick Swap](https://modrinth.com/mod/armor-quick-swap): partial → easy
- [Daily Rewards](https://modrinth.com/mod/daily-rewards): hard → partial
- [Maxwell the placeable cat](https://modrinth.com/mod/maxwell-the-placeable-cat): partial → easy
- [Mine Menu](https://modrinth.com/mod/mine-menu): partial → hard
- [Carry Me](https://modrinth.com/mod/carry-me): partial → easy
- [ReAnimated](https://modrinth.com/mod/re-animated): partial → hard
- [AE2 WCWT](https://modrinth.com/mod/ae2-wcwt): partial → hard
- [Show Keybinds](https://modrinth.com/mod/showkeybinds): partial → hard
- [More Tools and Armor](https://modrinth.com/mod/more_tools_and_armor): hard → partial
- [Refined Wireless Upgrades](https://modrinth.com/mod/refined-wireless-upgrades): partial → easy
- [Spear Effects](https://modrinth.com/mod/spear-effects): partial → hard
- [Clarity](https://modrinth.com/mod/clarityhud): partial → easy
- [Simple Fullbright](https://modrinth.com/mod/fullbright-simple): partial → easy
- [PVP Tweaks](https://modrinth.com/mod/pvptweak): partial → hard
- [PieChart](https://modrinth.com/mod/piechart): partial → easy
- [Kaleidoscope Nether Refabricated](https://modrinth.com/mod/kaleidoscope-nether-refabricated): partial → hard
- [Modflared](https://modrinth.com/mod/modflared): hard → partial
- [HyBedWars](https://modrinth.com/mod/hybedwars): partial → hard
- [Tor-MC](https://modrinth.com/mod/mcovertor): partial → hard
- [[LDS] Lazy Display System](https://modrinth.com/mod/lazy_display_system): partial → hard
- [Quick Elytra](https://modrinth.com/mod/quickelytra): partial → easy
- [Neo Language Reload](https://modrinth.com/mod/neo-language-reload): hard → partial
- [Xaero's Maps: Multiplayer+](https://modrinth.com/mod/xaeros-maps-multiplayer-plus): hard → easy
- [Infinity Item Editor Re](https://modrinth.com/mod/infinity-item-editor-re): hard → partial
- [Clutter: Bestiary](https://modrinth.com/mod/clutterbestiary): hard → partial
- [Block Outline Customizer](https://modrinth.com/mod/block-outline-customizer): partial → hard
- [Apec](https://modrinth.com/mod/apec): partial → hard
- [Retromod](https://modrinth.com/mod/retromod): error → hard
- [Spoiled](https://modrinth.com/mod/spoiled): partial → hard
- [F-Tech: Core](https://modrinth.com/mod/f-tech-core): partial → easy
- [EMF Compat: Better Combat](https://modrinth.com/mod/emf-compat-better-combat): hard → partial
- [Experience Bottler](https://modrinth.com/mod/experience-bottler): hard → partial
- [HighLightItem](https://modrinth.com/mod/highlightitem): hard → partial
- [KeybindsGalore Plus](https://modrinth.com/mod/keybindsgaloreplus): partial → hard
- [AntiAfk](https://modrinth.com/mod/antiafk): partial → easy
- [Unlimited Enchantments](https://modrinth.com/mod/eposs-unlimited-enchantments): partial → easy
- [Better Elytra Render](https://modrinth.com/mod/better-elytra-render): hard → partial
- [ImmersiveThunder: Reforged](https://modrinth.com/mod/immersivethunder-reforged): partial → easy
- [Bonded](https://modrinth.com/mod/bonded): hard → partial
- [Elytra Autopilot](https://modrinth.com/mod/elytra-autopilot): partial → easy
- [Gauges, Switches & Modules](https://modrinth.com/mod/rsgauges): partial → hard
- [LevelHearts](https://modrinth.com/mod/levelhearts): partial → easy
- [CombatEdit](https://modrinth.com/mod/combatedit): hard → partial
- [Server Waypoint](https://modrinth.com/mod/server_waypoint): hard → partial
- [Cold Breath](https://modrinth.com/mod/cold-breath): partial → easy
- [Visual Keymap](https://modrinth.com/mod/visual-keymap): partial → easy
- [Villager Cycle](https://modrinth.com/mod/villagercycle): partial → easy
- [Texture Builder](https://modrinth.com/mod/texture-builder): hard → partial
- [Chorus Links](https://modrinth.com/mod/chorus-links): partial → easy
- [Spoorn Weapon Attributes](https://modrinth.com/mod/spoorn-weapon-attributes): partial → easy
- [Sneaky Curses](https://modrinth.com/mod/sneaky-curses): partial → hard
- [Mod Menu Command](https://modrinth.com/mod/modmenuc): partial → easy
- [Nemo's Creatures](https://modrinth.com/mod/nemos-creatures): hard → partial
- [Pet Armor](https://modrinth.com/mod/pet-armor): hard → partial
- [Exline's Wool to String](https://modrinth.com/mod/exlines-wool-to-string): easy → hard
- [Excavar](https://modrinth.com/mod/excavar): partial → hard
- [EconomyCraft](https://modrinth.com/mod/economycraft): partial → hard
- [Additional Placements Fabric](https://modrinth.com/mod/additional-placements-fabric): hard → partial
- [Fancy Tab Sections](https://modrinth.com/mod/fancytabsections): hard → partial
- [FeatherMorphClient](https://modrinth.com/mod/feathermorphclient): hard → partial
- [Fishing Ruler](https://modrinth.com/mod/fishing-ruler): partial → easy
- [Days Played](https://modrinth.com/mod/daysplayed): partial → easy
- [Mod Settings](https://modrinth.com/mod/mod-settings): partial → easy
- [Iron Door Key](https://modrinth.com/mod/iron-door-key): partial → easy
- [Shelves](https://modrinth.com/mod/shelf-mod): partial → easy
- [Ruined Equipment](https://modrinth.com/mod/ruined-equipment): partial → easy
- [LibrGetter](https://modrinth.com/mod/libr-getter): hard → partial
- [Item Drops](https://modrinth.com/mod/item-drops): partial → hard
- [Homeostatic Seasons](https://modrinth.com/mod/homeostatic-seasons): partial → hard
- [Herd Mentality](https://modrinth.com/mod/herd-mentality): partial → easy
- [Free camera API](https://modrinth.com/mod/free-camera-api): partial → hard
- [Hologram API](https://modrinth.com/mod/hologram-api): partial → easy
- [Endless Inventory](https://modrinth.com/mod/endless-inventory): partial → hard
- [BBBoatHud](https://modrinth.com/mod/bb_boat_hud): partial → easy
- [Extended Block Shapes - Blockus](https://modrinth.com/mod/extshape_blockus): hard → partial
- [Clean Armor HUD](https://modrinth.com/mod/cleanarmorhud): hard → can't port (license)
- [Big Water](https://modrinth.com/mod/big-water): partial → easy
- [Fire Extinguisher 🧯](https://modrinth.com/mod/fire-extinguisher): partial → hard
- [Book Copy](https://modrinth.com/mod/book-copy): partial → easy
- [Colorly](https://modrinth.com/mod/colorly): partial → hard
- [ClientHarvest](https://modrinth.com/mod/clientharvest): partial → easy
- [Revive Me! - Player Revival Mod](https://modrinth.com/mod/revive-me): partial → hard
- [autodrop](https://modrinth.com/mod/autodrop): partial → hard
- [MoreVanillaTools](https://modrinth.com/mod/morevanillatools): partial → easy
- [Pyrite](https://modrinth.com/mod/pyrite): hard → partial
- [Cosy Critters & Creepy Crawlies [Neo]](https://modrinth.com/mod/cosy-critters-creepy-crawlies-neo): partial → hard
- [JsonEM](https://modrinth.com/mod/jsonem): hard → partial
- [Tiny Redstone](https://modrinth.com/mod/tiny-redstone): partial → hard
- [Plague's Chat Timestamps](https://modrinth.com/mod/plagues-chat-timestamps): partial → hard
- [Xaero Head Tracker](https://modrinth.com/mod/xaero-head-tracker): partial → easy
- [Maple](https://modrinth.com/mod/maple): hard → partial
- [ShulkerPeek](https://modrinth.com/mod/shulkerpeeker): partial → easy
- [Translator++](https://modrinth.com/mod/translatorpp): partial → hard
- [MoreOres+ [Fabric]](https://modrinth.com/mod/moreores-plus-fabric): partial → hard
- [Immersive Enchanting](https://modrinth.com/mod/immersive-enchanting): hard → partial
- [The Graveyard (Unofficial Port)](https://modrinth.com/mod/the-graveyard-unofficial-port): hard → partial
- [XaeroShare](https://modrinth.com/mod/xaeroshare): hard → easy
- [R3CT Daily Quests & Rewards](https://modrinth.com/mod/r3ct-daily-quests-rewards): hard → partial
- [Easy Building](https://modrinth.com/mod/easy-building): partial → easy
- [Functional Armor Trims](https://modrinth.com/mod/functional_trims): hard → partial
- [Render Distance Cycler 1.21.6+](https://modrinth.com/mod/render-distance-cycler): partial → easy
- [Bedrock Coordinates](https://modrinth.com/mod/bedrock-coordinates): hard → easy
- [Reactions](https://modrinth.com/mod/playereactions): partial → easy
- [Health Levels](https://modrinth.com/mod/health-levels): partial → easy
- [Farmer's Crops](https://modrinth.com/mod/farmers-crops): hard → easy
- [Block HightlightFX](https://modrinth.com/mod/block-hightlightfx): partial → easy
- [The Sound Of Walking (A.K.A. Presence Footsteps Lite)](https://modrinth.com/mod/the-sound-of-walking): hard → partial
- [LibTooltips](https://modrinth.com/mod/libtooltips): partial → easy
- [Tetrachord Lib](https://modrinth.com/mod/tetrachord-lib): partial → easy
- [Redy Crosshair](https://modrinth.com/mod/redy-crosshair): partial → easy
- [Simple Crosshair Editor](https://modrinth.com/mod/simple-crosshair-editor): hard → can't port (license)
- [Visual Loot Edit](https://modrinth.com/mod/visual-loot-edit): partial → easy
- [Immersive Pillagers](https://modrinth.com/mod/immersive-pillagers): hard → partial
- [Redstone Tools](https://modrinth.com/mod/redstone-tools): partial → hard
- [Glow Tools](https://modrinth.com/mod/glowtools): partial → hard
- [Tetris MC](https://modrinth.com/mod/tetrismc): partial → easy
- [DirTNT](https://modrinth.com/mod/dirtnt): hard → partial
- [Useful Hats](https://modrinth.com/mod/useful-hats): partial → easy
- [Light Level 2025](https://modrinth.com/mod/light-level-2025): partial → easy
- [Inventory Item Groups](https://modrinth.com/mod/inventory-item-groups): partial → hard
- [ImageFrame Client](https://modrinth.com/mod/imageframeclient): hard → partial
- [DynamicPack](https://modrinth.com/mod/dynamicpack): hard → partial
- [Animal  Weights](https://modrinth.com/mod/animal-weight): partial → hard
- [See Through Water/Lava](https://modrinth.com/mod/see-through-waterlava): partial → easy
- [Item Tooltips](https://modrinth.com/mod/item-tooltips): partial → easy
- [Compressed Furnace](https://modrinth.com/mod/compressed-furnace): hard → partial
- [[ASW] Adaptive Skin Weathering](https://modrinth.com/mod/adaptive-skin-weathering): hard → partial
- [Custom BattleRoyale](https://modrinth.com/mod/custom-battleroyale): partial → hard
- [Biology Dictionary](https://modrinth.com/mod/biology-dictionary): hard → partial
- [Free Camera](https://modrinth.com/mod/free-camera): easy → hard
- [Preventer](https://modrinth.com/mod/preventer): hard → partial
- [Advanced Mouse Sensitivity](https://modrinth.com/mod/advanced-mouse-sensitivity): hard → partial
- [Beginner's Delight](https://modrinth.com/mod/beginners-delight): partial → easy
- [Mod Sound Volume Options](https://modrinth.com/mod/mod-volume-options): partial → easy
- [Enchant the Rainbow](https://modrinth.com/mod/enchant-the-rainbow): hard → partial
- [Unbound Third Person](https://modrinth.com/mod/unbound-third-person): partial → easy
- [Heater](https://modrinth.com/mod/heater): hard → partial
- [Mining Helmet (Now Dyable)](https://modrinth.com/mod/mining-helmet-fabric): partial → easy
- [EffectMC](https://modrinth.com/mod/effectmc): hard → partial
- [Litematica Container Filler](https://modrinth.com/mod/litematica-container-filler): partial → hard
- [AdaptiveView](https://modrinth.com/mod/adaptiveview): partial → easy
- [Reliable Recount](https://modrinth.com/mod/o123456789-backport): partial → hard
- [ChatUtils](https://modrinth.com/mod/chatutils): partial → easy
- [Just Enough Serverless Recipes (JESR)](https://modrinth.com/mod/just-enough-serverless-recipes): hard → partial
- [Gouge](https://modrinth.com/mod/gouge): partial → easy
- [Better Hitbox](https://modrinth.com/mod/better-hitbox): partial → easy
- [SecondChat](https://modrinth.com/mod/secondchat): partial → hard
- [LoTAS-Light](https://modrinth.com/mod/lotas-light): partial → hard
- [Capture & Playback](https://modrinth.com/mod/capture-playback): hard → partial
- [SplashFox](https://modrinth.com/mod/splashfox): hard → partial
- [The Murk - Darkness Consumes](https://modrinth.com/mod/murk): hard → easy
- [Cozy's Improved Wolves](https://modrinth.com/mod/cozys-improved-wolves): hard → partial
- [Heralds II](https://modrinth.com/mod/heralds-ii): hard → easy
- [Pearl Trajectories](https://modrinth.com/mod/pearl-trajectories): easy → hard
- [Agritech (AT2)](https://modrinth.com/mod/agritech): partial → easy
- [Precise-gui-scale](https://modrinth.com/mod/precise-gui-scale): partial → hard
- [Extended Compressor](https://modrinth.com/mod/extended-compressor): hard → easy
- [TickRate](https://modrinth.com/mod/tick): hard → partial
- [Not Enough Calculator](https://modrinth.com/mod/notenoughcalculator): partial → easy
- [Xaero Custom Waypoint Colors](https://modrinth.com/mod/xaero-custom-waypoint-colors): hard → partial
- [Mod Menu Updater](https://modrinth.com/mod/modmenu-updater): hard → partial
- [End Remastered Expanded](https://modrinth.com/mod/end-remastered-additions): hard → partial
- [F5 Split](https://modrinth.com/mod/f5-split): partial → easy
- [ResourcesTrees](https://modrinth.com/mod/resourcestrees): hard → partial
- [Spell Checker](https://modrinth.com/mod/spell-checker): partial → easy
- [Shroomcraft](https://modrinth.com/mod/shroomcraft): hard → partial
- [中式甲兵 - Chinese Weapons](https://modrinth.com/mod/chinese-weapons): hard → easy
- [Combo PvP](https://modrinth.com/mod/combo-pvp): partial → easy
- [Atmospheric Fauna](https://modrinth.com/mod/atmospheric-fauna): partial → easy
- [Movement Plus](https://modrinth.com/mod/movement_plus): partial → easy
- [Lost Trinkets Renewed](https://modrinth.com/mod/lost-trinkets-renewed): partial → hard
- [Crystal PVP Utilities](https://modrinth.com/mod/cpvp_utils): partial → easy
- [Kc's Growable Ores](https://modrinth.com/mod/kcs-growable-ores): partial → easy
- [Window Size](https://modrinth.com/mod/window-size): hard → partial
- [AvoMod](https://modrinth.com/mod/avomod): partial → hard
- [Claim Points](https://modrinth.com/mod/claimpoints): partial → hard
- [Bundled](https://modrinth.com/mod/bundled_): hard → partial
- [Chopt](https://modrinth.com/mod/chopt): partial → easy
- [SeymourAnalyzer](https://modrinth.com/mod/seymouranalyzer): partial → hard
- [JourneyMap Waypoint Syncing (JMWS)](https://modrinth.com/mod/journeymap-waypoint-syncing): partial → easy
- [Folders! (Worlds & Servers)](https://modrinth.com/mod/organizable-play-screens): hard → partial
- [Texture Locale Redirector](https://modrinth.com/mod/texture-locale-redirector): hard → partial
- [DaylightChangerStruggle](https://modrinth.com/mod/daylightchangerstruggle): partial → hard
- [KeybindsGalore (HVB007)](https://modrinth.com/mod/keybindsgalore-plus-hvb007): partial → easy
- [Dangerous Stone Cutter](https://modrinth.com/mod/dangerousstonecutter): partial → hard
- [Collapsing Caves](https://modrinth.com/mod/collapsing-caves): partial → easy
- [Enchantment Effects](https://modrinth.com/mod/sb-enchantment-effects): partial → easy
- [planifolia](https://modrinth.com/mod/planifolia): hard → partial
- [Free Cursor](https://modrinth.com/mod/free-cursor): partial → easy
- [Name Tag Upgrade](https://modrinth.com/mod/name-tag-upgrade): hard → partial
- [Modder Name Lib](https://modrinth.com/mod/modder-name-lib): partial → easy
- [MPKMod 2](https://modrinth.com/mod/mpkmod-2): partial → easy
- [Enhanced Farming](https://modrinth.com/mod/enhanced-farming): hard → partial
- [MCA: Romantic Expansion](https://modrinth.com/mod/mca-romantic-expansion): partial → easy
- [Legacy Display](https://modrinth.com/mod/legacy-display): partial → hard
- [Inspect Animations](https://modrinth.com/mod/inspect-animations): partial → hard
- [Better Recipe Book (Adorable♡Girl aVa Seriously Extended)](https://modrinth.com/mod/better-recipe-book-extended): hard → partial
- [Armor Damage Tint](https://modrinth.com/mod/armor-damage-tint): partial → easy
- [Tiny Flowers](https://modrinth.com/mod/tiny-flowers): hard → partial
- [Music Moods](https://modrinth.com/mod/music-moods): hard → partial
- [schrumbos Inventory HUD](https://modrinth.com/mod/schrumbohud): partial → easy
- [Village Masquerade](https://modrinth.com/mod/village-masquerade): hard → partial
- [Not Quests](https://modrinth.com/mod/notquests): hard → partial
- [FPSFlow](https://modrinth.com/mod/fpsflow): partial → easy
- [Particle Culling](https://modrinth.com/mod/particleculling): partial → easy
- [Fullscreen Tweaks](https://modrinth.com/mod/fullscreen-tweaks): partial → easy
- [GrowableOres Extension](https://modrinth.com/mod/growableores-extension): hard → easy
- [Lucky Block](https://modrinth.com/mod/luckyblock): partial → hard
- [Player Visibility](https://modrinth.com/mod/player-visibility): partial → hard
- [Keybind Bug Fixes](https://modrinth.com/mod/keybindbugfixes): partial → hard
- [Extra Sponges](https://modrinth.com/mod/extrasponges): partial → easy
- [Hide Armor Mod](https://modrinth.com/mod/hidearmormod): partial → easy
- [Buff Mobs](https://modrinth.com/mod/buff-mobs): partial → easy
- [Interactic Renewed](https://modrinth.com/mod/interactic-renewed): easy → hard
- [Bloomcraft](https://modrinth.com/mod/bloomcraft): hard → partial
- [Legacy Bows](https://modrinth.com/mod/legacy-bows): hard → partial
- [Better Ping Display Remake](https://modrinth.com/mod/better-ping-display-remake): partial → easy
- [Disable Elytra Outside The End](https://modrinth.com/mod/deote): partial → easy
- [Client Recipe Fix (JEI / REI)](https://modrinth.com/mod/client-recipe-fix): partial → easy
- [Recreative](https://modrinth.com/mod/recreative): partial → easy
- [Clear Head](https://modrinth.com/mod/clearhead): easy → hard
- [Ducky Updater Lib](https://modrinth.com/mod/ducky-updater-lib): partial → easy
- [Polysit](https://modrinth.com/mod/polysit): partial → hard
- [Boosters](https://modrinth.com/mod/boosters): partial → easy
- [Smooth Night](https://modrinth.com/mod/smooth-night): hard → partial
- [Spoty Widget](https://modrinth.com/mod/spoty-widget): partial → easy
- [Treeliable](https://modrinth.com/mod/treeliable): partial → easy
- [Chrono Dawn](https://modrinth.com/mod/chrono-dawn): hard → partial
- [Minecart Trains Fork](https://modrinth.com/mod/minecart-trains-fork): hard → easy
- [eron4u's PvP Utils](https://modrinth.com/mod/eron4us-pvp-utils): partial → easy
- [Skill Proficiencies](https://modrinth.com/mod/skill-proficiencies): hard → partial
- [Give me a new splash text!](https://modrinth.com/mod/give-me-a-new-splash-text): hard → partial
- [Particle Snow](https://modrinth.com/mod/particle-snow): partial → easy
- [Map.png](https://modrinth.com/mod/map.png): hard → partial
- [Hoes Are Scythes](https://modrinth.com/mod/hoes-are-scythes): partial → easy
- [Netherite Plus Mod](https://modrinth.com/mod/netherite-plus-mod): hard → partial
- [Polymer - Quality of Life](https://modrinth.com/mod/polymer-qol): hard → partial
- [Better loading screen](https://modrinth.com/mod/better-loading-screen-mod): partial → easy
- [Block Breaker & Block Placer](https://modrinth.com/mod/breakerplacer): hard → easy
- [Dye All The Things](https://modrinth.com/mod/dyeallthethings): hard → partial
- [Troll Commands](https://modrinth.com/mod/troll-commands): partial → easy
- [BreweryLib](https://modrinth.com/mod/brewerylib): partial → easy
- [Perspective Mod](https://modrinth.com/mod/perspective-mod): hard → easy
- [VillagerUnknown's Platform](https://modrinth.com/mod/villagerunknown-platform): hard → partial
- [Classic Food](https://modrinth.com/mod/classic-food): partial → easy
- [Give Us Terracotta Stairs! (G.U.T.S)](https://modrinth.com/mod/guts): partial → easy
- [Attribute Swap Indicator](https://modrinth.com/mod/attribute-swap-indicator): partial → easy
- [Tab Player Highlighter](https://modrinth.com/mod/tab-player-highlighter): partial → easy
- [VerdantVibes Unofficial Port](https://modrinth.com/mod/verdantvibes-unofficial-port): hard → partial
- [Relics & Artifacts](https://modrinth.com/mod/relics-artifacts): partial → easy
- [SXP](https://modrinth.com/mod/sxp): partial → hard
- [Not Enough Keybinds](https://modrinth.com/mod/not-enough-keybinds): hard → partial
- [Pale Garden Effects](https://modrinth.com/mod/palegardenfx): partial → easy
- [Celestia: Shooting Stars](https://modrinth.com/mod/celestia-sky): hard → easy
- [Spyglass Astronomy Sync](https://modrinth.com/mod/spyglass-astronomy-sync): partial → easy
- [Dio's Lib](https://modrinth.com/mod/diabololib): partial → easy
- [Item Count Background](https://modrinth.com/mod/item-count-background): partial → hard
- [HitColor Plus](https://modrinth.com/mod/hitcolor-plus-donyka): partial → easy
- [Balanced Ore Detector](https://modrinth.com/mod/oredetector): partial → easy
- [Reliable Requiem](https://modrinth.com/mod/reliable-requiem): partial → easy
- [Nyctography](https://modrinth.com/mod/nyctography): partial → easy
- [Timechanger](https://modrinth.com/mod/change-time): partial → easy
- [Big Swords R](https://modrinth.com/mod/big-swords-r): hard → partial
- [Stick It!](https://modrinth.com/mod/stick-it): partial → hard
- [Solar Cooker](https://modrinth.com/mod/solar-cooker): hard → partial
- [Intelligence: Quarry (Vanillaquarry)](https://modrinth.com/mod/quarry): partial → easy
- [Fair Freecam](https://modrinth.com/mod/fairfreecam): partial → hard
- [Vibrant Parrots](https://modrinth.com/mod/vibrant-parrots): hard → partial
- [Don't Make Me Turn This Boat Around](https://modrinth.com/mod/dmmttba): partial → easy
- [Embedded Computer](https://modrinth.com/mod/embeddedcomputer): partial → easy
- [More Stats](https://modrinth.com/mod/more-stats): hard → partial
- [SickSheet's Practice Bot](https://modrinth.com/mod/sicksheets-practice-bot): partial → easy
- [Roblox Doors Music Discs](https://modrinth.com/mod/roblox-doors-music-discs): partial → easy
- [Beautify: ReFoxed](https://modrinth.com/mod/beautify-refoxed): hard → partial
- [Resource Cracker/Tools](https://modrinth.com/mod/resource-cracker): hard → easy
- [Crowmap](https://modrinth.com/mod/crowmap): partial → easy
- [lv wings](https://modrinth.com/mod/lv-wings): hard → partial
- [Back-burner](https://modrinth.com/mod/backburner): partial → easy
- [converse](https://modrinth.com/mod/converse): partial → hard
- [Magic Mod](https://modrinth.com/mod/jcs-magic-mod): partial → hard
- [Simplest Excavators](https://modrinth.com/mod/simplest-excavators): partial → hard
- [ItemPeek](https://modrinth.com/mod/itempeek): partial → easy
- [Azalea Wood Set](https://modrinth.com/mod/azalea-wood-set): hard → partial
- [Genesis Framework](https://modrinth.com/mod/genesis-framework): hard → partial
- [Riptide Shield Fix](https://modrinth.com/mod/riptide-shield-fix): hard → easy
- [More Nemo's Woodcutter Variants](https://modrinth.com/mod/more-nemos-woodcutter-variants): partial → easy
- [Inventory Search](https://modrinth.com/mod/inventory-search): partial → easy
- [Flopper](https://modrinth.com/mod/flopper): hard → partial
- [Achievement Style](https://modrinth.com/mod/achievement-style): partial → easy
- [Island Menu](https://modrinth.com/mod/island-menu): partial → easy
- [Apple Crates](https://modrinth.com/mod/apple-crates): hard → easy
- [Artemis' Laboratory Blocks](https://modrinth.com/mod/artemis-laboratory-blocks): partial → easy
- [Head Browser](https://modrinth.com/mod/headbrowser): hard → partial
- [JsonPatcher](https://modrinth.com/mod/jsonpatcher): hard → partial
- [Flatter Entities](https://modrinth.com/mod/flatter-entities): partial → hard
- [The Silver Age](https://modrinth.com/mod/the-silver-age): hard → partial
- [Intelium](https://modrinth.com/mod/intelium-mod): partial → easy
- [FastLeafDecay](https://modrinth.com/mod/fastleafdecay): hard → easy
- [Better Withered Mobs](https://modrinth.com/mod/better-withered-mobs): partial → hard
- [Dynamic Tooltips](https://modrinth.com/mod/dynamic-tooltips): partial → easy
- [ChainVeinFabric](https://modrinth.com/mod/chainveinfabric): partial → hard
- [Structure Void Toggle](https://modrinth.com/mod/structure-void-toggle): partial → hard
- [SimpleCoords](https://modrinth.com/mod/simplecoords): partial → easy
- [Damage Numbers](https://modrinth.com/mod/damage-numbers): partial → hard
- [Fox Nap](https://modrinth.com/mod/foxnap): partial → easy
- [AE2 Utility](https://modrinth.com/mod/ae2utility): partial → easy
- [Dungeons Reborn](https://modrinth.com/mod/dungeonsreborn): hard → partial
- [Buried Wrecks](https://modrinth.com/mod/buried-wrecks): hard → partial
- [Biome Blends](https://modrinth.com/mod/biome-blends): partial → can't port (license)
- [VitalStats](https://modrinth.com/mod/vitalstats): partial → hard
- [Energized Power - Farmer's Delight](https://modrinth.com/mod/energized-power-fd): hard → partial
- [Fishing Frenzy](https://modrinth.com/mod/fishingfrenzy): hard → partial
- [MineBackup](https://modrinth.com/mod/minebackup): partial → hard
- [Door Jam](https://modrinth.com/mod/door-jam): hard → partial
- [BBL Core](https://modrinth.com/mod/bbl-core): partial → hard
- [Durability Visibility Options](https://modrinth.com/mod/durability_visibility_options): hard → partial
- [AutoReconnector-Fabric](https://modrinth.com/mod/autoreconnector-fabric): partial → easy
- [BankSystem](https://modrinth.com/mod/kroia_banksystem): partial → easy
- [Polymorphic Refined Storage](https://modrinth.com/mod/polymorphic-refined-storage): easy → hard
- [Unobtrusive Effects](https://modrinth.com/mod/unobtrusive-effects): partial → easy
- [Mama's Herbs and Harvest](https://modrinth.com/mod/mamas-herbs-and-harvest): hard → partial
- [Transformable Items](https://modrinth.com/mod/transformableitems): partial → hard
- [swirling smoke](https://modrinth.com/mod/swirling-smoke): partial → easy
- [Voxelized Furniture](https://modrinth.com/mod/voxelized-furniture): hard → partial
- [PeterWolf’s Planes](https://modrinth.com/mod/peterwolfs-planes): hard → easy
- [Useful Carts](https://modrinth.com/mod/useful-carts): partial → hard
- [Build Better](https://modrinth.com/mod/build-better): partial → hard
- [Bobby Share](https://modrinth.com/mod/bobby-share): easy → hard
- [Lost Worlds LC](https://modrinth.com/mod/lost-worlds-lc): hard → partial
- [Simple Boats](https://modrinth.com/mod/simple-boats): partial → easy
- [Chat Copy](https://modrinth.com/mod/chat-copy): partial → easy
- [Easy Brewing](https://modrinth.com/mod/easy-brewing): hard → partial
- [BotArmy](https://modrinth.com/mod/botarmy): partial → easy
- [EMF Compat: Gliders](https://modrinth.com/mod/emf-compat-gliders): hard → easy
- [WhatI'mPressing](https://modrinth.com/mod/whatimpressing): partial → hard
- [Simple Football](https://modrinth.com/mod/simple-football): hard → partial
- [Sound Control](https://modrinth.com/mod/sound_control): partial → easy
- [Mob Civil War](https://modrinth.com/mod/mob-civil-war): hard → partial
- [Slab Machines](https://modrinth.com/mod/slab-machines): hard → partial
- [MoreVanillaLib](https://modrinth.com/mod/morevanillalib): hard → partial
- [Anti Tool Break](https://modrinth.com/mod/anti-tool-break): partial → easy
- [Villager Reroller](https://modrinth.com/mod/villager-reroller): hard → easy
- [Reconnect](https://modrinth.com/mod/reconnect-mod): partial → easy
- [Quit from Game Menu](https://modrinth.com/mod/quit-from-game-menu): partial → easy
- [LocalTime](https://modrinth.com/mod/localtime): partial → easy
- [Custom Model Data Viewer](https://modrinth.com/mod/cmdv): partial → hard
- [ClearVision](https://modrinth.com/mod/clearvision): partial → hard
- [Step Crafter](https://modrinth.com/mod/step-crafter): partial → easy
- [Disable Compliance Notification](https://modrinth.com/mod/disable-compliance-notification): hard → easy
- [Supplemental Tools](https://modrinth.com/mod/sptools): partial → hard
- [AntiDeath-Survival-Assistant](https://modrinth.com/mod/antideath-survival-assistant): partial → hard
- [Item Counts](https://modrinth.com/mod/item-counts): partial → hard
- [TellusCN](https://modrinth.com/mod/telluscn): hard → partial
- [Paintings++](https://modrinth.com/mod/paintings-plus-plus): partial → easy
- [Enhanced Attack Indicator Reborn](https://modrinth.com/mod/enhanced-attack-indicator-reborn): partial → easy
- [StickyKeys](https://modrinth.com/mod/stickykeys): hard → easy
- [MobHealthBar](https://modrinth.com/mod/mobhealthbar): partial → easy
- [Notable Bubble Text (NBT)](https://modrinth.com/mod/nbt): hard → easy
- [Player Health Indicator Plus](https://modrinth.com/mod/playerhealthindicatorplus): partial → hard
- [Wither Turns Skeletons](https://modrinth.com/mod/witherturnsskeletons): hard → partial
- [Projectile Preview](https://modrinth.com/mod/projectile.preview): partial → easy
- [Easy Waypoints](https://modrinth.com/mod/easywaypoints): partial → easy
- [Bale of Sugar Cane](https://modrinth.com/mod/bale-of-sugar-cane): partial → easy
- [Health Plus](https://modrinth.com/mod/healthplus): hard → easy
- [ZoomUP](https://modrinth.com/mod/zoomup): partial → easy
- [AutoTune FPS](https://modrinth.com/mod/autotune-fps): partial → easy
- [One Money Block](https://modrinth.com/mod/one-money-block): partial → easy
- [Donut Hoppers](https://modrinth.com/mod/donut-hoppers): hard → partial
- [JustQuests](https://modrinth.com/mod/justquests): hard → partial
- [Energized Power - Biomes O' Plenty](https://modrinth.com/mod/energized-power-bop): partial → easy
- [AdaPaxels](https://modrinth.com/mod/adapaxels): partial → easy
- [Keyboard Wizard CE](https://modrinth.com/mod/keyboard-wizard-ce): partial → easy
- [CodeClient](https://modrinth.com/mod/codeclient): hard → partial
- [Pipe Connector](https://modrinth.com/mod/pipe-connector): easy → hard
- [Ductwork](https://modrinth.com/mod/ductwork): hard → partial
- [Create Fly: Crafts & Additions](https://modrinth.com/mod/create-fly-crafts-additions-unofficial-port): partial → hard
- [Energetic Sheep](https://modrinth.com/mod/energetic-sheep): partial → hard
- [Scattered Shards](https://modrinth.com/mod/scattered-shards): hard → partial
- [c418only](https://modrinth.com/mod/c418only): hard → partial
- [Salt's Animal Farm](https://modrinth.com/mod/salts-animal-farm): partial → hard
- [Config Presets](https://modrinth.com/mod/config-presets): hard → easy
- [Robin's Fishery](https://modrinth.com/mod/fishery): partial → easy
- [Ballotbox](https://modrinth.com/mod/ballotbox): partial → hard
- [Canary](https://modrinth.com/mod/canary-safety): partial → easy
- [More Statistics](https://modrinth.com/mod/more-statistics): hard → partial
- [Net Music: Advanced Player](https://modrinth.com/mod/net-music-advanced-player): partial → easy
- [Heirlooms](https://modrinth.com/mod/heirlooms): hard → easy
- [Dungeon Hotbar](https://modrinth.com/mod/dungeon-hotbar): partial → easy
- [SkinCraft](https://modrinth.com/mod/skincraft): partial → easy
- [Enchanting Reimagined](https://modrinth.com/mod/enchanting-reimagined): partial → easy
- [Signfinder](https://modrinth.com/mod/signfinder): partial → hard
- [Undertale HealthBars](https://modrinth.com/mod/undertale-healthbars): partial → hard
- [Random Loot](https://modrinth.com/mod/randomloot): partial → hard
- [Construction Wands Revived](https://modrinth.com/mod/construction-wands-revived): partial → easy
- [BrowserMCEF](https://modrinth.com/mod/browsermod): partial → hard
- [enhanced-movement](https://modrinth.com/mod/enhanced-movement): easy → hard
- [Custom Nickname](https://modrinth.com/mod/custom-nickname): partial → easy
- [Homabric](https://modrinth.com/mod/homabric): partial → easy
- [Better Chunk Borders](https://modrinth.com/mod/better-chunk-borders): partial → easy
- [Litematica Bobby Fix Fork](https://modrinth.com/mod/litematica-bobby-fix-fork): partial → easy
- [Dwarfs and Giants: Size Magic — Potions, Tools & Mobs](https://modrinth.com/mod/dwarfsandgiants): partial → easy
- [FishyAddons](https://modrinth.com/mod/fishyaddons): partial → hard
- [Crop Mod](https://modrinth.com/mod/crop-mod): partial → easy
- [Defensive Measures Mod](https://modrinth.com/mod/defensive-measures): hard → partial
- [NBT Viewer](https://modrinth.com/mod/nbt-viewer-utility): hard → partial
- [Offline Mode Fix](https://modrinth.com/mod/offline-mode-fix): hard → partial
- [Enderscape's Delight](https://modrinth.com/mod/enderscapes-delight): hard → easy
- [VillagerTradeStats](https://modrinth.com/mod/villagertradestats): partial → easy
- [More Affordable Than Ever - Never Too Expensive](https://modrinth.com/mod/more-affordable-than-ever): hard → partial
- [Kinetic Minecart](https://modrinth.com/mod/kinetic-minecart): hard → partial
- [Floralis](https://modrinth.com/mod/floralis): hard → partial
- [TelePastries](https://modrinth.com/mod/telepastries): partial → hard
- [Modern Minecarts](https://modrinth.com/mod/modern-minecarts): hard → partial
- [Locked In Slots](https://modrinth.com/mod/locked-in-slots): partial → hard
- [Simple Pocket Machines](https://modrinth.com/mod/pocketmachines): hard → partial
- [Vulkan Better FPS Slider](https://modrinth.com/mod/vulkan-bfs): hard → partial
- [BookPaste](https://modrinth.com/mod/bookpaste): hard → partial
- [Just Enough Backups (JEB)](https://modrinth.com/mod/justenoughbackups-jeb): partial → hard
- [Enhanced Biomes Music](https://modrinth.com/mod/enhancedbiomemusic): hard → partial
- [TooltipToggles](https://modrinth.com/mod/tooltiptoggles): partial → easy
- [Portable Crates](https://modrinth.com/mod/portable-crates): hard → easy
- [Startup Timer](https://modrinth.com/mod/startup-timer): hard → easy
- [Enhanced Anvils](https://modrinth.com/mod/enhanced-anvils): partial → easy
- [Durability Digits](https://modrinth.com/mod/durability-digits): partial → easy
- [StockMarket](https://modrinth.com/mod/kroia_stockmarket): hard → partial
- [Berries and More](https://modrinth.com/mod/berries-and-more): hard → partial
- [Locator Colors](https://modrinth.com/mod/locator-colors): partial → easy
- [Applied Generators](https://modrinth.com/mod/applied-generators): hard → partial
- [Confetti Lib](https://modrinth.com/mod/confetti-lib): partial → easy
- [Netherite Nuggets](https://modrinth.com/mod/netherite-nuggets): partial → easy
- [Simplified Backpacks](https://modrinth.com/mod/simplified-backpacks): hard → easy
- [StorageBox for Fabric](https://modrinth.com/mod/storagebox-fabric): partial → hard
- [World Install Button](https://modrinth.com/mod/worldinstaller): hard → partial
- [Ping It!](https://modrinth.com/mod/pingit): partial → hard
- [Durability Tooltip](https://modrinth.com/mod/durability_tooltip): partial → easy
- [Xaero's Optimal Beacons Add-On](https://modrinth.com/mod/xaeros-optimal-beacons-add-on): hard → partial
- [Full Bundle Tooltip](https://modrinth.com/mod/full-bundle-tooltip): hard → partial
- [Punchy Moves Unofficial Add-on: Better Lanterns](https://modrinth.com/mod/pmuaddon-better-lanterns): partial → easy
- [SyncRepair](https://modrinth.com/mod/syncrepair): hard → easy
- [Chiseled](https://modrinth.com/mod/chiseled-mod): partial → hard
- [Create Fly: Blocks & Bogies (Unofficial Port)](https://modrinth.com/mod/create-fly-blocks-bogies-unofficial-port): partial → easy
- [Threateningly Mobs Continued](https://modrinth.com/mod/threateningly-mobs-continued): hard → partial
- [Clean View](https://modrinth.com/mod/clean-view): partial → hard
- [Vanilla Rice](https://modrinth.com/mod/vanillarice): partial → easy
- [Simple Health Indicators](https://modrinth.com/mod/simple.health.indicators): partial → hard
- [Multi Line Action Bar](https://modrinth.com/mod/multi-line-action-bar): hard → partial
- [Health Indicators Fairplay](https://modrinth.com/mod/health-indicators-fairplay): partial → hard
- [NekoMusic Client](https://modrinth.com/mod/nekomusic-client): partial → easy
- [Half-Life HEV Suit Voice System](https://modrinth.com/mod/hev-suit-voice-system): partial → easy
- [Armor Chroma Refabricated](https://modrinth.com/mod/armor-chroma-refabricated): partial → easy
- [Snowy Weaponry](https://modrinth.com/mod/snowy-weaponry): partial → easy
- [Anime Run](https://modrinth.com/mod/anime-run): partial → easy
- [Better Health Indicator](https://modrinth.com/mod/better-health-indicator): partial → easy
- [Carpets Core](https://modrinth.com/mod/carpets-core): partial → hard
- [Portable Storage](https://modrinth.com/mod/portable-storage): partial → hard
- [MinigamesMod](https://modrinth.com/mod/minigamesmod): partial → easy
- [View Model Customizer (Animations)](https://modrinth.com/mod/viewmodel-customizer): partial → hard
- [TheDragonLib](https://modrinth.com/mod/thedragonlib): partial → easy
- [Pride Craft](https://modrinth.com/mod/pride-craft): hard → partial
- [WHAT (Spyglass meme)](https://modrinth.com/mod/what-spyglass-mod): partial → hard
- [Instrumental Mobs](https://modrinth.com/mod/instrumental-mobs): hard → partial
- [Toxic Creaking](https://modrinth.com/mod/toxic-creaking): partial → hard
- [MineGIT](https://modrinth.com/mod/minegit): hard → partial
- [MineboxAdditions](https://modrinth.com/mod/mineboxadditions): hard → partial
- [ChromaAnvils](https://modrinth.com/mod/chromaanvils): partial → easy
- [MCCI Compact Fishing Message](https://modrinth.com/mod/mcci-compact-fishing-message): partial → hard
- [Minesweeper In Game](https://modrinth.com/mod/minesweeper-in-game): partial → hard
- [Hex](https://modrinth.com/mod/hex): partial → hard
- [philter](https://modrinth.com/mod/philter): partial → easy
- [Beltborne Lanterns 26.x port](https://modrinth.com/mod/beltborne-lanterns-unofficial-mc-26.x-port): partial → easy
- [Molten Veins](https://modrinth.com/mod/molten-veins): partial → easy
- [Fox Friend Remastered](https://modrinth.com/mod/fox-friend-remastered): hard → partial
- [Echo Pickaxe](https://modrinth.com/mod/echo-pickaxe): partial → easy
- [Create Fly: Bells & Whistles (Unofficial Port)](https://modrinth.com/mod/create-fly-bells-whistles-unofficial-port): hard → easy
- [Wallet](https://modrinth.com/mod/wallet): partial → easy
- [All In One Apocalipse [AIOA]](https://modrinth.com/mod/aioa): partial → easy
- [NoCapes](https://modrinth.com/mod/nocapes): partial → hard
- [VerseCraft](https://modrinth.com/mod/versecraft): hard → partial
- [HighTide's Hypixel SkyBlock Commands](https://modrinth.com/mod/htsbcommands): partial → hard
- [Colorful UI](https://modrinth.com/mod/cui): hard → partial
- [Block Previewer](https://modrinth.com/mod/blocks-previewer): partial → hard
- [Vapeaholic (Fabric)](https://modrinth.com/mod/vapeaholic-fabric): partial → easy
- [Close My Screen](https://modrinth.com/mod/close-my-screen): partial → easy
- [Toggle Visualize](https://modrinth.com/mod/toggle-visualize): hard → partial
- [Flashback Essentials Compatibility](https://modrinth.com/mod/flashback-essentials-compatibility): partial → easy
- [NeoSync](https://modrinth.com/mod/neosync): hard → partial
- [Snitch Mod](https://modrinth.com/mod/snitch-mod): partial → hard
- [DebugGUIScale](https://modrinth.com/mod/debugguiscale): partial → easy
- [Extended Storage](https://modrinth.com/mod/extended-storage): hard → partial
- [RewardZ](https://modrinth.com/mod/rewardz): partial → easy
- [Imprint](https://modrinth.com/mod/imprint): partial → hard
- [Assorted Storage](https://modrinth.com/mod/assorted-storage): hard → partial
- [HB's Foundation](https://modrinth.com/mod/hbs-foundation): partial → hard
- [Waylight](https://modrinth.com/mod/waylight): hard → partial
- [Real Filing Reborn](https://modrinth.com/mod/real-filing-reborn-cabinet-based-item-storage): partial → easy
- [EasyNPC x FTB Quests Compat](https://modrinth.com/mod/easynpc-x-ftb-quests-compat): partial → easy
- [Dark Client](https://modrinth.com/mod/dark-client): partial → hard
- [EasyFind](https://modrinth.com/mod/easyfind): partial → easy
- [BoatJump](https://modrinth.com/mod/joatbump): hard → partial
- [BeaconSaturation](https://modrinth.com/mod/beaconsaturation): partial → easy
- [ParticleGenerator](https://modrinth.com/mod/particlegenerator): partial → easy
- [SharedWorld](https://modrinth.com/mod/sharedworld): partial → hard
- [Dirigo](https://modrinth.com/mod/dirigo): partial → easy
- [Embers and Icicles](https://modrinth.com/mod/embers-and-icicles): partial → hard
- [BoatHandsFree](https://modrinth.com/mod/boathandsfree): partial → easy
- [Voluminous Energy](https://modrinth.com/mod/voluminous_energy): hard → partial
- [Bundle Weight Counter](https://modrinth.com/mod/bundle-weight-counter): partial → hard
- [Emerald Armor](https://modrinth.com/mod/emerald-armor): partial → easy
- [Advanced Fishing](https://modrinth.com/mod/advanced-fishing): hard → partial
- [Dimension Follow](https://modrinth.com/mod/dimension-follow): partial → easy
- [Qualia Carpet Addition](https://modrinth.com/mod/qca): partial → easy
- [Old Donut SMP Scoreboard](https://modrinth.com/mod/old-donut-smp-scoreboard): partial → hard
- [I See Lava (Fork)](https://modrinth.com/mod/i-see-lava-fork): partial → easy
- [guita's Backpacks](https://modrinth.com/mod/guitas-backpacks): hard → partial
- [Create: Cannon Destroying Block](https://modrinth.com/mod/cannon-destroying-block): partial → easy
- [Ticks](https://modrinth.com/mod/ticks): hard → partial
- [More Than A Foxbox](https://modrinth.com/mod/more_than_a_foxbox): hard → partial
- [Particle Tweaker](https://modrinth.com/mod/particle-tweaker): partial → easy
- [Roses](https://modrinth.com/mod/roses-fabric): hard → partial
- [HyperlightDrifta's Mod Menu](https://modrinth.com/mod/hyperlightdriftas-mod-menu): hard → partial
- [Elemental : Reactions](https://modrinth.com/mod/elementalcraft-reactions): hard → partial
- [3D maps Voxy Addon](https://modrinth.com/mod/3d-maps-voxy-addon): partial → hard
- [Blocks for Builders](https://modrinth.com/mod/blocksforbuilders): hard → partial
- [JustSink](https://modrinth.com/mod/justsink): partial → easy
- [Elytra-Slot](https://modrinth.com/mod/elytraslot): partial → hard
- [Particle Visor](https://modrinth.com/mod/particle-visor): hard → partial
- [Falling Wind](https://modrinth.com/mod/falling-wind): partial → easy
- [Redstone Manager](https://modrinth.com/mod/redstone-manager): partial → easy
- [Better Turtle Scute](https://modrinth.com/mod/better-turtle-scute): partial → easy
- [Just Enough Recipe Sharing (JERS)](https://modrinth.com/mod/just-enough-recipe-sharing): partial → easy
- [Archery Things](https://modrinth.com/mod/archery-things): partial → easy
- [Open Parties and Claims: Warfare](https://modrinth.com/mod/open-parties-and-claims-warfare): partial → hard
- [Nutritional Balance](https://modrinth.com/mod/nutritional-balance): hard → easy
- [Elytra Tuning](https://modrinth.com/mod/elytra-tuning): partial → easy
- [CS2box](https://modrinth.com/mod/csgo-box): hard → partial
- [Sneaky Capes](https://modrinth.com/mod/sneaky_capes): hard → partial
- [Eva's Block Finder](https://modrinth.com/mod/blockfinder): partial → easy
- [Sanguine Neural Networks](https://modrinth.com/mod/sanguine-neural-networks): hard → partial
- [ClientCommands](https://modrinth.com/mod/clientcommands): partial → hard
- [TheZenithSword](https://modrinth.com/mod/thezenithsword): partial → hard
- [Food Overhaul](https://modrinth.com/mod/food-overhaul): partial → easy
- [Tab Name Tag](https://modrinth.com/mod/tab-name-tag): partial → easy
- [Shulkers In Bundles](https://modrinth.com/mod/shulkers-in-bundles): hard → partial
- [CISTierTagger](https://modrinth.com/mod/cistiertagger): partial → hard
- [Smart Feeding Troughs](https://modrinth.com/mod/smart-feeding-troughs): hard → easy
- [Combind](https://modrinth.com/mod/combind): partial → easy
- [Cinematic Smoothness](https://modrinth.com/mod/cinematic-smoothness): partial → easy
- [ChattingEnthusiast](https://modrinth.com/mod/chattingenthusiast): partial → hard
- [Assorted Tools](https://modrinth.com/mod/assorted-tools): partial → hard
- [Pale World](https://modrinth.com/mod/paleworld): hard → partial
- [Disable Lightning Render](https://modrinth.com/mod/disable-lightning-render): hard → easy
- [Marathon • Better Toggle Sprint](https://modrinth.com/mod/marathon): partial → easy
- [Illegal Building](https://modrinth.com/mod/illegal-building): hard → partial
- [Unionized Villagers](https://modrinth.com/mod/unionized-villagers): partial → hard
- [Auto Villager (Librarian) Reroll](https://modrinth.com/mod/auto-villager-librarian-reroll): partial → easy
- [Nopo Mod](https://modrinth.com/mod/nopo-mod): partial → hard
- [Simple Quarries](https://modrinth.com/mod/simple-quarries-plus): partial → easy
- [Tenite's PvP Client](https://modrinth.com/mod/tenites-pvp-client): partial → hard
- [CC: RJ45](https://modrinth.com/mod/ccrj45): easy → hard
- [TitleChanger Next](https://modrinth.com/mod/titlechanger-next): partial → hard
- [Undertale Death Screen: Continued](https://modrinth.com/mod/undertale-death-screen-continued): partial → easy
- [Villager Lock](https://modrinth.com/mod/villagerlock): hard → partial
- [Yori3o's Relics 'n Jewelry](https://modrinth.com/mod/yori3os-relics): partial → hard
- [Inventory Overlay](https://modrinth.com/mod/inventory-overlay): partial → easy
- [Build Bugs](https://modrinth.com/mod/build-bugs): partial → easy
- [Material Beacons](https://modrinth.com/mod/material-beacons): partial → easy
- [Fabric-Bedrock-Miner](https://modrinth.com/mod/fabric-bedrock-miner): partial → hard
- [Re-Retro Damage Indicators](https://modrinth.com/mod/re-retro-damage-indicators): partial → easy
- [styled renaming](https://modrinth.com/mod/styled-renaming): partial → easy
- [Centered Inventory](https://modrinth.com/mod/centered-inventory): partial → easy
- [OC Random Block Placement](https://modrinth.com/mod/oc-random-block-placement): hard → easy
- [Subtitles+](https://modrinth.com/mod/subtitles-plus): hard → partial
- [Tomes of Experience](https://modrinth.com/mod/tomes-of-experience): partial → easy
- [Legendary Arsenal](https://modrinth.com/mod/legendary-arsenal): hard → partial
- [Pay Everyone](https://modrinth.com/mod/payeveryone): partial → easy
- [AE2 QoL Client](https://modrinth.com/mod/ae2-qol-client): partial → easy
- [SkillExpNotifier](https://modrinth.com/mod/skillexpnotifier): hard → easy
- [Expandability](https://modrinth.com/mod/expandability): partial → hard
- [ae2helpers](https://modrinth.com/mod/ae2helpers): partial → easy
- [CS - Complementary Structures](https://modrinth.com/mod/complementary-structures): partial → hard
- [Bee GUI](https://modrinth.com/mod/bee-gui): partial → easy
- [Better Leaves](https://modrinth.com/mod/better-leavess): partial → easy
- [Gravestone mod - Graves](https://modrinth.com/mod/gravestone-mod-graves): hard → partial
- [Manic Miner](https://modrinth.com/mod/manic-miner): partial → hard
- [Analog](https://modrinth.com/mod/simple-analog): partial → easy
- [Colorful Torches](https://modrinth.com/mod/torch-color-variants): partial → easy
- [St'ructure Tools Continued (Building Gadget)](https://modrinth.com/mod/structure-tools-continued-building-gadget): partial → hard
- [laowu meme](https://modrinth.com/mod/laowu-meme): hard → partial
- [Scythes Vanilla Mod](https://modrinth.com/mod/scythes-vanilla): hard → partial
- [Language Translator](https://modrinth.com/mod/language-translator): hard → partial
- [AccurateFPS+](https://modrinth.com/mod/accuratefpsplus): partial → easy
- [Crackt](https://modrinth.com/mod/crackt): partial → easy
- [PepeLand Badges](https://modrinth.com/mod/pepelandbadges): partial → easy
- [Computerpc](https://modrinth.com/mod/computerpc): hard → easy
- [Colorful Anvils Unoffical Port](https://modrinth.com/mod/colorful-anvils-unoffical-port): partial → easy
- [HudFabric](https://modrinth.com/mod/hudfabric): partial → hard
- [Flags That Represent](https://modrinth.com/mod/flags-that-represent): hard → partial
- [Sophisticated Ping](https://modrinth.com/mod/sophisticatedping): hard → easy
- [Enchanting-Plus+](https://modrinth.com/mod/enchanting-plus-plus): partial → hard
- [StackUpper](https://modrinth.com/mod/stackupper): partial → hard
- [Tech Extensions](https://modrinth.com/mod/tech-extensions): partial → hard
- [Simply Pots](https://modrinth.com/mod/simply-pots): hard → partial
- [Health Indicators Port](https://modrinth.com/mod/health-indicators-port): partial → hard
- [Latitude](https://modrinth.com/mod/latitude): hard → partial
- [Better Shulker Boxes](https://modrinth.com/mod/better-shulker-boxes): partial → hard
- [Immersive Weapons Compatibility Bridge](https://modrinth.com/mod/immersive-weapons-compatibility-bridge): partial → easy
- [WorldTools-update](https://modrinth.com/mod/worldtools-update): hard → partial
- [ArmorPlus](https://modrinth.com/mod/armorplus): hard → partial
- [SpawnGuard](https://modrinth.com/mod/spawnguard): partial → hard
- [Bobber Begone Next](https://modrinth.com/mod/bobber-begone-next): partial → easy
- [Note This!](https://modrinth.com/mod/note-this): easy → hard
- [Cookie Block](https://modrinth.com/mod/cookie-block): partial → easy
- [Obsidian tools and more](https://modrinth.com/mod/obsidiantoolsandmore): partial → easy
- [Who has Mending?](https://modrinth.com/mod/who-has-mending): partial → easy
- [Butterfly API](https://modrinth.com/mod/butterfly-api): partial → hard
- [Basalt Crusher](https://modrinth.com/mod/basalt-crusher): hard → partial
- [Emerald tools and more](https://modrinth.com/mod/emeraldtoolsandmore): partial → easy
- [Embellish Chat](https://modrinth.com/mod/embellish-chat): partial → hard
- [Ji Zoom Cinematic](https://modrinth.com/mod/ji-zoom-cinematic): easy → hard
- [FPV Freecam](https://modrinth.com/mod/fpv-freecam): partial → hard
- [Super Factory Manager Retro](https://modrinth.com/mod/super-factory-manager-retro): partial → easy
- [Yet Another Thirst](https://modrinth.com/mod/yet-another-thirst): hard → partial
- [RarityGlow](https://modrinth.com/mod/rarityglow): partial → easy
- [Auto Login](https://modrinth.com/mod/auto-login): easy → partial
- [zpxwz Health Indicator](https://modrinth.com/mod/zpxwzs-health-indicator): partial → easy
- [ViveMonkeCraft](https://modrinth.com/mod/vivemonkecraft): hard → easy
- [No Chat Delay](https://modrinth.com/mod/no-chat-delay): hard → partial
- [Donut Orders](https://modrinth.com/mod/donut-order): hard → partial
- [Tiny Pipes](https://modrinth.com/mod/tiny-pipes): partial → hard
- [AntiFreecam-evolved](https://modrinth.com/mod/antifreecam-evolved): partial → hard
- [Iskander Rocket Mod](https://modrinth.com/mod/iskander-rocket-mod): hard → easy
- [SellMod](https://modrinth.com/mod/sellmod): hard → easy
- [International Food - A Farmer's Delight Addon](https://modrinth.com/mod/international-food): hard → easy
- [Essential Localizer](https://modrinth.com/mod/essential-ru): hard → easy
- [Laseredstone](https://modrinth.com/mod/laseredstone): hard → partial
- [[BSL] Better Server List](https://modrinth.com/mod/better-server-list): partial → hard
- [SignTastic](https://modrinth.com/mod/signtastic): easy → hard
- [Rocket Launcher Mod](https://modrinth.com/mod/rocket-launcher-mod): partial → easy
- [Scalable](https://modrinth.com/mod/downloadableduck-scalable): partial → easy
- [MineChromium](https://modrinth.com/mod/minechromium): easy → hard
- [Shut The Noise Up!](https://modrinth.com/mod/shut-the-noise-up): hard → easy
- [Stashlight](https://modrinth.com/mod/stashlight): partial → hard
- [Secure Trade](https://modrinth.com/mod/secure-trade): partial → easy
- [Knots & Rings](https://modrinth.com/mod/knots-and-rings): hard → partial
- [Border Limit Xaero's](https://modrinth.com/mod/border-limit-xaeros): easy → hard
- [Ender Potions](https://modrinth.com/mod/ender-potions): partial → easy
- [Auto Torch](https://modrinth.com/mod/auto-torch-skr): partial → hard
- [Wynnbinds](https://modrinth.com/mod/wynnbinds): hard → easy
- [Wisp & Willow](https://modrinth.com/mod/wisp-willow): hard → partial
- [Village Bounties](https://modrinth.com/mod/village-bounties): partial → easy
- [Adaptive Slot Cursor](https://modrinth.com/mod/adaptive-slot-cursor): hard → partial
- [IconButtons API](https://modrinth.com/mod/iconbuttonsapi): partial → easy
- [Stellaris Extra](https://modrinth.com/mod/stellaris-extra): partial → easy
- [ModUpdaterFabric](https://modrinth.com/mod/modupdaterfabric): hard → easy
- [Nosey](https://modrinth.com/mod/nosey): hard → partial
- [Spyglass Only HUD](https://modrinth.com/mod/spyglass-only-hud): partial → hard
- [Unlimited Combination Enchantment (UCE)](https://modrinth.com/mod/unlimited-combination-enchantment-uce): partial → easy
- [Breakable Blocks](https://modrinth.com/mod/breakable-blocks): partial → easy
- [Slime Buckets](https://modrinth.com/mod/slime-buckets): partial → easy
- [BBL Flight Blocks](https://modrinth.com/mod/bbl-flight-blocks): partial → easy
- [Simple Locks](https://modrinth.com/mod/simple-locks): partial → hard
- [Noob's Container Searcher](https://modrinth.com/mod/noobs-container-searcher): partial → hard
- [Chowder Express](https://modrinth.com/mod/chowder-express): partial → hard
- [Just Block Shapes](https://modrinth.com/mod/just-block-shapes): hard → partial
- [Simple Trash Slot](https://modrinth.com/mod/simple-trash-slot): partial → hard
- [No Scaffolding Down](https://modrinth.com/mod/no-scaffolding-down): partial → hard
- [Configurable Zombie AI](https://modrinth.com/mod/configurable-zombie-ai): partial → easy
- [Enhanced World Creation](https://modrinth.com/mod/enhanced-world-creation): hard → partial
- [Refined Construction Sticks](https://modrinth.com/mod/refined-construction-sticks): partial → hard
- [Faster Boats](https://modrinth.com/mod/faster-boats): partial → easy
- [BetterExperience](https://modrinth.com/mod/betterexperience): partial → hard
- [Crazy Painting](https://modrinth.com/mod/crazy-painting): hard → partial
- [Runeforged](https://modrinth.com/mod/runeforged): hard → partial
- [Subtly Camera Shake](https://modrinth.com/mod/subtly-camera-shake): partial → easy
- [Invariable Paintings: Collector's Stockbook](https://modrinth.com/mod/invarpaint-stockbook): partial → easy
- [Easy Enchant](https://modrinth.com/mod/easy-enchant): partial → hard
- [Superflat Plus](https://modrinth.com/mod/superflat-plus-a5ho9999): hard → partial
- [Realistic Inventory](https://modrinth.com/mod/realistic-inventory): partial → hard
- [ShulkerBoxUtils](https://modrinth.com/mod/shulkerboxutils): partial → easy
- [Item Finder](https://modrinth.com/mod/item_finder): partial → hard
- [BetterFishing](https://modrinth.com/mod/betterfishing): partial → easy
- [TNTCart Counter](https://modrinth.com/mod/tntcart-counter): partial → easy
- [FullbrightUtils](https://modrinth.com/mod/fullbrightutils): easy → hard
- [Keypad Lock](https://modrinth.com/mod/keypad): partial → easy
- [Way Bigger Stacks](https://modrinth.com/mod/way-bigger-stacks): partial → hard
- [Fontrast [Text Customization]](https://modrinth.com/mod/fontrast): hard → partial
- [Zombification](https://modrinth.com/mod/zombification): partial → hard
- [Who Stopped The Music](https://modrinth.com/mod/whostoppedthemusic): hard → partial
- [reconfigure](https://modrinth.com/mod/reconfigure): hard → partial
- [Health Indicator +](https://modrinth.com/mod/health-indicator-ygd0ng7s): partial → hard
- [beyondheights](https://modrinth.com/mod/beyondheights): hard → partial
- [Aim Utils](https://modrinth.com/mod/aim-utils): partial → easy
- [Just enough weapons](https://modrinth.com/mod/just-enough-weapons): partial → easy
- [LegendWatch](https://modrinth.com/mod/legendwatch): partial → hard
- [ItaTiers](https://modrinth.com/mod/itatiers): partial → hard
- [fStats](https://modrinth.com/mod/fstats): partial → hard
- [Spelled](https://modrinth.com/mod/spelled): hard → partial
- [WEGui](https://modrinth.com/mod/wegui): partial → hard
- [Critter Mod](https://modrinth.com/mod/critter-mod): partial → hard
- [Notes](https://modrinth.com/mod/notes-mod): hard → partial
- [Trashed](https://modrinth.com/mod/trashed): hard → partial
- [Camouflage Blocks](https://modrinth.com/mod/camouflage-blocks): hard → partial
- [Herbcraft-BCKS|百草可食](https://modrinth.com/mod/herbcraft-bcks): hard → easy
- [Simple Energy Generator](https://modrinth.com/mod/fabric-simple-generator): hard → partial
- [Chickens Give Feathers](https://modrinth.com/mod/chickens-give-feathers): hard → easy
- [Lever & Button Lights](https://modrinth.com/mod/lever-button-lights): partial → easy
- [Bundle Weight, There's Four!](https://modrinth.com/mod/bundlefour): hard → partial
- [ReBuilder](https://modrinth.com/mod/rebuilder): partial → hard
- [Banner Capes](https://modrinth.com/mod/banner-capes-reforged): hard → partial
- [Vibranium](https://modrinth.com/mod/vibranium): hard → partial
- [Flat Items](https://modrinth.com/mod/flat-items): partial → hard
- [Show Me Your Ponies!](https://modrinth.com/mod/show-me-your-ponies): hard → easy
- [Jesus' Totem](https://modrinth.com/mod/godly-totem): partial → hard
- [Message Display Time](https://modrinth.com/mod/message-display-time): hard → partial
- [Emote](https://modrinth.com/mod/emote): partial → hard
- [Suomi Tier Tagger](https://modrinth.com/mod/suomi-tier-tagger): partial → easy
- [Curse of Curses](https://modrinth.com/mod/curse-of-curses): partial → easy
- [Zombies Utils](https://modrinth.com/mod/zombies-utils): partial → hard
- [MCCI Utils](https://modrinth.com/mod/mcciutils): partial → easy
- [Tools, Armor and Shields](https://modrinth.com/mod/tools-armor-and-shields): partial → hard
- [RemoveAmbientFOV](https://modrinth.com/mod/removeambientfov): partial → easy
- [Autospeller](https://modrinth.com/mod/autospeller): hard → partial
- [Bingo Brewers](https://modrinth.com/mod/bingobrewers): partial → hard
- [Minis](https://modrinth.com/mod/minis): partial → easy
- [Herbcraft_Cuisine|百草可食：膳房分册](https://modrinth.com/mod/herbcraft_cuisine): partial → easy
- [We Get it You Vape](https://modrinth.com/mod/wgiyv): hard → easy
- [Dungeon Run tracker](https://modrinth.com/mod/drt): partial → hard
- [SimpleRepair](https://modrinth.com/mod/simplerepair): partial → easy
- [Simple Config Lib](https://modrinth.com/mod/simple-config-lib): partial → easy
- [Simple Grinder](https://modrinth.com/mod/simplegrinder): hard → partial
- [Globalization](https://modrinth.com/mod/globalization): hard → easy
- [Cozy Tips](https://modrinth.com/mod/cozytips): partial → easy
- [Hammers and Excavators Miners dream](https://modrinth.com/mod/hammers-and-excavators-miners-dream): partial → hard
- [Energized Power - Regions Unexplored](https://modrinth.com/mod/energized-power-ru): partial → easy
- [TR PVP TierTagger](https://modrinth.com/mod/trtierlisttiertagger): partial → hard
- [Ruined Dappled Forest](https://modrinth.com/mod/ruined-dappled-forest): hard → partial
- [Builder's Shulkers](https://modrinth.com/mod/builders-shulkers): partial → hard
- [Legacy Itemmodels](https://modrinth.com/mod/legacyitemmodels): hard → partial
- [RideBattle Lib](https://modrinth.com/mod/ridebattlelib): partial → easy
- [Assorted World](https://modrinth.com/mod/assorted-world): hard → partial
- [CraftyAI](https://modrinth.com/mod/craftyai): easy → partial
- [PackPing](https://modrinth.com/mod/packping): hard → easy
- [CryptoCraft](https://modrinth.com/mod/cryptocraft): hard → easy
- [Registry Blocker](https://modrinth.com/mod/registry-blocker): partial → easy
- [Sift Dimension Backport](https://modrinth.com/mod/sift-backport): partial → easy
- [HearthGuard - Mobs Fear Campfires](https://modrinth.com/mod/hearthguard): partial → easy
- [Fluid Pipes](https://modrinth.com/mod/fluidpipes): hard → partial
- [Coal Nuggets](https://modrinth.com/mod/coal-nuggets): partial → easy
- [Herbcraft_Alchemy|百草可食：炼金分册](https://modrinth.com/mod/herbcraft_alchemy): partial → hard
- [Skyblock Translator](https://modrinth.com/mod/skyblock-translator): partial → hard
- [Xerca's Kitchen](https://modrinth.com/mod/xercas-kitchen): partial → easy
- [Enchantment Shifter](https://modrinth.com/mod/enchantment-shifter): partial → easy
- [Throwable Toasts](https://modrinth.com/mod/throwable-toasts-fork): hard → partial
- [All Items](https://modrinth.com/mod/all-items-fabric): partial → easy
- [MCA Reborn x Easy Villagers Compat](https://modrinth.com/mod/mca-reborn-x-easy-villagers-compat): partial → easy
- [Hold F5](https://modrinth.com/mod/hold-f5): partial → hard
- [Ageing Mobs](https://modrinth.com/mod/ageing-mobs): partial → easy
- [Simple Info Display](https://modrinth.com/mod/simple-info-display): partial → easy
- [Only TP](https://modrinth.com/mod/only-tp): hard → partial
- [Atomics Client](https://modrinth.com/mod/atomics-client): partial → hard
- [Handy Bookshelf](https://modrinth.com/mod/handy-bookshelf): partial → easy
- [Duck Mod](https://modrinth.com/mod/mcduckmod): hard → partial
- [Tsunderify](https://modrinth.com/mod/tsunderify): partial → easy
- [Iron Tanks](https://modrinth.com/mod/iron-tanks): partial → easy
- [Meret](https://modrinth.com/mod/meret): partial → easy
- [Piglin Trading Menu](https://modrinth.com/mod/piglin-trading-menu): partial → easy
- [Arrow pointers](https://modrinth.com/mod/arrow-pointers): partial → hard
- [Better Whitelist](https://modrinth.com/mod/better-whitelist): hard → partial
- [No Hat For Da Ground](https://modrinth.com/mod/no-hat-for-da-ground): partial → hard
- [Storage Drawers (Unofficial Port)](https://modrinth.com/mod/storagedrawers-unofficial-fabric-port): hard → partial
- [Modest flint overhaul](https://modrinth.com/mod/modest-flint-overhaul): partial → hard
- [Stonks](https://modrinth.com/mod/stonks): hard → partial
- [Message Encryption](https://modrinth.com/mod/message-encryption): hard → partial
- [Photography Redeveloped](https://modrinth.com/mod/photography-redeveloped): partial → hard
- [Stack Size Fix](https://modrinth.com/mod/stacksizefix): partial → easy
- [Create: Polyphony](https://modrinth.com/mod/createpolyphony): hard → easy
- [HIKI: The Unseen Horror](https://modrinth.com/mod/hiki-the-unseen-horror): partial → easy
- [Quick Info Panel](https://modrinth.com/mod/quick-info-panel): hard → partial
- [Litematica Material Filter](https://modrinth.com/mod/litematica-material-filter): hard → partial
- [Inventory Slots](https://modrinth.com/mod/inventory-slots): partial → hard
- [Configurable LabPBR Player Armor](https://modrinth.com/mod/configurable-labpbr-player-armor): partial → easy
- [More Metal Grates](https://modrinth.com/mod/more-metal-grates): partial → easy
- [Death Effects](https://modrinth.com/mod/death-effects): partial → easy
- [NotFullyBroken](https://modrinth.com/mod/notfullybroken): partial → easy
- [PingLess Attack Indicator](https://modrinth.com/mod/pingless-attack-indicator): partial → easy
- [Assorted Core](https://modrinth.com/mod/assorted-core): hard → partial
- [Aspect Alchemy](https://modrinth.com/mod/aspect-alchemy): partial → hard
- [Universal Settings](https://modrinth.com/mod/universal-settings): hard → partial
- [AmaTweaks](https://modrinth.com/mod/amatweaks): partial → hard
- [Dissolver Enhanced - Item Transmutation (EMC)](https://modrinth.com/mod/dissolver-enhanced-item-transmutation-emc): partial → easy
- [Manhunt Compass](https://modrinth.com/mod/manhunt_compass): partial → easy
- [No Structure Overlap](https://modrinth.com/mod/no-structure-overlap): hard → partial
- [Jungdab's Turrets](https://modrinth.com/mod/jungdabs-turrets): partial → easy
- [Table Of Uncrafting](https://modrinth.com/mod/table-of-uncrafting): partial → easy
- [RP Info Panel](https://modrinth.com/mod/rp-info-panel): partial → easy
- [Glint & Glamour](https://modrinth.com/mod/glint-and-glamour): partial → hard
- [Skyblock Ultima Tools](https://modrinth.com/mod/skyblock-ultima-tools): partial → easy
- [Expanded Brewery](https://modrinth.com/mod/expandedbrewery): partial → hard
- [Horsing Around](https://modrinth.com/mod/horsing-around): hard → partial
- [BBL Colors](https://modrinth.com/mod/bbl-colors): hard → partial
- [Rails Revamped](https://modrinth.com/mod/rails-revamped): hard → partial
- [Clean View](https://modrinth.com/mod/afkz-clean-view): partial → easy
- [Quest Giver](https://modrinth.com/mod/quest-giver): partial → easy
- [SnowyGUI](https://modrinth.com/mod/snowygui): partial → easy
- [Say](https://modrinth.com/mod/say): partial → easy
- [WynnSpells](https://modrinth.com/mod/wynnspells): hard → easy
- [Shader Profiles](https://modrinth.com/mod/shader-profiles): hard → easy
- [NeoSpeed Zero](https://modrinth.com/mod/neospeedzero): hard → partial
- [Unsettling](https://modrinth.com/mod/unsettling): partial → hard
- [Anvil Enchantment Ordering Guide](https://modrinth.com/mod/anvil-enchantment-ordering-guide): partial → easy
- [Physis](https://modrinth.com/mod/physis): partial → easy
- [Eclipse](https://modrinth.com/mod/eclipse_client): partial → hard
- [Roomopolis](https://modrinth.com/mod/roomopolis): partial → hard
- [Spiritual Magic](https://modrinth.com/mod/spiritual-magic): hard → partial
- [Wrenchest](https://modrinth.com/mod/wrenchest): partial → easy
- [Just Tiers](https://modrinth.com/mod/just-tiers): partial → hard
- [Pack Branding](https://modrinth.com/mod/packbranding): partial → hard
- [Unbounded Bundle](https://modrinth.com/mod/unbounded-bundle): hard → partial
- [FogFree](https://modrinth.com/mod/fogfree): hard → easy
- [Wireless Redstone Lite](https://modrinth.com/mod/wireless-redstone-lite): partial → easy
- [HavenBags - Bag Preview](https://modrinth.com/mod/havenbagspreview): partial → easy
- [Book of Familiars](https://modrinth.com/mod/book-of-familiars): partial → easy
- [CC - Complementary Core](https://modrinth.com/mod/cc-complementary-core): hard → partial
- [Heart Mod](https://modrinth.com/mod/heart-mod): hard → easy
- [SCNicknamer](https://modrinth.com/mod/scnicknamer): partial → easy
- [Sound Acoustic Physics](https://modrinth.com/mod/sound-acoustic-physics): hard → partial
- [Particle Crash Defender](https://modrinth.com/mod/particle-crash-defender): partial → easy
- [Radial](https://modrinth.com/mod/radial): hard → partial
- [Trails - Paw Prints and Particles](https://modrinth.com/mod/pawtrails): partial → hard
- [Box3Blocks（神岛材质包）](https://modrinth.com/mod/box3-blocks): hard → easy
- [Coupons](https://modrinth.com/mod/coupons): hard → partial
- [Arsenal+](https://modrinth.com/mod/arsenal-plus): partial → hard
- [AhhPvP](https://modrinth.com/mod/ahh-pvp): partial → hard
- [Jammies](https://modrinth.com/mod/jammies): hard → partial
- [Player Stats](https://modrinth.com/mod/player_stats): partial → hard
- [GrabAndGo](https://modrinth.com/mod/grabandgo): hard → easy
- [Dynamic View](https://modrinth.com/mod/dynamic-view): partial → easy
- [Horse Powered](https://modrinth.com/mod/horse-powered): partial → hard
- [Hotbar Auto Fill](https://modrinth.com/mod/hotbar-auto-fill): partial → easy
- [Simple Voice Chat Better Groups](https://modrinth.com/mod/simple-voice-chat-better-groups): partial → easy
- [FilloaxLib](https://modrinth.com/mod/filloaxlib): hard → partial
- [Client Functions](https://modrinth.com/mod/clientfunctions): hard → partial
- [Enchantment Peek](https://modrinth.com/mod/enchantment-peek): partial → easy
- [Absolut Revive](https://modrinth.com/mod/absolut-revive): hard → partial
- [Emerald Isle Flora](https://modrinth.com/mod/emerald-isle-flora): hard → partial
- [Dibs!](https://modrinth.com/mod/dibs): partial → easy
- [Create Fly: Deco (Unofficial Port)](https://modrinth.com/mod/create-fly-deco): hard → easy
- [Junk Drawers](https://modrinth.com/mod/junk-drawers): hard → easy
- [Persistent Chat](https://modrinth.com/mod/persistent-chat): partial → hard
- [Persistent Options](https://modrinth.com/mod/persistent-options): hard → easy
- [Grid Inventory](https://modrinth.com/mod/gridinventory): easy → hard
- [Vwoops](https://modrinth.com/mod/vwoops): partial → easy
- [Solid Bar](https://modrinth.com/mod/solid-bar): partial → easy
- [Mson](https://modrinth.com/mod/mson): hard → partial
- [Xaero's Biome Filter](https://modrinth.com/mod/xaeros-biome-filter): easy → hard
- [Gales&Storms](https://modrinth.com/mod/galesandstorms): partial → hard
- [Revive Through Grass! [PlayerRevive add-on]](https://modrinth.com/mod/revive-through-grass): partial → easy
- [Inventory Plus](https://modrinth.com/mod/inventory-plus-trevlar): partial → hard
- [A Minor Convenience](https://modrinth.com/mod/a-minor-convenience): partial → easy
- [Isle of Berk: Fabric Port](https://modrinth.com/mod/isle-of-berk-fabric-port): partial → hard
- [Actually Useful Smithing Table](https://modrinth.com/mod/actually-useful-smithing-table): hard → partial
- [Cinematic Cookery](https://modrinth.com/mod/cinematic-cookery): partial → easy
- [⛏️ Pickaxe game](https://modrinth.com/mod/pickaxe-mod): partial → hard
- [Anything But Fish](https://modrinth.com/mod/anything-but-fish): partial → easy
- [ProtocolExtension](https://modrinth.com/mod/protocolextension): partial → hard
- [Lumen Tooltips](https://modrinth.com/mod/tooltips): hard → partial
- [Salt's Inventory Update](https://modrinth.com/mod/salts-inventory-update): partial → hard
- [Chimera Morph](https://modrinth.com/mod/chimera-morph): hard → partial
- [Automatic replacement](https://modrinth.com/mod/automatic-replacement): partial → easy
- [Player Shells](https://modrinth.com/mod/player-shells): hard → partial
- [Monday Night Minin'](https://modrinth.com/mod/monday-night-mining): hard → partial
- [the scythe](https://modrinth.com/mod/the_scythe): partial → easy
- [Utility Golems](https://modrinth.com/mod/utility-golems): hard → partial
- [Client Chat Channels](https://modrinth.com/mod/client-chat-channels): partial → easy
- [Pride Cape Flags](https://modrinth.com/mod/pride-cape-flags): partial → easy
- [Faster Happy Ghast (FHG)](https://modrinth.com/mod/faster-happy-ghast-fhg): partial → easy
- [Minechants!](https://modrinth.com/mod/minechants): partial → easy
- [Colored Nether Portals](https://modrinth.com/mod/colored-nether-portals): partial → hard
- [Facet](https://modrinth.com/mod/facet-fabric): partial → hard
- [Real Football⚽](https://modrinth.com/mod/real-football): partial → easy
- [Minescript HUD Addon](https://modrinth.com/mod/minescript-hud-addon): partial → easy
- [Chaos Player Revive](https://modrinth.com/mod/player-revive-mc): hard → easy
- [Aluna's Villagers Plus](https://modrinth.com/mod/alunas-villagers-plus): partial → easy
- [No Stack Limit](https://modrinth.com/mod/no-stack-limit): partial → hard
- [Unobtrusive Fog](https://modrinth.com/mod/unobtrusive-fog): partial → easy
- [better tnt minecart](https://modrinth.com/mod/bettertntminecart): partial → easy
- [Toggle Keybinds](https://modrinth.com/mod/toggle-keybinds): partial → easy
- [Disc Jockey Plus](https://modrinth.com/mod/disc-jockey-plus): hard → partial
- [MoreTrees](https://modrinth.com/mod/moretrees): hard → partial
- [CC: Tweaked Unicode Support](https://modrinth.com/mod/cc-tweaked-unicode-support): partial → easy
- [Initially](https://modrinth.com/mod/initially): partial → easy
- [Durability Plus (Updated)](https://modrinth.com/mod/durability-plus-updated): partial → easy
- [Fireball Predictor](https://modrinth.com/mod/fireball-predictor): partial → hard
- [Friendly rabbits](https://modrinth.com/mod/friendly-rabbits): hard → partial
- [Graveless](https://modrinth.com/mod/graveless): partial → hard
- [Nametag Health Indicators](https://modrinth.com/mod/nametag-health-indicators): partial → easy
- [LaserBlade-Tools](https://modrinth.com/mod/laserblade-tools): partial → hard
- [Better Carpet Bots](https://modrinth.com/mod/better-carpet-bots): partial → easy
- [OpenPortals](https://modrinth.com/mod/openportals): partial → hard
- [Visual Creative Tab Editor](https://modrinth.com/mod/visual-creative-tab-editor): partial → hard
- [Rare Fish Finder](https://modrinth.com/mod/rare-fish-finder): partial → hard
- [Immersive Tree Chop](https://modrinth.com/mod/immersive-tree-chop): partial → hard
- [Cold nether](https://modrinth.com/mod/cold-nether): hard → partial
- [Probability Pattern](https://modrinth.com/mod/probability-pattern): partial → easy
- [Instamine](https://modrinth.com/mod/instamine): partial → easy
- [Platter](https://modrinth.com/mod/platter): partial → easy
- [Villagers' Inventory](https://modrinth.com/mod/villagers-inventory): partial → easy
- [Undo Craft](https://modrinth.com/mod/undo-craft): partial → easy
- [Extended Time Potion](https://modrinth.com/mod/extended_time_potion): partial → hard
- [Stackable Elytra Trims](https://modrinth.com/mod/stackable-elytra-trims): hard → partial
- [Boris Lib](https://modrinth.com/mod/boris-lib): partial → hard
- [Bedrock Bridging](https://modrinth.com/mod/bedrock-bridging-mod): partial → easy
- [Tunnel & Trench](https://modrinth.com/mod/tunnel-trench): partial → hard
- [Allow Chat](https://modrinth.com/mod/allow-chat): hard → easy
- [Useful Foundation](https://modrinth.com/mod/useful-foundation): partial → easy
- [Freecam+](https://modrinth.com/mod/aether-freecam): partial → easy
- [Oxidizable Copper Gear](https://modrinth.com/mod/oxidizable-copper-gear): partial → easy
- [Text Effects](https://modrinth.com/mod/text-effects): hard → partial
- [Headlight](https://modrinth.com/mod/headlight): hard → partial
- [OBS Recording Monitor](https://modrinth.com/mod/obs-recording-monitor): easy → hard
- [BlindMe](https://modrinth.com/mod/blindme): hard → partial
- [Golden Potions](https://modrinth.com/mod/golden-potions): partial → hard
- [Advanced Timer](https://modrinth.com/mod/advanced-timer): partial → easy
- [ThisMouth](https://modrinth.com/mod/thismouth): partial → easy
- [MinersAdvantage](https://modrinth.com/mod/minersadvantage): partial → hard
- [Skin Replace](https://modrinth.com/mod/skinreplace): partial → easy
- [Random Crafting Recipe](https://modrinth.com/mod/random-crafting-recipe): partial → easy
- [Jerry's Mod](https://modrinth.com/mod/jerrys-mod): hard → partial
- [Iron Furnace: Reburn](https://modrinth.com/mod/iron-furnace-reburn): hard → partial
- [Loyalty Rewards](https://modrinth.com/mod/loyalty-rewards): partial → easy
- [Mine Prevention](https://modrinth.com/mod/mine-prevention): hard → partial
- [Litematica Zone Focus](https://modrinth.com/mod/litematica-zone-focus): hard → partial
- [Money Talks](https://modrinth.com/mod/money-talks): partial → easy
- [Rawlands](https://modrinth.com/mod/rawlands): hard → partial
- [Eternal Firework Rocket](https://modrinth.com/mod/eternal-firework-rocket): partial → easy
- [Stop Pause My Music](https://modrinth.com/mod/stop_pause_my_music): hard → partial
- [Aquatic Torches Renewed](https://modrinth.com/mod/aquatic-torches-renewed): partial → easy
- [Simple Tracking Compass](https://modrinth.com/mod/simple-tracking-compass): partial → easy
- [Mod Credits](https://modrinth.com/mod/modcredits): partial → easy
- [True Toggle Sprint](https://modrinth.com/mod/truetogglesprint): partial → easy
- [I See Your Chunks](https://modrinth.com/mod/i-see-your-chunks): partial → hard
- [[WATF]Why Are They Fighting?](https://modrinth.com/mod/watf): hard → partial
- [Compass HUD](https://modrinth.com/mod/compass-hud): can't port (license) → easy
- [Increased Chat Height](https://modrinth.com/mod/increased-chat-height): hard → partial
- [Enchantments Normalizer](https://modrinth.com/mod/enchantments-normalizer): partial → easy
- [O123456789f](https://modrinth.com/mod/o123456789f): partial → hard
- [Lonsdaleite Tools (& Omnitool)](https://modrinth.com/mod/lonsdaleite-tools): partial → easy
- [Journey Mode](https://modrinth.com/mod/journey-mode-jm): partial → easy
- [Screen Weather & Biome Effects](https://modrinth.com/mod/screen-weather-biome-effects): partial → easy
- [World of Silence](https://modrinth.com/mod/world-of-silence): hard → partial
- [Sound Awareness](https://modrinth.com/mod/sound-awareness): partial → easy
- [Sanctum](https://modrinth.com/mod/sanctum): partial → hard
- [Tiny Item Counters](https://modrinth.com/mod/tiny-item-counters): easy → hard
- [DonutSMP Streamer Tools](https://modrinth.com/mod/donutsmp-streamer-tools): partial → hard
- [I Have a Crush on a Creeper?!?](https://modrinth.com/mod/creeper-crush): partial → easy
- [OldVisuals](https://modrinth.com/mod/oldvisuals): partial → hard
- [World Templates](https://modrinth.com/mod/world-templates): hard → partial
- [LCull](https://modrinth.com/mod/lcull): hard → easy
- [please stop](https://modrinth.com/mod/please-stop): hard → easy
- [EltrasHud](https://modrinth.com/mod/eltrashud): partial → hard
- [Botanic Magic](https://modrinth.com/mod/botanicmagic): partial → easy
- [Just A Few Pickaxes](https://modrinth.com/mod/a-few-pickaxes): hard → partial
- [Dynamic Trims Updated](https://modrinth.com/mod/dynamic-trims): hard → partial
- [Smooth Sail](https://modrinth.com/mod/smooth-sail): partial → easy
- [Saved Commands](https://modrinth.com/mod/savedcommands): hard → partial
- [Minty Blends](https://modrinth.com/mod/mintyblends): hard → partial
- [Nemo's Quartz](https://modrinth.com/mod/nemos-quartz): hard → partial
- [No Smithing Template ReFabriced](https://modrinth.com/mod/no-smithing-template-refabriced): hard → partial
- [Defalt's Block Selector](https://modrinth.com/mod/defalts-block-selector): partial → easy
- [Who I Am](https://modrinth.com/mod/whoiam): easy → partial
- [Useful Machinery](https://modrinth.com/mod/useful-machinery): hard → partial
- [Vertical Slabs](https://modrinth.com/mod/lexwomy_vertical_slabs): hard → partial
- [Arcane Relics](https://modrinth.com/mod/arcane-relics): partial → easy
- [Sable Tool](https://modrinth.com/mod/sable-tool): partial → hard
- [Everything is Totems and Edible MOD](https://modrinth.com/mod/everything-is-totems-and-edible-mod): partial → easy
- [Simple Spikes](https://modrinth.com/mod/simple-spikes): can't port (license) → easy
- [Bland UI](https://modrinth.com/mod/bland-ui): hard → partial
- [Ren'mi](https://modrinth.com/mod/renmi): partial → hard
- [Color Pointers](https://modrinth.com/mod/colorpointers): partial → hard
- [Torrential](https://modrinth.com/mod/torrential): partial → hard
- [Beautiful Day Counter](https://modrinth.com/mod/beautiful-day-counter): partial → easy
- [Steve Chair](https://modrinth.com/mod/steve-chair): partial → easy
- [TickSound](https://modrinth.com/mod/ticksound): partial → easy
- [davdeo's Item Magnet](https://modrinth.com/mod/davdeos-item-magnet): partial → easy
- [Precise FPS](https://modrinth.com/mod/precise-fps): hard → partial
- [Automated Materials Index (AMI)](https://modrinth.com/mod/automatedmaterialsindex): partial → hard
- [Visor Holster](https://modrinth.com/mod/visor-holster): partial → easy
- [Vein n' Timber](https://modrinth.com/mod/vein-n-timber): partial → hard
- [AutoCrop](https://modrinth.com/mod/autoplantseed): partial → easy
- [Squishables](https://modrinth.com/mod/wots): hard → partial
- [Quick Widgets](https://modrinth.com/mod/quick-widgets): easy → partial
- [Enchantments EX](https://modrinth.com/mod/enchantments-ex): hard → partial
- [Jarvis](https://modrinth.com/mod/jarvispvp): partial → easy
- [Krylix: Kill Feed, PvP Stats & Leaderboard](https://modrinth.com/mod/krylix): partial → easy
- [F3 ADVANCE](https://modrinth.com/mod/f3-advance): easy → partial
- [RPG Enchanting](https://modrinth.com/mod/rpg-enchanting): partial → hard
- [Speech To Text Accessibility](https://modrinth.com/mod/stta): partial → easy
- [Ely4Everyone](https://modrinth.com/mod/ely4everyone): hard → partial
- [Chop & Mine: Tree Felling & Vein Mining](https://modrinth.com/mod/chop-mine-tree-felling-vein-mining): partial → easy
- [Vanilla Tooltips](https://modrinth.com/mod/vanilla-tooltips): partial → hard
- [Branched trees](https://modrinth.com/mod/branched-trees): partial → easy
- [HoloGui](https://modrinth.com/mod/hologui): partial → hard
- [Better Beacon Effects](https://modrinth.com/mod/better-beacon-effects): partial → hard
- [Ultimate AntiCrasher](https://modrinth.com/mod/ultimate-anticrasher): hard → partial
- [Place on Path (PoP)](https://modrinth.com/mod/placeonpath-pop): partial → easy
- [ARAI PVP](https://modrinth.com/mod/arai-pvp): partial → easy
- [More Endgame](https://modrinth.com/mod/more-endgame): partial → easy
- [Structure Explorer](https://modrinth.com/mod/structure-explorer): partial → easy
- [Boxy's Backrooms](https://modrinth.com/mod/boxys-backrooms): hard → partial
- [Beacon Range](https://modrinth.com/mod/beacon-range): partial → easy
- [SquidCraft](https://modrinth.com/mod/squidcraft): hard → partial
- [Adaptivecaps](https://modrinth.com/mod/adaptivecaps): easy → hard
- [Expanden Inventory](https://modrinth.com/mod/expandedinventory): partial → hard
- [Yori3o's Explosives](https://modrinth.com/mod/yori3os-explosives): partial → hard
- [Stratospherical Expansion NeoForge](https://modrinth.com/mod/stratospherical-expansion-neoforge): hard → partial
- [Save The Hotbar!](https://modrinth.com/mod/savethehotbar): hard → partial
- [Statestream](https://modrinth.com/mod/statestream): partial → easy
- [China Hat](https://modrinth.com/mod/chinahat): can't port (license) → hard
- [AdvanceDrop](https://modrinth.com/mod/advancedrop): hard → easy
- [Meowdemic](https://modrinth.com/mod/meowdemic): hard → partial
- [Soft Foliage](https://modrinth.com/mod/soft-foliage): partial → hard
- [Theseus Quests](https://modrinth.com/mod/theseus-quests): hard → partial
- [AetherTune](https://modrinth.com/mod/aethertune): partial → easy
- [MTGCard](https://modrinth.com/mod/mtgcard): hard → partial
- [QCommand](https://modrinth.com/mod/qcommand): partial → easy
- [JoiningWorldFix](https://modrinth.com/mod/joiningworldfix): partial → easy
- [Stardew Chest Buttons](https://modrinth.com/mod/chest-buttons): partial → easy
- [ScreenAPI](https://modrinth.com/mod/screenapi): partial → easy
- [GhostMod](https://modrinth.com/mod/ghostmod): hard → partial
- [Bossbar Tweaks](https://modrinth.com/mod/bossbartweaks): partial → easy
- [Ravengard Plus](https://modrinth.com/mod/ravengardplus): partial → hard
- [Scaley](https://modrinth.com/mod/scaley): partial → easy
- [Torch Optimizer](https://modrinth.com/mod/torch-optimizer): easy → hard
- [RogueLite Storage](https://modrinth.com/mod/roguelite-storage): hard → easy
- [Per Dimension Brightness Control](https://modrinth.com/mod/per-dimension-brightness): partial → easy
- [Attuned](https://modrinth.com/mod/attuned-mod): hard → partial
- [Pinguinmike,s Dragon Toy (Better To Play/MVS)](https://modrinth.com/mod/pinguinmike-s-dragon-toy-better-to-playmvs): hard → easy
- [Create: Restone (link) Funktions and Colored Pixels](https://modrinth.com/mod/create-restone-funktions): partial → hard
- [Cape Switcher](https://modrinth.com/mod/cape-switcher): partial → easy
- [Firesight](https://modrinth.com/mod/firesight): partial → hard
- [GreeterBro](https://modrinth.com/mod/greeterbro): partial → easy
- [Cortex](https://modrinth.com/mod/cortex): hard → partial
- [Redstone Table](https://modrinth.com/mod/redstone-table): hard → easy
- [ClickGuard](https://modrinth.com/mod/clickguard): hard → partial
- [Silent Gear: Shuriken Addon](https://modrinth.com/mod/silentgearaddon_shuriken): partial → easy
- [Dripped Out](https://modrinth.com/mod/dripped-out): hard → easy
- [Permanent Baby Villagers - Golden Dandelion](https://modrinth.com/mod/permanent-baby-villagers-golden-dandelion): partial → easy
- [Never Enough Currency 3](https://modrinth.com/mod/nec3): partial → easy
- [AccountLarp](https://modrinth.com/mod/accountlarp): partial → hard
- [Kral’s Spooky Decors](https://modrinth.com/mod/kral-s-spooky-decors): hard → partial
- [Accelerate](https://modrinth.com/mod/accelerate-flight): partial → easy
- [ToukenCraft](https://modrinth.com/mod/toukencraft): partial → easy
- [Directional Melons](https://modrinth.com/mod/directional_melons): hard → partial
- [Airbender Glider](https://modrinth.com/mod/airbender-glider): hard → partial
- [Flashback Settings](https://modrinth.com/mod/flashback-settings): hard → partial
- [Moar Concrete [Unofficial]](https://modrinth.com/mod/moar-concrete-unofficial): partial → easy
- [BuroSound](https://modrinth.com/mod/burosound): partial → easy
- [Schmanguage Fabric Mod](https://modrinth.com/mod/schmanguage-mod): hard → partial
- [Advanced Valuables](https://modrinth.com/mod/advanced-valuables): partial → hard
- [Cinewolf Autodirector](https://modrinth.com/mod/cinewolf-autodirector): partial → hard
- [Infinity Nexus Miner](https://modrinth.com/mod/infinity-nexus-miner): hard → partial
- [WaxyVision](https://modrinth.com/mod/waxyvision): hard → partial
- [Dutch Foods 'n Stuff](https://modrinth.com/mod/dutch-foods-n-stuff): partial → easy
- [petsful](https://modrinth.com/mod/petsful): partial → easy
- [ShockCraft](https://modrinth.com/mod/shockcraft): partial → easy
- [NBT Tools](https://modrinth.com/mod/nbt-tools): partial → easy
- [Ascendant Armory](https://modrinth.com/mod/ascendant-armory): partial → can't port (license)
- [Minecart+](https://modrinth.com/mod/minecart-plus): hard → partial
- [Chat Translation](https://modrinth.com/mod/chat-translation): partial → easy
- [GulliverLite](https://modrinth.com/mod/gulliverlite): partial → hard
- [(AI Mod) FBX Player Models](https://modrinth.com/mod/fbx-player-models): hard → easy
- [Conveyors & Automation](https://modrinth.com/mod/conveyors-automation): partial → hard
- [Flowers Galore!](https://modrinth.com/mod/flowers-galore): partial → easy
- [Infinity Nexus Core](https://modrinth.com/mod/infinity-nexus-core): partial → hard
- [flying-with-sword](https://modrinth.com/mod/flying-with-sword): hard → easy
- [Location Tooltip](https://modrinth.com/mod/location-tooltip): hard → easy
- [pvp-utility-mod](https://modrinth.com/mod/pvp-utility-mod): partial → hard
- [CommanDeck](https://modrinth.com/mod/commandeck): partial → hard
- [Archery Gimmicks](https://modrinth.com/mod/archery-gimmicks): partial → hard
- [Time In A Bottle Charger](https://modrinth.com/mod/time-in-a-bottle-charger): partial → hard
- [Architects Measuring Tape](https://modrinth.com/mod/architectsmeasuringtape): partial → easy
- [InfiniteStack](https://modrinth.com/mod/infinitestack): easy → hard
- [Wiwi's Mega Trees](https://modrinth.com/mod/wiwis-mega-trees): hard → partial
- [[AdvancedChatHUD] Simply Updated](https://modrinth.com/mod/advancedchathud-simply-updated): hard → partial
- [Colored Torches](https://modrinth.com/mod/colored-torches): partial → easy
- [Vanilla Expansion](https://modrinth.com/mod/vanilla-expansion1): partial → hard
- [Tr TierTagger](https://modrinth.com/mod/trtiertagger): partial → easy
- [Stone Craft](https://modrinth.com/mod/stone-craft): hard → partial
- [Wands of Combat](https://modrinth.com/mod/wandsofcombat): partial → hard
- [AFKHold](https://modrinth.com/mod/afkhold): hard → easy
- [Gokis](https://modrinth.com/mod/gokis): partial → easy
- [LinuxSSH](https://modrinth.com/mod/linuxssh): hard → easy
- [FancyName](https://modrinth.com/mod/fancyname): partial → easy
- [Customizable Death Ban](https://modrinth.com/mod/customizable-death-ban): partial → easy
- [Arrow, Trident & Pearl Trails](https://modrinth.com/mod/arrow-trident-pearl-trails): partial → easy
- [Advanced Door Bells](https://modrinth.com/mod/advanced-door-bells): partial → easy
- [RDPMouse](https://modrinth.com/mod/rdpmouse): hard → easy
- [Self Health Indicators](https://modrinth.com/mod/self-health-indicators): partial → easy
- [CraftcloudClient](https://modrinth.com/mod/craftcloudclient): easy → hard
- [Nomen Dubium](https://modrinth.com/mod/nomen-dubium): hard → partial
- [Indexed Enchanting](https://modrinth.com/mod/indexed-enchanting): hard → partial
- [Emerald Relics & Gear](https://modrinth.com/mod/emerald-relics-gear): hard → easy
- [npc2](https://modrinth.com/mod/npc2): partial → hard
- [Salt's Lost Items](https://modrinth.com/mod/better-lost-items): hard → partial
- [Juvenile Preserve](https://modrinth.com/mod/juvenile-preserve): partial → hard
- [Hotdognald's](https://modrinth.com/mod/hotdognalds): partial → hard
- [Iron Grate](https://modrinth.com/mod/iron-grate): partial → easy
- [RimSkin](https://modrinth.com/mod/rimskin): partial → easy
- [Jukebox GUI](https://modrinth.com/mod/jukebox-gui): partial → hard
- [Spawn Overlay](https://modrinth.com/mod/spawn-overlay): partial → easy
- [Subtitle-Highlight-Unofficial-reset](https://modrinth.com/mod/subtitle-highlight-unofficial-reset): partial → easy
- [Disable Animations](https://modrinth.com/mod/disable-animations): hard → easy
- [PlayerSizeMod](https://modrinth.com/mod/playersizemod): partial → easy
- [Text Placeholder API (Neoforge edition)](https://modrinth.com/mod/tpan): partial → hard
- [PathWeaver](https://modrinth.com/mod/pathweaver): hard → partial
- [QuickAlias](https://modrinth.com/mod/quickalias): partial → easy
- [Easy Sort](https://modrinth.com/mod/easy-sort): partial → hard
- [intruder alerts](https://modrinth.com/mod/intruder-alerts): hard → easy
- [Jammy Furniture](https://modrinth.com/mod/jammy-furniture): hard → easy
- [ravistarr's better commands](https://modrinth.com/mod/better-enchant-command): hard → partial
- [Return By Death Fabric](https://modrinth.com/mod/return-by-death-fabric): partial → easy
- [WMATA - Washington DC Metro Signs](https://modrinth.com/mod/wmata-washington-dc-metro-signs): hard → easy
- [Aqualung](https://modrinth.com/mod/aqualung): partial → easy
- [Stonevault, Dungeons & Towers](https://modrinth.com/mod/stonevault-dungeons-towers): hard → partial
- [Etaerio Eaterie](https://modrinth.com/mod/etaerio-eaterie): partial → hard
- [Advanced HUD](https://modrinth.com/mod/advancedhud): partial → easy
- [Carpet EDTP Addition](https://modrinth.com/mod/carpet-edtp-addition): hard → partial
- [Draw In Books](https://modrinth.com/mod/draw-in-books): hard → partial
- [Lucky Coins for Villager Coin](https://modrinth.com/mod/villagercoin-luckycoins): hard → partial
- [Dimensional ItemGate](https://modrinth.com/mod/dimensional-itemgate): partial → easy
- [Ezztrade](https://modrinth.com/mod/ezztrade): partial → easy
- [Muddy World](https://modrinth.com/mod/muddy-world): partial → hard
- [Shh. (The Sleep Demon)](https://modrinth.com/mod/shh.): partial → easy
- [Uncharted Upgrades](https://modrinth.com/mod/uncharted-upgrades): hard → partial
- [Hotbar Helper](https://modrinth.com/mod/hotbar-helper): partial → easy
- [LeatherHexes](https://modrinth.com/mod/hextooltips): partial → easy
- [Extra Chests](https://modrinth.com/mod/extra-chests): hard → partial
- [SuSuFeatures](https://modrinth.com/mod/susufeatures): hard → partial
- [Teryo Throwable Tools](https://modrinth.com/mod/teryo-throwable-tools): hard → easy
- [RotProxy](https://modrinth.com/mod/rotproxy): hard → partial
- [OmniMiner with Bedrock Edition](https://modrinth.com/mod/omniminer-with-bedrock-edition): hard → easy
- [Sniffer period](https://modrinth.com/mod/sniffer-period): hard → partial
- [Stronghold Finder (One Eye Updated)](https://modrinth.com/mod/stronghold-finder-one-eye): partial → easy
- [HoloInventory Reloaded](https://modrinth.com/mod/holoinventory-reloaded): partial → easy
- [Mod Deck](https://modrinth.com/mod/mod-deck): partial → easy
- [Durability Alert](https://modrinth.com/mod/durability-alert-azz_9): hard → partial
- [Brewing recipes menu & brewing guide](https://modrinth.com/mod/brew-recipes-menu): partial → easy
- [ToolTip Pro](https://modrinth.com/mod/tooltip-pro): partial → easy
- [Golden's Better Enchanting](https://modrinth.com/mod/goldens-better-enchanting): partial → easy
- [Resource Replicator](https://modrinth.com/mod/resource-replicator): partial → hard
- [DougDoug MugMug ModMod](https://modrinth.com/mod/dougdoug-mugmug-modmod): partial → easy
- [Apiary](https://modrinth.com/mod/apiary): partial → easy
- [Woodcutter](https://modrinth.com/mod/balancedwoodcutter): hard → partial
- [Wikiful](https://modrinth.com/mod/wikiful): hard → partial
- [Better Friends List](https://modrinth.com/mod/better-friends-list): hard → partial
- [Simplify Tool Config Lib](https://modrinth.com/mod/simplify-tools-configuration-library): hard → partial
- [Water Pump](https://modrinth.com/mod/water-pump): hard → easy
- [Block Gradients](https://modrinth.com/mod/block-gradients): partial → easy
- [Better craftable enchanted golden apple](https://modrinth.com/mod/better-craftable-enchanted-golden-apple): partial → easy
- [Echoing Sculk Sensors](https://modrinth.com/mod/echoing-sculk-sensors): hard → partial
- [Terravacuum](https://modrinth.com/mod/terravacuum): partial → easy
- [24 Hours MOD](https://modrinth.com/mod/24-hours-mod): partial → easy
- [Luna's Stackable Flowers](https://modrinth.com/mod/lunas-stackable-flowers): partial → easy
- [Fake Weather](https://modrinth.com/mod/fake-weather): partial → easy
- [Last Stand C:U](https://modrinth.com/mod/last-stand-cu): partial → easy
- [Archery Revamped](https://modrinth.com/mod/archery-revamped): partial → easy
- [OmniBuild Wand](https://modrinth.com/mod/omni-build-wand): partial → easy
- [Peace Lily](https://modrinth.com/mod/peace-lily): partial → easy
- [Digital Clocks](https://modrinth.com/mod/digitalclocks): hard → partial
- [LootLedger](https://modrinth.com/mod/lootledger): partial → easy
- [Applied History](https://modrinth.com/mod/applied-history): hard → easy
- [FURC (Fabric/Forge Universal Remote Control)](https://modrinth.com/mod/furc): hard → easy
- [Radio Mod](https://modrinth.com/mod/radio-mod-fabric): hard → easy
- [Out Of Effects](https://modrinth.com/mod/out-of-effects): hard → easy
- [Rain Bucket](https://modrinth.com/mod/better-rain-bucket): partial → easy
- [Registrar](https://modrinth.com/mod/registrar): hard → partial
- [Flow Sort](https://modrinth.com/mod/flow-sort): easy → hard
- [Move & Chat](https://modrinth.com/mod/move-and-chat): hard → partial
- [DeathPointer](https://modrinth.com/mod/deathpointer): partial → easy
- [HTSL Reborn](https://modrinth.com/mod/htslreborn): hard → easy
- [Off The Shelf](https://modrinth.com/mod/off-the-shelf): hard → easy
- [Hitbox Toggle](https://modrinth.com/mod/hitboxtoggle): partial → easy
- [Collectable Coins for Villager Coin](https://modrinth.com/mod/villagercoin-collectablecoins): hard → easy
- [Smile's XP Storage](https://modrinth.com/mod/smiles-xp-storage): partial → easy
- [Deepslate Cobble Gen](https://modrinth.com/mod/deepslate-cobble-gen): hard → partial
- [Tier It](https://modrinth.com/mod/tier-it): hard → partial
- [Drop's Flashlight](https://modrinth.com/mod/drops-flashlight): partial → easy
- [U-API](https://modrinth.com/mod/u-api): partial → easy
- [Mineqtt](https://modrinth.com/mod/mineqtt): hard → partial
- [My Gem Mod](https://modrinth.com/mod/my-gem-mod): partial → easy
- [BetterMob](https://modrinth.com/mod/bettermob): partial → easy
- [Rusted](https://modrinth.com/mod/rusted): partial → easy
- [mc-runtime-test](https://modrinth.com/mod/mc-runtime-test): hard → partial
- [Tool Bundles](https://modrinth.com/mod/tool-bundles): partial → easy
- [maze mod](https://modrinth.com/mod/maze-mod): partial → easy
- [More Buckets - Vanilla Bucket Progression](https://modrinth.com/mod/more-buckets-vanilla-bucket-progression): partial → easy
- [Crafting Table Plus](https://modrinth.com/mod/crafting-table-plus): partial → easy
- [Exp Ores (Unofficial Port)](https://modrinth.com/mod/exp-ores-unofficial-port): partial → easy
- [McDonalds Mod](https://modrinth.com/mod/mcdonalds-mod): partial → easy
- [Spamton](https://modrinth.com/mod/spamton): hard → partial
- [MediaToast](https://modrinth.com/mod/mediatoast): hard → partial
- [Tupenter](https://modrinth.com/mod/tupenter): partial → hard
- [Compresso](https://modrinth.com/mod/compresso): partial → easy
- [Metal Wolf Solid: Wolf Armor & Stand](https://modrinth.com/mod/metal-wolf-solid-wolf-armor): partial → easy
- [VRAM Killer](https://modrinth.com/mod/vram_killer): can't port (license) → error
- [Smooth FOV](https://modrinth.com/mod/smooth-fov): partial → easy
- [LlamaBlocks](https://modrinth.com/mod/llamablocks): hard → partial
- [Holiday Cosmetics](https://modrinth.com/mod/holiday-cosmetics): partial → easy
- [Helitra](https://modrinth.com/mod/helitra): partial → easy
- [SubSens](https://modrinth.com/mod/subsens): hard → partial
- [Enamel](https://modrinth.com/mod/enamel): partial → easy
- [Easy Storage](https://modrinth.com/mod/easy-storage): easy → hard
- [Absolute Furnace](https://modrinth.com/mod/furnace): hard → partial
- [LibZ Reafabricated](https://modrinth.com/mod/libz-reafabricated): partial → easy
- [Nek's Command Maker (Client Edition)](https://modrinth.com/mod/command-maker-client): partial → easy
- [Gnome](https://modrinth.com/mod/gnome): partial → hard
- [Custom Hand Model](https://modrinth.com/mod/custom-hand-model): partial → easy
- [Iskandert's Library](https://modrinth.com/mod/iska-lib): partial → hard
- [Less Hunger](https://modrinth.com/mod/less-hunger): partial → easy
- [Natural Boulders](https://modrinth.com/mod/natural-boulders): partial → easy
- [Client Movement](https://modrinth.com/mod/client-movement): hard → partial
- [Balanced Anvils](https://modrinth.com/mod/balanced-anvils): hard → partial
- [Creative Crafting Grid](https://modrinth.com/mod/creative-crafting-grid): partial → easy
- [SpearAnimationJab Fix](https://modrinth.com/mod/spearanimationjab-fix): hard → partial
- [GUI Scaling](https://modrinth.com/mod/gui-scaling): partial → easy
- [Retro Tweaks](https://modrinth.com/mod/retro-tweaks): partial → hard
- [Wacky Weaponry](https://modrinth.com/mod/wacky-weaponry): hard → easy
- [The Useful Tools Mod](https://modrinth.com/mod/theusefultoolsmod): hard → partial
- [ShapeGen](https://modrinth.com/mod/shapegen): hard → partial
- [Omniscience Awakened](https://modrinth.com/mod/omniscience-awakened): partial → hard
- [CrosshairUtils](https://modrinth.com/mod/crosshairutils): partial → easy
- [Effigies](https://modrinth.com/mod/effigies): partial → easy
- [The Leveling](https://modrinth.com/mod/the-leveling): hard → easy
- [OMWH (On My Way Home)](https://modrinth.com/mod/omwh): partial → hard
- [Compassion HUD](https://modrinth.com/mod/compassion-hud): partial → easy
- [Parkour Practice](https://modrinth.com/mod/parkourpractice): partial → hard
- [DreamersDeluxe [BedWars+]](https://modrinth.com/mod/dreamersdeluxe): partial → easy
- [Achievements](https://modrinth.com/mod/achievement): partial → easy
- [Extended Weather Radius](https://modrinth.com/mod/extended-weather-radius): hard → easy
- [Chat Tabs](https://modrinth.com/mod/mc-chat-tabs): partial → hard
- [Eat everything](https://modrinth.com/mod/johnseagull-eat-everything): hard → partial
- [SOUL ASCENSION](https://modrinth.com/mod/soul-ascension): partial → easy
- [Hazardous](https://modrinth.com/mod/hazardous): partial → easy
- [VartaPack](https://modrinth.com/mod/vartapack): hard → easy
- [pv-LazoBoombox](https://modrinth.com/mod/lazoboombox): partial → easy
- [Spread em](https://modrinth.com/mod/spread-em): partial → easy
- [Enchantment Library Standalone](https://modrinth.com/mod/enchantment-library-standalone): partial → easy
- [[AdvancedChatFilters] Simply Updated](https://modrinth.com/mod/advancedchatfilters-simply-updated): hard → partial
- [EasyMute](https://modrinth.com/mod/easymute): hard → easy
- [My Action Bar: Enhanced](https://modrinth.com/mod/my-action-bar-enchanced): partial → easy
- [AnvilCraftDogePlus](https://modrinth.com/mod/anvilcraft_doge_plus): partial → hard
- [Better Command Completions](https://modrinth.com/mod/better-command-completions): hard → partial
- [AnvilCraft: PigeonPlus](https://modrinth.com/mod/anvilcraft-pigeonplus): partial → hard
- [Bin Slot](https://modrinth.com/mod/bin-slot): partial → easy
- [HoverBoard](https://modrinth.com/mod/hover-board): partial → easy
- [Potion of Caring](https://modrinth.com/mod/potion-of-caring): partial → hard
- [Baobab Tree](https://modrinth.com/mod/baobab-tree): partial → hard
- [hudified](https://modrinth.com/mod/hudified): partial → hard
- [Create: Pop](https://modrinth.com/mod/create-pop): hard → partial
- [Thai Alphabet Blocks](https://modrinth.com/mod/thai-alphabet-blocks): partial → easy
- [quickly](https://modrinth.com/mod/quickly): partial → hard
- [Multi Chat](https://modrinth.com/mod/multi-chat): hard → partial
- [Ent's Armor Trim Expanded](https://modrinth.com/mod/ents-armor-trim-expanded): hard → partial
- [Better Look Enchant](https://modrinth.com/mod/better-look-enchant): partial → easy
- [Exploration Reloaded](https://modrinth.com/mod/exploration-reloaded): partial → hard
- [Show Netherite](https://modrinth.com/mod/show-netherite): partial → easy
- [Pancake Mod](https://modrinth.com/mod/pancakemod): easy → hard
- [SulfurSphere](https://modrinth.com/mod/sulfursphere): hard → partial
- [Craftable Capes ReForge](https://modrinth.com/mod/craftable-capes-reforge): partial → easy
- [FPC - FixPlaceContainer](https://modrinth.com/mod/fpc-fixplacecontainer): easy → hard
- [Pets: Earth](https://modrinth.com/mod/pets-earth): hard → partial
- [Netherite Anvil & More Enchantments!](https://modrinth.com/mod/netherite-anvil): hard → partial
- [SulfiDish Radio](https://modrinth.com/mod/sulfidishradio): partial → easy
- [Fix Shift Twice](https://modrinth.com/mod/fix-shift-twice): hard → partial
- [Village Lens](https://modrinth.com/mod/village-lens): partial → hard
- [Fancy some client tweaks?](https://modrinth.com/mod/fancy-some-client-tweaks): partial → hard
- [HiddenVision](https://modrinth.com/mod/hiddenvision): hard → easy
- [blocktuner-pitchsmith](https://modrinth.com/mod/blocktuner-pitchsmith): partial → easy
- [Colossal Chests 2](https://modrinth.com/mod/colossal-chests-2): hard → partial
- [Kairo's Fire Customizer](https://modrinth.com/mod/kairos-fire-customizer): partial → easy
- [Chronoclones](https://modrinth.com/mod/chronoclones): partial → hard
- [Potion Beacons](https://modrinth.com/mod/potion-beacons): partial → easy
- [BetterTimer](https://modrinth.com/mod/bettertimer): hard → partial
- [ReviveGraves](https://modrinth.com/mod/revivegraves): hard → partial
- [Not Enough Tooltips (NET)](https://modrinth.com/mod/notenoughtooltips): partial → easy
- [Clean HUD](https://modrinth.com/mod/clean-hud-mod): partial → easy
- [Vanilla+ Bows](https://modrinth.com/mod/vanillaplus-bows): hard → partial
- [Anti Grian Switch Reborn](https://modrinth.com/mod/anti-grian-switch-reborn): partial → easy
- [Simple Woodcutter](https://modrinth.com/mod/zebatek-simple-woodcutter): partial → easy
- [Ribes Adventures](https://modrinth.com/mod/ribes-adventures): hard → partial
- [Sprawl Crafting](https://modrinth.com/mod/sprawlcrafting): hard → partial
- [MiClient](https://modrinth.com/mod/miclient): partial → hard
- [Colored Nicknames](https://modrinth.com/mod/colored-nicknames): partial → easy
- [Massive smoke columns](https://modrinth.com/mod/massive-smoke-columns): partial → easy
- [revomed recipes addition](https://modrinth.com/mod/revomed-recipes-addition): partial → easy
- [SurvivalCreativity](https://modrinth.com/mod/survivalcreativity): partial → hard
- [Enchant Calculator](https://modrinth.com/mod/enchant-calculator): partial → easy
- [Buggy Tnt And More](https://modrinth.com/mod/buggy-tnt): hard → easy
- [Barless](https://modrinth.com/mod/barless): hard → partial
- [NeoVillagers-Designer](https://modrinth.com/mod/neovillagers-designer): partial → easy
- [Bell of Companions](https://modrinth.com/mod/bell-of-companions): hard → easy
- [Fine Sound Control](https://modrinth.com/mod/fine-sound-control): partial → easy
- [Herzium](https://modrinth.com/mod/herzium): partial → hard
- [ModKrowd](https://modrinth.com/mod/modkrowd): partial → hard
- [Tiny](https://modrinth.com/mod/tiny): partial → easy
- [Do Not Render the Helmet / No Hat](https://modrinth.com/mod/do-not-render-the-helmet): partial → easy
- [EchoSight](https://modrinth.com/mod/echosight): partial → easy
- [Crystallized](https://modrinth.com/mod/tryinc-crystallized): partial → easy
- [Talents](https://modrinth.com/mod/talents): hard → easy
- [Diamond Food](https://modrinth.com/mod/diamond-food): partial → hard
- [Eelytra Slot](https://modrinth.com/mod/eelytra-slot): partial → hard
- [Simple Ores](https://modrinth.com/mod/simple-ores-official): partial → hard
- [Waystones Player-to-player TP](https://modrinth.com/mod/waystonesplayerptpt): partial → easy
- [Tinted Grove](https://modrinth.com/mod/tinted-grove): partial → hard
- [zombie+](https://modrinth.com/mod/laps-zombie-variants): partial → hard
- [One Click Anvil](https://modrinth.com/mod/oneclickanvil): partial → easy
- [Predicted lag overlay](https://modrinth.com/mod/predicted-lag-overlay): partial → hard
- [InvisibleX](https://modrinth.com/mod/invisiblex): partial → hard
- [WMVE for Hypixel Skyblock](https://modrinth.com/mod/wmve-weaponmastervisualeffect): partial → easy
- [ZEN's Better Health Bar](https://modrinth.com/mod/zens-better-health-bar): hard → can't port (license)
- [Magic Particles Lib](https://modrinth.com/mod/magic-particles-lib): partial → hard
- [CleanedCraft](https://modrinth.com/mod/cleanedcraft): hard → partial
- [Quick Stack Nearby](https://modrinth.com/mod/quick-stack-nearby): partial → easy
- [KubeUI](https://modrinth.com/mod/kubeui): partial → hard
- [Russian Localization Extended](https://modrinth.com/mod/russian-localization-extended): hard → partial
- [XP Tonic](https://modrinth.com/mod/xp-tonic): partial → hard
- [OnlyCoords](https://modrinth.com/mod/onlycoords): partial → easy
- [MaLiLib IME](https://modrinth.com/mod/malilib-ime): hard → partial
- [bomboaddons](https://modrinth.com/mod/bomboaddons): partial → hard
- [OneUseMod](https://modrinth.com/mod/oneusemod): easy → hard
- [Chat Filters](https://modrinth.com/mod/chatfilters): partial → easy
- [AvoUtils](https://modrinth.com/mod/avoutils): partial → hard
- [Fletcher](https://modrinth.com/mod/the-fletcher): partial → easy
- [explosive touch](https://modrinth.com/mod/explosive-touch): hard → easy
- [Dye Mob Dye](https://modrinth.com/mod/dye-mob-dye): hard → partial
- [Steel Progression](https://modrinth.com/mod/steel-progression): hard → partial
- [Peekaboo!](https://modrinth.com/mod/peekaboo-disguises): hard → partial
- [Just Enough Swords [JES]](https://modrinth.com/mod/jes): hard → partial
- [Groomba](https://modrinth.com/mod/groomba): partial → easy
- [Helpful Clerics](https://modrinth.com/mod/helpful-clerics): partial → easy
- [Pakko](https://modrinth.com/mod/pakko): hard → partial
- [The Blood Forest](https://modrinth.com/mod/the-blood-forest): hard → partial
- [Vulp's Head Fox](https://modrinth.com/mod/vulps-head-fox): partial → easy
- [Assorted Structures](https://modrinth.com/mod/assorted-structures): hard → partial
- [Chunky Friends](https://modrinth.com/mod/chunky-friends): hard → partial
- [Freecam World Freeze (Extension)](https://modrinth.com/mod/freecam-wf): hard → partial
- [Why Stack Of 16?](https://modrinth.com/mod/why-stack-16): hard → easy
- [Apple Jam](https://modrinth.com/mod/apple-jam): partial → easy
- [Chat Logger!](https://modrinth.com/mod/chat-logger): partial → easy
- [Null's Armory](https://modrinth.com/mod/nulls-armory): partial → easy
- [Garage Door](https://modrinth.com/mod/garagedoor): hard → easy
- [ChalkPlus](https://modrinth.com/mod/chalkplus): hard → easy
- [Bowcasting](https://modrinth.com/mod/bowcasting): partial → easy
- [Starlib](https://modrinth.com/mod/starlib): partial → hard
- [Vault Reveal](https://modrinth.com/mod/vault-reveal): partial → easy
- [Under The Cherry Trees](https://modrinth.com/mod/under-the-cherry-trees): hard → easy
- [Autumn Drop Backport](https://modrinth.com/mod/autumn-drop-backport): hard → partial
- [Momentum (parkour)](https://modrinth.com/mod/momentum-parkour): partial → easy
- [Roleplay Slot](https://modrinth.com/mod/roleplay-slot): partial → easy
- [Iris Shaders FPS Limiter](https://modrinth.com/mod/iris-shaders-fps-limiter): partial → easy
- [Fuzzy Command History](https://modrinth.com/mod/fuzzy-command-history): partial → easy
- [NeoVillagers-Hunter](https://modrinth.com/mod/neovillagers-hunter): partial → easy
- [some-interesting_skill_Proficiency](https://modrinth.com/mod/some-interesting): hard → can't port (license)
- [Bingo Reloaded Companion](https://modrinth.com/mod/bingo-reloaded-companion): hard → partial
- [MCLabs Addons](https://modrinth.com/mod/mclabs-addons): partial → hard
- [WorldExplorer](https://modrinth.com/mod/worldexplorermod): partial → hard
- [Blueprint strings](https://modrinth.com/mod/blueprint-strings): partial → easy
- [Smart Inventory Manager](https://modrinth.com/mod/smim): partial → easy
- [MwonMod](https://modrinth.com/mod/mwonmod): partial → hard
- [NMBCT Football](https://modrinth.com/mod/nmbct-football): hard → partial
- [Arrow Indicator](https://modrinth.com/mod/arrow-indicator): partial → hard
- [Kairo's Totem Customizer](https://modrinth.com/mod/kairos-totem-customizer): partial → hard
- [EverythingCore](https://modrinth.com/mod/everything-core): hard → partial
- [BeyondNetherite](https://modrinth.com/mod/beyondnetherite): hard → partial
- [Bountiful Botany](https://modrinth.com/mod/bountiful-botany): partial → hard
- [Frencore's Totem of Respite](https://modrinth.com/mod/frencores-totem-of-respite): partial → easy
- [R3CT Collection](https://modrinth.com/mod/r3ct-collection): hard → easy
- [Infinite Enchants](https://modrinth.com/mod/infiniteenchants): hard → partial
- [System Music Notification Toast](https://modrinth.com/mod/smn-toast): hard → easy
- [Code Defined GUI](https://modrinth.com/mod/code-defined-gui): partial → easy
- [Easy Farms](https://modrinth.com/mod/easy-farms): hard → partial
- [More Sponge](https://modrinth.com/mod/more-sponge): hard → partial
- [Malt's Wood Paneling](https://modrinth.com/mod/wood-paneling): hard → partial
- [IronTanks Community Edition](https://modrinth.com/mod/irontanks-community-edition): partial → hard
- [PWrideperspective](https://modrinth.com/mod/pwrideperspective): partial → hard
- [ElectricPoultryyLib](https://modrinth.com/mod/electricpoultryylib): partial → easy
- [NeoVillagers](https://modrinth.com/mod/neovillagers): partial → easy
- [ChatAddons](https://modrinth.com/mod/chatlookup): partial → hard
- [Rick Portal Gun](https://modrinth.com/mod/rick-portal-gun): hard → partial
- [Infinity Nexus Greenhouse](https://modrinth.com/mod/infinity-nexus-greenhouse): hard → partial
- [Load sk launcher skins](https://modrinth.com/mod/load-sk-launcher-skins): partial → easy
- [UniversalWood — Wood Variants](https://modrinth.com/mod/universalwood): hard → partial
- [JimmyTools](https://modrinth.com/mod/jimmytools): hard → partial
- [Tellurium](https://modrinth.com/mod/tellurium): partial → easy
- [Stepping On Endshells](https://modrinth.com/mod/stepping-on-endshells): partial → easy
- [Model Viewer](https://modrinth.com/mod/modelviewer): hard → partial
- [Easy Config Switcher](https://modrinth.com/mod/easy-config-switcher): hard → partial
- [Rougher Environment](https://modrinth.com/mod/rougher-environment): hard → partial
- [QueT](https://modrinth.com/mod/quet): hard → partial
- [EnderpearlCrossbow](https://modrinth.com/mod/enderpearlcrossbow): partial → easy
- [Villager Autotrade](https://modrinth.com/mod/villager-autotrade): partial → easy
- [PuppyClicker](https://modrinth.com/mod/puppyclicker): hard → easy
- [Hypixel FancyRank](https://modrinth.com/mod/hypixel-fancyrank): partial → hard
- [Petal](https://modrinth.com/mod/fabric_petal): hard → partial
- [OxAI](https://modrinth.com/mod/oxai): partial → easy
- [All-powerful_Translator_Mod](https://modrinth.com/mod/all-powerful_translator_mod): partial → hard
- [One Password Auth](https://modrinth.com/mod/one-password-auth): hard → partial
- [Jumping Boats](https://modrinth.com/mod/jumping-boats): hard → partial
- [Persona Damage Indicator](https://modrinth.com/mod/persona-damage-indicator): can't port (license) → easy
- [More And More End Rods](https://modrinth.com/mod/more-and-more-end-rods): hard → partial
- [Hudifine](https://modrinth.com/mod/hudifine): partial → hard
- [Redstone Wire](https://modrinth.com/mod/redstone-wire): partial → hard
- [Mirage](https://modrinth.com/mod/mirage_deserts): hard → partial
- [MC Chat TTS Korean](https://modrinth.com/mod/mc-chat-tts-kr): partial → easy
- [ore yield](https://modrinth.com/mod/ore-yield): hard → easy
- [Cobalt Age](https://modrinth.com/mod/cobaltage): hard → partial
- [Left Hanging](https://modrinth.com/mod/left-hanging): hard → easy
- [BlxckoutFX](https://modrinth.com/mod/blxckoutfx): partial → hard
- [Waddle PvP Mod](https://modrinth.com/mod/waddle-pvp-mod): partial → hard
- [Echoes of Adventure: Radial Menu](https://modrinth.com/mod/echoesofadventure-radialmenu): partial → easy
- [Recipe Book Plus](https://modrinth.com/mod/recipebook-plus): hard → partial
- [HarderCover](https://modrinth.com/mod/hardercover): hard → partial
- [Blocking Overhaul](https://modrinth.com/mod/blocking-overhaul): partial → easy
- [Bad Ores](https://modrinth.com/mod/bad-ores): partial → hard
- [Lenient Stack Size](https://modrinth.com/mod/lenient-stack-size): partial → easy
- [Wellbeing Reminders](https://modrinth.com/mod/wellbeing-reminders): hard → partial
- [Resourceful](https://modrinth.com/mod/resource-ful): hard → partial
- [Copy Chat](https://modrinth.com/mod/copy-chat): partial → easy
- [Minecart HUD](https://modrinth.com/mod/minecart-hud): hard → easy
- [MoveWand](https://modrinth.com/mod/movewand): partial → easy
- [Jumping Boat](https://modrinth.com/mod/jumping-boat): hard → partial
- [Enhanced VQ](https://modrinth.com/mod/enhanced-vq): partial → easy
- [Land's Utilities](https://modrinth.com/mod/lands-utilities): partial → hard
- [Ask Merl](https://modrinth.com/mod/ask-meri): hard → easy
- [KD Overlay](https://modrinth.com/mod/kd-overlay): easy → hard
- [Bedrock Flight](https://modrinth.com/mod/bedrock-flight): hard → easy
- [Pane](https://modrinth.com/mod/pane): hard → easy
- [Rocket Squids](https://modrinth.com/mod/rocket-squids): hard → easy
- [Spyglass Enhancements](https://modrinth.com/mod/spyenh): partial → hard
- [Invisibility+](https://modrinth.com/mod/invisibility-plus): partial → hard
- [WorldBinder](https://modrinth.com/mod/worldbinder): partial → hard
- [Villager Trade Finder](https://modrinth.com/mod/villiger-tarde-finder): partial → easy
- [Hotbar Pockets](https://modrinth.com/mod/hotbar-pockets): partial → easy
- [Vanta Client](https://modrinth.com/mod/vanta-client-itzdropper): partial → hard
- [BBL Shops](https://modrinth.com/mod/bbl-shops): partial → easy
- [Quad Hotbar](https://modrinth.com/mod/quad-hotbar): partial → easy
- [Patternium](https://modrinth.com/mod/patternium): partial → easy
- [Golem Patrol](https://modrinth.com/mod/golem-patrol): hard → partial
- [Sakura Lava Vision](https://modrinth.com/mod/sakura-lava-vision): partial → easy
- [Ripple Leaf Decay](https://modrinth.com/mod/ripple-leaf-decay): partial → easy
- [Serene Seasons Color Addon](https://modrinth.com/mod/serene-seasons-color-addon): partial → easy
- [Omni Chest](https://modrinth.com/mod/omni-chest): hard → partial
- [Legions Utils](https://modrinth.com/mod/legions-utils): partial → hard
- [Entity Selector Tools](https://modrinth.com/mod/entityselectortools): partial → hard
- [NamServerSwitcher](https://modrinth.com/mod/namserverswitcher): partial → easy
- [Totem Villagers](https://modrinth.com/mod/totem-villagers-workforce): partial → hard
- [Emergence](https://modrinth.com/mod/emergence): hard → easy
- [LazyCraft](https://modrinth.com/mod/lazycraft): hard → partial
- [Mushrooms and Caverns](https://modrinth.com/mod/mushncav): hard → partial
- [Healify](https://modrinth.com/mod/healify): hard → easy
- [Prismatic Gems](https://modrinth.com/mod/prismatic-gems): partial → easy
- [Apollo's Enchantment Rebalance](https://modrinth.com/mod/apollos-enchantment-rebalance): hard → partial
- [Optical (Camera Tweaks)](https://modrinth.com/mod/optical): partial → hard
- [Datapack Sync](https://modrinth.com/mod/worldaccess): partial → easy
- [EverySlab](https://modrinth.com/mod/everyslab): partial → easy
- [Moss Addon](https://modrinth.com/mod/moss-addon): partial → easy
- [Darker Sky](https://modrinth.com/mod/darker-sky): easy → partial
- [Tab+](https://modrinth.com/mod/tabplus): partial → hard
- [Crop Harvest MC](https://modrinth.com/mod/crop-harvest-mc): partial → easy
- [Eddy's Heart Containers](https://modrinth.com/mod/ehc): hard → partial
- [Spawn Ward](https://modrinth.com/mod/spawn-ward): hard → partial
- [SonicPulse](https://modrinth.com/mod/sonicpulse): easy → hard
- [ArtX](https://modrinth.com/mod/artx): hard → easy
- [Climatic Plants](https://modrinth.com/mod/climatic-plants): hard → partial
- [localcape](https://modrinth.com/mod/localcape): partial → easy
- [T88](https://modrinth.com/mod/t88): partial → hard
- [Show Durability HUD](https://modrinth.com/mod/show-durability-hud): partial → easy
- [Occupied Villages](https://modrinth.com/mod/occupied-villages): hard → partial
- [QuickTrigger](https://modrinth.com/mod/quicktrigger): partial → hard
- [AutoComplete](https://modrinth.com/mod/autocomplete-2): hard → partial
- [Assorted Ores](https://modrinth.com/mod/assorted-ores): hard → partial
- [MovableGUI](https://modrinth.com/mod/movablegui): hard → partial
- [Assorted Terrain](https://modrinth.com/mod/assorted-terrain): hard → partial
- [HerobrineHUD](https://modrinth.com/mod/herobrinehud): partial → easy
- [Illarilover17's Overwatch Plushies!](https://modrinth.com/mod/overwatch-plushies): hard → easy
- [Redstone  Numpad](https://modrinth.com/mod/redstone-numpad): hard → easy
- [Echoed Remnants](https://modrinth.com/mod/echoedremnants): partial → hard
- [SeeThrough - Second Person Minecraft](https://modrinth.com/mod/seethrough): partial → hard
- [Camp Board](https://modrinth.com/mod/camp-board): hard → easy
- [BetterMiner](https://modrinth.com/mod/betterminer): hard → easy
- [Trade Choice](https://modrinth.com/mod/trade-choice): partial → easy
- [SplinecartUnlocked](https://modrinth.com/mod/splinecartunlocked): partial → easy
- [Barrier world](https://modrinth.com/mod/barrierworld): partial → easy
- [Legacy Console Edition Swing Animation](https://modrinth.com/mod/legacy-console-edition-swing-animation): partial → easy
- [Oneko](https://modrinth.com/mod/oneko): partial → easy
- [CraftMusic](https://modrinth.com/mod/craftmusic): easy → hard
- [Improved Bundles](https://modrinth.com/mod/improved-bundles): hard → partial
- [Genshin Impact: Lunar Expansion](https://modrinth.com/mod/genshin-impact-lunar-expansion): hard → partial
- [No Pearl Interpolation](https://modrinth.com/mod/no-pearl-interpolation): hard → partial
- [Chat Logger](https://modrinth.com/mod/chat-logger-bl791): partial → easy
- [Visible Sound](https://modrinth.com/mod/visible-sound): partial → easy
- [Rotation Locker: Relocked](https://modrinth.com/mod/rotation-locker-relocked): partial → hard
- [Return by Death](https://modrinth.com/mod/return-by-death-codecraft): hard → partial
- [Pattern Uploader](https://modrinth.com/mod/pattern-uploader): partial → easy
- [TradeWatch](https://modrinth.com/mod/tradewatch): partial → easy
- [Quartermaster](https://modrinth.com/mod/quartermaster): partial → hard
- [Control Swap](https://modrinth.com/mod/control-swap): hard → partial
- [Improved Rotten Flesh](https://modrinth.com/mod/improved-rotten-flesh): partial → hard
- [AncientCity Locator](https://modrinth.com/mod/ancientcity-locator): partial → easy
- [YANDO's Dimensional Anchor](https://modrinth.com/mod/dimensional-anchor): partial → easy
- [Hover Hints](https://modrinth.com/mod/hover-hints): hard → partial
- [CNTrafficSymbols 0.0](https://modrinth.com/mod/cntrafficsymbols-0.0): partial → hard
- [Haste Potion](https://modrinth.com/mod/haste-potion-v2): partial → hard
- [Marxx's_Recipes_Plus](https://modrinth.com/mod/marxxs_recipes_plus): hard → easy
- [HexHopper](https://modrinth.com/mod/hexhopper): hard → partial
- [Storage Sacks](https://modrinth.com/mod/storagesacks): partial → hard
- [Dinged](https://modrinth.com/mod/dinged): easy → hard
- [Client Base](https://modrinth.com/mod/client_base): hard → partial
- [Book Extractor](https://modrinth.com/mod/book-extractor): hard → partial
- [Illager Scouts](https://modrinth.com/mod/illager-scouts): hard → partial
- [Modern PSX Shader Compat](https://modrinth.com/mod/modern-psx-shader-compat): hard → partial
- [Gather](https://modrinth.com/mod/gather): hard → partial
- [Live Villages](https://modrinth.com/mod/live-villages): hard → partial
- [Concept Sculk](https://modrinth.com/mod/concept-sculk): partial → easy
- [Baby Zombie and villager old model restorer](https://modrinth.com/mod/baby-zombie-and-villager-old-model-restorer): partial → hard
- [Sit, Lay & Crawl](https://modrinth.com/mod/sit-lay-crawl): partial → easy
- [Simple Playtime Command](https://modrinth.com/mod/simple-playtime-command): partial → easy
- [Mendable Gold](https://modrinth.com/mod/mendable-gold): partial → easy
- [PureVanilla](https://modrinth.com/mod/purevanilla): partial → hard
- [SmoupRCT](https://modrinth.com/mod/smouprct): partial → hard
- [Throw Alike](https://modrinth.com/mod/throw-alike): hard → partial
- [Biome Extractor](https://modrinth.com/mod/biome-extractor): partial → hard
- [Better Auto-Jump](https://modrinth.com/mod/better-auto-jump): partial → hard
- [Orange Text Features](https://modrinth.com/mod/orange-text-features): partial → easy
- [ItsJustABackpack](https://modrinth.com/mod/itsjustabackpack): partial → easy
- [Letterboxed](https://modrinth.com/mod/letterboxed): hard → easy
- [Minetale - Hytale in Minecraft](https://modrinth.com/mod/minetale-hytale-in-minecraft): hard → partial
- [Totem on Death](https://modrinth.com/mod/totem-on-death): partial → hard
- [Health Fixer](https://modrinth.com/mod/healthfixer): partial → hard
- [SkyUP+](https://modrinth.com/mod/skyupplus): partial → hard
- [Prefixes](https://modrinth.com/mod/prefixes): hard → easy
- [Stab Animation Restorer](https://modrinth.com/mod/stab-animation-restorer): hard → partial
- [Colorful Blocks](https://modrinth.com/mod/colorful-blocks): partial → hard
- [Friend manager](https://modrinth.com/mod/friend-manager): partial → easy
- [Prehistoric Kingdom](https://modrinth.com/mod/prehistoric-kingdom): partial → easy
- [Ultimate Glass](https://modrinth.com/mod/ultimate-glass): partial → hard
- [Tab List Animation](https://modrinth.com/mod/tab-list-animation): partial → hard
- [World Panorama](https://modrinth.com/mod/world-panorama): hard → partial
- [VoxasVoice](https://modrinth.com/mod/voxasvoice): hard → easy
- [Assorted Bridges](https://modrinth.com/mod/assorted-bridges): hard → partial
- [Classic Villagers](https://modrinth.com/mod/classicvillagers): partial → easy
- [TotemLibrary](https://modrinth.com/mod/totemlibrary): hard → partial
- [Loot Rewind](https://modrinth.com/mod/loot-rewind): easy → hard
- [Don't Drop It! Revivied](https://modrinth.com/mod/dont-drop-it-revived): hard → partial
- [Bat Friend](https://modrinth.com/mod/bat-friend): hard → partial
- [Utilitary](https://modrinth.com/mod/utilitary): partial → easy
- [Dynamic Motion](https://modrinth.com/mod/dynamicmotion): hard → partial
- [Lysten](https://modrinth.com/mod/lysten): partial → hard
- [Luminous Wool](https://modrinth.com/mod/luminous-wool): hard → partial
- [Gimme Some Block Variants](https://modrinth.com/mod/gimme-some-block-variants): partial → easy
- [Dragon Ball Daima Mod](https://modrinth.com/mod/dragon-ball-daima-mod): hard → partial
- [TotemNexus](https://modrinth.com/mod/totem-nexus): partial → hard
- [GamesAI](https://modrinth.com/mod/gamesai): partial → easy
- [SafeAuth](https://modrinth.com/mod/safeauth): hard → easy
- [Overlayer](https://modrinth.com/mod/overlayer): hard → easy
- [i113w's Camera Lib](https://modrinth.com/mod/i113ws-camera-lib): hard → easy
- [Fumo Fumo](https://modrinth.com/mod/fumo-fumo): hard → easy
- [Cabezones!](https://modrinth.com/mod/cabezones): hard → partial
- [Better Unbreakable Elytra](https://modrinth.com/mod/better-unbreakable-elytra): partial → easy
- [Wandering traders selling car insurance](https://modrinth.com/mod/wandering-traders-selling-car-insurance): partial → easy
- [Ores Renewed](https://modrinth.com/mod/ores-renewed): partial → hard
- [Fall Potion](https://modrinth.com/mod/fall-potion): partial → hard
- [TotemAlchemy](https://modrinth.com/mod/totem-alchemy): partial → hard
- [TPS Overlay](https://modrinth.com/mod/tps-overlay): hard → easy
- [fidgetz](https://modrinth.com/mod/fidgetz): hard → partial
- [ClickThrough Server](https://modrinth.com/mod/clickthrough-server): partial → easy
- [Tidy Slots](https://modrinth.com/mod/tidy-slots): partial → easy
- [Auto Toggle](https://modrinth.com/mod/auto-toggle): partial → easy
- [Simple Transport HUD](https://modrinth.com/mod/simple-transport-hud): partial → easy
- [Night Vision Goggles](https://modrinth.com/mod/night-goggles): easy → hard
- [Brewing and Baking](https://modrinth.com/mod/brewing-and-baking): partial → hard
- [Battle Towers](https://modrinth.com/mod/battletowers): partial → easy
- [TeamLifeBind](https://modrinth.com/mod/teamlifebind): partial → hard
- [Better Cats Mod](https://modrinth.com/mod/better-cats-mod): partial → easy
- [QuickFind](https://modrinth.com/mod/quickfind): partial → easy
- [Carpet-VisualFix](https://modrinth.com/mod/carpet-visualfix): partial → hard
- [Sleep In Darkness](https://modrinth.com/mod/sleep-in-darkness): can't port (license) → partial
- [XP Ore](https://modrinth.com/mod/xp-ore): partial → easy
- [Kauna](https://modrinth.com/mod/kauna): partial → easy
- [Cleansing Potions](https://modrinth.com/mod/cleansingpotions-mod): hard → partial
- [Simple Changes](https://modrinth.com/mod/simple-changes): hard → partial
- [Media Controls](https://modrinth.com/mod/media-controls): hard → easy
- [OverGreen](https://modrinth.com/mod/overgreen): partial → easy
- [Beacon Obscura](https://modrinth.com/mod/beacon-obscura): partial → easy
- [Fairy Souls](https://modrinth.com/mod/fairy-souls): partial → hard
- [Vuurkrab’s Tweaks](https://modrinth.com/mod/vuurkrabs-tweaks): partial → hard
- [Craft-Animation](https://modrinth.com/mod/craft-animation): partial → hard
- [Harpooned](https://modrinth.com/mod/harpooned): hard → partial
- [Pomidor](https://modrinth.com/mod/pomidor): partial → easy
- [f3-sides](https://modrinth.com/mod/f3-sides): hard → partial
- [Fluid Pipes Mini](https://modrinth.com/mod/fluidpipesmini): hard → partial
- [Slab Light](https://modrinth.com/mod/slab-light): partial → easy
- [SkyTrader](https://modrinth.com/mod/skytrader): hard → partial
- [Chest deposit](https://modrinth.com/mod/chest-deposit): easy → hard
- [VNMC TierTag](https://modrinth.com/mod/vnmc-tiertag): partial → easy
- [Chromium Browser](https://modrinth.com/mod/chromium-browser-mc): hard → easy
- [LumaTime](https://modrinth.com/mod/lumatime): partial → easy
- [Death Recovery Assistant](https://modrinth.com/mod/death-recovery-assistant): partial → easy
- [Purple Torches](https://modrinth.com/mod/purple-torches): hard → partial
- [Bundle Tweak](https://modrinth.com/mod/bundle-tweak): hard → easy
- [Ash's Biome Blocks](https://modrinth.com/mod/biome-blocks): hard → partial
- [Chromacore](https://modrinth.com/mod/chromacore): hard → partial
- [Zombie Sieges](https://modrinth.com/mod/zombie-sieges): hard → partial
- [Just SYBAU](https://modrinth.com/mod/just-sybau): partial → hard
- [Customizable Totem Pop](https://modrinth.com/mod/customizable-totem-pop): partial → hard
- [Where Is My Packet?](https://modrinth.com/mod/where-is-my-packet): partial → easy
- [Batman Capes](https://modrinth.com/mod/batman-capes): partial → easy
- [Kid Survival](https://modrinth.com/mod/kid-survival): partial → hard
- [grappling-armor](https://modrinth.com/mod/grappling-armor): partial → easy
- [Manhunt Wildcard](https://modrinth.com/mod/manhunt-wildcard): partial → hard
- [Horizontal Scrolling Fix](https://modrinth.com/mod/horizontal-scrolling-fix): partial → easy
- [TotemRemnant](https://modrinth.com/mod/totem-remnant): partial → hard
- [Craftville - Bigger / Wider Tab List](https://modrinth.com/mod/craftville-bigger-tab-list): hard → easy
- [Nifte Mod](https://modrinth.com/mod/nifte): partial → hard
- [Pantry](https://modrinth.com/mod/pantry): hard → partial
- [Tiny Tasks](https://modrinth.com/mod/tiny-tasks): partial → easy
- [Jungle Bananas](https://modrinth.com/mod/jungle-bananas): partial → easy
- [Pigeon Chat](https://modrinth.com/mod/pigeon-chat): hard → partial
- [VegiLib](https://modrinth.com/mod/vegilib): hard → partial
- [Assorted Pokeball](https://modrinth.com/mod/assorted-pokeball): partial → easy
- [Phantom HUD](https://modrinth.com/mod/phantom-hud): partial → easy
- [f3 time display](https://modrinth.com/mod/f3-time-display): hard → partial
- [Prison Industries HUD](https://modrinth.com/mod/prison-industries-hud): hard → partial
- [Tools+](https://modrinth.com/mod/toolsmod): partial → easy
- [Slot Glow](https://modrinth.com/mod/slot-glow): hard → partial
- [salinity library](https://modrinth.com/mod/salinity-lib): partial → easy
- [zer0](https://modrinth.com/mod/zer0): hard → easy
- [Panda's Decor](https://modrinth.com/mod/pandas-decor): hard → partial
- [Realistic Sun & Moon](https://modrinth.com/mod/real-skys): partial → easy
- [No Render XP](https://modrinth.com/mod/no-render-xp): partial → hard
- [Fade](https://modrinth.com/mod/fade): partial → hard
- [PxIgnis](https://modrinth.com/mod/pxignis): partial → hard
- [Nice Boat: Refabricated](https://modrinth.com/mod/nice-boat-refabricated): partial → easy
- [Qommons](https://modrinth.com/mod/qommons): partial → easy
- [Legal flight in survival mode?](https://modrinth.com/mod/legal-flight-in-survival-mode): partial → easy
- [Improved Crystals](https://modrinth.com/mod/improved-crystals): hard → partial
- [Minecarts load Chunks!](https://modrinth.com/mod/minecarts-are-loading-chunks): partial → easy
- [Mod Disable](https://modrinth.com/mod/mod-disable): hard → partial
- [Instant Actions](https://modrinth.com/mod/instant-actions): partial → hard
- [Banner Alphabet](https://modrinth.com/mod/banner-alphabet): partial → hard
- [VoiceCommands](https://modrinth.com/mod/voicecommands): partial → easy
- [SkyWeeb](https://modrinth.com/mod/skyweeb): partial → hard
- [ItemsHUD](https://modrinth.com/mod/itemshud): partial → easy
- [Further Difficulty Config](https://modrinth.com/mod/further-difficulty): partial → easy
- [Atlas Companion](https://modrinth.com/mod/atlas-companion): partial → hard
- [Totemvt](https://modrinth.com/mod/totem-vanilla-tweaks): partial → hard
- [JEI: Chain Crafts](https://modrinth.com/mod/jei-chain-crafts): partial → easy
- [Assorted Lights](https://modrinth.com/mod/assorted-lights): hard → easy
- [Amethyst Tools](https://modrinth.com/mod/better-amethyst): partial → easy
- [Gamemode Shortcuts](https://modrinth.com/mod/gamemodeshortcuts): partial → easy
- [Savannah](https://modrinth.com/mod/savannah): hard → partial
- [RiaToriiFind](https://modrinth.com/mod/riatoriifind): hard → easy
- [Assorted Crates](https://modrinth.com/mod/assorted-crates): hard → easy
- [JerryTimer](https://modrinth.com/mod/jerrytimer): hard → easy
- [New Better Combat](https://modrinth.com/mod/new-better-combat): partial → easy
- [New Better dropped items](https://modrinth.com/mod/new-better-dropped-items): partial → hard
- [Transparent Item Model](https://modrinth.com/mod/transparency-puddingiv): partial → hard
- [Tool Remix](https://modrinth.com/mod/tool-remix): partial → easy
- [Cavern Chat](https://modrinth.com/mod/cavern-chat): partial → easy
- [Dappled Forest Drop 26.3](https://modrinth.com/mod/dappled-forest-drop-26.3): hard → partial
- [OreTracker](https://modrinth.com/mod/oretracker): partial → hard
- [More QoL](https://modrinth.com/mod/more-qol): partial → easy
- [Vanilla Fullbright](https://modrinth.com/mod/gamma5): hard → partial
- [No Alt+F4](https://modrinth.com/mod/no-alt-plusf4): hard → partial
- [Furnace Peek](https://modrinth.com/mod/furnace-peek): partial → easy
- [AuthLoger](https://modrinth.com/mod/authloger): partial → easy
- [Creative Toolkit+](https://modrinth.com/mod/creativetoolkitplus): partial → easy
- [HeroBlocks-Mods](https://modrinth.com/mod/heroblocks-mods): partial → easy
- [Permanent Paintings](https://modrinth.com/mod/permanent-paintings): hard → partial
- [Mouse Anchor](https://modrinth.com/mod/mouseanchor): hard → easy
- [Dropvision](https://modrinth.com/mod/dropvision): partial → hard
- [Item=Border](https://modrinth.com/mod/itemequalsborder): partial → easy
- [Adaptive Music Control](https://modrinth.com/mod/adaptive-music-control): hard → partial
- [Wolkensprung](https://modrinth.com/mod/wolkensprung): partial → easy
- [Potions Addon](https://modrinth.com/mod/potions-addon): partial → hard
- [Item Finder](https://modrinth.com/mod/finder): partial → hard
- [Logistics Drones](https://modrinth.com/mod/logistics-drones): partial → easy
- [FoxyFriends](https://modrinth.com/mod/foxyfriends): partial → hard
- [Log Dialog](https://modrinth.com/mod/log-dialog): hard → partial
- [Momo's Mod](https://modrinth.com/mod/momos-mod): partial → easy
- [Did You Unpause?](https://modrinth.com/mod/did-you-unpause): partial → easy
- [Dyable Wood Mod](https://modrinth.com/mod/dyable-wood-mod): partial → easy
- [Villager Apprentice](https://modrinth.com/mod/villager-apprentice): hard → partial
- [Youtubers Ingame](https://modrinth.com/mod/youtubers-ingame): partial → easy
- [RadioCraft Mod](https://modrinth.com/mod/radiocraftmod): hard → easy
- [Paint Literally Anywhere (PLA)](https://modrinth.com/mod/paint-literally-anywhere): hard → partial
- [Conduit](https://modrinth.com/mod/conduit-connect): partial → hard
- [Torched](https://modrinth.com/mod/torched-mod): partial → easy
- [ReTrace](https://modrinth.com/mod/retrace): partial → easy
- [InstantQuit](https://modrinth.com/mod/instantquit): hard → partial
- [Metal Blocks (Stairs and Slabs)](https://modrinth.com/mod/metal-blocks): partial → easy
- [Beyond Basic Beacons](https://modrinth.com/mod/beyond-basic-beacons): partial → easy
- [Blake's FNaF Mod](https://modrinth.com/mod/blakes-fnaf-mod): hard → partial
- [TooltipUtils](https://modrinth.com/mod/tooltiputils): partial → easy
- [Shulker Toolkit](https://modrinth.com/mod/shulker-toolkit): partial → hard
- [Wolf Whistle](https://modrinth.com/mod/wolf_whistle): partial → easy
- [Team Status HUD](https://modrinth.com/mod/team-status): partial → easy
- [Ukrainian mazanka](https://modrinth.com/mod/ukrainian-mazanka): partial → easy
- [Excel on a Stick](https://modrinth.com/mod/excel-on-a-stick): partial → easy
- [Sprint Ghast](https://modrinth.com/mod/embin-sprint_ghast): partial → easy
- [CNTrafficSymbols Core](https://modrinth.com/mod/cntrafficsymbols-core): partial → easy
- [PridefulWool](https://modrinth.com/mod/pridefulwool): partial → easy
- [Survival Sickness](https://modrinth.com/mod/survival-sickness): partial → easy
- [Blind Mute Deaf](https://modrinth.com/mod/blind-mute-deaf): partial → easy
- [Ae2 CraftCore](https://modrinth.com/mod/ae2-craftcore): partial → hard
- [World Expand](https://modrinth.com/mod/world-expand): partial → easy
- [Donut Buy Confirm](https://modrinth.com/mod/donut-buy-confirm): partial → easy
- [Colored Slots](https://modrinth.com/mod/colored-slots): partial → easy
- [GPS & Last Death](https://modrinth.com/mod/gps): easy → hard
- [CustomTweaks](https://modrinth.com/mod/customtweaks): partial → hard
- [Stream Shield](https://modrinth.com/mod/stream-shield): partial → easy
- [Wither Tools](https://modrinth.com/mod/wither-tools): partial → easy
- [DoctorPat's Traps](https://modrinth.com/mod/doctorpats-traps): partial → hard
- [WTF](https://modrinth.com/mod/wtf): partial → easy
- [Reconnect Button](https://modrinth.com/mod/reconnect-button): partial → easy
- [QuitOrNot Revived](https://modrinth.com/mod/quitornot-revived): partial → easy
- [Far Away Beams (FAB)](https://modrinth.com/mod/far-away-beams): partial → easy
- [Better Flames](https://modrinth.com/mod/better-flames): hard → partial
- [Peach Crisp (桃酥)](https://modrinth.com/mod/peach-crisp): hard → partial
- [Blind Sounds](https://modrinth.com/mod/blind-sounds): partial → easy
- [StorageGuide](https://modrinth.com/mod/storageguide): partial → easy
- [No Chat Autofocus](https://modrinth.com/mod/nochatautofocus): partial → easy
- [SmoothChat](https://modrinth.com/mod/smoothchat-kyoroshy): partial → hard
- [Dissociation](https://modrinth.com/mod/dissociation): partial → easy
- [HastyHoppers](https://modrinth.com/mod/hastyhoppers): partial → easy
- [Have a Bad Day](https://modrinth.com/mod/have-a-bad-day): partial → easy
- [Just Enough Accidents (JEA)](https://modrinth.com/mod/just-enough-accidents): partial → hard
- [Refined Flow Analytics](https://modrinth.com/mod/refined-flow-analytics): partial → hard
- [Computer Mod](https://modrinth.com/mod/computer-mod-powermacintoshg3): hard → easy
- [No Combat Elytra](https://modrinth.com/mod/johnseagull-no-combat-elytra): hard → partial
- [[UNOFFICIAL] LittleTiles 26.2 Port](https://modrinth.com/mod/unofficial-littletiles-26.2-port): partial → easy
- [Hidden Recipes](https://modrinth.com/mod/hidden-recipes): hard → easy
- [Patchlator](https://modrinth.com/mod/patchlator): partial → easy
- [Simply Quests](https://modrinth.com/mod/simply-quests): hard → easy
- [A Seedless Place](https://modrinth.com/mod/a-seedless-place): partial → hard
- [Camera Plugin Helper](https://modrinth.com/mod/camera-plugin-helper): easy → hard
- [Roleplayer's Dice](https://modrinth.com/mod/roleplayers-dice): partial → easy
- [Misaka's better experience](https://modrinth.com/mod/misaka-mod): partial → hard
- [Statify](https://modrinth.com/mod/statify-mod): partial → hard
- [Flatulence](https://modrinth.com/mod/flatulence): partial → easy
- [Applied Flow Analytics](https://modrinth.com/mod/applied-flow-analytics): partial → hard
- [Target Entity](https://modrinth.com/mod/target-entity): partial → hard
- [Sound Control](https://modrinth.com/mod/soundcontrol): partial → easy
- [SimpleIRC](https://modrinth.com/mod/simpleirc): partial → easy
- [Frosty's Sorting Depot](https://modrinth.com/mod/frostys-sorting-depot): partial → easy
- [Become a Spider...](https://modrinth.com/mod/become-a-spider): partial → easy
- [Item Searchbar](https://modrinth.com/mod/item-searchbar): partial → hard
- [BlockScanner](https://modrinth.com/mod/blockscanner): easy → hard
- [Dormix's Blocks](https://modrinth.com/mod/dormixs-blocks): hard → partial
- [Recipe-search](https://modrinth.com/mod/recipe-search): partial → hard
- [True North](https://modrinth.com/mod/true-north): partial → easy
- [Eternal Eclipse™ World](https://modrinth.com/mod/eternal-eclipse-world): hard → easy
- [Simple Auto Farm](https://modrinth.com/mod/simple-auto-farm): partial → hard
- [Random Spawn Blocks](https://modrinth.com/mod/random-spawn-blocks): hard → easy
- [BuildAid](https://modrinth.com/mod/buildaid): partial → easy
- [Mo' Milk](https://modrinth.com/mod/mo-milk): partial → hard
- [Sulker](https://modrinth.com/mod/sulker): partial → easy
- [Battery Level](https://modrinth.com/mod/battery-level): hard → easy
- [Lucidity - Sanity & Madness](https://modrinth.com/mod/lucidity-sanity-madness): hard → easy
- [UltimateEndgameTools](https://modrinth.com/mod/ultimateendgametools): partial → easy
- [SignPlus](https://modrinth.com/mod/signplus): hard → easy
- [Bottled Light](https://modrinth.com/mod/bottled-light): easy → hard
- [MonoAudio](https://modrinth.com/mod/monoaudio): hard → partial
- [Block Layering](https://modrinth.com/mod/block-layers): partial → easy
- [Happy Ghast: Automation](https://modrinth.com/mod/happy-ghast-automation): hard → easy
- [TooltipETA](https://modrinth.com/mod/tooltipeta): partial → easy
- [chatbridge](https://modrinth.com/mod/chatbridge): partial → easy
- [Chikem Mod](https://modrinth.com/mod/chikem-mod): partial → easy
- [Master's Simple Storage Terminal](https://modrinth.com/mod/masters-simple-storage-terminal): partial → hard
- [Shatter Leaves](https://modrinth.com/mod/shatter-leaves): hard → partial
- [Needle In A Hay Stack](https://modrinth.com/mod/needle-in-a-hay-stack): hard → easy
- [Flame Potions](https://modrinth.com/mod/flame-potions): partial → hard
- [Ghost Crews](https://modrinth.com/mod/ghost-crews): hard → partial
- [Assorted Displays](https://modrinth.com/mod/assorted-displays): hard → partial
- [Overture](https://modrinth.com/mod/overture): hard → easy
- [Assorted Roads](https://modrinth.com/mod/assorted-roads): partial → easy
- [Mahoraga Wheel](https://modrinth.com/mod/mahoragawheel): partial → hard
- [Assorted Hangeables](https://modrinth.com/mod/assorted-hangeables): hard → partial
- [Assorted Machines](https://modrinth.com/mod/assorted-machines): hard → partial
- [Assorted Graves](https://modrinth.com/mod/assorted-graves): partial → easy
- [Assorted Extruder](https://modrinth.com/mod/assorted-extruder): partial → easy
- [Blocks of planents and stars](https://modrinth.com/mod/blocks-of-planents-and-stars): partial → easy
- [Transparent Foliage](https://modrinth.com/mod/clearview-puddingiv): hard → partial
- [Fourth Night](https://modrinth.com/mod/fourth-night): partial → easy
- [Anomalous_Advancement](https://modrinth.com/mod/anomalous_advancement): partial → easy
- [Storage Terminal](https://modrinth.com/mod/storage-terminal): hard → easy
- [Craftback Chest](https://modrinth.com/mod/craftback-chest): partial → easy
- [Locator Display](https://modrinth.com/mod/locator-display): partial → hard
- [Vibranite](https://modrinth.com/mod/vibranite): hard → partial
- [Hypixel Request Popups](https://modrinth.com/mod/hypixelrequestpopups): partial → easy
- [Slow Rockets](https://modrinth.com/mod/slow-rockets): hard → partial
- [Skyblock Multi](https://modrinth.com/mod/skyblock-multi): partial → hard
- [Portals & Dimensions](https://modrinth.com/mod/portals-dimensions): partial → hard
- [NoFastBoats](https://modrinth.com/mod/nofastboats): partial → easy
- [FusionFix](https://modrinth.com/mod/fusionfix): partial → hard
- [Pirate Mod](https://modrinth.com/mod/pirate_mod): partial → easy
- [TotemDiscordBridge](https://modrinth.com/mod/totem-discord-bridge): hard → partial
- [the lost crab](https://modrinth.com/mod/the-lost-crab): hard → partial
- [Symmetry](https://modrinth.com/mod/symmetric): partial → easy
- [Assorted Containers](https://modrinth.com/mod/assorted-containers): partial → easy
- [Paritem](https://modrinth.com/mod/paritem): partial → hard
- [PorcuPack](https://modrinth.com/mod/porcupack): hard → partial
- [BongoCube](https://modrinth.com/mod/bongocube): partial → easy
- [Server Utilities](https://modrinth.com/mod/fabric-server-utilities): hard → partial
- [Elemental Arachnids](https://modrinth.com/mod/elemental-arachnids): partial → easy
- [Remind Me](https://modrinth.com/mod/remind-me): hard → partial
- [TotemAutomata](https://modrinth.com/mod/totem-automata): partial → hard
- [EasyPlaceWind](https://modrinth.com/mod/easyplacewind): hard → easy
- [SkyNames](https://modrinth.com/mod/skynames): partial → hard
- [Card Stand Packs](https://modrinth.com/mod/card-stand-packs): hard → partial
- [Crystallized: OmegaTools](https://modrinth.com/mod/tryinc-omegatools): partial → easy
- [Another Quarries](https://modrinth.com/mod/another-quarries): partial → hard
- [Bedrock Obfuscator](https://modrinth.com/mod/bedrock-obfuscator): partial → easy
- [Assorted Shulkers](https://modrinth.com/mod/assorted-shulkers): hard → partial
- [Salt & pepper](https://modrinth.com/mod/salt-pepper): partial → easy
- [EzLib](https://modrinth.com/mod/ez-lib): hard → easy
- [Bloomworks](https://modrinth.com/mod/bloomworks): hard → partial
- [Wicked Hands](https://modrinth.com/mod/wicked-hands): hard → easy
- [ShardHud](https://modrinth.com/mod/shardhud): easy → hard
- [The Food Experience](https://modrinth.com/mod/the-food-experience): hard → partial
- [Hypixel Skyblock: Attack Indicators](https://modrinth.com/mod/hypixel-skyblock-health-and-damage-indicator): partial → easy
- [Highlight fixed](https://modrinth.com/mod/highlight-fixed): partial → hard
- [HITWtimer](https://modrinth.com/mod/hitwtimer): partial → easy
- [nullie's FPS Benchmark](https://modrinth.com/mod/nullies-fps-tester): partial → hard
- [Arconia](https://modrinth.com/mod/arconia): partial → hard
- [Mycelium Leather](https://modrinth.com/mod/mycelium-leather): hard → partial
- [InventoryShortcuts](https://modrinth.com/mod/inventoryshortcuts): hard → easy
- [Bedrock Recipes Arrows](https://modrinth.com/mod/bedrock-recipes): hard → partial
- [RoadChina-Unoffical](https://modrinth.com/mod/rcn_unoffical): hard → easy
- [Vivid Zenith](https://modrinth.com/mod/vivid-zenith): hard → partial
- [華麥小幫手 HwamaiHelper](https://modrinth.com/mod/hwamaihelper): easy → hard
- [Breathtaking Aconitum](https://modrinth.com/mod/breathtaking-aconitum): partial → hard
- [Hendrix's Better Chaos Cubed](https://modrinth.com/mod/hendrixs-better-chaos-cubed): partial → hard
- [Seasonal Visuals](https://modrinth.com/mod/seasonal-visuals): partial → easy
- [Monster Food](https://modrinth.com/mod/monster-food): partial → easy
- [Fading Night Vision](https://modrinth.com/mod/fading-night-vision): partial → hard
- [Anti client crasher](https://modrinth.com/mod/anti-client-crasher): hard → partial
- [Expressive Golems](https://modrinth.com/mod/expressive-golems): hard → partial
- [Cornerstones](https://modrinth.com/mod/cornerstones): hard → partial
- [Moblets!](https://modrinth.com/mod/moblets): hard → partial
- [Pinguinmike,s Commands (MVC)](https://modrinth.com/mod/pinguinmikes-commands-mvc): partial → easy
- [Where Did I Put That](https://modrinth.com/mod/where-did-i-put-that): partial → easy
- [CubeCraft AutoVote](https://modrinth.com/mod/cubecraft-autovote): partial → hard
- [Cursor Crosshair](https://modrinth.com/mod/cursor-crosshair): partial → easy
- [Dialog Password Hider](https://modrinth.com/mod/dialog-password-hider): hard → partial
- [AutoFly](https://modrinth.com/mod/autofly): partial → easy
- [Better Bundles](https://modrinth.com/mod/better-bundles-spicato-spicato): partial → hard
- [Fast Connect Button](https://modrinth.com/mod/fast-connect-button): partial → easy
- [Cloudy](https://modrinth.com/mod/cloudy-mod): hard → partial
- [Pyro](https://modrinth.com/mod/pyros): partial → hard
- [BBL Ability Lock](https://modrinth.com/mod/bbl-ability-lock): partial → easy
- [CursorKeep](https://modrinth.com/mod/cursorkeep): hard → easy
- [Shutdown](https://modrinth.com/mod/shut-down): partial → easy
- [Assorted Alarm](https://modrinth.com/mod/assorted-alarm): hard → easy
- [Assorted Barrels](https://modrinth.com/mod/assorted-barrels): hard → partial
- [No Selfie Interactions](https://modrinth.com/mod/nsi): partial → easy
- [Window to Reality](https://modrinth.com/mod/window-to-reality): partial → hard
- [Moody Ghasts](https://modrinth.com/mod/moody-ghasts-mod): hard → partial
- [Block Grep](https://modrinth.com/mod/blockgrep): partial → easy
- [Quick](https://modrinth.com/mod/quick): partial → easy
- [Crying Mobs](https://modrinth.com/mod/crying-mobs): partial → easy
- [You Need Hydration](https://modrinth.com/mod/you-need-hydration): partial → easy
- [eXc Ultimate](https://modrinth.com/mod/exc-ultimate): hard → easy
- [Femur SMP Mod](https://modrinth.com/mod/femur-smp-mod): partial → easy
- [Custom Locator Color](https://modrinth.com/mod/custom-locator-color): partial → easy
- [Time Stat Display](https://modrinth.com/mod/time-stat-display): partial → easy
- [Merl Effect](https://modrinth.com/mod/merl-effect): easy → hard
- [Assorted Portals](https://modrinth.com/mod/assorted-portals): hard → partial
- [MiraHUD](https://modrinth.com/mod/mirahud): hard → easy
- [Enchantment Conflict](https://modrinth.com/mod/enchantment-conflict): partial → easy
- [Ender Bundles](https://modrinth.com/mod/ender-bundles): partial → easy
- [Cukkoo's Quality of Life](https://modrinth.com/mod/cukkoos-quality-of-life): partial → easy
- [IdentitySwap](https://modrinth.com/mod/identityswap): partial → easy
- [Miner Creepers](https://modrinth.com/mod/miner-creepers): partial → easy
- [Better Health](https://modrinth.com/mod/better-health): partial → easy
- [Endrise](https://modrinth.com/mod/endrise): hard → partial
- [RomanNumeralToNumbers](https://modrinth.com/mod/ixto9): partial → easy
- [Super Drag Drop](https://modrinth.com/mod/superdragdrop): partial → hard
- [Admin Command Block](https://modrinth.com/mod/admin-command-block): hard → partial
- [Copper Ledgers](https://modrinth.com/mod/copper_ledgers): partial → hard
- [Chat History Tracker](https://modrinth.com/mod/chat-history-tracker): hard → partial
- [Item Splitter](https://modrinth.com/mod/item-splitter): easy → hard
- [Animal Kingdom](https://modrinth.com/mod/animal-kingdom-kushaldeep9560): partial → easy
- [Server Utility Commands](https://modrinth.com/mod/server-utility-commands): partial → hard
- [Refreshed Advancements](https://modrinth.com/mod/refreshed-advancements): hard → partial
- [World Share](https://modrinth.com/mod/share-world): hard → partial
- [scrollable tooltips updated](https://modrinth.com/mod/scrollable-tooltips-updated): partial → easy
- [Spooky Sweets](https://modrinth.com/mod/spooky-sweets): partial → easy
- [Mega Breaker Tools](https://modrinth.com/mod/mega-breaker-tools): partial → hard
- [Skipping Stone](https://modrinth.com/mod/skipping-stone): partial → hard
- [HitboxCustom](https://modrinth.com/mod/hitboxcustom): partial → easy
- [Spawner Panic Survivors](https://modrinth.com/mod/spawner-panic-survivors): partial → easy
- [Dim's Fancy Time](https://modrinth.com/mod/dims-fancy-time): hard → easy
- [Declinable Death Messages](https://modrinth.com/mod/declinable-death-messages): partial → easy
- [Assorted Dragon Fruit](https://modrinth.com/mod/assorted-dragon-fruit): hard → partial
- [Lookalike - ものまね](https://modrinth.com/mod/ogata-mizuki-lookalike): hard → easy
- [Center HUD](https://modrinth.com/mod/centerhud): partial → easy
- [Old blocks from Pocket Edition](https://modrinth.com/mod/old-blocks-from-pocket-edition): hard → easy
- [Yori3o's Trash 'n Brainrot](https://modrinth.com/mod/yori3os-trash-n-brainrot): hard → easy
- [WorldTweaker](https://modrinth.com/mod/worldtweaker): hard → partial
- [Auto Party Accept](https://modrinth.com/mod/auto-party-accept): partial → easy
- [No combat Logging](https://modrinth.com/mod/no-combat-logging): hard → partial
- [Miku's Leek Ryouri](https://modrinth.com/mod/mikus-leek-ryouri): partial → hard
- [ElytraTweaks](https://modrinth.com/mod/elytra_tweaks): partial → easy
- [Hoe Enchants+](https://modrinth.com/mod/hoe-enchants): partial → hard
- [eXc SolarCraft](https://modrinth.com/mod/exc-solarcraft): easy → hard
- [Piku](https://modrinth.com/mod/piku): partial → hard
- [MinePresence](https://modrinth.com/mod/minepresence): hard → easy
- [Show & Tell](https://modrinth.com/mod/show-and-tell): partial → easy
- [MCGit](https://modrinth.com/mod/mcgit): partial → easy
- [BTL Potion of Haste](https://modrinth.com/mod/btl-potion-of-haste): partial → hard
- [World Notes & Coordinates](https://modrinth.com/mod/world-notes-coordinates): partial → easy
- [Bossbar Hider](https://modrinth.com/mod/bossbar-hider): partial → easy
- [FOVEffects+](https://modrinth.com/mod/foveffectsplus): partial → easy
- [Replanto](https://modrinth.com/mod/replantto): partial → easy
- [Groovy Mobs](https://modrinth.com/mod/groovy-mobs): partial → hard
- [Smart Item Highlight](https://modrinth.com/mod/smart-item-highlight): partial → hard
- [Clear Chat](https://modrinth.com/mod/clear-chat): partial → hard
- [MatchHUD](https://modrinth.com/mod/matchhud): partial → hard
- [Frost Upgrade](https://modrinth.com/mod/frostgrade): partial → easy
- [DreamVoice](https://modrinth.com/mod/dreamvoice): easy → hard
- [Zombification Potion](https://modrinth.com/mod/zombification-potion): partial → hard
- [Pointless Piglins](https://modrinth.com/mod/pointless-piglins): hard → partial
- [Custom totems](https://modrinth.com/mod/custom-totems-uxine): partial → easy
- [Whisper Mod](https://modrinth.com/mod/whisper-mod): partial → easy
- [Pearlink](https://modrinth.com/mod/pearlink): hard → easy
- [Mending Tracker](https://modrinth.com/mod/mending-tracker): hard → partial
- [Legacy Bugs](https://modrinth.com/mod/legacy-bugs): partial → easy
- [MicroTimingReplay](https://modrinth.com/mod/microtimingreplay): partial → hard
- [ChatMoji](https://modrinth.com/mod/chatmojis): partial → easy
- [Scorched Smelters](https://modrinth.com/mod/scorched-smelters): partial → easy
- [VirtualKeys](https://modrinth.com/mod/virtualkeys): partial → easy
- [Xenon](https://modrinth.com/mod/xenon-nottheelement): partial → easy
- [ImproveMyMenus](https://modrinth.com/mod/improvemymenus): hard → partial
- [Ballistics](https://modrinth.com/mod/ballistics): partial → hard
- [Structure Eyes](https://modrinth.com/mod/structure-eyes): partial → easy
- [Frequent Block Picker](https://modrinth.com/mod/frequent-block-picker): partial → hard
- [Ores Flowers](https://modrinth.com/mod/ores-flowers): partial → easy
- [foxshot](https://modrinth.com/mod/foxshot): hard → partial
- [Sound Muter](https://modrinth.com/mod/soundmuter): hard → easy
- [RaindayFanFeatures](https://modrinth.com/mod/raindayfanfeatures): partial → hard
- [Villager Inspector](https://modrinth.com/mod/villagerinspector): partial → easy
- [SimpleEyeLine](https://modrinth.com/mod/simpleeyeline): hard → partial
- [Assorted Staffs](https://modrinth.com/mod/assorted-staffs): partial → hard
- [Ancient Apples](https://modrinth.com/mod/ancient-apples): partial → easy
- [Assorted Spikes](https://modrinth.com/mod/assorted-spikes): hard → easy
- [Swappy](https://modrinth.com/mod/swappy): hard → partial
- [Runal](https://modrinth.com/mod/runal): partial → hard
- [Star Orbs](https://modrinth.com/mod/star-orbs): partial → hard
- [Let Me Here](https://modrinth.com/mod/let-me-here): partial → hard
- [An Adventure for Two](https://modrinth.com/mod/an-adventure-for-two): hard → easy
- [BetterChat](https://modrinth.com/mod/better_chat): partial → hard
- [Lightning Apocalypse](https://modrinth.com/mod/lightning-apocalypse): partial → easy
- [Bonded Pairs](https://modrinth.com/mod/bonded-pairs): hard → easy
- [Subtly Wild](https://modrinth.com/mod/subtly-wild): hard → partial
- [Oogabooga: The Terminator](https://modrinth.com/mod/oogabooga-the-terminator): partial → hard
- [PlaneBirch Dirt Tools](https://modrinth.com/mod/dirt-tools-1.21x): partial → easy
- [Qubit Anvil](https://modrinth.com/mod/qubit-anvil): hard → partial
- [Shush](https://modrinth.com/mod/shush-mod): partial → easy
- [LumaClear](https://modrinth.com/mod/lumaclear): hard → partial
- [MCCI XP Level Color](https://modrinth.com/mod/mcci-xp-level-color): partial → easy
- [Ender Merchant](https://modrinth.com/mod/ender-merchant): partial → easy
- [Parley](https://modrinth.com/mod/parley): partial → hard
- [Assorted Fan](https://modrinth.com/mod/assorted-fan): hard → easy
- [Mac Integration](https://modrinth.com/mod/mac-integration): hard → partial
- [AriKeys Continued](https://modrinth.com/mod/arikeys-continued): partial → easy
- [Sculk Staff](https://modrinth.com/mod/sculk-staff): partial → easy
- [EnchantPreview](https://modrinth.com/mod/enchantpreview): partial → easy
- [Overworld Obtainable Ores](https://modrinth.com/mod/overworld-obtainable-ores): hard → partial
- [ResourceToggle](https://modrinth.com/mod/resourcetoggle): partial → easy
- [End-Element Journey](https://modrinth.com/mod/eej): hard → partial
- [HotbarBumpers](https://modrinth.com/mod/hotbarbumpers): partial → easy
- [MCA Reborn:Supermarket Life](https://modrinth.com/mod/mca-rebornsupermarket-life): hard → easy
- [Assorted Paint](https://modrinth.com/mod/assorted-paint): partial → easy
- [OptiGUI [Neoforge]](https://modrinth.com/mod/optigui-neoforge): hard → partial
- [Wild Wheat](https://modrinth.com/mod/kanines-wild-wheat): partial → easy
- [Ziplines : Rezipped Ex10sion!](https://modrinth.com/mod/zipline-rezipped-extension): hard → easy
- [Entangled Chests](https://modrinth.com/mod/entangled-chests): hard → partial
- [Bedrock Recipes Slider](https://modrinth.com/mod/bedrock-recipes-slider): hard → partial
- [Descent into the Realm, Forsaken](https://modrinth.com/mod/descent-into-the-realm-forsaken): hard → partial
- [Grummy](https://modrinth.com/mod/grummy): partial → can't port (license)
- [Jabs Fixed Enchanting](https://modrinth.com/mod/jabs-fixed-enchanting): hard → partial
- [Lost Souls](https://modrinth.com/mod/lost-souls-talek): hard → partial
- [Bricks N' Blocks](https://modrinth.com/mod/bricks-n-blocks): hard → partial
- [Hide Me](https://modrinth.com/mod/hide-me): partial → easy
- [Thin Trees](https://modrinth.com/mod/thin-trees): partial → easy
- [Immortal Snail Mod](https://modrinth.com/mod/immortal-snail-mod): easy → hard
- [Entity Observer](https://modrinth.com/mod/entity-observer): hard → easy
- [CrispScale](https://modrinth.com/mod/crispscale): hard → partial
- [Echo Relics](https://modrinth.com/mod/echo-relics): hard → partial
- [Re:JAOPCA Singularities](https://modrinth.com/mod/re-jaopca-singularities): partial → easy
- [Auto Music](https://modrinth.com/mod/auto-music): partial → easy
- [GachaMode](https://modrinth.com/mod/gachamode): partial → easy
- [InlineIME](https://modrinth.com/mod/inlineime): hard → partial
- [Rogue Loot](https://modrinth.com/mod/rogue-loot): hard → partial
- [More Villager Professions](https://modrinth.com/mod/more-villager-professions): partial → easy
- [ToggleSprintPlus](https://modrinth.com/mod/togglesprintplus): partial → easy
- [Most Important Question](https://modrinth.com/mod/most-important-question): partial → easy
- [Classic Enchanting](https://modrinth.com/mod/classic-enchanting): hard → partial
- [Warping Ocular](https://modrinth.com/mod/warping-ocular): easy → hard
- [Phantom](https://modrinth.com/mod/phantom-addon): partial → easy
- [Grow Ahead](https://modrinth.com/mod/grow-ahead): partial → easy
- [Time Changer Updated](https://modrinth.com/mod/time-changer-updated): partial → easy
- [Loquat Madness](https://modrinth.com/mod/loquat-madness): hard → partial
- [Sherd Stories](https://modrinth.com/mod/sherd-stories): hard → partial
- [Bridge Egg](https://modrinth.com/mod/bridge-egg): partial → easy
- [invincibletimemanager](https://modrinth.com/mod/invincibletimemanager): partial → easy
- [Date Your Ponies](https://modrinth.com/mod/dyp): hard → partial
- [TeamSpeak HUD](https://modrinth.com/mod/teamspeak-hud): hard → easy
- [Kinestat](https://modrinth.com/mod/kinestat): partial → easy
- [World Browser](https://modrinth.com/mod/world-browser): hard → partial
- [Life-Incinerator](https://modrinth.com/mod/life-incinerator): partial → easy
- [tincraft reborn](https://modrinth.com/mod/tincraft-reborn): hard → partial
- [uberHardCraft](https://modrinth.com/mod/uberhardcraft): partial → easy
- [Shulker Stalker](https://modrinth.com/mod/shulkerstalker): partial → easy
- [PetMod](https://modrinth.com/mod/petmod): partial → easy
- [Trade School](https://modrinth.com/mod/tradeschool): hard → partial
- [MixinTweaks](https://modrinth.com/mod/mixin-tweaks): partial → easy
- [Blue...](https://modrinth.com/mod/blue...): hard → partial
- [Book Scroll](https://modrinth.com/mod/book-scroll-enc): partial → hard
- [TinyDebug](https://modrinth.com/mod/tinydebug): hard → partial
- [The World Has Achievements](https://modrinth.com/mod/the-world-has-achievements): partial → hard
- [Freecam (MoonVale)](https://modrinth.com/mod/freecam-moonvale): partial → hard
- [RTN`s PALM Auth](https://modrinth.com/mod/rtns-palm-auth): partial → easy
- [Multiple Dragon Eggs](https://modrinth.com/mod/multiple-dragon-eggs): partial → easy
- [Applied Smelting](https://modrinth.com/mod/appliedsmelting): partial → hard
- [Jabs Fixed World and UI](https://modrinth.com/mod/jabs-fixed-world-and-ui): hard → partial
- [Tea Paradise](https://modrinth.com/mod/tea-paradise): partial → hard
- [Blockspan](https://modrinth.com/mod/blockspan): partial → easy
- [Terracotta Carpets](https://modrinth.com/mod/terracotta-carpet): hard → easy
- [Intrinsic](https://modrinth.com/mod/intrinsic): partial → hard
- [Payback Tracker](https://modrinth.com/mod/payback-tracker): partial → easy
- [Omnixerio Building](https://modrinth.com/mod/omnixerio-building): hard → partial
- [Waste Not](https://modrinth.com/mod/waste-not): hard → partial
- [InspectMC](https://modrinth.com/mod/inspectmc): partial → easy
- [AI Bridge](https://modrinth.com/mod/ai-bridge): partial → error
- [Blocking](https://modrinth.com/mod/blocking): hard → easy
- [Rebased Numbers](https://modrinth.com/mod/rebased_numbers): partial → hard
- [NBT2Summon](https://modrinth.com/mod/nbt2summon): partial → easy
- [rewinding](https://modrinth.com/mod/rewinding): partial → easy
- [Pressurized Barrels](https://modrinth.com/mod/pressurized-barrel): partial → easy
- [mTLS](https://modrinth.com/mod/mtls): partial → hard
- [Assorted Gravity](https://modrinth.com/mod/assorted-gravity): hard → easy
- [Flap](https://modrinth.com/mod/flap): partial → easy
- [HappyLink](https://modrinth.com/mod/happylink): partial → hard
- [TabbyChat](https://modrinth.com/mod/tabbychat): hard → partial
- [Block Reader](https://modrinth.com/mod/block-reader): partial → easy
- [shiftism](https://modrinth.com/mod/shiftism): partial → easy
- [Joe's Explosives](https://modrinth.com/mod/joes-explosives): partial → easy
- [GhostBulb](https://modrinth.com/mod/ghostbulb): partial → hard
- [Etchrara](https://modrinth.com/mod/etchrara): partial → easy
- [Mob Ride](https://modrinth.com/mod/mob-ride): partial → easy
- [Glowing Friends](https://modrinth.com/mod/bob-glowing-friends): hard → partial
- [Tool Angel](https://modrinth.com/mod/toolangel): partial → hard
- [Suppressed](https://modrinth.com/mod/suppressed): hard → partial
- [Universal Voice Chat](https://modrinth.com/mod/uvc): hard → partial
- [MCCI Tweaks](https://modrinth.com/mod/mcci-tweaks): hard → partial
- [NotifReminder](https://modrinth.com/mod/notifreminder): hard → partial
- [Assorted Redstone](https://modrinth.com/mod/assorted-redstone): hard → partial
- [Structure Spread Tweaks](https://modrinth.com/mod/structure-spread-tweaks): partial → easy
- [Loomed Cushions](https://modrinth.com/mod/loomed-cushions): hard → partial
- [Inventory++](https://modrinth.com/mod/inventory): partial → hard
- [Mark & Ping: Team Waypoints](https://modrinth.com/mod/mark-and-ping): partial → easy
- [Potion Bread](https://modrinth.com/mod/potion-bread): partial → easy
- [Enchanted Book Filter](https://modrinth.com/mod/enchanted-book-filter): hard → easy
- [Attuned Anchors](https://modrinth.com/mod/attuned-anchors): partial → easy
- [Burgers](https://modrinth.com/mod/lordjaydasburgers): partial → easy
- [Sedq's Invisible Particle Exception](https://modrinth.com/mod/invis-particle-exception): partial → easy
- [Flight Window](https://modrinth.com/mod/flight-window): partial → easy
- [Not Enough Lapis](https://modrinth.com/mod/not-enough-lapis): hard → partial
- [Healing Wand and Scythe](https://modrinth.com/mod/healing-wand-and-scythe): partial → easy
- [Pocket Mansion](https://modrinth.com/mod/pocket-mansion): partial → easy
- [Advancement Guide](https://modrinth.com/mod/advancement-guide): partial → easy
- [JEI Groups](https://modrinth.com/mod/jei-groups): partial → easy
- [VoidStep](https://modrinth.com/mod/voidstep): partial → easy
- [Oxaze](https://modrinth.com/mod/oxaze): hard → partial
- [e4steam Friends](https://modrinth.com/mod/e4steam-friends): hard → easy
- [Death Item Chest](https://modrinth.com/mod/death-item-chest): partial → easy
- [Guess The Number](https://modrinth.com/mod/guess-the-number): partial → easy
- [MidiChat](https://modrinth.com/mod/midichat): partial → easy
- [SwearFilter](https://modrinth.com/mod/swearfilter): partial → easy
- [The Chroma Grove](https://modrinth.com/mod/the-chroma-grove): hard → partial
- [Machine Metrics](https://modrinth.com/mod/machine-metrics): partial → easy
- [Simulated Apothic Spawners](https://modrinth.com/mod/simulated-apothic-spawners): hard → partial
- [UltraEnchante](https://modrinth.com/mod/ultraenchante): partial → easy
- [Charm Of Sealing](https://modrinth.com/mod/charm-of-sealing): partial → easy
- [MySkin](https://modrinth.com/mod/myskin): partial → easy
- [Command Macros Wheel](https://modrinth.com/mod/command-macros-wheel): partial → easy
- [NetMusic:CD Preview](https://modrinth.com/mod/netmusiccd-preview): partial → easy
- [Color Server Name](https://modrinth.com/mod/color-server-name): partial → easy
- [Gravity Core](https://modrinth.com/mod/gravity-core): partial → easy
- [PPL PYKA](https://modrinth.com/mod/ppl-pyka): hard → partial
- [The Start Mod](https://modrinth.com/mod/the-start-mod): hard → partial
- [Training Dummy](https://modrinth.com/mod/trainingdummy): hard → partial
- [Hunters VS Runners](https://modrinth.com/mod/hunters-vs-runners): partial → easy
- [Brace For Impact](https://modrinth.com/mod/brace-for-impact): partial → easy
- [Magic Library](https://modrinth.com/mod/magic-library): partial → easy
- [Milkable Ghast](https://modrinth.com/mod/milkable-ghast): partial → easy
- [Smart Inventory](https://modrinth.com/mod/smart-inventory): partial → hard
- [Peakagens](https://modrinth.com/mod/peakagens): partial → hard
- [Baston's Tweaks](https://modrinth.com/mod/bastons-tweaks): partial → easy
- [Mellifera](https://modrinth.com/mod/mellifera): partial → hard
- [Smart Toggles](https://modrinth.com/mod/smarttoggles): partial → easy
- [Soft Curtains](https://modrinth.com/mod/soft-curtains): partial → easy
- [Sighte Addons](https://modrinth.com/mod/sighteaddons): partial → hard
- [Controllable Death Penalty(可控的死亡惩罚) - CDP](https://modrinth.com/mod/controllable-death-penalty-cdp): partial → easy
- [Chest Shield](https://modrinth.com/mod/chest-shield): partial → easy
- [Waypoints Vanillafied](https://modrinth.com/mod/waypoints-vanillafied): hard → partial
- [Cart Indicator](https://modrinth.com/mod/cart-indicator): partial → easy
- [Zero Inmunity](https://modrinth.com/mod/zero-inmunity): partial → easy
- [SimpleRewind](https://modrinth.com/mod/simplerewind): hard → easy
- [Mithras Marvelous Mod](https://modrinth.com/mod/mithras-marvelous-mod): partial → easy
- [chestify+](https://modrinth.com/mod/chestify-plus): hard → easy
- [Chat Plus](https://modrinth.com/mod/chat-plus-itznoob): hard → easy
- [Bird's Backpacks](https://modrinth.com/mod/birds-backpacks): hard → partial
- [Let Me Change My Game Rules!](https://modrinth.com/mod/letmechangemygamerules): hard → partial
- [StructSaver](https://modrinth.com/mod/structsaver): partial → easy
- [Simply Recipes](https://modrinth.com/mod/simply-recipes): partial → easy
- [Redstone Hopper](https://modrinth.com/mod/redstone-hopper): partial → easy
- [FluentUI-MC](https://modrinth.com/mod/fluentui-mc): partial → easy
- [Many Boats](https://modrinth.com/mod/many-boats): partial → easy
- [Bundle Expansion](https://modrinth.com/mod/bundle-expansion): partial → easy
- [Ender Tools](https://modrinth.com/mod/ender-tools): partial → easy
- [F3 Editor](https://modrinth.com/mod/f3-editor): hard → partial
- [Dynamic Chests](https://modrinth.com/mod/dynamic-chests): hard → partial
- [Memory Album](https://modrinth.com/mod/memoryalbum): partial → easy
- [Flight Potions](https://modrinth.com/mod/flight-potions): partial → hard
- [AE Dynamics](https://modrinth.com/mod/ae-dynamics): partial → hard
- [Crystal Components](https://modrinth.com/mod/crystal-components): hard → partial
- [Visible Librarian Trades](https://modrinth.com/mod/visible-librarian-trades): hard → partial
- [More Frogs in Buckets](https://modrinth.com/mod/more-frogs-in-buckets): partial → easy
- [Radium Scoreboard Spoofer](https://modrinth.com/mod/radium-scoreboard-spoofer): partial → hard
- [LD Particles](https://modrinth.com/mod/ld-particles): hard → partial
- [Horse Racer](https://modrinth.com/mod/horse-racer): partial → easy
- [Protoncracker Engine](https://modrinth.com/mod/protoncracker-engine): partial → hard
- [fast barriers](https://modrinth.com/mod/fast-barriers): partial → easy
- [SealyMod](https://modrinth.com/mod/sealymod): partial → easy
- [Soft Canopy](https://modrinth.com/mod/soft-canopy): hard → easy
- [Copper Golems: Mend ’Em & Send ’Em](https://modrinth.com/mod/copper-golems-mend-em-send-em): hard → partial
- [Ube's Matcha](https://modrinth.com/mod/ubes-matcha): partial → easy
- [Chaos Size](https://modrinth.com/mod/chaos-size): partial → hard
- [RMC Server Mod](https://modrinth.com/mod/rmc-server-mod): hard → partial
- [GG Aura](https://modrinth.com/mod/gg-aura): partial → hard
- [Extra Enchantry](https://modrinth.com/mod/extra-enchantry): hard → partial
- [EnchView](https://modrinth.com/mod/enchview): partial → hard
- [Uranium Age](https://modrinth.com/mod/uranium-age): partial → easy
- [SOI (Splash Of Ideas)](https://modrinth.com/mod/soi-splash-of-ideas): hard → partial
- [Bedrock Variants](https://modrinth.com/mod/bedrock-variants): partial → easy
- [Biome Grid Viewer](https://modrinth.com/mod/bgv): partial → hard
- [Netherless](https://modrinth.com/mod/netherless): partial → easy
- [Hyper Mace](https://modrinth.com/mod/hyper-mace): hard → easy
- [Additional Netherite Armors](https://modrinth.com/mod/additionalnetheritearmors): partial → easy
- [SoundHandler](https://modrinth.com/mod/soundhandler): partial → easy
- [AltCraft](https://modrinth.com/mod/altcraft): hard → partial
- [EquipMisc](https://modrinth.com/mod/equipmisc): hard → partial
- [Inventory Manager](https://modrinth.com/mod/johnseagull-inventory-manager): hard → partial
- [Galgochim](https://modrinth.com/mod/galgochim): partial → easy
- [MCrates](https://modrinth.com/mod/mcrates): hard → easy
- [Echoes Beneath](https://modrinth.com/mod/echoes-beneath): partial → easy
- [Extra Potions](https://modrinth.com/mod/extra-potions): partial → hard
- [BlockReplacer](https://modrinth.com/mod/blockreplacer-demiboss): partial → easy
- [Commandblock commands](https://modrinth.com/mod/commandblock-commands): partial → easy
- [Enchanted UI](https://modrinth.com/mod/enchanted-ui): hard → partial
- [Pause Please](https://modrinth.com/mod/pause-please): hard → easy
- [Mr. Manus](https://modrinth.com/mod/manus-test): partial → easy
- [Genie Lamp Unofficial  port](https://modrinth.com/mod/genie-lamp-1.21.1-neoforge-port): hard → easy
- [Paper Patterns](https://modrinth.com/mod/paper-patterns): partial → easy
- [Jons Music Mod!](https://modrinth.com/mod/jons-minecraft-music-mod): hard → easy
- [Ghost Block Measure](https://modrinth.com/mod/ghost-block-measure): partial → easy
- [WorldVault](https://modrinth.com/mod/worldvault): hard → partial
- [Colored Obsidian Plus](https://modrinth.com/mod/colored-obsidian-plus): hard → partial
- [Brewing Extension](https://modrinth.com/mod/brewing-extension): easy → hard
- [Checkbox](https://modrinth.com/mod/checkbox): hard → easy
- [Ravenfart](https://modrinth.com/mod/ravenfart): partial → hard
- [Ghast Glide](https://modrinth.com/mod/ghast-glide): partial → hard
- [Dawnless Core](https://modrinth.com/mod/dawnless-core): partial → easy
- [Material Preparer](https://modrinth.com/mod/material-preparer): hard → partial
- [Paxton's Stuff](https://modrinth.com/mod/paxtons-stuff): partial → hard
- [Rat Cheese Helper](https://modrinth.com/mod/rat-cheese-helper): partial → easy
- [Dziobakowsky Pack - Ores](https://modrinth.com/mod/dziobakowsky-pack-ores): hard → partial
- [Mysli](https://modrinth.com/mod/mysli): partial → hard
- [sdl-input](https://modrinth.com/mod/sdl-input): partial → easy
- [Border Cull](https://modrinth.com/mod/border-cull): partial → easy
- [Reassurance Bucket](https://modrinth.com/mod/reassurance-bucket): hard → partial
- [Lefty, I am not (LIAN)](https://modrinth.com/mod/lefty-i-am-not.-lian): hard → easy
- [Slime Chunk Manager](https://modrinth.com/mod/slimechunkmanager): partial → easy
- [GBM](https://modrinth.com/mod/gbm): partial → hard
- [Simple Hoe Paxel](https://modrinth.com/mod/hoe-paxel): partial → easy
- [Tater](https://modrinth.com/mod/tater): hard → easy
- [Enchant Sight](https://modrinth.com/mod/enchant-sight): partial → easy
- [Simple Web Shooter](https://modrinth.com/mod/simple-web-shooter): easy → hard
- [CxvqoIgnore](https://modrinth.com/mod/cxvqoignore): partial → easy
- [Zap's Enhanced HUD Utilities](https://modrinth.com/mod/zehu): partial → easy
- [LazyBaller](https://modrinth.com/mod/lazyballer): easy → hard
- [Out of my Way](https://modrinth.com/mod/out-of-my-way): partial → easy
- [67 Mod](https://modrinth.com/mod/mod-67): partial → hard
- [LiveVillages](https://modrinth.com/mod/livevillages): partial → easy
- [Optimal Enchantments](https://modrinth.com/mod/optimal-enchantments): partial → easy
- [InfectCraft](https://modrinth.com/mod/infectcraft): partial → hard
- [Improved Item Pickups](https://modrinth.com/mod/improved-item-pickups): partial → easy
- [The OverWiki](https://modrinth.com/mod/the-overwiki): partial → hard
- [Armor Hues](https://modrinth.com/mod/armor-hues): partial → easy
- [Reductive](https://modrinth.com/mod/reductive): hard → partial
- [Settings Hotkey](https://modrinth.com/mod/settings-hotkey): partial → easy
- [Sniffer's Dandelions](https://modrinth.com/mod/sniffers-dandelions): partial → easy
- [Pat Potion](https://modrinth.com/mod/pat-potion): partial → hard
- [NULLPOINTER HORROR](https://modrinth.com/mod/nullpointer-horror): hard → partial
- [Simulation Breach](https://modrinth.com/mod/simulation-breach): partial → easy
- [Configurable Reconnect](https://modrinth.com/mod/configurable-reconnect): hard → partial
- [SSCapezz](https://modrinth.com/mod/sscapezz): hard → partial
- [Overlay Stats (Original)](https://modrinth.com/mod/overlay-stats): easy → hard
- [Potato Bread](https://modrinth.com/mod/potato-bread): partial → easy
- [Jellow's Extra Hearts](https://modrinth.com/mod/jellowsextrahearts): hard → easy
- [Dougie's Skin Layer Animator](https://modrinth.com/mod/skinmod): partial → easy
- [Chicken Chest [Fabric]](https://modrinth.com/mod/chicken-chest-fabric): hard → easy
- [VoxelFX](https://modrinth.com/mod/voxelfx): partial → easy
- [no mouse reset](https://modrinth.com/mod/no-mouse-reset): hard → easy
- [One More Dungeon](https://modrinth.com/mod/one-more-dungeon): partial → hard
- [Mattock](https://modrinth.com/mod/mattock-bayhasoft_mc): partial → easy
- [Ink and Quill](https://modrinth.com/mod/ink-and-quill): partial → easy
- [Trapdoor Helper](https://modrinth.com/mod/trapdoor-helper): partial → hard
- [Vanilla Helper](https://modrinth.com/mod/vanilla-helper): easy → hard
- [ChatTranslator](https://modrinth.com/mod/chattranslator-hushfox): partial → hard
- [Medieval Progression](https://modrinth.com/mod/medieval-progression): partial → easy
- [MINONWERE](https://modrinth.com/mod/minonwere): easy → partial
- [SecureChatUpdated](https://modrinth.com/mod/securechatupdated): partial → easy
- [Sword Displays](https://modrinth.com/mod/sword-displays): easy → partial
- [Polychrome](https://modrinth.com/mod/polychrome-terrxrize): partial → hard
- [Strange weapons](https://modrinth.com/mod/strange-weapons): hard → partial
- [Better Turtle](https://modrinth.com/mod/better-turtle): partial → easy
- [FriendChat](https://modrinth.com/mod/friendchat): partial → hard
- [Big Tooltip Window](https://modrinth.com/mod/big-tooltip-window): partial → easy
- [Amethyst Mod](https://modrinth.com/mod/amethyst-mod): partial → easy
- [好吃到爆 Tasty TNT](https://modrinth.com/mod/tasty-tnt): partial → easy
- [EMF - Elements More Features](https://modrinth.com/mod/emf-elements-more-features): partial → hard
- [Enchant Craft](https://modrinth.com/mod/enchant-craft): partial → easy
- [Another Dynamics](https://modrinth.com/mod/another-dynamics): partial → hard
- [Book Save Confirmation](https://modrinth.com/mod/book-save-confirmation): hard → partial
- [Player Item Descriptions](https://modrinth.com/mod/player-item-descriptions): partial → easy
- [Strange Needles](https://modrinth.com/mod/strange-needles): partial → easy
- [Bottomless Ocean mod](https://modrinth.com/mod/bottomless-ocean-mod): partial → hard
- [Sunflower](https://modrinth.com/mod/sunflower-_eeast): partial → hard
- [The Electric Skeleton](https://modrinth.com/mod/the-electric-skeleton): partial → easy
- [quit troll](https://modrinth.com/mod/quit-troll): partial → easy
- [Journaling](https://modrinth.com/mod/journaling): hard → partial
- [DiamondChat](https://modrinth.com/mod/diamondchat): partial → hard
- [Chat Helper](https://modrinth.com/mod/chat-helper): partial → easy
- [Simpa Mod](https://modrinth.com/mod/simpa-mod): partial → easy
- [Skyblock: End Expansion](https://modrinth.com/mod/sbex): hard → partial
- [One Time Crafting](https://modrinth.com/mod/one-time-crafting): partial → easy
- [Ice Cream Plus](https://modrinth.com/mod/ice-cream-plus): partial → easy
- [Pretty Tooltips](https://modrinth.com/mod/pretty-tooltips): partial → easy
- [Both Hands at a Time](https://modrinth.com/mod/bothhandsatatime): hard → partial
- [SleepysHammers](https://modrinth.com/mod/sleepyshammers): partial → easy
- [ScreenTime](https://modrinth.com/mod/screentime): hard → easy
- [BetraWarp: Compass](https://modrinth.com/mod/betrawarp-compass): partial → easy
- [Copper Era](https://modrinth.com/mod/copper-era): partial → easy
- [Rummage](https://modrinth.com/mod/rummage): partial → easy
- [Colorful Glowsticks](https://modrinth.com/mod/colorful-glowsticks): partial → easy
- [Randomizer Block](https://modrinth.com/mod/randomizer-block): hard → easy
- [AreaX](https://modrinth.com/mod/areax): partial → easy
- [Kolored](https://modrinth.com/mod/kolored): hard → partial
- [Lightbox](https://modrinth.com/mod/lightbox): hard → partial
- [TrashCan Utilities](https://modrinth.com/mod/trashcan-utilities): partial → easy
- [Bone Meal Sieve](https://modrinth.com/mod/bone-meal-sieve): partial → easy
- [Precise Cushion Placement](https://modrinth.com/mod/precise-cushion-placement): partial → easy
- [StepTrack](https://modrinth.com/mod/step-track): partial → easy
- [Random Items](https://modrinth.com/mod/randomitems): partial → easy
- [Weirdo-Mod](https://modrinth.com/mod/weirdo-mod): hard → partial
- [DoomLikeDungeons](https://modrinth.com/mod/doomlikedungeons): hard → partial
- [InfiniteSugarCane](https://modrinth.com/mod/infinitesugarcane): partial → easy
- [Scotopic: A Darkness Mod](https://modrinth.com/mod/scotopic): partial → hard
- [Drank](https://modrinth.com/mod/drank): partial → easy
- [Pinkgold](https://modrinth.com/mod/pinkgold): partial → easy
- [Deep Remnants](https://modrinth.com/mod/deep-remnants): partial → easy
- [Villager Deeds](https://modrinth.com/mod/villager-deeds): hard → partial
- [Trashy deltarune mod](https://modrinth.com/mod/trashy-deltarune-mod): hard → partial
- [Fast Sneak](https://modrinth.com/mod/fast-sneak): partial → easy
- [Show Item](https://modrinth.com/mod/sophie-show-item): partial → easy
- [Golden Frontier](https://modrinth.com/mod/golden-frontier): easy → hard
- [Mono Jukebox](https://modrinth.com/mod/mono-jukebox): hard → partial
- [Blocklets](https://modrinth.com/mod/blocklets): partial → easy
- [Open Book On Last Page](https://modrinth.com/mod/open-book-on-last-page): hard → easy
- [Solarbound](https://modrinth.com/mod/solarbound): partial → easy
- [Escortation MC](https://modrinth.com/mod/escortation-mc): hard → partial
- [MyHardcore](https://modrinth.com/mod/myhardcore): partial → easy
- [StarStruck](https://modrinth.com/mod/starstruck): partial → easy
- [Dyed Wood](https://modrinth.com/mod/dyedwood): partial → easy
- [vanilias](https://modrinth.com/mod/vanilias): partial → hard
- [Sandstone Furnace](https://modrinth.com/mod/sandstone-furnace): partial → easy
- [Pointy](https://modrinth.com/mod/pointy): partial → easy
- [AnkiCraft](https://modrinth.com/mod/ankicraft): hard → easy
- [Bossborn](https://modrinth.com/mod/bossborn): partial → easy
- [Chemicraft](https://modrinth.com/mod/che-mi-craft): hard → partial
- [One Item](https://modrinth.com/mod/plasmapuffs-one-item): partial → hard
- [Glass Cannon Armor](https://modrinth.com/mod/glass-cannon-armor): partial → easy
- [Artisan-Awakening](https://modrinth.com/mod/artisan-awakening): partial → easy
- [More than blocks](https://modrinth.com/mod/more-than-blocks): partial → easy
- [Gremlib](https://modrinth.com/mod/gremlib): hard → partial
- [Kuudra Block Appearance](https://modrinth.com/mod/kuudra-block-appearance): partial → hard
- [Mount Opacity](https://modrinth.com/mod/mount-opacity): hard → partial
- [Poisonous Creeper Milk](https://modrinth.com/mod/poisonous-creeper-milk): partial → easy
- [Player Search Reborn](https://modrinth.com/mod/player-search-reborn): partial → easy
- [Moldovan Foods](https://modrinth.com/mod/moldovan-foods): partial → easy
- [Ural Mod](https://modrinth.com/mod/ural-mod): hard → partial
- [Better AE Cables](https://modrinth.com/mod/better-ae-cables): partial → easy
- [SYLA (Staining Your Life Away)](https://modrinth.com/mod/syla-staining-your-life-away): hard → partial
- [Trusted Links](https://modrinth.com/mod/trusted-links): easy → hard
- [NoDebugCheat](https://modrinth.com/mod/nodebugcheat): partial → easy
- [Hardcore Death Indicator](https://modrinth.com/mod/hcdeath): partial → easy
- [consistentmenu](https://modrinth.com/mod/consistentmenu): hard → partial
- [Cloak and Mischief](https://modrinth.com/mod/cloak-and-mischief): hard → easy
- [Random Cozy Musics](https://modrinth.com/mod/random-cozy-musics): partial → easy
- [Utils Swap](https://modrinth.com/mod/utils-swap-axi_): partial → easy
- [Player Tasks](https://modrinth.com/mod/player-tasks): partial → hard
- [No Inventory Facility](https://modrinth.com/mod/no-inventory-facility): hard → partial
- [InstantTeleport](https://modrinth.com/mod/instantteleport): partial → easy
- [Hotbar Tooltip](https://modrinth.com/mod/hotbar-tooltip): partial → easy
- [Wintery's Dynamic Damage](https://modrinth.com/mod/winterys-dynamic-damage): partial → hard
- [Leberkassemmel](https://modrinth.com/mod/leberkassemmel): partial → easy
- [Noob Warrior](https://modrinth.com/mod/noob-warrior): easy → hard
- [Transdimensional](https://modrinth.com/mod/transdimensional): hard → partial
- [Moku Lightweight ARPG](https://modrinth.com/mod/moku-lightweight-arpg): partial → easy
- [ViolaSMP Satchel Tooltip](https://modrinth.com/mod/violasmp-satchel-tooltip): partial → easy
- [Void Backpack](https://modrinth.com/mod/void-backpack): partial → easy
- [Blush & Bovine](https://modrinth.com/mod/blush-bovine): hard → easy
- [Hide friends button](https://modrinth.com/mod/hide-friends-button): hard → partial
- [Gear Comparer](https://modrinth.com/mod/gear-comparer): partial → easy
- [FellSakura's More Apple](https://modrinth.com/mod/fellsakuras-more-apple): partial → easy
- [Pure Netherite](https://modrinth.com/mod/pure-netherite): partial → easy
- [Nidalib](https://modrinth.com/mod/nidalib): partial → easy
- [Better bats](https://modrinth.com/mod/better_bats): partial → easy
- [Creative Essential](https://modrinth.com/mod/creative-essential): hard → partial
- [Lyra](https://modrinth.com/mod/lyra): partial → easy
- [songs-of-threekingdoms](https://modrinth.com/mod/songs-of-threekingdoms): hard → partial
- [Cow Destroyer](https://modrinth.com/mod/cow-destroyer): partial → easy
- [Forceload Tools](https://modrinth.com/mod/forceload-tools): partial → easy
- [Magic Wooden Barrel](https://modrinth.com/mod/magic-wooden-barrel): partial → easy
- [IJM's Reinforced Blocks](https://modrinth.com/mod/ijm-reinforced-blocks): partial → easy
- [Playfront](https://modrinth.com/mod/playfront): hard → easy
- [LegitiLib](https://modrinth.com/mod/legitilib): partial → easy
- [Funny! Modelified](https://modrinth.com/mod/funny-modelified): hard → partial
- [Auxilio](https://modrinth.com/mod/auxilio): easy → hard
- [HLTBO](https://modrinth.com/mod/hltbo): hard → partial
- [Linus Addons](https://modrinth.com/mod/linus-addons): partial → hard
- [Productive Cows](https://modrinth.com/mod/productive-cows): hard → partial
- [Tums](https://modrinth.com/mod/tums): easy → partial
- [BrickByBRICK TAB-Complete](https://modrinth.com/mod/brickbybrick-tab-complete): partial → easy
- [My Melody & Melorite](https://modrinth.com/mod/my-melody-melorite): partial → easy
- [ForART](https://modrinth.com/mod/forart): partial → easy
- [Particle Party](https://modrinth.com/mod/particle-party): partial → easy
- [Resonant Weaponry](https://modrinth.com/mod/resonant-weaponry): partial → easy
- [Redwood Forests](https://modrinth.com/mod/redwood-forests): hard → partial
- [Old School Levels](https://modrinth.com/mod/old-school-levels): partial → easy
- [Game Sync](https://modrinth.com/mod/game-sync): partial → easy
- [OMW's Almanac](https://modrinth.com/mod/omws-almanac): partial → easy
- [Wahsso's Rucks](https://modrinth.com/mod/wahssos-rucks): partial → easy
- [NdRz's weapons](https://modrinth.com/mod/ndrzs-weapons): partial → easy
- [Eternal Rage](https://modrinth.com/mod/blegh): hard → partial
- [Hard++](https://modrinth.com/mod/hardplusplus): partial → easy
- [Vertical Slabs Mod](https://modrinth.com/mod/vertical-slabs-mod): partial → easy
- [Bouncy Ball Mod](https://modrinth.com/mod/bouncy-ball-mod): partial → easy
- [DYLA (Dyeing Your Life Away)](https://modrinth.com/mod/dyla-dyeing-your-life-away): hard → partial
- [Nubert block](https://modrinth.com/mod/nubert-block): hard → partial
- [Woodcutter Block](https://modrinth.com/mod/woodcutter-block): hard → partial
- [IkkatsuResourcePackKun](https://modrinth.com/mod/ikkatsuresoursepackkun): partial → easy
- [OmniTweaks](https://modrinth.com/mod/omnitweaks): partial → easy
- [ModpackUtils Continued](https://modrinth.com/mod/mutilsc): hard → easy
- [Ntfy Notify](https://modrinth.com/mod/ntfy-notify): partial → easy
- [Potion Processing](https://modrinth.com/mod/potion-processing): partial → hard
- [ruby craft](https://modrinth.com/mod/ruby-craft-satiar821): partial → easy
- [Spooktacular](https://modrinth.com/mod/spooktacular): hard → easy
- [Jeweled stone](https://modrinth.com/mod/jeweled-stone): partial → easy
- [Shark Servers](https://modrinth.com/mod/shark-servers): partial → hard
- [Sponge Invasion](https://modrinth.com/mod/sponge-invasion): partial → easy
- [Viewer's Nonsense](https://modrinth.com/mod/viewers-nonsense): hard → partial
- [FilesNJS](https://modrinth.com/mod/files-njs): partial → easy
- [plead.fm](https://modrinth.com/mod/plead.fm): partial → easy
- [Dye Ore Transmuter](https://modrinth.com/mod/dye-ore-transmuter): partial → easy
- [Potion of Flight](https://modrinth.com/mod/potionofflight): partial → hard
- [Sam & Sophia: The Mod](https://modrinth.com/mod/sam-and-sophia): hard → partial
- [Selective Entity Removal (unofficial port)](https://modrinth.com/mod/selective-entity-removal-unofficial-port): partial → easy
- [Modpackpack](https://modrinth.com/mod/modpackpack): hard → easy
- [MoreBows](https://modrinth.com/mod/morebows): partial → easy
- [Crafting Tunes](https://modrinth.com/mod/crafting-tunes): hard → easy
- [Beds, but Endgame](https://modrinth.com/mod/beds-but-endgame): partial → easy
- [Hunters log](https://modrinth.com/mod/hunters-log): partial → hard
- [Zelda Rebound](https://modrinth.com/mod/zelda-rebound): hard → partial
- [Observer](https://modrinth.com/mod/hoppou-observer): partial → hard
- [minifigures](https://modrinth.com/mod/minifigures): hard → easy
- [Riverside Mini: Wooden Trims](https://modrinth.com/mod/riverside-mini-wooden-trims): hard → partial
- [Villager Auto Trade Reroll Fix](https://modrinth.com/mod/villager-auto-trade-reroll-fix): partial → easy
- [363changelog](https://modrinth.com/mod/363changelog): partial → hard
- [Essor - Revamped](https://modrinth.com/mod/essor-revamped): hard → partial
- [Dimensional Traders](https://modrinth.com/mod/dimensional-traders): hard → partial
- [Spy's Combat](https://modrinth.com/mod/spys-combat): hard → partial
- [Landgrab](https://modrinth.com/mod/landgrab): hard → partial
- [The GREAT GREEN Gaster!](https://modrinth.com/mod/the-greet-gaster): partial → easy
- [Added support for collapsible creative tabs](https://modrinth.com/mod/added-support-for-collapsible-creative-tabs): hard → partial
- [Isograph](https://modrinth.com/mod/isograph): partial → easy
- [Starquest](https://modrinth.com/mod/starquest): hard → easy
- [Totes](https://modrinth.com/mod/totes): partial → easy
- [Unobstructive View](https://modrinth.com/mod/unobstructive-view): partial → hard
- [Houblonneux](https://modrinth.com/mod/houblonneux): hard → partial
- [Soul Tether](https://modrinth.com/mod/soultether): hard → easy
- [Kossman's Renewable Lava](https://modrinth.com/mod/kossmans-renewable-lava): partial → easy
- [SkyblockBlue](https://modrinth.com/mod/skyblockblue): partial → hard
- [Dwok's Capture the Flag Utilites](https://modrinth.com/mod/dwoks-capture-the-flag-utilites): hard → partial
- [ZundamonMod](https://modrinth.com/mod/zundamonmod): partial → easy
- [Copper Fix](https://modrinth.com/mod/copper-fix): partial → easy
- [Spy's Core](https://modrinth.com/mod/spys-core): hard → partial
- [AFKPlus](https://modrinth.com/mod/afkplus-thewiseone10): partial → easy
- [Breaching Charge](https://modrinth.com/mod/breaching-charge): hard → easy
- [RokxClient](https://modrinth.com/mod/rokxclient): partial → hard
- [Apple Pie!](https://modrinth.com/mod/apple-pie): partial → easy
- [copper furnaces](https://modrinth.com/mod/copper-furnaces): partial → hard
- [MoreContact](https://modrinth.com/mod/morecontact): partial → easy
- [Builder's Toolkit](https://modrinth.com/mod/builderstoolkit): hard → partial
- [BoxDeco](https://modrinth.com/mod/boxdeco): partial → easy
- [Tab Extractor](https://modrinth.com/mod/tab-extractor): partial → easy
- [OverWind](https://modrinth.com/mod/overwind): hard → easy
- [Crates Mod](https://modrinth.com/mod/crates-mod): hard → partial
- [Dynamic Kabegami](https://modrinth.com/mod/dynamic-kabegami): hard → partial
- [Color Extension](https://modrinth.com/mod/color-extension): partial → easy
- [Woasts](https://modrinth.com/mod/woasts): partial → easy
- [Voice Ramp](https://modrinth.com/mod/voice-ramp): hard → easy
- [Mia's XPerience XPanded](https://modrinth.com/mod/xperience-xpanded): partial → hard
- [Fungal Footing](https://modrinth.com/mod/fungal-footing): hard → partial
- [Blocks explode when broken](https://modrinth.com/mod/blocks-explode-when-broken): partial → easy
- [Keep Inventory Humbled](https://modrinth.com/mod/mod-faeflufkrist): partial → easy
- [Redstone Battery](https://modrinth.com/mod/redstone-battery): hard → easy
- [KrakowCraft](https://modrinth.com/mod/krakowcraft): partial → easy
- [Not Just For Decor](https://modrinth.com/mod/not-just-for-decor): partial → easy
- [Tessel](https://modrinth.com/mod/tessel): hard → partial
- [BackWeapons](https://modrinth.com/mod/backweapons): hard → easy
- [TradeAutomat](https://modrinth.com/mod/tradeautomat): partial → easy
- [Happy Day!](https://modrinth.com/mod/happy-day): hard → partial
- [Money Tracker - MysticMC](https://modrinth.com/mod/money-tracker-mysticmc): partial → hard
- [MinecartRevolution](https://modrinth.com/mod/minecartrevolution): hard → partial
- [HyrstraItems](https://modrinth.com/mod/hyrstraitems): hard → easy
- [Lava Fried Chicken](https://modrinth.com/mod/lava-fried-chicken): hard → partial
- [libsalad](https://modrinth.com/mod/libsalad): hard → partial
- [Spy's Fishing](https://modrinth.com/mod/spys-fishing): hard → easy
- [Dialog Clicker](https://modrinth.com/mod/dialogclicker): hard → partial
- [Shift Preview](https://modrinth.com/mod/shift-preview): partial → hard
- [Did you know?](https://modrinth.com/mod/did-you-know): partial → easy
- [More Potions](https://modrinth.com/mod/more-potions-fliofluigi): partial → hard
- [More PvP items](https://modrinth.com/mod/more-pvp-items): hard → easy
- [Emerald Gear](https://modrinth.com/mod/emerald-gear-_jpbs0904): partial → easy
- [Rockified](https://modrinth.com/mod/rockified): partial → easy
- [Disenchanted](https://modrinth.com/mod/disenchanted): hard → easy
- [CNDL_chat-plus](https://modrinth.com/mod/cndl_chat-plus): partial → hard
- [MCSTRAY](https://modrinth.com/mod/mcstray): hard → partial
- [Quality Bonery](https://modrinth.com/mod/quality-bonery): partial → easy
- [EatingRuby](https://modrinth.com/mod/eatingruby): partial → easy
- [GuiLogger](https://modrinth.com/mod/guilogger): partial → hard
- [Super Storage](https://modrinth.com/mod/super-storage): hard → easy
- [Spy's Mining](https://modrinth.com/mod/spys-mining): hard → easy
- [Paper Labels](https://modrinth.com/mod/paper-labels): partial → easy
- [Butter Fly](https://modrinth.com/mod/butter-fly): hard → partial
- [BetterInvis](https://modrinth.com/mod/betterinvis): hard → partial
- [MintyIRL Planets](https://modrinth.com/mod/mintyirl-planets): partial → hard
- [Recipe Remainders](https://modrinth.com/mod/recipe-remainders): hard → partial
- [Muddy Farmland](https://modrinth.com/mod/muddy-farmland): partial → easy
- [Friendly Creeper](https://modrinth.com/mod/friendly-creeper-akbaqer): hard → partial
- [Better Fishing](https://modrinth.com/mod/better-fishing-gospi): hard → partial
- [Custom Outlines](https://modrinth.com/mod/custom-outlines): partial → hard
- [Spy's Foraging](https://modrinth.com/mod/spys-foraging): hard → partial
- [Sandpaper API](https://modrinth.com/mod/snadpaper-api): hard → partial
- [Real Life Seasons](https://modrinth.com/mod/real-life-seasons): partial → easy
- [Time Controller Key](https://modrinth.com/mod/time-controller-key): hard → partial
- [Spy's Farming](https://modrinth.com/mod/spys-farming): hard → partial
- [Industrial Elixir Energy Convert](https://modrinth.com/mod/industrial-elixir-energy-convert): partial → easy
- [Blueprint HUD](https://modrinth.com/mod/blueprinthud): hard → easy
- [Returning Compasses](https://modrinth.com/mod/returning-compasses): partial → easy
- [Csone Mod](https://modrinth.com/mod/csone-mod): partial → hard

Unknown classes across all mods: 330413 before, 243416 after (95839 fewer).

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.server.level.ServerPlayer` | 1550 | `isPassenger` (110), `getData` (103), `giveExperiencePoints` (99), `isInWater` (96), `pick` (95), `resetFallDistance` (95) |
| `net.minecraft.client.Minecraft` | 1244 | `getBlockEntityRenderDispatcher` (105), `hasAltDown` (99), `renderBuffers` (99), `getLastInputType` (94), `getLevelSource` (88), `getShaderManager` (88) |
| `net.minecraft.world.level.Level` | 1168 | `<init>` (116), `isBrightOutside` (116), `blockEvent` (90), `isRainingAt` (88), `getDefaultClockTime` (87), `isOutsideBuildHeight` (86) |
| `net.minecraft.server.level.ServerLevel` | 1094 | `getHeightmapPos` (108), `getPlayers` (98), `mayInteract` (94), `hasChunk` (77), `isOutsideBuildHeight` (70), `isRainingAt` (68) |
| `net.minecraft.server.MinecraftServer` | 970 | `services` (118), `isSingleplayer` (104), `getResourceManager` (96), `getScoreboard` (84), `getDataStorage` (81), `schedule` (70) |
| `net.minecraft.world.entity.player.Inventory` | 803 | `removeItem` (109), `getFreeSlot` (106), `getSelectionSize` (97), `isHotbarSlot` (92), `clearContent` (85), `removeFromSelected` (73) |
| `net.minecraft.world.entity.EntityType` | 756 | `getDimensions` (98), `loadEntityRecursive` (90), `PLAYER` (84), `getDefaultLootTable` (79), `LIGHTNING_BOLT` (73), `ZOMBIE` (59) |
| `net.minecraft.world.item.Item` | 748 | `BASE_ATTACK_DAMAGE_ID` (115), `BASE_ATTACK_SPEED_ID` (100), `onCraftedBy` (95), `hurtEnemy` (83), `releaseUsing` (63), `CODEC` (57) |
| `net.minecraft.client.renderer.rendertype.RenderTypes` | 684 | `translucentMovingBlock` (101), `debugQuads` (91), `text` (89), `cutoutMovingBlock` (80), `solidMovingBlock` (66), `outline` (49) |
| `net.minecraft.world.entity.Mob` | 616 | `checkMobSpawnRules` (97), `getLookControl` (84), `setItemSlot` (82), `discard` (78), `getBbHeight` (77), `snapTo` (75) |
| `net.minecraft.world.item.enchantment.EnchantmentHelper` | 592 | `has` (121), `updateEnchantments` (96), `setEnchantments` (86), `doPostAttackEffects` (84), `getEnchantmentLevel` (81), `modifyDamage` (71) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 570 | `setRemoteSlot` (94), `getRedstoneSignalFromContainer` (90), `findSlot` (86), `getRedstoneSignalFromBlockEntity` (77), `canTakeItemForPickAll` (60), `getType` (57) |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 477 | `getListedOnlinePlayers` (87), `enabledFeatures` (70), `getSuggestionsProvider` (69), `getAdvancements` (56), `getCommands` (48), `commandSuggestions` (39) |
| `net.minecraft.world.level.block.entity.BlockEntity` | 473 | `saveWithoutMetadata` (102), `getUpdateTag` (71), `loadStatic` (57), `collectComponents` (55), `problemPath` (53), `onLoad` (52) |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 454 | `<init>` (95), `extractWithoutMouse` (67), `peekScissorStack` (53), `blurBeforeThisStratum` (50), `textWithBackdrop` (43), `containsPointInScissor` (37) |
| `net.minecraft.client.renderer.RenderPipelines` | 453 | `DEBUG_FILLED_SNIPPET` (81), `LINES_SNIPPET` (66), `GUI_TEXTURED_SNIPPET` (56), `GLOBALS_SNIPPET` (46), `ENTITY_SNIPPET` (44), `CROSSHAIR` (34) |
| `net.minecraft.client.player.AbstractClientPlayer` | 422 | `<init>` (107), `getName` (74), `getGameProfile` (72), `getMainArm` (47), `isInvisible` (46), `position` (38) |
| `net.minecraft.client.gui.Hud` | 418 | `getGuiTicks` (91), `getBossOverlay` (80), `toggle` (74), `getMobEffectSprite` (65), `setTimes` (52), `getTabList` (49) |
| `net.minecraft.world.level.block.BaseEntityBlock` | 408 | `getFluidState` (103), `setPlacedBy` (100), `affectNeighborsAfterRemoval` (97), `useItemOn` (64), `createBlockStateDefinition` (63), `neighborChanged` (53) |
| `net.minecraft.world.entity.item.ItemEntity` | 403 | `setUnlimitedLifetime` (66), `setPos` (63), `setThrower` (40), `onGround` (36), `remove` (32), `setNoGravity` (27) |
| `net.minecraft.world.entity.projectile.Projectile` | 400 | `spawnProjectileFromRotation` (95), `shoot` (79), `setPos` (71), `tick` (66), `position` (60), `level` (54) |
| `net.minecraft.network.chat.Component` | 391 | `keybind` (79), `toString` (77), `translatableEscape` (53), `object` (52), `tryCollapseToString` (38), `visitUnbounded` (36) |
| `net.minecraft.client.gui.components.AbstractWidget` | 388 | `isVisible` (72), `setHeight` (69), `isHovered` (63), `playButtonClickSound` (51), `onClick` (41), `setAlpha` (28) |
| `net.minecraft.world.level.chunk.LevelChunk` | 369 | `getLevel` (108), `getHeight` (95), `getSection` (70), `getSectionYFromSectionIndex` (54), `markUnsaved` (47), `isEmpty` (42) |
| `net.minecraft.client.renderer.GameRenderer` | 360 | `lightmap` (57), `getGameRenderState` (56), `featureRenderDispatcher` (55), `useImprovedTransparency` (44), `getLighting` (30), `displayItemActivation` (29) |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 346 | `getTitle` (101), `width` (76), `height` (64), `resize` (32), `children` (28), `hasClickedOutside` (26) |
| `net.minecraft.world.level.block.state.properties.BlockSetType` | 339 | `OAK` (122), `<init>` (89), `STONE` (85), `IRON` (79), `register` (52), `canOpenByHand` (41) |
| `net.minecraft.client.Camera` | 337 | `attributeProbe` (71), `isInitialized` (68), `leftVector` (65), `getFov` (62), `upVector` (61), `getCullFrustum` (42) |
| `net.minecraft.world.entity.PathfinderMob` | 333 | `getSensing` (107), `addAdditionalSaveData` (102), `readAdditionalSaveData` (102), `defineSynchedData` (93), `getBbWidth` (87), `hurtServer` (85) |
| `net.minecraft.world.item.enchantment.Enchantment` | 329 | `definition` (120), `enchantment` (90), `dynamicCost` (81), `getMinLevel` (61), `effects` (46), `getAnvilCost` (42) |
| `net.minecraft.core.RegistryAccess` | 326 | `EMPTY` (106), `fromRegistryOfRegistries` (85), `getOrThrow` (80), `get` (56), `holderOrThrow` (22), `registries` (18) |
| `net.minecraft.world.entity.monster.Monster` | 317 | `readAdditionalSaveData` (88), `addAdditionalSaveData` (87), `defineSynchedData` (83), `registerGoals` (83), `aiStep` (70), `checkMonsterSpawnRules` (67) |
| `net.minecraft.client.gui.Gui` | 315 | `chatListener` (75), `getChat` (71), `setOverlayMessage` (51), `setOverlay` (34), `setTitle` (18), `splashManager` (14) |
| `com.mojang.blaze3d.systems.RenderSystem` | 311 | `setProjectionMatrix` (108), `getProjectionType` (88), `backupProjectionMatrix` (61), `restoreProjectionMatrix` (61), `setShaderFog` (58), `getProjectionMatrixBuffer` (44) |
| `net.minecraft.client.renderer.SubmitNodeCollector` | 311 | `submitShapeOutline` (101), `submitNameTag` (73), `submitBlockModel` (62), `submitMovingBlock` (58), `submitItem` (29), `submitBreakingBlockModel` (24) |
| `net.minecraft.server.level.ServerChunkCache` | 308 | `randomState` (89), `blockChanged` (63), `getChunk` (34), `sendToTrackingPlayersAndSelf` (30), `getGeneratorState` (30), `move` (26) |
| `net.minecraft.commands.CommandSourceStack` | 299 | `getTextName` (104), `withPermission` (69), `withLevel` (43), `withPosition` (36), `getRotation` (29), `withEntity` (29) |
| `net.minecraft.core.SectionPos` | 295 | `z` (124), `x` (123), `asLong` (115), `sectionToBlockCoord` (100), `y` (97), `sectionRelative` (49) |
| `net.minecraft.world.inventory.ChestMenu` | 295 | `threeRows` (116), `<init>` (105), `getContainer` (80), `getRowCount` (55), `sixRows` (37), `clicked` (24) |
| `net.minecraft.world.Container` | 290 | `getMaxStackSize` (118), `clearContent` (90), `isEmpty` (86), `removeItemNoUpdate` (76), `iterator` (19), `hasAnyMatching` (18) |
| `net.minecraft.world.entity.projectile.arrow.AbstractArrow` | 290 | `doPostHurtEffects` (76), `readAdditionalSaveData` (64), `addAdditionalSaveData` (60), `defineSynchedData` (58), `setCritArrow` (54), `getY` (49) |
| `net.minecraft.client.renderer.state.level.CameraRenderState` | 289 | `<init>` (120), `cullFrustum` (59), `initialized` (59), `yRot` (48), `xRot` (42), `blockPos` (41) |
| `net.minecraft.world.damagesource.DamageSource` | 285 | `getMsgId` (86), `getSourcePosition` (62), `getWeaponItem` (55), `type` (44), `isCreativePlayer` (35), `isDirect` (30) |
| `net.minecraft.world.level.block.entity.BlockEntityType` | 285 | `create` (110), `isValid` (72), `addValidBlock` (57), `SIGN` (27), `HANGING_SIGN` (25), `getBlockEntity` (13) |
| `net.minecraft.world.effect.MobEffect` | 283 | `getDescriptionId` (91), `getColor` (58), `isInstantaneous` (55), `addAttributeModifier` (49), `applyInstantaneousEffect` (35), `onEffectStarted` (24) |
| `net.minecraft.world.level.chunk.ChunkAccess` | 281 | `getBlockState` (90), `getHeight` (68), `getMinY` (65), `setBlockState` (59), `getOrCreateHeightmapUnprimed` (34), `getSection` (32) |
| `net.minecraft.world.item.context.BlockPlaceContext` | 279 | `getClickLocation` (102), `canPlace` (86), `replacingClickedOnBlock` (62), `isSecondaryUseActive` (59), `getRotation` (47), `at` (25) |
| `net.minecraft.world.level.ServerLevelAccessor` | 275 | `getBlockState` (109), `getRandom` (87), `getDifficulty` (82), `getBiome` (52), `getFluidState` (40), `registryAccess` (38) |
| `net.minecraft.world.scores.PlayerTeam` | 273 | `getName` (102), `formatNameForTeam` (83), `getPlayerPrefix` (77), `getPlayerSuffix` (71), `getColor` (68), `getPlayers` (48) |
| `net.minecraft.world.entity.animal.Animal` | 267 | `createAnimalAttributes` (59), `addAdditionalSaveData` (52), `readAdditionalSaveData` (52), `defineSynchedData` (51), `tick` (47), `isInLove` (44) |
| `net.minecraft.world.entity.npc.villager.Villager` | 260 | `blockPosition` (62), `setVillagerData` (57), `getBrain` (56), `getX` (49), `getZ` (49), `getY` (46) |
| `net.minecraft.client.core.registries.BuiltInClientRegistries` | 259 | `ENTITY_RENDERER` (130), `MENU_SCREEN` (91), `BLOCK_ENTITY_RENDERER` (80), `DEBUG_SCREEN_ENTRY` (28), `SPECIAL_MODEL_RENDERER_TYPE` (26), `ITEM_TINT_SOURCE_TYPE` (20) |
| `net.minecraft.world.level.WorldGenLevel` | 259 | `getHeight` (107), `getMinY` (91), `getBlockEntity` (79), `isEmptyBlock` (75), `getSeed` (66), `getBiome` (62) |
| `net.minecraft.world.inventory.InventoryMenu` | 250 | `getCraftSlots` (78), `EMPTY_ARMOR_SLOT_CHESTPLATE` (45), `EMPTY_ARMOR_SLOT_BOOTS` (44), `EMPTY_ARMOR_SLOT_HELMET` (44), `EMPTY_ARMOR_SLOT_LEGGINGS` (44), `EMPTY_ARMOR_SLOT_SHIELD` (40) |
| `net.minecraft.client.renderer.block.BlockAndTintGetter` | 246 | `getBlockEntity` (118), `getBlockState` (98), `EMPTY` (41), `cardinalLighting` (38), `getModelData` (26), `getBlockTint` (21) |
| `net.minecraft.world.entity.TamableAnimal` | 244 | `<init>` (109), `mobInteract` (70), `getOwner` (66), `isOwnedBy` (60), `addAdditionalSaveData` (54), `defineSynchedData` (54) |
| `net.minecraft.client.renderer.state.level.LevelRenderState` | 243 | `skyRenderState` (54), `blockOutlineRenderState` (44), `entityRenderStates` (42), `worldPartialTicks` (27), `setRenderData` (27), `playerRenderState` (26) |
| `net.minecraft.world.item.crafting.Ingredient` | 241 | `isEmpty` (111), `getValues` (54), `OPTIONAL_CONTENTS_STREAM_CODEC` (40), `getCustomIngredient` (28), `equals` (26), `testOptionalIngredient` (21) |
| `com.mojang.blaze3d.vertex.PoseStack$Pose` | 237 | `set` (101), `copy` (98), `transformNormal` (54), `translate` (33), `rotate` (31), `<init>` (21) |
| `net.minecraft.client.model.player.PlayerModel` | 237 | `leftArm` (109), `rightArm` (109), `body` (98), `head` (85), `<init>` (78), `leftLeg` (72) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 295 |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 170 |
| `net.minecraft.client.Minecraft` | 158 |
| `net.minecraft.client.renderer.GameRenderer` | 113 |
| `net.minecraft.world.entity.Mob` | 99 |
| `net.minecraft.client.gui.components.ChatComponent` | 89 |
| `net.minecraft.client.renderer.LevelRenderer` | 86 |
| `net.minecraft.client.renderer.rendertype.RenderType` | 81 |
| `net.minecraft.server.MinecraftServer` | 78 |
| `net.minecraft.client.MouseHandler` | 69 |
| `net.minecraft.world.level.Level` | 68 |
| `net.minecraft.client.gui.Hud` | 65 |
| `net.minecraft.client.Camera` | 64 |
| `net.minecraft.world.inventory.Slot` | 63 |
| `net.minecraft.client.renderer.entity.LivingEntityRenderer` | 62 |
| `net.minecraft.client.renderer.item.ItemStackRenderState` | 62 |
| `net.minecraft.server.level.ChunkMap` | 62 |
| `net.minecraft.server.level.ServerLevel` | 59 |
| `net.minecraft.client.renderer.texture.SpriteContents` | 54 |
| `net.minecraft.server.level.ServerPlayer` | 53 |
| `net.minecraft.client.gui.screens.inventory.AbstractRecipeBookScreen` | 52 |
| `net.minecraft.world.entity.projectile.arrow.AbstractArrow` | 51 |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 50 |
| `net.minecraft.client.gui.Gui` | 48 |
| `net.minecraft.client.gui.components.BossHealthOverlay` | 48 |
| `net.minecraft.client.gui.render.GuiRenderer#render` | 48 |
| `net.minecraft.client.sounds.SoundManager` | 48 |
| `net.minecraft.world.item.Item` | 45 |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 43 |
| `net.minecraft.network.Connection` | 43 |

## Library mods the ports would depend on

Classes from other mods (config libraries, APIs), by how many mods use them.

| Class | Mods |
| --- | --- |
| `dev.isxander.yacl3.api.controller.ControllerBuilder` | 58 |
| `dev.isxander.yacl3.gui.YACLScreen` | 52 |
| `me.shedaniel.clothconfig2.gui.entries.BooleanListEntry` | 52 |
| `me.shedaniel.autoconfig.gui.registry.GuiRegistry` | 43 |
| `dev.isxander.yacl3.api.Controller` | 38 |
| `me.shedaniel.clothconfig2.gui.entries.TooltipListEntry` | 33 |
| `dev.isxander.yacl3.api.StateManager` | 32 |
| `dev.isxander.yacl3.api.Binding` | 30 |
| `dev.isxander.yacl3.api.utils.Dimension` | 30 |
| `me.shedaniel.clothconfig2.api.Requirement` | 30 |
| `com.terraformersmc.modmenu.ModMenu` | 27 |
| `dev.isxander.yacl3.api.controller.CyclingListControllerBuilder` | 26 |
| `dev.isxander.yacl3.gui.AbstractWidget` | 25 |
| `me.shedaniel.clothconfig2.gui.entries.DropdownBoxEntry` | 25 |
| `me.shedaniel.autoconfig.util.Utils` | 23 |
| `me.shedaniel.clothconfig2.gui.AbstractConfigScreen` | 23 |
| `me.shedaniel.clothconfig2.gui.entries.IntegerSliderEntry` | 23 |
| `me.shedaniel.clothconfig2.gui.entries.SelectionListEntry` | 23 |
| `com.terraformersmc.modmenu.api.UpdateInfo` | 22 |
| `dev.isxander.yacl3.gui.controllers.ControllerWidget` | 22 |

## Other mods they require

Mods the library doesn't map yet, by their id and how many mods can't run without them.

| Mod id | Mods |
| --- | --- |
| `forgeconfigapiport` | 223 |
| `architectury` | 131 |
| `puzzleslib` | 88 |
| `malilib` | 74 |
| `assortedlib` | 71 |
| `geckolib` | 67 |
| `fzzy_config` | 59 |
| `ae2` | 51 |
| `sodium` | 46 |
| `hypixel-mod-api` | 32 |
| `create` | 31 |
| `litematica` | 31 |
| `midnightlib` | 31 |
| `carpet` | 30 |
| `oneconfigv1` | 27 |
| `owo` | 27 |
| `player_animation_library` | 22 |
| `ukulib` | 21 |
| `farmersdelight` | 20 |
| `team_reborn_energy` | 20 |
| `flib` | 19 |
| `terrablender` | 19 |
| `walksylib` | 19 |
| `mcjtylib` | 18 |
| `refinedstorage` | 18 |
| `resourcefulconfig` | 18 |
| `cyclopscore` | 17 |
| `mcpitanlib` | 17 |
| `balm` | 16 |
| `curios` | 16 |
| `nymnux-bland-ui` | 15 |
| `prickle` | 15 |
| `voicechat` | 15 |
| `mixson` | 14 |
| `trinkets` | 14 |
| `balm-fabric` | 13 |
| `iris` | 13 |
| `oneconfig` | 12 |
| `plasmovoice` | 12 |
| `asphodel_api` | 11 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/render-system-get-device` | 824 |
| `missing/collision-context` | 410 |
| `missing/default-vertex-format` | 407 |
| `missing/blaze3d-open-uri` | 384 |
| `missing/gui-graphics-request-cursor` | 270 |
| `missing/buffer-builder` | 257 |
| `missing/mesh-data` | 225 |
| `missing/objective` | 220 |
| `missing/byte-buffer-builder` | 216 |
| `missing/slot-is-active` | 212 |
| `missing/use-on-context-init` | 195 |
| `missing/server-chunk-cache-chunk-map` | 190 |
| `missing/potion-init` | 188 |
| `missing/blaze3d-open-path` | 172 |
| `mixins/humanoid-model-setup-anim` | 169 |
| `missing/scoreboard-get-display-objective` | 152 |
| `missing/gpu-device-get-device-info` | 136 |
| `mixins/hud-extract-camera-overlays` | 91 |
| `mixins/chat-component-clear-messages` | 74 |
| `mixins/living-entity-renderer-get-model-tint` | 74 |

## Mods

The 500 most downloaded; all 16,755 are in `survey.json`.

| Mod | Downloads | Loader | Verdict | Unknown classes |
| --- | --- | --- | --- | --- |
| [Fabric API](https://modrinth.com/mod/fabric-api) | 305,787,073 | fabric | hard | 1287 |
| [Sodium](https://modrinth.com/mod/sodium) | 267,950,858 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 204,577,926 | fabric | hard | 244 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 202,135,191 |  | can't port (license) | 0 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 196,979,290 | fabric | hard | 293 |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 177,162,945 | fabric | hard | 7 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 171,164,222 | fabric | hard | 100 |
| [Lithium](https://modrinth.com/mod/lithium) | 153,773,766 | fabric | hard | 176 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 146,706,230 | fabric | hard | 52 |
| [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl) | 142,584,585 | fabric | hard | 349 |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | 137,929,744 | fabric | hard | 0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 125,844,744 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 117,692,367 | fabric | hard | 97 |
| [VeinMiner](https://modrinth.com/mod/veinminer) | 116,150,734 | fabric | partial | 7 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | 114,014,876 | fabric | hard | 143 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 113,762,947 | fabric | hard | 66 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 111,521,785 | fabric | hard | 69 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 110,656,231 |  | can't port (license) | 0 |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 104,241,068 | fabric | partial | 15 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 98,948,562 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 93,239,082 | fabric | hard | 16 |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 90,052,937 | fabric | partial | 197 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 88,987,614 |  | can't port (license) | 0 |
| [ModernFix](https://modrinth.com/mod/modernfix) | 88,086,334 | neoforge | hard | 153 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 86,988,824 | fabric | easy | 0 |
| [Continuity](https://modrinth.com/mod/continuity) | 83,752,585 | fabric | hard | 54 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 82,407,236 | fabric | hard | 80 |
| [Text Placeholder API](https://modrinth.com/mod/placeholder-api) | 81,346,118 | fabric | hard | 53 |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | 81,312,504 |  | can't port (license) | 0 |
| [More Culling](https://modrinth.com/mod/moreculling) | 80,446,916 | fabric | hard | 54 |
| [Jade 🔍](https://modrinth.com/mod/jade) | 77,678,383 |  | can't port (license) | 0 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 76,675,542 | fabric | hard | 24 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 76,284,018 | fabric | easy | 0 |
| [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port) | 75,152,447 | fabric | partial | 41 |
| [Collective](https://modrinth.com/mod/collective) | 74,948,019 |  | can't port (license) | 0 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 72,861,037 |  | can't port (license) | 0 |
| [Puzzles Lib](https://modrinth.com/mod/puzzles-lib) | 69,554,948 | fabric | hard | 439 |
| [Konkrete](https://modrinth.com/mod/konkrete) | 68,684,205 | fabric | hard | 4 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 68,254,677 | fabric | partial | 6 |
| [Balm](https://modrinth.com/mod/balm) | 67,680,116 |  | can't port (license) | 0 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 67,501,588 |  | can't port (license) | 0 |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | 64,607,900 | fabric | hard | 45 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 59,646,336 | fabric | hard | 19 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 58,364,373 | fabric | hard | 102 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | 56,987,035 |  | error: no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods | 0 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 55,588,799 | fabric | hard | 25 |
| [Melody](https://modrinth.com/mod/melody) | 55,588,073 | fabric | partial | 3 |
| [oωo (owo-lib)](https://modrinth.com/mod/owo-lib) | 53,251,435 | fabric | hard | 195 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 51,519,960 | fabric | partial | 17 |
| [Essential Mod](https://modrinth.com/mod/essential) | 51,369,267 |  | can't port (license) | 0 |
| [Bookshelf](https://modrinth.com/mod/bookshelf-lib) | 51,062,592 | fabric | partial | 56 |
| [Fzzy Config](https://modrinth.com/mod/fzzy-config) | 47,675,226 |  | can't port (license) | 0 |
| [Krypton](https://modrinth.com/mod/krypton) | 47,637,122 | fabric | hard | 9 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 46,407,422 | fabric | partial | 23 |
| [TerraBlender](https://modrinth.com/mod/terrablender) | 45,616,043 | fabric | hard | 40 |
| [Clumps](https://modrinth.com/mod/clumps) | 45,445,101 | fabric | partial | 4 |
| [Moonlight Lib](https://modrinth.com/mod/moonlight) | 45,438,974 |  | can't port (license) | 0 |
| [Searchables](https://modrinth.com/mod/searchables) | 45,187,587 | fabric | easy | 1 |
| [Controlling](https://modrinth.com/mod/controlling) | 45,058,368 | fabric | partial | 6 |
| [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/mod/c2me-fabric) | 44,636,522 | fabric | hard | 3 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 43,799,695 | fabric | partial | 51 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 43,737,303 | fabric | partial | 61 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 42,909,252 | fabric | partial | 15 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 42,835,523 |  | can't port (license) | 0 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 41,705,545 | fabric | easy | 0 |
| [Debugify](https://modrinth.com/mod/debugify) | 41,681,008 | fabric | hard | 41 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 41,346,641 | fabric | hard | 224 |
| [Biomes O' Plenty](https://modrinth.com/mod/biomes-o-plenty) | 40,034,084 |  | can't port (license) | 0 |
| [Distant Horizons](https://modrinth.com/mod/distanthorizons) | 39,966,120 | fabric | hard | 154 |
| [Iceberg](https://modrinth.com/mod/iceberg) | 39,653,472 |  | can't port (license) | 0 |
| [Resourceful Lib](https://modrinth.com/mod/resourceful-lib) | 39,095,976 | fabric | hard | 67 |
| [Patchouli](https://modrinth.com/mod/patchouli) | 38,556,312 |  | can't port (license) | 0 |
| [YUNG's API](https://modrinth.com/mod/yungs-api) | 38,275,262 | fabric | hard | 130 |
| [libIPN](https://modrinth.com/mod/libipn) | 38,258,220 | fabric | hard | 56 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 37,814,215 | fabric | hard | 45 |
| [SuperMartijn642's Config Lib](https://modrinth.com/mod/supermartijn642s-config-lib) | 35,594,706 |  | can't port (license) | 0 |
| [Curios API](https://modrinth.com/mod/curios) | 35,418,185 | neoforge | hard | 99 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 35,386,683 | fabric | hard | 24 |
| [CoroUtil](https://modrinth.com/mod/coroutil) | 33,625,499 |  | can't port (license) | 0 |
| [MidnightLib](https://modrinth.com/mod/midnightlib) | 33,106,761 | fabric | hard | 11 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | 33,009,218 | fabric | hard | 1 |
| [Forgified Fabric API](https://modrinth.com/mod/forgified-fabric-api) | 32,198,421 | neoforge | hard | 1211 |
| [Visuality](https://modrinth.com/mod/visuality) | 32,114,498 | fabric | partial | 9 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 31,907,455 | fabric | partial | 6 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 31,675,096 | fabric | partial | 0 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 31,331,992 | fabric | hard | 26 |
| [Supplementaries](https://modrinth.com/mod/supplementaries) | 30,422,156 |  | can't port (license) | 0 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 30,051,410 | fabric | hard | 45 |
| [Litematica](https://modrinth.com/mod/litematica) | 29,741,405 | fabric | hard | 227 |
| [Waystones](https://modrinth.com/mod/waystones) | 29,589,350 |  | can't port (license) | 0 |
| [Carry On](https://modrinth.com/mod/carry-on) | 29,366,857 | fabric | hard | 37 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 29,137,518 | fabric | partial | 27 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 29,098,919 | fabric | partial | 19 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 28,880,518 |  | can't port (license) | 0 |
| [Nature's Compass](https://modrinth.com/mod/natures-compass) | 28,774,779 |  | can't port (license) | 0 |
| [Resourceful Config](https://modrinth.com/mod/resourceful-config) | 28,697,019 | fabric | hard | 25 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,593,497 | fabric | partial | 12 |
| [Sinytra Connector](https://modrinth.com/mod/connector) | 28,355,371 | neoforge | hard | 24 |
| [Roughly Enough Items (REI)](https://modrinth.com/mod/rei) | 28,209,032 | fabric | hard | 169 |
| [Visual Workbench](https://modrinth.com/mod/visual-workbench) | 28,179,906 | fabric | partial | 13 |
| [e4mc](https://modrinth.com/mod/e4mc) | 28,140,975 | fabric | hard | 33 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 27,685,018 | fabric | partial | 0 |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 27,403,563 | fabric | hard | 231 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 27,142,051 | fabric | hard | 5 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 26,751,109 | fabric | hard | 185 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,731,771 | fabric | easy | 1 |
| [Let Me Despawn](https://modrinth.com/mod/lmd) | 26,729,613 | fabric | partial | 6 |
| [GlitchCore](https://modrinth.com/mod/glitchcore) | 26,591,014 |  | can't port (license) | 0 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 26,372,275 | fabric | partial | 12 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 26,048,943 | fabric | hard | 6 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 25,889,991 | fabric | hard | 54 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,760,882 | fabric | partial | 3 |
| [spark](https://modrinth.com/mod/spark) | 25,715,985 | fabric | partial | 19 |
| [Capes](https://modrinth.com/mod/capes) | 25,647,533 | fabric | hard | 20 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,470,794 | fabric | hard | 0 |
| [Comforts](https://modrinth.com/mod/comforts) | 25,375,716 | fabric | hard | 58 |
| [Lootr](https://modrinth.com/mod/lootr) | 25,352,219 |  | can't port (license) | 0 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 25,212,374 |  | can't port (license) | 0 |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | 24,916,598 | fabric | partial | 93 |
| [Rhino](https://modrinth.com/mod/rhino) | 24,672,167 | fabric | hard | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 24,527,725 | fabric | hard | 20 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,511,930 |  | can't port (license) | 0 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 24,317,030 | fabric | hard | 33 |
| [AttributeFix](https://modrinth.com/mod/attributefix) | 24,259,130 | fabric | easy | 0 |
| [Kiwi 🥝](https://modrinth.com/mod/kiwi) | 24,099,824 | fabric | hard | 193 |
| [Almanac](https://modrinth.com/mod/almanac) | 23,996,603 | fabric | partial | 3 |
| [KubeJS](https://modrinth.com/mod/kubejs) | 23,852,738 | neoforge | hard | 417 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,654,053 | fabric | hard | 109 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 23,331,981 |  | can't port (license) | 0 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 22,984,680 | fabric | hard | 63 |
| [MRU](https://modrinth.com/mod/mru) | 22,960,686 |  | can't port (license) | 0 |
| [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns) | 22,845,448 |  | can't port (license) | 0 |
| [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack) | 22,782,358 | fabric | hard | 227 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,740,125 | fabric | partial | 34 |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | 22,267,786 |  | can't port (license) | 0 |
| [Sodium Options API](https://modrinth.com/mod/sodium-options-api) | 22,199,746 | fabric | easy | 0 |
| [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage) | 22,116,894 | fabric | hard | 101 |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | 21,813,266 |  | can't port (license) | 0 |
| [Chunky](https://modrinth.com/mod/chunky) | 21,659,272 | fabric | hard | 34 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 21,523,289 |  | can't port (license) | 0 |
| [Amendments](https://modrinth.com/mod/amendments) | 21,223,840 |  | can't port (license) | 0 |
| [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights) | 21,139,176 | fabric | partial | 12 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 21,063,420 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 20,903,176 | fabric | hard | 233 |
| [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals) | 20,882,058 | fabric | hard | 25 |
| [Sounds](https://modrinth.com/mod/sound) | 20,794,965 |  | can't port (license) | 0 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 20,576,094 | fabric | hard | 9 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,426,182 | fabric | hard | 4 |
| [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib) | 20,395,039 |  | can't port (license) | 0 |
| [Cristel Lib](https://modrinth.com/mod/cristel-lib) | 20,259,593 |  | can't port (license) | 0 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 20,180,619 |  | can't port (license) | 0 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 20,175,764 | fabric | hard | 10 |
| [Default Options](https://modrinth.com/mod/default-options) | 20,149,257 |  | can't port (license) | 0 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 20,093,790 |  | can't port (license) | 0 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 19,964,078 | fabric | hard | 146 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 19,925,886 | fabric | easy | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 19,832,374 | fabric | partial | 32 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,742,952 | fabric | partial | 18 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,559,514 |  | can't port (license) | 0 |
| [Towns and Towers](https://modrinth.com/mod/towns-and-towers) | 19,550,252 |  | can't port (license) | 0 |
| [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric) | 19,382,395 | fabric | hard | 44 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 19,237,762 | fabric | easy | 0 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 19,172,950 |  | can't port (license) | 0 |
| [TCDCommons API](https://modrinth.com/mod/tcdcommons) | 18,734,919 |  | can't port (license) | 0 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,734,405 | fabric | hard | 1 |
| [Tectonic](https://modrinth.com/mod/tectonic) | 18,543,040 | fabric | partial | 44 |
| [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib) | 18,496,368 |  | can't port (license) | 0 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,475,947 |  | can't port (license) | 0 |
| [Easy Anvils](https://modrinth.com/mod/easy-anvils) | 18,379,586 | fabric | partial | 33 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,323,074 | fabric | hard | 30 |
| [LibJF](https://modrinth.com/mod/libjf) | 18,295,856 | fabric | hard | 0 |
| [Better Combat](https://modrinth.com/mod/better-combat) | 18,151,866 |  | can't port (license) | 0 |
| [ScalableLux](https://modrinth.com/mod/scalablelux) | 18,119,473 | fabric | hard | 37 |
| [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated) | 17,725,611 | fabric | hard | 293 |
| [Not Enough Crashes](https://modrinth.com/mod/notenoughcrashes) | 17,478,374 | fabric | hard | 36 |
| [Yes Steve Model](https://modrinth.com/mod/yes-steve-model) | 17,297,496 |  | can't port (license) | 0 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 17,289,189 | fabric | partial | 8 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 17,256,951 |  | can't port (license) | 0 |
| [CICADA](https://modrinth.com/mod/cicada) | 17,213,089 | fabric | easy | 0 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 17,078,626 | fabric | hard | 14 |
| [Global Packs](https://modrinth.com/mod/globalpacks) | 17,058,007 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 16,894,407 | fabric | easy | 1 |
| [What Are They Up To (Watut)](https://modrinth.com/mod/what-are-they-up-to) | 16,607,328 |  | can't port (license) | 0 |
| [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api) | 16,487,686 | fabric | hard | 65 |
| [JamLib](https://modrinth.com/mod/jamlib) | 16,454,902 | fabric | hard | 6 |
| [BetterEnd](https://modrinth.com/mod/betterend) | 16,390,681 | fabric | hard | 262 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,325,746 |  | can't port (license) | 0 |
| [ukulib](https://modrinth.com/mod/ukulib) | 16,258,133 | fabric | hard | 14 |
| [JourneyMap](https://modrinth.com/mod/journeymap) | 16,133,227 |  | can't port (license) | 0 |
| [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft) | 16,045,332 | fabric | hard | 57 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 15,860,943 |  | can't port (license) | 0 |
| [TxniLib](https://modrinth.com/mod/txnilib) | 15,750,245 | fabric | partial | 4 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 15,518,519 | fabric | hard | 6 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,495,111 | fabric | hard | 5 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,485,103 | fabric | partial | 12 |
| [Ping Wheel](https://modrinth.com/mod/ping-wheel) | 15,397,196 | fabric | partial | 22 |
| [Nuit](https://modrinth.com/mod/nuit) | 15,279,182 | fabric | hard | 34 |
| [Prickle](https://modrinth.com/mod/prickle) | 15,177,526 | fabric | partial | 8 |
| [Easy Magic](https://modrinth.com/mod/easy-magic) | 15,057,031 | fabric | hard | 26 |
| [Axiom](https://modrinth.com/mod/axiom) | 15,003,844 |  | can't port (license) | 0 |
| [Artifacts](https://modrinth.com/mod/artifacts) | 14,993,570 | fabric | hard | 101 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 14,907,392 | fabric | easy | 1 |
| [Resourcify](https://modrinth.com/mod/resourcify) | 14,844,109 | fabric | hard | 74 |
| [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie) | 14,642,391 | neoforge | easy | 7 |
| [ModernFix-mVUS](https://modrinth.com/mod/modernfix-mvus) | 14,634,529 | fabric | hard | 110 |
| [CraftPresence](https://modrinth.com/mod/craftpresence) | 14,379,353 | fabric | partial | 16 |
| [Guard Villagers](https://modrinth.com/mod/guard-villagers) | 14,378,939 |  | can't port (license) | 0 |
| [Make Bubbles Pop](https://modrinth.com/mod/make_bubbles_pop) | 14,331,865 |  | can't port (license) | 0 |
| [Dynamic Trees](https://modrinth.com/mod/dynamictrees) | 14,304,733 | neoforge | hard | 231 |
| [Smooth Scrolling](https://modrinth.com/mod/smooth-scroll) | 14,129,382 | fabric | hard | 10 |
| [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm) | 14,081,164 | fabric | partial | 32 |
| [BetterNether](https://modrinth.com/mod/betternether) | 14,079,877 | fabric | hard | 234 |
| [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone) | 14,037,288 | fabric | partial | 10 |
| [RightClickHarvest](https://modrinth.com/mod/rightclickharvest) | 13,944,230 | fabric | partial | 8 |
| [Flashback](https://modrinth.com/mod/flashback) | 13,934,142 |  | can't port (license) | 0 |
| [Subtle Effects](https://modrinth.com/mod/subtle-effects) | 13,840,077 |  | can't port (license) | 0 |
| [FallingTree](https://modrinth.com/mod/fallingtree) | 13,690,265 | fabric | partial | 13 |
| [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded) | 13,515,798 | fabric | hard | 43 |
| [Sodium Extras](https://modrinth.com/mod/sodium-extras) | 13,448,643 | fabric | partial | 8 |
| [BCLib](https://modrinth.com/mod/bclib) | 13,404,324 | fabric | hard | 147 |
| [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides) | 13,311,170 | fabric | partial | 15 |
| [Connector Extras](https://modrinth.com/mod/connector-extras) | 13,293,105 | neoforge | easy | 0 |
| [Better Block Entities](https://modrinth.com/mod/better-block-entities) | 13,250,641 | fabric | hard | 101 |
| [Explorer's Compass](https://modrinth.com/mod/explorers-compass) | 13,222,848 |  | can't port (license) | 0 |
| [GraveStone Mod](https://modrinth.com/mod/gravestone-mod) | 13,206,586 |  | can't port (license) | 0 |
| [Villager Names](https://modrinth.com/mod/villager-names-serilum) | 13,166,196 |  | can't port (license) | 0 |
| [Respackopts](https://modrinth.com/mod/respackopts) | 12,750,299 | fabric | partial | 19 |
| [Rebind Narrator](https://modrinth.com/mod/rebind-narrator) | 12,745,965 | fabric | easy | 0 |
| [XaeroPlus](https://modrinth.com/mod/xaeroplus) | 12,706,735 | fabric | hard | 59 |
| [AzureLib](https://modrinth.com/mod/azurelib) | 12,696,406 | fabric | hard | 69 |
| [Friends&Foes (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes) | 12,692,132 |  | can't port (license) | 0 |
| [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs) | 12,612,697 | neoforge | hard | 110 |
| [Carpet](https://modrinth.com/mod/carpet) | 12,350,793 | fabric | hard | 454 |
| [Diagonal Fences](https://modrinth.com/mod/diagonal-fences) | 12,241,588 | fabric | easy | 0 |
| [Macaw's Windows](https://modrinth.com/mod/macaws-windows) | 12,222,567 |  | can't port (license) | 0 |
| [Naturalist](https://modrinth.com/mod/naturalist) | 12,150,568 |  | can't port (license) | 0 |
| [Advanced Netherite](https://modrinth.com/mod/advanced-netherite) | 12,143,084 |  | can't port (license) | 0 |
| [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) | 12,114,100 | fabric | hard | 12 |
| [Blur+](https://modrinth.com/mod/blur-plus) | 12,071,240 | fabric | partial | 3 |
| [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) | 12,034,097 |  | can't port (license) | 0 |
| [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls) | 12,003,797 | fabric | hard | 3 |
| [Paxi](https://modrinth.com/mod/paxi) | 11,917,450 | fabric | partial | 10 |
| [UniLib](https://modrinth.com/mod/unilib) | 11,623,738 | fabric | partial | 32 |
| [Highlight](https://modrinth.com/mod/highlight) | 11,611,914 | fabric | hard | 59 |
| [Cull Leaves](https://modrinth.com/mod/cull-leaves) | 11,523,288 | fabric | partial | 2 |
| [Legendary Tooltips](https://modrinth.com/mod/legendary-tooltips) | 11,405,226 |  | can't port (license) | 0 |
| [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina) | 11,348,898 | fabric | hard | 25 |
| [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud) | 11,273,920 | fabric | easy | 2 |
| [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated) | 11,272,881 | fabric | partial | 20 |
| [Fast Noise](https://modrinth.com/mod/zfastnoise) | 11,218,217 | fabric | hard | 30 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | 11,146,981 |  | can't port (license) | 0 |
| [Neat](https://modrinth.com/mod/neat) | 11,146,823 |  | can't port (license) | 0 |
| [Nature's Spirit](https://modrinth.com/mod/natures-spirit) | 11,110,844 |  | can't port (license) | 0 |
| [Starter Kit](https://modrinth.com/mod/starter-kit) | 11,086,296 |  | can't port (license) | 0 |
| [Crafting Tweaks](https://modrinth.com/mod/crafting-tweaks) | 11,075,844 |  | can't port (license) | 0 |
| [Overflowing Bars](https://modrinth.com/mod/overflowing-bars) | 11,042,129 | fabric | partial | 4 |
| [Client Tweaks](https://modrinth.com/mod/client-tweaks) | 11,038,468 |  | can't port (license) | 0 |
| [Nuit Interop](https://modrinth.com/mod/nuit-interop) | 10,883,513 | fabric | hard | 22 |
| [Better Mods Button](https://modrinth.com/mod/better-mods-button) | 10,878,118 | neoforge | partial | 24 |
| [Fast Paintings](https://modrinth.com/mod/fast-paintings) | 10,808,828 |  | can't port (license) | 0 |
| [Stoneworks](https://modrinth.com/mod/stoneworks) | 10,806,809 | fabric | partial | 10 |
| [Iron Furnaces](https://modrinth.com/mod/iron-furnaces) | 10,632,955 | neoforge | partial | 26 |
| [Hardcore Revival](https://modrinth.com/mod/hardcore-revival) | 10,463,323 |  | can't port (license) | 0 |
| [Regions Unexplored](https://modrinth.com/mod/regions-unexplored) | 10,441,066 | fabric | partial | 167 |
| [AsyncParticles](https://modrinth.com/mod/asyncparticles) | 10,332,297 | fabric | hard | 69 |
| [Ambient Environment](https://modrinth.com/mod/ambient-environment) | 10,288,188 | fabric | hard | 8 |
| [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges) | 10,229,565 |  | can't port (license) | 0 |
| [No Resource Pack Warnings](https://modrinth.com/mod/no-resource-pack-warnings) | 10,126,657 | fabric | hard | 2 |
| [The Bumblezone - Fabric](https://modrinth.com/mod/the-bumblezone-fabric) | 10,054,004 |  | can't port (license) | 0 |
| [Just Enough Effect Descriptions (JEED)](https://modrinth.com/mod/just-enough-effect-descriptions-jeed) | 9,959,136 |  | can't port (license) | 0 |
| [Trading Post](https://modrinth.com/mod/trading-post) | 9,951,325 | fabric | partial | 19 |
| [bad packets](https://modrinth.com/mod/badpackets) | 9,917,538 | fabric | hard | 8 |
| [Chef's Delight - Farmer's Delight Villagers](https://modrinth.com/mod/chefs-delight) | 9,850,534 | fabric | partial | 12 |
| [Traveler's Titles](https://modrinth.com/mod/travelers-titles) | 9,790,975 | fabric | easy | 4 |
| [Immersive Melodies](https://modrinth.com/mod/immersive-melodies) | 9,728,936 | fabric | hard | 16 |
| [Xaero Zoomout](https://modrinth.com/mod/xaero-zoomout) | 9,673,438 | fabric | hard | 0 |
| [Rechiseled](https://modrinth.com/mod/rechiseled) | 9,626,862 |  | can't port (license) | 0 |
| [Stendhal](https://modrinth.com/mod/stendhal) | 9,571,481 |  | can't port (license) | 0 |
| [Villages&Pillages](https://modrinth.com/mod/villages-and-pillages) | 9,531,213 |  | can't port (license) | 0 |
| [VillagersPlus](https://modrinth.com/mod/villagersplus) | 9,525,364 | fabric | partial | 42 |
| [Item Borders](https://modrinth.com/mod/item-borders) | 9,430,279 |  | can't port (license) | 0 |
| [Smooth Swapping](https://modrinth.com/mod/smooth-swapping) | 9,343,074 | fabric | hard | 14 |
| [Not Enough Recipe Book [NERB]](https://modrinth.com/mod/notenoughrecipebook) | 9,175,619 |  | can't port (license) | 0 |
| [Particle Effects](https://modrinth.com/mod/particle-effects) | 9,157,862 |  | can't port (license) | 0 |
| [Noxesium](https://modrinth.com/mod/noxesium) | 9,030,294 | fabric | hard | 107 |
| [Enchanting Infuser](https://modrinth.com/mod/enchanting-infuser) | 8,994,016 | fabric | partial | 33 |
| [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough) | 8,958,893 | fabric | partial | 20 |
| [Magnum Torch](https://modrinth.com/mod/magnum-torch) | 8,921,288 | fabric | partial | 9 |
| [Macaw's Doors](https://modrinth.com/mod/macaws-doors) | 8,799,978 | fabric | easy | 3 |
| [GPUBooster](https://modrinth.com/mod/gputape) | 8,796,198 | fabric | partial | 4 |
| [Just Enough Breeding (JEBr)](https://modrinth.com/mod/justenoughbreeding) | 8,777,786 | fabric | partial | 11 |
| [AdoraBuild: Structures](https://modrinth.com/mod/adorabuild-structures) | 8,767,272 |  | can't port (license) | 0 |
| [ViaFabricPlus](https://modrinth.com/mod/viafabricplus) | 8,757,920 | fabric | hard | 309 |
| [Config Manager](https://modrinth.com/mod/configmanager) | 8,757,017 | fabric | easy | 0 |
| [Ageing Spawners](https://modrinth.com/mod/ageing-spawners) | 8,703,919 | neoforge | easy | 5 |
| [Cool Rain](https://modrinth.com/mod/coolrain) | 8,681,571 |  | can't port (license) | 0 |
| [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs) | 8,656,059 |  | can't port (license) | 0 |
| [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen) | 8,637,573 | fabric | hard | 11 |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | 8,633,105 | fabric | hard | 140 |
| [TslatEntityStatus](https://modrinth.com/mod/tslatentitystatus) | 8,594,693 | fabric | hard | 62 |
| [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info) | 8,590,593 | fabric | hard | 428 |
| [Status Effect Bars](https://modrinth.com/mod/status-effect-bars) | 8,581,756 | fabric | easy | 1 |
| [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic) | 8,550,575 | fabric | hard | 102 |
| [voxy](https://modrinth.com/mod/voxy) | 8,538,718 |  | can't port (license) | 0 |
| [CobbleFurnies](https://modrinth.com/mod/cobblefurnies) | 8,537,289 | fabric | easy | 20 |
| [Custom Villager Trades](https://modrinth.com/mod/custom-villager-trades) | 8,523,217 |  | can't port (license) | 0 |
| [Tweakeroo](https://modrinth.com/mod/tweakeroo) | 8,418,396 | fabric | hard | 104 |
| [Emotecraft](https://modrinth.com/mod/emotecraft) | 8,374,773 | fabric | hard | 162 |
| [FPS Reducer](https://modrinth.com/mod/fps-reducer) | 8,313,666 |  | can't port (license) | 0 |
| [Punchy!](https://modrinth.com/mod/punchy-fpa) | 8,197,546 |  | can't port (license) | 0 |
| [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 8,194,331 |  | can't port (license) | 0 |
| [Kambrik](https://modrinth.com/mod/kambrik) | 8,186,455 | fabric | hard | 135 |
| [Crawl](https://modrinth.com/mod/crawl) | 8,176,557 | fabric | hard | 9 |
| [Nyf's Spiders](https://modrinth.com/mod/nyfs-spiders) | 8,096,725 | fabric | partial | 23 |
| [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs) | 7,991,195 |  | can't port (license) | 0 |
| [Drip Sounds](https://modrinth.com/mod/dripsounds) | 7,991,079 | fabric | easy | 0 |
| [Library Ferret](https://modrinth.com/mod/library-ferret) | 7,927,929 |  | can't port (license) | 0 |
| [Simple Rich Discord Presence](https://modrinth.com/mod/srdp) | 7,925,630 |  | can't port (license) | 0 |
| [Full Brightness Toggle](https://modrinth.com/mod/full-brightness-toggle) | 7,915,673 |  | can't port (license) | 0 |
| [Immersive Armors](https://modrinth.com/mod/immersive-armors) | 7,902,494 | fabric | partial | 17 |
| [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture) | 7,851,738 |  | can't port (license) | 0 |
| [Better Archeology](https://modrinth.com/mod/better-archeology) | 7,809,156 | fabric | partial | 89 |
| [Better Selection](https://modrinth.com/mod/better-selection) | 7,799,694 | fabric | easy | 0 |
| [Cave Dust](https://modrinth.com/mod/cave-dust) | 7,779,241 | fabric | easy | 1 |
| [Bartering Station](https://modrinth.com/mod/bartering-station) | 7,770,155 | fabric | hard | 11 |
| [WalksyLib](https://modrinth.com/mod/walksylib) | 7,757,361 | fabric | hard | 60 |
| [Nvidium](https://modrinth.com/mod/nvidium) | 7,747,808 | fabric | hard | 16 |
| [Auth Me](https://modrinth.com/mod/auth-me) | 7,726,936 | fabric | hard | 20 |
| [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp) | 7,702,599 | fabric | partial | 51 |
| [Wakes](https://modrinth.com/mod/wakes) | 7,693,835 | fabric | hard | 24 |
| [AdventureZ](https://modrinth.com/mod/adventurez) | 7,660,603 | fabric | hard | 141 |
| [Better Compatibility Checker](https://modrinth.com/mod/better-compatibility-checker) | 7,658,684 |  | can't port (license) | 0 |
| [Chat Patches](https://modrinth.com/mod/chatpatches) | 7,502,318 | fabric | hard | 35 |
| [Just Enough Resources (JER)](https://modrinth.com/mod/just-enough-resources-jer) | 7,454,455 |  | can't port (license) | 0 |
| [Every Compat (Wood Good)](https://modrinth.com/mod/every-compat) | 7,415,127 |  | can't port (license) | 0 |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | 7,384,603 |  | can't port (license) | 0 |
| [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement) | 7,376,489 | fabric | partial | 13 |
| [Difficulty Lock](https://modrinth.com/mod/difficulty-lock) | 7,369,077 |  | can't port (license) | 0 |
| [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin) | 7,342,588 | fabric | hard | 14 |
| [Dynamic Surroundings](https://modrinth.com/mod/dynamicsurroundingsfabric) | 7,337,786 | fabric | hard | 176 |
| [SmartBrainLib](https://modrinth.com/mod/smartbrainlib) | 7,311,281 | fabric | hard | 93 |
| [Bridging Mod](https://modrinth.com/mod/bridging-mod) | 7,302,738 | fabric | easy | 9 |
| [Nether Chested](https://modrinth.com/mod/nether-chested) | 7,275,643 | fabric | hard | 45 |
| [MiniHUD](https://modrinth.com/mod/minihud) | 7,273,633 | fabric | hard | 148 |
| [Sit](https://modrinth.com/mod/bl4cks-sit) | 7,268,536 | fabric | easy | 4 |
| [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster) | 7,257,503 | fabric | partial | 19 |
| [Configured Defaults](https://modrinth.com/mod/configured-defaults) | 7,245,969 | fabric | hard | 0 |
| [Jump Over Fences](https://modrinth.com/mod/jump-over-fences) | 7,220,641 | fabric | easy | 3 |
| [TrashSlot](https://modrinth.com/mod/trashslot) | 7,163,659 |  | can't port (license) | 0 |
| [Combat Roll](https://modrinth.com/mod/combat-roll) | 7,148,811 | fabric | partial | 16 |
| [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul) | 7,119,473 | fabric | easy | 2 |
| [KleeSlabs](https://modrinth.com/mod/kleeslabs) | 7,071,465 |  | can't port (license) | 0 |
| [Immersive UI](https://modrinth.com/mod/immersive-ui) | 7,021,271 |  | can't port (license) | 0 |
| [Cape Provider](https://modrinth.com/mod/cape-provider) | 7,019,965 | fabric | hard | 28 |
| [Fast Scrolling](https://modrinth.com/mod/fast-scrolling) | 6,973,295 | fabric | hard | 0 |
| [Client Sort](https://modrinth.com/mod/clientsort) | 6,951,762 | fabric | hard | 20 |
| [Sodium Options Mod Compat](https://modrinth.com/mod/sodium-options-mod-compat) | 6,901,312 |  | can't port (license) | 0 |
| [Sawmill](https://modrinth.com/mod/universal-sawmill) | 6,889,044 |  | can't port (license) | 0 |
| [Explorations](https://modrinth.com/mod/explorations) | 6,844,873 |  | can't port (license) | 0 |
| [YUNG's Menu Tweaks](https://modrinth.com/mod/yungs-menu-tweaks) | 6,836,780 | fabric | partial | 1 |
| [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated) | 6,834,481 | fabric | hard | 9 |
| [Tool Stats](https://modrinth.com/mod/tool-stats) | 6,796,933 | fabric | partial | 2 |
| [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep) | 6,792,517 | fabric | easy | 4 |
| [True Ending - Ender Dragon Overhaul](https://modrinth.com/mod/true-ending) | 6,780,314 |  | can't port (license) | 0 |
| [Gnetum](https://modrinth.com/mod/gnetum) | 6,765,326 | fabric | hard | 22 |
| [Create: Enchantment Industry](https://modrinth.com/mod/create-enchantment-industry) | 6,690,482 | fabric | partial | 84 |
| [Sodium Leaf Culling](https://modrinth.com/mod/sodiumleafculling) | 6,677,046 | fabric | partial | 2 |
| [Applied Energistics 2](https://modrinth.com/mod/ae2) | 6,641,557 |  | can't port (license) | 0 |
| [Spell Engine](https://modrinth.com/mod/spell-engine) | 6,631,680 | fabric | hard | 148 |
| [End Remastered](https://modrinth.com/mod/endrem) | 6,592,392 | fabric | partial | 15 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | 6,563,518 | neoforge | hard | 28 |
| [Exordium](https://modrinth.com/mod/exordium) | 6,531,377 | fabric | hard | 3 |
| [Held Item Info](https://modrinth.com/mod/held-item-info) | 6,466,498 | fabric | partial | 13 |
| [Cobweb](https://modrinth.com/mod/cobweb) | 6,441,764 |  | can't port (license) | 0 |
| [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) | 6,354,592 | neoforge | partial | 17 |
| [Spell Power Attributes](https://modrinth.com/mod/spell-power) | 6,352,201 | fabric | hard | 17 |
| [Hold My Items](https://modrinth.com/mod/hold-my-items) | 6,351,038 |  | can't port (license) | 0 |
| [Jade Addons (Neo/Forge)](https://modrinth.com/mod/jade-addons-forge) | 6,338,252 |  | can't port (license) | 0 |
| [Simple Hats](https://modrinth.com/mod/simple-hats) | 6,313,369 |  | can't port (license) | 0 |
| [Fadeless](https://modrinth.com/mod/fadeless) | 6,276,901 | fabric | partial | 2 |
| [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged) | 6,271,036 | fabric | hard | 38 |
| [Camera Utils](https://modrinth.com/mod/camera-utils) | 6,239,570 |  | can't port (license) | 0 |
| [SecurityCraft](https://modrinth.com/mod/security-craft) | 6,224,814 | neoforge | hard | 386 |
| [Music Notification](https://modrinth.com/mod/music-notification) | 6,215,481 | fabric | partial | 36 |
| [From The Fog](https://modrinth.com/mod/from-the-fog) | 6,214,989 |  | can't port (license) | 0 |
| [Sophisticated Storage](https://modrinth.com/mod/sophisticated-storage) | 6,198,343 |  | can't port (license) | 0 |
| [Ecologics](https://modrinth.com/mod/ecologics) | 6,182,328 |  | can't port (license) | 0 |
| [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher) | 6,139,156 | fabric | hard | 28 |
| [Redirected](https://modrinth.com/mod/redirected) | 6,120,135 | fabric | hard | 13 |
| [Snowy Spirit](https://modrinth.com/mod/snowy-spirit) | 6,063,059 |  | can't port (license) | 0 |
| [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes) | 6,061,370 | fabric | easy | 0 |
| [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings) | 6,033,440 | fabric | easy | 0 |
| [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) | 6,033,090 | neoforge | partial | 20 |
| [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn) | 5,984,582 | fabric | hard | 1 |
| [Better Days](https://modrinth.com/mod/betterdays) | 5,971,528 | fabric | partial | 15 |
| [Better Clouds](https://modrinth.com/mod/better-clouds) | 5,930,586 | fabric | hard | 71 |
| [Promenade](https://modrinth.com/mod/promenade) | 5,856,077 |  | can't port (license) | 0 |
| [Wizards (RPG Series)](https://modrinth.com/mod/wizards) | 5,827,657 |  | can't port (license) | 0 |
| [Just Enough Professions (JEP)](https://modrinth.com/mod/just-enough-professions-jep) | 5,826,474 | fabric | partial | 5 |
| [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod) | 5,794,404 | fabric | hard | 0 |
| [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric) | 5,779,272 | fabric | partial | 249 |
| [Modpack Update Checker](https://modrinth.com/mod/modpack-update-checker) | 5,771,309 |  | can't port (license) | 0 |
| [MaFgLib](https://modrinth.com/mod/mafglib) | 5,747,905 | neoforge | hard | 232 |
| [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt) | 5,734,801 | fabric | hard | 73 |
| [Silk](https://modrinth.com/mod/silk) | 5,708,250 | fabric | hard | 64 |
| [Immersive Paintings](https://modrinth.com/mod/immersive-paintings) | 5,702,191 | fabric | easy | 17 |
| [Mindful Darkness](https://modrinth.com/mod/mindful-darkness) | 5,696,095 | fabric | hard | 25 |
| [Kaleidoscope World Liquor](https://modrinth.com/mod/kaleidoscope-world-liquor) | 5,685,572 |  | can't port (license) | 0 |
| [DragonLoot](https://modrinth.com/mod/dragonloot) | 5,684,338 | fabric | partial | 18 |
| [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer) | 5,678,345 | fabric | easy | 6 |
| [Wraith Waystones](https://modrinth.com/mod/fwaystones) | 5,670,777 | fabric | partial | 28 |
| [Structure Gel API](https://modrinth.com/mod/structure-gel-api) | 5,670,640 |  | can't port (license) | 0 |
| [Elytra Trims](https://modrinth.com/mod/elytra-trims) | 5,621,803 | fabric | hard | 57 |
| [VulkanMod](https://modrinth.com/mod/vulkanmod) | 5,585,989 | fabric | hard | 185 |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked) | 5,573,496 |  | can't port (license) | 0 |
| [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings) | 5,567,566 |  | can't port (license) | 0 |
| [Chat Tools](https://modrinth.com/mod/chat-tools) | 5,565,749 | fabric | hard | 41 |
| [MezzConfig](https://modrinth.com/mod/mezzconfig) | 5,544,665 | fabric | easy | 1 |
| [Runes](https://modrinth.com/mod/runes) | 5,536,593 |  | can't port (license) | 0 |
| [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler) | 5,484,351 | fabric | hard | 16 |
| [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api) | 5,465,432 | fabric | hard | 15 |
| [Mutant Monsters](https://modrinth.com/mod/mutant-monsters) | 5,463,216 | fabric | hard | 172 |
| [Skyblocker • Hypixel Skyblock](https://modrinth.com/mod/skyblocker-liap) | 5,436,003 | fabric | hard | 373 |
| [Reacharound](https://modrinth.com/mod/reacharound) | 5,430,664 |  | can't port (license) | 0 |
| [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight) | 5,403,324 | fabric | easy | 0 |
| [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader) | 5,396,448 | fabric | hard | 3 |
| [Friends&Foes (Forge/NeoForge)](https://modrinth.com/mod/friends-and-foes-forge) | 5,368,854 |  | can't port (license) | 0 |
| [TotemCounter](https://modrinth.com/mod/totemcounter) | 5,356,686 | fabric | partial | 9 |
| [SkyHanni for Hypixel SkyBlock](https://modrinth.com/mod/skyhanni) | 5,324,590 | fabric | hard | 277 |
| [Ok Zoomer - It's Zoom!](https://modrinth.com/mod/ok-zoomer) | 5,318,456 |  | can't port (license) | 0 |
| [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors) | 5,301,449 | fabric | easy | 1 |
| [BedrockIfy](https://modrinth.com/mod/bedrockify) | 5,296,619 |  | can't port (license) | 0 |
| [FPS - Display](https://modrinth.com/mod/fpsdisplay) | 5,292,225 | fabric | easy | 0 |
| [Towers of the Wild Modded](https://modrinth.com/mod/totw-modded) | 5,277,043 |  | can't port (license) | 0 |
| [Structure Pool API](https://modrinth.com/mod/structure-pool-api) | 5,246,992 | fabric | partial | 5 |
| [No Chat Restrictions](https://modrinth.com/mod/no-chat-restrictions) | 5,199,988 | fabric | hard | 5 |
| [Entity View Distance](https://modrinth.com/mod/entity-view-distance) | 5,154,513 | fabric | hard | 10 |
| [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks) | 5,130,412 | fabric | partial | 4 |
| [Shield Statuses](https://modrinth.com/mod/shield-statuses) | 5,089,289 | fabric | partial | 9 |
| [Net Music](https://modrinth.com/mod/net-music) | 5,060,753 |  | can't port (license) | 0 |
| [Yuushya Townscape](https://modrinth.com/mod/yuushya-townscape) | 5,057,945 |  | can't port (license) | 0 |
| [VoidZ](https://modrinth.com/mod/voidz) | 5,029,937 | fabric | easy | 12 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | 5,028,679 | fabric | easy | 5 |
| [Jade Addons (Fabric)](https://modrinth.com/mod/jade-addons-fabric) | 5,025,017 |  | can't port (license) | 0 |
| [Corpse](https://modrinth.com/mod/corpse) | 5,024,312 |  | can't port (license) | 0 |
| [Pufferfish's Skills](https://modrinth.com/mod/skills) | 4,983,699 |  | can't port (license) | 0 |
| [Man of Many Planes](https://modrinth.com/mod/man-of-many-planes) | 4,983,225 |  | can't port (license) | 0 |
| [Better Tridents](https://modrinth.com/mod/better-tridents) | 4,976,612 | fabric | partial | 30 |
| [Fragmentum](https://modrinth.com/mod/fragmentum) | 4,965,697 |  | can't port (license) | 0 |
| [Toni's Immersive Lanterns](https://modrinth.com/mod/immersive-lanterns) | 4,960,873 |  | can't port (license) | 0 |
| [Jewelry (RPG Series)](https://modrinth.com/mod/jewelry) | 4,950,545 |  | can't port (license) | 0 |
| [Thermoo](https://modrinth.com/mod/thermoo) | 4,950,168 | fabric | partial | 57 |
| [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen) | 4,928,252 | fabric | partial | 9 |
| [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays) | 4,927,875 |  | can't port (license) | 0 |
| [PlayerRevive](https://modrinth.com/mod/playerrevive) | 4,920,500 | neoforge | hard | 23 |
| [Colorful Hearts](https://modrinth.com/mod/colorful-hearts) | 4,905,619 | fabric | partial | 16 |
| [Prefab](https://modrinth.com/mod/prefab) | 4,901,690 | fabric | partial | 73 |
| [Move Subtitles](https://modrinth.com/mod/move-subtitles) | 4,885,740 | fabric | easy | 0 |
| [YUNG's Cave Biomes](https://modrinth.com/mod/yungs-cave-biomes) | 4,885,166 |  | can't port (license) | 0 |
| [Nicer Skies](https://modrinth.com/mod/nicer-skies) | 4,871,075 | fabric | hard | 13 |
| [Common Network](https://modrinth.com/mod/common-network) | 4,869,499 | fabric | hard | 10 |
| [Snow](https://modrinth.com/mod/snow) | 4,868,511 |  | can't port (license) | 0 |
| [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone) | 4,860,071 | fabric | easy | 3 |
| [Polymer](https://modrinth.com/mod/polymer) | 4,848,581 | fabric | hard | 346 |
| [Carved Wood](https://modrinth.com/mod/carved-wood) | 4,836,213 |  | can't port (license) | 0 |
| [Frostiful](https://modrinth.com/mod/frostiful) | 4,818,255 | fabric | hard | 177 |
| [L2 Library](https://modrinth.com/mod/l2library) | 4,785,743 | neoforge | easy | 0 |
| [Dungeons and Taverns Ancient City Overhaul](https://modrinth.com/mod/dungeons-and-taverns-ancient-city-overhaul) | 4,785,098 |  | can't port (license) | 0 |
| [Better Than Mending](https://modrinth.com/mod/better-than-mending) | 4,728,682 | fabric | easy | 1 |
| [ToadLib](https://modrinth.com/mod/toadlib) | 4,707,961 | fabric | hard | 22 |
| [Status Effect Timer](https://modrinth.com/mod/statuseffecttimer) | 4,651,933 | fabric | easy | 0 |
| [Longer Chat History](https://modrinth.com/mod/longer-chat-history) | 4,647,863 |  | can't port (license) | 0 |
| [Distraction Free Recipes (EMI / REI / JEI)](https://modrinth.com/mod/distraction-free-recipes) | 4,635,008 |  | can't port (license) | 0 |
| [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn) | 4,619,386 | fabric | hard | 7 |
| [Moar Concrete](https://modrinth.com/mod/moar-concrete) | 4,613,808 | fabric | easy | 3 |
| [Diagonal Walls](https://modrinth.com/mod/diagonal-walls) | 4,606,239 | fabric | easy | 0 |
| [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes) | 4,569,695 | fabric | easy | 2 |
| [Diagonal Windows](https://modrinth.com/mod/diagonal-windows) | 4,562,492 | fabric | easy | 0 |
| [Storage Drawers](https://modrinth.com/mod/storagedrawers) | 4,559,446 | fabric | partial | 71 |
| [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes) | 4,557,790 | fabric | partial | 6 |
| [Server Pinger Fixer](https://modrinth.com/mod/serverpingerfixer) | 4,543,325 | fabric | hard | 0 |
| [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal) | 4,527,480 | fabric | partial | 34 |
| [WTHIT](https://modrinth.com/mod/wthit) | 4,509,369 |  | can't port (license) | 0 |
| [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps) | 4,505,531 |  | can't port (license) | 0 |
| [LibZ](https://modrinth.com/mod/libz) | 4,455,925 | fabric | partial | 5 |
| [No Telemetry](https://modrinth.com/mod/no-telemetry) | 4,430,206 | fabric | hard | 4 |
| [Medieval Buildings](https://modrinth.com/mod/medieval-buildings) | 4,378,878 |  | can't port (license) | 0 |
| [The Bumblezone - NeoForge/Forge](https://modrinth.com/mod/the-bumblezone) | 4,378,405 |  | can't port (license) | 0 |
| [BetterHurtCam](https://modrinth.com/mod/betterhurtcam) | 4,368,147 | fabric | easy | 0 |
| [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn) | 4,360,209 | fabric | hard | 367 |
| [Plasmo Voice](https://modrinth.com/mod/plasmo-voice) | 4,325,725 | fabric | hard | 107 |
| [Grind enchantments](https://modrinth.com/mod/grind-enchantments) | 4,319,072 | fabric | partial | 18 |
| [Fast Item Frames](https://modrinth.com/mod/fast-item-frames) | 4,284,962 | fabric | hard | 38 |
| [CraterLib](https://modrinth.com/mod/craterlib) | 4,278,411 | fabric | partial | 42 |
| [Joy of Painting](https://modrinth.com/mod/joy-of-painting) | 4,263,637 | fabric | hard | 29 |
| [Armor Statues](https://modrinth.com/mod/armor-statues) | 4,260,904 | fabric | partial | 7 |
| [Faux Custom Entity Data](https://modrinth.com/mod/faux-custom-entity-data) | 4,223,130 | fabric | easy | 0 |
| [Female Gender Mod](https://modrinth.com/mod/female-gender) | 4,216,588 | fabric | hard | 102 |
| [Better ModList](https://modrinth.com/mod/better-modlist) | 4,206,200 | neoforge | hard | 87 |
| [Autochef's Delight](https://modrinth.com/mod/autochefs-delight) | 4,181,393 |  | can't port (license) | 0 |
