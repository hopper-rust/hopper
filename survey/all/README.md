# Library survey

Hopper's checker run on the 15901 most downloaded Fabric and NeoForge mods that run on the client for Minecraft 26.x on Modrinth, on 2026-12-02, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| needs a person | 6975 |
| can't port (license) | 5711 |
| partial | 2739 |
| easy | 453 |
| error | 23 |

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.client.Minecraft` | 4121 | `getConnection` (1257), `gameRenderer` (1080), `setScreenAndShow` (927), `getTextureManager` (822), `getDeltaTracker` (588), `keyboardHandler` (569) |
| `net.minecraft.world.level.Level` | 3532 | `playSound` (1503), `getBlockEntity` (1279), `getRandom` (1058), `registryAccess` (891), `addFreshEntity` (801), `addParticle` (789) |
| `net.minecraft.server.level.ServerLevel` | 3506 | `getServer` (1568), `getBlockState` (1289), `dimension` (957), `playSound` (857), `addFreshEntity` (838), `registryAccess` (776) |
| `net.minecraft.server.level.ServerPlayer` | 3169 | `getUUID` (1184), `sendSystemMessage` (1010), `connection` (874), `getInventory` (861), `getX` (638), `getZ` (637) |
| `net.minecraft.world.item.Item` | 3061 | `<init>` (2036), `getDefaultInstance` (880), `getDescriptionId` (406), `appendHoverText` (385), `builtInRegistryHolder` (374), `getName` (306) |
| `net.minecraft.world.InteractionResult` | 2974 | `SUCCESS` (2223), `PASS` (1847), `FAIL` (1267), `CONSUME` (830), `consumesAction` (383), `SUCCESS_SERVER` (372) |
| `net.minecraft.server.MinecraftServer` | 2879 | `getPlayerList` (1438), `execute` (928), `getLevel` (688), `getTickCount` (645), `overworld` (532), `registryAccess` (454) |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 2823 | `blit` (1966), `outline` (542), `itemDecorations` (499), `nextStratum` (370), `setComponentTooltipForNextFrame` (348), `fakeItem` (264) |
| `net.minecraft.core.component.DataComponents` | 2790 | `CUSTOM_NAME` (708), `CUSTOM_DATA` (618), `EQUIPPABLE` (467), `POTION_CONTENTS` (438), `ENCHANTMENTS` (418), `FOOD` (385) |
| `net.minecraft.world.item.Item$Properties` | 2748 | `<init>` (2294), `setId` (1884), `stacksTo` (1468), `useBlockDescriptionPrefix` (923), `component` (742), `durability` (643) |
| `net.minecraft.client.renderer.RenderPipelines` | 2535 | `GUI_TEXTURED` (2249), `GUI` (216), `register` (182), `DEBUG_FILLED_SNIPPET` (95), `LINES_SNIPPET` (78), `GUI_TEXTURED_SNIPPET` (60) |
| `net.minecraft.world.entity.player.Inventory` | 2472 | `getItem` (1285), `getContainerSize` (809), `player` (742), `add` (729), `setItem` (503), `getNonEquipmentItems` (366) |
| `net.minecraft.core.HolderLookup` | 2419 | `listElements` (51), `get` (41), `getOrThrow` (30), `listTags` (14), `listElementIds` (7), `listTagIds` (2) |
| `net.minecraft.world.InteractionResult$Success` | 2375 | `heldItemTransformedTo` (130), `swingSource` (34), `withoutItem` (25), `wasItemInteraction` (5), `shouldSwing` (5), `<init>` (5) |
| `net.minecraft.core.HolderLookup$Provider` | 2355 | `lookupOrThrow` (676), `createSerializationContext` (250), `getOrThrow` (136), `lookup` (123), `create` (29), `get` (23) |
| `net.minecraft.world.phys.AABB` | 2190 | `inflate` (1388), `<init>` (1342), `minY` (731), `maxY` (710), `minX` (698), `minZ` (688) |
| `com.mojang.blaze3d.vertex.PoseStack` | 2081 | `translate` (1563), `popPose` (1540), `pushPose` (1539), `scale` (1239), `mulPose` (752), `last` (604) |
| `net.minecraft.world.InteractionHand` | 2070 | `MAIN_HAND` (1541), `OFF_HAND` (706), `asEquipmentSlot` (253), `values` (176), `ordinal` (53), `equals` (49) |
| `net.minecraft.world.level.ItemLike` | 2039 | `asItem` (331), `toString` (7), `equals` (2), `getClass` (2) |
| `net.minecraft.world.level.block.state.BlockBehaviour$Properties` | 1986 | `strength` (1358), `sound` (1285), `setId` (1223), `of` (1179), `noOcclusion` (953), `mapColor` (923) |
| `net.minecraft.world.level.block.state.BlockBehaviour` | 1862 | `<init>` (10), `getDescriptionId` (9), `simpleCodec` (9), `properties` (5), `getLootTable` (5), `propertiesCodec` (2) |
| `com.mojang.brigadier.builder.RequiredArgumentBuilder` | 1847 | `executes` (1807), `then` (975), `suggests` (838), `argument` (180), `requires` (105), `build` (21) |
| `net.minecraft.world.InteractionResult$Pass` | 1843 | `<init>` (1), `equals` (1) |
| `net.minecraft.world.entity.EntityType` | 1779 | `create` (771), `getDescription` (285), `builtInRegistryHolder` (225), `getCategory` (180), `getKey` (161), `getDescriptionId` (133) |
| `net.minecraft.core.RegistryAccess` | 1777 | `lookupOrThrow` (1198), `lookup` (212), `createSerializationContext` (200), `EMPTY` (96), `fromRegistryOfRegistries` (73), `getOrThrow` (72) |
| `net.minecraft.world.item.CreativeModeTab` | 1773 | `builder` (762), `getDisplayItems` (100), `getType` (80), `getDisplayName` (75), `getSearchTabDisplayItems` (33), `getIconItem` (33) |
| `net.minecraft.world.item.BlockItem` | 1710 | `<init>` (1532), `appendHoverText` (186), `registerBlocks` (126), `useOn` (64), `getDefaultInstance` (53), `getName` (35) |
| `net.minecraft.nbt.CompoundTag` | 1690 | `<init>` (1062), `putString` (766), `put` (766), `contains` (756), `putInt` (732), `putBoolean` (637) |
| `net.minecraft.world.entity.EquipmentSlot` | 1665 | `HEAD` (884), `MAINHAND` (857), `CHEST` (855), `FEET` (757), `LEGS` (723), `OFFHAND` (615) |
| `net.minecraft.core.NonNullList` | 1661 | `get` (1178), `size` (1083), `iterator` (816), `withSize` (700), `set` (635), `clear` (286) |
| `net.minecraft.world.level.block.entity.BlockEntity` | 1654 | `<init>` (830), `saveAdditional` (613), `loadAdditional` (612), `getBlockPos` (401), `getBlockState` (278), `getLevel` (276) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 1610 | `<init>` (756), `slots` (534), `containerId` (406), `removed` (382), `getCarried` (377), `broadcastChanges` (316) |
| `net.minecraft.commands.CommandSourceStack` | 1584 | `sendSuccess` (1129), `sendFailure` (772), `getServer` (662), `permissions` (555), `getPlayerOrException` (525), `getLevel` (426) |
| `net.minecraft.world.inventory.Slot` | 1575 | `getItem` (1403), `hasItem` (973), `<init>` (781), `setChanged` (690), `set` (566), `y` (523) |
| `net.minecraft.commands.Commands` | 1543 | `literal` (1437), `argument` (1137), `hasPermission` (470), `LEVEL_GAMEMASTERS` (438), `getDispatcher` (88), `LEVEL_ADMINS` (62) |
| `net.minecraft.tags.BlockTags` | 1524 | `MINEABLE_WITH_PICKAXE` (485), `LEAVES` (325), `MINEABLE_WITH_AXE` (271), `LOGS` (259), `MINEABLE_WITH_SHOVEL` (201), `INCORRECT_FOR_NETHERITE_TOOL` (189) |
| `net.minecraft.client.renderer.SubmitNodeCollector` | 1516 | `submitCustomGeometry` (712), `submitModel` (386), `order` (313), `submitText` (215), `submitModelPart` (114), `submitShapeOutline` (93) |
| `net.minecraft.core.particles.ParticleTypes` | 1508 | `SMOKE` (437), `FLAME` (320), `HAPPY_VILLAGER` (279), `PORTAL` (235), `END_ROD` (229), `BLOCK` (218) |
| `net.minecraft.server.players.PlayerList` | 1494 | `getPlayers` (1088), `getPlayer` (660), `broadcastSystemMessage` (191), `getPlayerByName` (139), `isOp` (93), `broadcastAll` (60) |
| `net.minecraft.world.item.CreativeModeTab$Builder` | 1487 | `icon` (1474), `title` (1461), `build` (1437), `displayItems` (1316), `withTabsBefore` (180), `withSearchBar` (51) |
| `net.minecraft.world.level.block.SoundType` | 1456 | `WOOD` (505), `METAL` (449), `STONE` (369), `GLASS` (317), `GRASS` (268), `WOOL` (202) |
| `net.minecraft.world.item.Item$TooltipContext` | 1455 | `of` (135), `registries` (76), `EMPTY` (70), `tickRate` (39), `level` (19), `player` (3) |
| `net.minecraft.world.level.storage.ValueInput` | 1428 | `read` (804), `getIntOr` (755), `getBooleanOr` (623), `getStringOr` (344), `getFloatOr` (232), `getString` (212) |
| `net.minecraft.world.item.CreativeModeTab$Output` | 1409 | `accept` (1316), `acceptAll` (82) |
| `net.minecraft.world.item.CreativeModeTab$ItemDisplayParameters` | 1408 | `holders` (121), `<init>` (39), `enabledFeatures` (17), `hasPermissions` (15), `needsUpdate` (2) |
| `net.minecraft.world.level.block.state.StateDefinition` | 1397 | `any` (927), `getPossibleStates` (268), `getProperty` (174), `getProperties` (57), `getOwner` (6), `propertiesCodec` (2) |
| `net.minecraft.world.level.storage.ValueOutput` | 1391 | `putInt` (811), `store` (720), `putBoolean` (620), `putString` (462), `putLong` (232), `child` (223) |
| `net.minecraft.server.network.ServerGamePacketListenerImpl` | 1385 | `send` (694), `player` (543), `getPlayer` (378), `teleport` (114), `<init>` (33), `latency` (26) |
| `net.minecraft.world.item.CreativeModeTabs` | 1351 | `TOOLS_AND_UTILITIES` (487), `COMBAT` (322), `INGREDIENTS` (304), `FUNCTIONAL_BLOCKS` (296), `SPAWN_EGGS` (224), `BUILDING_BLOCKS` (210) |
| `net.minecraft.world.effect.MobEffects` | 1343 | `REGENERATION` (425), `SPEED` (395), `POISON` (384), `SLOWNESS` (363), `FIRE_RESISTANCE` (354), `BLINDNESS` (344) |
| `net.minecraft.world.phys.shapes.VoxelShape` | 1335 | `isEmpty` (640), `bounds` (209), `toAabbs` (197), `move` (176), `max` (172), `forAllBoxes` (111) |
| `net.minecraft.world.item.CreativeModeTab$DisplayItemsGenerator` | 1331 | `accept` (13) |
| `net.minecraft.world.entity.item.ItemEntity` | 1329 | `getItem` (791), `<init>` (683), `discard` (271), `setDeltaMovement` (263), `setItem` (209), `level` (160) |
| `net.minecraft.client.gui.components.Tooltip` | 1315 | `create` (1308), `toCharSequence` (17), `splitTooltip` (12), `<init>` (5), `cachedTooltip` (4), `message` (4) |
| `net.minecraft.world.entity.ai.attributes.Attributes` | 1314 | `ATTACK_DAMAGE` (730), `MOVEMENT_SPEED` (704), `MAX_HEALTH` (669), `ARMOR` (425), `KNOCKBACK_RESISTANCE` (371), `ATTACK_SPEED` (356) |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 1292 | `<init>` (835), `init` (471), `extractBackground` (449), `extractRenderState` (347), `getMenu` (344), `mouseClicked` (245) |
| `net.minecraft.world.item.context.BlockPlaceContext` | 1272 | `getClickedPos` (756), `getLevel` (712), `getHorizontalDirection` (710), `getClickedFace` (380), `getPlayer` (349), `<init>` (343) |
| `net.minecraft.world.InteractionResult$Fail` | 1265 | `equals` (1) |
| `net.minecraft.world.level.block.state.properties.BlockStateProperties` | 1251 | `HORIZONTAL_FACING` (532), `WATERLOGGED` (474), `FACING` (310), `LIT` (260), `POWERED` (205), `AXIS` (181) |
| `net.minecraft.tags.ItemTags` | 1244 | `AXES` (372), `SWORDS` (318), `PICKAXES` (273), `SHOVELS` (253), `HOES` (246), `PLANKS` (226) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.server.MinecraftServer#loadLevel` | 574 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 272 |
| `net.minecraft.client.renderer.entity.LivingEntityRenderer#extractRenderState` | 166 |
| `net.minecraft.client.renderer.entity.player.AvatarRenderer#extractRenderState` | 166 |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 154 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#mouseClicked` | 154 |
| `net.minecraft.world.inventory.AnvilMenu#createResult` | 151 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#extractSlot` | 149 |
| `net.minecraft.world.entity.ExperienceOrb#playerTouch` | 149 |
| `net.minecraft.client.renderer.entity.EntityRenderer#extractRenderState` | 143 |
| `net.minecraft.client.Camera#alignWithEntity` | 140 |
| `net.minecraft.world.item.BoneMealItem#useOn` | 139 |
| `net.minecraft.client.Minecraft` | 136 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#keyPressed` | 136 |
| `net.minecraft.commands.Commands#performCommand` | 136 |
| `net.minecraft.world.item.BlockItem#useOn` | 134 |
| `net.minecraft.server.players.PlayerList#placeNewPlayer` | 118 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#init` | 110 |
| `net.minecraft.client.renderer.entity.layers.EquipmentLayerRenderer#renderLayers` | 109 |
| `net.minecraft.server.level.ServerPlayer#tick` | 106 |
| `net.minecraft.client.renderer.GameRenderer` | 103 |
| `net.minecraft.client.sounds.SoundEngine#play` | 102 |
| `net.minecraft.server.level.ServerPlayer#restoreFrom` | 102 |
| `net.minecraft.world.entity.item.ItemEntity#tick` | 101 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#extractRenderState` | 97 |
| `net.minecraft.server.level.ServerPlayer#die` | 97 |
| `net.minecraft.world.item.crafting.RepairItemRecipe#assemble` | 96 |
| `net.minecraft.client.Camera#update` | 91 |
| `net.minecraft.client.renderer.LightmapRenderStateExtractor#extract` | 90 |
| `net.minecraft.world.entity.item.ItemEntity#playerTouch` | 90 |

## Library mods the ports would depend on

Classes from other mods (config libraries, APIs), by how many mods use them.

| Class | Mods |
| --- | --- |
| `dev.isxander.yacl3.config.v2.api.ConfigClassHandler` | 257 |
| `dev.isxander.yacl3.config.v2.api.ConfigClassHandler$Builder` | 253 |
| `dev.isxander.yacl3.api.OptionGroup` | 248 |
| `dev.isxander.yacl3.config.v2.api.serializer.GsonConfigSerializerBuilder` | 248 |
| `dev.isxander.yacl3.api.OptionGroup$Builder` | 240 |
| `me.shedaniel.clothconfig2.impl.builders.IntSliderBuilder` | 233 |
| `dev.isxander.yacl3.api.controller.IntegerSliderControllerBuilder` | 193 |
| `dev.isxander.yacl3.api.controller.EnumControllerBuilder` | 175 |
| `dev.isxander.yacl3.api.controller.BooleanControllerBuilder` | 147 |
| `dev.isxander.yacl3.api.controller.StringControllerBuilder` | 136 |
| `me.shedaniel.clothconfig2.impl.builders.TextDescriptionBuilder` | 127 |
| `me.shedaniel.clothconfig2.impl.builders.DoubleFieldBuilder` | 117 |
| `dev.isxander.yacl3.api.controller.FloatSliderControllerBuilder` | 108 |
| `me.shedaniel.clothconfig2.impl.builders.FloatFieldBuilder` | 105 |
| `dev.isxander.yacl3.api.controller.ColorControllerBuilder` | 104 |
| `me.shedaniel.autoconfig.serializer.JanksonConfigSerializer` | 103 |
| `me.shedaniel.clothconfig2.impl.builders.ColorFieldBuilder` | 102 |
| `dev.isxander.yacl3.api.ButtonOption` | 100 |
| `dev.isxander.yacl3.api.ButtonOption$Builder` | 99 |
| `dev.isxander.yacl3.api.controller.IntegerFieldControllerBuilder` | 96 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/packet-listener-connection` | 198 |
| `mixins/humanoid-model-setup-anim` | 153 |
| `missing/own-arm-with-item` | 138 |
| `missing/system-toast-add` | 123 |
| `mixins/particle-engine-create-particle` | 123 |
| `missing/chat-history-limit` | 90 |
| `mixins/block-animate-tick` | 60 |
| `missing/camera-is-detached` | 59 |
| `missing/packet-listener-server-brand` | 29 |

## Mods

The 500 most downloaded; all 15,901 are in `survey.json`.

| Mod | Downloads | Loader | Verdict | Unknown classes |
| --- | --- | --- | --- | --- |
| [Fabric API](https://modrinth.com/mod/fabric-api) | 294,645,800 | fabric | needs a person | 0 |
| [Sodium](https://modrinth.com/mod/sodium) | 259,174,712 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 199,186,338 | fabric | needs a person | 301 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 194,921,021 |  | can't port (license) | 0 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 190,767,835 | fabric | needs a person | 352 |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 171,965,452 | fabric | needs a person | 10 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 165,459,981 | fabric | needs a person | 135 |
| [Lithium](https://modrinth.com/mod/lithium) | 148,022,165 | fabric | needs a person | 253 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 141,665,904 | fabric | needs a person | 71 |
| [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl) | 138,562,473 | fabric | needs a person | 409 |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | 134,008,339 | fabric | needs a person | 0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 123,013,100 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 114,220,122 | fabric | needs a person | 166 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | 111,194,547 | fabric | needs a person | 278 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 109,971,399 | fabric | needs a person | 89 |
| [VeinMiner](https://modrinth.com/mod/veinminer) | 109,510,774 | fabric | needs a person | 30 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 108,296,493 | fabric | needs a person | 124 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 108,078,923 |  | can't port (license) | 0 |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 101,510,509 | fabric | needs a person | 42 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 96,624,237 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 90,736,503 | fabric | needs a person | 31 |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 87,759,131 | fabric | needs a person | 327 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 86,590,018 |  | can't port (license) | 0 |
| [ModernFix](https://modrinth.com/mod/modernfix) | 86,052,947 | neoforge | needs a person | 218 |
| [Continuity](https://modrinth.com/mod/continuity) | 81,809,043 | fabric | needs a person | 87 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 80,964,821 | fabric | easy | 2 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 79,770,312 | fabric | needs a person | 173 |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | 78,744,655 |  | can't port (license) | 0 |
| [Text Placeholder API](https://modrinth.com/mod/placeholder-api) | 77,985,367 | fabric | needs a person | 93 |
| [More Culling](https://modrinth.com/mod/moreculling) | 77,382,978 | fabric | needs a person | 103 |
| [Jade 🔍](https://modrinth.com/mod/jade) | 75,704,774 |  | can't port (license) | 0 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 74,382,057 | fabric | needs a person | 37 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 73,984,692 | fabric | easy | 0 |
| [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port) | 73,242,881 | fabric | needs a person | 89 |
| [Collective](https://modrinth.com/mod/collective) | 72,719,741 |  | can't port (license) | 0 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 71,574,556 |  | can't port (license) | 0 |
| [Puzzles Lib](https://modrinth.com/mod/puzzles-lib) | 68,151,980 | fabric | needs a person | 805 |
| [Konkrete](https://modrinth.com/mod/konkrete) | 67,242,282 | fabric | needs a person | 7 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 66,337,285 | fabric | partial | 14 |
| [Balm](https://modrinth.com/mod/balm) | 65,959,450 |  | can't port (license) | 0 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 65,447,124 |  | can't port (license) | 0 |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | 63,386,325 | fabric | needs a person | 79 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 58,249,358 | fabric | needs a person | 40 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 57,040,383 | fabric | needs a person | 230 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | 55,874,649 |  | error: no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods | 0 |
| [Melody](https://modrinth.com/mod/melody) | 54,419,433 | fabric | partial | 1 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 54,268,290 | fabric | needs a person | 45 |
| [oωo (owo-lib)](https://modrinth.com/mod/owo-lib) | 52,213,034 | fabric | needs a person | 397 |
| [Bookshelf](https://modrinth.com/mod/bookshelf-lib) | 50,089,194 | fabric | needs a person | 167 |
| [Essential Mod](https://modrinth.com/mod/essential) | 49,823,905 |  | can't port (license) | 0 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 49,637,746 | fabric | needs a person | 33 |
| [Krypton](https://modrinth.com/mod/krypton) | 46,374,894 | fabric | needs a person | 4 |
| [Fzzy Config](https://modrinth.com/mod/fzzy-config) | 45,852,029 |  | can't port (license) | 0 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 45,244,427 | fabric | needs a person | 50 |
| [Moonlight Lib](https://modrinth.com/mod/moonlight) | 44,459,354 |  | can't port (license) | 0 |
| [TerraBlender](https://modrinth.com/mod/terrablender) | 44,377,826 | fabric | needs a person | 59 |
| [Clumps](https://modrinth.com/mod/clumps) | 44,127,572 | fabric | needs a person | 11 |
| [Searchables](https://modrinth.com/mod/searchables) | 43,874,971 | fabric | easy | 2 |
| [Controlling](https://modrinth.com/mod/controlling) | 43,694,185 | fabric | partial | 19 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 43,073,085 | fabric | needs a person | 135 |
| [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/mod/c2me-fabric) | 43,007,133 | fabric | needs a person | 3 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 42,509,998 | fabric | needs a person | 114 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 42,166,174 |  | can't port (license) | 0 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 42,134,926 | fabric | needs a person | 46 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 40,888,655 | fabric | partial | 7 |
| [Debugify](https://modrinth.com/mod/debugify) | 40,301,613 | fabric | needs a person | 100 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 40,073,269 | fabric | needs a person | 428 |
| [Biomes O' Plenty](https://modrinth.com/mod/biomes-o-plenty) | 39,398,864 |  | can't port (license) | 0 |
| [Iceberg](https://modrinth.com/mod/iceberg) | 38,870,380 |  | can't port (license) | 0 |
| [Distant Horizons](https://modrinth.com/mod/distanthorizons) | 38,703,374 | fabric | needs a person | 239 |
| [Resourceful Lib](https://modrinth.com/mod/resourceful-lib) | 38,314,979 | fabric | needs a person | 167 |
| [Patchouli](https://modrinth.com/mod/patchouli) | 37,829,637 |  | can't port (license) | 0 |
| [YUNG's API](https://modrinth.com/mod/yungs-api) | 37,535,376 | fabric | needs a person | 222 |
| [libIPN](https://modrinth.com/mod/libipn) | 37,465,504 | fabric | needs a person | 102 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 37,137,082 | fabric | needs a person | 69 |
| [SuperMartijn642's Config Lib](https://modrinth.com/mod/supermartijn642s-config-lib) | 34,856,043 |  | can't port (license) | 0 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 34,749,516 | fabric | needs a person | 44 |
| [Curios API](https://modrinth.com/mod/curios) | 34,527,251 | neoforge | needs a person | 243 |
| [CoroUtil](https://modrinth.com/mod/coroutil) | 33,008,516 |  | can't port (license) | 0 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | 32,192,738 | fabric | needs a person | 1 |
| [MidnightLib](https://modrinth.com/mod/midnightlib) | 31,922,066 | fabric | needs a person | 39 |
| [Visuality](https://modrinth.com/mod/visuality) | 31,555,223 | fabric | needs a person | 46 |
| [Forgified Fabric API](https://modrinth.com/mod/forgified-fabric-api) | 31,518,058 | neoforge | needs a person | 0 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 30,883,714 | fabric | needs a person | 0 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 30,754,526 | fabric | partial | 12 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 30,578,293 | fabric | needs a person | 26 |
| [Supplementaries](https://modrinth.com/mod/supplementaries) | 29,839,689 |  | can't port (license) | 0 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 29,334,481 | fabric | needs a person | 81 |
| [Litematica](https://modrinth.com/mod/litematica) | 28,761,027 | fabric | needs a person | 388 |
| [Waystones](https://modrinth.com/mod/waystones) | 28,655,089 |  | can't port (license) | 0 |
| [Carry On](https://modrinth.com/mod/carry-on) | 28,643,815 | fabric | needs a person | 133 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 28,635,276 | fabric | needs a person | 57 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 28,490,994 | fabric | needs a person | 58 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 28,303,547 |  | can't port (license) | 0 |
| [Nature's Compass](https://modrinth.com/mod/natures-compass) | 28,170,954 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,071,208 | fabric | needs a person | 24 |
| [Sinytra Connector](https://modrinth.com/mod/connector) | 27,799,280 | neoforge | needs a person | 29 |
| [Roughly Enough Items (REI)](https://modrinth.com/mod/rei) | 27,784,811 | fabric | needs a person | 300 |
| [Visual Workbench](https://modrinth.com/mod/visual-workbench) | 27,701,534 | fabric | needs a person | 59 |
| [Resourceful Config](https://modrinth.com/mod/resourceful-config) | 27,676,114 | fabric | needs a person | 62 |
| [e4mc](https://modrinth.com/mod/e4mc) | 27,453,769 | fabric | needs a person | 35 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 26,651,432 | fabric | needs a person | 1 |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 26,500,670 | fabric | needs a person | 290 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 26,113,593 | fabric | needs a person | 8 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,043,896 | fabric | easy | 1 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 26,015,544 | fabric | needs a person | 320 |
| [GlitchCore](https://modrinth.com/mod/glitchcore) | 25,814,630 |  | can't port (license) | 0 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 25,708,410 | fabric | needs a person | 22 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 25,550,771 | fabric | needs a person | 6 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 25,362,145 | fabric | needs a person | 74 |
| [Capes](https://modrinth.com/mod/capes) | 25,331,459 | fabric | needs a person | 60 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,129,193 | fabric | needs a person | 0 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,108,911 | fabric | needs a person | 5 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 24,950,061 |  | can't port (license) | 0 |
| [spark](https://modrinth.com/mod/spark) | 24,917,787 | fabric | needs a person | 43 |
| [Comforts](https://modrinth.com/mod/comforts) | 24,836,111 | fabric | needs a person | 160 |
| [Lootr](https://modrinth.com/mod/lootr) | 24,768,914 |  | can't port (license) | 0 |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | 24,413,087 | fabric | needs a person | 216 |
| [Rhino](https://modrinth.com/mod/rhino) | 24,173,723 | fabric | needs a person | 0 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,012,476 |  | can't port (license) | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 23,794,867 | fabric | needs a person | 41 |
| [AttributeFix](https://modrinth.com/mod/attributefix) | 23,759,821 | fabric | needs a person | 6 |
| [Kiwi 🥝](https://modrinth.com/mod/kiwi) | 23,622,645 | fabric | needs a person | 461 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 23,565,739 | fabric | needs a person | 86 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,469,635 | fabric | needs a person | 178 |
| [KubeJS](https://modrinth.com/mod/kubejs) | 23,359,158 | neoforge | needs a person | 755 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 22,599,861 | fabric | needs a person | 107 |
| [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns) | 22,540,659 |  | can't port (license) | 0 |
| [MRU](https://modrinth.com/mod/mru) | 22,381,182 |  | can't port (license) | 0 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 22,378,907 |  | can't port (license) | 0 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,324,573 | fabric | needs a person | 65 |
| [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack) | 22,308,155 | fabric | needs a person | 505 |
| [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage) | 21,653,344 | fabric | needs a person | 276 |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | 21,571,923 |  | can't port (license) | 0 |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | 21,128,538 |  | can't port (license) | 0 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 20,999,420 |  | can't port (license) | 0 |
| [Chunky](https://modrinth.com/mod/chunky) | 20,900,387 | fabric | needs a person | 51 |
| [Amendments](https://modrinth.com/mod/amendments) | 20,757,924 |  | can't port (license) | 0 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 20,623,617 |  | can't port (license) | 0 |
| [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals) | 20,579,424 | fabric | needs a person | 56 |
| [Sounds](https://modrinth.com/mod/sound) | 20,378,550 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 20,228,255 | fabric | needs a person | 425 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,196,998 | fabric | partial | 12 |
| [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib) | 19,797,266 |  | can't port (license) | 0 |
| [Cristel Lib](https://modrinth.com/mod/cristel-lib) | 19,788,578 |  | can't port (license) | 0 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 19,728,306 |  | can't port (license) | 0 |
| [Default Options](https://modrinth.com/mod/default-options) | 19,718,177 |  | can't port (license) | 0 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 19,717,933 | fabric | needs a person | 220 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 19,537,874 |  | can't port (license) | 0 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 19,517,690 | fabric | needs a person | 31 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 19,486,036 | fabric | easy | 0 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,296,435 | fabric | partial | 37 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,207,906 |  | can't port (license) | 0 |
| [Towns and Towers](https://modrinth.com/mod/towns-and-towers) | 19,178,071 |  | can't port (license) | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 19,144,398 | fabric | needs a person | 54 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 18,780,783 |  | can't port (license) | 0 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 18,704,350 | fabric | partial | 2 |
| [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric) | 18,574,876 | fabric | needs a person | 61 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,417,030 | fabric | needs a person | 1 |
| [TCDCommons API](https://modrinth.com/mod/tcdcommons) | 18,213,350 |  | can't port (license) | 0 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,172,495 |  | can't port (license) | 0 |
| [Tectonic](https://modrinth.com/mod/tectonic) | 18,102,720 | fabric | needs a person | 85 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,020,013 | fabric | needs a person | 48 |
| [Easy Anvils](https://modrinth.com/mod/easy-anvils) | 18,018,969 | fabric | needs a person | 84 |
| [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib) | 18,004,809 |  | can't port (license) | 0 |
| [Better Combat](https://modrinth.com/mod/better-combat) | 17,824,104 |  | can't port (license) | 0 |
| [LibJF](https://modrinth.com/mod/libjf) | 17,616,086 | fabric | needs a person | 0 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 17,609,905 | fabric | needs a person | 12 |
| [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated) | 17,345,058 | fabric | needs a person | 635 |
| [ScalableLux](https://modrinth.com/mod/scalablelux) | 17,144,455 | fabric | needs a person | 48 |
| [Yes Steve Model](https://modrinth.com/mod/yes-steve-model) | 16,989,979 |  | can't port (license) | 0 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 16,984,144 | fabric | partial | 18 |
| [CICADA](https://modrinth.com/mod/cicada) | 16,907,530 | fabric | partial | 5 |
| [Not Enough Crashes](https://modrinth.com/mod/notenoughcrashes) | 16,874,628 | fabric | needs a person | 73 |
| [Global Packs](https://modrinth.com/mod/globalpacks) | 16,725,273 |  | can't port (license) | 0 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 16,703,967 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 16,472,739 | fabric | easy | 1 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 16,322,025 | fabric | needs a person | 63 |
| [What Are They Up To (Watut)](https://modrinth.com/mod/what-are-they-up-to) | 16,303,269 |  | can't port (license) | 0 |
| [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api) | 16,239,367 | fabric | needs a person | 0 |
| [BetterEnd](https://modrinth.com/mod/betterend) | 16,201,339 | fabric | needs a person | 608 |
| [JamLib](https://modrinth.com/mod/jamlib) | 16,062,957 | fabric | partial | 31 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,014,725 |  | can't port (license) | 0 |
| [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft) | 15,811,256 | fabric | needs a person | 167 |
| [JourneyMap](https://modrinth.com/mod/journeymap) | 15,790,884 |  | can't port (license) | 0 |
| [ukulib](https://modrinth.com/mod/ukulib) | 15,550,246 | fabric | needs a person | 47 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 15,517,057 |  | can't port (license) | 0 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,220,441 | fabric | needs a person | 23 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,100,186 | fabric | needs a person | 22 |
| [Ping Wheel](https://modrinth.com/mod/ping-wheel) | 15,004,828 | fabric | partial | 56 |
| [Nuit](https://modrinth.com/mod/nuit) | 14,980,193 | fabric | needs a person | 78 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 14,953,195 | fabric | partial | 23 |
| [Easy Magic](https://modrinth.com/mod/easy-magic) | 14,788,904 | fabric | needs a person | 104 |
| [Prickle](https://modrinth.com/mod/prickle) | 14,728,204 | fabric | needs a person | 11 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 14,672,658 | fabric | easy | 1 |
| [Artifacts](https://modrinth.com/mod/artifacts) | 14,652,403 | fabric | needs a person | 301 |
| [Axiom](https://modrinth.com/mod/axiom) | 14,615,303 |  | can't port (license) | 0 |
| [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie) | 14,463,291 | neoforge | partial | 31 |
| [Resourcify](https://modrinth.com/mod/resourcify) | 14,238,681 | fabric | needs a person | 124 |
| [CraftPresence](https://modrinth.com/mod/craftpresence) | 14,168,615 |  | error: response too big for into_string | 0 |
| [Make Bubbles Pop](https://modrinth.com/mod/make_bubbles_pop) | 14,128,392 |  | can't port (license) | 0 |
| [Dynamic Trees](https://modrinth.com/mod/dynamictrees) | 14,092,726 | neoforge | needs a person | 491 |
| [Guard Villagers](https://modrinth.com/mod/guard-villagers) | 14,085,271 |  | can't port (license) | 0 |
| [BetterNether](https://modrinth.com/mod/betternether) | 13,901,104 | fabric | needs a person | 510 |
| [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone) | 13,789,816 | fabric | needs a person | 22 |
| [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm) | 13,780,696 | fabric | needs a person | 127 |
| [Smooth Scrolling](https://modrinth.com/mod/smooth-scroll) | 13,733,181 | fabric | needs a person | 31 |
| [RightClickHarvest](https://modrinth.com/mod/rightclickharvest) | 13,617,996 | fabric | needs a person | 27 |
| [FallingTree](https://modrinth.com/mod/fallingtree) | 13,420,410 | fabric | partial | 40 |
| [Subtle Effects](https://modrinth.com/mod/subtle-effects) | 13,383,929 |  | can't port (license) | 0 |
| [Flashback](https://modrinth.com/mod/flashback) | 13,375,101 |  | can't port (license) | 0 |
| [BCLib](https://modrinth.com/mod/bclib) | 13,209,155 | fabric | needs a person | 367 |
| [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded) | 13,201,024 | fabric | needs a person | 85 |
| [Connector Extras](https://modrinth.com/mod/connector-extras) | 13,038,358 | neoforge | needs a person | 2 |
| [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides) | 12,988,943 | fabric | needs a person | 30 |
| [ModernFix-mVUS](https://modrinth.com/mod/modernfix-mvus) | 12,932,268 | fabric | needs a person | 172 |
| [Villager Names](https://modrinth.com/mod/villager-names-serilum) | 12,926,309 |  | can't port (license) | 0 |
| [GraveStone Mod](https://modrinth.com/mod/gravestone-mod) | 12,904,920 |  | can't port (license) | 0 |
| [Explorer's Compass](https://modrinth.com/mod/explorers-compass) | 12,891,670 |  | can't port (license) | 0 |
| [XaeroPlus](https://modrinth.com/mod/xaeroplus) | 12,529,349 | fabric | needs a person | 121 |
| [Rebind Narrator](https://modrinth.com/mod/rebind-narrator) | 12,507,851 | fabric | easy | 1 |
| [Friends&Foes (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes) | 12,468,256 |  | can't port (license) | 0 |
| [AzureLib](https://modrinth.com/mod/azurelib) | 12,437,482 | fabric | needs a person | 167 |
| [Better Block Entities](https://modrinth.com/mod/better-block-entities) | 12,413,620 | fabric | needs a person | 145 |
| [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs) | 12,347,281 | neoforge | needs a person | 162 |
| [Respackopts](https://modrinth.com/mod/respackopts) | 12,239,022 | fabric | needs a person | 39 |
| [Carpet](https://modrinth.com/mod/carpet) | 12,037,438 | fabric | needs a person | 644 |
| [Diagonal Fences](https://modrinth.com/mod/diagonal-fences) | 11,995,619 | fabric | easy | 0 |
| [Macaw's Windows](https://modrinth.com/mod/macaws-windows) | 11,964,012 |  | can't port (license) | 0 |
| [Naturalist](https://modrinth.com/mod/naturalist) | 11,932,315 |  | can't port (license) | 0 |
| [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) | 11,919,133 | fabric | needs a person | 53 |
| [Advanced Netherite](https://modrinth.com/mod/advanced-netherite) | 11,914,682 |  | can't port (license) | 0 |
| [Blur+](https://modrinth.com/mod/blur-plus) | 11,765,048 | fabric | needs a person | 9 |
| [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls) | 11,749,529 | fabric | needs a person | 43 |
| [Paxi](https://modrinth.com/mod/paxi) | 11,670,247 | fabric | needs a person | 17 |
| [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) | 11,588,964 |  | can't port (license) | 0 |
| [Highlight](https://modrinth.com/mod/highlight) | 11,417,352 | fabric | needs a person | 0 |
| [UniLib](https://modrinth.com/mod/unilib) | 11,249,287 | fabric | needs a person | 64 |
| [Cull Leaves](https://modrinth.com/mod/cull-leaves) | 11,243,173 | fabric | needs a person | 11 |
| [Legendary Tooltips](https://modrinth.com/mod/legendary-tooltips) | 11,199,771 |  | can't port (license) | 0 |
| [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated) | 11,020,276 | fabric | needs a person | 116 |
| [Nature's Spirit](https://modrinth.com/mod/natures-spirit) | 10,990,957 |  | can't port (license) | 0 |
| [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina) | 10,972,852 | fabric | needs a person | 73 |
| [Neat](https://modrinth.com/mod/neat) | 10,950,059 |  | can't port (license) | 0 |
| [Starter Kit](https://modrinth.com/mod/starter-kit) | 10,933,383 |  | can't port (license) | 0 |
| [Client Tweaks](https://modrinth.com/mod/client-tweaks) | 10,859,338 |  | can't port (license) | 0 |
| [Crafting Tweaks](https://modrinth.com/mod/crafting-tweaks) | 10,853,609 |  | can't port (license) | 0 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | 10,845,065 |  | can't port (license) | 0 |
| [Overflowing Bars](https://modrinth.com/mod/overflowing-bars) | 10,811,655 | fabric | partial | 12 |
| [Better Mods Button](https://modrinth.com/mod/better-mods-button) | 10,688,604 | neoforge | needs a person | 39 |
| [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud) | 10,679,158 | fabric | partial | 10 |
| [Nuit Interop](https://modrinth.com/mod/nuit-interop) | 10,632,480 | fabric | needs a person | 50 |
| [Stoneworks](https://modrinth.com/mod/stoneworks) | 10,630,193 | fabric | needs a person | 28 |
| [Fast Paintings](https://modrinth.com/mod/fast-paintings) | 10,562,053 |  | can't port (license) | 0 |
| [Iron Furnaces](https://modrinth.com/mod/iron-furnaces) | 10,406,899 | neoforge | needs a person | 140 |
| [Fast Noise](https://modrinth.com/mod/zfastnoise) | 10,285,975 | fabric | needs a person | 35 |
| [Regions Unexplored](https://modrinth.com/mod/regions-unexplored) | 10,281,605 | fabric | needs a person | 329 |
| [Hardcore Revival](https://modrinth.com/mod/hardcore-revival) | 10,272,532 |  | can't port (license) | 0 |
| [Ambient Environment](https://modrinth.com/mod/ambient-environment) | 10,098,223 | fabric | needs a person | 8 |
| [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges) | 9,996,206 |  | can't port (license) | 0 |
| [The Bumblezone - Fabric](https://modrinth.com/mod/the-bumblezone-fabric) | 9,968,309 |  | can't port (license) | 0 |
| [No Resource Pack Warnings](https://modrinth.com/mod/no-resource-pack-warnings) | 9,927,535 | fabric | needs a person | 2 |
| [AsyncParticles](https://modrinth.com/mod/asyncparticles) | 9,818,249 | fabric | needs a person | 119 |
| [Trading Post](https://modrinth.com/mod/trading-post) | 9,780,786 | fabric | needs a person | 94 |
| [Just Enough Effect Descriptions (JEED)](https://modrinth.com/mod/just-enough-effect-descriptions-jeed) | 9,757,458 |  | can't port (license) | 0 |
| [bad packets](https://modrinth.com/mod/badpackets) | 9,747,230 | fabric | needs a person | 19 |
| [Traveler's Titles](https://modrinth.com/mod/travelers-titles) | 9,657,121 | fabric | partial | 25 |
| [Chef's Delight - Farmer's Delight Villagers](https://modrinth.com/mod/chefs-delight) | 9,645,601 | fabric | needs a person | 38 |
| [Immersive Melodies](https://modrinth.com/mod/immersive-melodies) | 9,538,186 | fabric | needs a person | 81 |
| [Xaero Zoomout](https://modrinth.com/mod/xaero-zoomout) | 9,516,857 | fabric | needs a person | 0 |
| [Stendhal](https://modrinth.com/mod/stendhal) | 9,432,449 |  | can't port (license) | 0 |
| [Villages&Pillages](https://modrinth.com/mod/villages-and-pillages) | 9,364,289 |  | can't port (license) | 0 |
| [Rechiseled](https://modrinth.com/mod/rechiseled) | 9,349,981 |  | can't port (license) | 0 |
| [VillagersPlus](https://modrinth.com/mod/villagersplus) | 9,348,700 | fabric | needs a person | 171 |
| [Item Borders](https://modrinth.com/mod/item-borders) | 9,248,846 |  | can't port (license) | 0 |
| [Smooth Swapping](https://modrinth.com/mod/smooth-swapping) | 9,039,347 | fabric | needs a person | 32 |
| [Not Enough Recipe Book [NERB]](https://modrinth.com/mod/notenoughrecipebook) | 8,931,708 |  | can't port (license) | 0 |
| [Noxesium](https://modrinth.com/mod/noxesium) | 8,920,390 | fabric | needs a person | 194 |
| [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough) | 8,804,892 | fabric | needs a person | 81 |
| [Magnum Torch](https://modrinth.com/mod/magnum-torch) | 8,767,675 | fabric | needs a person | 46 |
| [Enchanting Infuser](https://modrinth.com/mod/enchanting-infuser) | 8,643,577 | fabric | needs a person | 113 |
| [Just Enough Breeding (JEBr)](https://modrinth.com/mod/justenoughbreeding) | 8,633,179 | fabric | needs a person | 40 |
| [AdoraBuild: Structures](https://modrinth.com/mod/adorabuild-structures) | 8,595,136 |  | can't port (license) | 0 |
| [Macaw's Doors](https://modrinth.com/mod/macaws-doors) | 8,591,338 | fabric | needs a person | 36 |
| [Particle Effects](https://modrinth.com/mod/particle-effects) | 8,587,225 |  | can't port (license) | 0 |
| [ViaFabricPlus](https://modrinth.com/mod/viafabricplus) | 8,559,027 | fabric | needs a person | 469 |
| [Ageing Spawners](https://modrinth.com/mod/ageing-spawners) | 8,536,899 | neoforge | needs a person | 33 |
| [Cool Rain](https://modrinth.com/mod/coolrain) | 8,511,466 |  | can't port (license) | 0 |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | 8,482,430 | fabric | needs a person | 341 |
| [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs) | 8,454,840 |  | can't port (license) | 0 |
| [TslatEntityStatus](https://modrinth.com/mod/tslatentitystatus) | 8,438,249 | fabric | needs a person | 124 |
| [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen) | 8,420,578 | fabric | needs a person | 27 |
| [Custom Villager Trades](https://modrinth.com/mod/custom-villager-trades) | 8,374,777 |  | can't port (license) | 0 |
| [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic) | 8,347,419 | fabric | needs a person | 216 |
| [CobbleFurnies](https://modrinth.com/mod/cobblefurnies) | 8,346,367 | fabric | needs a person | 155 |
| [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info) | 8,335,726 | fabric | needs a person | 548 |
| [Status Effect Bars](https://modrinth.com/mod/status-effect-bars) | 8,251,715 | fabric | partial | 8 |
| [Config Manager](https://modrinth.com/mod/configmanager) | 8,247,914 | fabric | easy | 1 |
| [GPUBooster](https://modrinth.com/mod/gputape) | 8,212,699 | fabric | needs a person | 13 |
| [Tweakeroo](https://modrinth.com/mod/tweakeroo) | 8,188,573 | fabric | needs a person | 221 |
| [Emotecraft](https://modrinth.com/mod/emotecraft) | 8,183,477 | fabric | needs a person | 181 |
| [FPS Reducer](https://modrinth.com/mod/fps-reducer) | 8,141,061 |  | can't port (license) | 0 |
| [voxy](https://modrinth.com/mod/voxy) | 8,115,883 |  | can't port (license) | 0 |
| [Crawl](https://modrinth.com/mod/crawl) | 8,060,693 | fabric | needs a person | 27 |
| [Kambrik](https://modrinth.com/mod/kambrik) | 8,039,506 | fabric | needs a person | 147 |
| [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 7,940,021 |  | can't port (license) | 0 |
| [Nyf's Spiders](https://modrinth.com/mod/nyfs-spiders) | 7,938,809 | fabric | needs a person | 57 |
| [Drip Sounds](https://modrinth.com/mod/dripsounds) | 7,891,358 | fabric | partial | 3 |
| [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs) | 7,818,789 |  | can't port (license) | 0 |
| [Immersive Armors](https://modrinth.com/mod/immersive-armors) | 7,810,899 | fabric | needs a person | 106 |
| [Simple Rich Discord Presence](https://modrinth.com/mod/srdp) | 7,752,502 |  | can't port (license) | 0 |
| [Cave Dust](https://modrinth.com/mod/cave-dust) | 7,697,703 | fabric | partial | 19 |
| [Full Brightness Toggle](https://modrinth.com/mod/full-brightness-toggle) | 7,673,915 |  | can't port (license) | 0 |
| [Better Archeology](https://modrinth.com/mod/better-archeology) | 7,669,980 | fabric | needs a person | 292 |
| [Nvidium](https://modrinth.com/mod/nvidium) | 7,659,142 | fabric | needs a person | 27 |
| [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture) | 7,655,859 |  | can't port (license) | 0 |
| [Bartering Station](https://modrinth.com/mod/bartering-station) | 7,625,500 | fabric | needs a person | 77 |
| [Auth Me](https://modrinth.com/mod/auth-me) | 7,589,262 | fabric | needs a person | 31 |
| [Punchy!](https://modrinth.com/mod/punchy-fpa) | 7,567,067 |  | can't port (license) | 0 |
| [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp) | 7,543,056 | fabric | needs a person | 85 |
| [AdventureZ](https://modrinth.com/mod/adventurez) | 7,541,634 | fabric | needs a person | 409 |
| [Better Selection](https://modrinth.com/mod/better-selection) | 7,541,081 | fabric | partial | 1 |
| [Wakes](https://modrinth.com/mod/wakes) | 7,533,953 | fabric | needs a person | 89 |
| [Library Ferret](https://modrinth.com/mod/library-ferret) | 7,526,705 |  | can't port (license) | 0 |
| [Better Compatibility Checker](https://modrinth.com/mod/better-compatibility-checker) | 7,495,127 |  | can't port (license) | 0 |
| [Chat Patches](https://modrinth.com/mod/chatpatches) | 7,409,534 | fabric | needs a person | 95 |
| [Just Enough Resources (JER)](https://modrinth.com/mod/just-enough-resources-jer) | 7,324,025 |  | can't port (license) | 0 |
| [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin) | 7,284,052 | fabric | needs a person | 51 |
| [Dynamic Surroundings](https://modrinth.com/mod/dynamicsurroundingsfabric) | 7,279,927 | fabric | needs a person | 343 |
| [Every Compat (Wood Good)](https://modrinth.com/mod/every-compat) | 7,271,384 |  | can't port (license) | 0 |
| [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement) | 7,251,011 | fabric | needs a person | 35 |
| [Difficulty Lock](https://modrinth.com/mod/difficulty-lock) | 7,220,143 |  | can't port (license) | 0 |
| [Nether Chested](https://modrinth.com/mod/nether-chested) | 7,164,932 | fabric | needs a person | 106 |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | 7,158,368 |  | can't port (license) | 0 |
| [SmartBrainLib](https://modrinth.com/mod/smartbrainlib) | 7,154,153 | fabric | needs a person | 136 |
| [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster) | 7,141,243 | fabric | needs a person | 76 |
| [Sit](https://modrinth.com/mod/bl4cks-sit) | 7,138,234 | fabric | needs a person | 30 |
| [Jump Over Fences](https://modrinth.com/mod/jump-over-fences) | 7,130,617 | fabric | partial | 16 |
| [Bridging Mod](https://modrinth.com/mod/bridging-mod) | 7,109,362 | fabric | partial | 38 |
| [Configured Defaults](https://modrinth.com/mod/configured-defaults) | 7,083,946 | fabric | needs a person | 0 |
| [MiniHUD](https://modrinth.com/mod/minihud) | 7,064,872 | fabric | needs a person | 244 |
| [Combat Roll](https://modrinth.com/mod/combat-roll) | 7,009,464 | fabric | partial | 40 |
| [KleeSlabs](https://modrinth.com/mod/kleeslabs) | 6,991,346 |  | can't port (license) | 0 |
| [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul) | 6,949,463 | fabric | partial | 7 |
| [TrashSlot](https://modrinth.com/mod/trashslot) | 6,922,197 |  | can't port (license) | 0 |
| [WalksyLib](https://modrinth.com/mod/walksylib) | 6,906,297 | fabric | needs a person | 148 |
| [Immersive UI](https://modrinth.com/mod/immersive-ui) | 6,886,923 |  | can't port (license) | 0 |
| [Fast Scrolling](https://modrinth.com/mod/fast-scrolling) | 6,835,660 | fabric | needs a person | 0 |
| [Sawmill](https://modrinth.com/mod/universal-sawmill) | 6,734,549 |  | can't port (license) | 0 |
| [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep) | 6,723,634 | fabric | partial | 12 |
| [YUNG's Menu Tweaks](https://modrinth.com/mod/yungs-menu-tweaks) | 6,710,376 | fabric | needs a person | 14 |
| [Explorations](https://modrinth.com/mod/explorations) | 6,707,658 |  | can't port (license) | 0 |
| [Tool Stats](https://modrinth.com/mod/tool-stats) | 6,702,517 | fabric | needs a person | 6 |
| [Client Sort](https://modrinth.com/mod/clientsort) | 6,701,947 | fabric | needs a person | 76 |
| [True Ending - Ender Dragon Overhaul](https://modrinth.com/mod/true-ending) | 6,685,678 |  | can't port (license) | 0 |
| [Cape Provider](https://modrinth.com/mod/cape-provider) | 6,539,489 | fabric | needs a person | 64 |
| [Spell Engine](https://modrinth.com/mod/spell-engine) | 6,515,818 | fabric | needs a person | 427 |
| [Applied Energistics 2](https://modrinth.com/mod/ae2) | 6,503,369 |  | can't port (license) | 0 |
| [End Remastered](https://modrinth.com/mod/endrem) | 6,485,720 | fabric | needs a person | 114 |
| [Create: Enchantment Industry](https://modrinth.com/mod/create-enchantment-industry) | 6,483,184 | fabric | needs a person | 252 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | 6,439,359 | neoforge | needs a person | 39 |
| [Exordium](https://modrinth.com/mod/exordium) | 6,408,756 | fabric | needs a person | 10 |
| [Held Item Info](https://modrinth.com/mod/held-item-info) | 6,345,153 | fabric | needs a person | 54 |
| [Cobweb](https://modrinth.com/mod/cobweb) | 6,329,738 |  | can't port (license) | 0 |
| [Simple Hats](https://modrinth.com/mod/simple-hats) | 6,234,083 |  | can't port (license) | 0 |
| [Spell Power Attributes](https://modrinth.com/mod/spell-power) | 6,231,492 | fabric | needs a person | 58 |
| [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) | 6,207,595 | neoforge | needs a person | 65 |
| [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated) | 6,179,573 | fabric | needs a person | 22 |
| [Jade Addons (Neo/Forge)](https://modrinth.com/mod/jade-addons-forge) | 6,173,027 |  | can't port (license) | 0 |
| [Camera Utils](https://modrinth.com/mod/camera-utils) | 6,172,281 |  | can't port (license) | 0 |
| [Fadeless](https://modrinth.com/mod/fadeless) | 6,130,792 | fabric | needs a person | 5 |
| [From The Fog](https://modrinth.com/mod/from-the-fog) | 6,076,994 |  | can't port (license) | 0 |
| [SecurityCraft](https://modrinth.com/mod/security-craft) | 6,075,138 | neoforge | needs a person | 790 |
| [Ecologics](https://modrinth.com/mod/ecologics) | 6,054,235 |  | can't port (license) | 0 |
| [Music Notification](https://modrinth.com/mod/music-notification) | 6,049,506 | fabric | needs a person | 74 |
| [Gnetum](https://modrinth.com/mod/gnetum) | 6,005,089 | fabric | needs a person | 39 |
| [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher) | 5,964,492 | fabric | needs a person | 62 |
| [Sophisticated Storage](https://modrinth.com/mod/sophisticated-storage) | 5,962,993 |  | can't port (license) | 0 |
| [Snowy Spirit](https://modrinth.com/mod/snowy-spirit) | 5,962,060 |  | can't port (license) | 0 |
| [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) | 5,947,279 | neoforge | needs a person | 62 |
| [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes) | 5,931,614 | fabric | needs a person | 5 |
| [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged) | 5,916,972 | fabric | needs a person | 117 |
| [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings) | 5,885,147 | fabric | needs a person | 28 |
| [Better Clouds](https://modrinth.com/mod/better-clouds) | 5,808,698 | fabric | needs a person | 136 |
| [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn) | 5,784,931 | fabric | needs a person | 1 |
| [Promenade](https://modrinth.com/mod/promenade) | 5,762,125 |  | can't port (license) | 0 |
| [Better Days](https://modrinth.com/mod/betterdays) | 5,753,752 | fabric | needs a person | 34 |
| [Wizards (RPG Series)](https://modrinth.com/mod/wizards) | 5,735,322 |  | can't port (license) | 0 |
| [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric) | 5,710,411 | fabric | needs a person | 577 |
| [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt) | 5,652,636 | fabric | needs a person | 200 |
| [Silk](https://modrinth.com/mod/silk) | 5,640,760 | fabric | needs a person | 0 |
| [DragonLoot](https://modrinth.com/mod/dragonloot) | 5,609,701 | fabric | needs a person | 105 |
| [MaFgLib](https://modrinth.com/mod/mafglib) | 5,608,198 | neoforge | needs a person | 441 |
| [Mindful Darkness](https://modrinth.com/mod/mindful-darkness) | 5,586,557 | fabric | needs a person | 30 |
| [Wraith Waystones](https://modrinth.com/mod/fwaystones) | 5,579,852 | fabric | needs a person | 160 |
| [Immersive Paintings](https://modrinth.com/mod/immersive-paintings) | 5,568,065 | fabric | needs a person | 117 |
| [Structure Gel API](https://modrinth.com/mod/structure-gel-api) | 5,566,336 |  | can't port (license) | 0 |
| [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod) | 5,514,544 | fabric | easy | 2 |
| [Elytra Trims](https://modrinth.com/mod/elytra-trims) | 5,510,742 | fabric | needs a person | 172 |
| [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer) | 5,484,878 | fabric | partial | 17 |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked) | 5,481,799 |  | can't port (license) | 0 |
| [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings) | 5,471,278 |  | can't port (license) | 0 |
| [VulkanMod](https://modrinth.com/mod/vulkanmod) | 5,469,991 | fabric | needs a person | 266 |
| [Just Enough Professions (JEP)](https://modrinth.com/mod/just-enough-professions-jep) | 5,467,772 | fabric | partial | 10 |
| [Runes](https://modrinth.com/mod/runes) | 5,445,078 |  | can't port (license) | 0 |
| [Chat Tools](https://modrinth.com/mod/chat-tools) | 5,417,164 | fabric | needs a person | 100 |
| [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api) | 5,351,340 | fabric | needs a person | 46 |
| [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler) | 5,350,428 | fabric | partial | 39 |
| [Reacharound](https://modrinth.com/mod/reacharound) | 5,337,312 |  | can't port (license) | 0 |
| [Mutant Monsters](https://modrinth.com/mod/mutant-monsters) | 5,334,231 | fabric | needs a person | 416 |
| [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader) | 5,300,166 | fabric | needs a person | 5 |
| [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight) | 5,277,744 | fabric | needs a person | 6 |
| [Friends&Foes (Forge/NeoForge)](https://modrinth.com/mod/friends-and-foes-forge) | 5,272,646 |  | can't port (license) | 0 |
| [BedrockIfy](https://modrinth.com/mod/bedrockify) | 5,263,095 |  | can't port (license) | 0 |
| [Kaleidoscope World Liquor](https://modrinth.com/mod/kaleidoscope-world-liquor) | 5,258,959 |  | can't port (license) | 0 |
| [Skyblocker • Hypixel Skyblock](https://modrinth.com/mod/skyblocker-liap) | 5,226,628 | fabric | needs a person | 645 |
| [TotemCounter](https://modrinth.com/mod/totemcounter) | 5,167,010 | fabric | partial | 19 |
| [Structure Pool API](https://modrinth.com/mod/structure-pool-api) | 5,143,337 | fabric | needs a person | 10 |
| [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors) | 5,134,292 | fabric | needs a person | 16 |
| [FPS - Display](https://modrinth.com/mod/fpsdisplay) | 5,119,121 | fabric | partial | 13 |
| [Ok Zoomer - It's Zoom!](https://modrinth.com/mod/ok-zoomer) | 5,099,713 |  | can't port (license) | 0 |
| [SkyHanni for Hypixel SkyBlock](https://modrinth.com/mod/skyhanni) | 5,086,991 | fabric | needs a person | 474 |
| [Entity View Distance](https://modrinth.com/mod/entity-view-distance) | 5,006,732 | fabric | needs a person | 46 |
| [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks) | 4,982,821 | fabric | needs a person | 14 |
| [Yuushya Townscape](https://modrinth.com/mod/yuushya-townscape) | 4,978,798 |  | can't port (license) | 0 |
| [Net Music](https://modrinth.com/mod/net-music) | 4,969,206 |  | can't port (license) | 0 |
| [VoidZ](https://modrinth.com/mod/voidz) | 4,946,990 | fabric | needs a person | 80 |
| [Man of Many Planes](https://modrinth.com/mod/man-of-many-planes) | 4,898,321 |  | can't port (license) | 0 |
| [Better Tridents](https://modrinth.com/mod/better-tridents) | 4,894,002 | fabric | needs a person | 85 |
| [Jade Addons (Fabric)](https://modrinth.com/mod/jade-addons-fabric) | 4,888,137 |  | can't port (license) | 0 |
| [Corpse](https://modrinth.com/mod/corpse) | 4,877,199 |  | can't port (license) | 0 |
| [Jewelry (RPG Series)](https://modrinth.com/mod/jewelry) | 4,865,644 |  | can't port (license) | 0 |
| [Thermoo](https://modrinth.com/mod/thermoo) | 4,860,870 | fabric | needs a person | 125 |
| [PlayerRevive](https://modrinth.com/mod/playerrevive) | 4,848,496 | neoforge | needs a person | 65 |
| [Prefab](https://modrinth.com/mod/prefab) | 4,844,895 | fabric | needs a person | 211 |
| [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen) | 4,844,541 | fabric | needs a person | 15 |
| [Pufferfish's Skills](https://modrinth.com/mod/skills) | 4,832,704 |  | can't port (license) | 0 |
| [Colorful Hearts](https://modrinth.com/mod/colorful-hearts) | 4,822,381 | fabric | needs a person | 34 |
| [Nicer Skies](https://modrinth.com/mod/nicer-skies) | 4,804,643 | fabric | needs a person | 41 |
| [Snow](https://modrinth.com/mod/snow) | 4,785,708 |  | can't port (license) | 0 |
| [No Chat Restrictions](https://modrinth.com/mod/no-chat-restrictions) | 4,784,991 | fabric | needs a person | 5 |
| [Fragmentum](https://modrinth.com/mod/fragmentum) | 4,777,878 |  | can't port (license) | 0 |
| [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays) | 4,773,176 |  | can't port (license) | 0 |
| [YUNG's Cave Biomes](https://modrinth.com/mod/yungs-cave-biomes) | 4,765,431 |  | can't port (license) | 0 |
| [Frostiful](https://modrinth.com/mod/frostiful) | 4,755,698 | fabric | needs a person | 462 |
| [Move Subtitles](https://modrinth.com/mod/move-subtitles) | 4,754,295 | fabric | easy | 0 |
| [Common Network](https://modrinth.com/mod/common-network) | 4,718,101 | fabric | needs a person | 19 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | 4,716,310 | fabric | partial | 34 |
| [Polymer](https://modrinth.com/mod/polymer) | 4,697,899 | fabric | needs a person | 0 |
| [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone) | 4,694,694 | fabric | partial | 11 |
| [Dungeons and Taverns Ancient City Overhaul](https://modrinth.com/mod/dungeons-and-taverns-ancient-city-overhaul) | 4,693,269 |  | can't port (license) | 0 |
| [Shield Statuses](https://modrinth.com/mod/shield-statuses) | 4,677,504 | fabric | needs a person | 26 |
| [Carved Wood](https://modrinth.com/mod/carved-wood) | 4,677,199 |  | can't port (license) | 0 |
| [Better Than Mending](https://modrinth.com/mod/better-than-mending) | 4,610,664 | fabric | needs a person | 7 |
| [L2 Library](https://modrinth.com/mod/l2library) | 4,608,490 | neoforge | easy | 0 |
| [Longer Chat History](https://modrinth.com/mod/longer-chat-history) | 4,587,172 |  | can't port (license) | 0 |
| [ToadLib](https://modrinth.com/mod/toadlib) | 4,580,422 | fabric | needs a person | 86 |
| [Diagonal Walls](https://modrinth.com/mod/diagonal-walls) | 4,480,560 | fabric | easy | 0 |
| [Diagonal Windows](https://modrinth.com/mod/diagonal-windows) | 4,472,426 | fabric | easy | 0 |
| [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal) | 4,446,216 | fabric | needs a person | 77 |
| [Storage Drawers](https://modrinth.com/mod/storagedrawers) | 4,445,526 | fabric | needs a person | 234 |
| [Status Effect Timer](https://modrinth.com/mod/statuseffecttimer) | 4,445,217 | fabric | partial | 1 |
| [WTHIT](https://modrinth.com/mod/wthit) | 4,435,576 |  | can't port (license) | 0 |
| [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn) | 4,408,112 | fabric | partial | 26 |
| [LibZ](https://modrinth.com/mod/libz) | 4,389,348 | fabric | needs a person | 29 |
| [Server Pinger Fixer](https://modrinth.com/mod/serverpingerfixer) | 4,389,085 | fabric | needs a person | 0 |
| [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps) | 4,361,478 |  | can't port (license) | 0 |
| [The Bumblezone - NeoForge/Forge](https://modrinth.com/mod/the-bumblezone) | 4,336,882 |  | can't port (license) | 0 |
| [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes) | 4,327,782 | fabric | needs a person | 0 |
| [Medieval Buildings](https://modrinth.com/mod/medieval-buildings) | 4,308,998 |  | can't port (license) | 0 |
| [No Telemetry](https://modrinth.com/mod/no-telemetry) | 4,294,745 | fabric | needs a person | 5 |
| [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn) | 4,287,865 |  | error: response too big for into_string | 0 |
| [Grind enchantments](https://modrinth.com/mod/grind-enchantments) | 4,256,207 | fabric | needs a person | 57 |
| [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes) | 4,253,160 | fabric | needs a person | 10 |
| [Plasmo Voice](https://modrinth.com/mod/plasmo-voice) | 4,232,939 | fabric | needs a person | 176 |
| [BetterHurtCam](https://modrinth.com/mod/betterhurtcam) | 4,226,558 | fabric | easy | 0 |
| [Joy of Painting](https://modrinth.com/mod/joy-of-painting) | 4,172,526 | fabric | needs a person | 137 |
| [Armor Statues](https://modrinth.com/mod/armor-statues) | 4,137,022 | fabric | needs a person | 26 |
| [CraterLib](https://modrinth.com/mod/craterlib) | 4,136,475 | fabric | needs a person | 93 |
| [Female Gender Mod](https://modrinth.com/mod/female-gender) | 4,126,337 | fabric | needs a person | 216 |
| [Fast Item Frames](https://modrinth.com/mod/fast-item-frames) | 4,120,818 | fabric | needs a person | 144 |
| [Better ModList](https://modrinth.com/mod/better-modlist) | 4,115,764 | neoforge | needs a person | 128 |
| [Faux Custom Entity Data](https://modrinth.com/mod/faux-custom-entity-data) | 4,108,368 | fabric | needs a person | 3 |
| [Lighty](https://modrinth.com/mod/lighty) | 4,099,759 | fabric | needs a person | 45 |
| [Autochef's Delight](https://modrinth.com/mod/autochefs-delight) | 4,094,262 |  | can't port (license) | 0 |
| [TalkBubbles](https://modrinth.com/mod/talkbubbles) | 4,082,972 | fabric | needs a person | 31 |
| [Screenshot Viewer](https://modrinth.com/mod/screenshot-viewer) | 4,071,850 | fabric | partial | 38 |
| [MezzConfig](https://modrinth.com/mod/mezzconfig) | 4,069,915 | fabric | needs a person | 15 |
| [Crate Delight](https://modrinth.com/mod/crate-delight) | 4,056,561 | fabric | needs a person | 12 |
| [SeasonHud-Fabric](https://modrinth.com/mod/seasonhud-fabric) | 4,048,961 | fabric | partial | 17 |
| [Universal Ores](https://modrinth.com/mod/universal_ores) | 4,001,692 |  | can't port (license) | 0 |
| [World Play Time](https://modrinth.com/mod/world-play-time) | 3,971,196 | fabric | needs a person | 17 |
| [Inventory Particles](https://modrinth.com/mod/inventory-particles) | 3,938,734 |  | can't port (license) | 0 |
| [Ube's Delight](https://modrinth.com/mod/ubes-delight) | 3,931,218 | fabric | needs a person | 309 |
| [Skin Shuffle](https://modrinth.com/mod/skinshuffle) | 3,924,657 |  | can't port (license) | 0 |
| [Emoji Type](https://modrinth.com/mod/emoji-type) | 3,889,079 | fabric | needs a person | 21 |
| [Friends&Foes - Beekeeper Hut (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes-beekeeper-hut-fabric) | 3,886,376 |  | can't port (license) | 0 |
| [Building Wands](https://modrinth.com/mod/building-wands) | 3,883,010 | fabric | needs a person | 174 |
| [Title Fixer](https://modrinth.com/mod/title-fixer) | 3,858,365 | fabric | partial | 3 |
| [Smooth Scrolling Refurbished](https://modrinth.com/mod/smooth-scrolling-refurbished) | 3,856,264 | fabric | needs a person | 12 |
