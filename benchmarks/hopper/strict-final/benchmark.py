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
p.add_argument("--rust-cli",type=P,required=True,help="Original optimized CLI retained for profile/fingerprint; conversion requires the full oracle")
p.add_argument("--rust-full-converter-oracle",type=P,help="Optimized exact all-field Rust Converted wire adapter; without it conversion is not timed")
p.add_argument("--blood-browser-wasm",type=P,help="Optimized actual native browser module")
p.add_argument("--rust-browser-starter-oracle",type=P,help="Optimized unchanged original browser starter oracle")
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
if bool(a.blood_browser_wasm)!=bool(a.rust_browser_starter_oracle):p.error("provide both browser starter artifacts or neither")
if a.blood_browser_wasm and not a.blood_checkout:p.error("browser starter requires --blood-checkout for JS adapter")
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
        "workloads":[],"builds":[],"excluded":[{"workload":"generic_generation","reason":"No broad generator benchmark; only strict exact supported original-format browser source ZIP pairs may be measured."}],
        "limits":["No guarantees of CPU isolation; check load averages, process contention and thermal conditions before interpreting.",
                  "Cold startup means new process, not flushed OS filesystem cache. Warm HTTP consumes full response bytes.",
                  "Process RSS is Linux wait4 ru_maxrss (KiB), sampled by a small native exec/fork wrapper to avoid inheriting Python benchmark RSS; server RSS is VmHWM. Build RSS is peak child process RSS, not sum of concurrently live processes.",
                  "Complete output parity required before timing, no old six-field converter projection. Starter ZIP comparison is exact archive filename and all extracted file bytes. Timings include startup/I/O/serialization and implementation-specific work; they are not pure language performance."]}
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

def canonical_json(raw):
    # Unlike Python dict equality this distinguishes true from 1 and 1 from 1.0.
    return json.dumps(json.loads(raw),sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def equal_json(x,y):return canonical_json(x)==canonical_json(y)
LOOPBACK_OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}))

def paired_process(name,commands,inputs,project,description,input_evidence=None):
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
    row={"workload":name,"mode":"fresh_process_warm_filesystem","parity":"exact_complete_JSON","description":description,
         "commands":{k:list(map(str,v)) for k,v in commands.items()},"input_evidence":input_evidence or {k:hashlib.sha256(v).hexdigest() for k,v in inputs.items()},"output_sha256":hashlib.sha256(json.dumps(baseline["rust"],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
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
    with LOOPBACK_OPENER.open(req,timeout=10) as response:return response.status,response.read(),dict(response.headers)
@contextlib.contextmanager
def server(binary,lang):
    with socket.socket() as s:s.bind(("127.0.0.1",0));port=s.getsockname()[1]
    cmd=[binary,a.checkout,str(port)] if lang=="blood" else [binary,"--listen",f"127.0.0.1:{port}","--library",a.checkout/"library","--no-cache"]
    with tempfile.TemporaryFile() as logs:
        start=time.perf_counter_ns()
        child=subprocess.Popen(list(map(str,cmd)),cwd=a.checkout,stdout=logs,stderr=logs,start_new_session=True)
        try:
            deadline=time.monotonic()+60
            while time.monotonic()<deadline:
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
            rh={k.lower():v for k,v in r[2].items()};bh={k.lower():v for k,v in b[2].items()}
            if r[0]!=b[0] or (rh.get("cache-control")!=bh.get("cache-control")) or not (equal_json(r[1],b[1]) if mode=="exact_JSON" else r[1]==b[1]):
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
            result={"workload":path,"mode":"warm_HTTP_GET_full_response","parity":mode,"response_bytes":{"rust":len(r[1]),"blood":len(b[1])},"cache_control":rh.get("cache-control"),"content_types":{"rust":rh.get("content-type"),"blood":bh.get("content-type")},
                    "raw":rows,"summary":{k:summary(v) for k,v in rows.items()},"load_avg_after":load()}
            result["rust_over_blood_p50_ratio"]=result["summary"]["rust"]["p50_ms"]/result["summary"]["blood"]["p50_ms"]
            report["workloads"].append(result);save()

def capture(jar):
    data=jar.read_bytes()
    return {"slug":"benchmod","project":{"project_type":"mod","slug":"benchmod","title":"Benchmark fixture","license":{"id":"MIT"},"icon_url":None,"loaders":["fabric","neoforge"],"game_versions":["26.3"]},
            "versions":[{"id":"benchv1","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[{"filename":jar.name,"primary":True,"url":"https://cdn.modrinth.com/data/example/"+jar.name,"size":len(data),"hashes":{"sha512":hashlib.sha512(data).hexdigest()}}]}]}

def archive_value(path,name):
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None:raise RuntimeError("Bad ZIP CRC")
        names=z.namelist()
        if len(names)!=len(set(names)):raise RuntimeError("Duplicate ZIP entries")
        return {"filename":name,"entries":{n:z.read(n).hex() for n in sorted(names)}}

def paired_starter(name,commands,zips,description,input_evidence):
    baselines={}
    try:
        for lang in ("rust","blood"):
            info,data=run(commands[lang],a.checkout)
            name_out=data.decode().strip()
            baselines[lang]=archive_value(zips[lang],name_out)
        if baselines["rust"]!=baselines["blood"]:
            report["excluded"].append({"workload":name,"reason":"Whole source archive name or extracted entry bytes differ"});save();return
    except Exception as e:
        report["excluded"].append({"workload":name,"reason":"Starter parity preflight failed","diagnostic":str(e)[:1600]});save();return
    samples={"rust":[],"blood":[]}
    for i in range(a.samples):
        for lang in (("rust","blood") if i%2==0 else ("blood","rust")):
            info,data=run(commands[lang],a.checkout)
            observed=archive_value(zips[lang],data.decode().strip())
            if observed!=baselines[lang]:raise RuntimeError("Starter output changed during timed execution: "+name)
            samples[lang].append(info)
    row={"workload":name,"mode":"fresh_process_warm_filesystem","parity":"exact_complete_ZIP_entry_names_and_bytes",
         "description":description,"commands":{k:list(map(str,v)) for k,v in commands.items()},"input_evidence":input_evidence,
         "output_sha256":hashlib.sha256(json.dumps(baselines["rust"],sort_keys=True).encode()).hexdigest(),
         "raw":samples,"summary":{k:summary(v) for k,v in samples.items()},"load_avg_after":load()}
    row["rust_over_blood_p50_ratio"]=row["summary"]["rust"]["p50_ms"]/row["summary"]["blood"]["p50_ms"]
    report["workloads"].append(row);save()

def browser_starter_pairs(bins,work):
    # Copy JS source and proof entry to freeze the ABI adapter during measurement.
    js=work/"browser-js";js.mkdir()
    source=a.blood_checkout.resolve()/"blood/browser"
    for name in ("hopper_browser.mjs","verify_starter.mjs","code_fixture.py"):
        shutil.copy2(source/name,js/name)
    report["browser_adapter"]={name:{"sha256":sha(js/name),"bytes":(js/name).stat().st_size} for name in ("hopper_browser.mjs","verify_starter.mjs","code_fixture.py")}
    save()
    with server(bins["blood-server"],"blood") as (bp,_,_),server(bins["rust-server"],"rust") as (rp,_,_):
        b=get(bp,"/api/library/full")[1];r=get(rp,"/api/library/full")[1]
        if not equal_json(b,r):
            report["excluded"].append({"workload":"browser_starters","reason":"Full library JSON differs"});save();return
    library=work/"library-full.json";library.write_bytes(b)
    resource=work/"browser-data.jar"
    with zipfile.ZipFile(resource,"w",compression=zipfile.ZIP_STORED) as z:
        z.writestr(zipfile.ZipInfo("fabric.mod.json",date_time=(2026,1,1,0,0,0)),json.dumps({"id":"benchmod","name":"Benchmark","version":"1","license":"MIT"}))
        z.writestr(zipfile.ZipInfo("assets/benchmod/lang/en_us.json",date_time=(2026,1,1,0,0,0)),"{}")
    code=work/"browser-code.jar"
    subprocess.run([os.environ.get("PYTHON","python3"),js/"code_fixture.py",code,"flow-keys"],check=True)
    # The synthetic fixture writer may timestamp entries with wall time. Freeze
    # bytes deterministically before either implementation sees the JAR.
    with zipfile.ZipFile(code) as z:contents=[(name,z.read(name)) for name in sorted(z.namelist())]
    with zipfile.ZipFile(code,"w",compression=zipfile.ZIP_STORED) as z:
        for name,body in contents:z.writestr(zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0)),body)
    for tag,jar,target,mode in [("data",resource,"horizon","success"),("flow_keys_scaffold",code,"sunrise","code")]:
        spec=capture(jar);spec.update(target=target,build="")
        f=work/(tag+".capture.json");f.write_text(json.dumps(spec))
        zip_paths={"rust":work/(tag+"-rust.zip"),"blood":work/(tag+"-blood.zip")}
        commands={"rust":[bins["rust-browser-starter-oracle"],a.checkout/"library",f,jar,zip_paths["rust"]],
                  "blood":[os.environ.get("NODE","node"),js/"verify_starter.mjs",bins["blood-browser-wasm"],library,f,jar,zip_paths["blood"],mode]}
        paired_starter("browser_starter/"+tag,commands,zip_paths,"Actual Rust native original web generator vs native Blood WASM through Node. Complete filename, every archive entry and exact extracted file bytes; ZIP compression representation intentionally not compared. Different runtime startup/library formats; subset only.",{"jar_sha256":sha(jar),"capture_sha256":sha(f),"library_json_sha256":sha(library)})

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
if a.rust_full_converter_oracle:paths["rust-full-converter-oracle"]=a.rust_full_converter_oracle
if a.blood_browser_wasm:paths.update({"rust-browser-starter-oracle":a.rust_browser_starter_oracle,"blood-browser-wasm":a.blood_browser_wasm})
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
        # The old pilot projected six original CLI fields. This final harness
        # never discards a semantic field. Input is identical Java JSON bytes.
        if a.rust_full_converter_oracle:
            source=(a.checkout/"core/src/convert/tests.rs").read_text()
            for name in ("key_loop_in_a_tick","chat_and_null_checks","hud_drawing_and_messages"):
                match=re.search(r'fn '+name+r'\(\) \{\s*let c = run\(r#"(.*?)"#\);',source,re.S)
                if not match:report["excluded"].append({"workload":name,"reason":"Original fixture not found"});continue
                inp=json.dumps([{"path":"Test.java","text":match[1]}]).encode()
                commands={"rust":[bins["rust-full-converter-oracle"]],"blood":[bins["blood-converter"]]}
                paired_process("convert_exact/"+name,commands,{"rust":inp,"blood":inp},lambda data,_:canonical_json(data),
                    "Same JSON Java input; unchanged original Rust core via full Converted adapter, no field projection. All original semantic fields compared plus explicit neutral extension slots (warnings/resources empty, complete:false); any difference excludes the workload.")
        else:report["excluded"].append({"workload":"conversion","reason":"No exact all-field Rust converter oracle supplied; final benchmark forbids six-field projection."});save()
        if a.blood_browser_wasm:browser_starter_pairs(bins,work)
        else:report["excluded"].append({"workload":"browser_starters","reason":"Both actual WASM and unchanged original starter oracle are required to compare entire extracted source archives."});save()
        if a.blood_checker:
            jar=work/"synthetic.jar"
            with zipfile.ZipFile(jar,"w",compression=zipfile.ZIP_STORED) as z:
                for name,body in [("fabric.mod.json",json.dumps({"id":"benchmod","version":"1","license":"MIT","name":"Benchmark"})),("assets/benchmod/lang/en_us.json","{}")]:
                    z.writestr(zipfile.ZipInfo(name,date_time=(2026,1,1,0,0,0)),body)
            extra_jars=[]
            for index,x in enumerate(a.jar):
                dest=work/f"trusted_{index}_{x.name}"
                shutil.copy2(x.resolve(),dest);extra_jars.append(dest)
            for j in [jar,*extra_jars]:
                meta=work/(j.name+".json");meta.write_text(json.dumps(capture(j)))
                commands={"rust":[bins["rust-checked-oracle"],a.checkout/"library",j,meta],"blood":[bins["blood-checker"],a.checkout/"library","--checked",j,meta]}
                paired_process("checker/"+j.name,commands,{},lambda data,_:canonical_json(data),
                               "Both use the same synthetic capture/JAR bytes and complete mapping library. Exact entire Checked JSON gate; native Blood additionally recomputes captured digest and stricter local license checks, unlike the upstream offline core oracle.",{"jar_sha256":sha(j),"capture_sha256":sha(meta)})
        else:report["excluded"].append({"workload":"checker","reason":"Matched optimized offline Rust Checked oracle not supplied. Original networked CLI is not a safe comparable offline workload."})
    if a.build_repeats:build_bench(work)
report["finished_at"]=stamp();report["machine"]["load_avg_end"]=load();save()
print(json.dumps({"output":str(a.out),"timed_workloads":len(report["workloads"]),"startup":len(report["startup"]),"excluded":report["excluded"],"pilot":a.pilot},indent=2))
