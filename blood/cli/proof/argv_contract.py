#!/usr/bin/env python3
"""Offline real original/native CLI option, directory error and routing parity."""
import argparse, json, os, pathlib, subprocess, tempfile

p = argparse.ArgumentParser()
p.add_argument("--blood", type=pathlib.Path, required=True)
p.add_argument("--rust", type=pathlib.Path, required=True)
p.add_argument("--out", type=pathlib.Path, required=True)
args = p.parse_args()
root = pathlib.Path(__file__).resolve().parents[3]
notice = "Native Blood conversion analysis only; unsupported or unverified Java may remain. This is not a complete port.\n"
env = {k:v for k,v in os.environ.items() if not k.startswith("HOPPER_")}
library = str(root / "library")

def run(exe, words, more=None):
    return subprocess.run([str(exe.resolve()), *words], cwd=root,
                          env=env | (more or {}), text=True,
                          capture_output=True, timeout=120)

with tempfile.TemporaryDirectory(prefix="hopper-argv-") as tmp:
    d = pathlib.Path(tmp)
    empty = d / "empty"
    empty.mkdir()
    file = d / "ordinary.txt"
    file.write_text("not a directory")
    missing = d / "missing"
    link = d / "link"
    link.symlink_to(empty, target_is_directory=True)
    common = ["--library", library]
    cases = {
        "convert-standard": ["convert", str(empty), *common, "--json"],
        "convert-options-first": ["convert", "--json", *common, str(empty)],
        "convert-last-positional": ["convert", str(file), *common, str(empty), "--json"],
        "convert-target-case": ["convert", *common, str(empty), "--target", " Sunrise "],
        "convert-option-value-starts-dash": ["convert", *common, str(empty), "--license", "--json"],
        "convert-missing-source": ["convert", str(missing), *common, "--json"],
        "convert-file-source": ["convert", str(file), *common, "--json"],
        "convert-missing-library": ["convert", "--library", str(missing), str(empty), "--json"],
        "convert-file-library": ["convert", "--library", str(file), str(empty), "--json"],
        "convert-missing-source-argument": ["convert", *common, "--json"],
        "convert-unknown": ["convert", *common, str(empty), "--unknown"],
        "convert-missing-option-value": ["convert", *common, str(empty), "--target"],
        "check-invalid-target": ["check", "--target", "notgame", "example"],
        "port-missing-out": ["port", *common, str(d / "not-present.jar")],
        "port-existing-out": ["port", "--out", str(empty), *common, str(d / "not-present.jar")],
        "builds-ignores-extras": ["builds", "--unknown"],
    }
    rows = []
    for name, words in cases.items():
        old, new = run(args.rust, words), run(args.blood, words)
        row = {"case": name, "status": old.returncode,
               "exact_status": old.returncode == new.returncode,
               "exact_stdout": old.stdout == new.stdout,
               "exact_stderr_except_analysis_notice": old.stderr == new.stderr.replace(notice, "")}
        assert all(v for k,v in row.items() if k.startswith("exact_")), row
        rows.append(row)
    words = ["convert", str(empty), *common, "--json"]
    old = run(args.rust, words)
    selected = run(args.blood, words, {"HOPPER_RUST_BIN": str(args.rust.resolve()), "HOPPER_BLOOD_NATIVE_CONVERT": "rust"})
    delegation = "hopper-blood: explicitly delegating via HOPPER_RUST_BIN\n"
    assert selected.stderr.startswith(delegation)
    assert (selected.returncode, selected.stdout, selected.stderr.removeprefix(delegation)) == (old.returncode, old.stdout, old.stderr)
    guarded = run(args.blood, ["convert", str(link), *common, "--json"])
    assert guarded.returncode == 1 and not guarded.stdout and "symlinks are not followed" in guarded.stderr
    summary = {"cases": len(rows), "exact": len(rows), "rows": rows,
               "additional_guards": {"explicit_rust_selected":True,"source_symlink_refused":True},
               "scope":"Original offline CLI; native success retains an explicit analysis-only stderr notice. No public network, no game."}
args.out.write_text(json.dumps(summary, indent=2)+"\n")
print(summary["exact"],"/",summary["cases"],"exact option and error comparisons; 2 guards")
