"""Refreshes Hopper's Sunrise data from a Sunrise SDK release (`sdk-<commit>` in
sunrise-org/sunrise): its `sdk.json` and `surface.json`, and its `api-source.tar.xz` unpacked next to
them.

    python scripts/update_sunrise.py <folder with sdk.json, surface.json and the unpacked crates/>

Writes core/data/sunrise/hooks.txt, the hook signatures as Sunrise's `Hooks` trait declares
them (from crates/sunrise-mod-vocab/generated/mod_api_generated.rs, the same layout as
Horizon's), core/data/sunrise/names.txt, every name its API has (which scripts/check_library.py
looks entries up in), and core/data/sunrise/builds.toml, the SDK a starter project pins, with what it
`lacks`: the hooks and host functions Hopper writes (Horizon's hooks, and `host.x` / `draw.x` in
the library and converter) whose `fn` the SDK's source doesn't have."""
import json
import pathlib
import re
import sys

import sdk_names

root = pathlib.Path(__file__).resolve().parent.parent
sdk = pathlib.Path(sys.argv[1])
facts = json.loads((sdk / "sdk.json").read_text(encoding="utf-8"))
surface = json.loads((sdk / "surface.json").read_text(encoding="utf-8"))
crates = sdk / "crates"

# The hook signatures, as scripts/update_hooks.py reads Horizon's.
source = (crates / "sunrise-mod-vocab" / "generated" / "mod_api_generated.rs").read_text(encoding="utf-8")
body = source[source.index("pub trait Hooks"):]
signatures = {}
for m in re.finditer(r"^fn ([a-z_0-9]+)(\(&self[^{]*?)\s*\{", body, re.M):
    name, rest = m.group(1), m.group(2)
    if name not in ("subscribed", "listeners"):
        signatures[name] = " ".join(f"fn {name}{rest}".split())

# The methods the SDK's source defines on `&self` / `&mut self`: what `host.x(...)` and
# `draw.x(...)` need. A same-named function of another shape doesn't count (Sunrise's
# `consume_click` is `ModKeyMappingRef::consume_click(self, host)`, not a host method).
method = re.compile(r"\bfn\s+([a-z_][a-z0-9_]*)\s*(?:<[^>]*>)?\s*\(\s*&\s*(?:'\w+\s+)?(?:mut\s+)?self\b")
defined = set(signatures)
for path in crates.rglob("*.rs"):
    defined.update(method.findall(path.read_text(encoding="utf-8", errors="replace")))

horizon_hooks = [
    line.split("\t")[0]
    for line in (root / "core" / "data" / "hooks.txt").read_text(encoding="utf-8").splitlines()
    if line and not line.startswith("#")
]
used, handle_uses = sdk_names.used(root)
lacks = {n for n in set(horizon_hooks) | used if n not in (signatures if n in horizon_hooks else defined)}
# The handle methods: every `pub fn` of an `impl` block, generated or written on the type itself.
handles = set()
for path in crates.rglob("*.rs"):
    kind = None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        start = re.match(r"impl(?:<[^>]*>)?\s+(?:dyn\s+)?(?:\w+::)*(\w+)", line)
        if start:
            kind = start.group(1)
        elif line.startswith("}"):
            kind = None
        method = re.match(r"\s*pub (?:const |unsafe |async )?fn (\w+)", line)
        if method and kind:
            handles.add((kind, method.group(1)))
missing = []
for written, candidates in handle_uses.items():
    if not sdk_names.resolve(candidates, handles):
        missing.append(written)
        kind, method = candidates[0]
        if kind:
            name = sdk_names.name_of(kind, method)
            # A hook has the name too: the method is listed by its path.
            lacks.add(f"{kind}::{method}" if name in horizon_hooks or name in signatures else name)
if missing:
    print(f"not in this SDK: {', '.join(sorted(missing))}")
lacks = sorted(lacks)
# Horizon's client commands are `Command::new(...)` pushed in register_client_commands; an SDK
# whose event holds other values (Sunrise's `ClientCommandRegistration`) lacks that.
if not re.search(r"pub struct RegisterClientCommandsEvent[^}]*Vec\s*<\s*mod_api\s*::\s*Command\s*>", source):
    lacks.append("Command::new")

build = facts["build"]
out = root / "core" / "data" / "sunrise"
out.mkdir(parents=True, exist_ok=True)
header = f"# Hook signatures from Sunrise SDK {build['commit']}, written by scripts/update_sunrise.py.\n"
(out / "hooks.txt").write_text(header + "\n".join(f"{n}\t{s}" for n, s in sorted(signatures.items())) + "\n", encoding="utf-8", newline="\n")
sdk_names.write_names(out / "names.txt", surface, f"Sunrise SDK {build['commit']}", "update_sunrise.py")
q = json.dumps
toml = [
    "# The Sunrise SDK a starter project can target; written by scripts/update_sunrise.py.",
    "# `lacks`: hooks and host functions Hopper writes (for Horizon) that this SDK doesn't have.",
    "",
    "[[build]]",
    f"sunrise = {q(build['commit'])}",
    f"date = {q(build['date'])}",
    f"game = {q(build['game'])}",
    f"mixins = {q(facts['mixins']['rev'])}",
    "lacks = [" + ", ".join(q(n) for n in lacks) + "]",
    "",
]
(out / "builds.toml").write_text("\n".join(toml), encoding="utf-8", newline="\n")
print(f"{len(signatures)} hooks, {len(lacks)} names Sunrise lacks -> {out}")
