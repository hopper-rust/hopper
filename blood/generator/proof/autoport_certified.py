#!/usr/bin/env python3
"""End-to-end generator proof using the actual Blood exporter QA corpus and Rust oracle.

All mutated archives below are adversarial test inputs, not publisher artifacts. Re-hash
modified JAR/source inputs and update the export index as applicable to test the independent
certificate (rather than relying on a mere digest mismatch). No network/production writes.
"""
import argparse, hashlib, io, json, pathlib, re, struct, subprocess, tempfile, zipfile

def read_zip(path):
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        return {n: z.read(n) for n in z.namelist()}

def write_zip(path, files):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
        for n, data in files.items():
            info = zipfile.ZipInfo(n, (2026, 12, 31, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)

def sha(path):
    return hashlib.sha512(path.read_bytes()).hexdigest()

def rewrite_json(data):
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False).encode()

def replace_once(data, old, new):
    assert data.count(old) == 1, (old, data.count(old))
    return data.replace(old, new, 1)

def mutate_stackmap(data):
    """Locate a real nested Code/StackMapTable attribute by symbolic constant name."""
    stream = io.BytesIO(data)
    def u1(): return int.from_bytes(stream.read(1), "big")
    def u2(): return int.from_bytes(stream.read(2), "big")
    def u4(): return int.from_bytes(stream.read(4), "big")
    def skip(n): stream.seek(n, 1)
    assert u4() == 0xCAFEBABE
    skip(4)
    cp = {}
    for i in range(1, u2()):
        tag = u1()
        if tag == 1:
            cp[i] = stream.read(u2()).decode("utf-8")
        else:
            skip({7:2, 8:2, 16:2, 9:4, 10:4, 11:4, 12:4, 18:4, 15:3}[tag])
    skip(6)
    skip(2*u2())
    assert u2() == 0
    for _ in range(u2()):
        skip(6)
        for _ in range(u2()):
            attr=u2(); length=u4(); end=stream.tell()+length
            if cp[attr] == "Code":
                skip(4); skip(u4()); skip(8*u2())
                for _ in range(u2()):
                    sub=u2(); size=u4(); pos=stream.tell()
                    if cp[sub] == "StackMapTable":
                        assert data[pos:pos+size] == b"\x00\x01\x08"
                        return data[:pos+2]+b"\x09"+data[pos+3:]
                    skip(size)
            stream.seek(end)
    raise AssertionError("expected real StackMapTable")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("generator", type=pathlib.Path)
    parser.add_argument("qa", type=pathlib.Path)
    parser.add_argument("rust_oracle", type=pathlib.Path)
    parser.add_argument("results", type=pathlib.Path)
    parser.add_argument("--historical", type=pathlib.Path, help="previously validated guard source candidates")
    a=parser.parse_args()
    corpus=a.qa/"fixtures-final"/"guard"
    jar=corpus/"original.jar"; source=corpus/"source.zip"
    em=a.qa/"analyses-final"
    modurl="https://modrinth.com/mod/autoport-guard"
    repo="https://github.com/example/autoport-fixture"
    sf="src/main/java/demo/Main.java"
    root="fixture-v1.0.0/"
    src_entries=read_zip(source)
    jar_entries=read_zip(jar)
    result={"scope":"synthetic JDK21 source/classes, authentic native Blood exporter on controlled loopback; not in-game", "positive":[], "negative":[], "starter":[]}

    def run(target, analysis, j, s, base, *, jd=None, sd=None, source_url=repo, murl=modurl, command="autoport-source"):
        args=[str(a.generator.resolve()),command]
        if command=="autoport-source": args += [target]
        args += [str(analysis),str(j),jd or sha(j),murl,str(s),sd or sha(s),source_url,str(base)]
        return subprocess.run(args,capture_output=True,text=True,timeout=90)

    rust=subprocess.run([str(a.rust_oracle.resolve())],input=json.dumps([{"path":sf,"text":src_entries[root+sf].decode()}]),capture_output=True,text=True,check=True)
    oracle=json.loads(rust.stdout)
    assert oracle["converted"]==oracle["statements"]==3 and oracle["kept"]==0

    with tempfile.TemporaryDirectory(prefix="autoport-cert-proof-") as tmp:
        d=pathlib.Path(tmp)
        for target,game,suffix in [("horizon","26.4.1",".hmod"),("sunrise","26.3",".smod")]:
            analysis=em/f"guard-{game}.zip"; base=d/f"guard-{target}"
            p=run(target,analysis,jar,source,base)
            output=base.with_suffix(suffix); assert p.returncode==0, p.stderr
            archive=read_zip(output); rustsource=archive["src/lib.rs"].decode()
            hook=rustsource.split("ClientTickPostEvent) {\n",1)[1].rsplit("    }\n}",1)[0].splitlines()
            hook=[line[8:] for line in hook]
            assert hook==oracle["hooks"]["client_tick_post"][0]["lines"], (hook,oracle)
            assert archive["LICENSE"]==jar_entries["LICENSE"] and archive["NOTICE-Source-MIT.txt"]==src_entries[root+"LICENSE"]
            cert=json.loads(archive["NOTICE-AUTOPORT.json"])
            assert cert["complete"] and not cert["sdk_compilation_verified"] and cert["source_bytecode_verified"] and not cert["missing"]
            assert cert["original_jar_sha512"]==sha(jar) and cert["source_archive_sha512"]==sha(source)
            exact=None
            if a.historical:
                exact=(a.historical/output.name).read_bytes()==output.read_bytes()
                assert exact
            result["positive"].append({"target":target,"sha256":hashlib.sha256(output.read_bytes()).hexdigest(),"rust_oracle_hook_equal":True,"license_equal":True,"byte_identical_to_historical":exact,"stdout":p.stdout.strip()})
            # Confirm no replacement of an existing output.
            before=output.read_bytes()
            repeated=run(target,analysis,jar,source,base)
            assert repeated.returncode!=0 and output.read_bytes()==before
            result["negative"].append({"name":"existing_"+target,"returncode":repeated.returncode,"diagnostic":repeated.stderr.strip(),"untouched":True})

        analysis=em/"guard-26.4.1.zip"
        authentic=read_zip(analysis)
        def negative(name, *, jm=None, sm=None, emut=None, args=None, expected=None):
            j=jar;s=source;ex=analysis
            jfiles=dict(jar_entries); sfiles=dict(src_entries); efiles=dict(authentic)
            if jm is not None:
                jm(jfiles);j=d/(name+".jar");write_zip(j,jfiles)
                idx=json.loads(efiles["index.json"]);idx["sha512"]=sha(j);efiles["index.json"]=rewrite_json(idx)
            if sm is not None:
                sm(sfiles);s=d/(name+"-source.zip");write_zip(s,sfiles)
                efiles["sources/"+sf]=sfiles[root+sf]
            if emut: emut(efiles)
            if jm is not None or sm is not None or emut:
                ex=d/(name+"-export.zip");write_zip(ex,efiles)
            base=d/name
            p=run("horizon",ex,j,s,base,**(args or {}))
            assert p.returncode!=0 and not any((d/(name+suffix)).exists() for suffix in (".hmod",".smod",".starter.zip")),(name,p.stdout,p.stderr)
            if expected: assert expected in p.stderr,(name,p.stderr,expected)
            result["negative"].append({"name":name,"returncode":p.returncode,"diagnostic":p.stderr.strip(),"no_output":True})

        def class_replace(old,new):
            return lambda f: f.__setitem__("demo/Main.class",replace_once(f["demo/Main.class"],old,new))
        def src_replace(old,new):
            return lambda f: f.__setitem__(root+sf,replace_once(f[root+sf],old,new))
        negative("source-hidden-method",sm=src_replace(b"    }\n}\n",b"    }\n    public void ignored() {}\n}\n"),expected="Unsupported whole-source Java shape")
        negative("source-literal-changed",sm=src_replace(b"Autoport fixture",b"Different phrase"),expected="Original class message differs")
        negative("source-extra-file",sm=lambda f:f.__setitem__(root+"src/main/java/demo/Hidden.java",b"package demo; class Hidden {}"),expected="Unaccounted source archive file")
        negative("class-literal-changed",jm=class_replace(b"Autoport fixture",b"Different phrase"),expected="Original class message differs")
        negative("class-guard-inverted",jm=class_replace(b"\xc7\x00\x04\xb1",b"\xc6\x00\x04\xb1"),expected="Unexpected executable JVM instruction")
        negative("class-verifier-frame",jm=lambda f:f.__setitem__("demo/Main.class",mutate_stackmap(f["demo/Main.class"])),expected="Unexpected verifier stack map")
        negative("class-extra",jm=lambda f:f.__setitem__("demo/Hidden.class",f["demo/Main.class"]),expected="Unaccounted file in original certified code-only JAR")
        negative("manifest-agent",jm=lambda f:f.__setitem__("META-INF/MANIFEST.MF",b"Manifest-Version: 1.0\nPremain-Class: demo.Main\n\n"),expected="Extra original JAR manifest behavior")
        negative("source-wrong-digest",args={"sd":"0"*128},expected="Independently trusted source ZIP SHA-512")
        negative("source-wrong-repository",args={"source_url":"https://github.com/example/unrelated"},expected="Exported source ref URL differs")
        negative("original-wrong-digest",args={"jd":"0"*128})
        negative("wrong-target-analysis",args={},emut=lambda f: f.__setitem__("index.json",rewrite_json({**json.loads(f["index.json"]), "target":"sunrise"})))
        for target,game,suffix in [("horizon","26.4.1",".hmod"),("sunrise","26.3",".smod")]:
            kc=a.qa/"fixtures-final"/"key"; base=d/f"key-{target}"
            p=run(target,em/f"key-{game}.zip",kc/"original.jar",kc/"source.zip",base,source_url=repo+"-key",murl="https://modrinth.com/mod/autoport-key")
            assert p.returncode!=0 and not base.with_suffix(suffix).exists()
            result["negative"].append({"name":"unsupported-key-"+target,"returncode":p.returncode,"diagnostic":p.stderr.strip(),"no_output":True})
        # Actual authentic exporter object ref also works for the existing incomplete starter.
        base=d/"authentic-source-starter"
        p=run("horizon",analysis,jar,source,base,command="export-port-source")
        assert p.returncode==0, p.stderr
        starter=read_zip(d/"authentic-source-starter.starter.zip")
        assert all(not x.endswith((".hmod",".smod")) for x in starter)
        assert any(x.endswith("/CONVERSION-REPORT.json") for x in starter)
        assert any(b"Exported source ref (reported, not independently resolved): v1.0.0" in b for k,b in starter.items() if k.endswith("/NOTICE-Source-Provenance.txt"))
        result["starter"].append({"real_exporter_ref_object":True,"still_incomplete":True})
    result["summary"]={"positive":len(result["positive"]),"negative":len(result["negative"]),"starter":len(result["starter"])}
    a.results.parent.mkdir(parents=True,exist_ok=True)
    a.results.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result["summary"]))

if __name__=="__main__": main()
