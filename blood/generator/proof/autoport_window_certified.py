#!/usr/bin/env python3
"""Official JDK25 typed locals/boolean window source/bytecode/graph proof.

The new native typed graph is authoritative; the previous generic Blood
converter left TODOs and the old Rust converter used non-explicit wrapping
addition. Report that difference rather than pretending old text is exact.
"""
import argparse, hashlib, json, pathlib, subprocess, tempfile
from autoport_certified import read_zip, write_zip, sha, rewrite_json, replace_once
from autoport_counter_certified import layout, replace_method

PATH="src/main/java/demo/Main.java"
CLASS="demo/Main.class"

def frame_mutation(data,which):
    _,methods=layout(data)
    pos,size=methods["lambda$onInitializeClient$0"][2]
    assert data[pos:pos+7]==b"\x00\x05\x08\xfc\x00\x13\x01"
    if which=="local-type":return data[:pos+6]+b"\x02"+data[pos+7:]
    if which=="append-offset":return data[:pos+5]+b"\x14"+data[pos+6:]
    if which=="count":return data[:pos+1]+b"\x04"+data[pos+2:]
    raise AssertionError(which)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("generator",type=pathlib.Path)
    ap.add_argument("qa",type=pathlib.Path)
    ap.add_argument("semantic",type=pathlib.Path)
    ap.add_argument("rust_oracle",type=pathlib.Path)
    ap.add_argument("legacy_blood",type=pathlib.Path)
    ap.add_argument("output",type=pathlib.Path)
    a=ap.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    results={"scope":"actual JDK25 official API compilation and independently verified local captures; new typed graph preserves Java wrapping; no gameplay","positive":[],"negative":[]}
    for target,game,ext in [("horizon","26.4.1",".hmod"),("sunrise","26.3",".smod")]:
        for fixture in ("typed","typed-multi"):
            folder=a.qa/"fixtures"/fixture/game;analysis=a.qa/"analyses"/f"{fixture}-{game}.zip";capture=a.qa/"analyses"/"captures"/f"{fixture}-{game}.json"
            jar=folder/"original.jar";src=folder/"source.zip";mf=json.loads((folder/"manifest.json").read_text())
            jf=read_zip(jar);sf=read_zip(src);af=read_zip(analysis)
            srcname=next(n for n in sf if n.endswith("/"+PATH));text=sf[srcname]
            assert mf["real_compile_classpath"] and mf["runtime_recording_doubles_only"]
            assert mf["jar_sha512"]==sha(jar) and mf["source_sha512"]==sha(src)
            assert hashlib.sha512(jf[CLASS]).hexdigest()==mf["classes"][CLASS] and hashlib.sha512(text).hexdigest()==mf["sources"][PATH]
            assert int.from_bytes(jf[CLASS][6:8],"big")==69 and af["sources/"+PATH]==text
            idx=json.loads(af["index.json"]);assert idx["sha512"]==sha(jar) and sha(capture) in idx["note"]
            req=[{"path":PATH,"text":text.decode()}]
            graph=json.loads(subprocess.run([str(a.semantic.resolve())],input=json.dumps({"mode":"emit","source_game":game,"files":req}),capture_output=True,text=True,check=True).stdout)
            oracle=json.loads(subprocess.run([str(a.rust_oracle.resolve())],input=json.dumps(req),capture_output=True,text=True,check=True).stdout)
            legacy=json.loads(subprocess.run([str(a.legacy_blood.resolve())],input=json.dumps(req),capture_output=True,text=True,check=True).stdout)
            assert graph["converted"]==graph["statements"]==mf["sends_per_threshold"]+7 and graph["kept"]==0
            assert oracle["converted"]==oracle["statements"]==graph["statements"]
            assert oracle["variables"]==graph["variables"]
            assert "TICKS.load(Relaxed) + 1" in "\n".join(oracle["hooks"]["client_tick_post"][0]["lines"])
            assert legacy["converted"]<legacy["statements"] and "TODO" in "\n".join(legacy["hooks"]["client_tick_post"][0]["lines"])
            assert ".wrapping_add(1)" in "\n".join(graph["hooks"]["client_tick_post"][0]["lines"])
            def run(ex,j,s,base):
                return subprocess.run([str(a.generator.resolve()),"autoport-source",target,str(ex),str(j),sha(j),"https://modrinth.com/mod/"+mf["modrinth_slug"],str(s),sha(s),mf["source_url"],str(base)],capture_output=True,text=True,timeout=120)
            base=a.output/f"{fixture}-{target}";out=base.with_suffix(ext)
            p=run(analysis,jar,src,base)
            assert p.returncode==0,(target,fixture,p.stdout,p.stderr)
            archive=read_zip(out);rust=archive["src/lib.rs"].decode()
            hook=rust.split("ClientTickPostEvent) {\n",1)[1].rsplit("    }\n}",1)[0].splitlines()
            assert [x[8:] for x in hook]==graph["hooks"]["client_tick_post"][0]["lines"]
            assert graph["variables"][0][1] in rust and "use std::sync::atomic::{AtomicI32, Ordering::Relaxed};" in rust
            assert len(archive)==9 and "uses.json" not in archive
            cert=json.loads(archive["NOTICE-AUTOPORT.json"])
            assert cert["certification"]=="strict_fabric_static_i32_local_window_guarded_literal_chat_v1"
            assert cert["complete"] and cert["source_bytecode_verified"] and not cert["sdk_compilation_verified"] and not cert["converter_generic_complete"]
            assert cert["converter_converted"]==cert["converter_statements"]==graph["statements"] and not cert["missing"]
            assert cert["source_files"]==[PATH] and cert["source_class"]=="demo.Main"
            assert cert["original_jar_sha512"]==sha(jar) and cert["source_archive_sha512"]==sha(src)
            assert archive["LICENSE"]==jf["LICENSE"] and archive["NOTICE-Source-MIT.txt"]==sf[srcname.split("/")[0]+"/LICENSE"]
            assert f"Reported capture SHA-512: {sha(capture)}." in archive["NOTICE-Port.txt"].decode()
            results["positive"].append({"target":target,"fixture":fixture,"archive":out.name,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"jar_sha512":sha(jar),"source_sha512":sha(src),"capture_sha512":sha(capture),"statement_count":graph["statements"],"legacy_blood_converted":legacy["converted"],"legacy_blood_statements":legacy["statements"],"original_rust_statement_counts_equal":True,"original_state_declaration_equal":True,"intentional_wrapping_difference":True,"exact_graph_hook_and_decl":True,"original_license_exact":True})
            if fixture!="typed":continue
            with tempfile.TemporaryDirectory(prefix="typed-window-neg-") as tmp:
                d=pathlib.Path(tmp)
                def negative(test,jmut=None,smut=None,expected=None):
                    j=jar;s=src;ex=analysis
                    jfiles=dict(jf);sfiles=dict(sf);efiles=dict(af)
                    if jmut:
                        jmut(jfiles);j=d/(test+".jar");write_zip(j,jfiles)
                        index=json.loads(efiles["index.json"]);index["sha512"]=sha(j);efiles["index.json"]=rewrite_json(index)
                    if smut:
                        smut(sfiles);s=d/(test+"-source.zip");write_zip(s,sfiles)
                        efiles["sources/"+PATH]=sfiles[srcname]
                        index=json.loads(efiles["index.json"]);index["note"]=index["note"].replace(sha(src),sha(s));efiles["index.json"]=rewrite_json(index)
                    if jmut or smut:
                        ex=d/(test+"-analysis.zip");write_zip(ex,efiles)
                    q=run(ex,j,s,d/test)
                    assert q.returncode!=0 and not any((d/(test+x)).exists() for x in (".hmod",".smod",".starter.zip")),(test,q.stdout,q.stderr)
                    if expected:assert expected in q.stderr or "Invalid JVM Code layout" in q.stderr or "Unaccounted unreachable executable" in q.stderr,(test,expected,q.stderr)
                    results["negative"].append({"target":target,"name":test,"diagnostic":q.stderr.strip(),"no_output":True})
                def sr(old,new):return lambda f:f.__setitem__(srcname,replace_once(f[srcname],old,new))
                def jr(old,new):return lambda f:f.__setitem__(CLASS,replace_once(f[CLASS],old,new))
                L="lambda$onInitializeClient$0"
                def jm(old,new):return lambda f:f.__setitem__(CLASS,replace_method(f[CLASS],L,old,new))
                negative("source-increment-other",smut=sr(b"ticks + 1",b"ticks + 2"),expected="typed local/boolean profile refused")
                negative("source-low-changed",smut=sr(b"next >= 3",b"next >= 4"),expected="Original JVM counter integer differs")
                negative("source-high-changed",smut=sr(b"next <= 5",b"next <= 6"),expected="Original JVM counter integer differs")
                negative("source-short-circuit-operator",smut=sr(b"&&",b"||"),expected="typed local/boolean profile refused")
                negative("source-else-changed",smut=sr(b"ticks = next;",b"ticks = 0;"),expected="typed local/boolean profile refused")
                negative("source-local-type",smut=sr(b"int next =",b"long next ="),expected="typed local/boolean profile refused")
                negative("source-local-extra",smut=sr(b"boolean reached",b"int ignored = 0; boolean reached"),expected="typed local/boolean profile refused")
                negative("source-field-instance",smut=sr(b"private static int ticks",b"private int ticks"),expected="typed local/boolean profile refused")
                negative("source-guard",smut=sr(b"client.player == null",b"client.player != null"),expected="typed local/boolean profile refused")
                negative("source-literal-changed",smut=sr(b"Autoport typed",b"Another typed"),expected="Original class message differs")
                negative("source-extra-file",smut=lambda f:f.__setitem__(srcname.split("/")[0]+"/src/main/java/demo/Hidden.java",b"package demo; class Hidden {}"),expected="Unaccounted source archive file")
                negative("jvm-arithmetic",jmut=jm(b"\x60\x3c",b"\x64\x3c"),expected="Unexpected executable JVM instruction")
                negative("jvm-local-slot",jmut=jm(b"\x60\x3c",b"\x60\x3d"),expected="Unexpected executable JVM instruction")
                negative("jvm-low-threshold",jmut=jm(b"\x06\xa1",b"\x07\xa1"),expected="Original JVM counter integer differs")
                negative("jvm-high-threshold",jmut=jm(b"\x08\xa3",b"\x07\xa3"),expected="Original JVM counter integer differs")
                negative("jvm-short-circuit-low",jmut=jm(b"\xa1\x00\x0c",b"\xa2\x00\x0c"),expected="Unexpected executable JVM instruction")
                negative("jvm-short-circuit-high",jmut=jm(b"\xa3\x00\x07",b"\xa4\x00\x07"),expected="Unexpected executable JVM instruction")
                negative("jvm-branch-target",jmut=jm(b"\xa1\x00\x0c",b"\xa1\x00\x0d"),expected="Unexpected certified typed local/boolean branch target")
                negative("jvm-boolean-constant",jmut=jm(b"\x03\x3d\x1c\x99",b"\x04\x3d\x1c\x99"),expected="Original JVM counter integer differs")
                negative("jvm-boolean-branch",jmut=jm(b"\x03\x3d\x1c\x99",b"\x03\x3d\x1c\x9a"),expected="Unexpected executable JVM instruction")
                negative("jvm-else-local",jmut=jm(b"\x1b\xb3",b"\x1c\xb3"),expected="Unexpected executable JVM instruction")
                negative("jvm-reset",jmut=jm(b"\x03\xb3",b"\x04\xb3"),expected="Original JVM counter integer differs")
                negative("jvm-guard",jmut=jm(b"\xc7\x00\x04\xb1",b"\xc6\x00\x04\xb1"),expected="Unexpected executable JVM instruction")
                negative("jvm-frame-local-type",jmut=lambda f:f.__setitem__(CLASS,frame_mutation(f[CLASS],"local-type")))
                negative("jvm-frame-offset",jmut=lambda f:f.__setitem__(CLASS,frame_mutation(f[CLASS],"append-offset")),expected="Unexpected int local verifier frame offset")
                negative("jvm-frame-count",jmut=lambda f:f.__setitem__(CLASS,frame_mutation(f[CLASS],"count")),expected="Unexpected local/boolean verifier frame count")
                negative("jvm-message",jmut=jr(b"Autoport typed",b"Modified typed"),expected="Original class message differs")
                before=out.read_bytes();again=run(analysis,jar,src,base);assert again.returncode!=0 and out.read_bytes()==before
                results["negative"].append({"target":target,"name":"existing-output","untouched":True,"returncode":again.returncode})
    results["summary"]={"positive":len(results["positive"]),"negative":len(results["negative"])}
    (a.output/"autoport-window-results.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results["summary"]))

if __name__=="__main__": main()
