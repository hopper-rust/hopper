#!/usr/bin/env python3
"""Replay the actual stock Rust reference, pre-change Blood and current Blood CLIs.

Configuration save removal is admitted only for the owned source proof;
negative inputs must preserve the exact preceding Blood report.
"""
import argparse
import hashlib
import json
import os
import pathlib
import subprocess
import tempfile

CONFIG = (
    "package demo; import me.shedaniel.autoconfig.ConfigData; "
    "import me.shedaniel.autoconfig.AutoConfig; public class ModConfig implements ConfigData { "
    "public boolean shown; public static ModConfig get(){return AutoConfig.getConfigHolder(ModConfig.class).getConfig();} "
    "public static void save(){AutoConfig.getConfigHolder(ModConfig.class).save();} }"
)
SET = "ModConfig.get().shown = true;"
WRAP = "ModConfig.save();"
DIRECT = "AutoConfig.getConfigHolder(ModConfig.class).save();"

def main_source(code, extra="import me.shedaniel.autoconfig.AutoConfig;"):
    return ("package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; " + extra +
            " class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{ " + code + " });}}")

def case(code, config=CONFIG, positive=False, extra=None, more=None):
    src = main_source(code) if extra is None else main_source(code, extra)
    files = {"Main.java": src, "ModConfig.java": config}
    files.update(more or {})
    return files, positive

CASES = {
    "own-save-wrapper": case(SET + WRAP, positive=True),
    "own-AutoConfig-holder": case(SET + DIRECT, positive=True),
    "false-setting": case(SET.replace("true", "false") + WRAP, positive=True),
    "save-alone": case(WRAP),
    "named-holder-only": case(SET + "fake.getConfigHolder(ModConfig.class).save();"),
    "different-owned-class": case(SET + "AutoConfig.getConfigHolder(Other.class).save();"),
    "unknown-receiver": case(SET + "other.save();"),
    "non-sibling-write": case("if(true) " + SET + WRAP),
    "nonliteral-write": case(SET.replace("true", "unknown()") + WRAP),
    "not-zero-argument-save": case(SET + "ModConfig.save(1);"),
    "fake-AutoConfig-import": case(SET + DIRECT, extra="import fake.AutoConfig;"),
    "fake-config-owner-API": case(SET + WRAP, config=CONFIG.replace("me.shedaniel.autoconfig.AutoConfig", "fake.AutoConfig")),
    "fake-config-data": case(SET + WRAP, config=CONFIG.replace("me.shedaniel.autoconfig.ConfigData", "fake.ConfigData")),
    "extra-wrapper-side-effect": case(SET + WRAP, config=CONFIG.replace("AutoConfig.getConfigHolder(ModConfig.class).save();}", "other(); AutoConfig.getConfigHolder(ModConfig.class).save();}")),
    "private-field": case(SET + WRAP, config=CONFIG.replace("public boolean shown;", "private boolean shown;")),
    "known-standard-registration": case(SET + WRAP, positive=True, more={"Extra.java":
        "package demo; import me.shedaniel.autoconfig.AutoConfig; import me.shedaniel.autoconfig.serializer.GsonConfigSerializer; class Extra {void init(){AutoConfig.register(ModConfig.class,GsonConfigSerializer::new);}}"}),
    "unknown-serializer": case(SET + WRAP, more={"Extra.java":
        "package demo; import me.shedaniel.autoconfig.AutoConfig; class Extra {void init(){AutoConfig.register(ModConfig.class,CustomSerializer::new);}}"}),
    "observable-save-listener": case(SET + WRAP, more={"Extra.java": "class Extra {void hook(){holder.registerSaveListener(this::run);}}"}),
}
PROJECTION = ("hooks", "sunrise", "settings", "classes", "variables", "converted", "statements", "kept", "key_defaults")

def call(args, **kwargs):
    p = subprocess.run(args, capture_output=True, check=True, timeout=90, **kwargs)
    return json.loads(p.stdout)

def run_front(path, folder, library, env):
    return call([str(path.resolve()), "convert", folder, "--library", library, "--json"], env=env)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for role in ("baseline", "reference", "oracle", "backend"):
        p.add_argument("--" + role, type=pathlib.Path, required=True)
    p.add_argument("--blood", type=pathlib.Path, help="Optional current native default CLI; when absent, use only the independent linked backend")
    a = p.parse_args()
    rows = []
    with tempfile.TemporaryDirectory(prefix="config-persistence-") as tmp:
        root = pathlib.Path(tmp)
        library = root / "library"
        library.mkdir()
        env = dict(os.environ)
        env.pop("HOPPER_BLOOD_NATIVE_CONVERT", None)
        env["HOPPER_RUST_BIN"] = str(root / "unavailable-fallback")
        for name, (src, positive) in CASES.items():
            folder = root / name
            folder.mkdir()
            files = [{"path": f, "text": src[f]} for f in sorted(src)]
            for f in files:
                (folder / f["path"]).write_text(f["text"])
            request = json.dumps(files).encode()
            old = run_front(a.baseline, folder, library, env)
            reference = run_front(a.reference, folder, library, env)
            original_core = call([str(a.oracle.resolve()), library], input=request)
            actual_core = call([str(a.backend.resolve())], input=request)
            actual_core["classes"] = actual_core["classes"]["files"]
            current = {k: actual_core[k] for k in old}
            if a.blood:
                assert run_front(a.blood, folder, library, env) == current, name
            diffs = [k for k in PROJECTION if original_core[k] != actual_core[k]]
            if positive:
                assert current == reference and not diffs, (name, diffs, current, reference)
                assert old["converted"] + 1 == current["converted"] == current["statements"] == 2
                assert not actual_core["complete"] and len(actual_core["sunrise"]["client_tick_post"][0]["lines"]) == 2
            else:
                assert current == old, (name, current, old)
            rows.append({"case": name, "positive": positive,
                         "source_sha256": hashlib.sha256(request).hexdigest(),
                         "before_counts": [old["converted"], old["statements"]],
                         "blood_counts": [current["converted"], current["statements"]],
                         "rust_counts": [reference["converted"], reference["statements"]],
                         "original_core_differences": diffs,
                         "original_cli_exact": current == reference, "baseline_preserved": current == old})
    hashes = {}
    for role in ("baseline", "reference", "oracle", "backend", "blood"):
        path = getattr(a, role)
        if path:
            with path.open("rb") as source:
                hashes[role] = hashlib.file_digest(source, "sha256").hexdigest()
    print(json.dumps({"binaries_sha256": hashes, "cases": len(rows), "positive": sum(r["positive"] for r in rows),
                      "default_cli_backend_projection_exact": len(rows) if a.blood else 0,
                      "negative_baseline_preserved": sum(not r["positive"] and r["baseline_preserved"] for r in rows),
                      "results": rows}, indent=2))

if __name__ == "__main__":
    main()
