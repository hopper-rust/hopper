#!/usr/bin/env python3
"""Differential tests: compile the pinned upstream Rust modules and compare native Blood JSON."""
import argparse, os, pathlib, json, shutil, subprocess, tempfile, random, time
here=pathlib.Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument("blood",type=pathlib.Path)
ap.add_argument("upstream",type=pathlib.Path)
ap.add_argument("--offline",action="store_true")
a=ap.parse_args()
blood=a.blood.resolve();up=a.upstream.resolve()
survey=up/"survey/all/survey.json"
roadmap=up/"ROADMAP.md"
template=up/"server/static/roadmap.html"
assert roadmap.is_file() and survey.is_file()
def run(cmd):
    r=subprocess.run(list(map(str,cmd)),cwd=up,capture_output=True,text=True,timeout=180)
    if r.returncode: raise RuntimeError((cmd,r.returncode,r.stderr[-2000:]))
    return json.loads(r.stdout)
def eq(label,l,r):
    assert l==r,(label, str(l)[:500],str(r)[:500])
    print("PASS",label,flush=True)
with tempfile.TemporaryDirectory(prefix="hopper-server-data-oracle-") as d:
    w=pathlib.Path(d);(w/"src").mkdir()
    cargo='''[package]
name="hopper-server-data-oracle"
version="0.1.0"
edition="2024"
[dependencies]
hopper-core = { path = @CORE@, features = ["modrinth","convert"] }
serde_json="1"
serde={ version="1", features=["derive"] }
axum="0.8"
'''
    (w/"Cargo.toml").write_text(cargo.replace("@CORE@",json.dumps(str(up/"core"))))
    main=(here/"oracle.rs.in").read_text().replace("@ROADMAP@",str(up/"server/src/roadmap.rs")).replace("@SURVEY@",str(up/"server/src/survey.rs"))
    (w/"src/main.rs").write_text(main)
    (w/"src/limit.rs").write_text((up/"server/src/limit.rs").read_text()+"\n"+(here/"limit_oracle.rs.in").read_text())
    shutil.copyfile(up/"Cargo.lock",w/"Cargo.lock")
    target=w/"target"
    # An existing cache can be supplied, avoiding a full rebuild for each invocation.
    env=os.environ.copy()
    if env.get("CARGO_TARGET_DIR"): target=pathlib.Path(env["CARGO_TARGET_DIR"]).resolve()
    else: env["CARGO_TARGET_DIR"]=str(target)
    cmd=["cargo","build","--manifest-path",str(w/"Cargo.toml")]+(["--offline"] if a.offline else [])
    subprocess.run(cmd,env=env,check=True,timeout=300)
    oracle=target/"debug/hopper-server-data-oracle"
    eq("real ROADMAP.md: all four rendered fragments", run([blood,"roadmap",roadmap]),run([oracle,"roadmap",roadmap]))
    eq("real roadmap.html exact fill",run([blood,"roadmap-fill",roadmap,template]),run([oracle,"roadmap-fill",roadmap,template]))
    rng=random.Random(981)
    fixture=w/"synthetic.md"
    parts=["paragraph <>& \" **bold** *italic* `<code>` [ok](https://x.y?z=1&x=2)", "- [x] done","- [X] another","- [ ] waiting","- untracked","- [bad](javascript:alert(1))","Unicode café 日本 😀"]
    for i in range(50):
        lines=["# Roadmap"]
        for s in range(rng.randint(1,4)):
            lines.append("## "+rng.choice(["Done","Next","All the time","É Other &","Maybe later","Not planned"]))
            lines += rng.choices(parts,k=rng.randint(0,5))
            for j in range(rng.randint(0,4)):
                lines.append(f"### {j+1}. Step {i} - {j}")
                lines += rng.choices(parts,k=rng.randint(1,7))
        fixture.write_text("\n".join(lines))
        assert run([blood,"roadmap",fixture])==run([oracle,"roadmap",fixture]), f"roadmap fixture {i}"
    print("PASS 50 seeded roadmap fixtures",flush=True)
    queries=["Sodium","mining NO cooldown","   ","zzqq-no-such-mod","fabric", "iris", "mod menu", "No Mining Cooldown", "é", "😀", "a"*81, "sodium extra"]
    for q in queries:
        eq("real survey find "+repr(q),run([blood,"survey-find",survey,q]),run([oracle,"find",q]))
    index=w/"known.json"
    library=w/"library.json"
    expected=run([oracle,"pages",up/"library",survey,index,library])
    actual=run([blood,"survey-page",survey,index])
    eq("real survey page: all list rows & stats",actual,expected)
    eq("real survey page with Blood-derived full library index",run([blood,"survey-page-library",survey,library]),expected)
    events=[]
    now=0
    for i in range(1000):
        now+=rng.choice([0,1,10,60000000000,600000000000])
        events.append({"client":rng.choice(["a","b","c","d"]), "now_ns":now})
    events.extend({"client":"over-limit","now_ns":now} for _ in range(31))
    events.append({"client":"over-limit","now_ns":now+599999999999})
    events.append({"client":"over-limit","now_ns":now+600000000000})
    efile=w/"events.json";efile.write_text(json.dumps(events))
    eq("limiter randomized 1033-event trace",run([blood,"limit-state",efile]),run([oracle,"limit-state",efile]))
    efile.write_text(json.dumps([{"client":str(i),"now_ns":0} for i in range(10001)]+[{"client":"new","now_ns":600000000000}]))
    eq("limiter threshold cleanup 10002 events",run([blood,"limit-state",efile]),run([oracle,"limit-state",efile]))
    h=w/"header.txt"
    for value in ["", " 203.0.113.7 ", " local "]:
        h.write_text(value)
        eq("trusted proxy header "+repr(value),run([blood,"limiter-client",h]),run([oracle,"limiter-client",h]))
print("All original Rust/Blood differential cases passed")
