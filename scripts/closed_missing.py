"""Lists the library entries that are `missing` on Horizon while the Horizon issue they link is closed.

    python scripts/closed_missing.py

Run it after a new Horizon build (CONTRIBUTING.md): an entry whose issue was closed is often one the new
SDK now has an API for, so read the SDK and rewrite it. A closed issue can also mean the request was turned
down: the entry may then stay `missing`, with the issue left out of it.

An entry links its issue in `missing` under `[to]`, or anywhere in its notes. The issues are read from
GitHub's API without signing in, which allows 60 reads an hour; set GITHUB_TOKEN (or GH_TOKEN) for more.
"""
import json
import os
import pathlib
import re
import sys
import tomllib
import urllib.error
import urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
ISSUE = re.compile(r"github\.com/horizon-rust/horizon/issues/(\d+)")


def entries():
    """(path, issue numbers) of every entry that is missing on Horizon and links an issue."""
    for path in sorted((root / "library").rglob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        info = data.get("info", {})
        if info.get("status") != "missing":
            continue
        text = " ".join(str(v) for v in (data.get("to", {}).get("missing", ""), info.get("notes", "")))
        issues = sorted({int(n) for n in ISSUE.findall(text)})
        yield path.relative_to(root).as_posix(), issues


def issue(number):
    request = urllib.request.Request(
        f"https://api.github.com/repos/horizon-rust/horizon/issues/{number}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "hopper-closed-missing"},
    )
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def main():
    found = list(entries())
    linked = [(path, issues) for path, issues in found if issues]
    links = "links" if len(linked) == 1 else "link"
    print(f"{len(found)} entries are missing on Horizon; {len(linked)} of them {links} a Horizon issue.")
    states = {}
    for number in sorted({n for _, issues in linked for n in issues}):
        try:
            states[number] = issue(number)
        except (urllib.error.URLError, TimeoutError) as error:
            sys.exit(f"Couldn't read issue #{number}: {error}")
    closed = 0
    for path, issues in linked:
        for number in issues:
            data = states[number]
            if data.get("state") != "closed":
                continue
            closed += 1
            why = data.get("state_reason") or "closed"
            print(f"{path}: #{number} {why} {data.get('closed_at', '')[:10]}: {data.get('title', '')}")
    print(f"{closed} closed." if closed else "None of their issues is closed.")


if __name__ == "__main__":
    main()
