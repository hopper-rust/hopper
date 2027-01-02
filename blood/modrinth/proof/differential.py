#!/usr/bin/env python3
"""Offline deterministic comparisons against original Hopper's public Rust Modrinth core API."""
import json
import pathlib
import random
import subprocess
import sys

p = pathlib.Path(__file__).parent
base = {"project_type":"mod","slug":"demo","title":"Demo","license":{"id":"MIT"},
        "icon_url":None,"source_url":"https://github.com/a/b","loaders":["fabric","neoforge"],"game_versions":["26.2","26.3"]}
cases=[]
def add(op, **fields):
    cases.append({"op":op,**fields})
def version(id,loader,games,date="2026-12-24T10:00:42Z"):
    return {"id":id,"version_number":id,"loaders":[loader],"game_versions":games,"date_published":date,
            "files":[{"primary":True,"filename":id+".jar","size":100,"url":"https://cdn.modrinth.com/"+id+".jar","hashes":{"sha512":"abc"}}]}
for x in ["sodium"," sodium/// ","https://modrinth.com/mod/sodium/versions?l=fabric","modrinth.com/mod/sodium/",
          "abc?query","abc#hash","a/../b","x y","","é","modrinth.com/mod","https://evil.test/modrinth.com/mod/a",
          "a"*64,"a"*65,"-_.","https://modrinth.com/plugin/p"]:
    add("slug",text=x)
for x in ["26.3","26.3-rc-2","a","1_2","a"*32,"a"*33,"", "é","26/2","26.3?"]:
    add("game_ok",text=x)
for x in ["https://github.com/a/b","https://github.com/a/b.git.git","https://github.com/a/b/tree/main/x",
          "https://github.com/a/b?x","https://codeberg.org/a/b","https://github.com//b","https://github.com/a/b/",
          " https://github.com/a/b ", "https://github.com/a/.", "https://github.com/é/b"]:
    add("github_repo",text=x)
for x in ["demo","abcd1234"]:
    add("project_url",text=x)
    add("file_url",text=x)
for x in [base,{"project_type":"mod"}, {"project_type":"modpack"}, {}, {"project_type":"mod","slug":7,"title":"one\ntwo","license":{"id":1}}, {"project_type":"mod","title":"X\u0085Y"}]:
    add("read_project",project=x,slug="fallback")
for game in [None,"26.3","26.4-rc-2"]:
    add("versions_url",project=base,slug="fallback",game=game)
# Ordinary and malformed selection fixtures.
for mods in [[],[version("n3","neoforge",["26.3"]),version("f3","fabric",["26.2","26.3"]),version("f1","fabric",["1.21.1"])],
             [version("back","fabric",["1.21.1"]),version("snap","fabric",["26.4-rc-2"]),version("new","neoforge",["26.10"])],
             [version("new","neoforge",["26.4-rc-2"]),version("old","fabric",["26.4-rc-1"]),version("match","fabric",["26.4-rc-2"])],
             None,{}]:
    for game in [None,"26.2","26.3","26.4-rc-2","26.1"]:
        add("plan",project=base,slug="demo",versions=mods,game=game,max=100)
for invalid in [{"id":"bad-id","files":[{"url":"https://cdn.modrinth.com/a"}]},{"id":"good","files":[]},
                {"id":"ok","files":[{"url":"https://other.net/a"}]},{"id":"ok","files":[{"url":"https://cdn.modrinth.com/a","size":101}]},
                {"id":"ok","files":[{"url":"https://cdn.modrinth.com/a","size":10.0}]},
                {"id":"ok","files":[{"url":"https://cdn.modrinth.com/a","size":-10}]},
                {"id":"ok","files":[{"url":"https://cdn.modrinth.com/a","size":18446744073709551615}]},
                {"id":"ok","files":[{},{"primary":True,"url":"https://cdn.modrinth.com/a","size":99}]},
                {"id":None,"files":[{"url":"https://cdn.modrinth.com/a"}]},
                {"id":"ok","files":[{}]}, {"id":"ok","files":[{"url":"https://cdn.modrinth.com/a","hashes":{"sha512":9}}]}]:
    add("plan",project=base,slug="demo",versions=[invalid],max=100,game=None)
rng=random.Random(462)
games=["1.21","26.2","26.3","26.10","26.4-rc-1","26.4-rc-2","+26.2","4294967296.2","26.3.","", "26.1.2", "26"]
for n in range(150):
    vs=[]
    for i in range(rng.randrange(1,12)):
        # Keep returned lists in different upload/date orders (as the real APIs supply).
        v=version(f"id{i}",rng.choice(["fabric","neoforge","forge","quilt"]),rng.sample(games,rng.randrange(1,4)),
                  rng.choice(["2026-12-24T10:00:42Z","2026-12-24T10:00:42.5Z","2026-12-23T09:00:00Z",""]))
        vs.append(v)
    add("as_listed",versions=vs)
    for g in (None,rng.choice(games)):
        add("plan",project=base,slug="demo",versions=vs,game=g,max=rng.choice([100,1000]))
    project={**base,"game_versions":[x for v in vs for x in v["game_versions"]],"loaders":[x for v in vs for x in v["loaders"]]}
    add("settled",project=project,versions=vs[:rng.randrange(len(vs)+1)])

path=p/"cases.json"
path.write_text(json.dumps(cases,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
if len(sys.argv)==1:
    print(f"Wrote {len(cases)} cases.")
    sys.exit(0)
if len(sys.argv)!=3:
    raise SystemExit("usage: differential.py BLOOD_PROBE RUST_PROBE")
def probe(exe):
    return json.loads(subprocess.check_output([exe,str(path)],encoding="utf-8"))
blood=probe(sys.argv[1]); rust=probe(sys.argv[2])
assert len(blood)==len(cases)==len(rust)
differences=[]
for i,(c,b,r) in enumerate(zip(cases,blood,rust)):
    if b!=r:
        differences.append({"index":i,"input":c,"blood":b,"rust":r})
out={"cases":len(cases),"matched":len(cases)-len(differences),"differences":differences}
(p/"differential-results.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"cases":out["cases"],"matched":out["matched"],"differences":len(differences)}))
for d in differences[:8]:
    print(json.dumps(d))
sys.exit(bool(differences))
