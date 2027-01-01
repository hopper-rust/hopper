#!/usr/bin/env python3
"""Actual typed static i32 state source -> original class -> typed Blood graph proof.
The real JDK25 fixtures use official pinned API binaries and separate recording
doubles; any overflow or boundary injection is test-only instrumentation.
"""
import argparse, hashlib, io, json, pathlib, subprocess, tempfile
from autoport_certified import read_zip, write_zip, sha, rewrite_json, replace_once

PATH="src/main/java/demo/Main.java"
CLASS="demo/Main.class"

def layout(data):
    s=io.BytesIO(data)
    def n(k):return int.from_bytes(s.read(k),"big")
    def skip(k):s.seek(k,1)
    assert n(4)==0xCAFEBABE
    skip(4);cp={}
    count=n(2)
    i=1
    while i<count:
        tag=n(1)
        if tag==1:cp[i]=s.read(n(2)).decode("utf-8")
        else:
            skip({3:4,4:4,5:8,6:8,7:2,8:2,9:4,10:4,11:4,12:4,15:3,16:2,17:4,18:4,19:2,20:2}[tag])
            if tag in (5,6):i+=1
        i+=1
    skip(6);skip(2*n(2));fields={}
    for _ in range(n(2)):
        at=s.tell();flags=n(2);name=cp[n(2)];desc=cp[n(2)];fields[name]=(at,flags,desc)
        for _ in range(n(2)):skip(2);skip(n(4))
    methods={}
    for _ in range(n(2)):
        flags=n(2);name=cp[n(2)];desc=cp[n(2)]
        for _ in range(n(2)):
            attr=cp[n(2)];length=n(4);end=s.tell()+length
            if attr=="Code":
                skip(4);cl=n(4);start=s.tell();skip(cl);skip(8*n(2));frames=None
                for _ in range(n(2)):
                    sub=cp[n(2)];sz=n(4);pos=s.tell()
                    if sub=="StackMapTable":frames=(pos,sz)
                    skip(sz)
                methods[name]=(start,cl,frames)
            s.seek(end)
    return fields,methods

def replace_method(data,method,old,new):
    _,methods=layout(data)
    start,size,_=methods[method]
    code=data[start:start+size]
    assert len(old)==len(new)
    return data[:start]+replace_once(code,old,new)+data[start+size:]

def corrupt_frame(data):
    _,methods=layout(data)
    pos,size=methods["lambda$onInitializeClient$0"][2]
    assert data[pos:pos+3]==b"\x00\x02\x08"
    return data[:pos+2]+b"\x09"+data[pos+3:]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("generator",type=pathlib.Path)
    p.add_argument("qa",type=pathlib.Path)
    p.add_argument("rust_oracle",type=pathlib.Path)
    p.add_argument("output",type=pathlib.Path)
    p.add_argument("--boundaries",action="store_true")
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    results={"scope":"actual JDK25 official Minecraft and Fabric API compilation, original class/source and trusted-local metadata capture digests, separate JVM recording doubles, no in-game proof","positive":[],"negative":[]}
    names=["counter","counter-one","counter-multi"]
    if a.boundaries:names += ["counter-127","counter-128","counter-32768","counter-2147483647"]
    for target,game,ext in [("horizon","26.4.1",".hmod"),("sunrise","26.3",".smod")]:
        for name in names:
            boundary=name not in ("counter","counter-one","counter-multi")
            folder=a.qa/("fixtures-boundaries" if boundary else "fixtures")/name/game
            analysis_root=a.qa/("analyses-boundaries" if boundary else "analyses")
            analysis=analysis_root/f"{name}-{game}.zip";capture=analysis_root/"captures"/f"{name}-{game}.json"
            jar=folder/"original.jar";src=folder/"source.zip";mf=json.loads((folder/"manifest.json").read_text())
            jf=read_zip(jar);sf=read_zip(src);af=read_zip(analysis)
            srcname=next(n for n in sf if n.endswith("/"+PATH));text=sf[srcname]
            assert mf["real_compile_classpath"] and mf["runtime_recording_doubles_only"] and mf["static_counter"]
            assert mf["jar_sha512"]==sha(jar) and mf["source_sha512"]==sha(src)
            assert hashlib.sha512(jf[CLASS]).hexdigest()==mf["classes"][CLASS]
            assert hashlib.sha512(text).hexdigest()==mf["sources"][PATH]
            assert int.from_bytes(jf[CLASS][6:8],"big")==69
            assert af["sources/"+PATH]==text
            index=json.loads(af["index.json"]);report=json.loads(af["report.json"])
            assert index["sha512"]==sha(jar) and index["source"]["source_url"].startswith(mf["source_url"]+"/tree/")
            assert sha(capture) in index["note"] and report["evidence"]["basis"]=="trusted_local_static_check"
            oracle=json.loads(subprocess.run([str(a.rust_oracle.resolve())],input=json.dumps([{"path":PATH,"text":text.decode()}]),capture_output=True,text=True,check=True).stdout)
            assert oracle["statements"]==oracle["converted"]==mf["sends_per_threshold"]+5 and oracle["kept"]==0
            assert len(oracle["variables"])==1
            symbol,declaration=oracle["variables"][0]
            assert symbol=="TICKS" and declaration=='/// `Main.ticks` in the original.\nstatic TICKS: AtomicI32 = AtomicI32::new(0);'
            def run(ex,j,s,base,jd=None,sd=None):
                return subprocess.run([str(a.generator.resolve()),"autoport-source",target,str(ex),str(j),jd or sha(j),"https://modrinth.com/mod/"+mf["modrinth_slug"],str(s),sd or sha(s),mf["source_url"],str(base)],capture_output=True,text=True,timeout=120)
            base=a.output/f"{name}-{target}";out=base.with_suffix(ext)
            r=run(analysis,jar,src,base)
            assert r.returncode==0,(target,name,r.stdout,r.stderr)
            archive=read_zip(out);code=archive["src/lib.rs"].decode()
            assert len(archive)==9 and "uses.json" not in archive
            assert declaration in code and "use std::sync::atomic::{AtomicI32, Ordering::Relaxed};" in code
            hook=code.split("ClientTickPostEvent) {\n",1)[1].rsplit("    }\n}",1)[0].splitlines()
            assert [ln[8:] for ln in hook]==oracle["hooks"]["client_tick_post"][0]["lines"]
            cert=json.loads(archive["NOTICE-AUTOPORT.json"])
            assert cert["certification"]=="strict_fabric_static_i32_counter_guarded_literal_chat_v1"
            assert cert["complete"] and cert["source_bytecode_verified"] and not cert["sdk_compilation_verified"] and not cert["converter_generic_complete"]
            assert cert["converter_converted"]==cert["converter_statements"]==oracle["statements"] and not cert["missing"]
            assert cert["source_files"]==[PATH] and cert["source_class"]=="demo.Main"
            assert cert["original_jar_sha512"]==sha(jar) and cert["source_archive_sha512"]==sha(src)
            assert archive["LICENSE"]==jf["LICENSE"] and archive["NOTICE-Source-MIT.txt"]==sf[srcname.split("/")[0]+"/LICENSE"]
            assert f"Reported capture SHA-512: {sha(capture)}." in archive["NOTICE-Port.txt"].decode()
            assert "No live remote registry/repository lookup" in archive["NOTICE-Port.txt"].decode()
            results["positive"].append({"target":target,"fixture":name,"threshold":mf["threshold"],"message_count":mf["sends_per_threshold"],"class_major":69,"boundary_instrumentation":bool(boundary),"original_jar_sha512":sha(jar),"source_sha512":sha(src),"capture_sha512":sha(capture),"archive":out.name,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"original_rust_hook_and_declaration_exact":True,"original_mit_notices_exact":True,"local_provenance_exact":True})
            if name!="counter":continue
            with tempfile.TemporaryDirectory(prefix="counter-cert-neg-") as tmp:
                d=pathlib.Path(tmp)
                def negative(test,jmut=None,smut=None,emut=None,expected=None):
                    j=jar;s=src;ex=analysis
                    jfiles=dict(jf);sfiles=dict(sf);efiles=dict(af)
                    if jmut:
                        jmut(jfiles);j=d/(test+".jar");write_zip(j,jfiles)
                        idx=json.loads(efiles["index.json"]);idx["sha512"]=sha(j);efiles["index.json"]=rewrite_json(idx)
                    if smut:
                        smut(sfiles);s=d/(test+"-source.zip");write_zip(s,sfiles)
                        efiles["sources/"+PATH]=sfiles[srcname]
                        idx=json.loads(efiles["index.json"]);idx["note"]=idx["note"].replace(sha(src),sha(s));efiles["index.json"]=rewrite_json(idx)
                    if emut:emut(efiles)
                    if jmut or smut or emut:
                        ex=d/(test+"-analysis.zip");write_zip(ex,efiles)
                    q=run(ex,j,s,d/test)
                    assert q.returncode!=0 and not any((d/(test+x)).exists() for x in (".hmod",".smod",".starter.zip")),(test,q.stdout,q.stderr)
                    if expected:assert expected in q.stderr,(test,expected,q.stderr)
                    results["negative"].append({"target":target,"name":test,"diagnostic":q.stderr.strip(),"no_output":True})
                def sr(old,new):return lambda f:f.__setitem__(srcname,replace_once(f[srcname],old,new))
                def jr(old,new):return lambda f:f.__setitem__(CLASS,replace_once(f[CLASS],old,new))
                L="lambda$onInitializeClient$0"
                def jm(method,old,new):return lambda f:f.__setitem__(CLASS,replace_method(f[CLASS],method,old,new))
                negative("source-field-initial",smut=sr(b"private static int ticks = 0;",b"private static int ticks = 1;"),expected="typed static counter profile refused")
                negative("source-instance-field",smut=sr(b"private static int ticks",b"private int ticks"),expected="typed static counter profile refused")
                negative("source-decrement",smut=sr(b"ticks++;",b"ticks--;"),expected="typed static counter profile refused")
                negative("source-comparison",smut=sr(b"ticks == 3",b"ticks >= 3"),expected="Unexpected executable JVM instruction")
                negative("source-threshold-changed",smut=sr(b"ticks == 3",b"ticks == 4"),expected="Original JVM counter integer differs")
                negative("source-reset-changed",smut=sr(b"                ticks = 0;",b"                ticks = 1;"),expected="typed static counter profile refused")
                negative("source-guard-inverted",smut=sr(b"client.player == null",b"client.player != null"),expected="typed static counter profile refused")
                negative("source-extra-field",smut=sr(b"    @Override",b"    private static int ignored = 0;\n    @Override"),expected="typed static counter profile refused")
                negative("source-literal-changed",smut=sr(b"Autoport counter",b"Another counter"),expected="Original class message differs")
                negative("source-extra-file",smut=lambda f:f.__setitem__(srcname.split("/")[0]+"/src/main/java/demo/Hidden.java",b"package demo; class Hidden {}"),expected="Unaccounted source archive file")
                negative("jvm-field-renamed",jmut=jr(b"\x00\x05ticks",b"\x00\x05tacks"),expected="Unexpected counter field")
                def field_flags(f):
                    data=f[CLASS];pos,flags,_=layout(data)[0]["ticks"];assert flags==0x000a
                    f[CLASS]=data[:pos]+b"\x00\x02"+data[pos+2:]
                negative("jvm-field-instance",jmut=field_flags,expected="Unexpected counter field")
                negative("jvm-static-initializer",jmut=jm("<clinit>",b"\x03",b"\x04"),expected="Original JVM counter integer differs")
                negative("jvm-increment-subtract",jmut=jm(L,b"\x60",b"\x64"),expected="Unexpected executable JVM instruction")
                negative("jvm-threshold",jmut=jm(L,b"\x06\xa0",b"\x07\xa0"),expected="Original JVM counter integer differs")
                negative("jvm-condition",jmut=jm(L,b"\xa0\x00\x13",b"\x9f\x00\x13"),expected="Unexpected executable JVM instruction")
                negative("jvm-zero-reset",jmut=jm(L,b"\x03\xb3",b"\x04\xb3"),expected="Original JVM counter integer differs")
                negative("jvm-guard-inverted",jmut=jm(L,b"\xc7\x00\x04\xb1",b"\xc6\x00\x04\xb1"),expected="Unexpected executable JVM instruction")
                negative("jvm-message",jmut=jr(b"Autoport counter",b"Modified counter"),expected="Original class message differs")
                negative("jvm-verifier-frame",jmut=lambda f:f.__setitem__(CLASS,corrupt_frame(f[CLASS])),expected="Unexpected verifier stack map")
                negative("jvm-extra-class",jmut=lambda f:f.__setitem__("demo/Hidden.class",jf[CLASS]),expected="Unaccounted file")
                before=out.read_bytes();q=run(analysis,jar,src,base)
                assert q.returncode!=0 and out.read_bytes()==before
                results["negative"].append({"target":target,"name":"existing-output","untouched":True,"returncode":q.returncode})
    results["summary"]={"positive":len(results["positive"]),"negative":len(results["negative"])}
    (a.output/"autoport-counter-results.json").write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results["summary"]))

if __name__=="__main__":main()
