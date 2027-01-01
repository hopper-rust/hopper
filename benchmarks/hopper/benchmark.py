#!/usr/bin/env python3
"""Parity-first Hopper workloads with paired releases, process RSS, and optional builds.

Linux only, single benchmark job; no external requests. Do not publish pilot ratios
as definitive. Run from a quiet machine and explicitly attest the compiler profiles.
"""
from __future__ import annotations
import argparse, contextlib, datetime, hashlib, json, math, os, pathlib, platform
import re, shutil, signal, socket, statistics, subprocess, tempfile, time, urllib.request
import zipfile

P=pathlib.Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--checkout",type=P,required=True,help="Pinned upstream checkout; Rust and public data")
p.add_argument("--blood-checkout",type=P,help="Integrated Blood workspace checkout for optional build test")
p.add_argument("--rust-cli",type=P,required=True)
p.add_argument("--rust-server",type=P,required=True)
p.add_argument("--blood-converter",type=P,required=True)
p.add_argument("--blood-server",type=P,required=True)
p.add_argument("--blood-checker",type=P)
p.add_argument("--rust-checked-oracle",type=P,help="Optimized blood/qa/rust checked-oracle, calls upstream Rust core unchanged")
p.add_argument("--jar",type=P,action="append",default=[],help="Optional trusted local MIT JAR; included only if exact Checked JSON matches")
p.add_argument("--samples",type=int,default=31)
p.add_argument("--startup-samples",type=int,default=5)
p.add_argument("--build-side",choices=["rust","blood","both"],default="both",help="Run only an explicitly selected build side when diagnosing failures")
p.add_argument("--build-only",action="store_true",help="Skip runtime and startup benchmarks, run only optional builds")
p.add_argument("--build-repeats",type=int,default=0,help="Optional compiler-cold + unchanged-warm + edited-warm release builds for each language")
p.add_argument("--blood-server-entry",default="hopper.server.main")
p.add_argument("--cargo",default=os.environ.get("CARGO","cargo"))
p.add_argument("--blood",default=os.environ.get("BLOOD","blood"))
p.add_argument("--profile-attestation",required=True,help="Record exact release commands/toolchain; binaries have no inferred profile")
p.add_argument("--pilot",action="store_true")
p.add_argument("--work-dir",type=P,help="Parent for disposable source/build copies; choose disk-backed scratch for cold builds")
p.add_argument("--out",type=P,required=True)
a=p.parse_args()
if not (1<=a.samples<=200 and 1<=a.startup_samples<=30 and 0<=a.build_repeats<=10):
    p.error("sample/repeat limits exceeded")
if bool(a.blood_checker)!=bool(a.rust_checked_oracle):p.error("provide both checker executables or neither")
if a.build_repeats and not a.blood_checkout:p.error("--build-repeats requires --blood-checkout")
if a.build_only and not a.build_repeats:p.error("--build-only requires --build-repeats")
a.checkout=a.checkout.resolve()
a.out=a.out.resolve()

def sha(path):return hashlib.sha256(P(path).read_bytes()).hexdigest()
def load():return list(os.getloadavg())
def cpu():
    try:return len(os.sched_getaffinity(0))
    except AttributeError:return os.cpu_count()
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
report={"schema":1,"started_at":stamp(),"machine":{"platform":platform.platform(),"cpu_affinity_count":cpu(),"load_avg_start":load()},
        "profile_attestation":a.profile_attestation,"pilot":a.pilot,"samples_per_runtime_pair":a.samples,
        "startup_samples":a.startup_samples,"build_repeats":a.build_repeats,"binaries":{},"startup":[],
        "workloads":[],"builds":[],"excluded":[{"workload":"generation","reason":"Current Blood starter/recipe/native code generation is not an equivalent complete original Rust generator output."}],
        "limits":["No guarantees of CPU isolation; check load averages, process contention and thermal conditions before interpreting.",
                  "Cold startup means new process, not flushed OS filesystem cache. Warm HTTP consumes full response bytes.",
                  "Process RSS is Linux wait4 ru_maxrss (KiB), sampled by a small native exec/fork wrapper to avoid inheriting Python benchmark RSS; server RSS is VmHWM. Build RSS is peak child process RSS, not sum of concurrently live processes.",
                  "Full output parity required before timing. Timings include startup/I/O/serialization and implementation-specific work; they are not pure language performance."]}
def save():
    report["updated_at"]=stamp()
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
def summary(rows):
    times=[x["wall_ms"] for x in rows]
    out={"n":len(times),"p50_ms":statistics.median(times),"p95_ms":sorted(times)[max(0,math.ceil(.95*len(times))-1)],"min_ms":min(times),"max_ms":max(times)}
    rss=[x["peak_rss_kib"] for x in rows if x.get("peak_rss_kib") is not None]
    if rss:out.update({"p50_peak_rss_kib":statistics.median(rss),"max_peak_rss_kib":max(rss)})
    return out

# A tiny exec/fork helper avoids contaminating ru_maxrss with the Python
# process's large parsed HTTP JSON. Files avoid output-pipe blocking.
def run(cmd,cwd,stdin=b"",env=None,timeout=90):
    with tempfile.TemporaryDirectory(prefix="hopper-measure-") as d:
        metrics=P(d)/"metrics"
        with tempfile.TemporaryFile() as inp,tempfile.TemporaryFile() as out,tempfile.TemporaryFile() as err:
            inp.write(stdin);inp.seek(0)
            child=subprocess.Popen([str(RSS_RUNNER),str(metrics),*map(str,cmd)],cwd=cwd,stdin=inp,stdout=out,stderr=err,start_new_session=True,env=env)
            try:child.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid,signal.SIGKILL);child.wait();raise
            out.seek(0);err.seek(0);data=out.read();errors=err.read()
            if child.returncode:raise RuntimeError({"command":list(map(str,cmd)),"code":child.returncode,"stderr":errors.decode(errors="replace")[-4000:]})
            duration,rss=metrics.read_text().split()
            return {"wall_ms":float(duration),"peak_rss_kib":int(rss),"stdout_bytes":len(data),"stderr_tail":errors.decode(errors="replace")[-2000:]},data

def equal_json(x,y):return json.loads(x)==json.loads(y)
def convert_projection(raw,blood):
    value=json.loads(raw)
    out={k:value[k] for k in ("hooks","key_defaults","statements","converted","kept","classes")}
    if blood and isinstance(out["classes"],dict):out["classes"]=out["classes"]["files"]
    # Rust CLI deliberately does not expose the extra native settings/sunrise fields.
    # Compare exactly its six public fields; never imply parity of extra output.
    return out

def paired_process(name,commands,inputs,project,description):
    baseline={}
    try:
        for lang in ("rust","blood"):
            info,data=run(commands[lang],a.checkout,inputs.get(lang,b""))
            baseline[lang]=project(data,lang)
        if baseline["rust"]!=baseline["blood"]:
            report["excluded"].append({"workload":name,"reason":"Semantic output mismatch; no timing reported"})
            save();return
    except Exception as e:
        report["excluded"].append({"workload":name,"reason":"Parity gate failed","diagnostic":str(e)[:1200]});save();return
    results={"rust":[],"blood":[]}
    for i in range(a.samples):
        for lang in (("rust","blood") if i%2==0 else ("blood","rust")):
            info,data=run(commands[lang],a.checkout,inputs.get(lang,b""))
            if project(data,lang)!=baseline[lang]:raise RuntimeError("Output changed during timed execution: "+name)
            results[lang].append(info)
    row={"workload":name,"mode":"fresh_process_warm_filesystem","parity":"exact_projected_JSON","description":description,
         "commands":{k:list(map(str,v)) for k,v in commands.items()},"projection_sha256":hashlib.sha256(json.dumps(baseline["rust"],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
         "raw":results,"summary":{k:summary(v) for k,v in results.items()},"load_avg_after":load()}
    row["rust_over_blood_p50_ratio"]=row["summary"]["rust"]["p50_ms"]/row["summary"]["blood"]["p50_ms"]
    report["workloads"].append(row);save()

def hwm(pid):
    try:
        for line in P(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith("VmHWM:"):return int(line.split()[1])
    except OSError:pass
    return None
def get(port,path):
    req=urllib.request.Request(f"http://127.0.0.1:{port}{path}")
    with urllib.request.urlopen(req,timeout=10) as response:return response.status,response.read(),dict(response.headers)
@contextlib.contextmanager
def server(binary,lang):
    with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
    cmd=[binary,a.checkout,str(port)] if lang=="blood" else [binary,"--listen",f"127.0.0.1:{port}","--library",a.checkout/"library","--no-cache"]
    with tempfile.TemporaryFile() as logs:
        start=time.perf_counter_ns()
        child=subprocess.Popen(list(map(str,cmd)),cwd=a.checkout,stdout=logs,stderr=logs,start_new_session=True)
        try:
            for _ in range(3000):
                if child.poll() is not None:logs.seek(0);raise RuntimeError(logs.read().decode(errors="replace"))
                try:
                    if get(port,"/api/builds")[0]==200:break
                except OSError:pass
                time.sleep(.005)
            else:raise RuntimeError("Server did not become ready")
            info={"wall_ms":(time.perf_counter_ns()-start)/1e6,"peak_rss_kib":hwm(child.pid)}
            yield port,child.pid,info
        finally:
            if child.poll() is None:os.killpg(child.pid,signal.SIGTERM)
            try:child.wait(timeout=5)
            except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()

def http_pair(bins):
    startup={"rust":[],"blood":[]}
    for i in range(a.startup_samples):
        for lang in (("rust","blood") if i%2==0 else ("blood","rust")):
            with server(bins[lang],lang) as (_,_,info):startup[lang].append(info)
    report["startup"].append({"workload":"ready_GET_api_builds","mode":"fresh_process_warm_filesystem","raw":startup,"summary":{k:summary(v) for k,v in startup.items()},"load_avg_after":load()});save()
    paths=["/api/builds","/api/library","/api/library/full","/api/library/entries","/api/survey","/api/survey/find?q=Sodium","/site.css","/sitemap.xml"]
    with server(bins["rust"],"rust") as (rp,rpid,_),server(bins["blood"],"blood") as (bp,bpid,_):
        ports={"rust":rp,"blood":bp};pids={"rust":rpid,"blood":bpid}
        for path in paths:
            r=get(rp,path);b=get(bp,path)
            mode="exact_JSON" if path.startswith("/api/") else "exact_bytes"
            if r[0]!=b[0] or not (equal_json(r[1],b[1]) if mode=="exact_JSON" else r[1]==b[1]):
                report["excluded"].append({"workload":path,"reason":"HTTP body/status parity mismatch"});save();continue
            # Explicit untimed warm-up on both warmed server processes.
            for _ in range(3):
                get(rp,path);get(bp,path)
            rows={"rust":[],"blood":[]}
            for i in range(a.samples):
                for lang in (("rust","blood") if i%2==0 else ("blood","rust")):
                    start=time.perf_counter_ns();status,body,_=get(ports[lang],path);ms=(time.perf_counter_ns()-start)/1e6
                    expected=r[1] if lang=="rust" else b[1]
                    if status!=200 or body!=expected:raise RuntimeError("HTTP response changed during run "+path)
                    rows[lang].append({"wall_ms":ms,"stdout_bytes":len(body),"peak_rss_kib":hwm(pids[lang])})
            result={"workload":path,"mode":"warm_HTTP_GET_full_response","parity":mode,"response_bytes":{"rust":len(r[1]),"blood":len(b[1])},
                    "raw":rows,"summary":{k:summary(v) for k,v in rows.items()},"load_avg_after":load()}
            result["rust_over_blood_p50_ratio"]=result["summary"]["rust"]["p50_ms"]/result["summary"]["blood"]["p50_ms"]
            report["workloads"].append(result);save()

def capture(jar):
    data=jar.read_bytes()
    return {"slug":"benchmod","project":{"project_type":"mod","slug":"benchmod","title":"Benchmark fixture","license":{"id":"MIT"},"icon_url":None,"loaders":["fabric","neoforge"],"game_versions":["26.3"]},
            "versions":[{"id":"benchv1","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[{"filename":jar.name,"primary":True,"url":"https://cdn.modrinth.com/data/example/"+jar.name,"size":len(data),"hashes":{"sha512":hashlib.sha512(data).hexdigest()}}]}]}

def build_bench(work):
    # Each side gets a fresh disposable source copy and compiler-cache directory.
    # Dependency stores are deliberately already-populated/offline; never wipe the user's caches.
    build_rows={"rust":[],"blood":[]}
    for i in range(a.build_repeats):
        for lang in (("rust","blood") if i%2==0 else ("blood","rust")):
            if a.build_side!="both" and lang!=a.build_side:continue
            with tempfile.TemporaryDirectory(prefix=f"build-{lang}-",dir=work) as td, tempfile.TemporaryDirectory(prefix="hopper-blood-source-") as independent:
                local=P(td)
                # Blood refuses artifact caches beneath a checkout. Source is small;
                # put it in an independent filesystem root and keep compiler cache on disk.
                root=local/"source" if lang=="rust" else P(independent)/"source"
                shutil.copytree(a.checkout if lang=="rust" else a.blood_checkout,root,
                                ignore=shutil.ignore_patterns(".git","target","bin","artifacts","__pycache__",".blood"))
                env=dict(os.environ)
                if lang=="rust":
                    env.update(CARGO_TARGET_DIR=str(local/"cargo-target"),CARGO_NET_OFFLINE="true",CARGO_BUILD_JOBS="1")
                    cwd=root;cmd=[a.cargo,"build","--release","--locked","--offline","-j","1","-p","hopper-server"]
                    file=root/"server/src/main.rs";old="hopper-server:";new="hopper-server benchmark:"
                    artifact=local/"cargo-target/release/hopper-server"
                else:
                    env.update(BLOOD_CACHE_DIR=str(local/"blood-cache"),BLOOD_OFFLINE="1",BLOOD_JOBS="1")
                    cwd=root/"blood";cmd=[a.blood,"--frozen","build",a.blood_server_entry,"--release","-o",local/"hopper-server-blood"]
                    file=root/"blood/server/server.blood";old="Local Blood server:";new="Local Blood server benchmark:"
                    artifact=local/"hopper-server-blood"
                times={}
                try:
                    times["compiler_cold"],_=run(cmd,cwd,env=env,timeout=1200)
                    times["compiler_cold"].update(artifact_sha256=sha(artifact),artifact_bytes=artifact.stat().st_size)
                    times["unchanged_warm"],_=run(cmd,cwd,env=env,timeout=1200)
                    times["unchanged_warm"].update(artifact_sha256=sha(artifact),artifact_bytes=artifact.stat().st_size)
                    original=file.read_text()
                    if old not in original:raise RuntimeError("Edit fixture not found: "+str(file))
                    file.write_text(original.replace(old,new,1))
                    times["edited_warm"],_=run(cmd,cwd,env=env,timeout=1200)
                    times["edited_warm"].update(artifact_sha256=sha(artifact),artifact_bytes=artifact.stat().st_size)
                    if times["edited_warm"]["artifact_sha256"]==times["unchanged_warm"]["artifact_sha256"]:
                        raise RuntimeError("Edited source did not change built executable")
                    build_rows[lang].append({"repeat":i,"timings":times,"load_avg_after":load(),"command":list(map(str,cmd)),
                                            "edit_file":str(file.relative_to(root)),"edit_from":old,"edit_to":new})
                except Exception as error:
                    report["excluded"].append({"workload":"release_server_build_"+lang,"reason":str(error)[:4000],"repeat":i})
                report["builds"]=build_rows;save()
    report["build_summary"]={lang:{phase:summary([r["timings"][phase] for r in rows]) for phase in ("compiler_cold","unchanged_warm","edited_warm")} for lang,rows in build_rows.items() if rows}
    save()

paths={"rust-cli":a.rust_cli,"rust-server":a.rust_server,"blood-server":a.blood_server,"blood-converter":a.blood_converter}
if a.blood_checker:paths.update({"rust-checked-oracle":a.rust_checked_oracle,"blood-checker":a.blood_checker})
with tempfile.TemporaryDirectory(prefix="hopper-benchmark-",dir=a.work_dir) as temp:
    work=P(temp);bin_dir=work/"bin";bin_dir.mkdir();bins={}
    RSS_RUNNER=work/"rss-runner"
    subprocess.run([os.environ.get("CC","cc"),"-O2","-Wall","-Wextra",str(P(__file__).with_name("rss_runner.c")),"-o",str(RSS_RUNNER)],check=True)
    for name,original in paths.items():
        source=original.resolve();dest=bin_dir/name;shutil.copy2(source,dest);bins[name]=dest
        report["binaries"][name]={"source":str(source),"sha256":sha(dest),"bytes":dest.stat().st_size}
    save()
    if not a.build_only:
        http_pair({"rust":bins["rust-server"],"blood":bins["blood-server"]})
        # Exact original Java test fixtures, whole generated Rust body projection.
        test_source=(a.checkout/"core/src/convert/tests.rs").read_text()
        for name in ("key_loop_in_a_tick","chat_and_null_checks","hud_drawing_and_messages"):
            match=re.search(r'fn '+name+r'\(\) \{\s*let c = run\(r#"(.*?)"#\);',test_source,re.S)
            if not match:report["excluded"].append({"workload":name,"reason":"Original fixture not found"});continue
            directory=work/name;directory.mkdir();source=match[1];(directory/"Test.java").write_text(source)
            inp=json.dumps([{"path":"Test.java","text":source}]).encode()
            commands={"rust":[bins["rust-cli"],"convert",directory,"--json"],"blood":[bins["blood-converter"]]}
            paired_process("convert/"+name,commands,{"blood":inp},lambda data,lang:convert_projection(data,lang=="blood"),
                           "Original Rust CLI reads the Java directory and library; Blood consumes same file as JSON. Exact common conversion fields only; input and library-loading overhead differ.")
        if a.blood_checker:
            jar=work/"synthetic.jar"
            with zipfile.ZipFile(jar,"w",compression=zipfile.ZIP_STORED) as z:
                for name,body in [("fabric.mod.json",json.dumps({"id":"benchmod","version":"1","license":"MIT","name":"Benchmark"})),("assets/benchmod/lang/en_us.json","{}")]:
                    z.writestr(zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0)),body)
            for j in [jar,*[x.resolve() for x in a.jar]]:
                meta=work/(j.name+".json");meta.write_text(json.dumps(capture(j)))
                commands={"rust":[bins["rust-checked-oracle"],a.checkout/"library",j,meta],"blood":[bins["blood-checker"],a.checkout/"library","--checked",j,meta]}
                paired_process("checker/"+j.name,commands,{},lambda data,_:json.loads(data),
                               "Both use the same synthetic capture/JAR bytes and complete mapping library. Exact entire Checked JSON gate; native Blood additionally recomputes captured digest and stricter local license checks, unlike the upstream offline core oracle.")
        else:report["excluded"].append({"workload":"checker","reason":"Matched optimized offline Rust Checked oracle not supplied. Original networked CLI is not a safe comparable offline workload."})
    if a.build_repeats:build_bench(work)
report["finished_at"]=stamp();report["machine"]["load_avg_end"]=load();save()
print(json.dumps({"output":str(a.out),"timed_workloads":len(report["workloads"]),"startup":len(report["startup"]),"excluded":report["excluded"],"pilot":a.pilot},indent=2))
