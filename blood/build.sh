#!/usr/bin/env bash
# Build the validated Blood backends (native source mods remain Rust).
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
BLOOD="${BLOOD:-blood}"
"$BLOOD" --version | grep -Eq '^blood 0\.0\.29([[:space:]]|$)' || {
  printf >&2 'Blood 0.0.29 is required\n'; exit 1;
}
out="${HOPPER_BLOOD_OUT:-$PWD/bin}"
mkdir -p -- "$out"
out="$(cd -- "$out" && pwd)"
python3 java-ast/materialize_vendor.py
"$BLOOD" pkg fetch
"$BLOOD" --frozen check
"$BLOOD" --frozen build hopper.cli.main --release -o "$out/hopper-blood"
"$BLOOD" --frozen build hopper.apps.checker.main --release -o "$out/hopper-checker"
"$BLOOD" --frozen build hopper.java_apps.java_converter.main --release -o "$out/hopper-converter"
"$BLOOD" --frozen build generator.main --release -o "$out/hopper-generator"
"$BLOOD" --frozen build hopper.server.main --release -o "$out/hopper-server-blood"
"$BLOOD" --frozen build hopper.apps.modrinth.main --release -o "$out/hopper-modrinth-probe"
"$BLOOD" --frozen build hopper.apps.source.main --release -o "$out/hopper-source"
"$BLOOD" --frozen build hopper.apps.server_data.main --release -o "$out/hopper-server-data"
"$BLOOD" --frozen build hopper.apps.network.main --release -o "$out/hopper-network"
"$BLOOD" --frozen build hopper.java_apps.java_ast.main --release -o "$out/hopper-java-ast"
"$BLOOD" --frozen build hopper.java_apps.java_coverage.main --release -o "$out/hopper-java-coverage"
"$BLOOD" --frozen build hopper.java_apps.java_semantic.main --release -o "$out/hopper-java-semantic"
"$BLOOD" --frozen build hopper.apps.bytecode_layout.main --release -o "$out/hopper-bytecode-layout"
"$BLOOD" --frozen build hopper.abi_apps.main --release -o "$out/hopper-abi-contracts"
"$BLOOD" --frozen build hopper.apps.int_eval.main --release -o "$out/hopper-int-eval"
"$BLOOD" --frozen build hopper.starters.main --release -o "$out/hopper-starters"
"$BLOOD" --frozen build hopper.java_apps.original_ast.main --release -o "$out/hopper-original-ast"
printf 'Built Blood backends in %s\n' "$out"
