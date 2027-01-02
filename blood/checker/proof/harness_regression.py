#!/usr/bin/env python3
"""Exercise checker proof failure paths with deliberately faulty stub oracles.

These fixtures test the proof harness, not Java/Rust/Blood behavior. No game
or compiler is invoked and no real proof receipt should be written.
"""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent

rust = r'''#!/usr/bin/env python3
import json,os,shutil,sys
if sys.argv[1]=="--slim":
    shutil.copyfile(sys.argv[2],sys.argv[3])
    sys.exit(0)
queries=json.load(open(sys.argv[3],encoding="utf-8"))
mode=os.environ["HARNESS_RUST"]
report={"scan":{},"verdict":"stub"}
rows=[{"file":q["file"],"report":report,"error":None} for q in queries]
if mode=="empty": rows=[]
elif mode=="extra": rows.append(rows[0])
elif mode=="wrong_files": rows[0]["file"]="wrong.jar"
print(json.dumps(rows))
'''
blood = r'''#!/usr/bin/env python3
import json,os,sys
report={"scan":{},"verdict":"stub"}
if sys.argv[2]=="--jar-report":
    print(json.dumps(report))
elif sys.argv[2]=="--jar-batch":
    queries=json.load(open(sys.argv[4],encoding="utf-8"))
    rows=[{"file":q["file"],"report":report,"error":None} for q in queries]
    mode=os.environ["HARNESS_BLOOD"]
    if mode=="swap": rows.reverse()
    elif mode=="error": rows[0]["error"]="unexpected"
    elif mode=="wrong_files": rows[1]["file"]="wrong.jar"
    print(json.dumps(rows))
else:
    sys.exit(99)
'''

with tempfile.TemporaryDirectory(prefix="checker-harness-") as tmp:
    rb, bb = Path(tmp)/"rust", Path(tmp)/"blood"
    for path, source in ((rb, rust), (bb, blood)):
        path.write_text(source, encoding="utf-8")
        path.chmod(0o755)

    def run(script, rust_mode="correct", blood_mode="correct"):
        return subprocess.run(
            [sys.executable, "-O", here/script, "--rust", rb, "--blood", bb],
            capture_output=True, text=True, timeout=90,
            env=os.environ | {"HARNESS_RUST": rust_mode, "HARNESS_BLOOD": blood_mode},
        )

    for mode in ("empty", "extra", "wrong_files"):
        result = run("edge_scans.py", rust_mode=mode)
        if not result.returncode or "Rust oracle" not in result.stderr:
            raise SystemExit(f"edge_scans silently accepted {mode}: {result!r}")
    result = run("edge_scans.py")
    if result.returncode:
        raise SystemExit(f"edge_scans rejected complete stub rows: {result!r}")

    for mode in ("swap", "error", "wrong_files"):
        result = run("resource_directories.py", blood_mode=mode)
        if not result.returncode or "unexpected mixed batch rows" not in result.stderr:
            raise SystemExit(f"resource_directories silently accepted {mode}: {result!r}")
    result = run("resource_directories.py")
    if result.returncode:
        raise SystemExit(f"resource_directories rejected correctly associated stub rows: {result!r}")

print("8 harness regression cases passed, including Python -O")
