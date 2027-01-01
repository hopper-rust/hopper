#!/usr/bin/env python3
"""Prepare (do not compile) a standalone exact Converted wire adapter checkout."""
import json,pathlib,shutil,sys
from pathlib import Path
if len(sys.argv)!=3:raise SystemExit("usage: prepare_oracle.py PINNED_UPSTREAM_ROOT NEW_OUTPUT_DIR")
upstream=Path(sys.argv[1]).resolve();output=Path(sys.argv[2]).resolve()
core=upstream/"core"
assert (core/"Cargo.toml").is_file()
if output.exists():raise SystemExit(f"Refusing to replace existing output directory {output}")
shutil.copytree(Path(__file__).resolve().with_name("strict-oracle"),output)
manifest=f'''[package]
name = "hopper-config-oracle"
version = "0.0.0"
edition = "2024"
[workspace]
[[bin]]
name = "hopper-full-converter-oracle"
path = "src/main.rs"
[dependencies]
hopper-core = {{ path = {json.dumps(str(core))}, features = ["convert"] }}
serde_json = "1"
'''
(output/"Cargo.toml").write_text(manifest)
print(f"Prepared {output}; build later with cargo build --release --locked --offline --manifest-path {output}/Cargo.toml --bin hopper-full-converter-oracle")
