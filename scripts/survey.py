"""Runs Hopper's checker on the most downloaded Fabric and NeoForge client mods for Minecraft
26.x on Modrinth, and counts what the library doesn't know yet: which classes, members and mixin
targets come up in the most mods. Those are the library entries worth writing first.

    cargo build --release -p hopper-cli
    python scripts/survey.py [--mods 100 | --mods all] [--scope client-only | client | all] [--out survey] [--fresh]

--scope picks the mods: `client-only` (the default) runs on the client and not the server,
`client` also takes mods for both sides, `all` every Fabric and NeoForge mod for 26.x.
--mods all checks every one of them (thousands: hours, best left running on a server).

Each mod's report is kept in <out>/reports/<slug>.json, so a second run only checks new mods
(--fresh checks them all again), and the list of mods in <out>/mods.json, so a stopped run
resumes where it was. --summary-only writes the summary from the reports so far, without
checking anything. The summary goes to <out>/README.md and <out>/survey.json.
It is gentle with Modrinth: one mod at a time, with a pause between them, and it waits and
tries again when Modrinth asks it to slow down."""
import argparse
import collections
import datetime
import itertools
import json
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
API = "https://api.modrinth.com/v2"
USER_AGENT = "hopper-rust/hopper/survey (github.com/hopper-rust/hopper)"
# Names from these packages can get a library entry; others belong to a library mod
# (Cloth Config, Architectury...) the port would depend on.
MAPPABLE = ("net.minecraft.", "com.mojang.", "net.fabricmc.", "net.neoforged.")
# README.md lists at most this many mods, so a big survey's page stays readable.
MOD_TABLE = 500
SCOPE_WORDS = {"client-only": "client mods", "client": "mods that run on the client", "all": "mods"}


# Which mods each --scope takes, as Modrinth search facets.
SCOPES = {
    "client-only": [["client_side:required"], ["server_side:optional", "server_side:unsupported"]],
    "client": [["client_side:required", "client_side:optional"]],
    "all": [],
}
# Modrinth's search pages stop this far in: bigger lists are fetched in smaller pieces.
SEARCH_DEPTH = 9000
SPLITS = [[f"{side}_side:{need}"] for side in ("client", "server") for need in ("required", "optional", "unsupported")]


def get(path, **query):
    """Modrinth's JSON answer, waiting and trying again when it asks to slow down or fails for a moment."""
    url = f"{API}{path}?{urllib.parse.urlencode(query)}" if query else f"{API}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500 or attempt == 5:
                raise
            wait = int(e.headers.get("X-Ratelimit-Reset") or 0) or 30 * (attempt + 1)
        except (urllib.error.URLError, TimeoutError):
            if attempt == 5:
                raise
            wait = 30 * (attempt + 1)
        print(f"  Modrinth: waiting {wait} s", flush=True)
        time.sleep(wait)


def search(facets, count):
    """Up to `count` mods for these facets, most downloaded first."""
    mods = []
    while len(mods) < count and len(mods) < SEARCH_DEPTH:
        page = get("/search", facets=json.dumps(facets), index="downloads", limit=min(100, count - len(mods)), offset=len(mods))
        hits = page["hits"]
        if not hits:
            break
        mods += [{"slug": h["slug"], "title": h["title"], "downloads": h["downloads"]} for h in hits]
    return mods


def top_mods(count, scope):
    """The most downloaded mods for 26.x with a Fabric or NeoForge file, most downloaded first."""
    versions = [v["version"] for v in get("/tag/game_version") if v["version"].startswith("26.") and v["version_type"] == "release"]
    base = [["project_type:mod"], *SCOPES[scope]]
    loaders = ["categories:fabric", "categories:neoforge"]
    whole = [*base, loaders, [f"versions:{v}" for v in versions]]
    if count <= SEARCH_DEPTH:
        return search(whole, count), versions
    # Too many for one search: one per loader and version, and a piece still too big is split by
    # where the mod runs, then put together.
    found = {}
    for loader in loaders:
        for v in versions:
            piece = [*base, [loader], [f"versions:{v}"]]
            got = search(piece, count)
            if len(got) >= SEARCH_DEPTH:
                for split in SPLITS:
                    got += search([*piece, split], count)
            for m in got:
                found[m["slug"]] = m
    mods = sorted(found.values(), key=lambda m: -m["downloads"])
    return mods[:count], versions


def check(exe, slug, library=None):
    """Hopper's report for a mod, or an error. Waits and tries again when Modrinth asks to slow down."""
    cmd = [str(exe), "check", slug, "--json", "--all"] + (["--library", library] if library else [])
    for attempt in range(3):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=300)
        except subprocess.TimeoutExpired:
            return {"error": "timed out"}
        if r.returncode == 0:
            return json.loads(r.stdout)
        text = (r.stderr or r.stdout).strip()
        error = text.splitlines()[-1] if text else f"exit {r.returncode}"
        if "429" not in error or attempt == 2:
            return {"error": error}
        print("  Modrinth: waiting 60 s", flush=True)
        time.sleep(60)


def row_of(mod, report):
    """What survey.json keeps of a mod's report: the verdict and what decided it. A number that is 0
    and an empty list are left out, to keep the file small; `classes` is there when the mod was read."""
    scan = report.get("scan") or {}
    row = {
        **mod,
        "verdict": report.get("verdict") or "error",
        "loader": scan.get("loader"),
        "unknown": len(scan.get("unknown", [])),
        "error": report.get("error"),
    }
    if not scan:
        return row
    found = collections.Counter(m["status"] for m in scan.get("mapped", []))
    more = {
        "direct": found["direct"],
        "partial": found["partial"],
        "missing": found["missing"],
        "unknown_mixins": len(scan.get("unknown_mixins", [])),
        # The mods it requires that Hopper doesn't know, and the packages of the code Hopper didn't read.
        "needs": [q["id"] for q in scan.get("requires", []) if not q["known"]],
        "uses": [o["package"] for o in scan.get("other_code", [])],
    }
    return {**row, "version": scan.get("version"), "classes": scan.get("classes", 0), **{k: v for k, v in more.items() if v}}


def package(cls):
    """The package a class is counted under, as Hopper's report names them: its first three names."""
    names = list(itertools.takewhile(lambda n: not n[:1].isupper(), cls.split(".")))[:3]
    return ".".join(names) or cls


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--mods", default="100", help="how many mods, or `all`")
    ap.add_argument("--scope", choices=list(SCOPES), default="client-only")
    ap.add_argument("--out", default="survey")
    ap.add_argument("--fresh", action="store_true")
    ap.add_argument("--summary-only", action="store_true", help="write the summary from the reports so far")
    ap.add_argument("--pause", type=float, default=1.0, help="seconds between two mods")
    ap.add_argument("--library", help="the library folder (default: the one next to hopper, or ./library)")
    ap.add_argument("--compare", help="an earlier survey.json: the report shows the verdicts before and after")
    ap.add_argument("--hopper", default=str(root / "target" / "release" / ("hopper.exe" if sys.platform == "win32" else "hopper")))
    a = ap.parse_args()
    # Absolute: a bare `./hopper` would be looked up on PATH when it's run.
    exe = pathlib.Path(a.hopper).resolve()
    if not exe.exists() and not a.summary_only:
        sys.exit(f"{exe} not found: run `cargo build --release -p hopper-cli` first")
    count = sys.maxsize if a.mods == "all" else int(a.mods)
    out = pathlib.Path(a.out)
    reports = out / "reports"
    reports.mkdir(parents=True, exist_ok=True)

    # The mod list is kept, so a stopped run resumes on the same list.
    listed = out / "mods.json"
    saved = json.loads(listed.read_text(encoding="utf-8")) if listed.exists() else None
    if saved and (a.summary_only or (saved.get("scope") == a.scope and saved.get("asked") == a.mods and not a.fresh)):
        mods, versions = saved["mods"], saved["game_versions"]
    else:
        mods, versions = top_mods(count, a.scope)
        listed.write_text(json.dumps({"scope": a.scope, "asked": a.mods, "game_versions": versions, "mods": mods}), encoding="utf-8", newline="\n")
    print(f"{len(mods)} mods ({a.scope}) for Minecraft {', '.join(versions)}", flush=True)
    for i, m in enumerate(mods, 1):
        path = reports / f"{m['slug']}.json"
        if a.summary_only or (path.exists() and not a.fresh):
            continue
        report = check(exe, m["slug"], a.library)
        path.write_text(json.dumps(report, indent=1), encoding="utf-8", newline="\n")
        print(f"[{i}/{len(mods)}] {m['slug']}: {report.get('verdict', report.get('error'))}", flush=True)
        time.sleep(a.pause)
    # With --summary-only, only the mods checked so far.
    mods = [m for m in mods if (reports / f"{m['slug']}.json").exists()]

    verdicts = collections.Counter()
    classes = collections.defaultdict(set)  # class -> mods using it
    members = collections.defaultdict(set)  # Class#member -> mods
    mixins = collections.defaultdict(set)  # mixin target -> mods
    required = collections.defaultdict(set)  # id of a mod the library doesn't map -> mods requiring it
    others = collections.defaultdict(set)  # package of another mod or a library -> mods using it
    missing = collections.defaultdict(set)  # library entry with no API yet -> mods
    rows = []
    for m in mods:
        r = json.loads((reports / f"{m['slug']}.json").read_text(encoding="utf-8"))
        row = row_of(m, r)
        rows.append(row)
        verdicts[row["verdict"]] += 1
        scan = r.get("scan") or {}
        for u in scan.get("unknown", []):
            classes[u["class"]].add(m["slug"])
            if not u["class"].startswith(MAPPABLE):
                others[package(u["class"])].add(m["slug"])
            # `mod$name`: added by the mod's own mixin, not Minecraft's.
            for name in (n for n in u.get("members", []) if "$" not in n):
                members[f"{u['class']}#{name.split('(')[0]}"].add(m["slug"])
        for t in scan.get("unknown_mixins", []):
            mixins[t].add(m["slug"])
        for name in row.get("uses", []):
            others[name].add(m["slug"])
        for name in row.get("needs", []):
            required[name].add(m["slug"])
        for entry in scan.get("mapped", []):
            if entry["status"] == "missing":
                missing[entry["entry"]].add(m["slug"])

    def ranked(d, mappable_only=False):
        items = [(k, len(v)) for k, v in d.items() if not mappable_only or k.startswith(MAPPABLE)]
        return sorted(items, key=lambda kv: (-kv[1], kv[0]))

    summary = {
        "date": datetime.date.today().isoformat(),
        "scope": a.scope,
        "game_versions": versions,
        "mods": rows,
        "verdicts": dict(verdicts),
        # The top of each list: the long tail of names one mod uses stays in reports/.
        "unknown_classes": ranked(classes)[:300],
        "unknown_members": ranked(members)[:300],
        "unknown_mixins": ranked(mixins)[:300],
        "missing_apis": ranked(missing)[:300],
        "required_mods": ranked(required)[:300],
        "other_code": ranked(others)[:300],
    }
    (out / "survey.json").write_text(json.dumps(summary, indent=1), encoding="utf-8", newline="\n")

    names = {"easy": "easy", "partial": "partial", "needs_a_person": "hard", "cant_port": "can't port (license)", "error": "error"}
    lines = [
        "# Library survey",
        "",
        f"Hopper's checker run on the {len(mods)} most downloaded Fabric and NeoForge {SCOPE_WORDS[a.scope]} for Minecraft 26.x on Modrinth, on {summary['date']}, by `scripts/survey.py`. It counts the names the library doesn't know yet in the mods Hopper may port, so the entries worth writing first are at the top.",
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
    lines += ["", "## Library mods the ports would depend on", "", "Packages of code from other mods and libraries (config libraries, APIs), by how many mods use them.", "", "| Package | Mods |", "| --- | --- |"]
    lines += [f"| `{p}` | {n} |" for p, n in ranked(others)[:40]]
    if required:
        lines += ["", "## Other mods they require", "", "Mods the library doesn't map yet, by their id and how many mods can't run without them.", "", "| Mod id | Mods |", "| --- | --- |"]
        lines += [f"| `{q}` | {n} |" for q, n in ranked(required)[:40]]
    lines += ["", "## Mapped, but no Horizon API yet", "", "| Library entry | Mods |", "| --- | --- |"]
    lines += [f"| `{e}` | {n} |" for e, n in ranked(missing)[:20]]
    lines += ["", "## Mods", ""]
    if len(rows) > MOD_TABLE:
        lines += [f"The {MOD_TABLE} most downloaded; all {len(rows):,} are in `survey.json`.", ""]
    lines += ["| Mod | Downloads | Loader | Verdict | Unknown names |", "| --- | --- | --- | --- | --- |"]
    for r in rows[:MOD_TABLE]:
        verdict = names.get(r["verdict"], r["verdict"]) + (f": {r['error']}" if r["error"] else "")
        lines.append(f"| [{r['title']}](https://modrinth.com/mod/{r['slug']}) | {r['downloads']:,} | {r['loader'] or ''} | {verdict} | {r['unknown'] + r.get('unknown_mixins', 0)} |")
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {out / 'README.md'}: " + ", ".join(f"{v} {names.get(k, k)}" for k, v in verdicts.items()))


if __name__ == "__main__":
    main()
