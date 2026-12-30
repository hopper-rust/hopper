"""The names the library and the converter write, for update_builds.py and update_sunrise.py, and
the names each SDK has (names.txt), for check_library.py.

A host function is written `host.x` / `draw.x`. A handle's method is written `LevelRef::is_village`
or `level.is_village(host, ...)`, and is kept in a `lacks` list as the host function behind it is
named, `level_is_village` (as core/src/generate.rs reads it back)."""
import re

HOST = re.compile(r"\b(?:host|draw)\.([a-z_][a-z0-9_]*)\b")
PATH = re.compile(r"\b([A-Z]\w*(?:Ref|Key|Ticket))::([a-z_][a-z0-9_]*)")
ON_VALUE = re.compile(r"\b([a-z_]+)(?:\(\))?\.([a-z_][a-z0-9_]*)\(host\b")
# The registrar, a goal's context and the client's session, as the notes call them (core/src/generate.rs
# reads them the same way).
VALUES = {"r": "Registrar", "cx": "GoalContext", "client_session()": "ClientSession"}
ON_VALUES = re.compile(r"((?<![\w.])(?:r|cx)|\bclient_session\(\))\.([a-z_][a-z0-9_]*)")
SUNRISE = re.compile(r"^\[sunrise\]$.*?(?=^\[|\Z)", re.M | re.S)
# The handle types a variable of that name can be in the notes.
RECEIVERS = {
    "be": ["BlockEntityRef"], "chunk": ["ChunkRef"], "entity": ["EntityRef", "BlockEntityRef"],
    "item": ["ItemEntityRef"], "level": ["LevelRef"], "living": ["LivingRef"], "menu": ["MenuRef"],
    "merchant": ["MerchantRef"], "mob": ["MobRef"], "player": ["PlayerRef"], "sound": ["SoundRef"],
    "team": ["TeamRef"],
}


def name_of(kind, method):
    """`("LevelRef", "is_village")` -> `level_is_village`."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", kind.removesuffix("Ref")).lower() + "_" + method


def used(root, horizon=False):
    """Host function names, and handle methods as the types that could be meant: each entry of the
    second is (what was written, [(type, method), ...]). With `horizon`, the `[sunrise]` tables are
    left out."""
    hosts, handles = set(), {}
    for path in [*(root / "library").rglob("*.toml"), *(root / "core" / "src").rglob("*.rs")]:
        text = path.read_text(encoding="utf-8")
        hosts.update(n for n in HOST.findall(text) if len(n) > 1)
        if horizon:
            text = SUNRISE.sub("", text)
        if path.suffix != ".toml":
            continue
        for kind, method in PATH.findall(text):
            handles[f"{kind}::{method}"] = [(kind, method)]
        for value, method in ON_VALUE.findall(text):
            if value not in ("host", "draw"):
                kinds = RECEIVERS.get(value)
                handles[f"{value}.{method}"] = [(k, method) for k in kinds] if kinds else [(None, method)]
    return hosts, handles


def written(root):
    """What the library's Horizon answers and notes may name besides `used`: every path in them, and its parts."""
    out = set()
    for path in (root / "library").rglob("*.toml"):
        text = SUNRISE.sub("", path.read_text(encoding="utf-8")).partition("[to]")[2]
        for name in re.findall(r"[A-Za-z_]\w*(?:::\w+)*", text):
            parts = name.split("::")
            out.update(parts)
            out.update(map("::".join, zip(parts, parts[1:])))
        out.update(f"{VALUES[value]}::{method}" for value, method in ON_VALUES.findall(text))
    return out


def tops(surface):
    """The names of an SDK's types, traits, functions and macros, without their modules."""
    return {i["id"].split(":", 1)[1].rsplit("::", 1)[-1]
            for kind in ("types", "traits", "functions", "macros") for i in surface[kind]}


def pairs(surface):
    """`Type::method`, as the last two parts of every name of an SDK. The registrar is many traits, called as
    one: each of their methods is a `Registrar::` too."""
    out = {"::".join(n.partition(" -> ")[0].split("::")[-2:]) for n in surface_names(surface) if "::" in n}
    return out | {"Registrar::" + n.partition("::")[2] for n in out if n.partition("::")[0].endswith("Registrar")}


def resolve(candidates, known):
    """The candidates a set of (type, method) has; a `None` type stands for any."""
    out = []
    for kind, method in candidates:
        out += [(k, m) for k, m in known if m == method and kind in (None, k)]
    return out


def surface_names(surface):
    """Every name of an SDK's `surface.json` a mod can write, for a names.txt: types, their fields and enum variants,
    handle methods and constants, functions, macros, traits and their methods. A method that hands
    out another trait says which, `prelude::ServicesServerHost::commands -> Commands`. The hooks
    are left out: hooks.txt has them."""
    out = set()

    def public(item):
        """The paths a mod writes the item with, without its second one in the prelude."""
        path = item["id"].split(":", 1)[1]
        paths = item.get("paths") or [path]
        return [p for p in paths if not p.startswith("prelude::")] or paths

    types = {t["id"].split(":", 1)[1]: public(t) for t in surface["types"]}
    for item in surface["types"]:
        for path in public(item):
            out.add(path)
            out.update(f"{path}::{v['id'].rsplit('.', 1)[1]}" for v in [*item.get("variants", []), *item.get("fields", [])])
    for item in surface["handles"]:
        kind, method = item["id"].split(":", 1)[1].rsplit("::", 1)
        out.update(f"{path}::{method}" for path in types.get(kind, [kind]))
    for item in [*surface["functions"], *surface["macros"]]:
        out.update(public(item))
    for item in surface["traits"]:
        for path in public(item):
            out.add(path)
            for method in item.get("methods", []) if path != "Hooks" else []:
                gives = re.search(r"-> .*?\bdyn ([\w:]+)", method.get("signature", ""))
                name = f"{path}::{method['id'].rsplit('::', 1)[1]}"
                out.add(f"{name} -> {gives.group(1)}" if gives else name)
    return out


def write_names(path, surface, sdk, script):
    """Writes `surface`'s names to a names.txt."""
    names = sorted(surface_names(surface))
    header = f"# The names a mod can write with {sdk} (hooks are in hooks.txt), written by scripts/{script}.\n"
    path.write_text(header + "\n".join(names) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(names)} names -> {path}")


# What an entry's `api` or `host` may be that isn't in an SDK's list of names.
PLAIN = {
    "char", "log::info!", "[i32; 3]", "#[listener(priority = N)]", "assets/<mod id>/sounds.json",
    # surface.json has no constants outside types: these three keys are in both SDKs' sources.
    "mod_api::ENERGY", "mod_api::FLUIDS", "mod_api::ITEMS",
}
# The same, on Sunrise only: its module of tag constants.
SUNRISE_PLAIN = PLAIN | {"mod_api::tags::c"}
# The traits a mod calls through as one: `host.x` is a method of any of the first's.
UNIONS = {
    "host": lambda kind: kind.endswith("Host") or kind.startswith("Host"),
    "draw": lambda kind: kind.endswith("DrawContext"),
    "Registrar": lambda kind: kind.endswith("Registrar"),
    "Host": lambda kind: kind.endswith("Host") and not kind.endswith(("ServerHost", "ClientHost")),
    "ServerHost": lambda kind: kind.endswith("Host") and not kind.endswith("ClientHost"),
    "ClientHost": lambda kind: kind.endswith("Host") and not kind.endswith("ServerHost"),
}


class Names:
    """A names.txt, to look up what library entries map to, and what an entry may say besides."""

    def __init__(self, path, plain=PLAIN):
        self.all, self.gives, self.plain = set(), {}, plain
        for line in path.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#"):
                name, _, trait = line.partition(" -> ")
                self.all.add(name)
                if trait:
                    self.gives[name] = trait
        # Every name by its ends: `LevelRef::is_village` and `is_village` both find it.
        self.ends = {}
        for name in self.all:
            parts = name.split("::")
            for i in range(len(parts)):
                self.ends.setdefault("::".join(parts[i:]), set()).add(name)

    def called_on(self, value, method):
        """The names `value.method` can be, for `host`, `draw`, `Registrar` or a handle's name."""
        fits = UNIONS.get(value, lambda kind: kind in RECEIVERS.get(value, [value]))
        return {n for n in self.ends.get(method, ()) if "::" in n and fits(n.split("::")[-2])}

    def has(self, word):
        """Whether a type or path is one: whole after `mod_api::`, else it may be a path's end."""
        path = word.removeprefix("mod_api::")
        kind, _, method = path.rpartition("::")
        if kind in UNIONS:
            return bool(self.called_on(kind, method))
        # A module of functions, like `block::fluid_util`, is named by what is in it.
        return path in self.all or any(n.startswith(path + "::") for n in self.all) or (path == word and word in self.ends)

    def unknown(self, text):
        """The names in an entry's `api` or `host` that the SDK doesn't have."""
        if text in self.plain:
            return []
        out = []
        # `host.setting_bool / setting_f64`: the later names are called on the same value.
        value = None
        for part in re.sub(r'"[^"]*"', "", text).split(" / "):
            call = re.fullmatch(r"(?:(\w+)\.)?([a-z_]\w*)(?:\(\)\.([a-z_]\w*))?", part)
            if call and (call.group(1) or value):
                value = call.group(1) or value
                found = self.called_on(value, call.group(2))
                if call.group(3):
                    found = {n for f in found if f in self.gives
                             for n in self.called_on(self.gives[f].split("::")[-1], call.group(3))}
                if not found:
                    out.append(part)
                continue
            if re.search(r"\w\.\w", part):  # `value.name`, but not a call's name.
                out.append(part)
                continue
            # Paths and types, also inside `Vec<...>`, `#[...]` or a few words.
            words = re.findall(r"(?:\w+::)+\w+|\b[A-Z]\w*", part)
            out += [w for w in words if w not in ("Vec", "Option") and not self.has(w)]
            if not words and " " not in part and part not in self.ends:
                out.append(part)
        return out


def signatures(source):
    """The hooks in an SDK's `mod_api_generated.rs`: name -> its signature, then for a method of a
    part (`BlockPart`, the code of one block) a tab and that trait. Such a method isn't in `Hooks`:
    a mod writes it in an `impl` of its own. A name in both is the one in `Hooks`."""
    out = {}
    trait = None
    for m in re.finditer(r"^pub trait (\w+)|^(?:impl|pub struct)\b|^fn ([a-z_0-9]+)(\(&self[^{]*?)\s*\{", source, re.M):
        if m.group(2) is None:
            trait = m.group(1)
            continue
        name = m.group(2)
        if name in ("subscribed", "listeners") or name in out and trait != "Hooks":
            continue
        if trait == "Hooks":
            out[name] = signature(name + m.group(3))
        elif trait and trait.endswith("Part"):
            out[name] = f"{signature(name + m.group(3))}\t{trait}"
    return out


def signature(text):
    """A signature as a mod writes it: `-> Option < mod_api :: PathType >` is `-> Option<PathType>`,
    with the type from `use mod_api::...`."""
    text = re.sub(r"(?:\b[a-z_]\w*\s*::\s*)+", "", " ".join(f"fn {text}".split()))
    takes, arrow, gives = text.partition(" -> ")
    gives = re.sub(r"\s*([<>;,])\s*", r"\1", gives)
    return takes + arrow + re.sub(r"([;,])", r"\1 ", gives)
