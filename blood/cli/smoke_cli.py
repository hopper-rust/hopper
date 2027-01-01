#!/usr/bin/env python3
"""Black-box native CLI tests: no real backend, network, or mod writes."""
import json
import os
import pathlib
import stat
import subprocess
import sys
import tempfile
import tomllib

exe = str(pathlib.Path(sys.argv[1]).resolve())
root = pathlib.Path(sys.argv[2])
env = {k: v for k, v in os.environ.items() if k not in {
    "HOPPER_RUST_BIN", "HOPPER_RUST_SERVER_BIN", "HOPPER_BLOOD_SERVER_BIN",
    "HOPPER_BLOOD_CHECKER_BIN", "HOPPER_BLOOD_CONVERTER_BIN",
    "HOPPER_BLOOD_GENERATOR_BIN", "HOPPER_BLOOD_MODRINTH_BIN",
    "HOPPER_BLOOD_SOURCE_BIN", "HOPPER_BLOOD_SERVER_DATA_BIN"}}

env.update({"HOPPER_BLOOD_NATIVE_CHECK":"rust","HOPPER_BLOOD_NATIVE_WORKER":"rust"})

def invoke(*argv, extra=None, input="", cwd=None):
    return subprocess.run([exe, *argv], env=env | (extra or {}), cwd=cwd, input=input,
                          text=True, capture_output=True, timeout=10)

# Independent reference for Rust builds.rs and server build_list behavior.
expected = {}
lines = []
months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
for target, rel in (("horizon", "core/data/builds.toml"), ("sunrise", "core/data/sunrise/builds.toml")):
    lines.append(f"{target.title()} (--target {target}):")
    rows = tomllib.loads((root / rel).read_text())["build"]
    expected[target] = []
    for i, r in enumerate(reversed(rows)):
        commit, date, game = r[target], r["date"], r["game"]
        month, day = map(int, date.split("-")[1:])
        short, label = commit[:7], f"{months[month-1]} {day} ({commit[:7]})"
        newest = i == 0
        expected[target].append(dict(commit=commit, short=short, label=label, date=date, game=game, newest=newest))
        lines.append(f"  {short}  {label}  Minecraft {game}" + ("  (newest)" if newest else ""))
result = invoke("builds")
assert (result.returncode, result.stdout, result.stderr) == (0, "\n".join(lines) + "\n", ""), result
result = invoke("api-builds")
assert result.returncode == 0 and json.loads(result.stdout) == expected and result.stderr == "", result
assert invoke("route-probe", "GET", "/api/builds").stdout == "native-builds-body\n"
assert invoke("route-probe", "GET", "/api/check-native").stdout == "native-opt-in\n"
assert invoke("route-probe", "GET", "/api/library/full").stdout == "native-preview\n"
assert invoke("route-probe", "POST", "/api/builds").stdout == "method-not-allowed\n"
assert invoke("check", "sodium").returncode == 69
assert invoke("modrinth-policy", "cases.json").returncode == 69
assert invoke("source-tools", "analysis-list", "local.jar", "MIT", "false").returncode == 69
assert invoke("server-data", "roadmap", "ROADMAP.md").returncode == 69
assert invoke("port", "sodium").returncode == 1
assert invoke("check", "sodium", "--target", "venus").returncode == 1
assert invoke("check", "sodium", "--no-such-option").returncode == 1

with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    backend = d / "fake backend"
    backend.write_text("#!/usr/bin/env python3\nimport json,sys\nprint(json.dumps({'argv':sys.argv[1:],'stdin':sys.stdin.read()}))\nprint('fake stderr',file=sys.stderr)\nsys.exit(17)\n")
    backend.chmod(backend.stat().st_mode | stat.S_IXUSR)
    jar = d / "valid path.jar"; jar.touch()
    output = d / "new port"
    special = "name;$(no-shell)"
    for key, args, want in (
        ("HOPPER_RUST_BIN", ["check", str(jar), "--json", "--license", special], ["check", str(jar), "--json", "--license", special]),
        ("HOPPER_RUST_BIN", ["port", special, "--out", str(output), "--yes", "--build", "newest"], ["port", special, "--out", str(output), "--yes", "--build", "newest"]),
        ("HOPPER_RUST_BIN", ["convert", "a b", "--json"], ["convert", "a b", "--json"]),
        ("HOPPER_RUST_BIN", ["worker", "jars", "library"], ["worker", "jars", "library"]),
        ("HOPPER_RUST_SERVER_BIN", ["server", "--listen", "127.0.0.1:8080"], ["--listen", "127.0.0.1:8080"]),
        ("HOPPER_BLOOD_SERVER_BIN", ["server-native", "checkout dir", "8080"], ["checkout dir", "8080"]),
        ("HOPPER_BLOOD_CHECKER_BIN", ["inspect-mapping", "library", "net.minecraft.Class"], ["library", "net.minecraft.Class"]),
        ("HOPPER_BLOOD_CHECKER_BIN", ["check-blood", "library", "--jar", str(jar), "MIT", "--private"], ["library", "--jar", str(jar), "MIT", "--private"]),
        ("HOPPER_BLOOD_CONVERTER_BIN", ["convert-subset"], []),
        ("HOPPER_BLOOD_GENERATOR_BIN", ["generate-demo", "demo", "Demo", "file.hmod"], ["demo", "demo", "Demo", "file.hmod"]),
        ("HOPPER_BLOOD_MODRINTH_BIN", ["modrinth-policy", "cases file.json"], ["cases file.json"]),
        ("HOPPER_BLOOD_SOURCE_BIN", ["source-tools", "analysis-list", str(jar), "MIT", "false"], ["analysis-list", str(jar), "MIT", "false"]),
        ("HOPPER_BLOOD_SERVER_DATA_BIN", ["server-data", "survey-find", "survey file.json", special], ["survey-find", "survey file.json", special]),
    ):
        res = invoke(*args, extra={key: str(backend)}, input="input\n", cwd=d)
        assert res.returncode == 17, res
        assert json.loads(res.stdout) == {"argv": want, "stdin": "input\n"}, res
        assert "fake stderr" in res.stderr and f"via {key}" in res.stderr, res
    assert not output.exists()
    assert invoke("port", "slug", "--out", str(d), extra={"HOPPER_RUST_BIN": str(backend)}).returncode == 1
    assert invoke("port", "slug", "--out", str(output), "--build", "invalid", extra={"HOPPER_RUST_BIN": str(backend)}).returncode == 1
    assert invoke("check", str(d / "missing.jar"), extra={"HOPPER_RUST_BIN": str(backend)}).returncode == 1
    assert invoke("check", "slug", extra={"HOPPER_RUST_BIN": "relative"}).returncode == 69
    symlink = d / "launcher-link"
    symlink.symlink_to(exe)
    assert invoke("check", "slug", extra={"HOPPER_RUST_BIN": str(symlink)}).returncode == 69
    hardlink = d / "launcher-hardlink"
    try:
        os.link(exe, hardlink)
    except OSError:
        pass    # Hard links may not work across filesystems.
    else:
        assert invoke("check", "slug", extra={"HOPPER_RUST_BIN": str(hardlink)}).returncode == 69
print("Black-box CLI, catalog and delegation tests passed")
