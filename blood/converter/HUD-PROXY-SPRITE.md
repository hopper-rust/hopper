# Scoped HUD aliases and actual GUI atlas sprite primitives

This native Blood increment extends the existing bounded drawing bridge. It
does not change the pinned original Rust converter or its original Graphics
adapter templates.

## Source-supported behavior

- An explicitly imported `org.joml.Matrix3x2fStack` local initialized by the
  same scoped `graphics.pose()`, or a prior proved pose alias, names the one
  mutable Graphics bridge. Push, pop, rotate (radians), translate and two-axis
  scale preserve source order and stack depth; the original literal uniform
  scale is also retained. No independent matrix, escaped reference, reassignment,
  shadowed type or stack mutation outside its proved scope is inferred.
- Exact imported Minecraft, Window and Font local aliases resolve only known
  singleton/client/font/window getters. They do not manufacture independent
  game objects or renderer identities. The original adapter obtains width and
  GUI size using the same draw context. Pose arguments which themselves draw
  or ask for a size are staged in Java argument order before the mutable
  pose call.
- Original Hopper's `Writer::draw` explicitly returns `None` for
  `blitSprite`. This is an additional SDK-backed native improvement, **not**
  a claim that the old converter implemented sprites. Both pinned SDKs expose
  the actual atlas sprite primitive:
  - Horizon: `mod_api::GuiDraw::Sprite` with a logical sprite ID,
    destination, optional `[spriteW, spriteH, u, v]`, ARGB and blend;
  - Sunrise: `GuiCanvas::blit_sprite` with the same geometry and
    `GuiSpriteRegion::new([spriteW, spriteH], [u, v])`.
- Exactly imported `RenderPipelines.GUI_TEXTURED` and validated logical
  sprite IDs from literal Identifier factories or a same-owner static-final
  Identifier field are admitted. The four whole/partial, implicit/explicit
  tint overloads stage every numeric argument in Java order. Partial source
  and destination extents must be bounded positive literals, offsets
  nonnegative and within the declared logical sprite dimensions. Dynamic
  IDs, unknown pipelines, raw `textures/…png` file names in the sprite
  route, and unproved regions are declined. The existing texture `blit`
  route remains separate.

The Blood source-project generator adds a small target-specific implementation
of the reserved native sprite method only when generated native class/hook
code uses it. Thus projects using only original Graphics methods keep the
original template unchanged.

## Evidence

`hud-proxy-sprite-proof.json` records four native fixtures through the actual
standalone Blood converter and the published prior converter:

| Fixture | Prior methods | New methods | New statements |
| --- | ---: | ---: | ---: |
| Exact pose/client/window/font aliases | 0 | 1 | 12 |
| Balanced original drawing capture (second alias pose scope) | 1 | 2 | 22 |
| All four sprite overloads | 0 | 1 | 4 |
| Side-effecting pose and sprite arguments | 1 | 2 | 7 |

All four emit no TODO members. The raw original drawing capture remains
intentionally incomplete: one converted method, two TODO methods for its
unscoped pose mutation and raw-file sprite ID.

The first two fixtures also execute actual original Hopper's emitted Rust.
Their exact native/original adapter traces match on both targets, including
pose and clip state. Across all four native fixtures, the independent JVM
recording program and generated Rust agree on 20 draw records (five sprites)
per target, including operation order and active pose list. Both pinned
official SDK source crates typecheck all four native and both original
outputs (12 fixture/target combinations). Fourteen source refusal variants
keep the affected method entirely unconverted. Four new focused VM tests
and the 21 prior scope, scalar, texture and grouping VM tests pass.

The recording doubles observe arguments and active operation sequences, not
rendered pixels. No claim is made about whether a given sprite asset is
actually present, whether a resource pack removes it, the resulting
pixels, game loading or package admission. The original adapter also
retains its existing handling of SDK refusals.

Recreate the receipt from this repository using Blood 0.0.29, the original
Hopper executable, the published `507b170` native converter, a JDK, Rust,
and pinned SDK source checkouts:

```sh
python blood/converter/hud_proxy_sprite_proof.py \
  --blood /path/to/new/hopper-converter \
  --prior /path/to/507b170/hopper-converter \
  --rust-hopper /path/to/original/hopper \
  --rustc /path/to/rustc --java /path/to/java --cargo /path/to/cargo \
  --sdk-horizon /path/to/horizon --sdk-sunrise /path/to/sunrise
```

The checked SDK pins are Horizon
`b7fad5b4222906033b3a3621924169e9256b1eee` and Sunrise
`814d486a73389a36d02a4e5b1e04e43edd13a439`.
