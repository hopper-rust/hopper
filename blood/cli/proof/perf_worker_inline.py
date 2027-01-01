#!/usr/bin/env python3
"""Exact current native worker before/after protocol and authority checks, not timed.
All jobs are metadata-only or pinned synthetic SHA-verified cache hits.
"""
import argparse,hashlib,json,os,pathlib,shutil,subprocess
p=argparse.ArgumentParser()
for n in ("before","after","library","fixture","work","out"):p.add_argument("--"+n,type=pathlib.Path,required=True)
a=p.parse_args();a.work.mkdir(mode=0o700,parents=True,exist_ok=False)
root=a.work/"reports";cache=a.work/"cache";outside=a.work/"outside";tmp=a.work/"tmp"
outside.mkdir(mode=0o700);tmp.mkdir(mode=0o700);(outside/"keep.json").write_text("unrelated")
jar=a.fixture.read_bytes();digest=hashlib.sha512(jar).hexdigest()
env={k:v for k,v in os.environ.items() if not k.startswith(("HOPPER_BLOOD_NATIVE_","HOPPER_RUST_","HOPPER_BLOOD_WORKER_")) and k.lower() not in ("http_proxy","https_proxy","all_proxy","no_proxy")}
env.update(HOPPER_RUST_BIN="/nonexistent-rust",HOPPER_BLOOD_WORKER_REPORT_DIR=str(root),TMPDIR=str(tmp),PATH="/nonexistent-tools",HTTP_PROXY="http://127.0.0.1:1",HTTPS_PROXY="http://127.0.0.1:1",ALL_PROXY="http://127.0.0.1:1",NO_PROXY="")
def job(slug,license="MIT",versions=None,all_=False,kind="mod",report=None,project_extra=None):
    proj=dict(slug=slug,title="Synthetic "+slug,project_type=kind,license={"id":license},loaders=["fabric"],game_versions=["26.2","26.3"])
    if project_extra:proj.update(project_extra)
    return dict(slug=slug,project=proj,versions=versions,all=all_,report=str(report or root/(slug+".json")))
def payload(jobs):return ("\n".join(json.dumps(x,ensure_ascii=False) for x in jobs)+"\n").encode()
def nested(n):
 x="leaf"
 for _ in range(n):x={"nested":[x]}
 return x
ver=dict(id="a1B2C3",version_number="1.0",date_published="2026-12-01T00:00:00Z",loaders=["fabric"],game_versions=["26.3"],files=[dict(primary=True,filename="fixture.jar",size=len(jar),url="https://cdn.modrinth.com/fixture.jar",hashes={"sha512":digest})])
standard=[job("need-newest"),job("need-all",versions=[{"game_versions":["26.2"],"loaders":["fabric"]}]),job("closed","ARR"),job("wrong-project",kind="resourcepack"),job("no-versions",versions=[],all_=True)]
metadata=[job("all-empty",versions=[]),job("empty-license",""),job("custom-license","LicenseRef-Custom"),job("unicode","MIT",project_extra={"title":"A\né 😀"}),
          job("no-files",versions=[{**ver,"files":[]}],all_=True),
          job("bad-url",versions=[{**ver,"files":[{**ver["files"][0],"url":"https://example.invalid/never"}]}],all_=True),
          job("bad-id",versions=[{**ver,"id":"bad/id"}],all_=True),
          job("too-big",versions=[{**ver,"files":[{**ver["files"][0],"size":201<<20}]}],all_=True),
          job("large-padding",project_extra={"unused":"x"*6000}),job("deep-padding",project_extra={"unused":nested(14)}),
          job("cached",versions=[ver],all_=True)]
authority=[job("outside","ARR",report=outside/"escape.json"),job("linked","ARR",report=root/"linked.json"),
           job("existing","ARR",report=root/"replace.json")]
def prepare():
 if root.exists():shutil.rmtree(root)
 if cache.exists():shutil.rmtree(cache)
 root.mkdir(mode=0o700);cache.mkdir(mode=0o700);c=cache/"blood-full-v1";c.mkdir(mode=0o700)
 (c/(digest+".jar")).write_bytes(jar);(root/"linked.json").symlink_to(outside/"keep.json");(root/"replace.json").write_text("previous")
def inventory():
 return {x.name:{"link":os.readlink(x)} if x.is_symlink() else {"sha256":hashlib.sha256(x.read_bytes()).hexdigest(),"bytes":x.stat().st_size} for x in sorted(root.iterdir())}
def run(binary,body,environment):
 prepare();x=subprocess.run([str(binary.resolve()),"worker",str(cache),str(a.library.resolve())],env=environment,input=body,capture_output=True,timeout=90)
 assert not (outside/"escape.json").exists() and (outside/"keep.json").read_text()=="unrelated"
 assert (cache/"blood-full-v1"/(digest+".jar")).read_bytes()==jar
 return dict(exit=x.returncode,stdout=x.stdout.decode(errors="replace"),stderr=x.stderr.decode(errors="replace"),inventory=inventory())
rows=[]
for name,body,environment in [
 ("five-original",payload(standard),env),
 ("metadata-and-certified-cache-hit",payload(metadata),env),
 ("authority",payload(authority),env),
 ("malformed",b'not JSON\n',env),
 ("invalid-utf8",b'\xff\n',env),
 ("missing-report-root",b'',{k:v for k,v in env.items() if k!="HOPPER_BLOOD_WORKER_REPORT_DIR"})]:
 before=run(a.before,body,environment);after=run(a.after,body,environment)
 exact=before==after
 if name=="metadata-and-certified-cache-hit":
  answers=[json.loads(x) for x in after["stdout"].splitlines()]
  assert len(answers)==len(metadata) and "done" in answers[-1] and "cached.json" in after["inventory"],after
 if name=="authority":
  answers=[json.loads(x) for x in after["stdout"].splitlines()]
  assert len(answers)==3 and "error" in answers[0] and "error" in answers[1] and "done" in answers[2]
 if name in ("malformed","invalid-utf8","missing-report-root"):assert after["exit"]!=0
 rows.append(dict(group=name,exact=exact,before=before,after=after));print(name,exact,flush=True)
report=dict(pass_=all(r["exact"] for r in rows),before_sha256=hashlib.sha256(a.before.read_bytes()).hexdigest(),after_sha256=hashlib.sha256(a.after.read_bytes()).hexdigest(),
            cached_jar_sha512=digest,groups=rows,boundary="Actual identical native worker protocols, owner-private reports, no external transport. Ready valid cache-hit proves old supervised scanner path remains reachable; malformed and oversized/deep input retains supervised path. This is not a timing result.")
a.out.write_text(json.dumps(report,indent=2)+"\n");raise SystemExit(not report["pass_"])
