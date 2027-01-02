#!/usr/bin/env python3
"""Benchmark two compiled Blood checker versions on a bounded synthetic scan.

No downloaded mods, no in-game execution, and no real Minecraft bytecode.
Both executables must expose Hopper's existing --jar-report route.
"""
import argparse
import hashlib
import json
from pathlib import Path
import statistics
import struct
import subprocess
import tempfile
import time
import zipfile


def java_class(name, owner, member):
    u2 = lambda i: struct.pack(">H", i)

    def utf8(value):
        raw = value.encode()
        return bytes([1]) + u2(len(raw)) + raw

    return (bytes.fromhex("cafebabe000000410009")
            + utf8(name) + bytes.fromhex("070001")
            + utf8(owner) + bytes.fromhex("070003")
            + utf8(member) + utf8("()V")
            + bytes.fromhex("0c000500060a00040007")
            + u2(33) + u2(2) + u2(0) * 5)


def fixture(path, count):
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as jar:
        def put(name, content):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            jar.writestr(info, content)
        put("fabric.mod.json", json.dumps({
            "id": "core_bench", "version": "1.0.0",
            "name": "Core bench", "license": "MIT",
        }))
        for i in range(count):
            name = f"qa/Generated{i}"
            put(name + ".class", java_class(name, f"net/minecraft/Generated{i}", "test"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path, required=True)
    parser.add_argument("--after", type=Path, required=True)
    parser.add_argument("--classes", type=int, default=5000, choices=range(1, 10001), metavar="1..10000")
    parser.add_argument("--trials", type=int, default=3, choices=range(1, 21), metavar="1..20")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    paths = {"before": args.before.resolve(), "after": args.after.resolve()}
    samples = {name: [] for name in paths}
    digests = []
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        jar, library = folder / "synthetic.jar", folder / "empty.json"
        library.write_text("[]")
        fixture(jar, args.classes)
        for i in range(args.trials + 1):
            order = ["before", "after"] if i % 2 == 0 else ["after", "before"]
            for name in order:
                start = time.perf_counter()
                proc = subprocess.run([paths[name], library, "--jar-report", jar, "MIT"],
                                      capture_output=True, check=True, timeout=120)
                elapsed = time.perf_counter() - start
                report = json.loads(proc.stdout)
                assert report["scan"]["classes"] == args.classes
                assert len(report["scan"]["unknown"]) == args.classes
                digests.append(hashlib.sha256(proc.stdout).hexdigest())
                if i:  # One discarded warm-up per executable.
                    samples[name].append(elapsed)
        assert len(set(digests)) == 1, "Before/after report bytes differ"
        medians = {name: statistics.median(values) for name, values in samples.items()}
        summary = {
            "fixture": f"synthetic {args.classes} distinct JVM classes, one mapped-namespace "
                       "reference plus owner each; no library mappings, fresh process, one "
                       f"warmup each, {args.trials} timed trials alternating order",
            "fixture_bytes": jar.stat().st_size,
            "sha256_report": digests[0],
            "samples_s": samples, "median_s": medians,
            "classes": args.classes, "same_output": True,
            "speedup": medians["before"] / medians["after"],
        }
        data = json.dumps(summary, indent=2) + "\n"
        if args.out:
            args.out.write_text(data)
        print(data, end="")


if __name__ == "__main__":
    main()
