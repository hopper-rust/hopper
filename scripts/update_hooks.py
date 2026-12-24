"""Refreshes core/data/hooks.txt, the hook signatures the generator writes, from a Horizon
SDK build: pass the `mod_api_generated.rs` a mod build leaves in
`target/<profile>/build/horizon-mod-vocab-*/out/`.

    python scripts/update_hooks.py path/to/mod_api_generated.rs <sdk commit>

Each line of the output is `name<TAB>signature`, the signature as the Hooks trait
declares it. A method of a part (`BlockPart`) has that trait after another tab."""
import pathlib
import sys

import sdk_names

source = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
commit = sys.argv[2] if len(sys.argv) > 2 else "unknown"
lines = [f"{name}\t{signature}" for name, signature in sdk_names.signatures(source).items()]
out = pathlib.Path(__file__).resolve().parent.parent / "core" / "data" / "hooks.txt"
out.parent.mkdir(exist_ok=True)
header = f"# Hook signatures from Horizon SDK {commit}, written by scripts/update_hooks.py.\n"
out.write_text(header + "\n".join(sorted(lines)) + "\n", encoding="utf-8", newline="\n")
print(f"{len(lines)} hooks -> {out}")
