# Library survey

Hopper's checker run on the 100 most downloaded Fabric and NeoForge client mods for Minecraft 26.x on Modrinth, on 2026-12-24, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.

## Verdicts

| Verdict | Mods |
| --- | --- |
| partial | 38 |
| hard | 29 |
| can't port (license) | 26 |
| easy | 7 |

## Before and after (since 2026-11-29)

| Verdict | Before | After |
| --- | --- | --- |
| easy | 0 | 7 |
| partial | 5 | 38 |
| hard | 69 | 29 |
| can't port (license) | 26 | 26 |

Mods whose verdict changed:

- [Continuity](https://modrinth.com/mod/continuity): hard → partial
- [More Culling](https://modrinth.com/mod/moreculling): hard → partial
- [Zoomify (Zoom)](https://modrinth.com/mod/zoomify): hard → partial
- [Dynamic FPS](https://modrinth.com/mod/dynamic-fps): partial → hard
- [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks): partial → easy
- [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered): hard → partial
- [Melody](https://modrinth.com/mod/melody): hard → partial
- [BadOptimizations](https://modrinth.com/mod/badoptimizations): hard → partial
- [Language Reload](https://modrinth.com/mod/language-reload): hard → partial
- [Searchables](https://modrinth.com/mod/searchables): partial → easy
- [Controlling](https://modrinth.com/mod/controlling): hard → partial
- [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip): hard → partial
- [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next): hard → partial
- [AmbientSounds](https://modrinth.com/mod/ambientsounds): hard → partial
- [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions): hard → partial
- [libIPN](https://modrinth.com/mod/libipn): hard → partial
- [Visuality](https://modrinth.com/mod/visuality): hard → easy
- [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders): hard → partial
- [More Chat History](https://modrinth.com/mod/morechathistory): hard → easy
- [OptiGUI](https://modrinth.com/mod/optigui): hard → partial
- [Falling Leaves](https://modrinth.com/mod/fallingleaves): hard → partial
- [Puzzle](https://modrinth.com/mod/puzzle): hard → partial
- [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping): hard → partial
- [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks): hard → partial
- [Better Mount HUD](https://modrinth.com/mod/better-mount-hud): hard → easy
- [FastQuit](https://modrinth.com/mod/fastquit): hard → partial
- [Athena](https://modrinth.com/mod/athena-ctm): hard → partial
- [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation): hard → partial
- [Freecam](https://modrinth.com/mod/freecam): hard → partial
- [Particle Rain](https://modrinth.com/mod/particle-rain): hard → partial
- [Bobby](https://modrinth.com/mod/bobby): hard → partial
- [Particle Core](https://modrinth.com/mod/particle-core): hard → partial
- [Cut Through](https://modrinth.com/mod/cut-through): hard → partial
- [BetterGrassify](https://modrinth.com/mod/bettergrassify): hard → partial
- [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements): hard → partial
- [Main Menu Credits](https://modrinth.com/mod/main-menu-credits): hard → easy
- [InvMove](https://modrinth.com/mod/invmove): hard → partial
- [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier): hard → partial
- [ukulib](https://modrinth.com/mod/ukulib): hard → partial
- [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils): hard → easy
- [First-person Model](https://modrinth.com/mod/first-person-model): hard → partial
- [IMBlocker](https://modrinth.com/mod/imblocker-original): hard → partial

Unknown classes across all mods: 6653 before, 2285 after (4273 fewer).

## Unknown Minecraft, Fabric and NeoForge classes

In how many mods each one comes up, with its members used most.

| Class | Mods | Members used most |
| --- | --- | --- |
| `net.minecraft.world.level.Level` | 13 | `dimensionTypeRegistration` (5), `getLightEngine` (3), `getLevelData` (2), `palettedContainerFactory` (1), `getBlockTicks` (1), `getFluidTicks` (1) |
| `net.minecraft.client.renderer.state.level.LevelRenderState` | 10 | `entityRenderStates` (5), `skyRenderState` (4), `gameTime` (3), `<init>` (1), `blockEntityRenderStates` (1), `playerRenderState` (1) |
| `com.mojang.renderpearl.api.commands.CommandEncoder` | 9 | `clearColorAndDepthTextures` (4), `clearColorTexture` (4), `clearDepthTexture` (2), `copyTextureToBuffer` (2), `submit` (2), `copyTextureToTexture` (1) |
| `com.mojang.blaze3d.systems.RenderSystem` | 8 | `setShaderFog` (4), `getShaderFog` (3), `queueFencedTask` (2), `getCompiledPipelineNullable` (2), `tryGetDevice` (2), `getProjectionMatrixBuffer` (1) |
| `net.minecraft.client.renderer.rendertype.RenderType` | 8 | `hasBlending` (4), `isOutline` (4), `forceSolidModelPhase` (2), `format` (2), `outline` (2), `toString` (2) |
| `net.minecraft.client.renderer.texture.SpriteContents` | 8 | `<init>` (5), `UBO_SIZE` (2), `close` (2), `isAnimated` (2), `getUniqueFrames` (1), `isTransparent` (1) |
| `net.minecraft.client.renderer.texture.TextureHandle` | 8 | `textureView` (7), `sampler` (1) |
| `net.minecraft.client.core.registries.ClientRegistries` | 7 | `DEBUG_SCREEN_ENTRY` (5), `ENTITY_RENDERER` (1), `PARTICLE_PROVIDER` (1) |
| `net.minecraft.client.gui.GuiPipeline` | 7 | `DEFAULT` (5), `CROSSHAIR` (2), `pipeline` (1), `TEXT_HIGHLIGHT` (1) |
| `net.minecraft.client.gui.components.AbstractWidget` | 7 | `setTabOrderGroup` (3), `isHovered` (2), `playButtonClickSound` (1), `setRectangle` (1), `keyReleased` (1), `preeditUpdated` (1) |
| `net.minecraft.client.renderer.RenderPassLayouts` | 7 | `COLOR_DEPTH` (4), `COLOR_ONLY` (3), `DEPTH_ONLY` (1) |
| `net.minecraft.client.renderer.rendertype.RenderTypes` | 7 | `outline` (3), `text` (2), `endGateway` (2), `entitySolidZOffsetForward` (2), `armorCutoutNoCullGlint` (1), `beaconBeam` (1) |
| `net.minecraft.client.renderer.state.level.CameraRenderState` | 7 | `depthFar` (4), `fogData` (4), `hudFov` (4), `entityRenderState` (3), `isPanoramicMode` (3), `xRot` (3) |
| `net.minecraft.IdentifierException` | 6 |  |
| `net.minecraft.client.Camera` | 6 | `getFov` (2), `getFogType` (1), `isPanoramicMode` (1), `getCullFrustum` (1), `getCapturedFrustum` (1), `isInitialized` (1) |
| `net.minecraft.client.player.AbstractClientPlayer` | 6 | `isScoping` (2), `getInventory` (1), `isHolding` (1), `playSound` (1), `getOnPos` (1), `position` (1) |
| `net.minecraft.client.sounds.SoundManager` | 6 | `getSoundEvent` (2), `soundEngine` (1), `playDelayed` (1), `getChannelDebugString` (1), `updateCategoryVolume` (1), `reload` (1) |
| `net.minecraft.world.level.lighting.LevelLightEngine` | 6 | `getLayerListener` (3), `getRawBrightness` (1), `<init>` (1), `getMaxLightSection` (1), `getMinLightSection` (1), `lightOnInColumn` (1) |
| `com.mojang.blaze3d.systems.SamplerCache` | 5 | `getSampler` (4), `getRepeat` (3) |
| `net.minecraft.client.gui.components.debug.DebugGroup` | 5 |  |
| `net.minecraft.client.gui.components.debug.DebugGroup$Builder` | 5 | `build` (5), `titled` (4), `titleless` (1) |
| `net.minecraft.client.gui.components.debug.DebugScreenEntryStatus` | 5 | `IN_OVERLAY` (3), `NEVER` (2) |
| `net.minecraft.client.gui.components.tabs.TabManager` | 5 | `setTabArea` (3), `getCurrentTab` (3) |
| `net.minecraft.client.multiplayer.ClientPacketListener` | 5 | `searchTrees` (1), `shouldHandleMessage` (1), `getDebugQueryHandler` (1), `getLevel` (1), `getAdvancements` (1) |
| `net.minecraft.client.multiplayer.ServerData` | 5 | `isRealm` (5) |
| `net.minecraft.client.renderer.LevelRenderer` | 5 | `levelRenderState` (2), `sectionRenderDispatcher` (2), `isSectionCompiledAndVisible` (1), `viewArea` (1), `skyRenderer` (1), `endFrame` (1) |
| `net.minecraft.client.renderer.block.BlockAndTintGetter` | 5 | `EMPTY` (2), `getBiomeFabric` (2), `hasBiomes` (2), `cardinalLighting` (2), `getBlockTint` (2), `getBlockEntityRenderData` (1) |
| `net.minecraft.client.renderer.entity.EntityRenderDispatcher` | 5 | `camera` (2), `crosshairPickEntity` (1), `renderers` (1), `prepare` (1), `getPackedLightCoords` (1) |
| `net.minecraft.client.renderer.state.gui.GuiRenderState` | 5 | `addText` (2), `addGlyphToCurrentLayer` (2), `up` (2), `forEachItem` (1), `addBlitToCurrentLayer` (1), `addItem` (1) |
| `net.minecraft.client.renderer.texture.TextureAtlas` | 5 | `spriteFinder` (2), `LOCATION_PARTICLES` (2), `getTexture` (1), `location` (1), `LOCATION_ITEMS` (1), `missingSprite` (1) |
| `net.minecraft.client.resources.metadata.animation.AnimationMetadataSection` | 5 | `TYPE` (5), `calculateFrameSize` (3), `defaultFrameTime` (2), `frames` (2), `interpolatedFrames` (2), `<init>` (1) |
| `net.minecraft.client.resources.model.geometry.BakedQuad$MaterialInfo` | 5 | `<init>` (2), `isTinted` (2), `itemGlintRenderType` (1), `itemGlintSpecialRenderType` (1), `itemRenderType` (1), `lightEmission` (1) |
| `net.minecraft.core.SectionPos` | 5 | `getY` (3), `getX` (2), `getZ` (2), `sectionRelative` (2), `getZeroNode` (1) |
| `net.minecraft.server.level.ParticleStatus` | 5 | `MINIMAL` (5), `ALL` (1), `DECREASED` (1) |
| `net.minecraft.server.packs.resources.ResourceMetadata` | 5 | `getSection` (5), `getTypedSections` (1) |
| `com.mojang.blaze3d.pipeline.RenderTarget` | 4 | `hasDepth` (3), `destroyBuffers` (2), `<init>` (1), `createBuffers` (1), `resize` (1) |
| `com.mojang.blaze3d.resource.ResourceHandle` | 4 | `get` (3) |
| `com.mojang.blaze3d.vertex.PoseStack$Pose` | 4 | `transformNormal` (2), `translate` (1), `<init>` (1), `rotate` (1) |
| `com.mojang.renderpearl.api.device.DeviceLimits` | 4 | `maxTextureSize` (2), `minUniformOffsetAlignment` (1), `maxTextureSizeForFormat` (1) |
| `com.mojang.renderpearl.api.pipeline.BlendFactor` | 4 | `ONE` (4), `SRC_ALPHA` (4), `ONE_MINUS_SRC_ALPHA` (2), `ZERO` (2), `valueOf` (1), `DST_COLOR` (1) |
| `com.mojang.renderpearl.api.textures.AddressMode` | 4 | `CLAMP_TO_EDGE` (4), `REPEAT` (1) |
| `net.minecraft.client.gui.components.AbstractSliderButton` | 4 | `setValue` (1), `value` (1), `isFocused` (1), `onClick` (1), `onDrag` (1), `onRelease` (1) |
| `net.minecraft.client.gui.components.debug.DebugScreenEntries` | 4 | `register` (2), `PROFILES` (1), `THREE_DIMENSIONAL_CROSSHAIR` (1), `CHUNK_BORDERS` (1), `ENTITY_HITBOXES` (1) |
| `net.minecraft.client.gui.components.events.GuiEventListener` | 4 | `keyReleased` (2), `getCurrentFocusPath` (1), `nextFocusPath` (1), `getRectangle` (1) |
| `net.minecraft.client.gui.layouts.LayoutSettings` | 4 | `alignHorizontallyLeft` (2), `paddingHorizontal` (2), `paddingTop` (2), `paddingVertical` (2), `alignHorizontallyRight` (1), `alignVerticallyTop` (1) |
| `net.minecraft.client.gui.navigation.ScreenDirection` | 4 | `RIGHT` (4), `DOWN` (3), `LEFT` (3), `UP` (3), `ordinal` (3), `values` (3) |
| `net.minecraft.client.gui.screens.GenericMessageScreen` | 4 | `<init>` (2), `init` (1), `onClose` (1) |
| `net.minecraft.client.gui.screens.Overlay` | 4 | `<init>` (2), `isPausing` (1), `tick` (1) |
| `net.minecraft.client.renderer.PostChain` | 4 | `MAIN_TARGET_ID` (2), `addToFrame` (2), `process` (1), `passes` (1) |
| `net.minecraft.client.renderer.block.model.BlockModel` | 4 | `update` (1), `getClass` (1) |
| `net.minecraft.client.renderer.feature.ModelFeatureRenderer$Submit` | 4 | `model` (3), `state` (3), `lightCoords` (1), `sheetedDecalPose` (1), `uvMapping` (1) |
| `net.minecraft.client.renderer.fog.FogRenderer$FogMode` | 4 | `NONE` (3), `WORLD` (1) |
| `net.minecraft.client.renderer.texture.TextureContents` | 4 | `<init>` (3), `close` (3), `createMissing` (2), `image` (2), `load` (2), `blur` (1) |
| `net.minecraft.client.renderer.texture.TextureResources` | 4 | `<init>` (3), `texture` (3), `sampler` (2), `textureView` (2) |
| `net.minecraft.client.renderer.texture.atlas.SpriteSource` | 4 |  |
| `net.minecraft.client.resources.metadata.texture.TextureMetadataSection` | 4 | `TYPE` (3), `<init>` (1) |
| `net.minecraft.network.chat.Component` | 4 | `visitUnbounded` (2), `object` (1), `tryCollapseToString` (1), `keybind` (1) |
| `net.minecraft.resources.FileToIdConverter` | 4 | `<init>` (3), `idToFile` (3), `listMatchingResourceStacks` (2) |
| `net.minecraft.server.packs.VanillaPackResources` | 4 | `fullResources` (4) |
| `net.minecraft.util.StringDecomposer` | 4 | `iterateFormatted` (4), `iterate` (1) |

## Unknown mixin targets

| Target | Mods |
| --- | --- |
| `net.minecraft.client.renderer.LevelRenderer` | 5 |
| `net.minecraft.client.gui.components.AbstractWidget` | 4 |
| `net.minecraft.client.gui.components.debug.DebugScreenEntries#bootstrap` | 4 |
| `net.minecraft.client.particle.ParticleEngine` | 4 |
| `net.minecraft.client.renderer.entity.PaintingRenderer#submit` | 4 |
| `net.minecraft.client.renderer.feature.ModelFeatureRenderer#prepareModel` | 4 |
| `net.minecraft.world.item.Item` | 4 |
| `com.mojang.blaze3d.systems.RenderSystem#initBackendSystem` | 3 |
| `net.minecraft.client.gui.Gui` | 3 |
| `net.minecraft.client.particle.ParticleEngine#extract` | 3 |
| `net.minecraft.client.particle.QuadParticleGroup#extractRenderState` | 3 |
| `net.minecraft.client.renderer.LevelRenderer#executeOutline` | 3 |
| `net.minecraft.client.renderer.PostChain` | 3 |
| `net.minecraft.client.renderer.entity.EntityRenderDispatcher` | 3 |
| `net.minecraft.client.renderer.entity.player.AvatarRenderer#submitHand` | 3 |
| `net.minecraft.client.renderer.texture.SpriteContents` | 3 |
| `net.minecraft.client.renderer.texture.TextureAtlasSprite` | 3 |
| `com.mojang.blaze3d.platform.SDLEventHandler#handleMouseMotionEvent` | 2 |
| `com.mojang.blaze3d.platform.SDLEventHandler#handleTextEditingEvent` | 2 |
| `com.mojang.blaze3d.systems.RenderSystem` | 2 |
| `com.mojang.blaze3d.systems.RenderSystem#initRenderer` | 2 |
| `com.mojang.renderpearl.frontend.FrontendRenderPass#setPipeline` | 2 |
| `net.minecraft.client.entity.ClientMannequin` | 2 |
| `net.minecraft.client.gui.components.AbstractSelectionList#extractWidgetRenderState` | 2 |
| `net.minecraft.client.gui.render.GuiRenderer` | 2 |
| `net.minecraft.client.gui.screens.LoadingOverlay#extractProgressBar` | 2 |
| `net.minecraft.client.gui.screens.advancements.AdvancementWidget` | 2 |
| `net.minecraft.client.gui.screens.inventory.AbstractRecipeBookScreen` | 2 |
| `net.minecraft.client.gui.screens.multiplayer.JoinMultiplayerScreen` | 2 |
| `net.minecraft.client.gui.screens.options.OptionsSubScreen` | 2 |

## Library mods the ports would depend on

Packages of code from other mods and libraries (config libraries, APIs), by how many mods use them.

| Package | Mods |
| --- | --- |
| `net.caffeinemc.mods` | 10 |
| `me.shedaniel.clothconfig2` | 8 |
| `net.irisshaders.iris` | 8 |
| `me.fallenbreath.conditionalmixin` | 4 |
| `dev.isxander.yacl3` | 3 |
| `me.shedaniel.autoconfig` | 3 |
| `com.electronwill.nightconfig` | 2 |
| `com.seibel.distanthorizons` | 2 |
| `de.maxhenkel.voicechat` | 2 |
| `fuzs.puzzleslib.common` | 2 |
| `me.decce.ixeris` | 2 |
| `android.util` | 1 |
| `ca.stellardrift.confabricate` | 1 |
| `carpet` | 1 |
| `carpet.api.settings` | 1 |
| `carpet.settings` | 1 |
| `com.blamejared.searchables` | 1 |
| `com.ezzenix.emlib` | 1 |
| `com.github.luben` | 1 |
| `com.illusivesoulworks.spectrelib` | 1 |
| `com.moandjiezana.toml` | 1 |
| `com.moulberry.axiom` | 1 |
| `com.replaymod.replaystudio` | 1 |
| `com.terraformersmc.modmenu` | 1 |
| `com.zigythebird.playeranim` | 1 |
| `de.miraculixx.veinminer` | 1 |
| `dev.ftb.mods` | 1 |
| `dev.isxander.controlify` | 1 |
| `dev.isxander.sdl` | 1 |
| `dev.isxander.steam` | 1 |
| `dev.nyon.klf` | 1 |
| `dev.tr7zw.transition` | 1 |
| `dev.tr7zw.trender` | 1 |
| `dev.vfyjxf.phonin` | 1 |
| `eu.midnightdust.lib` | 1 |
| `eu.pb4.placeholders` | 1 |
| `fi.dy.masa` | 1 |
| `fuzs.forgeconfigapiport.fabric` | 1 |
| `fuzs.puzzleslib.fabric` | 1 |
| `hollowpoint.nexp.api` | 1 |

## Other mods they require

Mods the library doesn't map yet, by their id and how many mods can't run without them.

| Mod id | Mods |
| --- | --- |
| `sodium` | 4 |
| `puzzleslib` | 2 |
| `creativecore` | 1 |
| `entity_texture_features` | 1 |
| `fzzy_config` | 1 |
| `libipn` | 1 |
| `malilib` | 1 |
| `prickle` | 1 |
| `searchables` | 1 |
| `veinminer` | 1 |

## Mapped, but no Horizon API yet

| Library entry | Mods |
| --- | --- |
| `missing/render-system-get-device` | 18 |
| `missing/gpu-device-get-device-info` | 6 |
| `missing/data-fixers-add-fixers` | 2 |
| `missing/user-get-access-token` | 2 |
| `mixins/command-suggestions-list-extract-render-state` | 1 |
| `mixins/living-entity-renderer-get-model-tint` | 1 |

## Mods

| Mod | Downloads | Loader | Verdict | Unknown names |
| --- | --- | --- | --- | --- |
| [Sodium](https://modrinth.com/mod/sodium) | 268,886,243 |  | can't port (license) | 0 |
| [Iris Shaders](https://modrinth.com/mod/iris) | 205,187,359 | fabric | hard | 366 |
| [Entity Culling](https://modrinth.com/mod/entityculling) | 202,906,016 |  | can't port (license) | 0 |
| [Mod Menu](https://modrinth.com/mod/modmenu) | 171,773,327 | fabric | hard | 94 |
| [ImmediatelyFast](https://modrinth.com/mod/immediatelyfast) | 147,459,526 | fabric | hard | 73 |
| [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap) | 126,162,051 |  | can't port (license) | 0 |
| [[ETF] Entity Texture Features](https://modrinth.com/mod/entitytexturefeatures) | 118,073,252 | fabric | hard | 113 |
| [Sodium Extra](https://modrinth.com/mod/sodium-extra) | 114,178,582 | fabric | hard | 77 |
| [[EMF] Entity Model Features](https://modrinth.com/mod/entity-model-features) | 111,883,400 | fabric | hard | 95 |
| [Xaero's World Map](https://modrinth.com/mod/xaeros-world-map) | 110,943,806 |  | can't port (license) | 0 |
| [Not Enough Animations](https://modrinth.com/mod/not-enough-animations) | 99,208,795 |  | can't port (license) | 0 |
| [Reese's Sodium Options](https://modrinth.com/mod/reeses-sodium-options) | 93,510,310 | fabric | hard | 8 |
| [3D Skin Layers](https://modrinth.com/mod/3dskinlayers) | 89,257,574 |  | can't port (license) | 0 |
| [VeinMiner Hotkey](https://modrinth.com/mod/veinminer-client) | 87,655,684 | fabric | partial | 10 |
| [Continuity](https://modrinth.com/mod/continuity) | 83,986,353 | fabric | partial | 48 |
| [Geckolib](https://modrinth.com/mod/geckolib) | 82,684,543 | fabric | hard | 65 |
| [More Culling](https://modrinth.com/mod/moreculling) | 80,777,060 | fabric | partial | 78 |
| [Zoomify (Zoom)](https://modrinth.com/mod/zoomify) | 77,030,206 | fabric | partial | 26 |
| [Dynamic FPS](https://modrinth.com/mod/dynamic-fps) | 76,538,141 | fabric | hard | 14 |
| [FancyMenu](https://modrinth.com/mod/fancymenu) | 72,995,618 |  | can't port (license) | 0 |
| [Mouse Tweaks](https://modrinth.com/mod/mouse-tweaks) | 68,491,560 | fabric | easy | 4 |
| [LambDynamicLights - Dynamic Lights](https://modrinth.com/mod/lambdynamiclights) | 67,733,972 |  | can't port (license) | 0 |
| [Sound Physics Remastered](https://modrinth.com/mod/sound-physics-remastered) | 59,802,416 | fabric | partial | 20 |
| [CreativeCore](https://modrinth.com/mod/creativecore) | 58,508,695 | fabric | hard | 70 |
| [Chat Heads](https://modrinth.com/mod/chat-heads) | 55,733,847 | fabric | hard | 29 |
| [Melody](https://modrinth.com/mod/melody) | 55,712,073 | fabric | partial | 5 |
| [BadOptimizations](https://modrinth.com/mod/badoptimizations) | 51,727,395 | fabric | partial | 21 |
| [Essential Mod](https://modrinth.com/mod/essential) | 51,542,482 |  | can't port (license) | 0 |
| [Language Reload](https://modrinth.com/mod/language-reload) | 46,526,847 | fabric | partial | 29 |
| [Searchables](https://modrinth.com/mod/searchables) | 45,336,678 | fabric | easy | 0 |
| [Controlling](https://modrinth.com/mod/controlling) | 45,212,623 | fabric | partial | 8 |
| [Shulker Box Tooltip](https://modrinth.com/mod/shulkerboxtooltip) | 43,873,287 | fabric | partial | 54 |
| [Inventory Profiles Next](https://modrinth.com/mod/inventory-profiles-next) | 43,871,996 | fabric | partial | 41 |
| [AmbientSounds](https://modrinth.com/mod/ambientsounds) | 42,998,632 | fabric | partial | 12 |
| [Presence Footsteps](https://modrinth.com/mod/presence-footsteps) | 42,909,947 |  | can't port (license) | 0 |
| [Enchantment Descriptions](https://modrinth.com/mod/enchantment-descriptions) | 41,796,724 | fabric | partial | 0 |
| [MaLiLib](https://modrinth.com/mod/malilib) | 41,484,891 | fabric | hard | 190 |
| [libIPN](https://modrinth.com/mod/libipn) | 38,338,869 | fabric | partial | 48 |
| [BetterF3](https://modrinth.com/mod/betterf3) | 37,886,802 | fabric | hard | 41 |
| [Cherished Worlds](https://modrinth.com/mod/cherished-worlds) | 35,453,217 | fabric | hard | 32 |
| [Visuality](https://modrinth.com/mod/visuality) | 32,178,848 | fabric | easy | 9 |
| [Cubes Without Borders](https://modrinth.com/mod/cubes-without-borders) | 32,047,396 | fabric | partial | 8 |
| [More Chat History](https://modrinth.com/mod/morechathistory) | 31,764,677 | fabric | easy | 0 |
| [Euphoria Patches](https://modrinth.com/mod/euphoria-patches) | 31,424,141 | fabric | hard | 47 |
| [Remove Reloading Screen](https://modrinth.com/mod/rrls) | 30,147,219 | fabric | hard | 61 |
| [Litematica](https://modrinth.com/mod/litematica) | 29,851,741 | fabric | hard | 195 |
| [OptiGUI](https://modrinth.com/mod/optigui) | 29,211,059 | fabric | partial | 23 |
| [Falling Leaves](https://modrinth.com/mod/fallingleaves) | 29,152,818 | fabric | partial | 25 |
| [Better Advancements](https://modrinth.com/mod/better-advancements) | 28,948,847 |  | can't port (license) | 0 |
| [Puzzle](https://modrinth.com/mod/puzzle) | 28,641,961 | fabric | partial | 13 |
| [Fast IP Ping](https://modrinth.com/mod/fast-ip-ping) | 27,789,481 | fabric | partial | 1 |
| [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/mod/sodium-shadowy-path-blocks) | 27,280,379 | fabric | partial | 3 |
| [Controlify (Controller support)](https://modrinth.com/mod/controlify) | 26,891,962 | fabric | hard | 181 |
| [Better Mount HUD](https://modrinth.com/mod/better-mount-hud) | 26,810,660 | fabric | easy | 1 |
| [FastQuit](https://modrinth.com/mod/fastquit) | 26,437,777 | fabric | partial | 24 |
| [CustomSkinLoader](https://modrinth.com/mod/customskinloader) | 26,092,828 | fabric | hard | 7 |
| [Athena](https://modrinth.com/mod/athena-ctm) | 25,950,799 | fabric | partial | 44 |
| [Chat Animation [Smooth Chat]](https://modrinth.com/mod/chatanimation) | 25,833,115 | fabric | partial | 0 |
| [Capes](https://modrinth.com/mod/capes) | 25,679,595 | fabric | hard | 14 |
| [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/mod/yosbr) | 25,507,048 | fabric | hard | 0 |
| [Physics Mod](https://modrinth.com/mod/physicsmod) | 25,237,342 |  | can't port (license) | 0 |
| [Freecam](https://modrinth.com/mod/freecam) | 24,604,160 | fabric | partial | 20 |
| [Drippy Loading Screen](https://modrinth.com/mod/drippy-loading-screen) | 24,564,573 |  | can't port (license) | 0 |
| [Particle Rain](https://modrinth.com/mod/particle-rain) | 24,403,581 | fabric | partial | 40 |
| [Modern UI](https://modrinth.com/mod/modern-ui) | 23,668,822 | fabric | hard | 100 |
| [Crash Assistant](https://modrinth.com/mod/crash-assistant) | 23,441,222 |  | can't port (license) | 0 |
| [Dynamic Crosshair](https://modrinth.com/mod/dynamiccrosshair) | 23,028,762 | fabric | hard | 125 |
| [Bobby](https://modrinth.com/mod/bobby) | 22,782,731 | fabric | partial | 39 |
| [Sodium Options API](https://modrinth.com/mod/sodium-options-api) | 22,266,645 | fabric | partial | 0 |
| [Better Statistics Screen](https://modrinth.com/mod/better-stats) | 21,581,947 |  | can't port (license) | 0 |
| [Sodium Dynamic Lights](https://modrinth.com/mod/sodium-dynamic-lights) | 21,212,000 | fabric | partial | 16 |
| [Yeetus Experimentus](https://modrinth.com/mod/yeetus-experimentus) | 21,107,982 |  | can't port (license) | 0 |
| [Polytone](https://modrinth.com/mod/polytone) | 20,972,500 | fabric | hard | 241 |
| [Sounds](https://modrinth.com/mod/sound) | 20,857,771 |  | can't port (license) | 0 |
| [Particle Core](https://modrinth.com/mod/particle-core) | 20,708,168 | fabric | partial | 16 |
| [Ixeris](https://modrinth.com/mod/ixeris) | 20,464,329 | fabric | hard | 300 |
| [Fabrishot](https://modrinth.com/mod/fabrishot) | 20,449,777 | fabric | hard | 1 |
| [(Sodium) Chloride](https://modrinth.com/mod/chloride) | 20,217,832 |  | can't port (license) | 0 |
| [Default Options](https://modrinth.com/mod/default-options) | 20,193,114 |  | can't port (license) | 0 |
| [Wavey Capes](https://modrinth.com/mod/wavey-capes) | 20,186,111 |  | can't port (license) | 0 |
| [ReplayMod](https://modrinth.com/mod/replaymod) | 19,990,923 | fabric | hard | 158 |
| [Cut Through](https://modrinth.com/mod/cut-through) | 19,974,893 | fabric | partial | 0 |
| [BetterGrassify](https://modrinth.com/mod/bettergrassify) | 19,911,618 | fabric | partial | 19 |
| [Paginated Advancements & Custom Frames](https://modrinth.com/mod/paginatedadvancements) | 19,784,615 | neoforge | partial | 15 |
| [Prism](https://modrinth.com/mod/prism-lib) | 19,598,025 |  | can't port (license) | 0 |
| [Main Menu Credits](https://modrinth.com/mod/main-menu-credits) | 19,325,557 | fabric | easy | 1 |
| [Advancement Plaques](https://modrinth.com/mod/advancement-plaques) | 19,217,913 |  | can't port (license) | 0 |
| [I18nUpdateMod](https://modrinth.com/mod/i18nupdatemod) | 18,761,624 | fabric | hard | 1 |
| [Item Highlighter](https://modrinth.com/mod/item-highlighter) | 18,510,701 |  | can't port (license) | 0 |
| [InvMove](https://modrinth.com/mod/invmove) | 18,356,405 | fabric | partial | 30 |
| [Pick Up Notifier](https://modrinth.com/mod/pick-up-notifier) | 17,324,454 | fabric | partial | 10 |
| [Fusion (Connected Textures)](https://modrinth.com/mod/fusion-connected-textures) | 17,318,440 |  | can't port (license) | 0 |
| [Skyboxify](https://modrinth.com/mod/skyboxify) | 17,181,590 | fabric | hard | 8 |
| [JustEnoughCharacters](https://modrinth.com/mod/justenoughcharacters) | 16,932,488 | fabric | partial | 1 |
| [BisectHosting Server Integration Menu](https://modrinth.com/mod/bisect-mod) | 16,361,450 |  | can't port (license) | 0 |
| [ukulib](https://modrinth.com/mod/ukulib) | 16,347,935 | fabric | partial | 10 |
| [Durability Tooltip](https://modrinth.com/mod/durability-tooltip) | 15,908,117 |  | can't port (license) | 0 |
| [Gamma Utils (Fullbright)](https://modrinth.com/mod/gamma-utils) | 15,571,482 | fabric | easy | 6 |
| [First-person Model](https://modrinth.com/mod/first-person-model) | 15,528,089 | fabric | partial | 9 |
| [IMBlocker](https://modrinth.com/mod/imblocker-original) | 15,520,460 | fabric | partial | 21 |
