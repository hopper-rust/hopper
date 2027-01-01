#!/usr/bin/env python3
"""Build a disposable HTTP proof executable with controlled synthetic remote transport.

The real server source is not modified; no production option grants fixture access
within live mode. Never deploy this deliberately altered proof executable.
"""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if len(sys.argv)!=2:
    raise SystemExit("usage: build_live_proof.py /absolute/output")
output=Path(sys.argv[1]).resolve()
workspace=Path(__file__).resolve().parent.parent
with tempfile.TemporaryDirectory(prefix="hopper-proof-build-") as tmp:
    root=Path(tmp)/"blood"
    shutil.copytree(workspace,root,ignore=shutil.ignore_patterns("target",".blood","artifacts","__pycache__","proof"))
    server=root/"server"
    p=server/"server.blood"
    s=p.read_text()
    needle="provide {http.SseHub.None,hopper.network.SystemCurl,CheckWorker("
    assert s.count(needle)==1
    p.write_text(s.replace(needle,"provide {http.SseHub.None,LiveTestTransport,CheckWorker("))
    p=server/"server_tests.blood"
    s=p.read_text()
    assert s.count("priv layer LiveTestTransport:")==1
    fixture=s[s.index("// Synthetic resource-only JAR"):s.index('test "live check compatibility')]
    (server/"live_proof_transport.blood").write_text("namespace hopper.server\n\n"+fixture.replace("priv layer LiveTestTransport:","layer LiveTestTransport:"))
    subprocess.run([os.environ.get("BLOOD","blood"),"build","hopper.server.main","--release","-o",str(output)],cwd=root,check=True)
print("Built disposable isolated HTTP proof (synthetic remote responses, never deploy)")
