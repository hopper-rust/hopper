#!/usr/bin/env python3
"""Seal the wave11 stateful regression receipts without relaxing old guards."""
import argparse
import json
from pathlib import Path
from linked_class_hook_differential import cases as linked_cases

p=argparse.ArgumentParser(description=__doc__)
for k in ("proof","nested","nested-exact","standalone","linked","out"):
    p.add_argument("--"+k,required=True,type=Path)
a=p.parse_args()
def read(path):return json.loads(path.read_text())
proof=read(a.proof);nested=read(a.nested);exact=read(a.nested_exact);standalone=read(a.standalone);linked=read(a.linked)
sha=proof["native_sha256"]
assert all(x["native_sha256"]==sha for x in (nested,exact,standalone,linked)), "Mixed executable receipts"
assert len(proof["rows"])==17 and all(r["native_jvm_equal"] and r["original_release_jvm_equal"] for r in proof["rows"] if r["positive"])
assert all(r["unchanged_prior"] for r in proof["rows"] if not r["positive"])
assert len(exact["rows"])==19 and all(r["unchanged_full_report"] for r in exact["rows"])
assert len(nested["rows"])==19 and all(r["native_jvm_equal"] and r["original_release_jvm_equal"] for r in nested["rows"] if r["positive"])
assert all(r["unchanged_prior"] for r in nested["rows"] if not r["positive"])
assert len(standalone["rows"])==13 and all(r["unchanged_prior"] for r in standalone["rows"])
assert all(r["native_jvm_equal"] and r["original_release_jvm_equal"] for r in standalone["rows"] if r["positive"])
assert len(linked["rows"])==11 and all(r["exact"] and r["runtime_equal"] for r in linked["rows"] if r["positive"])
changed=[r for r in linked["rows"] if not r["positive"] and not r["unchanged"]]
assert len(changed)==1 and changed[0]["case"]=="retained_field"
frontier=proof["legacy_retained_frontier"]
old_case=next(row for row in linked_cases() if row[0]=="retained_field")
assert frontier["case"]==old_case[0] and frontier["source"]==old_case[1]
assert frontier["native_jvm_equal"] and frontier["original_release_jvm_equal"] and frontier["jvm"]["lines"]==5007
assert frontier["native_report"]["hooks"]==changed[0]["native_lines"]
assert frontier["native_report"]["converted"]==changed[0]["native_converted"]==3 and frontier["prior_report"]["converted"]==0
assert frontier["native_report"]["statements"]==3 and len(frontier["native_report"]["classes"])==1
assert linked["escaped_literal_actual_route"]["exact_full_report"] and linked["escaped_literal_actual_route"]["runtime_equal_rows"]==5001
a.out.write_text(json.dumps({"native_sha256":sha,"nested_stateful":nested,"nested_exact_previous":exact,"standalone_stateful":standalone,
    "linked_stateless":linked,"linked_retained_field_adjudication":"The exact previous stateless refusal is newly supported by the closed retained-state route; independently proved with 5,007 matching runtime rows in the primary cross-stateful proof. All four other old guards remain unchanged."},indent=2)+"\n")
print("ok: 19 exact nested, 13 exact standalone, 6 exact linked and 4 unchanged linked controls; verified exact prior retained frontier promotion")
