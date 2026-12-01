# Library survey

Hopper's checker run on the 100 most downloaded Fabric and NeoForge client mods for Minecraft 26.x on Modrinth, on 2026-12-01, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| needs a person | 57 |
| can't port (license) | 26 |
| partial | 11 |
| easy | 6 |

## Before and after (since 2026-11-29)

| Verdict | Before | After |
| --- | --- | --- |
| easy | 0 | 6 |
| partial | 5 | 11 |
| needs a person | 69 | 57 |
| can't port (license) | 26 | 26 |

Mods whose verdict changed:

- [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client): partial → easy
- [Dynamic FPS](https://modrinth.com/mod/dynamic-fps): partial → easy
- [Melody](https://modrinth.com/mod/melody): needs a person → partial
- [Searchables](https://modrinth.com/mod/searchables): partial → easy
- [Controlling](https://modrinth.com/mod/controlling): needs a person → partial
- [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions): needs a person → partial
- [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders): needs a person → partial
- [Better Mount HUD](https://modrinth.com/mod/better-mount-hud): needs a person → easy
- [Fabrishot](https://modrinth.com/mod/fabrishot): needs a person → partial
- [Cut Through](https://modrinth.com/mod/cut-through): needs a person → easy
- [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements): needs a person → partial
- [Main Menu Credits](https://modrinth.com/mod/main-menu-credits): needs a person → partial
- [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier): needs a person → partial
- [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters): partial → easy
- [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils): needs a person → partial
- [Boat Item View](https://modrinth.com/mod/boat-item-view): needs a person → partial

Unknown classes across all mods: 6653 before, 5734 after (919 fewer).

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.client.Minecraft` | 49 | `gameRenderer` (22), `getTextureManager` (21), `getDeltaTracker` (13), `isSameThread` (11), `keyboardHandler` (10), `getEntityRenderDispatcher` (9) |
| `net.minecraft.core.Holder` | 32 | `value` (17), `unwrapKey` (16), `is` (9), `getRegisteredName` (4), `equals` (4), `tags` (3) |
| `net.minecraft.client.gui.GuiGraphicsExtractor` | 26 | `blit` (16), `requestCursor` (6), `textRendererForWidget` (3), `scissorStack` (3), `nextStratum` (3), `<init>` (3) |
| `net.minecraft.client.renderer.RenderPipelines` | 26 | `GUI_TEXTURED` (22), `GUI` (6), `TEXT` (4), `TEXT_POLYGON_OFFSET` (3), `TEXT_SEE_THROUGH` (3), `register` (3) |
| `net.minecraft.core.DefaultedRegistry` | 26 | `getKey` (18), `get` (7), `getValue` (7), `getOptional` (5), `wrapAsHolder` (4), `getTagOrEmpty` (3) |
| `net.minecraft.world.level.block.state.BlockState` | 25 | `getBlock` (22), `getValue` (13), `isAir` (12), `is` (11), `hasProperty` (11), `isSolidRender` (6) |
| `net.minecraft.client.renderer.GameRenderer` | 24 | `mainCamera` (13), `mainRenderTarget` (10), `gameRenderState` (5), `lightmap` (3), `featureRenderDispatcher` (2), `getAppliedPostEffects` (2) |
| `net.minecraft.core.Registry` | 22 | `getKey` (12), `register` (9), `get` (8), `keySet` (6), `getResourceKey` (5), `getValue` (5) |
| `net.minecraft.world.level.Level` | 22 | `isClientSide` (8), `getMinY` (7), `OVERWORLD` (6), `registryAccess` (6), `dimensionTypeRegistration` (5), `getMaxY` (5) |
| `net.minecraft.core.registries.Registries` | 20 | `BLOCK` (10), `BIOME` (8), `ITEM` (6), `DIMENSION_TYPE` (4), `FLUID` (2), `MOB_EFFECT` (2) |
| `net.minecraft.client.gui.components.AbstractWidget` | 17 | `getMessage` (7), `active` (6), `extractRenderState` (6), `<init>` (6), `setMessage` (5), `setWidth` (5) |
| `net.minecraft.tags.TagKey` | 17 | `create` (12), `location` (10), `isFor` (2), `registry` (2), `codec` (2), `hashCode` (1) |
| `net.minecraft.world.level.block.Block` | 17 | `getStateDefinition` (7), `getName` (4), `<init>` (3), `getDescriptionId` (3), `BLOCK_STATE_REGISTRY` (2), `box` (2) |
| `net.minecraft.client.gui.Hud` | 16 | `getChat` (10), `setOverlayMessage` (6), `getBossOverlay` (3), `toggle` (3), `setTimes` (1), `resetTitleTimes` (1) |
| `net.minecraft.core.Holder$Reference` | 16 | `value` (12), `key` (4), `is` (3), `unwrapKey` (2), `getRegisteredName` (2), `isBound` (2) |
| `net.minecraft.world.level.block.Blocks` | 16 | `AIR` (10), `WATER` (5), `CHEST` (4), `VOID_AIR` (3), `DIRT` (3), `SNOW_BLOCK` (3) |
| `com.mojang.blaze3d.Blaze3D` | 15 | `openUri` (10), `openPath` (3), `getTime` (3) |
| `com.mojang.blaze3d.systems.RenderSystem` | 15 | `getDevice` (14), `getSamplerCache` (9), `getDynamicUniforms` (8), `bindDefaultUniforms` (7), `getCompiledPipeline` (6), `getModelViewStack` (6) |
| `com.mojang.blaze3d.vertex.PoseStack` | 15 | `<init>` (10), `popPose` (10), `pushPose` (10), `translate` (9), `last` (7), `scale` (5) |
| `com.mojang.blaze3d.vertex.VertexConsumer` | 15 | `addVertex` (11), `setColor` (11), `setUv` (8), `setNormal` (7), `setLight` (5), `setLineWidth` (4) |
| `com.mojang.renderpearl.api.pipeline.RenderPipeline` | 15 | `builder` (10), `getLocation` (5), `getVertexFormatBinding` (4), `getVertexFormatBindings` (2), `getPrimitiveTopology` (2), `getColorTargetStates` (1) |
| `net.minecraft.client.Camera` | 15 | `position` (11), `attributeProbe` (6), `entity` (4), `xRot` (3), `rotation` (3), `getFluidInCamera` (2) |
| `net.minecraft.client.renderer.texture.AbstractTexture` | 15 | `getTextureView` (8), `getTexture` (6), `<init>` (4), `getSampler` (4), `close` (1), `releaseTextures` (1) |
| `net.minecraft.core.RegistryAccess` | 15 | `lookupOrThrow` (8), `EMPTY` (4), `createSerializationContext` (3), `equals` (1), `lookup` (1), `get` (1) |
| `net.fabricmc.fabric.api.resource.v1.ResourceLoader` | 14 | `get` (14), `registerReloadListener` (13), `addListenerOrdering` (3), `registerBuiltinPack` (2) |
| `com.mojang.renderpearl.api.device.GpuDevice` | 13 | `createCommandEncoder` (10), `createBuffer` (8), `getDeviceInfo` (6), `createTextureView` (4), `createTexture` (3), `createSampler` (2) |
| `net.minecraft.client.gui.components.Tooltip` | 13 | `create` (13) |
| `net.minecraft.client.gui.components.events.GuiEventListener` | 13 | `keyPressed` (4), `setFocused` (4), `mouseDragged` (2), `charTyped` (2), `keyReleased` (2), `getCurrentFocusPath` (1) |
| `net.minecraft.client.renderer.state.level.LevelRenderState` | 13 | `cameraRenderState` (8), `entityRenderStates` (5), `gameTime` (3), `skyRenderState` (3), `worldPartialTicks` (2), `<init>` (1) |
| `net.minecraft.client.gui.Gui` | 12 | `toastManager` (8), `overlay` (3), `setOverlay` (1), `openChatScreen` (1), `getChat` (1), `splashManager` (1) |
| `net.minecraft.client.gui.components.AbstractSelectionList` | 12 | `<init>` (3), `extractListItems` (1), `extractListBackground` (1), `extractListSeparators` (1), `getRowWidth` (1), `scrollBarX` (1) |
| `net.minecraft.client.gui.components.AbstractSelectionList$Entry` | 12 | `<init>` (2), `getContentBottom` (1), `getContentHeight` (1), `getContentRight` (1), `getContentWidth` (1), `getContentX` (1) |
| `net.minecraft.client.player.AbstractClientPlayer` | 12 | `getGameProfile` (2), `isScoping` (2), `getSkin` (2), `getId` (1), `isSpectator` (1), `getInventory` (1) |
| `net.minecraft.client.renderer.texture.TextureAtlasSprite` | 12 | `contents` (9), `getU0` (5), `getU1` (5), `getV0` (5), `getV1` (5), `getU` (4) |
| `net.minecraft.core.BlockPos$MutableBlockPos` | 12 | `<init>` (8), `set` (8), `getY` (7), `setY` (5), `getX` (4), `getZ` (4) |
| `net.minecraft.core.Direction$Axis` | 12 | `X` (10), `Y` (10), `Z` (10), `ordinal` (5), `values` (5), `isHorizontal` (2) |
| `net.minecraft.core.component.DataComponentMap` | 12 | `get` (6), `EMPTY` (4), `builder` (3), `hashCode` (2), `has` (2), `iterator` (1) |
| `net.minecraft.core.component.DataComponents` | 12 | `EQUIPPABLE` (5), `BUNDLE_CONTENTS` (4), `BLOCK_ENTITY_DATA` (3), `CONTAINER` (3), `ITEM_MODEL` (2), `ITEM_NAME` (2) |
| `net.minecraft.nbt.CompoundTag` | 12 | `<init>` (8), `contains` (6), `isEmpty` (6), `putString` (6), `getListOrEmpty` (6), `put` (6) |
| `net.minecraft.world.entity.player.Inventory` | 12 | `getItem` (5), `getNonEquipmentItems` (3), `getSelectedItem` (3), `player` (2), `setItem` (2), `isHotbarSlot` (2) |
| `net.minecraft.world.level.block.entity.BlockEntity` | 12 | `getBlockPos` (6), `getLevel` (6), `getType` (6), `getBlockState` (5), `<init>` (2), `loadWithComponents` (2) |
| `net.minecraft.world.level.block.state.properties.Property` | 12 | `getName` (6), `getValue` (4), `getPossibleValues` (2) |
| `net.minecraft.world.level.material.FluidState` | 12 | `isEmpty` (5), `getType` (5), `is` (4), `getAmount` (3), `getHeight` (3), `isSource` (3) |
| `net.minecraft.world.phys.AABB` | 12 | `maxX` (7), `maxY` (7), `maxZ` (7), `minX` (7), `minY` (7), `minZ` (7) |
| `net.minecraft.world.phys.BlockHitResult` | 12 | `getBlockPos` (11), `getDirection` (6), `getType` (5), `getLocation` (4), `miss` (4), `<init>` (3) |
| `com.mojang.blaze3d.vertex.DefaultVertexFormat` | 11 | `BLOCK` (5), `POSITION_TEX` (5), `POSITION_COLOR` (4), `PARTICLE` (3), `POSITION` (3), `POSITION_TEX_COLOR` (3) |
| `net.minecraft.client.gui.navigation.ScreenRectangle` | 11 | `<init>` (10), `height` (5), `empty` (4), `width` (4), `intersection` (4), `bottom` (3) |
| `net.minecraft.client.renderer.rendertype.RenderType` | 11 | `hasBlending` (4), `isOutline` (3), `create` (3), `forceSolidModelPhase` (2), `format` (2), `toString` (2) |
| `net.minecraft.client.renderer.state.level.CameraRenderState` | 11 | `pos` (7), `projectionMatrix` (5), `viewRotationMatrix` (5), `depthFar` (4), `hudFov` (4), `entityRenderState` (3) |
| `net.minecraft.client.resources.model.geometry.BakedQuad` | 11 | `materialInfo` (6), `direction` (4), `<init>` (2), `packedUV` (2), `position0` (2), `position1` (2) |
| `net.minecraft.core.HolderLookup$Provider` | 11 | `lookup` (2), `lookupOrThrow` (2) |
| `net.minecraft.server.packs.resources.PreparableReloadListener` | 11 | `getName` (1), `prepareSharedState` (1), `reload` (1) |
| `net.minecraft.world.inventory.AbstractContainerMenu` | 11 | `slots` (8), `getCarried` (4), `containerId` (3), `getType` (3), `<init>` (1), `broadcastChanges` (1) |
| `com.mojang.blaze3d.vertex.PoseStack$Pose` | 10 | `pose` (6), `normal` (2), `set` (2), `transformNormal` (1), `translate` (1), `<init>` (1) |
| `com.mojang.datafixers.Products$P2` | 10 | `apply` (10) |
| `com.mojang.renderpearl.api.commands.CommandEncoder` | 10 | `createRenderPass` (7), `writeToBuffer` (4), `writeToTexture` (3), `clearColorAndDepthTextures` (3), `clearColorTexture` (3), `clearDepthTexture` (2) |
| `com.mojang.renderpearl.api.pipeline.RenderPipeline$Builder` | 10 | `build` (10), `withLocation` (10), `withColorTargetState` (9), `withBindGroupLayout` (8), `withDepthStencilState` (8), `withFragmentShader` (8) |
| `com.mojang.renderpearl.api.pipeline.RenderPipeline$Snippet` | 10 |  |
| `com.mojang.renderpearl.api.vertex.VertexFormat` | 10 | `getVertexSize` (8), `builder` (3), `getElements` (3), `getElement` (2), `contains` (1), `equals` (1) |
| `net.minecraft.client.gui.components.Button$CreateNarration` | 10 |  |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.client.Minecraft` | 10 |
| `net.minecraft.client.gui.screens.inventory.AbstractContainerScreen` | 7 |
| `net.minecraft.client.renderer.GameRenderer` | 6 |
| `net.minecraft.client.renderer.LevelRenderer` | 5 |
| `net.minecraft.client.particle.Particle` | 4 |
| `net.minecraft.client.particle.ParticleEngine` | 4 |
| `net.minecraft.client.particle.ParticleEngine#tick` | 4 |
| `net.minecraft.client.renderer.entity.PaintingRenderer#submit` | 4 |
| `net.minecraft.client.renderer.extract.LevelExtractor#extract` | 4 |
| `net.minecraft.client.renderer.extract.LevelExtractor#extractVisibleEntities` | 4 |
| `net.minecraft.client.renderer.feature.ModelFeatureRenderer#prepareModel` | 4 |
| `net.minecraft.world.item.Item` | 4 |
| `com.mojang.blaze3d.vertex.BufferBuilder` | 3 |
| `net.minecraft.client.MouseHandler` | 3 |
| `net.minecraft.client.MouseHandler#grabMouse` | 3 |
| `net.minecraft.client.gui.Gui` | 3 |
| `net.minecraft.client.gui.components.AbstractWidget` | 3 |
| `net.minecraft.client.main.Main#main` | 3 |
| `net.minecraft.client.multiplayer.ClientChunkCache` | 3 |
| `net.minecraft.client.particle.ParticleEngine#extract` | 3 |
| `net.minecraft.client.renderer.PostChain` | 3 |
| `net.minecraft.client.renderer.entity.EntityRenderDispatcher` | 3 |
| `net.minecraft.client.renderer.entity.layers.WingsLayer#submit` | 3 |
| `net.minecraft.client.renderer.entity.state.EntityRenderState` | 3 |
| `net.minecraft.client.renderer.item.ItemStackRenderState$LayerRenderState#submit` | 3 |
| `net.minecraft.client.renderer.texture.SpriteContents` | 3 |
| `net.minecraft.client.renderer.texture.TextureAtlasSprite` | 3 |
| `com.mojang.blaze3d.platform.SDLEventHandler#handleMouseMotionEvent` | 2 |
| `com.mojang.blaze3d.platform.SDLEventHandler#handleTextEditingEvent` | 2 |
| `com.mojang.blaze3d.systems.RenderSystem` | 2 |

## Library mods the ports would depend on

Classes from other mods (config libraries, APIs), by how many mods use them.

| Class | Mods |
| --- | --- |
| `dev.isxander.yacl3.gui.YACLScreen` | 3 |
| `me.shedaniel.autoconfig.event.ConfigSerializeEvent` | 3 |
| `me.shedaniel.autoconfig.event.ConfigSerializeEvent$Save` | 3 |
| `me.shedaniel.clothconfig2.gui.entries.BooleanListEntry` | 3 |
| `me.shedaniel.clothconfig2.impl.builders.IntSliderBuilder` | 3 |
| `me.shedaniel.clothconfig2.impl.builders.TextDescriptionBuilder` | 3 |
| `dev.isxander.yacl3.api.ButtonOption` | 2 |
| `dev.isxander.yacl3.api.ButtonOption$Builder` | 2 |
| `dev.isxander.yacl3.api.Controller` | 2 |
| `dev.isxander.yacl3.api.LabelOption` | 2 |
| `dev.isxander.yacl3.api.NameableEnum` | 2 |
| `dev.isxander.yacl3.api.OptionEventListener` | 2 |
| `dev.isxander.yacl3.api.OptionEventListener$Event` | 2 |
| `dev.isxander.yacl3.api.OptionGroup` | 2 |
| `dev.isxander.yacl3.api.controller.EnumControllerBuilder` | 2 |
| `dev.isxander.yacl3.api.utils.Dimension` | 2 |
| `dev.isxander.yacl3.config.v2.api.ConfigClassHandler` | 2 |
| `dev.isxander.yacl3.config.v2.api.ConfigClassHandler$Builder` | 2 |
| `dev.isxander.yacl3.config.v2.api.serializer.GsonConfigSerializerBuilder` | 2 |
| `dev.isxander.yacl3.gui.AbstractWidget` | 2 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/camera-is-detached` | 4 |
| `missing/packet-listener-connection` | 4 |
| `missing/system-toast-add` | 4 |
| `mixins/particle-engine-create-particle` | 4 |
| `missing/own-arm-with-item` | 3 |
| `mixins/block-animate-tick` | 2 |
| `mixins/humanoid-model-setup-anim` | 2 |
| `missing/chat-history-limit` | 1 |
| `missing/packet-listener-server-brand` | 1 |

## Mods

| Mod | Downloads | Loader | Verdict | Unknown classes |
| --- | --- | --- | --- | --- |
| [Sodium](https://modrinth.com/mod/sodium) | 258,883,475 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 199,008,749 | fabric | needs a person | 314 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 194,678,378 |  | can't port (license) | 0 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 165,220,256 | fabric | needs a person | 135 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 141,514,539 | fabric | needs a person | 71 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 122,918,436 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 114,104,109 | fabric | needs a person | 174 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 109,849,895 | fabric | needs a person | 91 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 108,181,119 | fabric | needs a person | 132 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 107,992,579 |  | can't port (license) | 0 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 96,548,310 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 90,652,881 | fabric | needs a person | 33 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 86,514,205 |  | can't port (license) | 0 |
| [Continuity](https://modrinth.com/mod/continuity) | 81,738,651 | fabric | needs a person | 95 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 80,853,537 | fabric | easy | 2 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 79,666,237 | fabric | needs a person | 179 |
| [More Culling](https://modrinth.com/mod/moreculling) | 77,276,444 | fabric | needs a person | 112 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 74,304,835 | fabric | needs a person | 37 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 73,912,226 | fabric | easy | 0 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 71,527,549 |  | can't port (license) | 0 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 66,268,546 | fabric | partial | 14 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 65,386,354 |  | can't port (license) | 0 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 58,203,032 | fabric | needs a person | 51 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 57,022,789 | fabric | needs a person | 241 |
| [Melody](https://modrinth.com/mod/melody) | 54,376,473 | fabric | partial | 1 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 54,222,810 | fabric | needs a person | 45 |
| [Essential Mod](https://modrinth.com/mod/essential) | 49,784,435 |  | can't port (license) | 0 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 49,573,260 | fabric | needs a person | 34 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 45,202,410 | fabric | needs a person | 50 |
| [Searchables](https://modrinth.com/mod/searchables) | 43,829,211 | fabric | easy | 2 |
| [Controlling](https://modrinth.com/mod/controlling) | 43,646,108 | fabric | partial | 19 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 43,047,187 | fabric | needs a person | 140 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 42,468,304 | fabric | needs a person | 116 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 42,140,538 |  | can't port (license) | 0 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 42,108,469 | fabric | needs a person | 56 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 40,859,152 | fabric | partial | 8 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 40,013,547 | fabric | needs a person | 443 |
| [libIPN](https://modrinth.com/mod/libipn) | 37,437,252 | fabric | needs a person | 106 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 37,111,448 | fabric | needs a person | 78 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 34,726,347 | fabric | needs a person | 44 |
| [Visuality](https://modrinth.com/mod/visuality) | 31,535,269 | fabric | needs a person | 54 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 30,857,297 | fabric | needs a person | 0 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 30,721,049 | fabric | partial | 12 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 30,551,552 | fabric | needs a person | 26 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 29,306,751 | fabric | needs a person | 81 |
| [Litematica](https://modrinth.com/mod/litematica) | 28,715,034 | fabric | needs a person | 401 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 28,619,287 | fabric | needs a person | 64 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 28,463,273 | fabric | needs a person | 64 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 28,282,648 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,049,193 | fabric | needs a person | 24 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 26,617,585 | fabric | needs a person | 1 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 26,085,122 | fabric | needs a person | 9 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,021,129 | fabric | easy | 1 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 25,993,963 | fabric | needs a person | 328 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 25,680,788 | fabric | needs a person | 22 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 25,532,184 | fabric | needs a person | 6 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 25,343,230 | fabric | needs a person | 82 |
| [Capes](https://modrinth.com/mod/capes) | 25,319,902 | fabric | needs a person | 61 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,116,712 | fabric | needs a person | 0 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,087,610 | fabric | needs a person | 5 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 24,941,643 |  | can't port (license) | 0 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 23,994,844 |  | can't port (license) | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 23,772,215 | fabric | needs a person | 44 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 23,538,127 | fabric | needs a person | 98 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,461,539 | fabric | needs a person | 180 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 22,586,036 | fabric | needs a person | 115 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 22,348,547 |  | can't port (license) | 0 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,310,372 | fabric | needs a person | 71 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 20,982,684 |  | can't port (license) | 0 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 20,607,315 |  | can't port (license) | 0 |
| [Sounds](https://modrinth.com/mod/sound) | 20,363,165 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 20,199,912 | fabric | needs a person | 438 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,188,713 | fabric | partial | 12 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 19,712,290 |  | can't port (license) | 0 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 19,708,488 | fabric | needs a person | 225 |
| [Default Options](https://modrinth.com/mod/default-options) | 19,702,106 |  | can't port (license) | 0 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 19,518,828 |  | can't port (license) | 0 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 19,485,759 | fabric | needs a person | 37 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 19,470,785 | fabric | easy | 0 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,276,533 | fabric | partial | 37 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,194,282 |  | can't port (license) | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 19,122,224 | fabric | needs a person | 61 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 18,766,098 |  | can't port (license) | 0 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 18,688,609 | fabric | partial | 2 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,404,732 | fabric | needs a person | 1 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,162,353 |  | can't port (license) | 0 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,009,249 | fabric | needs a person | 48 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 17,548,173 | fabric | needs a person | 12 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 16,972,526 | fabric | partial | 19 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 16,686,274 |  | can't port (license) | 0 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 16,454,898 | fabric | easy | 1 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 16,297,400 | fabric | needs a person | 64 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,004,072 |  | can't port (license) | 0 |
| [ukulib](https://modrinth.com/mod/ukulib) | 15,525,037 | fabric | needs a person | 47 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 15,505,966 |  | can't port (license) | 0 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,211,482 | fabric | needs a person | 23 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,083,960 | fabric | needs a person | 22 |
| [Nuit](https://modrinth.com/mod/nuit) | 14,971,018 | fabric | needs a person | 83 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 14,933,617 | fabric | partial | 26 |
| [Boat Item View](https://modrinth.com/mod/boat-item-view) | 14,664,207 | fabric | partial | 4 |
