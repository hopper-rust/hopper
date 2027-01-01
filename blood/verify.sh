#!/usr/bin/env bash
# Test the full workspace. Executable host-effect tests select the native engine.
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
BLOOD="${BLOOD:-blood}"
"$BLOOD" --version | grep -Eq '^blood 0\.0\.29([[:space:]]|$)' || {
  printf >&2 'Blood 0.0.29 is required\n'; exit 1;
}
python3 java-ast/materialize_vendor.py
"$BLOOD" pkg fetch
"$BLOOD" --frozen --all-errors check
BLOOD_NO_VERDICT_CACHE=1 "$BLOOD" --frozen test
"$BLOOD" --frozen lint
