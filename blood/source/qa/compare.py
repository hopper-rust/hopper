#!/usr/bin/env python3
"""Compare the actual Blood binary against unmodified Hopper original.rs and remote.rs."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("--repo", required=True, type=Path, help="Hopper Rust repository root")
parser.add_argument("--binary", required=True, type=Path, help="compiled hopper.source.main")
parser.add_argument("--rustc", default=os.environ.get("RUSTC", "rustc"))
parser.add_argument("--mit-jar", type=Path, help="optional verified MIT Classic Notch Apple Recipe JAR")
args = parser.parse_args()
binary = args.binary.resolve(strict=True)
repo = args.repo.resolve(strict=True)
template = Path(__file__).with_name("rust_reference.rs.in").read_text()
for token, source in [("ORIGINAL_RS", "original.rs"), ("REMOTE_RS", "remote.rs")]:
    path = repo / "core" / "src" / source
    if not path.is_file():
        raise SystemExit(f"Missing original Rust source: {path}")
    template = template.replace(f'"{token}"', json.dumps(str(path), ensure_ascii=False))

with tempfile.TemporaryDirectory(prefix="hopper-source-parity-") as directory:
    work = Path(directory)
    harness = work / "rust_reference.rs"
    harness.write_text(template, encoding="utf-8")
    reference = work / "rust-reference"
    subprocess.run([args.rustc, "--edition", "2024", str(harness), "-o", str(reference)], check=True)
    h = "0a" * 64
    paths = [
        "demo/Main.class", "assets/demo/icon.png", "assets/demo/lang/de_de.json",
        "assets/demo/textures/block/a.png", "assets/demo/models/block/a.json",
        "assets/minecraft/atlases/blocks.json", "assets/minecraft/items/shield.json",
        "data/demo/recipe/a.json", "data/demo/tags/item/a.json",
        "data/minecraft/tags/block/mineable/pickaxe.json", "data/demo/recipes/old.json",
        "data/demo/custom/a.json",
    ]
    cases = [
        ("horizon", "2026-11-24", "true", paths, "demo", "1.0", h),
        ("sunrise", "2026-12-01", "false", paths, "demo", "1.0", h),
        ("horizon", "2026-11-23", "true", paths, "demo", "1.0", h),
        ("horizon", "2026-12-01", "true", ["data/demo/tags/item/a.json"], "demo", "1.0", h),
        ("horizon", "2026-12-01", "false", ["assets/demo/icon.png"], "demo", "1.0", h),
        ("horizon", "2026-12-01", "true", ["assets/demo/sounds.json"], "Demo", "1.0", h),
        ("horizon", "2026-12-01", "false", ["assets/demo/sounds.json"], "demo", "1.0", "invalid"),
    ]
    for target, date, code, inputs, id_, version, sha in cases:
        call = ["original", target, date, code, id_, version, sha, *inputs]
        got = json.loads(subprocess.check_output([binary, *call]))
        want = subprocess.check_output([reference, *call]).decode()
        other = want.splitlines()[0].removeprefix("OTHER:")
        assert got["other_folders"] == (other.split("|") if other else []), (got, want)
        if "#ENDMANIFEST" in want:
            manifest = want.split("MANIFEST:\n", 1)[1].split("\n#ENDMANIFEST", 1)[0]
            readme = want.split("README:\n", 1)[1].split("\n#ENDREADME", 1)[0]
            assert (got.get("manifest") or "") == manifest, (got, want)
            assert (got.get("readme") or "") == readme, (got, want)
        else:
            assert got.get("selection") is None
    data = work / "range.bin"
    data.write_bytes(bytes(range(251)) * 21000)
    size = data.stat().st_size
    ranges = [(0, 13), (1024*1024-2, 20), (size-5, 10), (size+1, 8), (34, 0)]
    for at, count in ranges:
        call = ["range-probe", str(data), str(at), str(count)]
        got = json.loads(subprocess.check_output([binary, *call]))
        size_text, pos, body, failed, requests = subprocess.check_output([reference, *call]).decode().strip().split(":")
        reqs = [
            dict(start=int(x.split("-")[0]), end=int(x.split("-")[1]))
            for x in requests.split(",") if x
        ]
        assert got == dict(size=int(size_text), position=int(pos), body_hex=body, failed=failed=="true", requests=reqs)
    print(f"Exact Rust source differential: {len(cases)+len(ranges)} cases PASS")

    archive = work / "repo.zip"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("repo/common/Start.java", "class Start {}")
        z.writestr("repo/fabric/Client.java", "class Client {}")
        z.writestr("repo/neoforge/Unused.java", "class Unused {}")
        z.writestr("repo/tests/Test.java", "class Test {}")
    got = json.loads(subprocess.check_output([binary, "source-list", archive, "fabric", "MIT", "false"]))
    assert [g["path"] for g in got] == ["common/Start.java", "fabric/Client.java"]
    negative = subprocess.run([binary, "source-list", work/"missing.zip", "fabric", "All rights reserved", "false"], capture_output=True, text=True)
    assert negative.returncode != 0 and "license or private-port mode" in negative.stderr, negative.stderr
    print("Source extraction and license refusal before path read: PASS")
    if args.mit_jar:
        got = json.loads(subprocess.check_output([binary, "analysis-list", args.mit_jar.resolve(), "MIT", "false"]))
        assert not got["classes"] and "data/classic_notch_apple_recipe/recipe/" in got["slim_entries"], got
        print("Real MIT Classic Notch Apple Recipe content JAR analysis: PASS")
