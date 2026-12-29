"""Refreshes core/data/builds.toml, the Horizon builds a starter project can target, from what the
Horizon launcher keeps of each build's API (`%APPDATA%/horizon-launcher/native/sdk/<commit>`: the
build's facts in `sdk.json`, its hooks, traits and handle methods in `surface.json`).

    python scripts/update_builds.py <launcher native folder> [commit ...]

Without commits, every build in the folder is read. Name only builds with
`sdk-<commit>` in Horizon's signed list (https://dl.playhorizon.dev/dist/releases.json, whose
`payload` is base64): `cargo horizon-mod` can't fetch the SDK of another one, so a starter project
for it can't be compiled. A release on Horizon's GitHub doesn't count. Horizon's API only grows from build to build,
so each build is written as the newest one minus what it lacks: the hooks (from core/data/hooks.txt),
and the functions, handle methods and types (the ones Hopper's library and converter write) that the
build's API doesn't have, and with the hooks that had another signature. A name no build has is printed. core/data/hooks.txt itself comes from the
newest build (scripts/update_hooks.py). Also writes core/data/names.txt, every name the newest
build's API has, which scripts/check_library.py looks entries up in."""
import json
import pathlib
import re
import sys

import sdk_names

root = pathlib.Path(__file__).resolve().parent.parent
native = pathlib.Path(sys.argv[1])
commits = sys.argv[2:] or sorted(p.name for p in (native / "sdk").iterdir() if (p / "surface.json").is_file())

# name -> its signature in the newest build, and its trait when that isn't `Hooks`.
hooks = {
    line.split("\t")[0]: line.split("\t")[1:]
    for line in (root / "core" / "data" / "hooks.txt").read_text(encoding="utf-8").splitlines()
    if line and not line.startswith("#")
}
used, handle_uses = sdk_names.used(root)
# A name only a `[sunrise]` table writes is no miss here.
shown, shown_uses = sdk_names.used(root, horizon=True)


def method_name(entry):
    return entry["id"].rsplit("::", 1)[-1]


def older(name, surface):
    """The signature of a hook in a build where it isn't the newest build's, else None."""
    signature, trait = (hooks[name] + ["Hooks"])[:2]
    method = f"method:{trait}::{name}"
    then = next((m["signature"] for t in surface["traits"] for m in t.get("methods", []) if m["id"] == method), None)
    if then is None:
        return None
    # The surface has `_` for each argument's name: take them from the newest build's.
    names = re.findall(r"(\w+): ", signature)
    then = sdk_names.signature(re.sub(r"\b_: ", lambda _: f"{names.pop(0)}: ", then).removeprefix("fn "))
    return then if then != signature else None


builds = []
for commit in commits:
    facts = json.loads((native / "sdk" / commit / "sdk.json").read_text(encoding="utf-8"))
    surface = json.loads((native / "sdk" / commit / "surface.json").read_text(encoding="utf-8"))
    functions = {method_name(m) for t in surface["traits"] for m in t.get("methods", [])}
    functions |= {f["id"].split(":", 1)[1] for f in surface["functions"]}
    builds.append({
        "surface": surface,
        "tops": sdk_names.tops(surface),
        "pairs": sdk_names.pairs(surface),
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

# Types, functions and their methods the library's answers and notes name. A single word must look like a
# name (`parse_snbt`, `ModHook`), as core/src/generate.rs reads it back.
for name in sdk_names.written(root) - set(checks):
    kind, _, method = name.partition("::")
    if not method and name in newest["tops"] and re.search(r"_|.[A-Z]", name):
        checks[name] = lambda b, n=name: n in b["tops"]
    elif method and kind in newest["tops"] and name in newest["pairs"] and not kind.endswith(("Ref", "Key", "Ticket")):
        checks[name] = lambda b, n=name: n in b["pairs"]

lines = [
    "# Horizon builds a starter project can target, oldest first; written by scripts/update_builds.py.",
    "# `lacks`: hooks, functions, handle methods and types Hopper writes that this build doesn't have yet\n"
    "# (a method whose name a hook has too is listed as `PlayerRef::swap_hands`).",
    "# `was`: the hooks whose signature was another one than core/data/hooks.txt has, with that one.",
    "# The last build is the newest: core/data/hooks.txt and sdk.toml come from it.",
]
for b in builds:
    lacks = sorted(n for n, has in checks.items() if has(newest) and not has(b))
    lines += ["", "[[build]]"]
    lines += [f'{k} = "{b[k]}"' for k in ("horizon", "date", "game", "mixins")]
    lines.append("lacks = [" + ", ".join(f'"{n}"' for n in lacks) + "]")
    was = {n: older(n, b["surface"]) for n in sorted(hooks) if b is not newest and n not in lacks}
    lines += ["[build.was]"] * any(was.values()) + [f'{n} = "{s}"' for n, s in was.items() if s]
(root / "core" / "data" / "builds.toml").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
sdk_names.write_names(
    root / "core" / "data" / "names.txt", newest["surface"], f"Horizon SDK {newest['horizon']}", "update_builds.py")
unknown = sorted(u for u in unknown if u.removeprefix("host.") in shown or u in shown_uses)
if unknown:
    print(f"not found in {newest['horizon'][:7]}, so not tracked: {', '.join(unknown)}")
print(f"{len(builds)} builds, newest {newest['horizon'][:7]} ({newest['date']})")
