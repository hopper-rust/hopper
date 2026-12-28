# The library

One TOML file per mapping. The folder says what kind of thing it maps:

| Folder | What goes there |
| --- | --- |
| `events/` | Fabric API and NeoForge events → Horizon hooks |
| `mixins/` | common mixin targets → Horizon hooks |
| `keys/` | key bindings |
| `config/` | config screens (Cloth Config, YACL, ModMenu) → Horizon settings |
| `draw/` | drawing and other client calls → Horizon host functions |
| `types/` | basic Minecraft types (text, ids, positions) → mod API types or plain Rust |
| `gui/` | buttons, text boxes and other screen widgets |
| `missing/` | things Horizon has no API for yet |
| `generated/` | written by `scripts/generate_library.py` from the SDKs: don't edit by hand |

Name the file after the Fabric side, in kebab case: `events/hud-render-callback.toml`. NeoForge entries start with `neoforge-`: `events/neoforge-client-tick-post.toml`. Minecraft's own classes are the same on both loaders since 26.1, so they need one entry, not one per loader.

## Which entry answers

An entry for one member answers before one for its whole class. A mixin changes a method, so only an
entry that names that method answers for it: an entry for the class doesn't, unless it says `missing`.

## Generated entries

Most entries in `generated/` come from what Horizon's and Sunrise's SDKs say about themselves: each hook names the NeoForge event it matches, and many host functions cite the Minecraft method they stand for. `scripts/generate_library.py` turns those into entries, keeping only names it finds in the real Minecraft 26.x client jar or NeoForge's source, and only when the function is named after the method (a description that mentions a method in passing is no mapping). It only writes what the SDK says outright: a method no Horizon function cites gets no entry, since not mentioning it is no proof Horizon can't do it. Their notes are the SDK's own first sentence.

A hand-written entry always wins: the generator skips any name the rest of the library already maps. To improve a generated entry, write it by hand in the right folder; the next run drops the generated one.

## Entry format

```toml
# What the mod uses, on the Fabric side.
[from]
loader = "fabric"
class = "net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback"
member = "EVENT"            # field or method; leave out for the whole class
# For Minecraft classes, the Yarn names older mods use (optional), member after #.
# aliases = ["net.minecraft.client.gui.DrawContext#fill"]

# What it becomes on Horizon. Exactly one of: hook, host, api, rust, missing.
[to]
hook = "render_gui_post"
# host = "draw.fill"
# missing = "https://github.com/horizon-rust/horizon/issues/..."   # the API request, or "unrequested"

[info]
status = "direct"           # direct | partial | missing
notes = "Draw with event.draw; draw.size() is the GUI size."
since_api = "0.2"           # the Horizon mod API version this was checked on
# The line of a real Horizon mod that uses it, at a fixed commit (optional).
seen_in = ["https://github.com/selfmonoraque5/earshot/blob/b0e8b29.../src/lib.rs#L72"]
```

### Fields

- `from.loader`: `fabric` or `neoforge`: where the name comes from. Entries for Minecraft's own classes say `fabric`, and answer for NeoForge mods too.
- NeoForge events are nested classes: write them with `$`, like `net.neoforged.neoforge.client.event.ClientTickEvent$Post`. Check names against [NeoForge's source](https://github.com/neoforged/NeoForge) for the Minecraft version (`src/client/java/net/neoforged/neoforge/client/event/`).
- `from.class`: the fully qualified class name. For Minecraft classes, use the **Mojang name** (mods for 26.1 and later ship with these). Put the older Yarn names in `aliases`, as `Class` or `Class#member`.
- `from.member`: the field or method, without arguments. Leave it out when the whole class maps.
- `to`: exactly one of
  - `hook`: a Horizon hook name, as in the mod API's `hooks/` folder.
  - `host`: a Horizon host function or draw call, like `draw.fill` or `host.send_chat`.
  - `api`: a mod API type or function that isn't a host call, like `mod_api::Text::literal`.
  - `rust`: plain Rust, when nothing from Horizon is needed, like `f32::clamp`.
  - `missing`: a link to the request for that API, or `"unrequested"` when nobody has asked yet. Use this when Horizon has nothing for it.
- `info.status`:
  - `direct`: same idea, a port only changes names.
  - `partial`: it maps, but something works differently. Say what in `notes`.
  - `missing`: no Horizon API. `to.missing` must be set. Unless it's `minor`, also add a few plain words for it to `CANT` in `server/static/index.html` ("show toasts"), so a result can say what is in the way.
- `info.minor`: optional, only with `missing` (on Horizon, or only on Sunrise). `true` when a port does the same job with it left out, like the mouse cursor's shape. Any other missing API makes the verdict *hard*; a minor one leaves it at *partial* at best. Don't use it for a lost feature, like a button that would do nothing.
- `info.notes`: what a porter needs to know, in a sentence or two.
- `info.since_api`: the mod API version you checked it on.
- `info.seen_in`: optional, the line of a public Horizon mod that uses what `[to]` names. Open the file on GitHub, press `y` to get the address of that exact version, and click the line's number. The site shows these as "Used in a real mod", so `python scripts/check_library.py --links` opens every link and checks that the line has the name.

### Sunrise

Sunrise is a fork of Horizon, and most entries read the same on both: a Sunrise project shows the same note with "Horizon" changed to "Sunrise", so write notes that are true of both where you can. Where Sunrise does it another way, add a `[sunrise]` table:

- `notes`: what to read on Sunrise instead of `info.notes`,
- at most one of `hook`, `host`, `api` or `rust`: what it becomes on Sunrise (leave them out to keep `[to]`),
- `status`: only when it differs on Sunrise, like an API Sunrise has and Horizon lacks.

Sunrise projects use the table, and Horizon projects ignore it. Every entry was checked against Sunrise's SDK (`sdk-ba1f24e`).

```toml
[sunrise]
host = "host.mod_key_mapping"
notes = "host.mod_key_mapping(mod_id, key_id) gives the key mapping; call .consume_click(host) on it in client_tick_post."
```

`check_library.py` checks that a `[sunrise]` hook is one of Sunrise's (`core/data/sunrise/hooks.txt`), and that an entry has a `[sunrise]` table when Sunrise lacks what it maps to or a hook its `notes` name. It also looks up every `host` and `api` in the names each SDK has (`core/data/names.txt` and `core/data/sunrise/names.txt`). It only proves that a name exists, and it doesn't read the names in `notes`: check those, and what a function does, against its mod API (`sunrise-mod-vocab` in the SDK's `api-source.tar.xz`), or [Sunrise's modding book](https://playsunrise.net/docs/).

Entries are checked against [`schema/entry.schema.json`](../schema/entry.schema.json) on every push and pull request. Run the same check locally with `pip install jsonschema` and `python scripts/check_library.py`.
