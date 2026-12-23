"""Packs the `hopper` command with its library, ready to unpack and run.

    cargo build --release --locked -p hopper-cli
    python scripts/package_cli.py --out dist

Writes `hopper-windows-x64.zip` on Windows and `hopper-linux-x64.tar.gz` on Linux, each with one
`hopper` folder inside. Then unpacks it somewhere empty and runs it, so a broken one isn't kept.
"""

import argparse
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
WINDOWS = sys.platform == "win32"
EXE = "hopper.exe" if WINDOWS else "hopper"
README = """\
Hopper on the command line
==========================

Hopper helps port Fabric and NeoForge client mods (Java, Kotlin) to Horizon and
Sunrise mods (Rust). It is not an official Horizon or Sunrise project.

Open a terminal in this folder ({how}), then:

  {run} check https://modrinth.com/mod/commandkeys
      how much of a mod Hopper knows, and what it maps to

  {run} port https://modrinth.com/mod/commandkeys --out commandkeys-horizon
      writes a starter project in Rust; add --target sunrise for Sunrise

  {run}
      every command and option

The commands take the mod's newest file. Add --game 26.3 for the one made for Minecraft
26.3, the version Sunrise is; the newest Horizon is 26.4.1.

Keep the "library" folder next to {exe}: that is what Hopper knows.
To update, download it again and replace this folder.

Guide: https://usehopper.dev/docs#cli
Source: https://github.com/hopper-rust/hopper (this one was built from {commit})
"""


def commit():
    run = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    return run.stdout.strip() or "an unknown commit"


def test(archive):
    """Unpacks the archive into an empty folder and runs it there, as someone who downloads it does."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        shutil.unpack_archive(archive, tmp)
        source = tmp / "source"
        source.mkdir()
        hopper = str(tmp / "hopper" / EXE)
        subprocess.run([hopper, "builds"], cwd=source, check=True, stdout=subprocess.DEVNULL)
        # Loads the library, which it has to find next to itself.
        subprocess.run([hopper, "convert", "."], cwd=source, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="dist", help="the folder the archive goes in")
    ap.add_argument("--hopper", default=str(ROOT / "target" / "release" / EXE), help="the built command")
    a = ap.parse_args()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        folder = pathlib.Path(tmp) / "hopper"
        folder.mkdir()
        shutil.copy2(a.hopper, folder / EXE)
        shutil.copytree(ROOT / "library", folder / "library")
        shutil.copy2(ROOT / "LICENSE", folder / "LICENSE.txt")
        how = "right-click it, Open in Terminal" if WINDOWS else "cd into it"
        text = README.format(how=how, run=".\\hopper" if WINDOWS else "./hopper", exe=EXE, commit=commit())
        (folder / "README.txt").write_text(text, encoding="utf-8")
        name = out / ("hopper-windows-x64" if WINDOWS else "hopper-linux-x64")
        archive = shutil.make_archive(str(name), "zip" if WINDOWS else "gztar", tmp, "hopper")
    test(archive)
    print(f"Wrote {archive} ({pathlib.Path(archive).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
