#!/usr/bin/env python3
"""Actual two-class Java static tick -> Blood semantic graph -> Rust SDK proof.

Re-hashed mutated archives are explicitly adversarial synthetic inputs. The
positive fixtures were compiled by actual JDK25 against pinned official
Minecraft and Fabric APIs; native analysis exports are authentic loopback
producer bytes. Candidate outputs are not stock-built packages.
"""
import argparse, hashlib, json, pathlib, subprocess, tempfile
from autoport_certified import read_zip, write_zip, sha, rewrite_json, replace_once, mutate_stackmap

ENTRY="src/main/java/demo/Main.java"
HELPER="src/main/java/demo/util/Helper.java"
ENTRY_CLASS="demo/Main.class"
HELPER_CLASS="demo/util/Helper.class"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("generator",type=pathlib.Path)
    ap.add_argument("qa",type=pathlib.Path)
    ap.add_argument("rust_oracle",type=pathlib.Path)
    ap.add_argument("output_dir",type=pathlib.Path)
    a=ap.parse_args()
    a.output_dir.mkdir(parents=True,exist_ok=True)
    result={"scope":"official JDK25 API-compiled synthetic MIT source/JAR; actual native Blood exporter and semantic graph; no Minecraft gameplay","positive":[],"negative":[],"hud_refused":[]}

    def run(target,ex,j,s,base,repo,murl,jd=None,sd=None):
        return subprocess.run([str(a.generator.resolve()),"autoport-source",target,str(ex),str(j),jd or sha(j),murl,str(s),sd or sha(s),repo,str(base)],capture_output=True,text=True,timeout=120)

    for target,game,ext in [("horizon","26.4.1",".hmod"),("sunrise","26.3",".smod")]:
        folder=a.qa/"fixtures-cross-tick"/"cross-tick"/game; analysis=a.qa/"analyses-cross"/f"cross-tick-{game}.zip"
        jar=folder/"original.jar";src=folder/"source.zip"
        fixture=json.loads((folder/"manifest.json").read_text())
        assert fixture["real_compile_classpath"] and fixture["runtime_doubles_only"]
        assert fixture["jar_sha512"]==sha(jar) and fixture["source_sha512"]==sha(src)
        repo=fixture["source_url"]; murl="https://modrinth.com/mod/"+fixture["modrinth_slug"]
        jf=read_zip(jar); sf=read_zip(src); af=read_zip(analysis)
        index=json.loads(af["index.json"]); report=json.loads(af["report.json"])["checked"]
        assert index["sha512"]==sha(jar) and index["source"]["source_url"].startswith(repo+"/tree/")
        assert report["slug"]==fixture["modrinth_slug"]
        srcnames={path:next(n for n in sf if n.endswith("/"+path)) for path in [ENTRY,HELPER]}
        for path,name in srcnames.items():
            assert hashlib.sha512(sf[name]).hexdigest()==fixture["sources"][path]
            assert af["sources/"+path]==sf[name]
        for path in [ENTRY_CLASS,HELPER_CLASS]:
            assert hashlib.sha512(jf[path]).hexdigest()==fixture["classes"][path]
            assert int.from_bytes(jf[path][6:8],"big")==69
        req=[{"path":path,"text":sf[srcnames[path]].decode()} for path in (ENTRY,HELPER)]
        oracle=json.loads(subprocess.run([str(a.rust_oracle.resolve())],input=json.dumps(req),capture_output=True,text=True,check=True).stdout)
        assert oracle["statements"]==oracle["converted"]==3 and oracle["kept"]==0
        assert oracle["hooks"]["client_tick_post"][0]["file"]==HELPER
        base=a.output_dir/f"cross-tick-{target}"; out=base.with_suffix(ext)
        p=run(target,analysis,jar,src,base,repo,murl)
        assert p.returncode==0,(target,p.stderr,p.stdout)
        archive=read_zip(out)
        code=archive["src/lib.rs"].decode()
        hook=code.split("ClientTickPostEvent) {\n",1)[1].rsplit("    }\n}",1)[0].splitlines()
        assert [line[8:] for line in hook]==oracle["hooks"]["client_tick_post"][0]["lines"]
        assert len(archive)==9 and "uses.json" not in archive
        cert=json.loads(archive["NOTICE-AUTOPORT.json"])
        assert cert["certification"]=="strict_fabric_static_methodref_guarded_literal_chat_v1"
        assert cert["source_files"]==[ENTRY,HELPER] and cert["source_class"]=="demo.Main"
        assert cert["complete"] and cert["source_bytecode_verified"] and not cert["sdk_compilation_verified"] and not cert["converter_generic_complete"]
        assert cert["converter_converted"]==cert["converter_statements"]==3 and cert["converter_kept"]==0 and not cert["missing"]
        assert cert["original_jar_sha512"]==sha(jar) and cert["source_archive_sha512"]==sha(src)
        assert archive["LICENSE"]==jf["LICENSE"] and archive["NOTICE-Source-MIT.txt"]==sf[srcnames[ENTRY].split("/")[0]+"/LICENSE"]
        result["positive"].append({"target":target,"archive":out.name,"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"class_major":69,"original_jar_sha512":sha(jar),"source_sha512":sha(src),"original_rust_converter_hook_equal":True,"semantic_graph_counts_equal":True,"original_mit_notices_equal":True,"source_files":cert["source_files"],"stdout":p.stdout.strip()})

        with tempfile.TemporaryDirectory(prefix="autoport-static-tick-neg-") as tmp:
            d=pathlib.Path(tmp)
            def negative(test,*,jmut=None,smut=None,emut=None,expected=None,override_jd=None,override_sd=None):
                j=jar;s=src;ex=analysis
                jfiles=dict(jf);sfiles=dict(sf);efiles=dict(af)
                if jmut:
                    jmut(jfiles);j=d/(test+".jar");write_zip(j,jfiles)
                    idx=json.loads(efiles["index.json"]);idx["sha512"]=sha(j);efiles["index.json"]=rewrite_json(idx)
                if smut:
                    smut(sfiles);s=d/(test+"-source.zip");write_zip(s,sfiles)
                    for path,name in srcnames.items():
                        if name in sfiles:efiles["sources/"+path]=sfiles[name]
                if emut:emut(efiles)
                if jmut or smut or emut:
                    ex=d/(test+"-analysis.zip");write_zip(ex,efiles)
                r=run(target,ex,j,s,d/test,repo,murl,override_jd,override_sd)
                assert r.returncode!=0 and not any((d/(test+x)).exists() for x in [".hmod",".smod",".starter.zip"]),(test,r.stdout,r.stderr)
                if expected:assert expected in r.stderr,(test,r.stderr,expected)
                result["negative"].append({"target":target,"name":test,"returncode":r.returncode,"diagnostic":r.stderr.strip(),"no_output":True})
            def jreplace(path,old,new):return lambda files:files.__setitem__(path,replace_once(files[path],old,new))
            def sreplace(path,old,new):return lambda files:files.__setitem__(srcnames[path],replace_once(files[srcnames[path]],old,new))
            negative("source-reference-wrong-method",smut=sreplace(ENTRY,b"Helper::tick",b"Helper::tock"),expected="Two-class complete profile")
            negative("source-hidden-helper-method",smut=sreplace(HELPER,b"    }\n}\n",b"    }\n    public static void ignored() {}\n}\n"),expected="Two-class complete profile")
            negative("source-helper-guard-inverted",smut=sreplace(HELPER,b"client.player == null",b"client.player != null"),expected="Two-class complete profile")
            negative("source-message-changed",smut=sreplace(HELPER,b"Autoport cross-file",b"Other cross-file"),expected="Original class message differs")
            def coherent_new_method(files):
                files[srcnames[ENTRY]]=replace_once(files[srcnames[ENTRY]],b"Helper::tick",b"Helper::tock")
                files[srcnames[HELPER]]=replace_once(files[srcnames[HELPER]],b"void tick(",b"void tock(")
            negative("source-both-methods-renamed",smut=coherent_new_method,expected="Unexpected JVM member")
            negative("source-extra-file",smut=lambda f:f.__setitem__(srcnames[HELPER].split("/")[0]+"/src/main/java/demo/Hidden.java",b"package demo; class Hidden {}"),expected="Unaccounted source archive file")
            negative("source-missing-helper",smut=lambda f:f.pop(srcnames[HELPER]))
            negative("entry-bootstrap-target-class",jmut=jreplace(ENTRY_CLASS,b"demo/util/Helper",b"demo/util/Hellxx"),expected="Unexpected JVM member")
            negative("entry-bootstrap-target-method",jmut=jreplace(ENTRY_CLASS,b"\x00\x04tick",b"\x00\x04tock"),expected="Unexpected JVM member")
            negative("entry-dynamic-sam",jmut=jreplace(ENTRY_CLASS,b"onEndTick",b"onEndTixk"),expected="Unexpected callback bootstrap invocation")
            negative("helper-literal-changed",jmut=jreplace(HELPER_CLASS,b"Autoport cross-file",b"Changed! cross-file"),expected="Original class message differs")
            negative("helper-branch-inverted",jmut=jreplace(HELPER_CLASS,b"\xc7\x00\x04\xb1",b"\xc6\x00\x04\xb1"),expected="Unexpected executable JVM instruction")
            negative("helper-verifier-frame",jmut=lambda f:f.__setitem__(HELPER_CLASS,mutate_stackmap(f[HELPER_CLASS])),expected="Unexpected verifier stack map")
            negative("helper-method-name",jmut=jreplace(HELPER_CLASS,b"\x00\x04tick",b"\x00\x04tock"),expected="Unaccounted executable static tick helper method")
            negative("third-class",jmut=lambda f:f.__setitem__("demo/Hidden.class",f[HELPER_CLASS]),expected="Unaccounted file")
            def missing_map(files):
                x=json.loads(files["report.json"])
                scan=x["checked"]["report"]["scan" if target=="horizon" else "sunrise"]
                scan["mapped"]=[m for m in scan["mapped"] if m["entry"]!="events/client-tick-end"]
                files["report.json"]=rewrite_json(x)
            negative("missing-required-mapping",emut=missing_map,expected="Static mapping list is not exactly")
            negative("wrong-source-sha",override_sd="0"*128,expected="Independently trusted source ZIP")
            negative("wrong-jar-sha",override_jd="0"*128,expected="Independently trusted original SHA")
            before=out.read_bytes()
            again=run(target,analysis,jar,src,base,repo,murl)
            assert again.returncode!=0 and out.read_bytes()==before
            result["negative"].append({"target":target,"name":"existing-output","returncode":again.returncode,"untouched":True})

        # Explicitly verify no false complete package for authentic original HUD
        # fixtures, including one-to-one geometric CROSSHAIR source; its full
        # render-phase equivalence has not been certified.
        for variant,fixture_root,analysis_root in [("hud-"+target,"fixtures-official","analyses-official"),("hud-crosshair-"+target,"fixtures-crosshair","analyses-cross")]:
            folder=a.qa/fixture_root/variant/game
            manifest=json.loads((folder/"manifest.json").read_text())
            ex=a.qa/analysis_root/f"{variant}-{game}.zip"
            with tempfile.TemporaryDirectory(prefix="autoport-refuse-hud-") as tmp:
                base=pathlib.Path(tmp)/"output"
                p=run(target,ex,folder/"original.jar",folder/"source.zip",base,manifest["source_url"],"https://modrinth.com/mod/"+manifest["modrinth_slug"])
                assert p.returncode!=0 and not base.with_suffix(ext).exists(),(variant,p.stdout,p.stderr)
                assert "HUD phase not certified" in p.stderr
                result["hud_refused"].append({"target":target,"fixture":variant,"returncode":p.returncode,"diagnostic":p.stderr.strip(),"no_complete_artifact":True})
    result["summary"]={"positive":len(result["positive"]),"negative":len(result["negative"]),"hud_refused":len(result["hud_refused"])}
    (a.output_dir/"autoport-static-tick-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result["summary"]))

if __name__=="__main__": main()
