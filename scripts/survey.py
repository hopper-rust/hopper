"""Runs Hopper's checker on the most downloaded Fabric and NeoForge client mods for Minecraft
26.x on Modrinth, and counts what the library doesn't know yet: which classes, members and mixin
targets come up in the most mods. Those are the library entries worth writing first.

    cargo build --release -p hopper-cli
    python scripts/survey.py [--mods 100] [--out survey] [--fresh]

Each mod's report is kept in <out>/reports/<slug>.json, so a second run only checks new mods
(--fresh checks them all again). The summary goes to <out>/README.md and <out>/survey.json.
It is gentle with Modrinth: one mod at a time, with a pause between them."""
import argparse
import collections
import datetime
import json
import pathlib
import subprocess
import sys
import time
import urllib.parse
import urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.modrinth.com/v2"
USER_AGENT = "hopper-rust/hopper/survey (github.com/hopper-rust/hopper)"
# Names from these packages can get a library entry; others belong to a library mod
# (Cloth Config, Architectury...) the port would depend on.
MAPPABLE = ("net.minecraft.", "com.mojang.", "net.fabricmc.", "net.neoforged.")


def get(path, **query):
    url = f"{API}{path}?{urllib.parse.urlencode(query)}" if query else f"{API}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def top_mods(count):
    """The most downloaded client mods for 26.x with a Fabric or NeoForge file, most downloaded first."""
    versions = [v["version"] for v in get("/tag/game_version") if v["version"].startswith("26.") and v["version_type"] == "release"]
    facets = [
        ["project_type:mod"],
        ["categories:fabric", "categories:neoforge"],
        ["client_side:required"],
        ["server_side:optional", "server_side:unsupported"],
        [f"versions:{v}" for v in versions],
    ]
    mods = []
    while len(mods) < count:
        page = get("/search", facets=json.dumps(facets), index="downloads", limit=min(100, count - len(mods)), offset=len(mods))
        hits = page["hits"]
        if not hits:
            break
        mods += [{"slug": h["slug"], "title": h["title"], "downloads": h["downloads"]} for h in hits]
    return mods, versions


def check(exe, slug):
    """Hopper's report for a mod, or an error."""
    try:
        r = subprocess.run([str(exe), "check", slug, "--json", "--all"], capture_output=True, text=True, encoding="utf-8", timeout=300)
    except subprocess.TimeoutExpired:
        return {"error": "timed out"}
    if r.returncode != 0:
        return {"error": (r.stderr or r.stdout).strip().splitlines()[-1] if (r.stderr or r.stdout).strip() else f"exit {r.returncode}"}
    return json.loads(r.stdout)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--mods", type=int, default=100)
    ap.add_argument("--out", default="survey")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--compare", help="an earlier survey.json: the report shows the verdicts before and after")
    ap.add_argument("--hopper", default=str(root / "target" / "release" / ("hopper.exe" if sys.platform == "win32" else "hopper")))
    a = ap.parse_args()
    exe = pathlib.Path(a.hopper)
    if not exe.exists():
        sys.exit(f"{exe} not found: run `cargo build --release -p hopper-cli` first")
    out = pathlib.Path(a.out)
    reports = out / "reports"
    reports.mkdir(parents=True, exist_ok=True)

    mods, versions = top_mods(a.mods)
    print(f"{len(mods)} mods for Minecraft {', '.join(versions)}")
    for i, m in enumerate(mods, 1):
        path = reports / f"{m['slug']}.json"
        if path.exists() and not a.fresh:
            continue
        report = check(exe, m["slug"])
        path.write_text(json.dumps(report, indent=1), encoding="utf-8", newline="\n")
        print(f"[{i}/{len(mods)}] {m['slug']}: {report.get('verdict', report.get('error'))}")
        time.sleep(1)

    verdicts = collections.Counter()
    classes = collections.defaultdict(set)  # class -> mods using it
    members = collections.defaultdict(set)  # Class#member -> mods
    mixins = collections.defaultdict(set)  # mixin target -> mods
    missing = collections.defaultdict(set)  # library entry with no API yet -> mods
    rows = []
    for m in mods:
        r = json.loads((reports / f"{m['slug']}.json").read_text(encoding="utf-8"))
        verdict = r.get("verdict") or "error"
        verdicts[verdict] += 1
        scan = r.get("scan") or {}
        unknown = scan.get("unknown", [])
        for u in unknown:
            classes[u["class"]].add(m["slug"])
            # `mod$name`: added by the mod's own mixin, not Minecraft's.
            for name in (n for n in u.get("members", []) if "$" not in n):
                members[f"{u['class']}#{name.split('(')[0]}"].add(m["slug"])
        for t in scan.get("unknown_mixins", []):
            mixins[t].add(m["slug"])
        for row in scan.get("mapped", []):
            if row["status"] == "missing":
                missing[row["entry"]].add(m["slug"])
        rows.append({**m, "verdict": verdict, "loader": scan.get("loader"), "unknown": len(unknown), "error": r.get("error")})

    def ranked(d, mappable_only=False):
        items = [(k, len(v)) for k, v in d.items() if not mappable_only or k.startswith(MAPPABLE)]
        return sorted(items, key=lambda kv: (-kv[1], kv[0]))

    summary = {
        "date": datetime.date.today().isoformat(),
        "game_versions": versions,
        "mods": rows,
        "verdicts": dict(verdicts),
        # The top of each list: the long tail of names one mod uses stays in reports/.
        "unknown_classes": ranked(classes)[:300],
        "unknown_members": ranked(members)[:300],
        "unknown_mixins": ranked(mixins)[:300],
        "missing_apis": ranked(missing)[:300],
    }
    (out / "survey.json").write_text(json.dumps(summary, indent=1), encoding="utf-8", newline="\n")

    names = {"easy": "easy", "partial": "partial", "needs_a_person": "needs a person", "cant_port": "can't port (license)", "error": "error"}
    lines = [
        "# Library survey",
        "",
        f"Hopper's checker run on the {len(mods)} most downloaded Fabric and NeoForge client mods for Minecraft 26.x on Modrinth, on {summary['date']}, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.",
        "",
        "## Verdicts",
        "",
        "| Verdict | Mods |",
        "| --- | --- |",
        *[f"| {names.get(k, k)} | {v} |" for k, v in sorted(verdicts.items(), key=lambda kv: -kv[1])],
        "",
    ]
    if a.compare:
        before = json.loads(pathlib.Path(a.compare).read_text(encoding="utf-8"))
        was = {m["slug"]: m for m in before["mods"]}
        order = ["easy", "partial", "needs_a_person", "cant_port", "error"]
        lines += [
            f"## Before and after (since {before['date']})",
            "",
            "| Verdict | Before | After |",
            "| --- | --- | --- |",
            *[f"| {names.get(k, k)} | {before['verdicts'].get(k, 0)} | {verdicts.get(k, 0)} |" for k in order if before["verdicts"].get(k) or verdicts.get(k)],
            "",
        ]
        moved = [(r, was[r["slug"]]) for r in rows if r["slug"] in was and was[r["slug"]]["verdict"] != r["verdict"]]
        if moved:
            lines += ["Mods whose verdict changed:", ""]
            lines += [f"- [{r['title']}](https://modrinth.com/mod/{r['slug']}): {names.get(w['verdict'], w['verdict'])} → {names.get(r['verdict'], r['verdict'])}" for r, w in moved]
            lines.append("")
        fewer = sum(max(0, was[r["slug"]]["unknown"] - r["unknown"]) for r in rows if r["slug"] in was)
        lines += [f"Unknown classes across all mods: {sum(m['unknown'] for m in before['mods'])} before, {sum(r['unknown'] for r in rows)} after ({fewer} fewer).", ""]
    lines += [
        "## Unknown Minecraft, Fabric and NeoForge classes",
        "",
        "In how many mods each one comes up, with its members used most.",
        "",
        "| Class | Mods | Members used most |",
        "| --- | --- | --- |",
    ]
    for cls, n in ranked(classes, True)[:60]:
        top = [f"`{k.split('#', 1)[1]}` ({len(v)})" for k, v in sorted(members.items(), key=lambda kv: -len(kv[1])) if k.startswith(cls + "#")][:6]
        lines.append(f"| `{cls}` | {n} | {', '.join(top)} |")
    lines += ["", "## Unknown mixin targets", "", "| Target | Mods |", "| --- | --- |"]
    lines += [f"| `{t}` | {n} |" for t, n in ranked(mixins, True)[:30]]
    lines += ["", "## Library mods the ports would depend on", "", "Classes from other mods (config libraries, APIs), by how many mods use them.", "", "| Class | Mods |", "| --- | --- |"]
    lines += [f"| `{c}` | {n} |" for c, n in [(c, n) for c, n in ranked(classes) if not c.startswith(MAPPABLE)][:20]]
    lines += ["", "## Mapped, but no Horizon API yet", "", "| Library entry | Mods |", "| --- | --- |"]
    lines += [f"| `{e}` | {n} |" for e, n in ranked(missing)[:20]]
    lines += ["", "## Mods", "", "| Mod | Downloads | Loader | Verdict | Unknown classes |", "| --- | --- | --- | --- | --- |"]
    for r in rows:
        verdict = names.get(r["verdict"], r["verdict"]) + (f": {r['error']}" if r["error"] else "")
        lines.append(f"| [{r['title']}](https://modrinth.com/mod/{r['slug']}) | {r['downloads']:,} | {r['loader'] or ''} | {verdict} | {r['unknown']} |")
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {out / 'README.md'}: " + ", ".join(f"{v} {names.get(k, k)}" for k, v in verdicts.items()))


if __name__ == "__main__":
    main()
