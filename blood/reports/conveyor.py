#!/usr/bin/env python3
"""Bounded, evidence-driven conveyor for Hopper's native migration.

This tool operates on the local checkout only. It never publishes code to a
remote, accepts an agent's claims automatically, nor changes the pinned Rust
reference. A maintainer reviews every handoff before applying it.
"""
from __future__ import annotations
import argparse
import collections
import csv
import hashlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=ROOT/"blood/reports"
FIELDS=["rust_file","rust_symbol","status","blood_file","blood_symbol","evidence","notes"]
STATUSES={"implemented-tested","partial","not-ported","unverified"}
PINNED="188929e16228e38e2281a41d85bcfc52fd59d6f8"

def run(args,*,cwd=ROOT,check=True,**kw):
    return subprocess.run(args,cwd=cwd,check=check,**kw)
def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)
def rows(path):
    with path.open(newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def ledger():
    return rows(HERE/"function-inventory.tsv")
def lane(row):
    p=row["rust_file"]
    if "/convert/classes" in p:return "class-writer"
    if p.endswith(("/convert/own.rs","/convert/state.rs")):return "ownership-state"
    if "/convert/" in p:return "java-converter"
    if p.startswith("core/examples/") or p.endswith("/generate.rs"):return "starter-generator"
    if p.startswith("cli/") or p.endswith("/port.rs"):return "cli-worker-port"
    if p.startswith(("server/","web/")):return "server-web"
    return "core-support"
def plan_batches(width,limit):
    grouped=collections.defaultdict(list)
    status_rank={"not-ported":0,"partial":1,"unverified":2}
    for row in ledger():
        if row["status"]!="implemented-tested":grouped[lane(row)].append(row)
    batches=[]
    for group in sorted(grouped):
        selected=sorted(grouped[group],key=lambda r:(status_rank.get(r["status"],3),r["rust_file"],int(r["rust_line"])))
        for i in range(0,len(selected),limit):
            chunk=selected[i:i+limit]
            batches.append({"id":f"{group}-{i//limit+1:03d}","lane":group,"pinned_upstream":PINNED,
                            "priority_not_ported":sum(r["status"]=="not-ported" for r in chunk),
                            "functions":chunk,"required_handoff":["exact changed paths and base revision","native symbol and original function identity",
                                 "actual original-vs-native differential proof","deliberate divergences and remaining gaps","focused tests and immutable patch"]})
    # Pull one from each lane in each wave, so six agents never all edit one file.
    queue=collections.defaultdict(collections.deque)
    for b in batches:queue[b["lane"]].append(b)
    waves=[]
    while any(queue.values()):
        candidates=sorted((x for x in queue if queue[x]),key=lambda x:(-queue[x][0]["priority_not_ported"],x))
        wave=[queue[x].popleft() for x in candidates[:width]]
        waves.append({"wave":len(waves)+1,"batches":wave})
    return {"pinned_upstream":PINNED,"base_commit":git("rev-parse","HEAD").decode().strip(),
            "counts":dict(collections.Counter(r["status"] for r in ledger())),"lanes":{k:len(v) for k,v in grouped.items()},
            "max_parallel":width,"max_functions_per_batch":limit,"waves":waves}
def safe_repo_file(path):
    p=pathlib.PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts or not p.parts or p.parts[0]!="blood":
        raise ValueError(f"Evidence/source path outside Blood tree: {path}")
    full=ROOT/p
    if not full.is_file() or not full.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError(f"Missing or unsafe evidence/source file {path}")
    return full
def review_evidence(paths):
    current=rows(HERE/"function-evidence.tsv")
    facts={(r["rust_file"],r["rust_symbol"]):r for r in current}
    changed=[]
    for path in paths:
        with path.open(newline="") as f:
            raw=list(csv.reader(f,delimiter="\t"))
        if not raw:continue
        if raw[0][0]=="rust_file":
            cols=raw[0];raw=raw[1:]
        else:cols=FIELDS
        for vals in raw:
            row=dict(zip(cols,vals))
            try:row={k:row[k] for k in FIELDS}
            except KeyError as e:raise ValueError(f"Missing evidence column {e}: {path}")
            if row["status"]=="exact":row["status"]="implemented-tested"
            key=(row["rust_file"],row["rust_symbol"])
            if key not in facts:raise ValueError(f"Not an original declaration: {key}")
            if row["status"] not in STATUSES:raise ValueError(f"Invalid status: {row['status']}")
            row["notes"]=row["notes"].strip()
            if row["status"]=="implemented-tested" and (not row["blood_file"] or not row["blood_symbol"] or not row["evidence"] or len(row["notes"])<24):
                raise ValueError(f"Unsubstantiated upgrade: {key}")
            if row["blood_file"]:
                code=safe_repo_file(row["blood_file"]).read_text()
                if not re.search(r"\bfn\s+"+re.escape(row["blood_symbol"])+r"\s*\(",code):
                    raise ValueError(f"Native declared symbol not found: {key}")
            if row["evidence"]:safe_repo_file(row["evidence"])
            if row!=facts[key]:
                changed.append({"rust_file":key[0],"rust_symbol":key[1],"old":facts[key]["status"],"new":row["status"]})
                facts[key]=row
    return facts,changed
def apply_evidence(facts):
    path=HERE/"function-evidence.tsv"
    old=path.read_bytes()
    s=io.StringIO();w=csv.DictWriter(s,delimiter="\t",fieldnames=FIELDS,lineterminator="\n");w.writeheader();w.writerows(facts.values())
    try:
        path.write_text(s.getvalue())
        run([sys.executable,str(HERE/"make_function_inventory.py")])
    except Exception:
        path.write_bytes(old)
        raise
def review_patch(path):
    # Only assess compatibility, never apply the patch. Reject original Rust
    # changes and paths outside the migration tree (survey/build scripts may be
    # explicitly reviewed as separate handoffs).
    data=run(["git","apply","--numstat","-z",str(path.resolve())],capture_output=True).stdout
    touched=[]
    for record in data.decode().split("\0"):
        if not record:continue
        p=record.split("\t",2)[-1];q=pathlib.PurePosixPath(p)
        if q.is_absolute() or ".." in q.parts or not q.parts or q.parts[0] not in ("blood","scripts"):
            raise ValueError(f"Patch touches unapproved path: {p}")
        if q.suffix==".rs" and q.parts[0]!="blood":raise ValueError(f"Patch modifies pinned Rust: {p}")
        touched.append(p)
    run(["git","apply","--check",str(path.resolve())])
    return {"patch_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"paths":touched,"clean_apply":True}
def verify(all_tests,components):
    for c in components:
        if not re.fullmatch(r"[a-zA-Z0-9_.-]+",c):raise ValueError("Invalid Blood package identifier")
    commands=[
        (["git","diff","--check"],ROOT),
        (["git","diff","--cached","--check"],ROOT),
        ([sys.executable,str(HERE/"make_function_inventory.py"),"--check"],ROOT),
        (["blood","--frozen","check",*components,"--offline"],ROOT/"blood"),
        (["blood","test",*components,"--offline"],ROOT/"blood"),
        (["blood","lint",*components,"--offline"],ROOT/"blood")
    ]
    if all_tests:os.environ["BLOOD_NO_VERDICT_CACHE"]="1"
    os.environ.setdefault("BLOOD_JOBS","1")
    results=[]
    for command,location in commands:
        r=run(command,cwd=location,check=False,text=True,capture_output=True)
        output=(r.stdout+"\n"+r.stderr).strip()
        results.append({"argv":command,"exit":r.returncode,"output":output})
        print(f"{'PASS' if r.returncode==0 else 'FAIL'} {' '.join(command)}",file=sys.stderr)
        if r.returncode:break
    return {"base_commit":git("rev-parse","HEAD").decode().strip(),"results":results,"pass":len(results)==len(commands) and all(r["exit"]==0 for r in results)}
def upstream_delta(repo,base,head):
    # Explicit local references; never fetch/push/merge from this command.
    # The caller verifies the external upstream SHA before supplying these.
    def g(*a):
        return subprocess.check_output(["git","-C",str(repo),*a])
    old=g("rev-parse","--verify",base+"^{commit}").decode().strip()
    new=g("rev-parse","--verify",head+"^{commit}").decode().strip()
    raw=g("diff","--name-status","-z",old,new).decode().split("\0")
    changed=[];i=0
    while i<len(raw)-1:
        status=raw[i];path=raw[i+1];i+=2
        row={"status":status,"path":path}
        if status.startswith(("R","C")):row["new_path"]=raw[i];i+=1
        changed.append(row)
    def is_data(path):
        return path.startswith(("library/","core/data/","server/static/"))
    rust=[x for x in changed if x["path"].endswith(".rs") or x.get("new_path","").endswith(".rs")]
    data=[x for x in changed if is_data(x["path"]) and not x.get("new_path") and not x["path"].endswith(".rs")]
    data_paths={x["path"] for x in data}
    return {"base":old,"head":new,"changed":len(changed),"rust":rust,"data":data,
            "other":[x for x in changed if x["path"] not in data_paths and x not in rust]}

def check_upstream_data(repo,base,head):
    plan=upstream_delta(repo,base,head)
    if plan["rust"] or plan["other"]:
        raise ValueError("Non-data upstream changes require separate original function review")
    errors=[]
    for row in plan["data"]:
        rel=pathlib.PurePosixPath(row["path"])
        if rel.is_absolute() or ".." in rel.parts:raise ValueError("Unsafe path in upstream delta")
        path=ROOT/rel
        if row["status"]=="D":
            if path.exists():errors.append({"path":row["path"],"reason":"expected deletion"})
        else:
            raw=subprocess.check_output(["git","-C",str(repo),"show",plan["head"]+":"+row["path"]])
            if not path.is_file() or path.is_symlink() or path.read_bytes()!=raw:
                errors.append({"path":row["path"],"reason":"working data differs from exact upstream member"})
    return {"base":plan["base"],"head":plan["head"],"verified_members":len(plan["data"])-len(errors),"errors":errors,"pass":not errors}

def pack_staged(out,batch_bytes):
    out.mkdir(parents=True,exist_ok=False)
    entries=[];size=0;batch=0;binaries=[]
    def flush():
        nonlocal size,batch,entries
        if entries:
            (out/f"{batch:03}.json").write_text(json.dumps(entries,ensure_ascii=False));batch+=1;entries=[];size=0
    for p in git("diff","--cached","--name-only","-z").decode().split("\0"):
        if not p:continue
        stage=git("ls-files","-s","--",p).decode().split()
        if not stage:entry={"path":p,"mode":"100644","type":"blob","sha":None}
        else:
            mode,sha=stage[:2];content=git("show",":"+p)
            try:
                string=content.decode("utf-8")
                if "\0" in string:raise UnicodeError()
                entry={"path":p,"mode":mode,"type":"blob","content":string}
            except UnicodeError:
                target=out/f"binary-{len(binaries):03}";target.write_bytes(content)
                binaries.append({"path":p,"mode":mode,"type":"blob","sha":sha,"file":target.name});continue
        n=len(json.dumps(entry,ensure_ascii=False).encode())
        if size+n>batch_bytes:flush()
        entries.append(entry);size+=n
    flush()
    (out/"binaries.json").write_text(json.dumps(binaries,indent=2))
    meta={"parent":git("rev-parse","HEAD").decode().strip(),"base_tree":git("show","-s","--format=%T","HEAD").decode().strip(),
          "expected_index_tree":git("write-tree").decode().strip(),"text_batches":batch,"binary_blobs":len(binaries)}
    (out/"manifest.json").write_text(json.dumps(meta,indent=2)+"\n")
    return meta

def pack_reviewed_worktree(out,batch_bytes,file_list):
    """Snapshot an explicit reviewed file list without modifying the real index.

    Files must be existing regular repository-local files inside blood/. The
    temporary index starts at HEAD, so unrelated staged or untracked work is
    never included. Deletions still require the existing reviewed staged path.
    """
    paths=file_list.read_text(encoding="utf-8").splitlines()
    if not paths or len(set(paths))!=len(paths):
        raise ValueError("Specify a nonempty, unique reviewed file list")
    for path in paths:
        if not path or path.startswith("-") or any(ord(c)<32 for c in path):
            raise ValueError("Unsafe reviewed path")
        full=safe_repo_file(path)
        if full.is_symlink() or not full.is_file():
            raise ValueError(f"Expected an ordinary reviewed file: {path}")
    original=os.environ.get("GIT_INDEX_FILE")
    with tempfile.TemporaryDirectory(prefix="hopper-reviewed-index-") as tmp:
        os.environ["GIT_INDEX_FILE"]=str(pathlib.Path(tmp)/"index")
        try:
            git("read-tree","HEAD")
            # Literal reviewed paths, no glob syntax, no automatic force-add.
            git("--literal-pathspecs","add","--",*paths)
            selected=set(git("diff","--cached","--name-only","-z").decode().split("\0"))-{""}
            if not selected.issubset(paths):
                raise ValueError("Temporary index contains an unreviewed change")
            result=pack_staged(out,batch_bytes)
            result["reviewed_files"]=sorted(paths)
            result["changed_files"]=sorted(selected)
            result["temporary_index"]=True
            (out/"manifest.json").write_text(json.dumps(result,indent=2)+"\n")
            return result
        finally:
            if original is None:os.environ.pop("GIT_INDEX_FILE",None)
            else:os.environ["GIT_INDEX_FILE"]=original

def pack_tree(out,batch_bytes):
    """Plan independent direct-child Git tree uploads in bottom-up layers.

    Parents reference their exact expected child tree SHA; a publisher must
    verify each child exists with matching SHA before advancing. A whole
    unchanged subtree requires no call. No connector/push is invoked here.
    """
    out.mkdir(parents=True,exist_ok=False)
    parent=git("rev-parse","HEAD").decode().strip()
    base=git("rev-parse","HEAD^{tree}").decode().strip()
    expected=git("write-tree").decode().strip()
    nodes=[];binaries=[];binary_by_sha={}
    def tree_entries(sha):
        if sha is None:return {}
        result={}
        for raw in git("ls-tree","-z",sha).split(b"\0"):
            if not raw:continue
            attrs,name=raw.split(b"\t",1);mode,kind,oid=attrs.decode().split(" ")
            result[name.decode()]={"mode":mode,"type":kind,"sha":oid}
        return result
    def build(old,new,path,depth):
        old_items=tree_entries(old);new_items=tree_entries(new)
        entries=[];children=[]
        for name in sorted(old_items.keys()|new_items.keys()):
            prior=old_items.get(name);now=new_items.get(name)
            if prior==now:continue
            if now is None:
                entries.append({"path":name,"mode":prior["mode"],"type":prior["type"],"sha":None});continue
            if now["type"]=="tree":
                prior_sha=prior["sha"] if prior and prior["type"]=="tree" else None
                child=build(prior_sha,now["sha"],path+"/"+name,depth+1)
                children.append(child)
                entries.append({"path":name,"mode":now["mode"],"type":"tree","sha":now["sha"]})
            elif now["type"]=="blob":
                oid=now["sha"];raw=git("cat-file","blob",oid)
                try:
                    text=raw.decode("utf-8")
                    if "\0" in text:raise UnicodeError()
                    entries.append({"path":name,"mode":now["mode"],"type":"blob","content":text})
                except UnicodeError:
                    if oid not in binary_by_sha:
                        leaf=f"binary-{len(binaries):03}"
                        (out/leaf).write_bytes(raw)
                        binary_by_sha[oid]=leaf;binaries.append({"sha":oid,"file":leaf})
                    entries.append({"path":name,"mode":now["mode"],"type":"blob","sha":oid})
            else:
                # Explicit gitlinks are recorded by exact SHA; caller reviews.
                entries.append({"path":name,"mode":now["mode"],"type":now["type"],"sha":now["sha"]})
        ids=[];batch=[];size=0
        node_id=f"tree-{len(nodes):03}"
        def flush():
            nonlocal batch,size
            if batch:
                name=f"{node_id}-{len(ids):02}.json"
                (out/name).write_text(json.dumps(batch,ensure_ascii=False));ids.append(name);batch=[];size=0
        for entry in entries:
            n=len(json.dumps(entry,ensure_ascii=False).encode())
            if size+n>batch_bytes:flush()
            batch.append(entry);size+=n
        flush()
        nodes.append({"id":node_id,"path":path,"depth":depth,"base_tree":old,"expected_tree":new,"children":children,"batches":ids})
        return node_id
    root=build(base,expected,"",0)
    result={"parent":parent,"base_tree":base,"expected_index_tree":expected,"root":root,
            "nodes":nodes,"binary_blobs":binaries,"batches":sum(len(x["batches"]) for x in nodes),
            "max_depth":max(x["depth"] for x in nodes)}
    (out/"manifest.json").write_text(json.dumps(result,indent=2)+"\n")
    return {"parent":parent,"expected_index_tree":expected,"nodes":len(nodes),"batches":result["batches"],"max_depth":result["max_depth"],"binary_blobs":len(binaries)}

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="command",required=True)
    q=sub.add_parser("plan");q.add_argument("--width",type=int,default=6);q.add_argument("--batch",type=int,default=12);q.add_argument("--out",type=pathlib.Path)
    q=sub.add_parser("review-patch");q.add_argument("patch",type=pathlib.Path)
    q=sub.add_parser("evidence");q.add_argument("files",nargs="+",type=pathlib.Path);q.add_argument("--apply",action="store_true")
    q=sub.add_parser("verify");q.add_argument("--all",action="store_true");q.add_argument("--component",action="append",default=[]);q.add_argument("--out",type=pathlib.Path)
    q=sub.add_parser("upstream-delta");q.add_argument("--repo",type=pathlib.Path,required=True);q.add_argument("--base",required=True);q.add_argument("--head",required=True);q.add_argument("--out",type=pathlib.Path)
    q=sub.add_parser("verify-upstream-data");q.add_argument("--repo",type=pathlib.Path,required=True);q.add_argument("--base",required=True);q.add_argument("--head",required=True);q.add_argument("--out",type=pathlib.Path)
    q=sub.add_parser("pack-staged");q.add_argument("out",type=pathlib.Path);q.add_argument("--batch-bytes",type=int,default=85000)
    q=sub.add_parser("pack-tree");q.add_argument("out",type=pathlib.Path);q.add_argument("--batch-bytes",type=int,default=85000)
    q=sub.add_parser("pack-worktree");q.add_argument("out",type=pathlib.Path);q.add_argument("--file-list",type=pathlib.Path,required=True);q.add_argument("--batch-bytes",type=int,default=240000)
    a=p.parse_args()
    if a.command=="plan":
        if not 1<=a.width<=6 or not 1<=a.batch<=40:p.error("width must be 1..6; batch 1..40")
        result=plan_batches(a.width,a.batch)
    elif a.command=="review-patch":result=review_patch(a.patch)
    elif a.command=="evidence":
        facts,changes=review_evidence(a.files);result={"changes":changes,"counts":dict(collections.Counter(r["status"] for r in facts.values())),"applied":a.apply}
        if a.apply:apply_evidence(facts)
    elif a.command=="verify":result=verify(a.all,a.component)
    elif a.command=="upstream-delta":result=upstream_delta(a.repo,a.base,a.head)
    elif a.command=="verify-upstream-data":result=check_upstream_data(a.repo,a.base,a.head)
    else:
        if not 1024<=a.batch_bytes<=240000:p.error("batch size outside 1024..240000")
        if a.command=="pack-worktree":result=pack_reviewed_worktree(a.out,a.batch_bytes,a.file_list)
        else:result=pack_tree(a.out,a.batch_bytes) if a.command=="pack-tree" else pack_staged(a.out,a.batch_bytes)
    text=json.dumps(result,indent=2)+"\n"
    if a.command in ("plan","verify","upstream-delta","verify-upstream-data") and a.out:a.out.write_text(text)
    else:print(text,end="")
    if a.command in ("verify","verify-upstream-data") and not result["pass"]:return 1
    return 0
if __name__=="__main__":raise SystemExit(main())
