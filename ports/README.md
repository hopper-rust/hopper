# Finished ports

Fabric and NeoForge mods someone has ported to Horizon, **tested in game** and released with
its source code: on the [Horizon registry](https://github.com/horizon-rust/horizon-mods), or anywhere
public (the Hopper team's own are in [hopper-rust/ports](https://github.com/hopper-rust/ports)). When someone checks one of
these mods, Hopper shows "Already ported" and points to the finished mod instead of
starting a new port.

One file per port, named after its registry id, or its mod id when it isn't on the registry: `ports/<id>.toml`. Add its icon as `ports/<id>.png` (a PNG of at most 256 KB, square, like the mod's own icon) and the page shows it.

```toml
[original]
modrinth = "showfps"          # the mod it replaces (its Modrinth slug), Fabric or NeoForge
name = "ShowFPS"              # optional: the original's name, as people know it
versions = ["1.4.0"]          # optional: the original's versions it covers

[horizon]
registry = "showfps"          # its id on the Horizon registry
name = "ShowFPS"              # optional: the port's name
version = "1.0.0"             # optional: the port's newest version
builds = "Nightly Dec 13 (7ec3f5b)"   # the Horizon build it's made for, with its commit

[info]
ported_by = "your-name"
tested = "2026-11-25"         # when you last tested it in game
notes = "Same features; the settings screen is Horizon-style."   # optional
```

Rules:

- It's published already: the PR adding it here links to it.
- **It doesn't have to be on the Horizon registry.** Instead of `registry`, give `download`, the https page its `.hmod` is downloaded from (a release), and `source`, its source code. The page then shows Download and Source buttons. A port on the registry may give them too, for people who'd rather download the `.hmod` themselves. Its source must be public and under the original's license, and the `.hmod` built from it: a native mod runs with the player's rights, and the registry's review doesn't check one that isn't there.

```toml
[horizon]
download = "https://github.com/hopper-rust/ports/releases/tag/logical_zoom-v1.0.0"
source = "https://github.com/hopper-rust/ports/tree/main/logical_zoom"
name = "Logical Zoom"
version = "1.0.0"
builds = "Nightly Dec 6 (11cd443)"
```

- It was tested in game; update `tested`, `version` and `builds` when you release it for a newer build. The page compares the commit in `builds` with the newest one Hopper knows, and shows "Latest Nightly" or "Older Nightly".
- It credits the original mod and keeps its license, like every Hopper port.
- A mod "inspired by" a closed-license mod can be listed too: say so in `notes`.
