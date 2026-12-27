"""Checks every library entry: valid TOML, matches the schema, a kebab-case
file name, a hook, host function and API type the Horizon SDK has (and the Sunrise SDK, for what the entry
becomes on Sunrise), a [sunrise] answer where
Sunrise lacks the hook an entry maps to or names in its notes, and no two entries mapping the same
Fabric or NeoForge thing the same way.

With `--links`, also opens every `seen_in` link and checks that the line uses what the entry names.
That needs the internet, so GitHub's check of a pull request doesn't do it."""
import json
import pathlib
import re
import sys
import tomllib
import urllib.request

from jsonschema import Draft202012Validator

import sdk_names

root = pathlib.Path(__file__).resolve().parent.parent
validator = Draft202012Validator(json.loads((root / "schema" / "entry.schema.json").read_text(encoding="utf-8")))
def hook_names(path):
    return {line.split("\t")[0] for line in path.read_text(encoding="utf-8").splitlines() if line and not line.startswith("#")}


hooks = hook_names(root / "core" / "data" / "hooks.txt")
sunrise_hooks = hook_names(root / "core" / "data" / "sunrise" / "hooks.txt")
# Each game's name, list of names, and how `#[mod_api::horizon_mod]` reads there (`Target::words` in core/src/builds.rs).
horizon_names = ("Horizon", "core/data/names.txt", sdk_names.Names(root / "core" / "data" / "names.txt"))
sunrise_names = ("Sunrise", "core/data/sunrise/names.txt", sdk_names.Names(root / "core" / "data" / "sunrise" / "names.txt", sdk_names.SUNRISE_PLAIN))


def unknown_names(table, game):
    """What's wrong with a table's `host` and `api` on a game."""
    title, file, names = game
    for field in ("host", "api"):
        text = table.get(field)
        if isinstance(text, str):
            if game is sunrise_names:
                text = text.replace("mod_api::horizon_mod", "mod_api::sunrise_mod")
            for word in names.unknown(text):
                yield f"{field} {word} isn't in {file} (the names the {title} SDK has)"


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
    errors += [f"{name}: {e}" for e in unknown_names(entry.get("to", {}), horizon_names)]
    errors += [f"{name}: [sunrise] {e}" for e in unknown_names(sunrise, sunrise_names)]
    # What `[to]` says is shown on Sunrise too, unless the entry says something else for it (`Entry::on`).
    if not sunrise.keys() & {"hook", "host", "api", "rust"} and sunrise.get("status", entry.get("info", {}).get("status")) != "missing":
        errors += [f"{name}: {e}: add a [sunrise] table with what it becomes there"
                   for e in unknown_names(entry.get("to", {}), sunrise_names)]
    if hook in hooks - sunrise_hooks and not sunrise.keys() & {"hook", "host", "api", "rust", "status"}:
        errors.append(f"{name}: Sunrise has no hook {hook}: add a [sunrise] table with what it becomes there, or its status")
    if "notes" not in sunrise:
        for word in sorted(horizon_only.intersection(re.findall(r"\w+", entry.get("info", {}).get("notes", "")))):
            errors.append(f"{name}: the notes name {word}, a hook Sunrise doesn't have: add a [sunrise] table with its own notes")
    key = (entry.get("from", {}).get("class"), entry.get("from", {}).get("member"), json.dumps(entry.get("to"), sort_keys=True))
    if key in seen:
        errors.append(f"{name}: same mapping as {seen[key]}")
    seen[key] = name



def used_at(link, to, opened={}):
    """What's wrong with a `seen_in` link of an entry that becomes `to`, else None."""
    file, _, line = link.replace("https://github.com/", "https://raw.githubusercontent.com/").replace("/blob/", "/").partition("#L")
    if file not in opened:
        try:
            with urllib.request.urlopen(file, timeout=30) as answer:
                opened[file] = answer.read().decode("utf-8").splitlines()
        except OSError as e:
            opened[file] = str(e)
    if isinstance(opened[file], str):
        return f"{link}: {opened[file]}"
    code = opened[file][int(line) - 1] if int(line) <= len(opened[file]) else ""
    # The last part of each name: `Registrar.register_setting / host.chat_line` is register_setting or chat_line.
    text = " ".join(str(to[k]) for k in ("hook", "host", "api") if k in to)
    names = {re.split(r"::|\.", name)[-1] for name in re.findall(r"[\w:.]*\w", text)}
    if not names.intersection(re.findall(r"\w+", code)):
        return f"{link}: the line has none of {', '.join(sorted(names))}: {code.strip()}"
    return None


if "--links" in sys.argv:
    for path in files:
        entry = tomllib.loads(path.read_text(encoding="utf-8"))
        for link in entry.get("info", {}).get("seen_in", []):
            if wrong := used_at(link, entry["to"]):
                errors.append(f"{path.relative_to(root).as_posix()}: seen_in: {wrong}")

for e in errors:
    print(e)
print(f"{len(files)} entries, {len(errors)} problems")
sys.exit(1 if errors else 0)
