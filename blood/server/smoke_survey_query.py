#!/usr/bin/env python3
"""Actual localhost survey HTTP parity: before/after Blood vs original Rust.

No outside requests, mod fetch, or cache. Both Blood executables must be built
in release mode from the same pinned mapping/survey data. The fixture checks
the read-only survey route only; it does not relax network request validation.
"""
import argparse
import contextlib
import http.client
import json
import pathlib
import signal
import socket
import subprocess
import tempfile
import time
import urllib.parse

p = argparse.ArgumentParser()
p.add_argument("before", type=pathlib.Path)
p.add_argument("after", type=pathlib.Path)
p.add_argument("rust", type=pathlib.Path)
p.add_argument("root", type=pathlib.Path)
p.add_argument("--out", type=pathlib.Path, required=True)
a = p.parse_args()
root = a.root.resolve()


def request(port, target):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=15)
    try:
        conn.request("GET", target)
        reply = conn.getresponse()
        body = reply.read()
        try:
            payload = json.loads(body)
        except (ValueError, UnicodeDecodeError):
            payload = {"raw_body": body.decode(errors="replace")}
        return reply.status, reply.getheader("cache-control"), payload
    finally:
        conn.close()


@contextlib.contextmanager
def run_server(binary):
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    with tempfile.TemporaryFile() as log:
        proc = subprocess.Popen(
            [binary.resolve(), "--listen", f"127.0.0.1:{port}", "--library", root / "library", "--no-cache"],
            cwd=root, stdout=log, stderr=log, start_new_session=True,
        )
        try:
            for _ in range(300):
                if proc.poll() is not None:
                    log.seek(0)
                    raise RuntimeError(log.read().decode(errors="replace"))
                try:
                    if request(port, "/api/builds")[0] == 200:
                        break
                except OSError:
                    pass
                time.sleep(0.1)
            else:
                raise RuntimeError(f"listener did not start: {binary}")
            yield port
        finally:
            if proc.poll() is None:
                proc.send_signal(signal.SIGTERM)
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=10)


def short(result):
    status, cache, body = result
    summary = {"status": status, "cache_control": cache}
    if status == 200:
        summary["total"] = body["total"]
        summary["returned"] = len(body["mods"])
    else:
        summary["error"] = body.get("error", body.get("raw_body"))
    return summary


cases = [
    "", "q", "q=", "q=%20", "q=sodium", "q=mining+NO+cooldown", "q=sodium&unused=ok",
    "unused=ok&q=sodium&unused=duplicate", "q=sodium&unused=%FF", "unused=%ZZ&q=sodium",
    "q=sodium&%FF=ignored", "q=abc%", "q=abc%2", "q=abc%ZZ", "q=%FF", "q=%E2%82",
    "q=%C0%AF", "q=%ED%A0%80", "q=%F0%9F%98%80", "%71=sodium", "%71=sodium&q=iris",
    "q=sodium&q=iris", "Q=sodium", "x=sodium", "&&q=sodium&&", "q=sodium%26iris",
    "q=mod%3Dmenu", "q=mod%2Bmenu", "q=mod+menu", "q=a", "q=e", "q=mod", "q=the",
]
survey = json.loads((root / "survey/all/survey.json").read_text())
popular = sorted(survey["mods"], key=lambda row: -row["downloads"])[:12]
for row in popular:
    cases.append(urllib.parse.urlencode({"q": row["slug"]}))
    cases.append(urllib.parse.urlencode({"q": row["title"]}))
unicode_title = [row for row in survey["mods"] if not row["title"].isascii()][:8]
for row in unicode_title:
    cases.append(urllib.parse.urlencode({"q": row["title"]}))
cases = list(dict.fromkeys(cases))
# The pinned Blood HTTP parser rejects syntactically invalid %-escapes before
# dispatch. Do not weaken that dependency or pretend these are handler cases.
parser_boundary = {"unused=%ZZ&q=sodium", "q=abc%", "q=abc%2", "q=abc%ZZ"}

with run_server(a.before) as old, run_server(a.after) as new, run_server(a.rust) as rust:
    observed = []
    for query in cases:
        target = "/api/survey/find" + ("?" + query if query else "")
        old_reply, new_reply, original_reply = (request(port, target) for port in (old, new, rust))
        if query in parser_boundary:
            assert old_reply == new_reply and new_reply[0] == 400 and original_reply[0] == 200, (target,new_reply,original_reply)
        else:
            assert new_reply == original_reply, (target, short(new_reply), short(original_reply))
        observed.append({"query": query, "before_matches_rust": old_reply == original_reply,
                         "after_matches_rust": new_reply == original_reply, "strict_parser_boundary": query in parser_boundary,
                         "before": short(old_reply), "after": short(new_reply)})
    original_page = request(rust, "/api/survey")
    assert original_page == request(old, "/api/survey") == request(new, "/api/survey")
    benchmark = {}
    for q in ("a", "e", "mod"):
        target = "/api/survey/find?q=" + q
        expected = request(rust, target)
        times = {"before": [], "after": []}
        for port in (old, new):
            for _ in range(3):
                assert request(port, target) == expected
        for i in range(11):
            order = (("before", old), ("after", new)) if i % 2 else (("after", new), ("before", old))
            for mode, port in order:
                start = time.perf_counter_ns()
                actual = request(port, target)
                times[mode].append((time.perf_counter_ns() - start) / 1e6)
                assert actual == expected
        benchmark[q] = {"total": expected[2]["total"], "samples_ms": times,
                        "p50_ms": {mode: sorted(values)[len(values) // 2] for mode, values in times.items()}}

result = {"survey_entries": len(survey["mods"]), "query_cases": len(cases),
          "previous_mismatches": sum(not row["before_matches_rust"] for row in observed),
          "after_exact": sum(row["after_matches_rust"] for row in observed),
          "strict_parser_boundaries": len(parser_boundary), "entire_survey_page_exact": True,
          "cases": observed, "blood_release_loopback_search_benchmark": benchmark}
a.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "cases"}, indent=2))
