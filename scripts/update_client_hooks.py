"""Refreshes core/data/client_hooks.txt and core/data/sunrise/client_hooks.txt: the client's hooks that
aren't given a `ClientHost`, so that their signature doesn't say they are the client's. The generator
leaves them out of a server-only mod. Run it after hooks.txt changed, with the `crates` folder of each
SDK's source (`api-source.tar.xz`):

    python scripts/update_client_hooks.py <Horizon's crates> <Sunrise's crates>

The SDK's source says which side a hook is on: `#[hook(side = "client", ...)]` over its `fn`."""
import pathlib
import re
import sys

data = pathlib.Path(__file__).resolve().parent.parent / "core" / "data"
# A hook's attribute, then the `fn` it is on. Examples in the notes between them aren't indented like it.
HOOK = re.compile(r"^    #\[hook\((.*?)\)\]$.*?^    fn (\w+)", re.M | re.S)

for game, crates, folder in (("horizon", sys.argv[1], data), ("sunrise", sys.argv[2], data / "sunrise")):
    client = set()
    for path in (pathlib.Path(crates) / f"{game}-mod-vocab" / "src").rglob("*.rs"):
        for attribute, name in HOOK.findall(path.read_text(encoding="utf-8")):
            if re.search(r'\bside = "client"', attribute):
                client.add(name)
    if not client:
        sys.exit(f"no client hooks in {crates}")
    header, *lines = (folder / "hooks.txt").read_text(encoding="utf-8").splitlines()
    signatures = dict(line.split("\t")[:2] for line in lines)
    names = sorted(n for n in client if n in signatures and "ClientHost" not in signatures[n])
    sdk = re.search(r"\w+ SDK \w+", header).group()
    out = folder / "client_hooks.txt"
    out.write_text(
        f"# The client's hooks without a `ClientHost`, from {sdk}, written by scripts/update_client_hooks.py.\n"
        + "\n".join(names) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(names)} hooks -> {out}")
