# Library survey

Hopper's checker run on the 17404 most downloaded Fabric and NeoForge mods that run on the client for Minecraft 26.x on Modrinth, on 2026-12-30, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| can't port (license) | 6370 |
| easy | 5568 |
| partial | 3913 |
| hard | 1234 |
| fully portable with Hopper | 161 |
| error | 158 |

## Before and after (since 2026-12-28)

| Verdict | Before | After |
| --- | --- | --- |
| fully portable with Hopper | 164 | 161 |
| easy | 5164 | 5568 |
| partial | 3903 | 3913 |
| hard | 1505 | 1234 |
| can't port (license) | 6267 | 6370 |
| error | 157 | 158 |

Mods whose verdict changed:

- [Geckolib](https://modrinth.com/mod/geckolib): hard → easy
- [Text Placeholder API](https://modrinth.com/mod/placeholder-api): hard → easy
- [CreativeCore](https://modrinth.com/mod/creativecore): hard → easy
- [oωo (owo-lib)](https://modrinth.com/mod/owo-lib): hard → partial
- [Clumps](https://modrinth.com/mod/clumps): hard → easy
- [Puzzle](https://modrinth.com/mod/puzzle): partial → easy
- [Controlify (Controller support)](https://modrinth.com/mod/controlify): hard → partial
- [Freecam](https://modrinth.com/mod/freecam): partial → easy
- [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights): hard → partial
- [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric): hard → partial
- [InvMove](https://modrinth.com/mod/invmove): partial → easy
- [Respackopts](https://modrinth.com/mod/respackopts): hard → partial
- [Smooth Swapping](https://modrinth.com/mod/smooth-swapping): easy → partial
- [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen): hard → easy
- [WalksyLib](https://modrinth.com/mod/walksylib): hard → partial
- [Chat Patches](https://modrinth.com/mod/chatpatches): partial → easy
- [Exordium](https://modrinth.com/mod/exordium): hard → partial
- [Elytra Trims](https://modrinth.com/mod/elytra-trims): easy → partial
- [Chat Tools](https://modrinth.com/mod/chat-tools): hard → partial
- [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen): partial → easy
- [PlayerRevive](https://modrinth.com/mod/playerrevive): hard → partial
- [Fast Item Frames](https://modrinth.com/mod/fast-item-frames): hard → partial
- [CodeChicken Lib](https://modrinth.com/mod/codechicken-lib): hard → partial
- [PandaLib](https://modrinth.com/mod/pandalib): hard → easy
- [Leawind's Third Person](https://modrinth.com/mod/leawind-third-person): partial → easy
- [Ender Dragon Fight Remastered](https://modrinth.com/mod/edf-remastered): fully portable with Hopper → partial
- [Horseman](https://modrinth.com/mod/horseman): hard → easy
- [Satisfying Buttons](https://modrinth.com/mod/satisfying-buttons): can't port (license) → partial
- [Effortless Structure](https://modrinth.com/mod/effortless): hard → partial
- [Elytra Contrails Mod](https://modrinth.com/mod/elytra-contrails-mod): partial → can't port (license)
- [Axolotl Buckets](https://modrinth.com/mod/axolotl-buckets): partial → easy
- [wWaypoints](https://modrinth.com/mod/wwaypoints): can't port (license) → hard
- [Simple Datapacks](https://modrinth.com/mod/simple-datapacks): hard → partial
- [Gravestones](https://modrinth.com/mod/pneumono_gravestones): hard → partial
- [Silicon](https://modrinth.com/mod/silicons): hard → easy
- [Chat Impressive Animation](https://modrinth.com/mod/chat-impressive-animation): partial → easy
- [Mekanism Additions](https://modrinth.com/mod/mekanism-additions): hard → partial
- [Tooltip Overhaul](https://modrinth.com/mod/tooltip-overhaul): hard → partial
- [Chat Plus](https://modrinth.com/mod/chat-plus): hard → easy
- [Screencapper (Screenshot Manager/Viewer)](https://modrinth.com/mod/screencapper): hard → partial
- [Field Guide](https://modrinth.com/mod/field-guide): hard → partial
- [Mount Opacity](https://modrinth.com/mod/mountopacity): partial → easy
- [Skyblock Enhanced Storage](https://modrinth.com/mod/skyblock-enhanced-storage): hard → partial
- [Spatial GUI](https://modrinth.com/mod/spatial-gui): hard → partial
- [Reborn Core](https://modrinth.com/mod/reborncore): hard → partial
- [Respawning Animals](https://modrinth.com/mod/respawning-animals): hard → partial
- [woodwalkers](https://modrinth.com/mod/woodwalkers): hard → partial
- [JeremySeq's Damage Indicator](https://modrinth.com/mod/jeremyseqs-damage-indicator): partial → easy
- [Not Enough Vulkan](https://modrinth.com/mod/not-enough-vulkan): hard → partial
- [Remember My Txt](https://modrinth.com/mod/remember-my-txt): hard → partial
- [Werewolves](https://modrinth.com/mod/werewolves): hard → partial
- [Borderless Windowed Vulkan](https://modrinth.com/mod/borderless-windowed-vulkan): easy → partial
- [Stackable](https://modrinth.com/mod/stackable127): hard → partial
- [Forgeshot](https://modrinth.com/mod/forgeshot): hard → easy
- [Hypixel AutoTip](https://modrinth.com/mod/hypixelautotip): hard → easy
- [yyz's backpack](https://modrinth.com/mod/yyzs-backpack): partial → easy
- [ClickCrystals](https://modrinth.com/mod/clickcrystals): hard → easy
- [WunderLib: New Dawn](https://modrinth.com/mod/wunderlib-neoforge): hard → easy
- [Here 'n' There](https://modrinth.com/mod/herenthere): partial → easy
- [moonstone](https://modrinth.com/mod/moonstone): hard → partial
- [ChickensShed](https://modrinth.com/mod/chickensshed): partial → easy
- [ChatShot](https://modrinth.com/mod/chatshot): hard → partial
- [SlashBlade: Refabricated](https://modrinth.com/mod/slashblade-refabricated): hard → partial
- [Cloud Tweaks](https://modrinth.com/mod/cloud_tweaks): hard → partial
- [AI Player](https://modrinth.com/mod/ai-player): hard → partial
- [Skniro's Furniture](https://modrinth.com/mod/skniros-furniture): hard → partial
- [SelectiveBounds](https://modrinth.com/mod/selectivebounds): partial → easy
- [Elemental enchantments](https://modrinth.com/mod/elemental-enchantments): partial → easy
- [Volume Fix](https://modrinth.com/mod/volume-fix): partial → easy
- [JJElytraSwap](https://modrinth.com/mod/jjelytraswap): partial → easy
- [No Mining Cooldown](https://modrinth.com/mod/no-mining-cooldown): partial → easy
- [Stack Size Tweaks](https://modrinth.com/mod/stacksizetweaks): hard → easy
- [Edgeless Chat Screen](https://modrinth.com/mod/edgeless-chat-screen): partial → easy
- [Detexturify | Hypixel Skyblock](https://modrinth.com/mod/detexturify): hard → partial
- [Blabber](https://modrinth.com/mod/blabber): hard → partial
- [Progressive Bosses](https://modrinth.com/mod/progressive-bosses): hard → partial
- [LitematicDownloader](https://modrinth.com/mod/litematicdownloader): hard → partial
- [CAD Editor](https://modrinth.com/mod/cad-editor): hard → partial
- [Naraka](https://modrinth.com/mod/naraka): hard → partial
- [I see you over there!](https://modrinth.com/mod/i-see-you-over-there): partial → easy
- [Viewmodel Changer](https://modrinth.com/mod/viewmodel): partial → easy
- [No Input Lag Tick Rate](https://modrinth.com/mod/no-input-lag-tick-rate): partial → easy
- [JEI / REI / EMI WorldGen](https://modrinth.com/mod/jei-worldgen): partial → easy
- [The Magic Mirror](https://modrinth.com/mod/the-magic-mirror): hard → easy
- [Sky Aesthetics](https://modrinth.com/mod/sky-aesthetics): hard → partial
- [End-Parasitize and Convert All](https://modrinth.com/mod/epca): hard → partial
- [Trims Overhaul](https://modrinth.com/mod/trims-overhaul): fully portable with Hopper → partial
- [FOVU - FOV Unbound!](https://modrinth.com/mod/fovu): partial → easy
- [Neo Eco AE Extension](https://modrinth.com/mod/neoecoae): hard → partial
- [Extended ItemView (EIV)](https://modrinth.com/mod/eiv): partial → easy
- [ImGuiMC](https://modrinth.com/mod/imguimc): hard → partial
- [Purescale](https://modrinth.com/mod/purescale): hard → partial
- [Minescript](https://modrinth.com/mod/minescript): hard → partial
- [BoatCam](https://modrinth.com/mod/boatcam): partial → easy
- [StackPlus](https://modrinth.com/mod/stackplus): hard → easy
- [WorldEdit Items](https://modrinth.com/mod/worldedit-items): partial → easy
- [Immersive Horse Riding](https://modrinth.com/mod/immersive-horse-riding): hard → partial
- [ColorBlindness](https://modrinth.com/mod/colorblindness): hard → easy
- [Sensible Stackables](https://modrinth.com/mod/sensible-stackables): hard → partial
- [Snap Tap](https://modrinth.com/mod/snap-tap): partial → easy
- [Light Emitting Diode](https://modrinth.com/mod/led): partial → easy
- [Quick Chat](https://modrinth.com/mod/quick-chat): partial → easy
- [V-Tweaks](https://modrinth.com/mod/v-tweaks): hard → partial
- [Hands-On Vanilla](https://modrinth.com/mod/handson-vanilla): hard → partial
- [Motion Blur](https://modrinth.com/mod/afkz-motion-blur): hard → easy
- [SmoothCoasters](https://modrinth.com/mod/smoothcoasters): partial → easy
- [PieChart](https://modrinth.com/mod/piechart): hard → partial
- [The Mighty Architectury](https://modrinth.com/mod/the-mighty-architectury): hard → easy
- [Myotus Lib](https://modrinth.com/mod/myotus-lib): hard → partial
- [Quick Elytra](https://modrinth.com/mod/quickelytra): partial → easy
- [Crystal Optimizer](https://modrinth.com/mod/fleckycrystaloptimizer): partial → easy
- [Rustling Leaves](https://modrinth.com/mod/rustling-leaves): hard → partial
- [Oh My, Meteors! - A meteorites mod](https://modrinth.com/mod/ohmymeteors): hard → partial
- [Redstone Multimeter Fabric](https://modrinth.com/mod/redstone-multimeter): hard → partial
- [Orbital Railgun: Renewed](https://modrinth.com/mod/orbital-railgun-renewed): hard → partial
- [Colorly](https://modrinth.com/mod/colorly): hard → easy
- [No Peeking!](https://modrinth.com/mod/nopeeking): partial → easy
- [Color Filters](https://modrinth.com/mod/color-filters): hard → easy
- [Neo Vitae](https://modrinth.com/mod/neovitae): hard → partial
- [The Graveyard (Unofficial Port)](https://modrinth.com/mod/the-graveyard-unofficial-port): hard → partial
- [Easy Building](https://modrinth.com/mod/easy-building): partial → easy
- [Prizrak Visuals](https://modrinth.com/mod/prizrak): hard → partial
- [lumaLight](https://modrinth.com/mod/lumalight): hard → partial
- [Experience Progress](https://modrinth.com/mod/experience-progress): partial → easy
- [Crowd Control](https://modrinth.com/mod/crowdcontrol): hard → partial
- [Client Execution](https://modrinth.com/mod/client-execution): partial → easy
- [Clean F3](https://modrinth.com/mod/cleanf3): partial → easy
- [HitParticles](https://modrinth.com/mod/hit_particles): partial → easy
- [NoDeathAnimations](https://modrinth.com/mod/nodeathanimations): partial → easy
- [EMI - Port Forward](https://modrinth.com/mod/pf-emi): hard → partial
- [Disable Narrator](https://modrinth.com/mod/disable-narrator): hard → partial
- [Neko UI](https://modrinth.com/mod/neko-ui): can't port (license) → partial
- [Pixelshot](https://modrinth.com/mod/pixelshot): hard → partial
- [Duper's Auto Walk](https://modrinth.com/mod/autowalker): partial → easy
- [Combo PvP](https://modrinth.com/mod/combo-pvp): partial → easy
- [JEI / REI Trades](https://modrinth.com/mod/jei-trades): easy → partial
- [LANLock](https://modrinth.com/mod/lanlock): hard → easy
- [Immersive Weapons](https://modrinth.com/mod/immersive-weapons): hard → partial
- [GLSL Panorama Shaders](https://modrinth.com/mod/glsl-panorama): hard → easy
- [Auto Sprint Fix](https://modrinth.com/mod/sprint-fix): partial → easy
- [Window Size](https://modrinth.com/mod/window-size): partial → easy
- [Igrium's Replay Exporter](https://modrinth.com/mod/replay-export): hard → partial
- [Effortless Crafting](https://modrinth.com/mod/effortless-crafting): partial → easy
- [Immersive Panoramas](https://modrinth.com/mod/immersive-panoramas): hard → partial
- [Dungeons Perspective](https://modrinth.com/mod/dungeons-perspective): hard → easy
- [Better Vanilla F3](https://modrinth.com/mod/bettervanillaf3): hard → partial
- [ViewBoard](https://modrinth.com/mod/viewboard): partial → easy
- [Resource Explorer](https://modrinth.com/mod/resource_explorer): hard → easy
- [AxolotlClient Waypoints](https://modrinth.com/mod/axolotlclient-waypoints): hard → partial
- [Classic Food](https://modrinth.com/mod/classic-food): partial → easy
- [Ranged Pumps](https://modrinth.com/mod/ranged-pumps): easy → partial
- [Starry Skies](https://modrinth.com/mod/starryskies): hard → easy
- [Fair Freecam](https://modrinth.com/mod/fairfreecam): partial → easy
- [Trident](https://modrinth.com/mod/trident-mcci): hard → partial
- [Modpack Core Essentials](https://modrinth.com/mod/modpack-core-essentials): easy → can't port (license)
- [OneBar](https://modrinth.com/mod/onebar): hard → easy
- [The Silver Age](https://modrinth.com/mod/the-silver-age): hard → partial
- [Astolfo Visuals](https://modrinth.com/mod/astolforeborn): hard → partial
- [Nine lifes](https://modrinth.com/mod/nine_lifes): hard → partial
- [HasteMod](https://modrinth.com/mod/hastemod): partial → easy
- [Saro´s Fakename Port](https://modrinth.com/mod/saros-fakename-port): partial → easy
- [🛡️ Instant-Shield-Break](https://modrinth.com/mod/instant-shield-break): partial → easy
- [Totem Doll](https://modrinth.com/mod/totemdoll): hard → partial
- [VideoPlayer](https://modrinth.com/mod/videoplayer): hard → partial
- [Rally Health](https://modrinth.com/mod/rally-health): partial → easy
- [BotArmy](https://modrinth.com/mod/botarmy): hard → partial
- [Greedy Meshing Mod](https://modrinth.com/mod/greedy-meshing-mod): hard → partial
- [Rawnet's Crystal Optimizer](https://modrinth.com/mod/rawnetcrystaloptimizer): partial → easy
- [MobEffectsVFX](https://modrinth.com/mod/mobeffectsvfx): hard → partial
- [Burn in the Sun](https://modrinth.com/mod/burn-in-the-sun): partial → easy
- [Fast Tool Switching](https://modrinth.com/mod/fast-tool-switching): hard → easy
- [HotbarReplace](https://modrinth.com/mod/hotbarreplace): partial → easy
- [Player Health Indicator Plus](https://modrinth.com/mod/playerhealthindicatorplus): partial → easy
- [Custom Nickname](https://modrinth.com/mod/custom-nickname): easy → hard
- [Balanced Recall](https://modrinth.com/mod/balancedrecall): partial → easy
- [Tails Legacy](https://modrinth.com/mod/tails-legacy): hard → easy
- [UUID Command](https://modrinth.com/mod/uuid-command): partial → easy
- [Modular Machinery: Community Refoxed](https://modrinth.com/mod/modular-machinery-community-refoxed): hard → partial
- [No First-Person Potion Particles](https://modrinth.com/mod/no-first-person-potion-particles): partial → easy
- [m4lib](https://modrinth.com/mod/m4lib): partial → easy
- [Titanium](https://modrinth.com/mod/titanium-budgetgamer1503): hard → partial
- [ShareEnderChest](https://modrinth.com/mod/share-ender-chest): partial → easy
- [MCRGB](https://modrinth.com/mod/mcrgb): hard → partial
- [Orbital Railgun UPDATED](https://modrinth.com/mod/orbital-railgun-updated): hard → easy
- [Spectator Freecam](https://modrinth.com/mod/spectator-freecam): partial → easy
- [Dungeon Config](https://modrinth.com/mod/dungeonconfig): hard → partial
- [Villager Coin](https://modrinth.com/mod/villagercoin): hard → partial
- [Durability Tooltip](https://modrinth.com/mod/durability_tooltip): partial → easy
- [Don't Hide The Tooltip](https://modrinth.com/mod/donthidethetooltip): hard → easy
- [Mad Particle](https://modrinth.com/mod/mad-particle): hard → partial
- [Selective Mining](https://modrinth.com/mod/selective-mining): partial → easy
- [Conflux Map](https://modrinth.com/mod/conflux-map): hard → partial
- [Street Art](https://modrinth.com/mod/street-art): hard → partial
- [Mining Fatigue 3 Fix](https://modrinth.com/mod/mf3f): partial → easy
- [Ancestral Archetypes](https://modrinth.com/mod/ancestral-archetypes): hard → partial
- [ServerLens](https://modrinth.com/mod/serverlens): hard → partial
- [Assorted Decor](https://modrinth.com/mod/assorted-decor): hard → partial
- [Auto Sprint Plus](https://modrinth.com/mod/auto-sprint-plus): partial → easy
- [Better Slabs](https://modrinth.com/mod/better-slabs): partial → easy
- [Simple Auto Sprint](https://modrinth.com/mod/simple-auto-sprint): partial → easy
- [Modern Morph](https://modrinth.com/mod/modern-morph): hard → easy
- [Nameplate Line of Sight](https://modrinth.com/mod/nameplate-line-of-sight): partial → easy
- [HerosGotMotion](https://modrinth.com/mod/herosgotmotion): hard → easy
- [Shape Shifter Curse-Unofficial Port](https://modrinth.com/mod/shape-shifter-curse-unofficial-port): hard → partial
- [Rainbow](https://modrinth.com/mod/rainbow-mod): hard → partial
- [Exposure Port](https://modrinth.com/mod/exposure-port): hard → easy
- [Chat Copy](https://modrinth.com/mod/better-chat-copy): partial → easy
- [Do Another Barrel Roll](https://modrinth.com/mod/do-another-barrel-roll): hard → partial
- [InstantBreak](https://modrinth.com/mod/instantbreak): partial → easy
- [Nametag Ping](https://modrinth.com/mod/nametag-ping): partial → easy
- [Items Stack](https://modrinth.com/mod/items-stack): hard → partial
- [Panorandom](https://modrinth.com/mod/panorandom): partial → easy
- [Carpet Shadow Legacy](https://modrinth.com/mod/carpet-shadow-legacy): hard → partial
- [StackUpper](https://modrinth.com/mod/stackupper): hard → partial
- [FPV Freecam](https://modrinth.com/mod/fpv-freecam): hard → easy
- [CHUD - Hypixel Skyblock](https://modrinth.com/mod/chud): partial → hard
- [Count Easy](https://modrinth.com/mod/count-easy): hard → easy
- [Auto Login](https://modrinth.com/mod/auto-login): partial → easy
- [Flight Affinity](https://modrinth.com/mod/flight-affinity): partial → easy
- [RarityGlow](https://modrinth.com/mod/rarityglow): partial → easy
- [Shut The Noise Up!](https://modrinth.com/mod/shut-the-noise-up): partial → easy
- [Exposure: New Port](https://modrinth.com/mod/exposure-new-port): hard → partial
- [Nuclear Radiation](https://modrinth.com/mod/nuclear-radiation): hard → easy
- [Respawn Recap](https://modrinth.com/mod/respawn-recap): hard → easy
- [Item Glint](https://modrinth.com/mod/item-glint): hard → easy
- [Family Tree: Animal Breeding & Lineage](https://modrinth.com/mod/familytree): hard → partial
- [Hydrogen Performance](https://modrinth.com/mod/hydrogen-performance): hard → partial
- [ColorBlindness Client](https://modrinth.com/mod/colorblindness-client): hard → easy
- [Toggleable Pie Chart](https://modrinth.com/mod/toggleablepiechart): hard → easy
- [Mirror](https://modrinth.com/mod/reflective-mirror): hard → partial
- [Battle Music](https://modrinth.com/mod/battle-music): hard → easy
- [SafeCrystal](https://modrinth.com/mod/safecrystals): partial → easy
- [Endless Stacks](https://modrinth.com/mod/endless-stacks): hard → partial
- [360 FOV](https://modrinth.com/mod/360-fov): hard → easy
- [Friendly Fire](https://modrinth.com/mod/friendly-fire-better): partial → easy
- [CritTweaks](https://modrinth.com/mod/crittweaks): partial → easy
- [Meticulous](https://modrinth.com/mod/meticulous): partial → easy
- [Aspect Alchemy](https://modrinth.com/mod/aspect-alchemy): hard → partial
- [Hold F5](https://modrinth.com/mod/hold-f5): hard → easy
- [Lumina](https://modrinth.com/mod/lumina-fullbright): partial → easy
- [The Little Guys](https://modrinth.com/mod/the-little-guys): hard → easy
- [Velorise Simple Map](https://modrinth.com/mod/velorise-simple-map): hard → easy
- [Glint & Glamour](https://modrinth.com/mod/glint-and-glamour): hard → partial
- [Minegenshin](https://modrinth.com/mod/minegenshin): hard → partial
- [PingLess Attack Indicator](https://modrinth.com/mod/pingless-attack-indicator): partial → hard
- [VFXWeaver](https://modrinth.com/mod/vfxweaver-api): hard → easy
- [AE2 ScreenShot](https://modrinth.com/mod/ae2-screenshot): hard → partial
- [Clientify](https://modrinth.com/mod/clientify): hard → easy
- [StrippingToggle](https://modrinth.com/mod/strippingtoggle): partial → easy
- [Forgeweave](https://modrinth.com/mod/forgeweave): hard → partial
- [Graveless](https://modrinth.com/mod/graveless): hard → partial
- [Tritium Music](https://modrinth.com/mod/tritium-music): hard → partial
- [Paint And Seek](https://modrinth.com/mod/paint-and-seek): hard → easy
- [Durability Plus (Updated)](https://modrinth.com/mod/durability-plus-updated): partial → easy
- [Automatic replacement](https://modrinth.com/mod/automatic-replacement): hard → partial
- [Client Chat Channels](https://modrinth.com/mod/client-chat-channels): partial → easy
- [SneakSprint Toggle](https://modrinth.com/mod/sneaksprint-toggle): hard → easy
- [Don't Break Your Tools!](https://modrinth.com/mod/dont-break-your-tools): partial → easy
- [Toolbot](https://modrinth.com/mod/toolbot): partial → easy
- [NeoForged Velocity Support](https://modrinth.com/mod/neoforged-velocity-support): hard → partial
- [Jasmine Client](https://modrinth.com/mod/jasmine): hard → partial
- [Xp Orb Trails](https://modrinth.com/mod/xporbtrails): hard → partial
- [Soft Deepslate](https://modrinth.com/mod/soft-deepslate): partial → easy
- [Hide Password](https://modrinth.com/mod/hide-password): partial → easy
- [Increased Chat Height](https://modrinth.com/mod/increased-chat-height): partial → easy
- [Craft End Portal](https://modrinth.com/mod/craft-end-portal): easy → fully portable with Hopper
- [Area Hints](https://modrinth.com/mod/area-hints): hard → partial
- [Challenge Craft – Challenge Runs & Lockout Bingo](https://modrinth.com/mod/challenge_craft): hard → easy
- [WaveyElytra](https://modrinth.com/mod/waveyelytra): hard → easy
- [Loot Journal](https://modrinth.com/mod/lootjournal): partial → easy
- [Defalt's Block Selector](https://modrinth.com/mod/defalts-block-selector): easy → partial
- [TickSound](https://modrinth.com/mod/ticksound): partial → easy
- [Flashback Export Extras](https://modrinth.com/mod/flashback-export-extras): hard → partial
- [Advanced Explosions](https://modrinth.com/mod/advanced-explosions): hard → partial
- [Mugann](https://modrinth.com/mod/mugann): hard → partial
- [LavaSweeper](https://modrinth.com/mod/lavasweeper): partial → fully portable with Hopper
- [Enchanted Enchanting Table](https://modrinth.com/mod/enchanted-enchanting-table): easy → partial
- [Wireless Redstone: RedstoneLink-makomi](https://modrinth.com/mod/redstonelink-makomi): hard → easy
- [Squall](https://modrinth.com/mod/squall): hard → easy
- [iamzombieq](https://modrinth.com/mod/iamzombieq): hard → easy
- [Low Latency](https://modrinth.com/mod/low-latency): hard → partial
- [Exposure-Unofficial](https://modrinth.com/mod/exposure-unofficial): hard → partial
- [Firewall](https://modrinth.com/mod/firewall): hard → partial
- [Vanilla Client](https://modrinth.com/mod/vanillaclient): hard → easy
- [Firesight](https://modrinth.com/mod/firesight): hard → partial
- [Sneaker](https://modrinth.com/mod/sneaker): partial → easy
- [Lovely Bites](https://modrinth.com/mod/lovely-bites): partial → easy
- [Elytra Swapper +](https://modrinth.com/mod/elytra-swapper-mrdefault): partial → easy
- [NBT Tools](https://modrinth.com/mod/nbt-tools): partial → easy
- [Smart Mobs ai](https://modrinth.com/mod/smart-mobs-ai): hard → partial
- [HutierTagger](https://modrinth.com/mod/hutiertagger): partial → easy
- [InstaLoad](https://modrinth.com/mod/instaload): hard → easy
- [SpearAnimationJab Fix](https://modrinth.com/mod/spearanimationjab-fix): partial → easy
- [npc2](https://modrinth.com/mod/npc2): hard → partial
- [Disable Animations](https://modrinth.com/mod/disable-animations): partial → easy
- [Text Placeholder API (Neoforge edition)](https://modrinth.com/mod/tpan): hard → easy
- [Elytra Lock](https://modrinth.com/mod/elytralock): partial → easy
- [Riftbone](https://modrinth.com/mod/riftbone): hard → easy
- [Return By Death Fabric](https://modrinth.com/mod/return-by-death-fabric): hard → partial
- [Immersive Loading](https://modrinth.com/mod/immersive-loading): hard → easy
- [Verity Disk](https://modrinth.com/mod/verity-disk): partial → easy
- [Better Chainmail](https://modrinth.com/mod/better-chainmail): partial → easy
- [WorldEdit: Numeric IDs Renewed](https://modrinth.com/mod/worldeditnum): partial → easy
- [Multi Language Item Search](https://modrinth.com/mod/multilangsearch): partial → easy
- [ColorMixing](https://modrinth.com/mod/colormixing): fully portable with Hopper → partial
- [Wick](https://modrinth.com/mod/wick-lights): hard → easy
- [DryEye](https://modrinth.com/mod/dryeye): hard → easy
- [Might Makes Everything](https://modrinth.com/mod/might_makes_everything): hard → partial
- [Tupenter](https://modrinth.com/mod/tupenter): partial → easy
- [Kawaii](https://modrinth.com/mod/kawaii): hard → partial
- [QoL 27](https://modrinth.com/mod/qol27): partial → easy
- [Tier It](https://modrinth.com/mod/tier-it): hard → easy
- [uncap render distance](https://modrinth.com/mod/uncam-render-distance): hard → partial
- [Polypheides Resolution Scaler](https://modrinth.com/mod/polypheides-resolution-scaler): hard → easy
- [Smile's XP Storage](https://modrinth.com/mod/smiles-xp-storage): easy → partial
- [Lia's Better Offhand](https://modrinth.com/mod/lias-better-offhand): partial → easy
- [Golden Dandelion Indicator](https://modrinth.com/mod/golden-dandelion-indicator): partial → easy
- [SubSens](https://modrinth.com/mod/subsens): partial → easy
- [eeeeeeeeee](https://modrinth.com/mod/eeeee): hard → can't port (license)
- [HUD Layout Editor](https://modrinth.com/mod/hud-layout-editor): hard → easy
- [Tradecycle Finder](https://modrinth.com/mod/tradecycle-finder): partial → easy
- [Extended Weather Radius](https://modrinth.com/mod/extended-weather-radius): partial → easy
- [ElytraFlow](https://modrinth.com/mod/elytraflow): partial → easy
- [AnvilCraftDogePlus](https://modrinth.com/mod/anvilcraft_doge_plus): hard → partial
- [cascade](https://modrinth.com/mod/cascademc): hard → easy
- [MiClient](https://modrinth.com/mod/miclient): hard → easy
- [hudified](https://modrinth.com/mod/hudified): hard → easy
- [Chroma Studio](https://modrinth.com/mod/chroma-studio): hard → partial
- [Ransom(A90)](https://modrinth.com/mod/ransom): hard → easy
- [Dualist](https://modrinth.com/mod/dualist): partial → easy
- [Elytra HUD (from MFS 2020) Rework](https://modrinth.com/mod/elytra-hud-rework): partial → easy
- [Easier Wood Creations](https://modrinth.com/mod/easier-wood-creations): partial → easy
- [Second Chance](https://modrinth.com/mod/second-chance): partial → easy
- [Server list in pause menu](https://modrinth.com/mod/server-list-in-pause-menu): partial → easy
- [Voidstain Hypoidol](https://modrinth.com/mod/voidstain-hypoidol): hard → easy
- [Fork Client](https://modrinth.com/mod/fork-client): hard → easy
- [Infinizoom](https://modrinth.com/mod/infinizoom): can't port (license) → easy
- [Craftable Spawn Eggs](https://modrinth.com/mod/craftable-eggs): partial → easy
- [soyaTierTagger](https://modrinth.com/mod/soyatiertagger): partial → easy
- [Flutter](https://modrinth.com/mod/flutterflies): hard → easy
- [Vaulting](https://modrinth.com/mod/vaulting): partial → easy
- [Let Me See See (Your Code)](https://modrinth.com/mod/let-me-see-see-your-code): hard → partial
- [DripStone Recipe FIX](https://modrinth.com/mod/dripstonerecipefix): fully portable with Hopper → partial
- [EnhanceM](https://modrinth.com/mod/enhancem): partial → easy
- [Potions Stack](https://modrinth.com/mod/potions-stack): hard → easy
- [Floatory](https://modrinth.com/mod/floatory): hard → partial
- [ChatAddons](https://modrinth.com/mod/chatlookup): partial → easy
- [Terracotta Client](https://modrinth.com/mod/terracotta-client): hard → partial
- [Easy Monster Spawner](https://modrinth.com/mod/easy-monster-spawner): partial → easy
- [Clutter and Homes](https://modrinth.com/mod/clutter-and-homes): partial → easy
- [Easy Phantom Membrane](https://modrinth.com/mod/easy-phantom-membrane): partial → easy
- [Totem Flight](https://modrinth.com/mod/totem_flight): partial → easy
- [Tenth Slot](https://modrinth.com/mod/tenth-slot): partial → easy
- [Slime No More](https://modrinth.com/mod/slimenomore): hard → easy
- [SharpnessTooltipFix](https://modrinth.com/mod/sharpnesstooltipfix): partial → easy
- [Sprint By Default](https://modrinth.com/mod/sprint-by-default): partial → easy
- [Tellurium](https://modrinth.com/mod/tellurium): hard → easy
- [Stab Animation Restorer](https://modrinth.com/mod/stab-animation-restorer): partial → easy
- [Potassium](https://modrinth.com/mod/doves-enderite): hard → partial
- [HarderCover](https://modrinth.com/mod/hardercover): hard → partial
- [ListMore](https://modrinth.com/mod/listmore): hard → partial
- [DNDLN's Wool to Strings](https://modrinth.com/mod/dndlns-wool-to-strings): partial → easy
- [Pie Chart Ban](https://modrinth.com/mod/pie-chart-ban): hard → easy
- [Netherite Plated Elytra](https://modrinth.com/mod/netherite-plated-elytra): can't port (license) → partial
- [Patternium](https://modrinth.com/mod/patternium): partial → easy
- [Hide Pause Menu](https://modrinth.com/mod/hide-pause-menu): partial → easy
- [Quartermaster](https://modrinth.com/mod/quartermaster): partial → easy
- [Faktocraft](https://modrinth.com/mod/faktocraft): hard → partial
- [Optical (Camera Tweaks)](https://modrinth.com/mod/optical): partial → easy
- [Hold to Sprint](https://modrinth.com/mod/hold-to-sprint): partial → easy
- [Auto-Elytra-Switch](https://modrinth.com/mod/auto-elytra-switch): partial → easy
- [Beaconator](https://modrinth.com/mod/beaconator): hard → easy
- [RealAPI](https://modrinth.com/mod/realapi): hard → partial
- [AutoComplete](https://modrinth.com/mod/autocomplete-2): partial → easy
- [DebugBridge](https://modrinth.com/mod/debugbridge): hard → partial
- [BetterMiner](https://modrinth.com/mod/betterminer): partial → easy
- [Absolute Cinema Camera](https://modrinth.com/mod/absolute-cinema-camera): hard → partial
- [CozyBirds](https://modrinth.com/mod/cozybirds): hard → easy
- [Rift Gun](https://modrinth.com/mod/rift-gun): partial → hard
- [Command Escape](https://modrinth.com/mod/commandescape): partial → easy
- [Simple Expanded Crafting Recipes](https://modrinth.com/mod/simple-expanded-crafting-recipes): partial → easy
- [Beautiful Text](https://modrinth.com/mod/beautiful-text): partial → easy
- [Clear Sight](https://modrinth.com/mod/clear-sight): hard → partial
- [No Drift](https://modrinth.com/mod/no-drift): partial → easy
- [Screenshot Studio](https://modrinth.com/mod/screenshot-studio): hard → easy
- [NCControlUtils](https://modrinth.com/mod/nccontrolutils): partial → easy
- [Client Base](https://modrinth.com/mod/client_base): partial → easy
- [Chat Calc](https://modrinth.com/mod/chat-calc-updated): partial → easy
- [Tricky Trails: Missing Blocks & Items](https://modrinth.com/mod/tricky-trails-missing-blocks-items): partial → easy
- [Totem Guardian](https://modrinth.com/mod/totem-guardian): partial → easy
- [Ascension](https://modrinth.com/mod/perfect-ascension): hard → partial
- [Keep Swimming](https://modrinth.com/mod/keep-swimming): partial → easy
- [Isometry](https://modrinth.com/mod/isometry): hard → partial
- [Refract (hand chams)](https://modrinth.com/mod/refract-hands): hard → easy
- [Essential Mod²](https://modrinth.com/mod/essential-2): hard → partial
- [Fall Potion](https://modrinth.com/mod/fall-potion): partial → easy
- [Hidden Beacon HUD And Particles](https://modrinth.com/mod/hbhap): partial → easy
- [Advanced GUI Manager](https://modrinth.com/mod/advanced-gui-manager): hard → easy
- [Acceleration](https://modrinth.com/mod/acceleration): partial → easy
- [NBTSize](https://modrinth.com/mod/nbtsize): partial → easy
- [Forced F1](https://modrinth.com/mod/forced-f1): partial → easy
- [Nifte Mod](https://modrinth.com/mod/nifte): partial → easy
- [f3-sides](https://modrinth.com/mod/f3-sides): hard → partial
- [Sky Bubble](https://modrinth.com/mod/sky-bubble): hard → easy
- [Sniffa Studio Event Mod](https://modrinth.com/mod/sniffa-hideandseek): hard → partial
- [DNDLN's Craftable Cobweb](https://modrinth.com/mod/dndlns-craftable-cobweb): partial → easy
- [Eggs For Breakfast](https://modrinth.com/mod/eggs-for-breakfast): partial → easy
- [Pantry](https://modrinth.com/mod/pantry): hard → partial
- [Accessories (Unofficial Fabric Port)](https://modrinth.com/mod/accessories-unofficial-fabric-port): hard → partial
- [Math In chat](https://modrinth.com/mod/math-in-chat): partial → easy
- [ItemsAdderAdvancedTooltip](https://modrinth.com/mod/iaat): partial → easy
- [Random Placement Lite](https://modrinth.com/mod/random-placement-lite): partial → easy
- [Block UN-renderer](https://modrinth.com/mod/block-unrenderer): hard → easy
- [BlockExporter - Icon Export Tool](https://modrinth.com/mod/blockexporter): hard → easy
- [Skylist](https://modrinth.com/mod/skylist): partial → easy
- [Simple Flight Rings](https://modrinth.com/mod/simple-flight-rings): hard → partial
- [Modern Arsenal: Guns](https://modrinth.com/mod/modern-arsenal): hard → easy
- [Vanilla Fullbright](https://modrinth.com/mod/gamma5): partial → easy
- [hypixel chats](https://modrinth.com/mod/hypixel-chats): partial → easy
- [Chat Selection](https://modrinth.com/mod/chat-selection): partial → easy
- [OregClient](https://modrinth.com/mod/oregclient): hard → easy
- [VRCamera](https://modrinth.com/mod/vrcamera): hard → partial
- [Just Enough Accidents (JEA)](https://modrinth.com/mod/just-enough-accidents): hard → partial
- [HotbarReplace (Unofficial port)](https://modrinth.com/mod/hotbarreplace-port): partial → easy
- [Anvil Evolution](https://modrinth.com/mod/anvil-evolution): easy → partial
- [No Chat Autofocus](https://modrinth.com/mod/nochatautofocus): partial → easy
- [No Combat Elytra](https://modrinth.com/mod/johnseagull-no-combat-elytra): partial → easy
- [Chat-ulator](https://modrinth.com/mod/chat-ulator): partial → easy
- [Target Entity](https://modrinth.com/mod/target-entity): hard → easy
- [Assorted Hangeables](https://modrinth.com/mod/assorted-hangeables): hard → partial
- [Tutla Client](https://modrinth.com/mod/tutla-client): hard → partial
- [Exposure-Unofficial Port](https://modrinth.com/mod/exposure-unofficial-port): hard → partial
- [MonoAudio](https://modrinth.com/mod/monoaudio): partial → easy
- [Don't hit me](https://modrinth.com/mod/dont-hit-me-mod): partial → easy
- [Jabs Fixed Transport](https://modrinth.com/mod/jabs-fixed-transport): hard → partial
- [PPL Global chat](https://modrinth.com/mod/ppl-global-chat): partial → easy
- [RandomSize](https://modrinth.com/mod/randomsize): partial → easy
- [SoundSight](https://modrinth.com/mod/soundsight): hard → easy
- [Visual Data Size](https://modrinth.com/mod/visual-data-size): can't port (license) → easy
- [-DoubleJump-](https://modrinth.com/mod/doublejump): partial → easy
- [Avali Nexus](https://modrinth.com/mod/avalinexus): hard → partial
- [ShulkerLayers](https://modrinth.com/mod/shulkerlayers): partial → easy
- [Toolshot](https://modrinth.com/mod/toolshot): hard → partial
- [Chromatic aberration mod](https://modrinth.com/mod/chromatic-aberration-mod): hard → easy
- [Hendrix's Better Chaos Cubed](https://modrinth.com/mod/hendrixs-better-chaos-cubed): partial → easy
- [Welcome+](https://modrinth.com/mod/welcomeplus): partial → easy
- [Acro Fpv](https://modrinth.com/mod/acro-fpv): hard → easy
- [Cukkoo's Quality of Life](https://modrinth.com/mod/cukkoos-quality-of-life): hard → easy
- [More Debug Info!](https://modrinth.com/mod/moref3): hard → partial
- [Freecam (MoonVale)](https://modrinth.com/mod/freecam-moonvale): partial → easy
- [Window to Reality](https://modrinth.com/mod/window-to-reality): hard → easy
- [RemoveDeepDark](https://modrinth.com/mod/removedeepdark): partial → easy
- [Mending Tracker](https://modrinth.com/mod/mending-tracker): hard → easy
- [Miner Creepers](https://modrinth.com/mod/miner-creepers): hard → easy
- [Safer Bed](https://modrinth.com/mod/safer-bed): partial → easy
- [Jacob's Tapes](https://modrinth.com/mod/jacobs-video-tapes): hard → partial
- [[CENSOR]](https://modrinth.com/mod/censor-timtimoti1): hard → easy
- [No combat Logging](https://modrinth.com/mod/no-combat-logging): partial → easy
- [FOVEffects+](https://modrinth.com/mod/foveffectsplus): partial → easy
- [Random Placement](https://modrinth.com/mod/random-placement): partial → easy
- [SSH's Server Tabs](https://modrinth.com/mod/sshs-server-tabs): partial → easy
- [Mac Integration](https://modrinth.com/mod/mac-integration): hard → partial
- [ImproveMyMenus](https://modrinth.com/mod/improvemymenus): hard → partial
- [Automatic Tools Swapping](https://modrinth.com/mod/automatic-tools-swapping): partial → easy
- [FotoGenic](https://modrinth.com/mod/fotogenic): hard → partial
- [x3d map](https://modrinth.com/mod/x3d-map): hard → partial
- [DoubaoAI](https://modrinth.com/mod/doubaoai): hard → partial
- [Forged in Blocks](https://modrinth.com/mod/forged-in-blocks): partial → easy
- [Only Silk Touch Ender Chest](https://modrinth.com/mod/only-silk-touch-ender-chest): error → easy
- [Doublejump](https://modrinth.com/mod/vanilla-double-jump): partial → easy
- [PlayerActionLogger (PAL)](https://modrinth.com/mod/playeractionlogger): hard → easy
- [Tradable Discs](https://modrinth.com/mod/tradable-discs): partial → easy
- [PetMod](https://modrinth.com/mod/petmod): hard → easy
- [F3 Editor](https://modrinth.com/mod/f3-editor): hard → partial
- [Ghilliesuit](https://modrinth.com/mod/ghilliesuit): partial → easy
- [EdgelessChatScreen rework](https://modrinth.com/mod/ecs-rework): hard → easy
- [No Mining Without Tools](https://modrinth.com/mod/nmwt): partial → easy
- [Hreturn](https://modrinth.com/mod/hreturn): partial → easy
- [Chat autocomplete](https://modrinth.com/mod/chat-autocomplete): partial → easy
- [Disable Totems](https://modrinth.com/mod/disable-totems): hard → easy
- [Doublejump enchant](https://modrinth.com/mod/doublejump-enchant): partial → easy
- [Keep Me Sprinted!](https://modrinth.com/mod/keep-me-sprinted): partial → easy
- [Smart Maid](https://modrinth.com/mod/smartmaid): hard → partial
- [Soft Curtains](https://modrinth.com/mod/soft-curtains): partial → easy
- [Graceful Mining](https://modrinth.com/mod/graceful-mining): partial → easy
- [Locatix](https://modrinth.com/mod/locatix): hard → partial
- [DIfficulty Overhaul](https://modrinth.com/mod/difficulty-overhaul): hard → easy
- [Bauen](https://modrinth.com/mod/bauen): partial → easy
- [Frencore's Silkbound](https://modrinth.com/mod/frencores-silkbound): partial → easy
- [Variable Sprint](https://modrinth.com/mod/variablesprint): partial → easy
- [SeedVerse](https://modrinth.com/mod/seedverse): hard → easy
- [Inventory Manager](https://modrinth.com/mod/johnseagull-inventory-manager): partial → easy
- [Flight Potions](https://modrinth.com/mod/flight-potions): partial → easy
- [Polite Creeper](https://modrinth.com/mod/polite-creeper): hard → easy
- [Gourmand](https://modrinth.com/mod/gourmand): hard → partial
- [Shareware Vision](https://modrinth.com/mod/shareware): hard → easy
- [Breaking Minecraft](https://modrinth.com/mod/breaking-minecraft): hard → easy
- [PlayerTagger](https://modrinth.com/mod/playertagger): hard → easy
- [Flight Disabler](https://modrinth.com/mod/flight-disabler): partial → easy
- [The Pirate Islands](https://modrinth.com/mod/the-pirate-islands): easy → partial
- [No Projectile I-Frames](https://modrinth.com/mod/no-projectile-i-frames): partial → easy
- [Insanity Difficulty](https://modrinth.com/mod/insanity-difficulty): hard → easy
- [Fortune on Netherite](https://modrinth.com/mod/fortune-on-netherite): partial → easy
- [old Elytra recipe](https://modrinth.com/mod/old-elytra-recipe): fully portable with Hopper → partial
- [Cold Sweat Refabricated](https://modrinth.com/mod/cold-sweat-refabricated): hard → partial
- [Camo Craft](https://modrinth.com/mod/camocraft): hard → easy
- [Harvest Enchantment Mod](https://modrinth.com/mod/harvest-enchantment-mod): partial → easy
- [Harvesting Enchantment](https://modrinth.com/mod/harvesting-enchantment): partial → easy
- [Cleaner-UI](https://modrinth.com/mod/cleaner-ui): hard → partial
- [FriendChat](https://modrinth.com/mod/friendchat): partial → easy
- [Creeper warning](https://modrinth.com/mod/creeper-warning-gtgmc8): hard → easy
- [Instamine Cooldown](https://modrinth.com/mod/instamine-cooldown): partial → easy
- [Player Ping](https://modrinth.com/mod/player.ping): partial → easy
- [Medieval Progression](https://modrinth.com/mod/medieval-progression): partial → easy
- [at://craft](https://modrinth.com/mod/atcraft): partial → easy
- [LqDFx's Peaceful Bliss](https://modrinth.com/mod/lqdfxs-peaceful-bliss): easy → partial
- [Dark and Darker](https://modrinth.com/mod/dark-and-darker): hard → easy
- [Skyblock LOD](https://modrinth.com/mod/skyblock-lod): hard → partial
- [Precise Cushion Placement](https://modrinth.com/mod/precise-cushion-placement): partial → easy
- [Complete Blindness](https://modrinth.com/mod/complete-blindness): partial → easy
- [Hold Your Buttons](https://modrinth.com/mod/hold-your-buttons): partial → easy
- [Scotopic: A Darkness Mod](https://modrinth.com/mod/scotopic): hard → easy
- [Smooth GUI](https://modrinth.com/mod/smoothgui): hard → easy
- [ChatCalc My first Mod](https://modrinth.com/mod/chatcalc-my-first-mod): partial → easy
- [rotationswitcher](https://modrinth.com/mod/rotationswitcher): partial → easy
- [Vegan Pledge - No Meat & No Animal Hits! (Client-Side)](https://modrinth.com/mod/vegan-pledge-no-meat-no-animal-hits-client-side): partial → easy
- [F3 Fix](https://modrinth.com/mod/f3-fix): hard → partial
- [Simple Coords Copy](https://modrinth.com/mod/simple-coords-copy): easy → can't port (license)
- [rings](https://modrinth.com/mod/rings-shipidy): hard → partial
- [Chat Toggles](https://modrinth.com/mod/chat-toggles): partial → easy
- [Ostrich Core (Walruses)](https://modrinth.com/mod/ostrich-core-walruses): partial → easy
- [Oreo Sushi](https://modrinth.com/mod/oreo-sushi): partial → easy
- [Panda Paintings](https://modrinth.com/mod/panda-paintings): partial → easy
- [BlackStep](https://modrinth.com/mod/blackstep): partial → easy
- [Simple Elytra Recipe](https://modrinth.com/mod/simple-elytra-recipe): partial → easy
- [Simple dirt tools](https://modrinth.com/mod/simple-dirt-tools): partial → easy
- [Visual Share](https://modrinth.com/mod/visual-share): hard → partial
- [Bedrock Elytra Brake](https://modrinth.com/mod/bedrock-elytra-brake): partial → easy
- [Project Infinity (coord64)](https://modrinth.com/mod/coord64): hard → can't port (license)
- [FarmMergeCraft](https://modrinth.com/mod/farmmergecraft): hard → partial
- [Quick Menu](https://modrinth.com/mod/quickmenu): hard → easy
- [Send with Shift](https://modrinth.com/mod/send-with-shift): partial → easy
- [Little Foods](https://modrinth.com/mod/little-foods): partial → easy
- [Seasons](https://modrinth.com/mod/living-seasons): hard → easy
- [QuickMessage](https://modrinth.com/mod/quickmessage): partial → easy
- [Aechronis Essentials](https://modrinth.com/mod/aechronis-essentials): hard → easy
- [no iron golem poppy drops](https://modrinth.com/mod/no-poppys-anymore-from-golems): partial → easy
- [Ancient Tech](https://modrinth.com/mod/ancient-tech): hard → partial
- [Progress music disc](https://modrinth.com/mod/progress-music-disc): partial → easy
- [Piano discs](https://modrinth.com/mod/pianodiscs): partial → easy
- [Jon's Anchored Inventories](https://modrinth.com/mod/jons-anchored-inventories): hard → partial
- [no-teleport](https://modrinth.com/mod/no-teleport): partial → easy
- [golden pumpkin pie](https://modrinth.com/mod/golden-pumpkin-pie): partial → easy
- [downtime](https://modrinth.com/mod/downtime): hard → partial
- [Friendly Creeper](https://modrinth.com/mod/friendly-creeper-akbaqer): hard → easy
- [CleanCoords](https://modrinth.com/mod/cleancoords): partial → easy
- [Csone Mod](https://modrinth.com/mod/csone-mod): hard → partial
- [DaPiCuLib](https://modrinth.com/mod/dapiculib): hard → partial
- [Panorama Manager](https://modrinth.com/mod/panorama-manager): hard → easy
- [Better Day Counters](https://modrinth.com/mod/better-day-counters): hard → easy
- [Premium Eggs](https://modrinth.com/mod/premium-eggs): partial → easy

Unknown classes across all mods: 35838 before, 35661 after (177 fewer).

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.server.level.ServerPlayer` | 629 | `startRiding` (51), `onClimbable` (36), `hasCorrectToolForDrops` (31), `resetLastActionTime` (30), `isSwimming` (26), `getDimensions` (23) |
| `net.minecraft.server.level.ServerLevel` | 381 | `findFreePosition` (48), `containsAnyLiquid` (30), `getStructureManager` (27), `getFreeMapId` (20), `getData` (18), `hasNearbyAlivePlayer` (16) |
| `net.minecraft.world.level.Level` | 292 | `hasSignal` (31), `noBlockCollision` (28), `containsAnyLiquid` (23), `globalLevelEvent` (15), `isAreaLoaded` (14), `getDirectSignal` (13) |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 271 | `getAdvancements` (56), `levels` (37), `searchTrees` (27), `getLevel` (27), `getPlayerInfoIgnoreCase` (21), `getLocalGameProfile` (18) |
| `net.minecraft.server.MinecraftServer` | 263 | `getStructureManager` (31), `sendSystemMessage` (29), `getSingleplayerProfile` (28), `executeIfPossible` (23), `getPlayerNames` (17), `getMotd` (16) |
| `net.minecraft.world.item.Item` | 205 | `mineBlock` (46), `getUseDuration` (25), `getUseAnimation` (24), `hashCode` (16), `getBarColor` (16), `isBarVisible` (15) |
| `net.minecraft.world.effect.MobEffect` | 164 | `getColor` (63), `addAttributeModifier` (49), `createModifiers` (22), `isInstantenous` (19), `removeAttributeModifiers` (18), `addAttributeModifiers` (15) |
| `net.minecraft.world.entity.PathfinderMob` | 162 | `travel` (27), `canAttack` (18), `snapTo` (14), `getPassengerRidingPosition` (14), `distanceTo` (12), `lookAt` (10) |
| `net.minecraft.client.gui.Gui` | 135 | `setOverlayMessage` (52), `setTitle` (18), `getGuiTicks` (14), `extractDeferredSubtitles` (12), `setSubtitle` (12), `setTimes` (12) |
| `net.minecraft.client.Camera` | 134 | `getViewRotationProjectionMatrix` (33), `getNearPlane` (29), `<init>` (22), `isPanoramicMode` (18), `getViewRotationMatrix` (15), `yaw` (14) |
| `net.minecraft.world.item.enchantment.EnchantmentHelper` | 133 | `getDamageProtection` (24), `modifyKnockback` (20), `doPostAttackEffectsWithItemSourceOnBreak` (18), `getFishingLuckBonus` (17), `getFishingTimeReduction` (17), `getEnchantmentCost` (13) |
| `net.minecraft.client.server.IntegratedServer` | 120 | `submit` (22), `getAverageTickTimeNanos` (12), `isRunning` (11), `getPort` (9), `setUsesAuthentication` (8), `isShutdown` (6) |
| `net.minecraft.client.player.AbstractClientPlayer` | 118 | `isRemoved` (17), `isInvisibleTo` (15), `xOld` (13), `yOld` (13), `zOld` (13), `getAttribute` (9) |
| `net.minecraft.world.level.WorldGenLevel` | 117 | `getRandom` (30), `getHeightmapPos` (27), `addFreshEntityWithPassengers` (26), `getCurrentDifficultyAt` (24), `dimensionType` (8), `hasChunkAt` (6) |
| `net.minecraft.client.model.player.PlayerModel` | 110 | `<init>` (88), `renderToBuffer` (14), `getHead` (8), `translateToHead` (6), `getArm` (6), `renderType` (4) |
| `net.minecraft.stats.Stats` | 108 | `WALK_ONE_CM` (15), `DAMAGE_DEALT` (13), `DAMAGE_BLOCKED_BY_SHIELD` (9), `DAMAGE_TAKEN` (9), `PLAYER_KILLS` (9), `INSPECT_HOPPER` (9) |
| `net.minecraft.client.gui.Hud` | 107 | `extractDeferredSubtitles` (33), `getDebugOverlay` (22), `setNowPlaying` (14), `getWaypointStyles` (13), `leftHeight` (8), `getCameraPlayer` (5) |
| `net.minecraft.client.multiplayer.PlayerInfo` | 104 | `getGameMode` (70), `showHat` (26), `<init>` (15), `getTabListOrder` (12), `setTabListDisplayName` (6), `hasVerifiableChat` (6) |
| `net.minecraft.world.level.ServerLevelAccessor` | 102 | `getCurrentDifficultyAt` (38), `canSeeSky` (27), `getBrightness` (24), `getSeaLevel` (15), `getMinY` (12), `getChunk` (10) |
| `net.minecraft.client.animation.KeyframeAnimations` | 100 | `posVec` (100) |
| `net.minecraft.world.level.chunk.LevelChunk` | 99 | `getInhabitedTime` (19), `findBlocks` (15), `getAllStarts` (15), `getFluidState` (13), `getAllReferences` (12), `getStartForStructure` (8) |
| `net.minecraft.commands.CommandSourceStack` | 94 | `getRotation` (30), `getUnsidedLevel` (26), `getOnlinePlayerNames` (9), `enabledFeatures` (8), `checkPermission` (8), `source` (8) |
| `net.minecraft.client.renderer.LevelRenderer` | 92 | `collectPerFrameRenderThreadGizmos` (16), `hasRenderedAllSections` (15), `setBlocksDirty` (9), `entityRenderDispatcher` (7), `resize` (5), `nearbyVisibleSections` (5) |
| `net.minecraft.world.level.material.Fluid` | 90 | `getFluidType` (50), `<init>` (24), `getLightEmission` (9), `getDescription` (8), `getSound` (7), `getAmount` (5) |
| `net.minecraft.client.player.RemotePlayer` | 83 | `<init>` (71), `setYRot` (6), `yBodyRot` (6), `setPos` (6), `getSkin` (6), `getEntityData` (6) |
| `net.minecraft.world.entity.player.Inventory` | 82 | `getMaxStackSize` (37), `createInventoryUpdatePacket` (14), `save` (9), `getSlot` (8), `spliterator` (4), `stillValid` (4) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 82 | `broadcastFullState` (28), `quickMoveStack` (12), `getQuickcraftMask` (10), `checkContainerSize` (9), `getQuickcraftType` (5), `hashCode` (5) |
| `net.minecraft.gizmos.GizmoProperties` | 81 | `setAlwaysOnTop` (75), `persistForMillis` (7), `fadeOut` (2) |
| `net.minecraft.world.item.BucketItem` | 81 | `getContent` (32), `content` (26), `getEmptySuccessItem` (15), `checkExtraContent` (10), `appendHoverText` (4), `useOn` (4) |
| `net.minecraft.world.level.chunk.ChunkAccess` | 81 | `getInhabitedTime` (12), `setBlockEntity` (11), `removeBlockEntity` (8), `findBlocks` (8), `markPosForPostprocessing` (6), `getData` (6) |
| `net.minecraft.network.protocol.game.ClientboundSetTitlesAnimationPacket` | 79 | `<init>` (74) |
| `net.minecraft.client.particle.SingleQuadParticle$Layer` | 78 | `<init>` (34), `bySprite` (19), `textureAtlasLocation` (15), `translucent` (12), `TRANSLUCENT_TERRAIN` (11), `OPAQUE_TERRAIN` (6) |
| `net.minecraft.world.level.block.entity.BlockEntity` | 75 | `getPersistentData` (30), `getData` (9), `setComponents` (8), `setData` (8), `hashCode` (6), `removeData` (6) |
| `net.minecraft.client.gui.components.AbstractWidget` | 74 | `setRectangle` (28), `isHoveredOrFocused` (18), `getAlpha` (6), `hashCode` (5), `getCurrentFocusPath` (4), `visitWidgets` (3) |
| `net.minecraft.world.inventory.ContainerInput` | 74 | `ordinal` (50), `name` (14), `equals` (9), `id` (7), `hashCode` (4), `STREAM_CODEC` (2) |
| `net.minecraft.world.attribute.BedRule` | 73 | `canSleep` (22), `CAN_SLEEP_WHEN_DARK` (17), `explodes` (15), `destroyOnUse` (15), `canSetSpawn` (14), `<init>` (12) |
| `net.minecraft.world.level.LevelAccessor` | 73 | `holderOrThrow` (55), `setBlockAndUpdate` (6), `getClass` (4), `containsAnyLiquid` (3), `getSkyDarken` (3), `getUncachedNoiseBiome` (2) |
| `net.minecraft.world.level.block.entity.BaseContainerBlockEntity` | 73 | `preRemoveSideEffects` (17), `collectImplicitComponents` (12), `applyImplicitComponents` (12), `getBlockPos` (9), `canPlaceItem` (9), `triggerEvent` (8) |
| `net.minecraft.world.ticks.LevelTickAccess` | 73 | `hasScheduledTick` (58), `willTickThisTick` (15), `schedule` (6), `count` (1) |
| `net.minecraft.world.item.enchantment.Enchantment` | 72 | `matchingSlot` (22), `getMaxCost` (16), `equals` (8), `modifyDamageProtection` (8), `toString` (7), `damageContext` (6) |
| `net.minecraft.core.particles.DustParticleOptions` | 71 | `REDSTONE` (58), `getColor` (12), `getScale` (6), `REDSTONE_PARTICLE_COLOR` (1) |
| `net.minecraft.core.component.DataComponentType` | 69 | `toString` (25), `equals` (25), `streamCodec` (12), `PERSISTENT_CODEC` (4), `VALUE_MAP_CODEC` (4), `getClass` (2) |
| `net.minecraft.world.entity.projectile.throwableitemprojectile.Snowball` | 69 | `<init>` (42), `level` (14), `getOwner` (14), `shoot` (11), `setPos` (8), `onHitEntity` (8) |
| `net.minecraft.world.inventory.InventoryMenu` | 68 | `broadcastFullState` (16), `clicked` (12), `getStateId` (12), `incrementStateId` (6), `findSlot` (5), `resumeRemoteUpdates` (5) |
| `net.minecraft.server.level.ServerChunkCache` | 67 | `sendToTrackingPlayersAndSelf` (30), `addTicket` (10), `removeEntity` (8), `deactivateTicketsOnClosing` (6), `addEntity` (6), `getPoiManager` (3) |
| `net.minecraft.world.level.levelgen.feature.configurations.OreConfiguration` | 67 | `<init>` (67) |
| `net.minecraft.client.gui.components.AbstractSliderButton` | 66 | `setTooltip` (25), `setValue` (22), `visible` (4), `playDownSound` (4), `value` (3), `isValidClickButton` (2) |
| `net.minecraft.core.RegistryAccess` | 65 | `holderOrThrow` (24), `registries` (20), `freeze` (8), `equals` (4), `listRegistryKeys` (3), `getClass` (3) |
| `net.minecraft.client.data.models.blockstates.PropertyDispatch$C1` | 64 | `generate` (64), `initial` (1), `getDefinedProperties` (1) |
| `net.minecraft.client.gui.screens.options.OptionsSubScreen` | 64 | `removed` (41), `tick` (7), `addTitle` (4), `mouseReleased` (4), `layout` (4), `width` (3) |
| `net.neoforged.neoforge.registries.DeferredBlock` | 64 | `key` (35), `toStack` (19), `getKey` (16), `is` (2), `isBound` (1) |
| `net.minecraft.client.data.models.blockstates.MultiPartGenerator` | 63 | `multiPart` (63), `with` (61), `create` (2), `block` (1) |
| `net.minecraft.client.animation.KeyframeAnimation` | 62 | `applyWalk` (61), `applyStatic` (9) |
| `net.minecraft.client.resources.sounds.TickableSoundInstance` | 61 | `tick` (4), `isStopped` (4), `isRelative` (3), `canPlaySound` (1), `getX` (1), `getY` (1) |
| `net.minecraft.world.scores.Scoreboard` | 61 | `<init>` (31), `getTrackedPlayers` (19), `onObjectiveAdded` (3), `forAllObjectives` (2), `asComponentProvider` (1), `playerScores` (1) |
| `net.minecraft.core.RegistryCodecs` | 60 | `homogeneousList` (60) |
| `com.mojang.blaze3d.PrimitiveTopology` | 59 | `QUADS` (45), `TRIANGLES` (16), `LINES` (5), `TRIANGLE_STRIP` (4), `DEBUG_LINES` (4), `TRIANGLE_FAN` (3) |
| `net.fabricmc.fabric.api.client.message.v1.ClientSendMessageEvents` | 57 | `ALLOW_COMMAND` (27), `COMMAND` (21), `MODIFY_COMMAND` (17) |
| `net.minecraft.client.data.models.blockstates.ConditionBuilder` | 57 | `term` (56), `<init>` (17), `build` (12), `negatedTerm` (3) |
| `net.minecraft.world.inventory.PlayerEnderChestContainer` | 57 | `getItem` (22), `setItem` (17), `<init>` (10), `fromSlots` (8), `getItems` (7), `clearContent` (6) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.client.renderer.LevelRenderer` | 84 |
| `net.minecraft.server.MinecraftServer` | 81 |
| `net.minecraft.world.level.Level` | 72 |
| `net.minecraft.client.Camera` | 67 |
| `net.minecraft.server.level.ChunkMap` | 67 |
| `net.minecraft.client.gui.Hud` | 66 |
| `net.minecraft.client.renderer.entity.LivingEntityRenderer` | 66 |
| `net.minecraft.server.level.ServerLevel` | 64 |
| `net.minecraft.server.level.ServerPlayer` | 56 |
| `net.minecraft.client.gui.components.BossHealthOverlay` | 54 |
| `net.minecraft.client.gui.screens.inventory.AbstractRecipeBookScreen` | 54 |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 53 |
| `net.minecraft.client.sounds.SoundManager` | 52 |
| `net.minecraft.client.gui.Gui` | 50 |
| `net.minecraft.world.item.ItemStack#hurtAndBreak` | 50 |
| `net.minecraft.world.item.Item` | 47 |
| `net.minecraft.network.Connection` | 46 |
| `net.minecraft.server.network.ServerCommonPacketListenerImpl` | 46 |
| `net.minecraft.world.entity.LivingEntity#readAdditionalSaveData` | 46 |
| `net.minecraft.client.multiplayer.ClientLevel#sendBlockUpdated` | 44 |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 43 |
| `net.minecraft.client.gui.components.PlayerTabOverlay` | 42 |
| `net.minecraft.client.multiplayer.MultiPlayerGameMode#performUseItemOn` | 42 |
| `net.minecraft.server.packs.repository.PackRepository#<init>` | 42 |
| `net.minecraft.world.entity.LivingEntity#travelInWater` | 42 |
| `net.minecraft.world.entity.LivingEntity#travelInAir` | 41 |
| `net.minecraft.world.entity.player.Player#createAttributes` | 41 |
| `net.minecraft.client.gui.components.AbstractWidget` | 40 |
| `net.minecraft.world.entity.LivingEntity#createLivingAttributes` | 40 |
| `net.minecraft.world.entity.LivingEntity#knockback` | 40 |

## Library mods the ports would depend on

Packages of code from other mods and libraries (config libraries, APIs), by how many mods use them.

| Package | Mods |
| --- | --- |
| `mezz.jei.api` | 397 |
| `snownee.jade.api` | 151 |
| `net.irisshaders.iris` | 125 |
| `fi.dy.masa` | 116 |
| `net.caffeinemc.mods` | 116 |
| `me.shedaniel.rei` | 114 |
| `com.geckolib.renderer` | 101 |
| `com.geckolib.animatable` | 97 |
| `com.geckolib.util` | 95 |
| `dev.isxander.yacl3` | 93 |
| `fuzs.puzzleslib.common` | 90 |
| `com.geckolib.animation` | 89 |
| `eu.pb4.trinkets` | 85 |
| `top.theillusivec4.curios` | 80 |
| `com.geckolib.model` | 79 |
| `com.grim3212.assorted` | 72 |
| `me.shedaniel.clothconfig2` | 69 |
| `com.terraformersmc.modmenu` | 67 |
| `me.fzzyhmstrs.fzzy_config` | 67 |
| `com.geckolib.constant` | 66 |
| `appeng.api.stacks` | 62 |
| `team.reborn.energy` | 61 |
| `appeng.api.networking` | 57 |
| `de.maxhenkel.voicechat` | 53 |
| `folk.sisby.kaleido` | 53 |
| `appeng.api.config` | 52 |
| `net.kyori.adventure` | 52 |
| `appeng.api.storage` | 49 |
| `org.polyfrost.oneconfig` | 49 |
| `me.lucko.fabric` | 48 |
| `cc.cassian.rrv` | 45 |
| `appeng.util` | 42 |
| `net.hypixel.modapi` | 41 |
| `org.ladysnake.cca` | 41 |
| `me.shedaniel.autoconfig` | 39 |
| `appeng.client.gui` | 38 |
| `io.wispforest.owo` | 38 |
| `appeng.menu` | 37 |
| `com.zigythebird.playeranimcore` | 37 |
| `com.geckolib.cache` | 36 |

## Other mods they require

Mods the library doesn't map yet, by their id and how many mods can't run without them.

| Mod id | Mods |
| --- | --- |
| `puzzleslib` | 88 |
| `malilib` | 80 |
| `geckolib` | 73 |
| `assortedlib` | 72 |
| `fzzy_config` | 59 |
| `ae2` | 51 |
| `sodium` | 46 |
| `create` | 32 |
| `carpet` | 30 |
| `litematica` | 30 |
| `hypixel-mod-api` | 29 |
| `oneconfigv1` | 26 |
| `farmersdelight` | 21 |
| `player_animation_library` | 20 |
| `refinedstorage` | 20 |
| `flib` | 19 |
| `terrablender` | 19 |
| `walksylib` | 19 |
| `cyclopscore` | 18 |
| `mcjtylib` | 18 |
| `owo` | 17 |
| `voicechat` | 17 |
| `curios` | 16 |
| `nymnux-bland-ui` | 16 |
| `ukulib` | 16 |
| `prickle` | 15 |
| `trinkets` | 15 |
| `balm-fabric` | 12 |
| `iris` | 12 |
| `jei` | 12 |
| `oneconfig` | 12 |
| `asphodel_api` | 11 |
| `bookshelf` | 11 |
| `flashback` | 11 |
| `plasmovoice` | 11 |
| `trinkets_updated` | 11 |
| `anvianslib` | 10 |
| `balm` | 10 |
| `creativecore` | 10 |
| `cucumber` | 10 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/gpu-backends` | 159 |
| `missing/data-fixers-add-fixers` | 156 |
| `missing/gpu-device-get-device-info` | 152 |
| `types/entity-set-id` | 141 |
| `missing/chunk-storage` | 111 |
| `missing/light-engine-internals` | 104 |
| `types/baked-glyph` | 101 |
| `types/entity-move-function` | 96 |
| `missing/vanilla-structure-pieces` | 91 |
| `missing/user-get-access-token` | 90 |
| `missing/noise-chunk` | 82 |
| `types/entity-is-pushable` | 82 |
| `types/texture-filtering-method` | 78 |
| `types/user-api-service` | 69 |
| `missing/data-fixer-builder` | 68 |
| `missing/connection-pipeline` | 64 |
| `missing/device-limits` | 60 |
| `missing/datafix-schemas` | 57 |
| `types/server-pack-manager` | 56 |
| `types/cloud-status` | 53 |

## Mods

The 500 most downloaded; all 17,404 are in `survey.json`.

| Mod | Downloads | Loader | Verdict | Unknown names |
| --- | --- | --- | --- | --- |
| [Fabric API](https://modrinth.com/mod/fabric-api) | 310,546,975 | fabric | hard | 388 |
| [Sodium](https://modrinth.com/mod/sodium) | 271,916,430 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 207,187,580 | fabric | hard | 78 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 205,396,827 |  | can't port (license) | 0 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 200,004,862 | fabric | easy | 2 |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 179,822,518 | fabric | partial | 8 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 173,710,831 | fabric | partial | 0 |
| [Lithium](https://modrinth.com/mod/lithium) | 156,497,807 | fabric | hard | 153 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 149,370,795 | fabric | hard | 16 |
| [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl) | 144,510,894 | fabric | partial | 7 |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | 139,715,962 | fabric | hard | 0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 127,274,568 |  | can't port (license) | 0 |
| [VeinMiner](https://modrinth.com/mod/veinminer) | 119,358,132 | fabric | partial | 6 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 119,277,702 | fabric | hard | 29 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 115,489,280 | fabric | hard | 21 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | 115,449,958 | fabric | hard | 21 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 113,027,476 | fabric | hard | 13 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 111,956,939 |  | can't port (license) | 0 |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 105,654,769 | fabric | easy | 1 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 100,070,724 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 94,377,024 | fabric | partial | 0 |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 91,132,759 | fabric | hard | 20 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 90,148,125 |  | can't port (license) | 0 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 89,902,124 | fabric | partial | 1 |
| [ModernFix](https://modrinth.com/mod/modernfix) | 89,119,097 | neoforge | hard | 86 |
| [Continuity](https://modrinth.com/mod/continuity) | 84,728,121 | fabric | easy | 3 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 83,631,831 | fabric | easy | 12 |
| [Text Placeholder API](https://modrinth.com/mod/placeholder-api) | 83,050,832 | fabric | easy | 1 |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | 82,600,525 |  | can't port (license) | 0 |
| [More Culling](https://modrinth.com/mod/moreculling) | 81,894,670 | fabric | partial | 14 |
| [Jade 🔍](https://modrinth.com/mod/jade) | 78,655,575 |  | can't port (license) | 0 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 77,736,968 | fabric | partial | 2 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 77,374,852 | fabric | hard | 5 |
| [Collective](https://modrinth.com/mod/collective) | 76,121,275 |  | can't port (license) | 0 |
| [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port) | 76,109,622 | fabric | hard | 8 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 73,452,009 |  | can't port (license) | 0 |
| [Puzzles Lib](https://modrinth.com/mod/puzzles-lib) | 70,244,127 | fabric | hard | 68 |
| [Konkrete](https://modrinth.com/mod/konkrete) | 69,361,586 | fabric | partial | 6 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 69,222,895 | fabric | easy | 0 |
| [Balm](https://modrinth.com/mod/balm) | 68,564,596 |  | can't port (license) | 0 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 68,482,388 |  | can't port (license) | 0 |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | 65,183,133 | fabric | hard | 21 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 60,321,370 | fabric | partial | 7 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 58,982,723 | fabric | easy | 24 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | 57,509,666 |  | error: no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods | 0 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 56,269,822 | fabric | hard | 11 |
| [Melody](https://modrinth.com/mod/melody) | 56,133,592 | fabric | partial | 8 |
| [oωo (owo-lib)](https://modrinth.com/mod/owo-lib) | 53,718,989 | fabric | partial | 96 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 52,428,396 | fabric | easy | 6 |
| [Essential Mod](https://modrinth.com/mod/essential) | 52,078,433 |  | can't port (license) | 0 |
| [Bookshelf](https://modrinth.com/mod/bookshelf-lib) | 51,532,068 | fabric | easy | 15 |
| [Fzzy Config](https://modrinth.com/mod/fzzy-config) | 48,594,054 |  | can't port (license) | 0 |
| [Krypton](https://modrinth.com/mod/krypton) | 48,217,816 | fabric | hard | 1 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 46,911,963 | fabric | partial | 12 |
| [TerraBlender](https://modrinth.com/mod/terrablender) | 46,237,182 | fabric | hard | 10 |
| [Clumps](https://modrinth.com/mod/clumps) | 46,105,199 | fabric | easy | 0 |
| [Moonlight Lib](https://modrinth.com/mod/moonlight) | 45,937,078 |  | can't port (license) | 0 |
| [Searchables](https://modrinth.com/mod/searchables) | 45,826,578 | fabric | easy | 0 |
| [Controlling](https://modrinth.com/mod/controlling) | 45,719,676 | fabric | partial | 2 |
| [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/mod/c2me-fabric) | 45,474,347 | fabric | hard | 85 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 44,322,393 | fabric | partial | 25 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 44,133,090 | fabric | partial | 17 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 43,286,328 | fabric | partial | 7 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 43,161,457 |  | can't port (license) | 0 |
| [Debugify](https://modrinth.com/mod/debugify) | 42,382,922 | fabric | partial | 26 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 42,135,781 | fabric | partial | 1 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 41,983,904 | fabric | hard | 38 |
| [Distant Horizons](https://modrinth.com/mod/distanthorizons) | 40,606,297 | fabric | hard | 13 |
| [Biomes O' Plenty](https://modrinth.com/mod/biomes-o-plenty) | 40,397,414 |  | can't port (license) | 0 |
| [Iceberg](https://modrinth.com/mod/iceberg) | 40,034,524 |  | can't port (license) | 0 |
| [Resourceful Lib](https://modrinth.com/mod/resourceful-lib) | 39,482,008 | fabric | partial | 4 |
| [Patchouli](https://modrinth.com/mod/patchouli) | 38,910,539 |  | can't port (license) | 0 |
| [YUNG's API](https://modrinth.com/mod/yungs-api) | 38,647,687 | fabric | hard | 21 |
| [libIPN](https://modrinth.com/mod/libipn) | 38,623,588 | fabric | easy | 9 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 38,126,313 | fabric | hard | 6 |
| [Papyrus Config Library](https://modrinth.com/mod/papyrus-config-lib) | 35,988,665 |  | can't port (license) | 0 |
| [Curios API](https://modrinth.com/mod/curios) | 35,864,772 | neoforge | partial | 13 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 35,685,719 | fabric | partial | 11 |
| [CoroUtil](https://modrinth.com/mod/coroutil) | 33,916,960 |  | can't port (license) | 0 |
| [MidnightLib](https://modrinth.com/mod/midnightlib) | 33,669,690 | fabric | easy | 0 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | 33,416,984 | fabric | hard | 14 |
| [Forgified Fabric API](https://modrinth.com/mod/forgified-fabric-api) | 32,514,588 | neoforge | hard | 428 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 32,466,357 | fabric | partial | 13 |
| [Visuality](https://modrinth.com/mod/visuality) | 32,394,809 | fabric | easy | 2 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 32,059,261 | fabric | easy | 0 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 31,706,608 | fabric | hard | 10 |
| [Supplementaries](https://modrinth.com/mod/supplementaries) | 30,712,382 |  | can't port (license) | 0 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 30,451,871 | fabric | hard | 15 |
| [Litematica](https://modrinth.com/mod/litematica) | 30,242,593 | fabric | hard | 23 |
| [Waystones](https://modrinth.com/mod/waystones) | 30,042,930 |  | can't port (license) | 0 |
| [Carry On](https://modrinth.com/mod/carry-on) | 29,769,403 | fabric | hard | 3 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 29,478,198 | fabric | partial | 6 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 29,338,189 | fabric | easy | 12 |
| [Resourceful Config](https://modrinth.com/mod/resourceful-config) | 29,226,878 | fabric | hard | 3 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 29,187,545 |  | can't port (license) | 0 |
| [Nature's Compass](https://modrinth.com/mod/natures-compass) | 29,073,985 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,802,142 | fabric | easy | 3 |
| [Sinytra Connector](https://modrinth.com/mod/connector) | 28,616,121 | neoforge | partial | 39 |
| [e4mc](https://modrinth.com/mod/e4mc) | 28,440,086 |  | error: This jar is for Minecraft 1.21.11 or older: its code uses names that newer versions no longer have (class_124). Check the mod's file for Minecraft 26.1 or later. | 0 |
| [Visual Workbench](https://modrinth.com/mod/visual-workbench) | 28,420,237 | fabric | partial | 0 |
| [Roughly Enough Items (REI)](https://modrinth.com/mod/rei) | 28,409,412 | fabric | easy | 32 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 28,154,659 | fabric | partial | 1 |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 27,853,652 | fabric | hard | 42 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 27,704,615 | fabric | partial | 0 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 27,137,748 | fabric | partial | 54 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 27,064,656 | fabric | easy | 0 |
| [GlitchCore](https://modrinth.com/mod/glitchcore) | 27,018,708 |  | can't port (license) | 0 |
| [Let Me Despawn](https://modrinth.com/mod/lmd) | 27,007,463 | fabric | partial | 4 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 26,648,076 | fabric | partial | 23 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 26,257,445 | fabric | hard | 5 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 26,159,110 | fabric | easy | 5 |
| [spark](https://modrinth.com/mod/spark) | 26,124,977 | fabric | hard | 4 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 26,061,774 | fabric | partial | 3 |
| [Capes](https://modrinth.com/mod/capes) | 25,791,343 | fabric | hard | 6 |
| [Comforts](https://modrinth.com/mod/comforts) | 25,673,825 | fabric | partial | 23 |
| [Lootr](https://modrinth.com/mod/lootr) | 25,634,699 |  | can't port (license) | 0 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,631,430 | fabric | hard | 0 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 25,329,529 |  | can't port (license) | 0 |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | 25,160,800 | fabric | hard | 35 |
| [Rhino](https://modrinth.com/mod/rhino) | 24,901,854 | fabric | hard | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 24,851,132 | fabric | easy | 15 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,748,959 |  | can't port (license) | 0 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 24,682,289 | fabric | partial | 18 |
| [AttributeFix](https://modrinth.com/mod/attributefix) | 24,482,309 | fabric | partial | 0 |
| [Kiwi 🥝](https://modrinth.com/mod/kiwi) | 24,338,738 | fabric | hard | 72 |
| [Almanac](https://modrinth.com/mod/almanac) | 24,309,621 | fabric | partial | 3 |
| [KubeJS](https://modrinth.com/mod/kubejs) | 24,081,263 | neoforge | partial | 159 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 23,792,886 |  | can't port (license) | 0 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,725,514 | fabric | hard | 54 |
| [MRU](https://modrinth.com/mod/mru) | 23,269,007 |  | can't port (license) | 0 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 23,179,200 | fabric | hard | 48 |
| [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack) | 23,014,475 | fabric | partial | 30 |
| [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns) | 22,992,167 |  | can't port (license) | 0 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,916,152 | fabric | hard | 17 |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | 22,642,401 |  | can't port (license) | 0 |
| [Sodium Options API](https://modrinth.com/mod/sodium-options-api) | 22,491,967 | fabric | partial | 0 |
| [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage) | 22,341,708 | fabric | partial | 6 |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | 22,200,902 |  | can't port (license) | 0 |
| [Chunky](https://modrinth.com/mod/chunky) | 22,054,564 | fabric | hard | 17 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 21,799,391 |  | can't port (license) | 0 |
| [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights) | 21,479,921 | fabric | partial | 5 |
| [Amendments](https://modrinth.com/mod/amendments) | 21,452,559 |  | can't port (license) | 0 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 21,395,383 | fabric | hard | 1 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 21,264,831 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 21,175,512 | fabric | hard | 140 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 21,123,332 | fabric | partial | 9 |
| [Sounds](https://modrinth.com/mod/sound) | 21,018,559 |  | can't port (license) | 0 |
| [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals) | 21,018,197 | fabric | partial | 6 |
| [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib) | 20,712,801 |  | can't port (license) | 0 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,528,236 | fabric | partial | 1 |
| [Cristel Lib](https://modrinth.com/mod/cristel-lib) | 20,497,252 |  | can't port (license) | 0 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 20,374,127 |  | can't port (license) | 0 |
| [Default Options](https://modrinth.com/mod/default-options) | 20,346,983 |  | can't port (license) | 0 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 20,346,869 |  | can't port (license) | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 20,165,179 | fabric | partial | 0 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 20,130,383 | fabric | partial | 2 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 20,078,820 | fabric | hard | 57 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,962,633 | fabric | easy | 7 |
| [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric) | 19,811,746 | fabric | partial | 23 |
| [Towns and Towers](https://modrinth.com/mod/towns-and-towers) | 19,740,460 |  | can't port (license) | 0 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,729,334 |  | can't port (license) | 0 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 19,495,209 | fabric | easy | 1 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 19,370,482 |  | can't port (license) | 0 |
| [TCDCommons API](https://modrinth.com/mod/tcdcommons) | 18,981,062 |  | can't port (license) | 0 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,865,835 | fabric | partial | 1 |
| [Tectonic](https://modrinth.com/mod/tectonic) | 18,755,444 | fabric | hard | 12 |
| [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib) | 18,732,475 |  | can't port (license) | 0 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,628,105 |  | can't port (license) | 0 |
| [ScalableLux](https://modrinth.com/mod/scalablelux) | 18,615,410 | fabric | hard | 8 |
| [LibJF](https://modrinth.com/mod/libjf) | 18,613,314 | fabric | hard | 0 |
| [Easy Anvils](https://modrinth.com/mod/easy-anvils) | 18,563,822 | fabric | partial | 4 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,472,907 | fabric | easy | 6 |
| [Better Combat](https://modrinth.com/mod/better-combat) | 18,316,109 |  | can't port (license) | 0 |
| [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated) | 17,918,937 | fabric | partial | 29 |
| [Not Enough Crashes](https://modrinth.com/mod/notenoughcrashes) | 17,756,496 | fabric | hard | 16 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 17,561,321 |  | can't port (license) | 0 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 17,489,011 | fabric | easy | 2 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 17,441,238 | fabric | partial | 2 |
| [Yes Steve Model](https://modrinth.com/mod/yes-steve-model) | 17,419,094 |  | can't port (license) | 0 |
| [CICADA](https://modrinth.com/mod/cicada) | 17,371,227 | fabric | partial | 0 |
| [Global Packs](https://modrinth.com/mod/globalpacks) | 17,207,694 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 17,070,386 | fabric | partial | 1 |
| [What Are They Up To (Watut)](https://modrinth.com/mod/what-are-they-up-to) | 16,764,325 |  | can't port (license) | 0 |
| [JamLib](https://modrinth.com/mod/jamlib) | 16,648,285 | fabric | easy | 3 |
| [ukulib](https://modrinth.com/mod/ukulib) | 16,627,577 | fabric | partial | 2 |
| [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api) | 16,612,055 | fabric | partial | 44 |
| [BetterEnd](https://modrinth.com/mod/betterend) | 16,494,578 | fabric | hard | 45 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,484,615 |  | can't port (license) | 0 |
| [JourneyMap](https://modrinth.com/mod/journeymap) | 16,308,360 |  | can't port (license) | 0 |
| [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft) | 16,155,499 | fabric | hard | 15 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 16,052,991 |  | can't port (license) | 0 |
| [TxniLib](https://modrinth.com/mod/txnilib) | 15,975,286 | fabric | easy | 1 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 15,737,872 | fabric | easy | 7 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,651,685 | fabric | partial | 24 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,633,253 | fabric | partial | 3 |
| [Ping Wheel](https://modrinth.com/mod/ping-wheel) | 15,605,920 | fabric | partial | 3 |
| [ModernFix-mVUS](https://modrinth.com/mod/modernfix-mvus) | 15,561,942 | fabric | hard | 64 |
| [Nuit](https://modrinth.com/mod/nuit) | 15,417,224 | fabric | hard | 4 |
| [Prickle](https://modrinth.com/mod/prickle) | 15,414,864 | fabric | easy | 0 |
| [Easy Magic](https://modrinth.com/mod/easy-magic) | 15,194,121 | fabric | partial | 9 |
| [Axiom](https://modrinth.com/mod/axiom) | 15,177,853 |  | can't port (license) | 0 |
| [Artifacts](https://modrinth.com/mod/artifacts) | 15,160,250 | fabric | partial | 39 |
| [Resourcify](https://modrinth.com/mod/resourcify) | 15,134,178 | fabric | hard | 7 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 15,027,766 | fabric | easy | 1 |
| [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie) | 14,732,817 | neoforge | easy | 1 |
| [Guard Villagers](https://modrinth.com/mod/guard-villagers) | 14,532,320 |  | can't port (license) | 0 |
| [CraftPresence](https://modrinth.com/mod/craftpresence) | 14,502,263 | fabric | hard | 5 |
| [Make Bubbles Pop](https://modrinth.com/mod/make_bubbles_pop) | 14,433,798 |  | can't port (license) | 0 |
| [Dynamic Trees](https://modrinth.com/mod/dynamictrees) | 14,401,576 | neoforge | partial | 48 |
| [Smooth Scrolling](https://modrinth.com/mod/smooth-scroll) | 14,322,354 | fabric | hard | 17 |
| [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm) | 14,211,807 | fabric | partial | 14 |
| [BetterNether](https://modrinth.com/mod/betternether) | 14,177,332 | fabric | partial | 59 |
| [Flashback](https://modrinth.com/mod/flashback) | 14,175,228 |  | can't port (license) | 0 |
| [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone) | 14,167,848 | fabric | hard | 4 |
| [RightClickHarvest](https://modrinth.com/mod/rightclickharvest) | 14,112,425 | fabric | partial | 1 |
| [Subtle Effects](https://modrinth.com/mod/subtle-effects) | 14,060,208 |  | can't port (license) | 0 |
| [FallingTree](https://modrinth.com/mod/fallingtree) | 13,834,935 | fabric | easy | 1 |
| [Better Block Entities](https://modrinth.com/mod/better-block-entities) | 13,680,004 | fabric | partial | 10 |
| [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded) | 13,656,644 | fabric | hard | 24 |
| [Sodium Extras](https://modrinth.com/mod/sodium-extras) | 13,605,805 | fabric | partial | 3 |
| [BCLib](https://modrinth.com/mod/bclib) | 13,512,674 | fabric | hard | 29 |
| [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides) | 13,470,481 | fabric | hard | 8 |
| [Connector Extras](https://modrinth.com/mod/connector-extras) | 13,413,102 | neoforge | partial | 2 |
| [Explorer's Compass](https://modrinth.com/mod/explorers-compass) | 13,384,829 |  | can't port (license) | 0 |
| [GraveStone Mod](https://modrinth.com/mod/gravestone-mod) | 13,357,052 |  | can't port (license) | 0 |
| [Villager Names](https://modrinth.com/mod/villager-names-serilum) | 13,289,475 |  | can't port (license) | 0 |
| [Respackopts](https://modrinth.com/mod/respackopts) | 12,993,441 | fabric | partial | 10 |
| [Rebind Narrator](https://modrinth.com/mod/rebind-narrator) | 12,855,389 | fabric | partial | 0 |
| [AzureLib](https://modrinth.com/mod/azurelib) | 12,831,106 | fabric | partial | 16 |
| [Friends&Foes (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes) | 12,803,157 |  | can't port (license) | 0 |
| [XaeroPlus](https://modrinth.com/mod/xaeroplus) | 12,799,310 | fabric | partial | 11 |
| [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs) | 12,733,964 | neoforge | partial | 20 |
| [Carpet](https://modrinth.com/mod/carpet) | 12,502,086 | fabric | hard | 223 |
| [Diagonal Fences](https://modrinth.com/mod/diagonal-fences) | 12,365,108 | fabric | partial | 0 |
| [Macaw's Windows](https://modrinth.com/mod/macaws-windows) | 12,352,031 |  | can't port (license) | 0 |
| [Naturalist](https://modrinth.com/mod/naturalist) | 12,275,233 |  | can't port (license) | 0 |
| [Advanced Netherite](https://modrinth.com/mod/advanced-netherite) | 12,260,360 |  | can't port (license) | 0 |
| [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) | 12,233,365 |  | can't port (license) | 0 |
| [Blur+](https://modrinth.com/mod/blur-plus) | 12,226,389 | fabric | partial | 13 |
| [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) | 12,204,161 | fabric | partial | 8 |
| [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls) | 12,129,218 | fabric | easy | 0 |
| [Paxi](https://modrinth.com/mod/paxi) | 12,046,030 | fabric | hard | 6 |
| [UniLib](https://modrinth.com/mod/unilib) | 11,827,440 | fabric | easy | 3 |
| [Highlight](https://modrinth.com/mod/highlight) | 11,702,901 | fabric | partial | 5 |
| [Cull Leaves](https://modrinth.com/mod/cull-leaves) | 11,649,341 | fabric | partial | 0 |
| [Fast Noise](https://modrinth.com/mod/zfastnoise) | 11,643,464 | fabric | hard | 4 |
| [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud) | 11,599,701 | fabric | partial | 2 |
| [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina) | 11,553,850 | fabric | partial | 6 |
| [Legendary Tooltips](https://modrinth.com/mod/legendary-tooltips) | 11,506,445 |  | can't port (license) | 0 |
| [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated) | 11,390,467 | fabric | easy | 0 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | 11,311,400 |  | can't port (license) | 0 |
| [Neat](https://modrinth.com/mod/neat) | 11,233,663 |  | can't port (license) | 0 |
| [Crafting Tweaks](https://modrinth.com/mod/crafting-tweaks) | 11,198,262 |  | can't port (license) | 0 |
| [Nature's Spirit](https://modrinth.com/mod/natures-spirit) | 11,168,343 |  | can't port (license) | 0 |
| [Starter Kit](https://modrinth.com/mod/starter-kit) | 11,157,034 |  | can't port (license) | 0 |
| [Overflowing Bars](https://modrinth.com/mod/overflowing-bars) | 11,156,867 | fabric | partial | 3 |
| [Client Tweaks](https://modrinth.com/mod/client-tweaks) | 11,118,598 |  | can't port (license) | 0 |
| [Nuit Interop](https://modrinth.com/mod/nuit-interop) | 11,020,586 | fabric | partial | 2 |
| [Better Mods Button](https://modrinth.com/mod/better-mods-button) | 10,967,334 | neoforge | partial | 8 |
| [Fast Paintings](https://modrinth.com/mod/fast-paintings) | 10,938,024 |  | can't port (license) | 0 |
| [Stoneworks](https://modrinth.com/mod/stoneworks) | 10,899,112 | fabric | partial | 0 |
| [Iron Furnaces](https://modrinth.com/mod/iron-furnaces) | 10,730,656 | neoforge | easy | 2 |
| [Hardcore Revival](https://modrinth.com/mod/hardcore-revival) | 10,549,667 |  | can't port (license) | 0 |
| [AsyncParticles](https://modrinth.com/mod/asyncparticles) | 10,525,825 | fabric | hard | 93 |
| [Regions Unexplored](https://modrinth.com/mod/regions-unexplored) | 10,522,553 | fabric | hard | 42 |
| [Ambient Environment](https://modrinth.com/mod/ambient-environment) | 10,385,070 | fabric | easy | 0 |
| [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges) | 10,349,717 |  | can't port (license) | 0 |
| [No Resource Pack Warnings](https://modrinth.com/mod/no-resource-pack-warnings) | 10,220,905 | fabric | hard | 4 |
| [The Bumblezone - Fabric](https://modrinth.com/mod/the-bumblezone-fabric) | 10,101,290 |  | can't port (license) | 0 |
| [Just Enough Effect Descriptions (JEED)](https://modrinth.com/mod/just-enough-effect-descriptions-jeed) | 10,059,112 |  | can't port (license) | 0 |
| [Trading Post](https://modrinth.com/mod/trading-post) | 10,042,272 | fabric | partial | 5 |
| [bad packets](https://modrinth.com/mod/badpackets) | 9,987,396 | fabric | partial | 12 |
| [Chef's Delight - Farmer's Delight Villagers](https://modrinth.com/mod/chefs-delight) | 9,955,376 | fabric | partial | 0 |
| [Traveler's Titles](https://modrinth.com/mod/travelers-titles) | 9,855,470 | fabric | partial | 1 |
| [Immersive Melodies](https://modrinth.com/mod/immersive-melodies) | 9,817,894 | fabric | easy | 9 |
| [Rechiseled](https://modrinth.com/mod/rechiseled) | 9,758,695 |  | can't port (license) | 0 |
| [Xaero Zoomout](https://modrinth.com/mod/xaero-zoomout) | 9,743,155 | fabric | hard | 0 |
| [Stendhal](https://modrinth.com/mod/stendhal) | 9,643,172 |  | can't port (license) | 0 |
| [Villages&Pillages](https://modrinth.com/mod/villages-and-pillages) | 9,619,917 |  | can't port (license) | 0 |
| [VillagersPlus](https://modrinth.com/mod/villagersplus) | 9,616,184 | fabric | hard | 10 |
| [Item Borders](https://modrinth.com/mod/item-borders) | 9,516,364 |  | can't port (license) | 0 |
| [Smooth Swapping](https://modrinth.com/mod/smooth-swapping) | 9,499,680 | fabric | partial | 3 |
| [Particle Effects](https://modrinth.com/mod/particle-effects) | 9,387,886 |  | can't port (license) | 0 |
| [Not Enough Recipe Book [NERB]](https://modrinth.com/mod/notenoughrecipebook) | 9,293,161 |  | can't port (license) | 0 |
| [Enchanting Infuser](https://modrinth.com/mod/enchanting-infuser) | 9,164,109 | fabric | partial | 5 |
| [Noxesium](https://modrinth.com/mod/noxesium) | 9,056,595 | fabric | hard | 94 |
| [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough) | 9,038,089 | fabric | easy | 13 |
| [Magnum Torch](https://modrinth.com/mod/magnum-torch) | 9,003,400 | fabric | partial | 3 |
| [Config Manager](https://modrinth.com/mod/configmanager) | 8,998,115 | fabric | easy | 0 |
| [GPUBooster](https://modrinth.com/mod/gputape) | 8,994,854 | fabric | hard | 23 |
| [Macaw's Doors](https://modrinth.com/mod/macaws-doors) | 8,909,619 | fabric | easy | 0 |
| [AdoraBuild: Structures](https://modrinth.com/mod/adorabuild-structures) | 8,891,203 |  | can't port (license) | 0 |
| [ViaFabricPlus](https://modrinth.com/mod/viafabricplus) | 8,853,988 | fabric | hard | 388 |
| [Just Enough Breeding (JEBr)](https://modrinth.com/mod/justenoughbreeding) | 8,851,295 | fabric | partial | 2 |
| [Ageing Spawners](https://modrinth.com/mod/ageing-spawners) | 8,772,703 | neoforge | easy | 0 |
| [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs) | 8,761,396 |  | can't port (license) | 0 |
| [Cool Rain](https://modrinth.com/mod/coolrain) | 8,754,632 |  | can't port (license) | 0 |
| [Status Effect Bars](https://modrinth.com/mod/status-effect-bars) | 8,747,131 | fabric | partial | 5 |
| [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen) | 8,727,015 | fabric | easy | 1 |
| [voxy](https://modrinth.com/mod/voxy) | 8,722,814 |  | can't port (license) | 0 |
| [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info) | 8,719,394 | fabric | partial | 14 |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | 8,713,854 | fabric | hard | 30 |
| [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic) | 8,672,254 | fabric | partial | 44 |
| [TslatEntityStatus](https://modrinth.com/mod/tslatentitystatus) | 8,664,788 | fabric | hard | 8 |
| [CobbleFurnies](https://modrinth.com/mod/cobblefurnies) | 8,630,211 | fabric | partial | 0 |
| [Custom Villager Trades](https://modrinth.com/mod/custom-villager-trades) | 8,589,743 |  | can't port (license) | 0 |
| [Tweakeroo](https://modrinth.com/mod/tweakeroo) | 8,527,105 | fabric | hard | 93 |
| [Punchy!](https://modrinth.com/mod/punchy-fpa) | 8,475,318 |  | can't port (license) | 0 |
| [Emotecraft](https://modrinth.com/mod/emotecraft) | 8,465,045 | fabric | hard | 49 |
| [FPS Reducer](https://modrinth.com/mod/fps-reducer) | 8,391,318 |  | can't port (license) | 0 |
| [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 8,329,198 |  | can't port (license) | 0 |
| [Kambrik](https://modrinth.com/mod/kambrik) | 8,265,378 |  | error: This jar is for Minecraft 1.21.11 or older: its code uses names that newer versions no longer have (class_1041). Check the mod's file for Minecraft 26.1 or later. | 0 |
| [Crawl](https://modrinth.com/mod/crawl) | 8,234,165 | fabric | partial | 10 |
| [Nyf's Spiders](https://modrinth.com/mod/nyfs-spiders) | 8,177,857 | fabric | partial | 4 |
| [WalksyLib](https://modrinth.com/mod/walksylib) | 8,162,706 | fabric | partial | 15 |
| [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs) | 8,074,792 |  | can't port (license) | 0 |
| [Library Ferret](https://modrinth.com/mod/library-ferret) | 8,070,285 |  | can't port (license) | 0 |
| [Full Brightness Toggle](https://modrinth.com/mod/full-brightness-toggle) | 8,037,089 |  | can't port (license) | 0 |
| [Drip Sounds](https://modrinth.com/mod/dripsounds) | 8,035,971 | fabric | partial | 5 |
| [Simple Rich Discord Presence](https://modrinth.com/mod/srdp) | 8,017,054 |  | can't port (license) | 0 |
| [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture) | 7,953,319 |  | can't port (license) | 0 |
| [Immersive Armors](https://modrinth.com/mod/immersive-armors) | 7,943,680 | fabric | easy | 2 |
| [Better Selection](https://modrinth.com/mod/better-selection) | 7,912,722 | fabric | partial | 3 |
| [Better Archeology](https://modrinth.com/mod/better-archeology) | 7,880,225 | fabric | partial | 17 |
| [Bartering Station](https://modrinth.com/mod/bartering-station) | 7,847,115 | fabric | partial | 1 |
| [Cave Dust](https://modrinth.com/mod/cave-dust) | 7,820,037 | fabric | partial | 0 |
| [Nvidium](https://modrinth.com/mod/nvidium) | 7,798,067 | fabric | hard | 0 |
| [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp) | 7,775,957 | fabric | hard | 23 |
| [Auth Me](https://modrinth.com/mod/auth-me) | 7,773,313 | fabric | hard | 10 |
| [Wakes](https://modrinth.com/mod/wakes) | 7,770,138 | fabric | hard | 3 |
| [Better Compatibility Checker](https://modrinth.com/mod/better-compatibility-checker) | 7,744,859 |  | can't port (license) | 0 |
| [AdventureZ](https://modrinth.com/mod/adventurez) | 7,724,923 | fabric | hard | 43 |
| [Chat Patches](https://modrinth.com/mod/chatpatches) | 7,546,125 | fabric | easy | 15 |
| [Just Enough Resources (JER)](https://modrinth.com/mod/just-enough-resources-jer) | 7,522,144 |  | can't port (license) | 0 |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | 7,494,782 |  | can't port (license) | 0 |
| [Every Compat (Wood Good)](https://modrinth.com/mod/every-compat) | 7,490,021 |  | can't port (license) | 0 |
| [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement) | 7,441,694 | fabric | easy | 2 |
| [Difficulty Lock](https://modrinth.com/mod/difficulty-lock) | 7,436,883 |  | can't port (license) | 0 |
| [Bridging Mod](https://modrinth.com/mod/bridging-mod) | 7,395,010 | fabric | partial | 0 |
| [SmartBrainLib](https://modrinth.com/mod/smartbrainlib) | 7,389,924 | fabric | easy | 15 |
| [MiniHUD](https://modrinth.com/mod/minihud) | 7,376,506 | fabric | hard | 40 |
| [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin) | 7,369,604 | fabric | partial | 4 |
| [Dynamic Surroundings](https://modrinth.com/mod/dynamicsurroundingsfabric) | 7,361,634 | fabric | hard | 74 |
| [Nether Chested](https://modrinth.com/mod/nether-chested) | 7,336,923 | fabric | partial | 3 |
| [Sit](https://modrinth.com/mod/bl4cks-sit) | 7,332,033 | fabric | easy | 0 |
| [Configured Defaults](https://modrinth.com/mod/configured-defaults) | 7,330,540 | fabric | hard | 0 |
| [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster) | 7,315,468 | fabric | easy | 4 |
| [TrashSlot](https://modrinth.com/mod/trashslot) | 7,283,474 |  | can't port (license) | 0 |
| [Jump Over Fences](https://modrinth.com/mod/jump-over-fences) | 7,259,888 | fabric | easy | 1 |
| [Cape Provider](https://modrinth.com/mod/cape-provider) | 7,253,872 | fabric | hard | 7 |
| [Gnetum](https://modrinth.com/mod/gnetum) | 7,222,100 | fabric | hard | 16 |
| [Combat Roll](https://modrinth.com/mod/combat-roll) | 7,216,342 | fabric | partial | 6 |
| [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul) | 7,204,459 | fabric | easy | 2 |
| [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated) | 7,169,782 | fabric | partial | 9 |
| [KleeSlabs](https://modrinth.com/mod/kleeslabs) | 7,115,765 |  | can't port (license) | 0 |
| [Immersive UI](https://modrinth.com/mod/immersive-ui) | 7,083,241 |  | can't port (license) | 0 |
| [Client Sort](https://modrinth.com/mod/clientsort) | 7,075,032 | fabric | easy | 8 |
| [Fast Scrolling](https://modrinth.com/mod/fast-scrolling) | 7,033,941 | fabric | hard | 0 |
| [Sodium Options Mod Compat](https://modrinth.com/mod/sodium-options-mod-compat) | 6,976,897 |  | can't port (license) | 0 |
| [Sawmill](https://modrinth.com/mod/universal-sawmill) | 6,970,136 |  | can't port (license) | 0 |
| [Explorations](https://modrinth.com/mod/explorations) | 6,918,576 |  | can't port (license) | 0 |
| [YUNG's Menu Tweaks](https://modrinth.com/mod/yungs-menu-tweaks) | 6,904,740 | fabric | partial | 4 |
| [Tool Stats](https://modrinth.com/mod/tool-stats) | 6,846,880 | fabric | partial | 1 |
| [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep) | 6,828,254 | fabric | partial | 0 |
| [True Ending - Ender Dragon Overhaul](https://modrinth.com/mod/true-ending) | 6,827,552 |  | can't port (license) | 0 |
| [Create: Enchantment Industry](https://modrinth.com/mod/create-enchantment-industry) | 6,796,966 | fabric | partial | 7 |
| [Applied Energistics 2](https://modrinth.com/mod/ae2) | 6,725,188 |  | can't port (license) | 0 |
| [Sodium Leaf Culling](https://modrinth.com/mod/sodiumleafculling) | 6,723,366 | fabric | partial | 0 |
| [Spell Engine](https://modrinth.com/mod/spell-engine) | 6,691,373 | fabric | hard | 44 |
| [End Remastered](https://modrinth.com/mod/endrem) | 6,650,661 | fabric | hard | 4 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | 6,617,907 | neoforge | hard | 19 |
| [Exordium](https://modrinth.com/mod/exordium) | 6,585,615 | fabric | partial | 0 |
| [Held Item Info](https://modrinth.com/mod/held-item-info) | 6,522,569 | fabric | easy | 10 |
| [Cobweb](https://modrinth.com/mod/cobweb) | 6,492,361 |  | can't port (license) | 0 |
| [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged) | 6,437,772 | fabric | partial | 29 |
| [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) | 6,427,236 | neoforge | easy | 7 |
| [Hold My Items](https://modrinth.com/mod/hold-my-items) | 6,423,842 |  | can't port (license) | 0 |
| [Jade Addons (Neo/Forge)](https://modrinth.com/mod/jade-addons-forge) | 6,418,510 |  | can't port (license) | 0 |
| [Spell Power Attributes](https://modrinth.com/mod/spell-power) | 6,413,924 | fabric | partial | 7 |
| [Simple Hats](https://modrinth.com/mod/simple-hats) | 6,350,897 |  | can't port (license) | 0 |
| [Fadeless](https://modrinth.com/mod/fadeless) | 6,345,850 | fabric | easy | 5 |
| [Sophisticated Storage](https://modrinth.com/mod/sophisticated-storage) | 6,320,332 |  | can't port (license) | 0 |
| [SecurityCraft](https://modrinth.com/mod/security-craft) | 6,303,870 | neoforge | hard | 90 |
| [Music Notification](https://modrinth.com/mod/music-notification) | 6,290,099 | fabric | easy | 10 |
| [From The Fog](https://modrinth.com/mod/from-the-fog) | 6,288,610 |  | can't port (license) | 0 |
| [MezzConfig](https://modrinth.com/mod/mezzconfig) | 6,281,334 | fabric | easy | 0 |
| [Camera Utils](https://modrinth.com/mod/camera-utils) | 6,271,057 |  | can't port (license) | 0 |
| [Ecologics](https://modrinth.com/mod/ecologics) | 6,234,741 |  | can't port (license) | 0 |
| [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher) | 6,221,042 | fabric | hard | 9 |
| [Redirected](https://modrinth.com/mod/redirected) | 6,211,178 | fabric | hard | 43 |
| [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes) | 6,131,080 | fabric | partial | 0 |
| [Snowy Spirit](https://modrinth.com/mod/snowy-spirit) | 6,112,681 |  | can't port (license) | 0 |
| [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings) | 6,109,812 | fabric | easy | 0 |
| [Better Days](https://modrinth.com/mod/betterdays) | 6,092,113 | fabric | partial | 4 |
| [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) | 6,076,486 | neoforge | easy | 7 |
| [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn) | 6,073,277 | fabric | easy | 0 |
| [Better Clouds](https://modrinth.com/mod/better-clouds) | 5,986,485 | fabric | hard | 20 |
| [Just Enough Professions (JEP)](https://modrinth.com/mod/just-enough-professions-jep) | 5,944,385 | fabric | partial | 0 |
| [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod) | 5,942,392 | fabric | easy | 0 |
| [Promenade](https://modrinth.com/mod/promenade) | 5,905,108 |  | can't port (license) | 0 |
| [Wizards (RPG Series)](https://modrinth.com/mod/wizards) | 5,873,192 |  | can't port (license) | 0 |
| [Kaleidoscope World Liquor](https://modrinth.com/mod/kaleidoscope-world-liquor) | 5,848,012 |  | can't port (license) | 0 |
| [Modpack Update Checker](https://modrinth.com/mod/modpack-update-checker) | 5,835,863 |  | can't port (license) | 0 |
| [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric) | 5,813,787 | fabric | hard | 40 |
| [MaFgLib](https://modrinth.com/mod/mafglib) | 5,806,908 | neoforge | hard | 45 |
| [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt) | 5,777,697 | fabric | easy | 11 |
| [Immersive Paintings](https://modrinth.com/mod/immersive-paintings) | 5,770,243 | fabric | partial | 4 |
| [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer) | 5,761,364 | fabric | easy | 6 |
| [Mindful Darkness](https://modrinth.com/mod/mindful-darkness) | 5,755,731 | fabric | partial | 4 |
| [Silk](https://modrinth.com/mod/silk) | 5,744,529 | fabric | easy | 15 |
| [Structure Gel API](https://modrinth.com/mod/structure-gel-api) | 5,723,929 |  | can't port (license) | 0 |
| [DragonLoot](https://modrinth.com/mod/dragonloot) | 5,722,821 | fabric | easy | 6 |
| [Wraith Waystones](https://modrinth.com/mod/fwaystones) | 5,718,986 | fabric | hard | 5 |
| [Elytra Trims](https://modrinth.com/mod/elytra-trims) | 5,682,387 | fabric | partial | 12 |
| [VulkanMod](https://modrinth.com/mod/vulkanmod) | 5,637,173 | fabric | hard | 99 |
| [Chat Tools](https://modrinth.com/mod/chat-tools) | 5,630,740 | fabric | partial | 20 |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked) | 5,620,882 |  | can't port (license) | 0 |
| [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings) | 5,619,192 |  | can't port (license) | 0 |
| [Runes](https://modrinth.com/mod/runes) | 5,581,874 |  | can't port (license) | 0 |
| [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler) | 5,546,327 | fabric | partial | 5 |
| [Supplementaries Squared](https://modrinth.com/mod/supplementaries-squared) | 5,541,595 |  | can't port (license) | 0 |
| [Mutant Monsters](https://modrinth.com/mod/mutant-monsters) | 5,530,498 | fabric | partial | 24 |
| [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api) | 5,522,091 | fabric | partial | 26 |
| [Skyblocker • Hypixel Skyblock](https://modrinth.com/mod/skyblocker-liap) | 5,513,424 | fabric | hard | 79 |
| [Reacharound](https://modrinth.com/mod/reacharound) | 5,483,964 |  | can't port (license) | 0 |
| [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight) | 5,473,779 | fabric | partial | 0 |
| [TotemCounter](https://modrinth.com/mod/totemcounter) | 5,447,355 | fabric | partial | 4 |
| [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader) | 5,441,974 | fabric | easy | 0 |
| [Ok Zoomer - It's Zoom!](https://modrinth.com/mod/ok-zoomer) | 5,420,196 |  | can't port (license) | 0 |
| [Friends&Foes (Forge/NeoForge)](https://modrinth.com/mod/friends-and-foes-forge) | 5,417,955 |  | can't port (license) | 0 |
| [SkyHanni for Hypixel SkyBlock](https://modrinth.com/mod/skyhanni) | 5,417,890 | fabric | hard | 38 |
| [No Chat Restrictions](https://modrinth.com/mod/no-chat-restrictions) | 5,403,938 | fabric | hard | 3 |
| [Towers of the Wild Modded](https://modrinth.com/mod/totw-modded) | 5,397,730 |  | can't port (license) | 0 |
| [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors) | 5,388,055 | fabric | easy | 0 |
| [FPS - Display](https://modrinth.com/mod/fpsdisplay) | 5,372,421 | fabric | easy | 0 |
| [Shield Statuses](https://modrinth.com/mod/shield-statuses) | 5,365,282 | fabric | partial | 2 |
| [BedrockIfy](https://modrinth.com/mod/bedrockify) | 5,311,766 |  | can't port (license) | 0 |
| [Structure Pool API](https://modrinth.com/mod/structure-pool-api) | 5,297,746 | fabric | hard | 0 |
| [Entity View Distance](https://modrinth.com/mod/entity-view-distance) | 5,225,602 | fabric | easy | 3 |
| [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks) | 5,198,992 | fabric | hard | 9 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | 5,198,017 | fabric | partial | 1 |
| [Yuushya Townscape](https://modrinth.com/mod/yuushya-townscape) | 5,105,598 |  | can't port (license) | 0 |
| [Corpse](https://modrinth.com/mod/corpse) | 5,099,596 |  | can't port (license) | 0 |
| [Net Music](https://modrinth.com/mod/net-music) | 5,097,063 |  | can't port (license) | 0 |
| [Jade Addons (Fabric)](https://modrinth.com/mod/jade-addons-fabric) | 5,094,102 |  | can't port (license) | 0 |
| [VoidZ](https://modrinth.com/mod/voidz) | 5,074,981 | fabric | partial | 7 |
| [Pufferfish's Skills](https://modrinth.com/mod/skills) | 5,054,138 |  | can't port (license) | 0 |
| [Fragmentum](https://modrinth.com/mod/fragmentum) | 5,045,181 |  | can't port (license) | 0 |
| [Toni's Immersive Lanterns](https://modrinth.com/mod/immersive-lanterns) | 5,039,179 |  | can't port (license) | 0 |
| [Man of Many Planes](https://modrinth.com/mod/man-of-many-planes) | 5,021,376 |  | can't port (license) | 0 |
| [Better Tridents](https://modrinth.com/mod/better-tridents) | 5,021,195 | fabric | partial | 2 |
| [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays) | 4,996,610 |  | can't port (license) | 0 |
| [Jewelry (RPG Series)](https://modrinth.com/mod/jewelry) | 4,992,970 |  | can't port (license) | 0 |
| [Thermoo](https://modrinth.com/mod/thermoo) | 4,986,347 | fabric | partial | 26 |
| [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen) | 4,968,981 | fabric | easy | 3 |
| [YUNG's Cave Biomes](https://modrinth.com/mod/yungs-cave-biomes) | 4,947,755 |  | can't port (license) | 0 |
| [PlayerRevive](https://modrinth.com/mod/playerrevive) | 4,946,494 | neoforge | partial | 7 |
| [Move Subtitles](https://modrinth.com/mod/move-subtitles) | 4,943,636 | fabric | easy | 0 |
| [Common Network](https://modrinth.com/mod/common-network) | 4,942,303 | fabric | easy | 0 |
| [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone) | 4,936,492 | fabric | partial | 2 |
| [Colorful Hearts](https://modrinth.com/mod/colorful-hearts) | 4,933,276 | fabric | partial | 6 |
| [Polymer](https://modrinth.com/mod/polymer) | 4,931,289 | fabric | hard | 203 |
| [Prefab](https://modrinth.com/mod/prefab) | 4,924,569 | fabric | easy | 2 |
| [Snow](https://modrinth.com/mod/snow) | 4,916,582 |  | can't port (license) | 0 |
| [Carved Wood](https://modrinth.com/mod/carved-wood) | 4,907,712 |  | can't port (license) | 0 |
| [Nicer Skies](https://modrinth.com/mod/nicer-skies) | 4,906,852 | fabric | easy | 3 |
| [L2 Library](https://modrinth.com/mod/l2library) | 4,867,478 | neoforge | partial | 0 |
| [Frostiful](https://modrinth.com/mod/frostiful) | 4,851,622 | fabric | partial | 62 |
| [Dungeons and Taverns Ancient City Overhaul](https://modrinth.com/mod/dungeons-and-taverns-ancient-city-overhaul) | 4,830,149 |  | can't port (license) | 0 |
| [ToadLib](https://modrinth.com/mod/toadlib) | 4,802,528 | fabric | hard | 5 |
| [Better Than Mending](https://modrinth.com/mod/better-than-mending) | 4,784,137 | fabric | easy | 0 |
| [Status Effect Timer](https://modrinth.com/mod/statuseffecttimer) | 4,750,073 | fabric | easy | 0 |
| [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn) | 4,723,890 | fabric | easy | 4 |
| [Distraction Free Recipes (EMI / REI / JEI)](https://modrinth.com/mod/distraction-free-recipes) | 4,715,716 |  | can't port (license) | 0 |
| [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes) | 4,710,489 | fabric | partial | 2 |
| [Moar Concrete](https://modrinth.com/mod/moar-concrete) | 4,681,645 | fabric | easy | 0 |
| [Longer Chat History](https://modrinth.com/mod/longer-chat-history) | 4,678,952 |  | can't port (license) | 0 |
| [Diagonal Walls](https://modrinth.com/mod/diagonal-walls) | 4,671,676 | fabric | partial | 0 |
| [Storage Drawers](https://modrinth.com/mod/storagedrawers) | 4,661,249 | fabric | easy | 3 |
| [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes) | 4,659,673 | fabric | hard | 5 |
| [Server Pinger Fixer](https://modrinth.com/mod/serverpingerfixer) | 4,617,916 | fabric | hard | 1 |
| [Diagonal Windows](https://modrinth.com/mod/diagonal-windows) | 4,606,971 | fabric | partial | 0 |
| [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps) | 4,581,590 |  | can't port (license) | 0 |
| [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal) | 4,567,885 | fabric | partial | 2 |
| [WTHIT](https://modrinth.com/mod/wthit) | 4,545,141 |  | can't port (license) | 0 |
| [No Telemetry](https://modrinth.com/mod/no-telemetry) | 4,497,631 | fabric | hard | 4 |
| [LibZ](https://modrinth.com/mod/libz) | 4,478,679 | fabric | partial | 4 |
| [BetterHurtCam](https://modrinth.com/mod/betterhurtcam) | 4,432,339 | fabric | partial | 0 |
| [Medieval Buildings](https://modrinth.com/mod/medieval-buildings) | 4,413,902 |  | can't port (license) | 0 |
| [The Bumblezone - NeoForge/Forge](https://modrinth.com/mod/the-bumblezone) | 4,400,417 |  | can't port (license) | 0 |
| [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn) | 4,396,242 | fabric | hard | 85 |
| [Fast Item Frames](https://modrinth.com/mod/fast-item-frames) | 4,371,729 | fabric | partial | 7 |
| [Plasmo Voice](https://modrinth.com/mod/plasmo-voice) | 4,370,922 | fabric | partial | 29 |
| [CraterLib](https://modrinth.com/mod/craterlib) | 4,349,563 | fabric | hard | 11 |
| [Grind enchantments](https://modrinth.com/mod/grind-enchantments) | 4,348,303 | fabric | partial | 5 |
| [Armor Statues](https://modrinth.com/mod/armor-statues) | 4,322,351 | fabric | partial | 0 |
| [Joy of Painting](https://modrinth.com/mod/joy-of-painting) | 4,308,744 | fabric | partial | 5 |
| [Faux Custom Entity Data](https://modrinth.com/mod/faux-custom-entity-data) | 4,286,757 | fabric | easy | 0 |
| [Female Gender Mod](https://modrinth.com/mod/female-gender) | 4,258,008 | fabric | hard | 17 |
| [Better ModList](https://modrinth.com/mod/better-modlist) | 4,252,497 | neoforge | partial | 12 |
