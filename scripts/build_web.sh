#!/bin/sh
# Builds Hopper's checker for the browser into web/pkg, which the server embeds when it's built
# next. Needs: rustup target add wasm32-unknown-unknown, and wasm-bindgen-cli 0.2.100.
set -e
cd "$(dirname "$0")/.."
cargo build --release --locked -p hopper-web --target wasm32-unknown-unknown
wasm-bindgen --target web --no-typescript --out-dir web/pkg target/wasm32-unknown-unknown/release/hopper_web.wasm
ls -l web/pkg
