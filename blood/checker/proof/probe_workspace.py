"""Build disposable checker proof entry points with Blood 0.0.29.

Checker is an imported workspace package; its effectful main is not a valid
binary root. Add a leaf application to the *copy* of the workspace instead.
"""
from pathlib import Path
import re


def install_probe(workspace: Path, source: str, *, with_network: bool = False) -> str:
    manifest = workspace / "workspace.blood"
    current = manifest.read_text(encoding="utf-8")
    updated, n = re.subn(
        r"(\bmembers\s*:\s*\[)", r'\1"checker-proof-app", ', current, count=1
    )
    if n != 1:
        raise ValueError("Could not register disposable proof application")
    package = workspace / "checker-proof-app"
    package.mkdir(exist_ok=True)
    deps = ['Dep { name: "hopper.checker", source: .Path { path: "../checker" } }']
    if with_network:
        deps.append('Dep { name: "hopper.network", source: .Path { path: "../network" } }')
    (package / "package.blood").write_text(
        'Package { name: "hopper.checker_proof", version: "0.1.0", entry: '
        '"hopper.checker_proof.main", deps: [' + ", ".join(deps) + "] }\n",
        encoding="utf-8",
    )
    (package / "main.blood").write_text(source, encoding="utf-8")
    manifest.write_text(updated, encoding="utf-8")
    return "hopper.checker_proof.main"
