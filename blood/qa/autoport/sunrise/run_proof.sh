#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
if (( $# != 3 )); then echo "Usage: $0 SDK_CACHE BLOOD_CONVERTER NEW_PROOF_PARENT" >&2; exit 2; fi
cache=$(realpath "$1"); converter=$(realpath "$2"); parent=$(realpath -m "$3")
[[ ! -e "$parent" ]] || { echo "Proof parent already exists: $parent" >&2; exit 2; }
pin=814d486a73389a36d02a4e5b1e04e43edd13a439
export PATH="$cache/cargo-home/bin:$cache/tool:$PATH" RUSTUP_HOME="$cache/rustup" CARGO_HOME="$cache/cargo-home" XDG_CACHE_HOME="$cache/cache" SUNRISE_SDK_BASE="$cache/sdks" CARGO_BUILD_JOBS=1
[[ $(rustc +1.99.1 --version) == 'rustc 1.99.1 '* ]]
[[ $(cargo sunrise-mod --version) == "cargo-sunrise-mod commit $pin native-contract 2" ]]
mkdir -p "$parent/evidence"
cd "$parent"
cargo sunrise-mod new java_fixture --name 'Java Fixture' --template native --sunrise "$pin"
python3 "$here/generate_proof.py" "$converter" "$parent/java_fixture" "$parent/evidence"
cd java_fixture
{ time cargo sunrise-mod check --uses; } 2>&1 | tee "$parent/evidence/check.log"
{ time cargo sunrise-mod build --timings; } 2>&1 | tee "$parent/evidence/build.log"
cargo sunrise-mod check target/sunrise-mod/java_fixture.smod --build "$pin" 2>&1 | tee "$parent/evidence/fit.log"
python3 "$here/inspect_package.py" . target/sunrise-mod/java_fixture.smod "$parent/evidence/package.json"
