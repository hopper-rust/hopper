#!/bin/sh
# Deliberate experimental browser build; does not overwrite existing Rust web artifacts.
set -eu
cd "$(dirname "$0")"
out="${1:?usage: build_browser.sh ABSOLUTE_OUTPUT_DIR}"
case "$out" in /*) ;; *) echo "Output directory must be absolute" >&2; exit 2;; esac
mkdir -p "$out"
"${BLOOD:-blood}" --frozen build hopper.browser.main --target wasm32-unknown-unknown --emit cdylib --release -o "$out/hopper_web_bg.wasm"
cat hopper_browser.mjs upstream_bridge.mjs > "$out/hopper_web.js"
