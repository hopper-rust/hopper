#!/usr/bin/env python3
"""Remove local paths from benchmark evidence and emit chart-ready summary CSV/JSON."""
import csv,json,sys
from pathlib import Path
if len(sys.argv)!=3:raise SystemExit("usage: summarize.py INPUT.json OUTPUT_PREFIX")
src=Path(sys.argv[1]);out=Path(sys.argv[2]);data=json.loads(src.read_text())
for binary in data.get("binaries",{}).values():binary.pop("source",None)
for item in data.get("workloads",[]):
    item.pop("commands",None)
    for rows in item.get("raw",{}).values():
        for value in rows:value.pop("stderr_tail",None)
if isinstance(data.get("builds"),dict):
    for rows in data["builds"].values():
        for item in rows:
            item.pop("command",None)
            for value in item.get("timings",{}).values():value.pop("stderr_tail",None)
for excluded in data.get("excluded",[]):
    excluded.pop("diagnostic",None)
    if any(path in excluded.get("reason","") for path in ("/tmp/","/workspace/","/home/")):excluded["reason"]="Build or parity failure; see local diagnostic."
out.with_suffix(".json").write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
rows=[]
for item in data.get("startup",[])+data.get("workloads",[]):
    groups=item.get("summary",{})
    if not groups:continue
    r,b=groups["rust"],groups["blood"]
    rows.append({"workload":item["workload"],"mode":item["mode"],"pilot":data["pilot"],"parity":item.get("parity","readiness"),
                 **{f"{lang}_{key}":values.get(key) for lang,values in [("rust",r),("blood",b)] for key in ("n","p50_ms","p95_ms","p50_peak_rss_kib","max_peak_rss_kib")},
                 "rust_over_blood_p50":r["p50_ms"]/b["p50_ms"]})
if "build_summary" in data:
    groups=data["build_summary"]
    if "rust" in groups and "blood" in groups:
        for stage in ("compiler_cold","unchanged_warm","edited_warm"):
            r,b=groups["rust"][stage],groups["blood"][stage]
            rows.append({"workload":"server_build/"+stage,"mode":"release_build","pilot":data["pilot"],"parity":"functional target, not identical source",
                         **{f"{lang}_{key}":values.get(key) for lang,values in [("rust",r),("blood",b)] for key in ("n","p50_ms","p95_ms","p50_peak_rss_kib","max_peak_rss_kib")},
                         "rust_over_blood_p50":r["p50_ms"]/b["p50_ms"]})
if rows:
    with out.with_suffix(".csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
