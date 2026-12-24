"""Compiles starter projects with the game's own mod tool, against the real SDK: the proof that what
Hopper writes builds. The tool (`cargo horizon-mod` or `cargo sunrise-mod`) must be installed; it
fetches the SDK each project pins.

    cargo run -p hopper-core --features convert --example starters -- starters
    python scripts/check_starters.py starters horizon

The folder has one folder per build, `horizon-<commit>`, with a project in each folder in it. A
project fails when the tool refuses it, or when its own code gives a warning. `cargo sunrise-mod`
doesn't show warnings, so a plain `cargo check` with the SDK the tool fetched follows for both."""
import os
import pathlib
import re
import shutil
import subprocess
import sys

folder, game = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]


def check(project, work):
    """The tool's output when the project fails, else None. Every project of a build is checked in the
    same place, so the SDK is fetched and compiled once."""
    for old in work.iterdir():
        if old.name not in (f".{game}", "target"):
            shutil.rmtree(old) if old.is_dir() else old.unlink()
    # `copyfile` gives each file a new date: with its old one, Cargo could take it for already compiled.
    shutil.copytree(project, work, copy_function=shutil.copyfile, dirs_exist_ok=True)
    for command in (["cargo", f"{game}-mod", "check"], ["cargo", "check"]):
        # GitHub's Rust setup turns colors on, which would hide a warning from the search below.
        run = subprocess.run(
            command, cwd=work, env={**os.environ, "CARGO_TERM_COLOR": "never"}, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
        # The SDK's own crates may warn; a starter's crate is `mod-<id>`.
        warned = re.search(r"^warning: `mod-[^`]*` .* generated \d+ warning", run.stdout, re.M)
        if run.returncode or warned:
            return run.stdout or f"exit code {run.returncode}, no output"
    return None


builds = sorted(b for b in folder.glob(f"{game}-*") if b.is_dir())
checked, failed = 0, []
for build in builds:
    work = folder / "work" / build.name
    work.mkdir(parents=True, exist_ok=True)
    for project in sorted(p for p in build.iterdir() if p.is_dir()):
        checked += 1
        output = check(project, work)
        print(f"{'FAIL' if output else 'ok  '} {build.name}/{project.name}", flush=True)
        if output:
            failed.append(f"{build.name}/{project.name}")
            print(output, flush=True)
if not checked:
    sys.exit(f"no {game} projects in {folder}")
print(f"{checked} projects, {len(failed)} failed{': ' + ', '.join(failed) if failed else ''}")
sys.exit(bool(failed))
