# Finished ports

Fabric and NeoForge mods someone has ported to Horizon, **tested in game** and published on the
[Horizon registry](https://github.com/horizon-rust/horizon-mods). When someone checks one of
these mods, Hopper shows "Already ported" and points to the finished mod instead of
starting a new port.

One file per port, named after its registry id: `ports/<registry-id>.toml`. Add its icon as `ports/<registry-id>.png` (a PNG of at most 256 KB, square, like the mod's own icon) and the page shows it.

```toml
[original]
modrinth = "showfps"          # the mod it replaces (its Modrinth slug), Fabric or NeoForge
name = "ShowFPS"              # optional: the original's name, as people know it
versions = ["1.4.0"]          # optional: the original's versions it covers

[horizon]
registry = "showfps"          # its id on the Horizon registry
name = "ShowFPS"              # optional: the port's name
builds = "Nov 22+"            # the Horizon builds it works on, in words

[info]
ported_by = "your-name"
tested = "2026-11-25"         # when you last tested it in game
notes = "Same features; the settings screen is Horizon-style."   # optional
```

Rules:

- The port is on the registry already: the PR adding it here links to it.
- It was tested in game; update `tested` and `builds` when you test it on a newer build.
- It credits the original mod and keeps its license, like every Hopper port.
- A mod "inspired by" a closed-license mod can be listed too: say so in `notes`.
