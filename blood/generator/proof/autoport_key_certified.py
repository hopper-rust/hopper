#!/usr/bin/env python3
"""Verify actual modern Fabric key source→original JVM→Blood→Rust source candidates.

All altered JARs/source archives below are synthetic adversarial test inputs.
Mutations recompute trusted SHA-512 and consistent analysis members as relevant,
so they exercise the independent whole-source/AST/executable certificates.
"""
import argparse, hashlib, io, json, pathlib, subprocess, tempfile, zipfile
from autoport_certified import read_zip, write_zip, sha, rewrite_json, replace_once

def stackmap_mutated(data):
    stream=io.BytesIO(data)
    def take(n): return int.from_bytes(stream.read(n),"big")
    def skip(n): stream.seek(n,1)
    assert take(4)==0xCAFEBABE
    skip(4)
    cp={}
    for i in range(1,take(2)):
        tag=take(1)
        if tag==1: cp[i]=stream.read(take(2)).decode("utf-8")
        else: skip({7:2,8:2,16:2,9:4,10:4,11:4,12:4,18:4,15:3}[tag])
    skip(6);skip(2*take(2))
    for _ in range(take(2)):
        skip(6)
        for _ in range(take(2)):skip(2);skip(take(4))
    for _ in range(take(2)):
        skip(6)
        for _ in range(take(2)):
            attr=take(2);length=take(4);end=stream.tell()+length
            if cp[attr]=="Code":
                skip(4);skip(take(4));skip(8*take(2))
                for _ in range(take(2)):
                    sub=take(2);size=take(4);pos=stream.tell()
                    if cp[sub]=="StackMapTable":
                        assert data[pos:pos+3]==b"\x00\x02\x08"
                        return data[:pos+2]+b"\x09"+data[pos+3:]
                    skip(size)
            stream.seek(end)
    raise AssertionError("expected actual key-loop verifier frames")

def original_rust_source(archive):
    source=archive["src/lib.rs"].decode()
    hook=source.split("ClientTickPostEvent) {\n",1)[1].rsplit("    }\n}",1)[0].splitlines()
    return source,[line[8:] for line in hook]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("generator",type=pathlib.Path)
    p.add_argument("rust_oracle",type=pathlib.Path)
    p.add_argument("output_dir",type=pathlib.Path)
    p.add_argument("--case",nargs=4,action="append",metavar=("TARGET","NAME","FIXTURE","ANALYSIS"),required=True)
    a=p.parse_args()
    a.output_dir.mkdir(parents=True,exist_ok=True)
    result={"scope":"publisher-verified JDK25 actual official Fabric/Minecraft API compilation; original source/JAR independently matched to fixture manifest; controlled native Blood exporter, not gameplay", "positive":[], "negative":[]}
    cases=[]
    for target,name,folder,analysis in a.case:
        folder=pathlib.Path(folder); analysis=pathlib.Path(analysis)
        jar=folder/"original.jar";src=folder/"source.zip"
        sf="src/main/java/demo/Main.java"
        af=read_zip(analysis); jf=read_zip(jar); sfmap=read_zip(src)
        srcname=next(k for k in sfmap if k.endswith("/"+sf))
        exporter_report=json.loads(af["report.json"])
        meta=json.loads(jf["fabric.mod.json"])
        fixture=json.loads((folder/"manifest.json").read_text())
        assert fixture["real_compile_classpath"] and fixture["runtime_doubles_only"]
        assert fixture["jar_sha512"]==sha(jar) and fixture["source_sha512"]==sha(src)
        assert fixture["classes"]["demo/Main.class"]==hashlib.sha512(jf["demo/Main.class"]).hexdigest()
        assert fixture["class_major"]==69
        assert fixture["sources"][sf]==hashlib.sha512(sfmap[srcname]).hexdigest()
        idx=json.loads(af["index.json"])
        repo=idx["source"]["source_url"].split("/tree/",1)[0]
        # The corpus represents test-only synthetic, independently known project metadata.
        assert repo.startswith("https://github.com/example/autoport-fixture-key")
        assert repo==fixture["source_url"]
        assert exporter_report["checked"]["slug"]==fixture["modrinth_slug"]
        murl="https://modrinth.com/mod/"+fixture["modrinth_slug"]
        assert idx["sha512"]==sha(jar)
        assert af["sources/"+sf]==sfmap[srcname]
        assert b"KeyMappingHelper.registerKeyMapping" in sfmap[srcname]
        assert b"InputConstants.Type.KEYBOARD" in sfmap[srcname]
        assert b"org.lwjgl.glfw" not in sfmap[srcname] and b"InputConstants.KEY_" in sfmap[srcname]
        expected=json.loads(subprocess.run([str(a.rust_oracle.resolve())],input=json.dumps([{"path":sf,"text":sfmap[srcname].decode()}]),capture_output=True,text=True,check=True).stdout)
        assert expected["converted"]==expected["statements"] and expected["kept"]==0
        assert len(expected["key_defaults"])==1
        lang,default=next(iter(expected["key_defaults"].items()))
        assert lang.startswith("key."+meta["id"]+".")
        action=lang.split(".")[-1]
        assert len(default)==len("key.keyboard.a") and default.startswith("key.keyboard.")
        suffix=".hmod" if target=="horizon" else ".smod"
        base=a.output_dir/f"{name}-{target}"
        out=base.with_suffix(suffix)
        def run(ex,j,s,output,jd=None,sd=None):
            return subprocess.run([str(a.generator.resolve()),"autoport-source",target,str(ex),str(j),jd or sha(j),murl,str(s),sd or sha(s),repo,str(output)],capture_output=True,text=True,timeout=120)
        proc=run(analysis,jar,src,base)
        assert proc.returncode==0, (target,name,proc.stderr,proc.stdout)
        archive=read_zip(out)
        rust,tick=original_rust_source(archive)
        lines=expected["hooks"]["client_tick_post"][0]["lines"]
        if target=="sunrise":
            original=f'host.consume_click(ID, "{action}")'
            replacement=f'host.mod_key_mapping(ID, "{action}").and_then(|k| k.consume_click(host)).unwrap_or(false)'
            assert sum(original in line for line in lines)==1
            lines=[line.replace(original,replacement) for line in lines]
        assert tick==lines, (target,name,tick,lines)
        assert f'pub const ID: &str = "{meta["id"]}";' in rust
        assert rust.count("r.register_key_mapping(")==1
        assert f'KeyRegistration::new("{action}", "{default}").label("{lang}").category("key.category.minecraft.misc")' in rust
        cert=json.loads(archive["NOTICE-AUTOPORT.json"])
        assert cert["certification"]=="strict_fabric_guarded_key_literal_chat_v1"
        assert cert["complete"] and cert["source_bytecode_verified"] and not cert["sdk_compilation_verified"] and not cert["converter_generic_complete"]
        assert cert["converter_converted"]==cert["converter_statements"]==expected["statements"]
        assert cert["converter_kept"]==0 and not cert["missing"]
        assert cert["original_jar_sha512"]==sha(jar) and cert["source_archive_sha512"]==sha(src)
        assert archive["LICENSE"]==jf["LICENSE"] and archive["NOTICE-Source-MIT.txt"]==sfmap[srcname.split("/")[0]+"/LICENSE"]
        assert len(archive)==9 and "uses.json" not in archive
        result["positive"].append({"target":target,"fixture":name,"archive":out.name,"source_sha512":sha(src),"jar_sha512":sha(jar),"class_major":int.from_bytes(jf["demo/Main.class"][6:8],"big"),"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"statements":cert["converter_statements"],"original_rust_hook_exact_with_target_adaptation":True,"registration_exact":True,"original_licenses_equal":True,"sdk_compilation_verified":False,"stdout":proc.stdout.strip()})
        # Test independently rehashed mutations on each single-message primary target.
        if name!="key": continue
        with tempfile.TemporaryDirectory(prefix="autoport-key-neg-") as tmp:
            d=pathlib.Path(tmp)
            def negative(test, *, jmut=None, smut=None, emut=None, expected_diag=None):
                j=jar;s=src;ex=analysis
                jfiles=dict(jf);sfiles=dict(sfmap);efiles=dict(af)
                if jmut:
                    jmut(jfiles);j=d/(test+".jar");write_zip(j,jfiles)
                    index=json.loads(efiles["index.json"]);index["sha512"]=sha(j);efiles["index.json"]=rewrite_json(index)
                if smut:
                    smut(sfiles);s=d/(test+"-source.zip");write_zip(s,sfiles)
                    efiles["sources/"+sf]=sfiles[srcname]
                if emut: emut(efiles)
                if jmut or smut or emut:
                    ex=d/(test+"-export.zip");write_zip(ex,efiles)
                output=d/test
                q=run(ex,j,s,output)
                assert q.returncode!=0 and not any((d/(test+ext)).exists() for ext in [".hmod",".smod",".starter.zip"]), (test,q.stdout,q.stderr)
                if expected_diag:
                    # The integrated independent class layout decoder rejects
                    # this exact intentionally interior branch even earlier.
                    earlier_layout = (test == "bytecode-loop-backedge-changed" and
                        "Original class layout rejected" in q.stderr and
                        "JVM branch targets interior of instruction" in q.stderr)
                    assert expected_diag in q.stderr or earlier_layout,(test,q.stderr,expected_diag)
                result["negative"].append({"target":target,"name":test,"returncode":q.returncode,"diagnostic":q.stderr.strip(),"no_output":True})
            def jreplace(old,new): return lambda f:f.__setitem__("demo/Main.class",replace_once(f["demo/Main.class"],old,new))
            def sreplace(old,new): return lambda f:f.__setitem__(srcname,replace_once(f[srcname],old,new))
            negative("source-default-changed",smut=sreplace(b"InputConstants.KEY_O",b"InputConstants.KEY_P"),expected_diag="Original JVM key default differs")
            negative("source-category-unverified",smut=sreplace(b"Category.MISC",b"Category.MOVEMENT"))
            negative("source-old-keyboard",smut=sreplace(b"Type.KEYBOARD",b"Type.KEYSYM"))
            negative("source-old-method",smut=sreplace(b"KeyMappingHelper.registerKeyMapping",b"KeyMappingHelper.registerKeyBinding"))
            negative("source-guard-omitted",smut=sreplace(b"if (client.player == null) return;",b""))
            negative("source-drain-if",smut=sreplace(b"while (OPEN.consumeClick())",b"if (OPEN.consumeClick())"))
            negative("source-duplicate-register",smut=sreplace(b"KeyMappingHelper.registerKeyMapping(OPEN);",b"KeyMappingHelper.registerKeyMapping(OPEN); KeyMappingHelper.registerKeyMapping(OPEN);"))
            negative("source-hidden-field",smut=sreplace(b"    @Override",b"    private static int ignored = 0;\n    @Override"))
            negative("bytecode-default-changed",jmut=jreplace(b"\x10\x12",b"\x10\x13"),expected_diag="Original JVM key default differs")
            negative("bytecode-label-changed",jmut=jreplace(lang.encode(),lang[:-4].encode()+b"shut"),expected_diag="Original class message differs")
            negative("bytecode-register-renamed",jmut=jreplace(b"registerKeyMapping",b"registerKeyMappinx"),expected_diag="Unexpected JVM member owner/name/descriptor")
            negative("bytecode-consume-renamed",jmut=jreplace(b"consumeClick",b"consumeClikx"),expected_diag="Unexpected JVM member owner/name/descriptor")
            negative("bytecode-keyboard-renamed",jmut=jreplace(b"KEYBOARD",b"KEYBOARX"),expected_diag="Unexpected JVM member owner/name/descriptor")
            negative("bytecode-category-renamed",jmut=jreplace(b"MISC",b"MOVE"),expected_diag="Unexpected JVM member owner/name/descriptor")
            negative("bytecode-loop-exit-flipped",jmut=jreplace(b"\x99\x00\x12",b"\x9a\x00\x12"),expected_diag="Unexpected executable JVM instruction")
            negative("bytecode-loop-backedge-changed",jmut=jreplace(b"\xa7\xff\xeb",b"\xa7\xff\xec"),expected_diag="Unexpected certified key-loop back edge")
            negative("bytecode-frame-changed",jmut=lambda f:f.__setitem__("demo/Main.class",stackmap_mutated(f["demo/Main.class"])),expected_diag="Unexpected verifier stack map")
            def remove_report_mapping(files):
                report=json.loads(files["report.json"])
                node=report["checked"]["report"]["scan" if target=="horizon" else "sunrise"]
                node["mapped"]=[m for m in node["mapped"] if m["entry"]!="keys/key-mapping-consume-click"]
                files["report.json"]=rewrite_json(report)
            negative("analysis-key-mapping-omitted",emut=remove_report_mapping,expected_diag="Static mapping list is not exactly")
            previous=out.read_bytes()
            q=run(analysis,jar,src,base)
            assert q.returncode!=0 and out.read_bytes()==previous
            result["negative"].append({"target":target,"name":"existing-output","returncode":q.returncode,"untouched":True})
    result["summary"]={"positive":len(result["positive"]),"negative":len(result["negative"])}
    (a.output_dir/"autoport-key-certified-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result["summary"]))

if __name__=="__main__":main()
