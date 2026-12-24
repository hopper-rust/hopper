"""Refreshes core/data/builds.toml, the Horizon builds a starter project can target, from what the
Horizon launcher keeps of each build's API (`%APPDATA%/horizon-launcher/native/sdk/<commit>`: the
build's facts in `sdk.json`, its hooks, traits and handle methods in `surface.json`).

    python scripts/update_builds.py <launcher native folder> [commit ...]

Without commits, every build in the folder is read. Horizon's API only grows from build to build,
so each build is written as the newest one minus what it lacks: the hooks (from core/data/hooks.txt),
and the host functions and handle methods (the ones Hopper's library and converter write) that the
build's API doesn't have. A name no build has is printed. core/data/hooks.txt itself comes from the
newest build (scripts/update_hooks.py). Also writes core/data/names.txt, every name the newest
build's API has, which scripts/check_library.py looks entries up in."""
import json
import pathlib
import sys

import sdk_names

root = pathlib.Path(__file__).resolve().parent.parent
native = pathlib.Path(sys.argv[1])
commits = sys.argv[2:] or sorted(p.name for p in (native / "sdk").iterdir() if (p / "surface.json").is_file())

hooks = [
    line.split("\t")[0]
    for line in (root / "core" / "data" / "hooks.txt").read_text(encoding="utf-8").splitlines()
    if line and not line.startswith("#")
]
used, handle_uses = sdk_names.used(root)
# A name only a `[sunrise]` table writes is no miss here.
shown, shown_uses = sdk_names.used(root, horizon=True)


def method_name(entry):
    return entry["id"].rsplit("::", 1)[-1]


builds = []
for commit in commits:
    facts = json.loads((native / "sdk" / commit / "sdk.json").read_text(encoding="utf-8"))
    surface = json.loads((native / "sdk" / commit / "surface.json").read_text(encoding="utf-8"))
    functions = {method_name(m) for t in surface["traits"] for m in t.get("methods", [])}
    functions |= {f["id"].split(":", 1)[1] for f in surface["functions"]}
    builds.append({
        "surface": surface,
        "horizon": facts["build"]["commit"],
        "date": facts["build"]["date"],
        "game": facts["build"]["game"],
        "mixins": facts["mixins"]["rev"],
        "hooks": {h["id"].split(":", 1)[1] for h in surface["hooks"]},
        "functions": functions,
        "handles": {tuple(h["id"].split(":", 1)[1].rsplit("::", 1)) for h in surface["handles"]},
    })

builds.sort(key=lambda b: (b["date"], len(b["handles"])))
newest = builds[-1]

# Each name a `lacks` list can hold, with how to tell whether a build has it.
checks = {n: (lambda b, n=n: n in b["hooks"]) for n in hooks}
unknown = []
for n in used - set(hooks):
    if n in newest["functions"]:
        checks[n] = lambda b, n=n: n in b["functions"]
    else:
        unknown.append(f"host.{n}")
# (The converter's own Rust has method calls of the same shape, like `host.as_ref()`.)
for written, candidates in handle_uses.items():
    found = sdk_names.resolve(candidates, newest["handles"])
    if not found:
        unknown.append(written)
    for kind, method in found:
        name = sdk_names.name_of(kind, method)
        if name in hooks:  # A hook has the name too: the method is listed by its path.
            name = f"{kind}::{method}"
        checks.setdefault(name, lambda b, key=(kind, method): key in b["handles"])

lines = [
    "# Horizon builds a starter project can target, oldest first; written by scripts/update_builds.py.",
    "# `lacks`: hooks, host functions and handle methods Hopper writes that this build doesn't have yet\n"
    "# (a method whose name a hook has too is listed as `PlayerRef::swap_hands`).",
    "# The last build is the newest: core/data/hooks.txt and sdk.toml come from it.",
]
for b in builds:
    lacks = sorted(n for n, has in checks.items() if has(newest) and not has(b))
    lines += ["", "[[build]]"]
    lines += [f'{k} = "{b[k]}"' for k in ("horizon", "date", "game", "mixins")]
    lines.append("lacks = [" + ", ".join(f'"{n}"' for n in lacks) + "]")
(root / "core" / "data" / "builds.toml").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
sdk_names.write_names(
    root / "core" / "data" / "names.txt", newest["surface"], f"Horizon SDK {newest['horizon']}", "update_builds.py")
unknown = sorted(u for u in unknown if u.removeprefix("host.") in shown or u in shown_uses)
if unknown:
    print(f"not found in {newest['horizon'][:7]}, so not tracked: {', '.join(unknown)}")
print(f"{len(builds)} builds, newest {newest['horizon'][:7]} ({newest['date']})")
