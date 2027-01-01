#!/usr/bin/env python3
"""Generate authored synthetic fixtures and compare two Hopper CLIs, no Java compiler needed.

Usage:
  python hopper_parity.py --out /tmp/hopper-fixtures
  python hopper_parity.py --out /tmp/hopper-run --rust /path/hopper --blood /path/hopper-blood --library /path/library
  # optional --port checks generated project manifest; --check-jars enables Modrinth lookups
No files overwritten. No external/mod-owned code is copied. Local JAR checks may use
Modrinth's public API for hash/license lookup. Use only the synthetic JARs here.
"""
import argparse, io, json, os, pathlib, struct, subprocess, tomllib, zipfile

def u16(n): return struct.pack(">H", n)
def utf(s):
    b = s.encode()
    return b'\1' + u16(len(b)) + b

def class_stub(name, owner, member):
    # Sufficient constant pool for Hopper scanner, not executable JVM bytecode.
    pool = (utf(name) + b'\7'+u16(1)+utf(owner)+b'\7'+u16(3)+utf(member)+utf('()V')
            +b'\x0c'+u16(5)+u16(6)+b'\x0a'+u16(4)+u16(7))
    return bytes.fromhex('cafebabe00000041')+u16(9)+pool+bytes.fromhex('0021000200000000000000000000')

def archive(entries):
    f = io.BytesIO()
    with zipfile.ZipFile(f, "w", zipfile.ZIP_DEFLATED) as z:
        for k,v in entries.items():
            z.writestr(zipfile.ZipInfo(k, (2026,1,1,0,0,0)), v)
    return f.getvalue()

def fabric(mod_id, license, **extras):
    d = dict(schemaVersion=1,id=mod_id,version="1.0",name=mod_id,environment="client",license=license)
    d.update(extras)
    return json.dumps(d)

def make(out):
    out.mkdir(parents=True)
    # Prefix designed to avoid colliding with existing Modrinth mod identifiers.
    stub = class_stub("demoparity/Main","net/minecraft/client/Minecraft","getInstance")
    unknown = class_stub("demoparity/Main","example/unknown/GenuinelyUnknown","unmapped")
    nested = archive({"fabric.mod.json":fabric("hopper_blood_parity_nested_fixture","MIT"),
                      "demoparity/Core.class":unknown})
    cases = {
      "mit": {"fabric.mod.json":fabric("hopper_blood_parity_001","MIT"),"demoparity/Main.class":stub},
      "unknown": {"fabric.mod.json":fabric("hopper_blood_parity_002","MIT"),"demoparity/Main.class":unknown},
      "closed": {"fabric.mod.json":fabric("hopper_blood_parity_003","ARR"),"demoparity/Main.class":stub},
      "nested": {"fabric.mod.json":fabric("hopper_blood_parity_004","MIT",jars=[{"file":"nested/vendor/core.jar"}]),
                 "demoparity/Main.class":stub,"nested/vendor/core.jar":nested},
      "neo": {"META-INF/neoforge.mods.toml":'modLoader="javafml"\nloaderVersion="[1,)"\nlicense="MIT"\n[[mods]]\nmodId="hopper_blood_parity_005"\nversion="1.0"\ndisplayName="Parity Fixture"\n',
              "demoparity/Main.class":stub},
    }
    for name, entries in cases.items(): (out/f"{name}.jar").write_bytes(archive(entries))
    (out/"broken.jar").write_bytes(b"not a zip")
    src=out/"java"
    src.mkdir()
    (src/"Demo.java").write_text('''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public class Demo implements ClientModInitializer {
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            int count = 1;
            count += 1;
            unknownUnsupportedMethod();
        });
    }
    private void unknownUnsupportedMethod() {}
}
''')
    return list(cases)+["broken"]

def invoke(exe,args,native=False):
    try:
        env=os.environ.copy()
        if native:
            env.update(HOPPER_BLOOD_NATIVE_CHECK="online", HOPPER_BLOOD_NATIVE_PORT="local", HOPPER_BLOOD_NATIVE_CONVERT="native")
            # No successful parity comparison may come from delegated Rust.
            env["HOPPER_RUST_BIN"]="/nonexistent/no-rust-fallback"
        r=subprocess.run([str(exe),*map(str,args)],text=True,capture_output=True,input="",timeout=120,env=env)
        return dict(exit=r.returncode,stdout=r.stdout,stderr=r.stderr)
    except subprocess.TimeoutExpired: return dict(exit=-1,stdout="",stderr="timed out")
    except OSError as e: return dict(exit=-1,stdout="",stderr=str(e))

def parsed(r):
    try: return json.loads(r["stdout"])
    except json.JSONDecodeError: return None

def compare_json(a,b):
    if a["exit"]!=0 or b["exit"]!=0: return False
    aa,bb=parsed(a),parsed(b)
    return aa is not None and bb is not None and aa==bb

def convert_semantics(r):
    j=parsed(r)
    if not isinstance(j,dict): return None
    # Source lines intentionally differ between Rust and Blood. Compare coverage, hooks
    # and TODO counts here; generated-language semantics need independent SDK and gameplay tests.
    h=j.get("hooks",{})
    return dict(statements=j.get("statements"), converted=j.get("converted"),
                kept=j.get("kept"), key_defaults=j.get("key_defaults"),
                hooks={k:[(block.get("file"),sum("TODO" in str(line) for line in block.get("lines",[]))) for block in v] for k,v in h.items()})

def project_manifest(folder, target):
    f=folder/f"{target}-mod.toml"
    if not f.exists(): return None
    d=tomllib.loads(f.read_text())
    return {k:d.get(k) for k in ("id","name","version","side","api","capabilities","native","wasm")}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=pathlib.Path,required=True)
    p.add_argument("--rust",type=pathlib.Path)
    p.add_argument("--blood",type=pathlib.Path)
    p.add_argument("--library",type=pathlib.Path)
    p.add_argument("--check-jars",action="store_true")
    p.add_argument("--port",action="store_true")
    a=p.parse_args()
    cases=make(a.out)
    if not (a.rust and a.blood and a.library):
        print("Synthetic fixtures written; no executable parity test performed.")
        return 0
    rpath,bpath=a.rust.resolve(),a.blood.resolve()
    lib=["--library",a.library.resolve()]
    results=[]
    def record(name, ra, ba, passed):
        results.append(dict(case=name,pass_=bool(passed),rust=ra,blood=ba))
    c=["convert",a.out/"java",*lib,"--json"]
    ra,ba=invoke(rpath,c),invoke(bpath,c,native=True)
    sem=convert_semantics(ra); record("convert: semantic metadata (not source code)",ra,ba,ra["exit"]==ba["exit"]==0 and sem is not None and sem==convert_semantics(ba))
    ra,ba=invoke(rpath,["builds"]),invoke(bpath,["builds"],native=True)
    record("build list",ra,ba,ra["exit"]==ba["exit"]==0 and ra["stdout"]==ba["stdout"])
    if a.check_jars:
      for t in ("horizon","sunrise"):
       for case in cases:
        cmd=["check",a.out/f"{case}.jar",*lib,"--target",t,"--json"]
        ra,ba=invoke(rpath,cmd),invoke(bpath,cmd,native=True)
        # Broken input must fail independently; other failed inputs are not a parity pass.
        passed=(ra["exit"]==ba["exit"]==1) if case=="broken" else compare_json(ra,ba)
        record(f"{t}:{case}",ra,ba,passed)
    if a.port:
      for t in ("horizon","sunrise"):
       for case in ("mit","closed"):
        roots=[a.out/f"{t}-{case}-{s}" for s in ("rust","blood")]
        cmd=["port",a.out/f"{case}.jar",*lib,"--target",t,"--yes","--license",("MIT" if case=="mit" else "ARR"),"--out"]
        ra,ba=invoke(rpath,[*cmd,roots[0]]),invoke(bpath,[*cmd,roots[1]],native=True)
        if case=="closed":
            passed=ra["exit"]==ba["exit"]==1 and not any(x.exists() for x in roots)
        else:
            ma,mb=[project_manifest(x,t) for x in roots]
            passed=ra["exit"]==ba["exit"]==0 and ma is not None and ma==mb
        record(f"{t}:port:{case} (manifest only)",ra,ba,passed)
    (a.out/"parity.json").write_text(json.dumps(results,indent=2))
    for r in results: print("PASS" if r["pass_"] else "FAIL",r["case"])
    return int(not all(r["pass_"] for r in results))

if __name__=="__main__": raise SystemExit(main())
