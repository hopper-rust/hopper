#!/usr/bin/env python3
"""Exercise the actual compiled CLI's native routing preflight without external networking."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cli", type=Path)
    args = ap.parse_args()
    cli = args.cli.resolve(strict=True)
    with tempfile.TemporaryDirectory(prefix="hopper-native-port-route-") as temp:
        scratch = Path(temp)
        absent = scratch / "missing.jar"
        output = scratch / "output"
        output.mkdir()
        env = os.environ | {"HOPPER_BLOOD_NATIVE_PORT": "auto", "HOPPER_RUST_BIN": str(scratch / "absent-rust")}

        def run(*argv):
            return subprocess.run([cli, "port", *map(str, argv)], env=env, capture_output=True, text=True, timeout=30)

        existing = run("sodium", "--out", output)
        assert existing.returncode == 1, existing
        assert "already exists" in existing.stderr, existing.stderr
        invalid = run("sodium", "--out", scratch / "fresh", "--build", "unknown-build")
        assert invalid.returncode == 1, invalid
        assert "not a Horizon build" in invalid.stderr, invalid.stderr
        missing = run(absent, "--out", scratch / "fresh")
        assert missing.returncode == 1, missing
        assert "there is no such file" in missing.stderr, missing.stderr
        for result in (existing, invalid, missing):
            assert "HOPPER_RUST_BIN" not in result.stderr, result.stderr
        assert not (scratch / "fresh").exists()
    print("native CLI port preflight: 3/3, no external network, no Rust fallback, no project writes")


if __name__ == "__main__":
    main()
