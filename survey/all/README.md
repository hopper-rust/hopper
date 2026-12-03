# Library survey

Hopper's checker run on the 15921 most downloaded Fabric and NeoForge mods that run on the client for Minecraft 26.x on Modrinth, on 2026-12-03, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| can't port (license) | 5725 |
| partial | 5161 |
| needs a person | 3856 |
| easy | 1151 |
| error | 28 |

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.client.Minecraft` | 3675 | `getConnection` (1259), `gameRenderer` (1081), `getTextureManager` (823), `keyboardHandler` (566), `mouseHandler` (504), `getModelManager` (453) |
| `net.minecraft.server.level.ServerPlayer` | 2338 | `getItemBySlot` (195), `getDisplayName` (192), `getScoreboardName` (184), `awardStat` (172), `isShiftKeyDown` (160), `setItemInHand` (160) |
| `net.minecraft.world.entity.player.Inventory` | 2113 | `player` (741), `add` (729), `setItem` (501), `getNonEquipmentItems` (366), `placeItemBackInInventory` (306), `setChanged` (246) |
| `net.minecraft.server.level.ServerLevel` | 2075 | `getChunkSource` (573), `getChunk` (207), `getBiome` (207), `getWorldBorder` (195), `dimensionType` (193), `clip` (156) |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 1932 | `outline` (543), `itemDecorations` (500), `nextStratum` (371), `setComponentTooltipForNextFrame` (348), `fakeItem` (266), `requestCursor` (231) |
| `net.minecraft.world.level.Level` | 1892 | `broadcastEntityEvent` (249), `noCollision` (222), `getChunkSource` (188), `canSeeSky` (169), `getNearestPlayer` (155), `getPlayerByUUID` (151) |
| `net.minecraft.core.HolderLookup$Provider` | 1675 | `getOrThrow` (136), `lookup` (123), `create` (30), `get` (23), `holderOrThrow` (10), `listRegistries` (8) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 1610 | `<init>` (754), `slots` (537), `containerId` (407), `removed` (381), `getCarried` (379), `broadcastChanges` (317) |
| `net.minecraft.world.inventory.Slot` | 1577 | `getItem` (1406), `hasItem` (972), `<init>` (779), `setChanged` (689), `set` (566), `y` (526) |
| `net.minecraft.world.item.Item` | 1513 | `getDescriptionId` (408), `getName` (307), `toString` (192), `components` (187), `inventoryTick` (148), `BY_BLOCK` (147) |
| `net.minecraft.server.MinecraftServer` | 1343 | `reloadableRegistries` (224), `isDedicatedServer` (168), `createCommandSourceStack` (145), `isSameThread` (141), `getWorldData` (132), `services` (111) |
| `net.minecraft.client.gui.components.Tooltip` | 1317 | `create` (1310), `toCharSequence` (17), `splitTooltip` (12), `<init>` (5), `cachedTooltip` (4), `message` (4) |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 1294 | `<init>` (834), `extractBackground` (447), `getMenu` (347), `containerTick` (160), `getTitle` (96), `extractLabels` (81) |
| `net.minecraft.world.level.block.entity.BlockEntity` | 1283 | `getBlockPos` (401), `getBlockState` (279), `getLevel` (277), `getType` (181), `setRemoved` (145), `preRemoveSideEffects` (145) |
| `net.minecraft.client.renderer.rendertype.RenderTypes` | 1216 | `entityCutout` (369), `entityTranslucent` (349), `lines` (214), `entitySolid` (133), `eyes` (121), `armorCutoutNoCull` (114) |
| `net.minecraft.client.gui.components.AbstractWidget` | 1188 | `<init>` (583), `setY` (334), `getY` (326), `extractRenderState` (319), `getHeight` (310), `visible` (309) |
| `net.minecraft.client.renderer.texture.OverlayTexture` | 1187 | `NO_OVERLAY` (1173), `pack` (50), `u` (24), `v` (23), `getTextureView` (14), `<init>` (1) |
| `com.mojang.blaze3d.vertex.VertexConsumer` | 1182 | `setColor` (1078), `addVertex` (951), `setUv` (766), `setNormal` (723), `setLight` (568), `setOverlay` (460) |
| `com.mojang.logging.LogUtils` | 1158 | `getLogger` (1158), `FATAL_MARKER` (5), `configureRootLoggingLevel` (1) |
| `net.minecraft.world.entity.EntityType` | 1150 | `getDescription` (285), `getCategory` (179), `getKey` (160), `getDescriptionId` (134), `getDimensions` (86), `loadEntityRecursive` (85) |
| `net.minecraft.client.renderer.SubmitNodeCollector` | 1119 | `submitModel` (386), `order` (313), `submitText` (215), `submitModelPart` (114), `submitShapeOutline` (95), `submitNameTag` (68) |
| `net.minecraft.core.component.DataComponentType` | 1096 | `builder` (667), `codec` (42), `codecOrThrow` (37), `isTransient` (25), `equals` (24), `toString` (22) |
| `net.minecraft.world.Container` | 1056 | `getItem` (645), `getContainerSize` (506), `setItem` (435), `stillValid` (255), `setChanged` (216), `startOpen` (164) |
| `net.minecraft.client.renderer.GameRenderer` | 992 | `mainRenderTarget` (306), `gameRenderState` (175), `getMainCamera` (147), `lighting` (98), `getGameRenderState` (53), `lightmap` (47) |
| `com.mojang.blaze3d.vertex.PoseStack$Pose` | 959 | `normal` (172), `copy` (86), `set` (84), `transformNormal` (44), `translate` (28), `rotate` (26) |
| `net.minecraft.core.HolderSet` | 940 | `stream` (172), `contains` (158), `iterator` (124), `size` (78), `empty` (68), `unwrapKey` (60) |
| `net.minecraft.server.network.ServerGamePacketListenerImpl` | 934 | `getPlayer` (377), `teleport` (113), `<init>` (33), `latency` (26), `isAcceptingMessages` (21), `resetPosition` (16) |
| `net.minecraft.client.renderer.state.level.CameraRenderState` | 924 | `pos` (478), `orientation` (229), `<init>` (110), `projectionMatrix` (107), `viewRotationMatrix` (105), `initialized` (55) |
| `net.minecraft.world.inventory.MenuType` | 916 | `<init>` (335), `GENERIC_9x6` (92), `GENERIC_9x3` (88), `GENERIC_9x5` (59), `GENERIC_9x1` (57), `GENERIC_9x2` (53) |
| `net.minecraft.client.renderer.feature.ModelFeatureRenderer` | 870 | `renderSolid` (4), `renderTranslucent` (4), `<init>` (2), `TYPE` (1) |
| `net.minecraft.core.component.DataComponentType$Builder` | 854 | `persistent` (840), `build` (702), `networkSynchronized` (660), `cacheEncoding` (130), `<init>` (35), `ignoreSwapAnimation` (14) |
| `net.minecraft.client.renderer.feature.ModelFeatureRenderer$CrumblingOverlay` | 852 | `progress` (17), `cameraPose` (8), `<init>` (7) |
| `net.minecraft.client.renderer.entity.EntityRendererProvider$Context` | 841 | `getModelSet` (196), `getEquipmentRenderer` (134), `getItemModelResolver` (121), `getBlockModelResolver` (72), `getPlayerSkinRenderCache` (44), `getEquipmentAssets` (24) |
| `net.minecraft.world.level.levelgen.Heightmap` | 802 | `update` (27), `primeHeightmaps` (17), `getRawData` (16), `getFirstAvailable` (15), `setRawData` (2), `<init>` (1) |
| `net.minecraft.world.level.levelgen.Heightmap$Types` | 802 | `MOTION_BLOCKING_NO_LEAVES` (427), `MOTION_BLOCKING` (296), `WORLD_SURFACE` (245), `WORLD_SURFACE_WG` (163), `OCEAN_FLOOR_WG` (89), `OCEAN_FLOOR` (56) |
| `net.minecraft.world.entity.EntityTypes` | 801 | `PLAYER` (189), `ZOMBIE` (157), `LIGHTNING_BOLT` (141), `SKELETON` (114), `ENDERMAN` (113), `CREEPER` (106) |
| `net.minecraft.world.entity.item.ItemEntity` | 799 | `discard` (271), `setDeltaMovement` (263), `setItem` (210), `isAlive` (159), `level` (159), `getY` (150) |
| `net.minecraft.world.damagesource.DamageSources` | 782 | `mobAttack` (186), `playerAttack` (174), `generic` (160), `magic` (144), `thrown` (125), `fall` (102) |
| `net.minecraft.client.gui.components.AbstractSliderButton` | 773 | `<init>` (757), `onRelease` (55), `keyPressed` (45), `onDrag` (43), `onClick` (28), `extractWidgetRenderState` (24) |
| `net.minecraft.core.RegistryAccess` | 768 | `EMPTY` (96), `fromRegistryOfRegistries` (74), `getOrThrow` (72), `get` (50), `holderOrThrow` (19), `registries` (16) |
| `net.minecraft.client.gui.components.events.GuiEventListener` | 765 | `mouseClicked` (77), `setFocused` (67), `keyPressed` (66), `isMouseOver` (60), `mouseReleased` (52), `mouseDragged` (51) |
| `net.minecraft.client.renderer.item.ItemStackRenderState` | 757 | `submit` (521), `<init>` (490), `isEmpty` (244), `clear` (144), `appendModelIdentityElement` (90), `newLayer` (64) |
| `net.minecraft.core.HolderSet$Named` | 753 | `stream` (140), `key` (116), `iterator` (65), `size` (51), `forEach` (49), `contains` (18) |
| `net.minecraft.network.chat.MutableComponent` | 752 | `getVisualOrderText` (348), `create` (112), `toString` (25), `withoutShadow` (24), `visit` (14), `toFlatList` (10) |
| `net.minecraft.world.level.block.entity.BlockEntityType` | 747 | `create` (96), `isValid` (65), `addValidBlock` (54), `SIGN` (27), `HANGING_SIGN` (26), `builtInRegistryHolder` (13) |
| `net.minecraft.world.entity.Mob` | 743 | `level` (245), `getType` (182), `getNavigation` (173), `getX` (155), `getZ` (153), `getY` (150) |
| `net.minecraft.world.level.gamerules.GameRules` | 742 | `MOB_DROPS` (173), `set` (125), `MOB_GRIEFING` (124), `KEEP_INVENTORY` (111), `ENTITY_DROPS` (66), `ADVANCE_TIME` (52) |
| `net.minecraft.client.gui.screens.MenuScreens` | 736 | `register` (415), `getConstructor` (1), `create` (1) |
| `net.minecraft.client.gui.screens.MenuScreens$ScreenConstructor` | 729 | `create` (8) |
| `net.minecraft.world.SimpleContainer` | 725 | `<init>` (692), `setItem` (251), `getItem` (204), `setChanged` (204), `getContainerSize` (142), `getItems` (71) |
| `net.minecraft.client.renderer.RenderPipelines` | 723 | `GUI` (216), `register` (182), `DEBUG_FILLED_SNIPPET` (95), `LINES_SNIPPET` (78), `GUI_TEXTURED_SNIPPET` (60), `ENTITY_SNIPPET` (50) |
| `net.minecraft.util.StringRepresentable` | 719 | `getSerializedName` (69), `fromValues` (44), `keys` (9), `createNameLookup` (1), `fromEnumWithMapping` (1), `getClass` (1) |
| `net.minecraft.world.level.block.Rotation` | 702 | `rotate` (533), `CLOCKWISE_90` (212), `COUNTERCLOCKWISE_90` (198), `NONE` (178), `CLOCKWISE_180` (157), `values` (146) |
| `net.minecraft.world.effect.MobEffect` | 696 | `<init>` (382), `getCategory` (133), `getDisplayName` (131), `applyEffectTick` (92), `isBeneficial` (91), `getDescriptionId` (81) |
| `net.minecraft.nbt.Tag` | 687 | `asString` (138), `toString` (135), `copy` (92), `getId` (86), `asCompound` (46), `equals` (34) |
| `net.minecraft.client.renderer.rendertype.RenderType` | 676 | `create` (293), `format` (55), `prepare` (41), `pipeline` (39), `primitiveTopology` (37), `hasBlending` (30) |
| `net.minecraft.client.Camera` | 674 | `rotation` (185), `entity` (180), `yRot` (160), `xRot` (144), `forwardVector` (103), `blockPosition` (74) |
| `net.minecraft.world.inventory.ContainerInput` | 659 | `PICKUP` (402), `SWAP` (300), `QUICK_MOVE` (280), `THROW` (147), `CLONE` (84), `QUICK_CRAFT` (79) |
| `net.minecraft.core.HolderLookup$RegistryLookup` | 641 | `listElements` (166), `listElementIds` (45), `key` (16), `listTags` (9), `filterElements` (7), `listTagIds` (5) |
| `net.minecraft.world.level.LevelAccessor` | 623 | `isClientSide` (191), `getBlockEntity` (160), `getRandom` (111), `registryAccess` (95), `getFluidState` (80), `playSound` (72) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 273 |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 154 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#extractSlot` | 149 |
| `net.minecraft.client.Minecraft` | 138 |
| `net.minecraft.client.renderer.entity.layers.EquipmentLayerRenderer#renderLayers` | 109 |
| `net.minecraft.client.renderer.GameRenderer` | 103 |
| `net.minecraft.world.item.crafting.RepairItemRecipe#assemble` | 96 |
| `net.minecraft.client.renderer.LightmapRenderStateExtractor#extract` | 91 |
| `net.minecraft.client.Minecraft#continueAttack` | 87 |
| `net.minecraft.world.level.chunk.LevelChunk#setBlockState` | 86 |
| `net.minecraft.world.entity.Mob` | 82 |
| `net.minecraft.client.gui.components.ChatComponent` | 77 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen#slotClicked` | 75 |
| `net.minecraft.client.renderer.LevelRenderer` | 75 |
| `net.minecraft.client.renderer.entity.state.AvatarRenderState` | 75 |
| `net.minecraft.client.renderer.entity.EntityRenderDispatcher#shouldRender` | 74 |
| `net.minecraft.client.gui.components.PlayerTabOverlay#getNameForDisplay` | 73 |
| `net.minecraft.client.renderer.rendertype.RenderType` | 73 |
| `net.minecraft.client.gui.Hud#extractSelectedItemName` | 71 |
| `net.minecraft.client.gui.components.PlayerTabOverlay#extractRenderState` | 71 |
| `net.minecraft.client.renderer.entity.layers.ItemInHandLayer#submitArmWithItem` | 71 |
| `net.minecraft.client.multiplayer.ClientPacketListener#handleContainerSetSlot` | 69 |
| `net.minecraft.server.MinecraftServer` | 69 |
| `net.minecraft.client.model.player.PlayerModel#setupAnim` | 68 |
| `net.minecraft.client.MouseHandler#grabMouse` | 61 |
| `net.minecraft.world.inventory.AbstractContainerMenu#clicked` | 61 |
| `net.minecraft.client.renderer.item.ItemModelResolver#appendItemLayers` | 59 |
| `net.minecraft.world.inventory.Slot` | 59 |
| `net.minecraft.client.Camera` | 58 |
| `net.minecraft.world.food.FoodData#tick` | 58 |

## Library mods the ports would depend on

Classes from other mods (config libraries, APIs), by how many mods use them.

| Class | Mods |
| --- | --- |
| `dev.isxander.yacl3.config.v2.api.ConfigClassHandler` | 258 |
| `dev.isxander.yacl3.config.v2.api.ConfigClassHandler$Builder` | 254 |
| `dev.isxander.yacl3.config.v2.api.serializer.GsonConfigSerializerBuilder` | 249 |
| `dev.isxander.yacl3.api.OptionGroup` | 248 |
| `dev.isxander.yacl3.api.OptionGroup$Builder` | 240 |
| `me.shedaniel.clothconfig2.impl.builders.IntSliderBuilder` | 231 |
| `dev.isxander.yacl3.api.controller.IntegerSliderControllerBuilder` | 193 |
| `dev.isxander.yacl3.api.controller.EnumControllerBuilder` | 176 |
| `dev.isxander.yacl3.api.controller.BooleanControllerBuilder` | 148 |
| `dev.isxander.yacl3.api.controller.StringControllerBuilder` | 136 |
| `me.shedaniel.clothconfig2.impl.builders.TextDescriptionBuilder` | 127 |
| `me.shedaniel.clothconfig2.impl.builders.DoubleFieldBuilder` | 116 |
| `dev.isxander.yacl3.api.controller.FloatSliderControllerBuilder` | 108 |
| `me.shedaniel.clothconfig2.impl.builders.FloatFieldBuilder` | 104 |
| `dev.isxander.yacl3.api.controller.ColorControllerBuilder` | 103 |
| `me.shedaniel.autoconfig.serializer.JanksonConfigSerializer` | 103 |
| `dev.isxander.yacl3.api.ButtonOption` | 100 |
| `me.shedaniel.clothconfig2.impl.builders.ColorFieldBuilder` | 100 |
| `dev.isxander.yacl3.api.ButtonOption$Builder` | 99 |
| `dev.isxander.yacl3.api.controller.IntegerFieldControllerBuilder` | 95 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `draw/gui-toast-manager` | 337 |
| `draw/player-advancements-award` | 250 |
| `missing/packet-listener-connection` | 199 |
| `mixins/humanoid-model-setup-anim` | 153 |
| `missing/own-arm-with-item` | 138 |
| `mixins/particle-engine-create-particle` | 124 |
| `missing/system-toast-add` | 123 |
| `events/neoforge-render-state-modifiers` | 94 |
| `missing/chat-history-limit` | 91 |
| `mixins/block-animate-tick` | 60 |
| `missing/camera-is-detached` | 59 |
| `missing/packet-listener-server-brand` | 31 |
| `events/neoforge-chunk-data-events` | 3 |
| `events/neoforge-block-extension-map-color` | 1 |
| `events/neoforge-item-extension-gaze-disguise` | 1 |

## Mods

The 500 most downloaded; all 15,921 are in `survey.json`.

| Mod | Downloads | Loader | Verdict | Unknown classes |
| --- | --- | --- | --- | --- |
| [Fabric API](https://modrinth.com/mod/fabric-api) | 294,958,954 | fabric | needs a person | 0 |
| [Sodium](https://modrinth.com/mod/sodium) | 259,438,694 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 199,342,227 | fabric | needs a person | 280 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 195,133,575 |  | can't port (license) | 0 |
| [Cloth Config API](https://modrinth.com/mod/cloth-config) | 190,946,862 | fabric | needs a person | 331 |
| [FerriteCore](https://modrinth.com/mod/ferrite-core) | 172,127,008 | fabric | needs a person | 8 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 165,654,416 | fabric | needs a person | 131 |
| [Lithium](https://modrinth.com/mod/lithium) | 148,179,869 | fabric | needs a person | 227 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 141,800,248 | fabric | needs a person | 67 |
| [YetAnotherConfigLib (YACL)](https://modrinth.com/mod/yacl) | 138,674,719 | fabric | needs a person | 403 |
| [Fabric Language Kotlin](https://modrinth.com/mod/fabric-language-kotlin) | 134,132,946 | fabric | needs a person | 0 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 123,095,196 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 114,319,689 | fabric | needs a person | 136 |
| [Architectury API](https://modrinth.com/mod/architectury-api) | 111,287,140 | fabric | needs a person | 223 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 110,086,630 | fabric | needs a person | 86 |
| [VeinMiner](https://modrinth.com/mod/veinminer) | 109,738,634 | fabric | partial | 17 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 108,393,842 | fabric | needs a person | 103 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 108,153,876 |  | can't port (license) | 0 |
| [AppleSkin](https://modrinth.com/mod/appleskin) | 101,597,790 | fabric | partial | 30 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 96,691,798 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 90,811,114 | fabric | partial | 28 |
| [Just Enough Items (JEI)](https://modrinth.com/mod/jei) | 87,829,300 | fabric | needs a person | 278 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 86,657,010 |  | can't port (license) | 0 |
| [ModernFix](https://modrinth.com/mod/modernfix) | 86,118,514 | neoforge | needs a person | 193 |
| [Continuity](https://modrinth.com/mod/continuity) | 81,871,539 | fabric | needs a person | 82 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 81,170,240 | fabric | easy | 2 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 79,859,845 | fabric | needs a person | 140 |
| [Simple Voice Chat](https://modrinth.com/mod/simple-voice-chat) | 78,816,518 |  | can't port (license) | 0 |
| [Text Placeholder API](https://modrinth.com/mod/placeholder-api) | 78,082,199 | fabric | needs a person | 77 |
| [More Culling](https://modrinth.com/mod/moreculling) | 77,478,009 | fabric | needs a person | 89 |
| [Jade 🔍](https://modrinth.com/mod/jade) | 75,763,241 |  | can't port (license) | 0 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 74,449,239 | fabric | needs a person | 35 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 74,049,782 | fabric | easy | 0 |
| [Forge Config API Port](https://modrinth.com/mod/forge-config-api-port) | 73,299,573 | fabric | needs a person | 81 |
| [Collective](https://modrinth.com/mod/collective) | 72,776,785 |  | can't port (license) | 0 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 71,614,387 |  | can't port (license) | 0 |
| [Puzzles Lib](https://modrinth.com/mod/puzzles-lib) | 68,197,870 | fabric | needs a person | 668 |
| [Konkrete](https://modrinth.com/mod/konkrete) | 67,286,421 | fabric | partial | 6 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 66,396,303 | fabric | partial | 14 |
| [Balm](https://modrinth.com/mod/balm) | 66,008,143 |  | can't port (license) | 0 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 65,501,234 |  | can't port (license) | 0 |
| [No Chat Reports](https://modrinth.com/mod/no-chat-reports) | 63,426,170 | fabric | needs a person | 71 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 58,290,371 | fabric | partial | 31 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 57,082,637 | fabric | needs a person | 176 |
| [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) | 55,911,114 |  | error: no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods | 0 |
| [Melody](https://modrinth.com/mod/melody) | 54,455,598 | fabric | partial | 1 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 54,308,452 | fabric | needs a person | 41 |
| [oωo (owo-lib)](https://modrinth.com/mod/owo-lib) | 52,246,136 | fabric | needs a person | 311 |
| [Bookshelf](https://modrinth.com/mod/bookshelf-lib) | 50,120,993 | fabric | needs a person | 113 |
| [Essential Mod](https://modrinth.com/mod/essential) | 49,859,394 |  | can't port (license) | 0 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 49,714,424 | fabric | needs a person | 30 |
| [Krypton](https://modrinth.com/mod/krypton) | 46,413,049 | fabric | needs a person | 4 |
| [Fzzy Config](https://modrinth.com/mod/fzzy-config) | 45,904,708 |  | can't port (license) | 0 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 45,282,540 | fabric | needs a person | 46 |
| [Moonlight Lib](https://modrinth.com/mod/moonlight) | 44,490,699 |  | can't port (license) | 0 |
| [TerraBlender](https://modrinth.com/mod/terrablender) | 44,418,350 | fabric | needs a person | 52 |
| [Clumps](https://modrinth.com/mod/clumps) | 44,168,811 | fabric | needs a person | 5 |
| [Searchables](https://modrinth.com/mod/searchables) | 43,915,409 | fabric | easy | 2 |
| [Controlling](https://modrinth.com/mod/controlling) | 43,736,916 | fabric | partial | 17 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 43,096,157 | fabric | needs a person | 107 |
| [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/mod/c2me-fabric) | 43,054,631 | fabric | needs a person | 3 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 42,547,899 | fabric | needs a person | 91 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 42,188,229 |  | can't port (license) | 0 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 42,158,291 | fabric | partial | 34 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 40,914,856 | fabric | partial | 3 |
| [Debugify](https://modrinth.com/mod/debugify) | 40,337,687 | fabric | needs a person | 80 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 40,116,580 | fabric | needs a person | 364 |
| [Biomes O' Plenty](https://modrinth.com/mod/biomes-o-plenty) | 39,417,716 |  | can't port (license) | 0 |
| [Iceberg](https://modrinth.com/mod/iceberg) | 38,894,855 |  | can't port (license) | 0 |
| [Distant Horizons](https://modrinth.com/mod/distanthorizons) | 38,726,651 | fabric | needs a person | 203 |
| [Resourceful Lib](https://modrinth.com/mod/resourceful-lib) | 38,339,753 | fabric | needs a person | 125 |
| [Patchouli](https://modrinth.com/mod/patchouli) | 37,852,613 |  | can't port (license) | 0 |
| [YUNG's API](https://modrinth.com/mod/yungs-api) | 37,558,177 | fabric | needs a person | 172 |
| [libIPN](https://modrinth.com/mod/libipn) | 37,490,503 | fabric | needs a person | 92 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 37,159,221 | fabric | needs a person | 63 |
| [SuperMartijn642's Config Lib](https://modrinth.com/mod/supermartijn642s-config-lib) | 34,878,099 |  | can't port (license) | 0 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 34,769,927 | fabric | needs a person | 39 |
| [Curios API](https://modrinth.com/mod/curios) | 34,555,334 | neoforge | needs a person | 189 |
| [CoroUtil](https://modrinth.com/mod/coroutil) | 33,027,279 |  | can't port (license) | 0 |
| [Packet Fixer](https://modrinth.com/mod/packet-fixer) | 32,218,416 | fabric | needs a person | 1 |
| [MidnightLib](https://modrinth.com/mod/midnightlib) | 31,955,634 | fabric | partial | 27 |
| [Visuality](https://modrinth.com/mod/visuality) | 31,572,620 | fabric | needs a person | 30 |
| [Forgified Fabric API](https://modrinth.com/mod/forgified-fabric-api) | 31,540,430 | neoforge | needs a person | 0 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 30,907,785 | fabric | needs a person | 0 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 30,788,257 | fabric | partial | 12 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 30,601,061 | fabric | needs a person | 26 |
| [Supplementaries](https://modrinth.com/mod/supplementaries) | 29,857,726 |  | can't port (license) | 0 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 29,359,979 | fabric | needs a person | 77 |
| [Litematica](https://modrinth.com/mod/litematica) | 28,794,383 | fabric | needs a person | 335 |
| [Waystones](https://modrinth.com/mod/waystones) | 28,683,122 |  | can't port (license) | 0 |
| [Carry On](https://modrinth.com/mod/carry-on) | 28,666,538 | fabric | needs a person | 83 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 28,649,262 | fabric | needs a person | 45 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 28,515,892 | fabric | needs a person | 49 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 28,321,343 |  | can't port (license) | 0 |
| [Nature's Compass](https://modrinth.com/mod/natures-compass) | 28,190,171 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,091,207 | fabric | needs a person | 21 |
| [Sinytra Connector](https://modrinth.com/mod/connector) | 27,817,492 | neoforge | needs a person | 26 |
| [Roughly Enough Items (REI)](https://modrinth.com/mod/rei) | 27,797,582 | fabric | needs a person | 247 |
| [Visual Workbench](https://modrinth.com/mod/visual-workbench) | 27,716,131 | fabric | needs a person | 41 |
| [Resourceful Config](https://modrinth.com/mod/resourceful-config) | 27,704,059 | fabric | needs a person | 55 |
| [e4mc](https://modrinth.com/mod/e4mc) | 27,478,804 | fabric | needs a person | 33 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 26,681,918 | fabric | needs a person | 1 |
| [Lithostitched](https://modrinth.com/mod/lithostitched) | 26,528,529 | fabric | needs a person | 271 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 26,139,242 | fabric | needs a person | 8 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,064,311 | fabric | easy | 1 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 26,035,019 | fabric | needs a person | 290 |
| [GlitchCore](https://modrinth.com/mod/glitchcore) | 25,837,980 |  | can't port (license) | 0 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 25,733,808 | fabric | needs a person | 21 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 25,567,330 | fabric | needs a person | 6 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 25,378,319 | fabric | needs a person | 67 |
| [Capes](https://modrinth.com/mod/capes) | 25,341,938 | fabric | needs a person | 40 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,139,902 | fabric | needs a person | 0 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,128,140 | fabric | needs a person | 5 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 24,957,924 |  | can't port (license) | 0 |
| [spark](https://modrinth.com/mod/spark) | 24,940,379 | fabric | partial | 32 |
| [Comforts](https://modrinth.com/mod/comforts) | 24,852,539 | fabric | partial | 94 |
| [Lootr](https://modrinth.com/mod/lootr) | 24,787,468 |  | can't port (license) | 0 |
| [Open Parties and Claims](https://modrinth.com/mod/open-parties-and-claims) | 24,428,834 | fabric | needs a person | 169 |
| [Rhino](https://modrinth.com/mod/rhino) | 24,189,804 | fabric | needs a person | 0 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,026,966 |  | can't port (license) | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 23,814,851 | fabric | needs a person | 32 |
| [AttributeFix](https://modrinth.com/mod/attributefix) | 23,776,598 | fabric | partial | 4 |
| [Kiwi 🥝](https://modrinth.com/mod/kiwi) | 23,637,126 | fabric | needs a person | 341 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 23,589,900 | fabric | needs a person | 75 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,476,584 | fabric | needs a person | 164 |
| [KubeJS](https://modrinth.com/mod/kubejs) | 23,375,178 | neoforge | needs a person | 619 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 22,612,171 | fabric | needs a person | 90 |
| [Dungeons and Taverns](https://modrinth.com/mod/dungeons-and-taverns) | 22,550,245 |  | can't port (license) | 0 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 22,406,327 |  | can't port (license) | 0 |
| [MRU](https://modrinth.com/mod/mru) | 22,399,802 |  | can't port (license) | 0 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,337,239 | fabric | needs a person | 54 |
| [Traveler's Backpack](https://modrinth.com/mod/travelersbackpack) | 22,322,564 | fabric | needs a person | 372 |
| [Tom's Simple Storage Mod](https://modrinth.com/mod/toms-storage) | 21,668,022 | fabric | needs a person | 197 |
| [Sophisticated Backpacks](https://modrinth.com/mod/sophisticated-backpacks) | 21,591,853 |  | can't port (license) | 0 |
| [Sophisticated Core](https://modrinth.com/mod/sophisticated-core) | 21,148,497 |  | can't port (license) | 0 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 21,014,671 |  | can't port (license) | 0 |
| [Chunky](https://modrinth.com/mod/chunky) | 20,923,020 | fabric | needs a person | 41 |
| [Amendments](https://modrinth.com/mod/amendments) | 20,773,857 |  | can't port (license) | 0 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 20,637,860 |  | can't port (license) | 0 |
| [EnhancedVisuals](https://modrinth.com/mod/enhancedvisuals) | 20,589,060 | fabric | needs a person | 47 |
| [Sounds](https://modrinth.com/mod/sound) | 20,392,209 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 20,253,643 | fabric | needs a person | 370 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,204,342 | fabric | partial | 11 |
| [SuperMartijn642's Core Lib](https://modrinth.com/mod/supermartijn642s-core-lib) | 19,814,135 |  | can't port (license) | 0 |
| [Cristel Lib](https://modrinth.com/mod/cristel-lib) | 19,803,287 |  | can't port (license) | 0 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 19,742,703 |  | can't port (license) | 0 |
| [Default Options](https://modrinth.com/mod/default-options) | 19,731,897 |  | can't port (license) | 0 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 19,726,218 | fabric | needs a person | 198 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 19,555,157 |  | can't port (license) | 0 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 19,546,685 | fabric | needs a person | 23 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 19,499,720 | fabric | easy | 0 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,314,079 | fabric | partial | 34 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,219,572 |  | can't port (license) | 0 |
| [Towns and Towers](https://modrinth.com/mod/towns-and-towers) | 19,189,479 |  | can't port (license) | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 19,164,815 | fabric | needs a person | 51 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 18,793,358 |  | can't port (license) | 0 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 18,718,642 | fabric | partial | 1 |
| [Very Many Players (Fabric)](https://modrinth.com/mod/vmp-fabric) | 18,593,656 | fabric | needs a person | 56 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,427,912 | fabric | needs a person | 1 |
| [TCDCommons API](https://modrinth.com/mod/tcdcommons) | 18,228,327 |  | can't port (license) | 0 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,181,416 |  | can't port (license) | 0 |
| [Tectonic](https://modrinth.com/mod/tectonic) | 18,117,029 | fabric | needs a person | 70 |
| [Easy Anvils](https://modrinth.com/mod/easy-anvils) | 18,030,094 | fabric | needs a person | 59 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,029,477 | fabric | needs a person | 47 |
| [ShatterLib | OctoLib](https://modrinth.com/mod/shatterbyte-lib) | 18,020,746 |  | can't port (license) | 0 |
| [Better Combat](https://modrinth.com/mod/better-combat) | 17,834,545 |  | can't port (license) | 0 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 17,664,426 | fabric | needs a person | 12 |
| [LibJF](https://modrinth.com/mod/libjf) | 17,638,691 | fabric | needs a person | 0 |
| [Farmer's Delight Refabricated](https://modrinth.com/mod/farmers-delight-refabricated) | 17,356,188 | fabric | needs a person | 481 |
| [ScalableLux](https://modrinth.com/mod/scalablelux) | 17,170,878 | fabric | needs a person | 44 |
| [Yes Steve Model](https://modrinth.com/mod/yes-steve-model) | 17,001,370 |  | can't port (license) | 0 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 16,994,138 | fabric | partial | 12 |
| [CICADA](https://modrinth.com/mod/cicada) | 16,917,870 | fabric | easy | 1 |
| [Not Enough Crashes](https://modrinth.com/mod/notenoughcrashes) | 16,894,447 | fabric | needs a person | 62 |
| [Global Packs](https://modrinth.com/mod/globalpacks) | 16,735,727 |  | can't port (license) | 0 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 16,719,116 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 16,488,121 | fabric | easy | 1 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 16,344,563 | fabric | needs a person | 57 |
| [What Are They Up To (Watut)](https://modrinth.com/mod/what-are-they-up-to) | 16,312,410 |  | can't port (license) | 0 |
| [Cardinal Components API](https://modrinth.com/mod/cardinal-components-api) | 16,246,991 | fabric | needs a person | 0 |
| [BetterEnd](https://modrinth.com/mod/betterend) | 16,207,381 | fabric | needs a person | 465 |
| [JamLib](https://modrinth.com/mod/jamlib) | 16,075,014 | fabric | partial | 21 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,024,053 |  | can't port (license) | 0 |
| [Immersive Aircraft](https://modrinth.com/mod/immersive-aircraft) | 15,818,955 | fabric | needs a person | 118 |
| [JourneyMap](https://modrinth.com/mod/journeymap) | 15,800,729 |  | can't port (license) | 0 |
| [ukulib](https://modrinth.com/mod/ukulib) | 15,573,462 | fabric | needs a person | 41 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 15,527,340 |  | can't port (license) | 0 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,228,441 | fabric | needs a person | 16 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,111,701 | fabric | needs a person | 21 |
| [Ping Wheel](https://modrinth.com/mod/ping-wheel) | 15,016,534 | fabric | partial | 33 |
| [Nuit](https://modrinth.com/mod/nuit) | 14,988,774 | fabric | needs a person | 70 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 14,970,888 | fabric | partial | 17 |
| [Easy Magic](https://modrinth.com/mod/easy-magic) | 14,797,141 | fabric | partial | 68 |
| [Prickle](https://modrinth.com/mod/prickle) | 14,742,757 | fabric | partial | 8 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 14,679,867 | fabric | easy | 1 |
| [Artifacts](https://modrinth.com/mod/artifacts) | 14,663,965 | fabric | needs a person | 212 |
| [Axiom](https://modrinth.com/mod/axiom) | 14,625,524 |  | can't port (license) | 0 |
| [Bad Wither No Cookie - Reloaded](https://modrinth.com/mod/bad-wither-no-cookie) | 14,468,851 | neoforge | partial | 16 |
| [Resourcify](https://modrinth.com/mod/resourcify) | 14,254,881 | fabric | needs a person | 117 |
| [CraftPresence](https://modrinth.com/mod/craftpresence) | 14,175,016 |  | error: response too big for into_string | 0 |
| [Make Bubbles Pop](https://modrinth.com/mod/make_bubbles_pop) | 14,134,754 |  | can't port (license) | 0 |
| [Dynamic Trees](https://modrinth.com/mod/dynamictrees) | 14,099,145 | neoforge | needs a person | 368 |
| [Guard Villagers](https://modrinth.com/mod/guard-villagers) | 14,093,585 |  | can't port (license) | 0 |
| [BetterNether](https://modrinth.com/mod/betternether) | 13,906,615 | fabric | needs a person | 378 |
| [Leaves Be Gone](https://modrinth.com/mod/leaves-be-gone) | 13,797,384 | fabric | needs a person | 13 |
| [MmmMmmMmmMmm](https://modrinth.com/mod/mmmmmmmmmmmm) | 13,791,866 | fabric | needs a person | 83 |
| [Smooth Scrolling](https://modrinth.com/mod/smooth-scroll) | 13,745,614 | fabric | needs a person | 29 |
| [RightClickHarvest](https://modrinth.com/mod/rightclickharvest) | 13,628,349 | fabric | partial | 16 |
| [FallingTree](https://modrinth.com/mod/fallingtree) | 13,428,501 | fabric | partial | 27 |
| [Subtle Effects](https://modrinth.com/mod/subtle-effects) | 13,398,971 |  | can't port (license) | 0 |
| [Flashback](https://modrinth.com/mod/flashback) | 13,393,270 |  | can't port (license) | 0 |
| [BCLib](https://modrinth.com/mod/bclib) | 13,215,415 | fabric | needs a person | 258 |
| [Shoulder Surfing Reloaded](https://modrinth.com/mod/shoulder-surfing-reloaded) | 13,211,284 | fabric | needs a person | 70 |
| [Connector Extras](https://modrinth.com/mod/connector-extras) | 13,046,316 | neoforge | partial | 1 |
| [Resource Pack Overrides](https://modrinth.com/mod/resource-pack-overrides) | 12,998,819 | fabric | needs a person | 28 |
| [ModernFix-mVUS](https://modrinth.com/mod/modernfix-mvus) | 12,969,318 | fabric | needs a person | 142 |
| [Villager Names](https://modrinth.com/mod/villager-names-serilum) | 12,933,440 |  | can't port (license) | 0 |
| [GraveStone Mod](https://modrinth.com/mod/gravestone-mod) | 12,914,379 |  | can't port (license) | 0 |
| [Explorer's Compass](https://modrinth.com/mod/explorers-compass) | 12,902,373 |  | can't port (license) | 0 |
| [XaeroPlus](https://modrinth.com/mod/xaeroplus) | 12,534,732 | fabric | needs a person | 114 |
| [Rebind Narrator](https://modrinth.com/mod/rebind-narrator) | 12,515,204 | fabric | easy | 1 |
| [Friends&Foes (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes) | 12,475,108 |  | can't port (license) | 0 |
| [AzureLib](https://modrinth.com/mod/azurelib) | 12,445,293 | fabric | needs a person | 134 |
| [Better Block Entities](https://modrinth.com/mod/better-block-entities) | 12,436,930 | fabric | needs a person | 132 |
| [LootJS: KubeJS Addon](https://modrinth.com/mod/lootjs) | 12,355,926 | neoforge | needs a person | 137 |
| [Respackopts](https://modrinth.com/mod/respackopts) | 12,255,051 | fabric | needs a person | 30 |
| [Carpet](https://modrinth.com/mod/carpet) | 12,047,037 | fabric | needs a person | 571 |
| [Diagonal Fences](https://modrinth.com/mod/diagonal-fences) | 12,003,641 | fabric | easy | 0 |
| [Macaw's Windows](https://modrinth.com/mod/macaws-windows) | 11,972,263 |  | can't port (license) | 0 |
| [Naturalist](https://modrinth.com/mod/naturalist) | 11,939,294 |  | can't port (license) | 0 |
| [Do a Barrel Roll](https://modrinth.com/mod/do-a-barrel-roll) | 11,925,534 | fabric | needs a person | 39 |
| [Advanced Netherite](https://modrinth.com/mod/advanced-netherite) | 11,921,437 |  | can't port (license) | 0 |
| [Blur+](https://modrinth.com/mod/blur-plus) | 11,775,875 | fabric | needs a person | 8 |
| [Macaw's Fences and Walls](https://modrinth.com/mod/macaws-fences-and-walls) | 11,757,973 | fabric | partial | 12 |
| [Paxi](https://modrinth.com/mod/paxi) | 11,677,605 | fabric | needs a person | 15 |
| [InventoryHUD+](https://modrinth.com/mod/inventoryhudplus) | 11,604,080 |  | can't port (license) | 0 |
| [Highlight](https://modrinth.com/mod/highlight) | 11,423,591 | fabric | needs a person | 0 |
| [UniLib](https://modrinth.com/mod/unilib) | 11,260,750 | fabric | needs a person | 54 |
| [Cull Leaves](https://modrinth.com/mod/cull-leaves) | 11,253,104 | fabric | needs a person | 9 |
| [Legendary Tooltips](https://modrinth.com/mod/legendary-tooltips) | 11,206,532 |  | can't port (license) | 0 |
| [Beautify: Refabricated](https://modrinth.com/mod/beautify-refabricated) | 11,028,727 | fabric | partial | 58 |
| [Nature's Spirit](https://modrinth.com/mod/natures-spirit) | 10,994,798 |  | can't port (license) | 0 |
| [Neruina - Ticking Entity Fixer](https://modrinth.com/mod/neruina) | 10,984,308 | fabric | needs a person | 44 |
| [Neat](https://modrinth.com/mod/neat) | 10,956,040 |  | can't port (license) | 0 |
| [Starter Kit](https://modrinth.com/mod/starter-kit) | 10,938,576 |  | can't port (license) | 0 |
| [Client Tweaks](https://modrinth.com/mod/client-tweaks) | 10,864,558 |  | can't port (license) | 0 |
| [Crafting Tweaks](https://modrinth.com/mod/crafting-tweaks) | 10,860,352 |  | can't port (license) | 0 |
| [Just Zoom](https://modrinth.com/mod/just-zoom) | 10,853,892 |  | can't port (license) | 0 |
| [Overflowing Bars](https://modrinth.com/mod/overflowing-bars) | 10,819,075 | fabric | partial | 7 |
| [uku's Armor HUD](https://modrinth.com/mod/ukus-armor-hud) | 10,697,471 | fabric | partial | 5 |
| [Better Mods Button](https://modrinth.com/mod/better-mods-button) | 10,694,263 | neoforge | needs a person | 36 |
| [Nuit Interop](https://modrinth.com/mod/nuit-interop) | 10,639,593 | fabric | needs a person | 42 |
| [Stoneworks](https://modrinth.com/mod/stoneworks) | 10,635,853 | fabric | partial | 12 |
| [Fast Paintings](https://modrinth.com/mod/fast-paintings) | 10,569,249 |  | can't port (license) | 0 |
| [Iron Furnaces](https://modrinth.com/mod/iron-furnaces) | 10,414,435 | neoforge | partial | 64 |
| [Fast Noise](https://modrinth.com/mod/zfastnoise) | 10,317,214 | fabric | needs a person | 34 |
| [Regions Unexplored](https://modrinth.com/mod/regions-unexplored) | 10,286,353 | fabric | needs a person | 255 |
| [Hardcore Revival](https://modrinth.com/mod/hardcore-revival) | 10,278,346 |  | can't port (license) | 0 |
| [Ambient Environment](https://modrinth.com/mod/ambient-environment) | 10,104,197 | fabric | needs a person | 8 |
| [Macaw's Bridges](https://modrinth.com/mod/macaws-bridges) | 10,003,471 |  | can't port (license) | 0 |
| [The Bumblezone - Fabric](https://modrinth.com/mod/the-bumblezone-fabric) | 9,970,923 |  | can't port (license) | 0 |
| [No Resource Pack Warnings](https://modrinth.com/mod/no-resource-pack-warnings) | 9,934,385 | fabric | needs a person | 2 |
| [AsyncParticles](https://modrinth.com/mod/asyncparticles) | 9,836,031 | fabric | needs a person | 105 |
| [Trading Post](https://modrinth.com/mod/trading-post) | 9,785,951 | fabric | partial | 46 |
| [Just Enough Effect Descriptions (JEED)](https://modrinth.com/mod/just-enough-effect-descriptions-jeed) | 9,764,341 |  | can't port (license) | 0 |
| [bad packets](https://modrinth.com/mod/badpackets) | 9,752,594 | fabric | needs a person | 17 |
| [Traveler's Titles](https://modrinth.com/mod/travelers-titles) | 9,661,148 | fabric | partial | 16 |
| [Chef's Delight - Farmer's Delight Villagers](https://modrinth.com/mod/chefs-delight) | 9,652,071 | fabric | partial | 24 |
| [Immersive Melodies](https://modrinth.com/mod/immersive-melodies) | 9,544,312 | fabric | needs a person | 44 |
| [Xaero Zoomout](https://modrinth.com/mod/xaero-zoomout) | 9,521,705 | fabric | needs a person | 0 |
| [Stendhal](https://modrinth.com/mod/stendhal) | 9,436,847 |  | can't port (license) | 0 |
| [Villages&Pillages](https://modrinth.com/mod/villages-and-pillages) | 9,369,147 |  | can't port (license) | 0 |
| [Rechiseled](https://modrinth.com/mod/rechiseled) | 9,358,532 |  | can't port (license) | 0 |
| [VillagersPlus](https://modrinth.com/mod/villagersplus) | 9,353,988 | fabric | needs a person | 103 |
| [Item Borders](https://modrinth.com/mod/item-borders) | 9,254,869 |  | can't port (license) | 0 |
| [Smooth Swapping](https://modrinth.com/mod/smooth-swapping) | 9,050,125 | fabric | needs a person | 28 |
| [Not Enough Recipe Book [NERB]](https://modrinth.com/mod/notenoughrecipebook) | 8,939,134 |  | can't port (license) | 0 |
| [Noxesium](https://modrinth.com/mod/noxesium) | 8,927,642 | fabric | needs a person | 155 |
| [Animal Feeding Trough](https://modrinth.com/mod/animal_feeding_trough) | 8,809,578 | fabric | needs a person | 45 |
| [Magnum Torch](https://modrinth.com/mod/magnum-torch) | 8,772,219 | fabric | partial | 18 |
| [Enchanting Infuser](https://modrinth.com/mod/enchanting-infuser) | 8,655,717 | fabric | partial | 70 |
| [Just Enough Breeding (JEBr)](https://modrinth.com/mod/justenoughbreeding) | 8,637,793 | fabric | partial | 26 |
| [Particle Effects](https://modrinth.com/mod/particle-effects) | 8,608,563 |  | can't port (license) | 0 |
| [AdoraBuild: Structures](https://modrinth.com/mod/adorabuild-structures) | 8,599,380 |  | can't port (license) | 0 |
| [Macaw's Doors](https://modrinth.com/mod/macaws-doors) | 8,598,024 | fabric | easy | 5 |
| [ViaFabricPlus](https://modrinth.com/mod/viafabricplus) | 8,564,842 | fabric | needs a person | 397 |
| [Ageing Spawners](https://modrinth.com/mod/ageing-spawners) | 8,541,478 | neoforge | partial | 20 |
| [Cool Rain](https://modrinth.com/mod/coolrain) | 8,516,791 |  | can't port (license) | 0 |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | 8,486,889 | fabric | needs a person | 247 |
| [Macaw's Roofs](https://modrinth.com/mod/macaws-roofs) | 8,461,118 |  | can't port (license) | 0 |
| [TslatEntityStatus](https://modrinth.com/mod/tslatentitystatus) | 8,443,259 | fabric | needs a person | 106 |
| [kennytvs-epic-force-close-loading-screen-mod-for-fabric](https://modrinth.com/mod/forcecloseworldloadingscreen) | 8,427,567 | fabric | needs a person | 26 |
| [Custom Villager Trades](https://modrinth.com/mod/custom-villager-trades) | 8,379,226 |  | can't port (license) | 0 |
| [Snow! Real Magic! ⛄](https://modrinth.com/mod/snow-real-magic) | 8,353,446 | fabric | needs a person | 160 |
| [CobbleFurnies](https://modrinth.com/mod/cobblefurnies) | 8,352,547 | fabric | partial | 78 |
| [Advanced Loot Info (ALI)](https://modrinth.com/mod/advanced-loot-info) | 8,344,432 | fabric | needs a person | 496 |
| [Config Manager](https://modrinth.com/mod/configmanager) | 8,262,034 | fabric | easy | 1 |
| [Status Effect Bars](https://modrinth.com/mod/status-effect-bars) | 8,261,475 | fabric | partial | 7 |
| [GPUBooster](https://modrinth.com/mod/gputape) | 8,236,129 | fabric | needs a person | 11 |
| [Tweakeroo](https://modrinth.com/mod/tweakeroo) | 8,195,563 | fabric | needs a person | 177 |
| [Emotecraft](https://modrinth.com/mod/emotecraft) | 8,189,400 | fabric | needs a person | 157 |
| [FPS Reducer](https://modrinth.com/mod/fps-reducer) | 8,146,703 |  | can't port (license) | 0 |
| [voxy](https://modrinth.com/mod/voxy) | 8,128,736 |  | can't port (license) | 0 |
| [Crawl](https://modrinth.com/mod/crawl) | 8,064,131 | fabric | needs a person | 19 |
| [Kambrik](https://modrinth.com/mod/kambrik) | 8,043,877 | fabric | needs a person | 140 |
| [Serene Seasons](https://modrinth.com/mod/serene-seasons) | 7,947,689 |  | can't port (license) | 0 |
| [Nyf's Spiders](https://modrinth.com/mod/nyfs-spiders) | 7,943,559 | fabric | needs a person | 39 |
| [Drip Sounds](https://modrinth.com/mod/dripsounds) | 7,894,153 | fabric | partial | 2 |
| [Macaw's Stairs](https://modrinth.com/mod/macaws-stairs) | 7,824,762 |  | can't port (license) | 0 |
| [Immersive Armors](https://modrinth.com/mod/immersive-armors) | 7,814,155 | fabric | needs a person | 55 |
| [Simple Rich Discord Presence](https://modrinth.com/mod/srdp) | 7,757,445 |  | can't port (license) | 0 |
| [Cave Dust](https://modrinth.com/mod/cave-dust) | 7,700,116 | fabric | partial | 16 |
| [Full Brightness Toggle](https://modrinth.com/mod/full-brightness-toggle) | 7,680,373 |  | can't port (license) | 0 |
| [Better Archeology](https://modrinth.com/mod/better-archeology) | 7,674,223 | fabric | needs a person | 184 |
| [Nvidium](https://modrinth.com/mod/nvidium) | 7,662,223 | fabric | needs a person | 26 |
| [Macaw's Furniture](https://modrinth.com/mod/macaws-furniture) | 7,661,899 |  | can't port (license) | 0 |
| [Bartering Station](https://modrinth.com/mod/bartering-station) | 7,629,816 | fabric | partial | 40 |
| [Auth Me](https://modrinth.com/mod/auth-me) | 7,593,492 | fabric | needs a person | 29 |
| [Punchy!](https://modrinth.com/mod/punchy-fpa) | 7,584,935 |  | can't port (license) | 0 |
| [Better Selection](https://modrinth.com/mod/better-selection) | 7,550,250 | fabric | partial | 1 |
| [LAN World Plug-n-Play (mcwifipnp)](https://modrinth.com/mod/mcwifipnp) | 7,547,950 | fabric | needs a person | 69 |
| [AdventureZ](https://modrinth.com/mod/adventurez) | 7,544,900 | fabric | needs a person | 286 |
| [Library Ferret](https://modrinth.com/mod/library-ferret) | 7,543,322 |  | can't port (license) | 0 |
| [Wakes](https://modrinth.com/mod/wakes) | 7,539,185 | fabric | needs a person | 74 |
| [Better Compatibility Checker](https://modrinth.com/mod/better-compatibility-checker) | 7,499,830 |  | can't port (license) | 0 |
| [Chat Patches](https://modrinth.com/mod/chatpatches) | 7,412,350 | fabric | needs a person | 82 |
| [Just Enough Resources (JER)](https://modrinth.com/mod/just-enough-resources-jer) | 7,328,376 |  | can't port (license) | 0 |
| [Show Me Your Skin!](https://modrinth.com/mod/show-me-your-skin) | 7,285,968 | fabric | needs a person | 36 |
| [Dynamic Surroundings](https://modrinth.com/mod/dynamicsurroundingsfabric) | 7,282,140 | fabric | needs a person | 299 |
| [Every Compat (Wood Good)](https://modrinth.com/mod/every-compat) | 7,275,482 |  | can't port (license) | 0 |
| [Explosive Enhancement](https://modrinth.com/mod/explosive-enhancement) | 7,255,119 | fabric | partial | 28 |
| [Difficulty Lock](https://modrinth.com/mod/difficulty-lock) | 7,224,566 |  | can't port (license) | 0 |
| [Nether Chested](https://modrinth.com/mod/nether-chested) | 7,168,147 | fabric | needs a person | 73 |
| [Trade Cycling](https://modrinth.com/mod/trade-cycling) | 7,165,234 |  | can't port (license) | 0 |
| [SmartBrainLib](https://modrinth.com/mod/smartbrainlib) | 7,159,166 | fabric | needs a person | 114 |
| [YDM's Weapon Master](https://modrinth.com/mod/weaponmaster) | 7,145,020 | fabric | partial | 45 |
| [Sit](https://modrinth.com/mod/bl4cks-sit) | 7,142,410 | fabric | partial | 13 |
| [Jump Over Fences](https://modrinth.com/mod/jump-over-fences) | 7,133,687 | fabric | partial | 13 |
| [Bridging Mod](https://modrinth.com/mod/bridging-mod) | 7,115,115 | fabric | partial | 29 |
| [Configured Defaults](https://modrinth.com/mod/configured-defaults) | 7,088,857 | fabric | needs a person | 0 |
| [MiniHUD](https://modrinth.com/mod/minihud) | 7,071,537 | fabric | needs a person | 211 |
| [Combat Roll](https://modrinth.com/mod/combat-roll) | 7,013,532 | fabric | partial | 25 |
| [KleeSlabs](https://modrinth.com/mod/kleeslabs) | 6,993,775 |  | can't port (license) | 0 |
| [Camera Overhaul](https://modrinth.com/mod/cameraoverhaul) | 6,954,884 | fabric | partial | 5 |
| [WalksyLib](https://modrinth.com/mod/walksylib) | 6,933,111 | fabric | needs a person | 120 |
| [TrashSlot](https://modrinth.com/mod/trashslot) | 6,929,355 |  | can't port (license) | 0 |
| [Immersive UI](https://modrinth.com/mod/immersive-ui) | 6,891,372 |  | can't port (license) | 0 |
| [Fast Scrolling](https://modrinth.com/mod/fast-scrolling) | 6,839,898 | fabric | needs a person | 0 |
| [Sawmill](https://modrinth.com/mod/universal-sawmill) | 6,739,360 |  | can't port (license) | 0 |
| [Roughly Enough Professions (REP)](https://modrinth.com/mod/roughly-enough-professions-rep) | 6,725,625 | fabric | partial | 8 |
| [YUNG's Menu Tweaks](https://modrinth.com/mod/yungs-menu-tweaks) | 6,713,920 | fabric | partial | 9 |
| [Explorations](https://modrinth.com/mod/explorations) | 6,711,723 |  | can't port (license) | 0 |
| [Client Sort](https://modrinth.com/mod/clientsort) | 6,709,260 | fabric | partial | 54 |
| [Tool Stats](https://modrinth.com/mod/tool-stats) | 6,705,399 | fabric | partial | 2 |
| [True Ending - Ender Dragon Overhaul](https://modrinth.com/mod/true-ending) | 6,688,749 |  | can't port (license) | 0 |
| [Cape Provider](https://modrinth.com/mod/cape-provider) | 6,552,068 | fabric | needs a person | 60 |
| [Spell Engine](https://modrinth.com/mod/spell-engine) | 6,519,782 | fabric | needs a person | 311 |
| [Applied Energistics 2](https://modrinth.com/mod/ae2) | 6,507,352 |  | can't port (license) | 0 |
| [Create: Enchantment Industry](https://modrinth.com/mod/create-enchantment-industry) | 6,490,055 | fabric | needs a person | 158 |
| [End Remastered](https://modrinth.com/mod/endrem) | 6,488,793 | fabric | partial | 44 |
| [Krypton Reno](https://modrinth.com/mod/krypton-fnp) | 6,443,970 | neoforge | needs a person | 33 |
| [Exordium](https://modrinth.com/mod/exordium) | 6,413,112 | fabric | needs a person | 10 |
| [Held Item Info](https://modrinth.com/mod/held-item-info) | 6,348,801 | fabric | partial | 34 |
| [Cobweb](https://modrinth.com/mod/cobweb) | 6,333,496 |  | can't port (license) | 0 |
| [Simple Hats](https://modrinth.com/mod/simple-hats) | 6,236,707 |  | can't port (license) | 0 |
| [Spell Power Attributes](https://modrinth.com/mod/spell-power) | 6,235,513 | fabric | needs a person | 40 |
| [Falling Leaves (NeoForge/Forge)](https://modrinth.com/mod/fallingleavesforge) | 6,212,061 | neoforge | needs a person | 48 |
| [Animatica Refabricated](https://modrinth.com/mod/animaticarefabricated) | 6,197,887 | fabric | needs a person | 21 |
| [Jade Addons (Neo/Forge)](https://modrinth.com/mod/jade-addons-forge) | 6,178,207 |  | can't port (license) | 0 |
| [Camera Utils](https://modrinth.com/mod/camera-utils) | 6,174,253 |  | can't port (license) | 0 |
| [Fadeless](https://modrinth.com/mod/fadeless) | 6,135,330 | fabric | needs a person | 5 |
| [From The Fog](https://modrinth.com/mod/from-the-fog) | 6,081,090 |  | can't port (license) | 0 |
| [SecurityCraft](https://modrinth.com/mod/security-craft) | 6,079,585 | neoforge | needs a person | 642 |
| [Ecologics](https://modrinth.com/mod/ecologics) | 6,058,275 |  | can't port (license) | 0 |
| [Music Notification](https://modrinth.com/mod/music-notification) | 6,054,956 | fabric | needs a person | 65 |
| [Gnetum](https://modrinth.com/mod/gnetum) | 6,023,716 | fabric | needs a person | 38 |
| [Sophisticated Storage](https://modrinth.com/mod/sophisticated-storage) | 5,970,543 |  | can't port (license) | 0 |
| [In-Game Account Switcher](https://modrinth.com/mod/in-game-account-switcher) | 5,970,184 | fabric | needs a person | 55 |
| [Snowy Spirit](https://modrinth.com/mod/snowy-spirit) | 5,965,226 |  | can't port (license) | 0 |
| [Visuality: Reforged](https://modrinth.com/mod/visuality-forge) | 5,949,889 | neoforge | needs a person | 45 |
| [Easy Shulker Boxes](https://modrinth.com/mod/easy-shulker-boxes) | 5,935,805 | fabric | easy | 1 |
| [Particular ✨ Reforged](https://modrinth.com/mod/particular-reforged) | 5,928,079 | fabric | needs a person | 93 |
| [Macaw's Paths and Pavings](https://modrinth.com/mod/macaws-paths-and-pavings) | 5,890,061 | fabric | easy | 1 |
| [Better Clouds](https://modrinth.com/mod/better-clouds) | 5,811,994 | fabric | needs a person | 131 |
| [Better F1 Reborn](https://modrinth.com/mod/better-f1-reborn) | 5,791,925 | fabric | needs a person | 1 |
| [Promenade](https://modrinth.com/mod/promenade) | 5,764,779 |  | can't port (license) | 0 |
| [Better Days](https://modrinth.com/mod/betterdays) | 5,761,117 | fabric | needs a person | 25 |
| [Wizards (RPG Series)](https://modrinth.com/mod/wizards) | 5,738,275 |  | can't port (license) | 0 |
| [The Graveyard (Fabric/Neoforge)](https://modrinth.com/mod/the-graveyard-fabric) | 5,712,622 | fabric | needs a person | 433 |
| [Guard Villagers (Fabric/Quilt)](https://modrinth.com/mod/guard-villagers-fabricquilt) | 5,655,103 | fabric | needs a person | 141 |
| [Silk](https://modrinth.com/mod/silk) | 5,642,922 | fabric | needs a person | 0 |
| [MaFgLib](https://modrinth.com/mod/mafglib) | 5,612,491 | neoforge | needs a person | 377 |
| [DragonLoot](https://modrinth.com/mod/dragonloot) | 5,611,868 | fabric | needs a person | 51 |
| [Mindful Darkness](https://modrinth.com/mod/mindful-darkness) | 5,589,644 | fabric | partial | 27 |
| [Wraith Waystones](https://modrinth.com/mod/fwaystones) | 5,582,480 | fabric | partial | 76 |
| [Immersive Paintings](https://modrinth.com/mod/immersive-paintings) | 5,572,269 | fabric | partial | 59 |
| [Structure Gel API](https://modrinth.com/mod/structure-gel-api) | 5,569,474 |  | can't port (license) | 0 |
| [Search on MCMOD](https://modrinth.com/mod/search-on-mcmod) | 5,524,669 | fabric | easy | 1 |
| [Elytra Trims](https://modrinth.com/mod/elytra-trims) | 5,513,960 | fabric | needs a person | 143 |
| [Marlow's Crystal Optimizer](https://modrinth.com/mod/marlow-crystal-optimizer) | 5,491,248 | fabric | partial | 11 |
| [CC: Tweaked](https://modrinth.com/mod/cc-tweaked) | 5,484,737 |  | can't port (license) | 0 |
| [Just Enough Professions (JEP)](https://modrinth.com/mod/just-enough-professions-jep) | 5,482,934 | fabric | partial | 8 |
| [Macaw's Paintings](https://modrinth.com/mod/macaws-paintings) | 5,474,513 |  | can't port (license) | 0 |
| [VulkanMod](https://modrinth.com/mod/vulkanmod) | 5,474,197 | fabric | needs a person | 245 |
| [Runes](https://modrinth.com/mod/runes) | 5,447,997 |  | can't port (license) | 0 |
| [Chat Tools](https://modrinth.com/mod/chat-tools) | 5,421,600 | fabric | needs a person | 89 |
| [Ranged Weapon API](https://modrinth.com/mod/ranged-weapon-api) | 5,355,226 | fabric | needs a person | 31 |
| [Extreme sound muffler](https://modrinth.com/mod/extreme_sound_muffler) | 5,354,598 | fabric | partial | 30 |
| [Reacharound](https://modrinth.com/mod/reacharound) | 5,340,023 |  | can't port (license) | 0 |
| [Mutant Monsters](https://modrinth.com/mod/mutant-monsters) | 5,338,016 | fabric | needs a person | 315 |
| [lazy-language-loader](https://modrinth.com/mod/lazy-language-loader) | 5,303,012 | fabric | needs a person | 5 |
| [More Delight (for Farmer's Delight)](https://modrinth.com/mod/more-delight) | 5,281,738 | fabric | easy | 0 |
| [Kaleidoscope World Liquor](https://modrinth.com/mod/kaleidoscope-world-liquor) | 5,277,545 |  | can't port (license) | 0 |
| [Friends&Foes (Forge/NeoForge)](https://modrinth.com/mod/friends-and-foes-forge) | 5,275,520 |  | can't port (license) | 0 |
| [BedrockIfy](https://modrinth.com/mod/bedrockify) | 5,264,199 |  | can't port (license) | 0 |
| [Skyblocker • Hypixel Skyblock](https://modrinth.com/mod/skyblocker-liap) | 5,234,123 | fabric | needs a person | 568 |
| [TotemCounter](https://modrinth.com/mod/totemcounter) | 5,173,145 | fabric | partial | 14 |
| [Structure Pool API](https://modrinth.com/mod/structure-pool-api) | 5,146,684 | fabric | partial | 6 |
| [Macaw's Trapdoors](https://modrinth.com/mod/macaws-trapdoors) | 5,139,529 | fabric | easy | 1 |
| [FPS - Display](https://modrinth.com/mod/fpsdisplay) | 5,124,515 | fabric | partial | 13 |
| [Ok Zoomer - It's Zoom!](https://modrinth.com/mod/ok-zoomer) | 5,106,204 |  | can't port (license) | 0 |
| [SkyHanni for Hypixel SkyBlock](https://modrinth.com/mod/skyhanni) | 5,095,711 | fabric | needs a person | 412 |
| [Entity View Distance](https://modrinth.com/mod/entity-view-distance) | 5,011,537 | fabric | partial | 38 |
| [Huge Structure Blocks](https://modrinth.com/mod/huge-structure-blocks) | 4,987,512 | fabric | needs a person | 6 |
| [Yuushya Townscape](https://modrinth.com/mod/yuushya-townscape) | 4,981,586 |  | can't port (license) | 0 |
| [Net Music](https://modrinth.com/mod/net-music) | 4,972,725 |  | can't port (license) | 0 |
| [VoidZ](https://modrinth.com/mod/voidz) | 4,949,270 | fabric | partial | 36 |
| [Man of Many Planes](https://modrinth.com/mod/man-of-many-planes) | 4,901,064 |  | can't port (license) | 0 |
| [Better Tridents](https://modrinth.com/mod/better-tridents) | 4,896,316 | fabric | needs a person | 49 |
| [Jade Addons (Fabric)](https://modrinth.com/mod/jade-addons-fabric) | 4,892,212 |  | can't port (license) | 0 |
| [Corpse](https://modrinth.com/mod/corpse) | 4,882,065 |  | can't port (license) | 0 |
| [Jewelry (RPG Series)](https://modrinth.com/mod/jewelry) | 4,868,341 |  | can't port (license) | 0 |
| [Thermoo](https://modrinth.com/mod/thermoo) | 4,863,395 | fabric | needs a person | 94 |
| [PlayerRevive](https://modrinth.com/mod/playerrevive) | 4,851,334 | neoforge | partial | 43 |
| [Prefab](https://modrinth.com/mod/prefab) | 4,847,215 | fabric | partial | 132 |
| [Dark Loading Screen](https://modrinth.com/mod/dark-loading-screen) | 4,847,158 | fabric | needs a person | 15 |
| [Pufferfish's Skills](https://modrinth.com/mod/skills) | 4,837,817 |  | can't port (license) | 0 |
| [Colorful Hearts](https://modrinth.com/mod/colorful-hearts) | 4,826,558 | fabric | partial | 30 |
| [Nicer Skies](https://modrinth.com/mod/nicer-skies) | 4,806,531 | fabric | needs a person | 39 |
| [No Chat Restrictions](https://modrinth.com/mod/no-chat-restrictions) | 4,799,757 | fabric | needs a person | 5 |
| [Snow](https://modrinth.com/mod/snow) | 4,788,105 |  | can't port (license) | 0 |
| [Fragmentum](https://modrinth.com/mod/fragmentum) | 4,785,337 |  | can't port (license) | 0 |
| [Macaw's Holidays](https://modrinth.com/mod/macaws-holidays) | 4,778,585 |  | can't port (license) | 0 |
| [YUNG's Cave Biomes](https://modrinth.com/mod/yungs-cave-biomes) | 4,768,961 |  | can't port (license) | 0 |
| [Move Subtitles](https://modrinth.com/mod/move-subtitles) | 4,758,341 | fabric | easy | 0 |
| [Frostiful](https://modrinth.com/mod/frostiful) | 4,757,390 | fabric | needs a person | 331 |
| [Detail Armor Bar Reconstructed](https://modrinth.com/mod/detail-armor-bar-reconstructed) | 4,726,008 | fabric | needs a person | 18 |
| [Common Network](https://modrinth.com/mod/common-network) | 4,723,391 | fabric | partial | 14 |
| [Polymer](https://modrinth.com/mod/polymer) | 4,702,126 | fabric | needs a person | 0 |
| [Sounds Be Gone!](https://modrinth.com/mod/soundsbegone) | 4,700,084 | fabric | partial | 9 |
| [Dungeons and Taverns Ancient City Overhaul](https://modrinth.com/mod/dungeons-and-taverns-ancient-city-overhaul) | 4,696,034 |  | can't port (license) | 0 |
| [Shield Statuses](https://modrinth.com/mod/shield-statuses) | 4,695,652 | fabric | needs a person | 19 |
| [Carved Wood](https://modrinth.com/mod/carved-wood) | 4,682,480 |  | can't port (license) | 0 |
| [L2 Library](https://modrinth.com/mod/l2library) | 4,615,486 | neoforge | easy | 0 |
| [Better Than Mending](https://modrinth.com/mod/better-than-mending) | 4,614,383 | fabric | partial | 3 |
| [Longer Chat History](https://modrinth.com/mod/longer-chat-history) | 4,588,951 |  | can't port (license) | 0 |
| [ToadLib](https://modrinth.com/mod/toadlib) | 4,583,567 | fabric | partial | 59 |
| [Diagonal Walls](https://modrinth.com/mod/diagonal-walls) | 4,484,750 | fabric | easy | 0 |
| [Diagonal Windows](https://modrinth.com/mod/diagonal-windows) | 4,475,502 | fabric | easy | 0 |
| [Status Effect Timer](https://modrinth.com/mod/statuseffecttimer) | 4,452,035 | fabric | easy | 0 |
| [Storage Drawers](https://modrinth.com/mod/storagedrawers) | 4,449,461 | fabric | needs a person | 156 |
| [Universal Bone Meal](https://modrinth.com/mod/universal-bone-meal) | 4,449,028 | fabric | needs a person | 58 |
| [WTHIT](https://modrinth.com/mod/wthit) | 4,437,616 |  | can't port (license) | 0 |
| [Accurate Block Placement Reborn](https://modrinth.com/mod/accurate-block-placement-reborn) | 4,414,065 | fabric | partial | 21 |
| [Server Pinger Fixer](https://modrinth.com/mod/serverpingerfixer) | 4,394,318 | fabric | needs a person | 0 |
| [LibZ](https://modrinth.com/mod/libz) | 4,391,294 | fabric | partial | 16 |
| [Macaw's Lights and Lamps](https://modrinth.com/mod/macaws-lights-and-lamps) | 4,366,125 |  | can't port (license) | 0 |
| [The Bumblezone - NeoForge/Forge](https://modrinth.com/mod/the-bumblezone) | 4,338,434 |  | can't port (license) | 0 |
| [MacOS Input Fixes](https://modrinth.com/mod/macos-input-fixes) | 4,333,862 | fabric | needs a person | 0 |
| [Medieval Buildings](https://modrinth.com/mod/medieval-buildings) | 4,311,192 |  | can't port (license) | 0 |
| [No Telemetry](https://modrinth.com/mod/no-telemetry) | 4,299,239 | fabric | needs a person | 5 |
| [MCA Reborn](https://modrinth.com/mod/minecraft-comes-alive-reborn) | 4,290,186 |  | error: response too big for into_string | 0 |
| [Shield Fixes](https://modrinth.com/mod/complete-shield-fixes) | 4,263,526 | fabric | partial | 5 |
| [Grind enchantments](https://modrinth.com/mod/grind-enchantments) | 4,258,236 | fabric | needs a person | 41 |
| [Plasmo Voice](https://modrinth.com/mod/plasmo-voice) | 4,235,064 | fabric | needs a person | 149 |
| [BetterHurtCam](https://modrinth.com/mod/betterhurtcam) | 4,231,470 | fabric | easy | 0 |
| [Joy of Painting](https://modrinth.com/mod/joy-of-painting) | 4,175,578 | fabric | partial | 66 |
| [CraterLib](https://modrinth.com/mod/craterlib) | 4,141,266 | fabric | needs a person | 76 |
| [Armor Statues](https://modrinth.com/mod/armor-statues) | 4,140,893 | fabric | partial | 12 |
| [Female Gender Mod](https://modrinth.com/mod/female-gender) | 4,128,877 | fabric | needs a person | 163 |
| [Fast Item Frames](https://modrinth.com/mod/fast-item-frames) | 4,125,703 | fabric | needs a person | 80 |
| [Better ModList](https://modrinth.com/mod/better-modlist) | 4,119,501 | neoforge | needs a person | 123 |
| [Faux Custom Entity Data](https://modrinth.com/mod/faux-custom-entity-data) | 4,111,749 | fabric | easy | 0 |
| [MezzConfig](https://modrinth.com/mod/mezzconfig) | 4,103,110 | fabric | needs a person | 5 |
| [Lighty](https://modrinth.com/mod/lighty) | 4,101,134 | fabric | needs a person | 42 |
| [Autochef's Delight](https://modrinth.com/mod/autochefs-delight) | 4,096,745 |  | can't port (license) | 0 |
| [TalkBubbles](https://modrinth.com/mod/talkbubbles) | 4,084,720 | fabric | needs a person | 25 |
| [Screenshot Viewer](https://modrinth.com/mod/screenshot-viewer) | 4,074,111 | fabric | needs a person | 33 |
| [Crate Delight](https://modrinth.com/mod/crate-delight) | 4,059,928 | fabric | easy | 2 |
| [SeasonHud-Fabric](https://modrinth.com/mod/seasonhud-fabric) | 4,049,785 | fabric | partial | 12 |
| [Universal Ores](https://modrinth.com/mod/universal_ores) | 4,003,562 |  | can't port (license) | 0 |
| [World Play Time](https://modrinth.com/mod/world-play-time) | 3,975,172 | fabric | partial | 13 |
| [Inventory Particles](https://modrinth.com/mod/inventory-particles) | 3,945,477 |  | can't port (license) | 0 |
| [Ube's Delight](https://modrinth.com/mod/ubes-delight) | 3,932,842 | fabric | needs a person | 184 |
| [Skin Shuffle](https://modrinth.com/mod/skinshuffle) | 3,926,045 |  | can't port (license) | 0 |
| [Emoji Type](https://modrinth.com/mod/emoji-type) | 3,889,793 | fabric | needs a person | 17 |
| [Friends&Foes - Beekeeper Hut (Fabric/Quilt)](https://modrinth.com/mod/friends-and-foes-beekeeper-hut-fabric) | 3,887,536 |  | can't port (license) | 0 |
| [Building Wands](https://modrinth.com/mod/building-wands) | 3,885,269 | fabric | needs a person | 118 |
| [Smooth Scrolling Refurbished](https://modrinth.com/mod/smooth-scrolling-refurbished) | 3,863,262 | fabric | needs a person | 11 |
| [Title Fixer](https://modrinth.com/mod/title-fixer) | 3,858,871 | fabric | partial | 3 |
