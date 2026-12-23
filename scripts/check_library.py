"""Checks every library entry: valid TOML, matches the schema, a kebab-case
file name, a hook the Horizon SDK has (and the Sunrise SDK, for a [sunrise] hook), a [sunrise] answer where
Sunrise lacks the hook an entry maps to or names in its notes, and no two entries mapping the same
Fabric or NeoForge thing the same way."""
import json
import pathlib
import re
import sys
import tomllib

from jsonschema import Draft202012Validator

root = pathlib.Path(__file__).resolve().parent.parent
validator = Draft202012Validator(json.loads((root / "schema" / "entry.schema.json").read_text(encoding="utf-8")))
def hook_names(path):
    return {line.split("\t")[0] for line in path.read_text(encoding="utf-8").splitlines() if line and not line.startswith("#")}


hooks = hook_names(root / "core" / "data" / "hooks.txt")
sunrise_hooks = hook_names(root / "core" / "data" / "sunrise" / "hooks.txt")
# Only names with an underscore: a hook like `screen` or `zoom` is also a plain word in the notes.
horizon_only = {h for h in hooks - sunrise_hooks if "_" in h}
seen = {}
errors = []
files = sorted((root / "library").rglob("*.toml"))
for path in files:
    name = path.relative_to(root).as_posix()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.toml", path.name):
        errors.append(f"{name}: file names are kebab-case")
    try:
        entry = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as e:
        errors.append(f"{name}: not valid TOML: {e}")
        continue
    for err in validator.iter_errors(entry):
        where = "/".join(str(p) for p in err.absolute_path) or "(top)"
        errors.append(f"{name}: {where}: {err.message}")
    hook = entry.get("to", {}).get("hook")
    if hook and hook not in hooks:
        errors.append(f"{name}: no hook {hook} in core/data/hooks.txt (the Horizon SDK's hooks)")
    sunrise = entry.get("sunrise", {})
    sunrise_hook = sunrise.get("hook")
    if sunrise_hook and sunrise_hook not in sunrise_hooks:
        errors.append(f"{name}: no hook {sunrise_hook} in core/data/sunrise/hooks.txt (the Sunrise SDK's hooks)")
    if hook in hooks - sunrise_hooks and not sunrise.keys() & {"hook", "host", "api", "status"}:
        errors.append(f"{name}: Sunrise has no hook {hook}: add a [sunrise] table with what it becomes there, or its status")
    if "notes" not in sunrise:
        for word in sorted(horizon_only.intersection(re.findall(r"\w+", entry.get("info", {}).get("notes", "")))):
            errors.append(f"{name}: the notes name {word}, a hook Sunrise doesn't have: add a [sunrise] table with its own notes")
    key = (entry.get("from", {}).get("class"), entry.get("from", {}).get("member"), json.dumps(entry.get("to"), sort_keys=True))
    if key in seen:
        errors.append(f"{name}: same mapping as {seen[key]}")
    seen[key] = name

for e in errors:
    print(e)
print(f"{len(files)} entries, {len(errors)} problems")
sys.exit(1 if errors else 0)
