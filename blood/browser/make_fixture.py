#!/usr/bin/env python3
"""Create the deliberately synthetic MIT resource-only JAR used in WASM verification."""
import json,sys,zipfile
if len(sys.argv)!=2:raise SystemExit("usage: make_fixture.py OUTPUT.jar")
with zipfile.ZipFile(sys.argv[1],"w",compression=zipfile.ZIP_STORED) as z:
    for name,text in [("fabric.mod.json",json.dumps({"id":"small","version":"1","license":"MIT","name":"small"})),("assets/demo/lang/en_us.json","{}")]:
        entry=zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0))
        z.writestr(entry,text)
