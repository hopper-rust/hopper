"""Refresh the pinned build catalog from its CLI source of truth."""
import pathlib
here=pathlib.Path(__file__).parent
# One source of truth for the CLI catalog algorithms.
for f in ("catalog.blood","catalog_data.blood"):
    source=(here.parent/"cli"/f).read_text()
    (here/f).write_text("// Copied from ../cli by generate_snapshot.py\n"+source.replace("namespace hopper.cli", "namespace hopper.server",1))
