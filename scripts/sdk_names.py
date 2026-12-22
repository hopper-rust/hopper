"""The names the library and the converter write, for update_builds.py and update_sunrise.py.

A host function is written `host.x` / `draw.x`. A handle's method is written `LevelRef::is_village`
or `level.is_village(host, ...)`, and is kept in a `lacks` list as the host function behind it is
named, `level_is_village` (as core/src/generate.rs reads it back)."""
import re

HOST = re.compile(r"\b(?:host|draw)\.([a-z_][a-z0-9_]*)\b")
PATH = re.compile(r"\b([A-Z]\w*(?:Ref|Key|Ticket))::([a-z_][a-z0-9_]*)")
ON_VALUE = re.compile(r"\b([a-z_]+)(?:\(\))?\.([a-z_][a-z0-9_]*)\(host\b")
SUNRISE = re.compile(r"^\[sunrise\]$.*?(?=^\[|\Z)", re.M | re.S)
# The handle types a variable of that name can be in the notes.
RECEIVERS = {
    "be": ["BlockEntityRef"], "chunk": ["ChunkRef"], "entity": ["EntityRef", "BlockEntityRef"],
    "item": ["ItemEntityRef"], "level": ["LevelRef"], "living": ["LivingRef"], "menu": ["MenuRef"],
    "merchant": ["MerchantRef"], "mob": ["MobRef"], "player": ["PlayerRef"], "sound": ["SoundRef"],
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


def resolve(candidates, known):
    """The candidates a set of (type, method) has; a `None` type stands for any."""
    out = []
    for kind, method in candidates:
        out += [(k, m) for k, m in known if m == method and kind in (None, k)]
    return out
