#!/usr/bin/env python3
"""Read-only current ledger triage: draftability of source, not production parity."""
import argparse
import collections
import csv
import json
import pathlib
import subprocess


def indexed(candidates):
    canonical = collections.defaultdict(list)
    aliases = collections.defaultdict(list)
    for candidate in candidates:
        canonical[candidate["rust_symbol"]].append(candidate)
        if alias := candidate.get("trait_ledger_alias"):
            aliases[alias].append(candidate)
    return canonical, aliases


def resolve(row, canonical, aliases):
    name = row["rust_symbol"]
    exact = canonical.get(name, [])
    if len(exact) == 1:
        return exact[0], "canonical"
    if exact:
        return None, "ambiguous canonical symbol"
    # The compact human ledger drops generic arguments in trait impls. Never
    # accept a compact spelling on its own: require a unique AST-derived
    # alias in this file AND the same fn-token line in the pinned source.
    candidates = aliases.get(name, [])
    if len(candidates) > 1:
        return None, "ambiguous trait alias"
    if candidates and str(candidates[0]["declaration_line"]) == row["rust_line"]:
        return candidates[0], "unique_trait_alias_and_line"
    return None, "trait alias moved" if candidates else "no exact symbol or independently anchored trait alias"


def main():
    parser = argparse.ArgumentParser()
    for key in ("assistant", "root", "ledger", "out"):
        parser.add_argument("--" + key, required=True, type=pathlib.Path)
    args = parser.parse_args()
    groups = collections.defaultdict(list)
    with args.ledger.open() as input_rows:
        for row in csv.DictReader(input_rows, delimiter="\t"):
            if row["status"] in ("partial", "unverified", "not-ported"):
                groups[row["rust_file"]].append(row)

    rows, drafts, unmatched, issues = [], [], [], collections.Counter()
    for path, group in groups.items():
        error = None
        if not (args.root / path).is_file():
            error = "source_missing"
        else:
            command = [args.assistant, "draft-all", args.root, path, "hopper.drafts"]
            result = subprocess.run(command, capture_output=True, text=True, timeout=30)
            if result.returncode:
                error = result.stderr[:240]
        if error is not None:
            unmatched.extend({"rust_file": path, "rust_symbol": r["rust_symbol"], "reason": error} for r in group)
            continue
        index = indexed(json.loads(result.stdout))
        for row in group:
            candidate, match = resolve(row, *index)
            if not candidate:
                unmatched.append({"rust_file": path, "rust_symbol": row["rust_symbol"], "reason": match})
                continue
            draft = candidate["draft"]
            issues.update(issue["construct"] for issue in draft["issues"])
            record = {
                "ledger_id": candidate["ledger_id"], "rust_file": path, "rust_symbol": row["rust_symbol"],
                "canonical_symbol": candidate["rust_symbol"], "match": match, "ledger_status": row["status"],
                "draft_status": draft["status"], "start_line": candidate["start_line"],
                "issues": draft["issues"][:3], "issue_count": len(draft["issues"]),
            }
            rows.append(record)
            if draft["status"] == "draft":
                drafts.append({**record, "blood": draft["blood"]})
    result = {"classification": "draftability only, no parity claims", "matched": len(rows), "unmatched": unmatched,
              "draftable": drafts, "issue_classes": issues, "records": rows}
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"matched": len(rows), "draftable": len(drafts), "unmatched": len(unmatched),
                      "issue_classes": issues}, indent=2))


if __name__ == "__main__":
    main()
