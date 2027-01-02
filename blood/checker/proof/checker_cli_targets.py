#!/usr/bin/env python3
"""Check production CLI target parsing against a synthetic two-target library."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--blood", type=Path, required=True)
a = p.parse_args()
binary = a.blood.resolve(strict=True)
entry = {
    "id": "fixture",
    "from": {"loader": "fabric", "class": "net.minecraft.Fixture", "member": "call"},
    "to": {"host": "horizon_call"},
    "info": {"status": "direct", "notes": "Horizon", "since_api": "1"},
    "sunrise": {"status": "missing", "notes": "No Sunrise API"},
}


def run(mapping, *args):
    return subprocess.run(
        [binary, mapping, "net.minecraft.Fixture", "call", *args],
        capture_output=True, text=True, timeout=30,
    )


with tempfile.TemporaryDirectory() as tmp:
    mapping = Path(tmp) / "library.json"
    mapping.write_text(json.dumps([entry]), encoding="utf-8")
    # Rust Target::parse explicitly defines an empty/blank spelling as Horizon.
    default, explicit, sunrise, empty = (
        run(mapping), run(mapping, "horizon"), run(mapping, "sunrise"), run(mapping, "")
    )
    if any(r.returncode != 0 for r in (default, explicit, sunrise, empty)):
        raise SystemExit("Valid target selection failed")
    d, h, s, e = (json.loads(r.stdout) for r in (default, explicit, sunrise, empty))
    if len(d) != 1 or len(s) != 1 or d != h or e != h or d[0]["status"] != "direct" or s[0]["status"] != "missing":
        raise SystemExit("Incorrect default or explicit target projection")
    for target in ("sunrize", "unknown"):
        r = run(mapping, target)
        if r.returncode != 2 or r.stdout or "horizon|sunrise" not in r.stderr:
            raise SystemExit(f"Invalid explicit target accepted: {target!r}")
    # Invalid target must not do I/O against the library at all.
    r = run(Path(tmp) / "absent.json", "sunrize")
    if r.returncode != 2 or r.stdout or "horizon|sunrise" not in r.stderr:
        raise SystemExit("Invalid target was not rejected before loading mappings")
    print("7 CLI target cases passed")
