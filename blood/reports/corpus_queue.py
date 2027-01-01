#!/usr/bin/env python3
"""Turn a real original converter differential into reviewable agent packets.

Classification is lexical triage, not Java typing or evidence of a valid mod.
The input capture is matched by digest to the receipt; no sources are rewritten,
executed or promoted. Counts never override full report or behavioral review.
"""
from __future__ import annotations
import argparse
import collections
import hashlib
import json
import pathlib
import re

SCHEMA = "hopper-original-corpus-queue-v1"
SIGNALS = [
    ("config-read-write", r"\b(?:AutoConfig|ConfigHolder|ConfigData|ConfigScreen|ConfigEntry|ModConfig)\b"),
    ("mixin", r"@(?:Mixin|Inject|Redirect|ModifyArg|ModifyVariable|ModifyConstant|Shadow|Unique)\b"),
    ("commands", r"\b(?:CommandRegistrationCallback|ClientCommandRegistrationCallback|Brigadier|CommandDispatcher|LiteralArgumentBuilder|CommandContext|ClientCommandManager)\b"),
    ("keys", r"\b(?:KeyMapping|KeyBinding|KeyBindingHelper|KeyMappingHelper|GLFW)\b"),
    ("rendering", r"\b(?:GuiGraphics|HudRenderCallback|RenderSystem|MatrixStack|PoseStack|DrawContext|RenderLayer|Sprite|TextureAtlas|InGameHud|GuiRenderEvents)\b"),
    ("retained-state", r"\b(?:AtomicBoolean|AtomicInteger|AtomicLong|static\s+(?:final\s+)?(?:boolean|int|long|double|float|String|Map|List|Set)\s+\w+)\b"),
    ("callbacks", r"\b(?:ClientTickEvents|ServerTickEvents|ClientPlayConnectionEvents|HudRenderCallback|register\s*\(|EVENT\.register|START_CLIENT_TICK|END_CLIENT_TICK)\b"),
    ("collections", r"\b(?:ArrayList|HashMap|HashSet|Map|List|Set|Iterator|Optional|Collections)\b"),
    ("classes", r"\b(?:class|record|enum|interface)\b"),
]
RX = [(name, re.compile(expr)) for name, expr in SIGNALS]
IMPORT = re.compile(r"\bimport\s+(?:static\s+)?[A-Za-z_$][\w.$]*(?:\.\*)?\s*;")
DECL = re.compile(r"\b(?:class|record|enum|interface)\s+([A-Za-z_$][\w$]*)")
# Mask comments and literals to avoid selecting a family from chat text.
MASK = re.compile(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', re.S)

def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def exact_int(value, label):
    if type(value) is not int or value < 0:
        raise ValueError(f"invalid {label}")
    return value

def read_capture(raw: bytes):
    known = {}
    for lineno, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        value = json.loads(line)
        if not isinstance(value, list):
            raise ValueError(f"not a source list at {lineno}")
        seen = set()
        for file in value:
            if not isinstance(file, dict) or set(file) != {"path", "text"}:
                raise ValueError(f"invalid source at {lineno}")
            if not isinstance(file["path"], str) or not isinstance(file["text"], str):
                raise ValueError(f"invalid source fields at {lineno}")
            name = pathlib.PurePosixPath(file["path"])
            if name.is_absolute() or not name.parts or ".." in name.parts or file["path"] in seen:
                raise ValueError(f"duplicate or unsafe source path at {lineno}")
            seen.add(file["path"])
        key = sha(json.dumps(value, sort_keys=True).encode())
        known.setdefault(key, (lineno, value))
    return known

def make_queue(raw: bytes, receipt: dict, limit: int = 12):
    if not 1 <= limit <= 128:
        raise ValueError("limit must be 1..128")
    if sha(raw) != receipt.get("capture_sha256"):
        raise ValueError("receipt does not match capture SHA256")
    known = read_capture(raw)
    report = receipt.get("rows")
    if not isinstance(report, list):
        raise ValueError("receipt rows missing")
    if len(known) != exact_int(receipt.get("input_count"), "input count"):
        raise ValueError("receipt input count mismatch")
    if len(report) != exact_int(receipt.get("replayed"), "replayed count"):
        raise ValueError("receipt replayed count mismatch")
    records, seen, excluded = [], set(), collections.Counter()
    for row in report:
        key = row.get("input_sha256")
        if key not in known or key in seen:
            raise ValueError("receipt unknown or duplicate input hash")
        seen.add(key)
        lineno, files = known[key]
        if exact_int(row.get("files"), "file count") != len(files):
            raise ValueError("receipt file count mismatch")
        if type(row.get("current_exact")) is not bool:
            raise ValueError("receipt current_exact is not boolean")
        if row.get("current_exact"):
            excluded["exact"] += 1
            continue
        if row.get("status") != [0, 0, 0] or row.get("non_json_or_failure"):
            excluded["failure_or_non_json"] += 1
            continue
        original = exact_int(row.get("original_converted"), "original converted")
        native = exact_int(row.get("current_converted"), "native converted")
        original_classes = exact_int(row.get("original_class_files"), "original class files")
        native_classes = exact_int(row.get("current_class_files"), "native class files")
        source = "\n".join(MASK.sub(" ", f["text"]) for f in files)
        tags = [name for name, rx in RX if rx.search(source)]
        count_missing = max(0, original-native)
        class_missing = max(0, original_classes-native_classes)
        if not count_missing and not class_missing:
            group = "projection-review"
        else:
            group = next((tag for tag in tags if tag != "classes"), "classes-or-other")
        imports = len(IMPORT.findall(source))
        records.append({
            "input_sha256": key,
            "capture_line": lineno,
            "files": [f["path"] for f in files],
            "classes": sorted(set(DECL.findall(source))),
            "lexical_tags": tags,
            "import_count": imports,
            "review_lane": group,
            "original_converted": original,
            "native_converted": native,
            "positive_statement_deficit": count_missing,
            "original_class_files": original_classes,
            "native_class_files": native_classes,
            "positive_class_file_deficit": class_missing,
            "source_validation_required": True,
        })
    if sum(row.get("current_exact") is True for row in report) != exact_int(receipt.get("current_exact"), "current exact count"):
        raise ValueError("receipt exact count mismatch")
    unreported = sorted(set(known)-seen)
    lanes = collections.defaultdict(list)
    for item in records:
        lanes[item["review_lane"]].append(item)
    def priority(item):
        return (-item["positive_statement_deficit"], -item["positive_class_file_deficit"],
                -int(item["import_count"] > 0), item["capture_line"])
    packets = []
    for lane, items in sorted(lanes.items()):
        items.sort(key=priority)
        for offset in range(0,len(items),limit):
            chunk = items[offset:offset+limit]
            packets.append({
                "id": f"{lane}-{offset//limit+1:03d}",
                "lane": lane,
                "count": len(chunk),
                "positive_statement_deficit": sum(x["positive_statement_deficit"] for x in chunk),
                "positive_class_file_deficit": sum(x["positive_class_file_deficit"] for x in chunk),
                "inputs": chunk,
                "review_gate": ["read actual captured input using hash",
                                "separately compile valid imported Java and prove exact emitted behavior",
                                "document raw missing imports/unsafe identity refusals",
                                "retain prior exact reports and run native compiler and SDK tests"],
            })
    packets.sort(key=lambda p:(-p["positive_statement_deficit"],-p["positive_class_file_deficit"],p["lane"],p["id"]))
    return {"schema": SCHEMA,
            "capture_sha256": sha(raw),
            "binary_sha256": receipt.get("binary_sha256"),
            "unique_capture_count": len(known),
            "replayed": len(report),
            "excluded": dict(sorted(excluded.items())),
            "unreported_hashes": unreported,
            "review_candidates": len(records),
            "lanes": {k:len(v) for k,v in sorted(lanes.items())},
            "packet_limit": limit,
            "packets": packets,
            "boundary": "Lexical routing and observed report deficits only. Not proof of Java validity, missing functions, functional parity, or mod readiness. Equal counts may conceal real differences; no candidate is auto-promoted."}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--capture", type=pathlib.Path, required=True)
    p.add_argument("--receipt", type=pathlib.Path, required=True)
    p.add_argument("--out", type=pathlib.Path, required=True)
    p.add_argument("--limit", type=int, default=12)
    a = p.parse_args()
    result = make_queue(a.capture.read_bytes(), json.loads(a.receipt.read_text()), a.limit)
    a.out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="packets"}, indent=2))
if __name__ == "__main__":
    main()
