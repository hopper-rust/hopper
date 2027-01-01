#!/usr/bin/env bash
# Connect only explicitly selected backends for the experimental Blood commands.
set -euo pipefail
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
out="${HOPPER_BLOOD_OUT:-$root/bin}"
out="$(cd -- "$out" && pwd)"
export HOPPER_BLOOD_CHECKER_BIN="${HOPPER_BLOOD_CHECKER_BIN:-$out/hopper-checker}"
export HOPPER_BLOOD_CONVERTER_BIN="${HOPPER_BLOOD_CONVERTER_BIN:-$out/hopper-converter}"
export HOPPER_BLOOD_GENERATOR_BIN="${HOPPER_BLOOD_GENERATOR_BIN:-$out/hopper-generator}"
export HOPPER_BLOOD_SERVER_BIN="${HOPPER_BLOOD_SERVER_BIN:-$out/hopper-server-blood}"
export HOPPER_BLOOD_MODRINTH_BIN="${HOPPER_BLOOD_MODRINTH_BIN:-$out/hopper-modrinth-probe}"
export HOPPER_BLOOD_SOURCE_BIN="${HOPPER_BLOOD_SOURCE_BIN:-$out/hopper-source}"
export HOPPER_BLOOD_SERVER_DATA_BIN="${HOPPER_BLOOD_SERVER_DATA_BIN:-$out/hopper-server-data}"
export HOPPER_BLOOD_NETWORK_BIN="${HOPPER_BLOOD_NETWORK_BIN:-$out/hopper-network}"
exec "$out/hopper-blood" "$@"
