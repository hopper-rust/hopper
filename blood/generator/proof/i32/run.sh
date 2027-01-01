#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(cd ../../../.. && pwd)
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cp ffi_probe.c emitted_probe.rs "$scratch/"
cp package.blood.in "$scratch/package.blood"
cp ffi_probe.blood.in "$scratch/ffi_probe.blood"
cp "$root/blood/generator/typed_codegen.blood" "$scratch/"
cd "$scratch"
"${BLOOD:-blood}" --version
"${RUSTC:-rustc}" --version
"${BLOOD:-blood}" check --offline
"${BLOOD:-blood}" build generator --release --emit staticlib --emit-header ffi_probe.h --rt-prefix i32probe -o libi32probe.a --offline
cc -Wall -Wextra -Werror ffi_probe.c libi32probe.a -pthread -ldl -lm -o ffi_probe
./ffi_probe > blood.csv
"${RUSTC:-rustc}" -O emitted_probe.rs -o emitted_probe
./emitted_probe > rust.csv
cmp blood.csv rust.csv
sha256sum blood.csv rust.csv
[ "$(wc -l < blood.csv)" = 2000 ]
[ "$(sha256sum blood.csv | cut -d " " -f1)" = "fa4a1de417bba8f5d3a07e9aef67d38313a65eb1f38829ed058dfe99fedd6e92" ]
