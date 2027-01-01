"""Regenerate the Blood CLI catalog from pinned upstream data (Python 3.11+)."""
import sys
from pathlib import Path
import re
import tomllib

upstream = Path(sys.argv[1])
out = Path(__file__).with_name("catalog_data.blood")
parts = ["// Generated from Hopper core/data build TOML files; oldest first.", "namespace hopper.cli", "", "pub fn catalog(g: Game) -> Vec<Build> {", "    if g == .Horizon {"]
for idx, (target, rel) in enumerate((("horizon", "core/data/builds.toml"), ("sunrise", "core/data/sunrise/builds.toml"))):
    if idx:
        parts.append("    } else {")
    rows = tomllib.loads((upstream / rel).read_text(encoding="utf-8"))["build"]
    if not rows:
        raise ValueError(f"empty catalog: {rel}")
    parts.append("        let out = Vec.new<Build>()")
    for row in rows:
        commit, date, game = row[target], row["date"], row["game"]
        if not re.fullmatch(r"[a-f0-9]+", commit) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date) or not re.fullmatch(r"[A-Za-z0-9.+_-]+", game):
            raise ValueError(f"unexpected source value in {row.keys()}")
        parts.append(f'        out.push(Build {{ commit: "{commit}", date: "{date}", game: "{game}" }})')
    parts.append("        move out")
parts.extend(["    }", "}"])
out.write_text("\n".join(parts) + "\n", encoding="utf-8")
