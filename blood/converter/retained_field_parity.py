#!/usr/bin/env python3
"""Replay retained fields in the original Rust core, original CLI and linked Blood converter.

Each successful case compiles and executes the actual Blood-emitted declarations
and hook twice. No SDK/game, network, inferred timing, or arbitrary Java support.
"""
import argparse
import hashlib
import json
import os
import pathlib
import subprocess
import tempfile


def run(argv, **kw):
    return subprocess.run(argv, check=True, capture_output=True, timeout=90, **kw).stdout


def make_main(members, body, imports=""):
    return {"path": "Main.java", "text": (
        "package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; "
        + imports + " class Main {" + members + " void init(){"
        "ClientTickEvents.END_CLIENT_TICK.register(client->{" + body + "});}}"
    )}


def helper(members, body):
    return [make_main(members, body)]


def interface(spec, *, body="sum=Limits.N;", imports="import config.Limits;", pkg="config"):
    return [make_main("private static int sum;", body, imports),
            {"path": "Limits.java", "text": "package " + pkg + "; " + spec}]


STEP = "static int n; private void step(){n++;}"
# A nonempty runtime assertion is checked after two hook calls; otherwise the
# linked converter must leave no mutable declarations or generated writes.
CASES = {
    "sibling-interleaved": (helper(STEP, "step(); n+=3; step();"), "assert_eq!(N.load(Relaxed), 10);"),
    "sibling-wrapping-i32": (helper(STEP.replace("int n;", "int n=2147483647;"), "step(); step();"),
                             "assert_eq!(N.load(Relaxed), -2147483645);"),
    "sibling-boolean": (helper("static boolean on; private static void flip(){on=!on;}", "flip(); flip(); flip();"),
                        "assert!(!ON.load(Relaxed));"),
    "sibling-cap-16": (helper(STEP, "step();" * 16), "assert_eq!(N.load(Relaxed),32);"),
    "refuse-cap-17": (helper(STEP, "step();" * 17), None),
    "refuse-helper-reference": (helper(STEP, "step(); keep(this::step);"), None),
    "refuse-external-call": (helper(STEP + " void other(){step();}", "step(); step();"), None),
    "refuse-recursive-call": (helper("static int n; private void step(){n++; step();}", "step(); step();"), None),
    "refuse-unresolved-helper": (helper("static int n; private void step(){n++; unknown();}", "step(); step();"), None),
    "refuse-nested-use": (helper(STEP, "step(); if(true) step();"), None),
    "refuse-unresolved-listener": (helper(STEP, "step(); unknown(); step();"), None),
    "public-interface-group": (interface("public interface Limits{int N=20*3, Y=2; boolean ON=true;}",
                                          body="if (Limits.ON) sum=Limits.N;"),
                               "assert_eq!(SUM.load(Relaxed),60);"),
    "package-interface": (interface("interface Limits {int N=7;}", pkg="demo", imports=""),
                          "assert_eq!(SUM.load(Relaxed),7);"),
    "static-import-interface": (interface("public interface Limits {int N=2;}", body="sum=N;",
                                           imports="import static config.Limits.N;"),
                                "assert_eq!(SUM.load(Relaxed),2);"),
    "refuse-non-public-owner": (interface("interface Limits{int N=3;}"), None),
    "refuse-method-initializer": (interface("public interface Limits{int N=load();}"), None),
    "refuse-missing-initializer": (interface("public interface Limits{int N;}"), None),
    "refuse-interface-write": (interface("public interface Limits{int N=3;}", body="Limits.N=9; sum=Limits.N;"), None),
}

DETAILS = ("hooks", "key_defaults", "classes", "statements", "converted", "kept", "settings", "sunrise", "variables")


JAVA_EVENT = """package net.fabricmc.fabric.api.client.event.lifecycle.v1;
public final class ClientTickEvents {
    public static final Tick END_CLIENT_TICK = new Tick();
    public static final class Tick {
        private java.util.function.Consumer<Object> handler;
        public void register(java.util.function.Consumer<Object> value) { handler=value; }
        public void fire() { handler.accept(null); }
    }
}"""


def original_java_trace(java, inp, directory, field):
    """Execute the unchanged fixture's own state, with only an event registration stub."""
    event, probe = directory / "ClientTickEvents.java", directory / "FieldProbe.java"
    event.write_text(JAVA_EVENT)
    probe.write_text("""package demo;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public final class FieldProbe {
    public static void main(String[] args) throws Exception {
        new Main().init();
        var field = Main.class.getDeclaredField(args[0]);
        field.setAccessible(true);
        for (int i=0;i<2;i++) {
            ClientTickEvents.END_CLIENT_TICK.fire();
            System.out.println(field.get(null));
        }
    }
}""")
    build = directory / ("java-" + inp.name)
    build.mkdir()
    run([java, "-m", "jdk.compiler/com.sun.tools.javac.Main", "-d", build,
         *sorted(inp.glob("*.java")), event, probe])
    return run([java, "-cp", build, "demo.FieldProbe", field])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("blood", "reference", "oracle", "rustc", "java"):
        parser.add_argument("--" + name, required=True, type=pathlib.Path)
    parser.add_argument("--front", type=pathlib.Path,
                        help="Run the real Blood 'convert FOLDER' command against each validated backend projection")
    parser.add_argument("--baseline", type=pathlib.Path, help="Optional unmodified 4162e3b Blood converter for before-and-after counts")
    ar = parser.parse_args()
    paths = {s: str(getattr(ar, s).resolve()) for s in ("blood", "reference", "oracle", "rustc", "java")}
    results = []
    with tempfile.TemporaryDirectory(prefix="hopper-retained-") as tmp:
        root = pathlib.Path(tmp)
        library = root / "library"
        library.mkdir()
        for name, (files, assertion) in CASES.items():
            files = sorted(files, key=lambda file: file["path"])
            inp = root / name
            inp.mkdir()
            for file in files:
                (inp / file["path"]).write_text(file["text"], encoding="utf-8")
            wire = json.dumps(files).encode()
            blood = json.loads(run([paths["blood"]], input=wire))
            blood["classes"] = blood["classes"]["files"]
            before = json.loads(run([ar.baseline.resolve()], input=wire)) if ar.baseline else None
            original = json.loads(run([paths["oracle"], library], input=wire))
            cli = json.loads(run([paths["reference"], "convert", inp, "--json", "--library", library]))
            diff = [k for k in DETAILS if blood[k] != original[k]]
            cli_diff = [k for k in DETAILS[:6] if blood[k] != cli[k]]
            if ar.front:
                env = dict(os.environ)
                env.pop("HOPPER_BLOOD_NATIVE_CONVERT", None)
                env["HOPPER_RUST_BIN"] = str(root / "no-Rust-fallback")
                front = json.loads(run([ar.front.resolve(), "convert", inp, "--json", "--library", library], env=env))
                assert front == {k: blood[k] for k in DETAILS[:6]}, (name, front, blood)
            assert not blood["complete"], name
            trace = None
            if assertion:
                field = "on" if name == "sibling-boolean" else "n" if name.startswith("sibling-") else "sum"
                trace = original_java_trace(paths["java"], inp, root, field)
                assert blood["converted"] == blood["statements"] and blood["variables"], (name, blood)
                for target in ("hooks", "sunrise"):
                    blocks = blood[target].get("client_tick_post", blood["hooks"]["client_tick_post"])
                    assert len(blocks) == 1, name
                    rust = ("use std::sync::atomic::{AtomicBool, AtomicI32, AtomicI64, Ordering::Relaxed};\n" +
                            "\n".join(v for _, v in blood["variables"]) + "\nfn tick(){\n" +
                            "\n".join(blocks[0]["lines"]) + "\n}\nfn main(){" +
                            ('tick();println!("{}", ' + field.upper() + '.load(Relaxed));') * 2 + assertion + "}\n")
                    src, exe = root / "hook.rs", root / "hook"
                    src.write_text(rust)
                    run([paths["rustc"], "--edition=2024", "-A", "warnings", src, "-o", exe])
                    assert run([exe]) == trace, (name, target, trace)
            else:
                assert not blood["variables"], (name, blood)
                tick = blood["hooks"].get("client_tick_post", [])
                assert len(tick) == 1 and any("// TODO (Java)" in l for l in tick[0]["lines"]), (name, blood)
                for k in ("hooks", "sunrise"):
                    for blocks in blood[k].values():
                        for block in blocks:
                            assert not any(".fetch_" in l or ".store(" in l for l in block["lines"]), (name, blood)
            results.append({"case": name, "source_sha256": hashlib.sha256(wire).hexdigest(),
                            "baseline_counts": [before["converted"], before["statements"]] if before is not None else None,
                            "blood_counts": [blood["converted"], blood["statements"]],
                            "original_counts": [original["converted"], original["statements"]],
                            "core_differences": diff, "cli_differences": cli_diff,
                            "java_trace": trace.decode().splitlines() if trace else None,
                            "execution": "2 hooks x 2 target variants" if assertion else "refused state emission"})
    binary_hashes = {}
    for role, path in {key: paths[key] for key in ("blood", "reference", "oracle")}.items():
        with open(path, "rb") as stream:
            binary_hashes[role] = hashlib.file_digest(stream, "sha256").hexdigest()
    if ar.baseline:
        with ar.baseline.open("rb") as stream:
            binary_hashes["baseline_blood"] = hashlib.file_digest(stream, "sha256").hexdigest()
    if ar.front:
        with ar.front.open("rb") as stream:
            binary_hashes["blood_cli"] = hashlib.file_digest(stream, "sha256").hexdigest()
    print(json.dumps({"toolchain": {"java": run([paths["java"], "--version"]).decode().splitlines()[0],
                                    "rustc": run([paths["rustc"], "--version"]).decode().strip()},
                      "binary_sha256": binary_hashes,
                      "cases": len(results), "default_cli_replays": len(results) if ar.front else 0, "positive": sum(bool(a) for _, a in CASES.values()),
                      "core_exact": sum(not r["core_differences"] for r in results),
                      "cli_exact": sum(not r["cli_differences"] for r in results), "results": results}, indent=2))


if __name__ == "__main__":
    main()
