#!/usr/bin/env python3
"""Check a bounded NeoForge ConfigSpec source fixture against the real Rust oracle.

Both executables read JSON JavaFile inputs. The corpus is synthetic, with no
downloaded mods. Only settings metadata and client tick hooks are compared;
no SDK, Java runtime, or actual game execution is inferred from these checks.
"""
import argparse
import json
import pathlib
import subprocess


CONFIG = """package demo;
import net.neoforged.neoforge.common.ModConfigSpec;
public class ClientConfig {
    private static final ModConfigSpec.Builder BUILDER = new ModConfigSpec.Builder();
    public static final ModConfigSpec.BooleanValue ENABLED = BUILDER.comment("On.").translation("demo.enabled").define("isEnabled", true);
    public static final ModConfigSpec.IntValue SIZE = BUILDER.defineInRange("size", 10, 0, 100);
    public static final ModConfigSpec.DoubleValue SCALE;
    public static final ModConfigSpec.EnumValue<Side> SIDE = BUILDER.defineEnum("side", Side.LEFT);
    public static final ModConfigSpec.ConfigValue<String> NAME = BUILDER.define("name", "x");
    static { SCALE = BUILDER.defineInRange("range.scale", 1.0, 0.5, 2.0); }
    public static final ModConfigSpec SPEC = BUILDER.build();
    enum Side { LEFT, RIGHT }
}"""


def registration(side):
    return (
        "package demo; import net.neoforged.fml.ModContainer; "
        "import net.neoforged.fml.config.ModConfig; "
        "class Mod { Mod(ModContainer container) { "
        f"container.registerConfig(ModConfig.Type.{side}, ClientConfig.SPEC); }} }}"
    )


def fixture(code, regs, config=CONFIG):
    files = [
        {"path": "ClientConfig.java", "text": config},
        {
            "path": "Events.java",
            "text": (
                "package demo; import net.neoforged.bus.api.SubscribeEvent; "
                "import net.neoforged.neoforge.client.event.ClientTickEvent; "
                "class Events { @SubscribeEvent public static void onTick(ClientTickEvent.Post event) { "
                + code + " } }"
            ),
        },
    ]
    files.extend({"path": f"Mod{i}.java", "text": text} for i, text in enumerate(regs))
    return files


def run(exe, files):
    p = subprocess.run(
        [str(exe.resolve())], input=json.dumps(files), text=True,
        capture_output=True, timeout=60, check=True,
    )
    value = json.loads(p.stdout)
    return {"settings": value["settings"], "tick": value["hooks"]["client_tick_post"][0]["lines"]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--blood", required=True, type=pathlib.Path)
    p.add_argument("--oracle", required=True, type=pathlib.Path)
    args = p.parse_args()
    code = (
        "if(ClientConfig.ENABLED.get() && ClientConfig.SIZE.get() > 3 && "
        "ClientConfig.SCALE.get() > 1 && ClientConfig.SIDE.get() == ClientConfig.Side.RIGHT) "
        "return; ClientConfig.ENABLED.set(false);"
    )
    guard = "if(ClientConfig.ENABLED.get()) return;"
    cases = {
        "known_client": (fixture(code, [registration("CLIENT")]), True),
        "server": (fixture(guard, [registration("SERVER")]), True),
        "absent_registration": (fixture(guard, []), False),
        "common": (fixture(guard, [registration("COMMON")]), False),
        "unknown_receiver": (
            fixture(guard, [registration("CLIENT").replace("ModContainer container", "Unknown container")]),
            False,
        ),
        "category_mutation": (
            fixture(
                guard, [registration("CLIENT")],
                CONFIG.replace("static { SCALE", 'static { BUILDER.comment("nested").push("client"); SCALE'),
            ),
            False,
        ),
    }
    results = {}
    for name, (files, expect_exact) in cases.items():
        blood = run(args.blood, files)
        rust = run(args.oracle, files)
        exact = blood == rust
        if expect_exact:
            passed = exact
        else:
            passed = not blood["settings"] and blood["tick"][0].startswith("// TODO (Java):")
        results[name] = dict(passed=passed, exact=exact, expected_exact=expect_exact, blood=blood, rust=rust)
    report = {"passed": sum(r["passed"] for r in results.values()), "total": len(results), "cases": results}
    print(json.dumps(report, indent=2))
    if report["passed"] != report["total"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
