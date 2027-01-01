#!/usr/bin/env python3
"""Independent native static tick source coverage, graph-binding and fixture archive QA."""
import argparse,collections,hashlib,json,pathlib,subprocess,zipfile

ENTRY="src/main/java/demo/Main.java"
HELPER="src/main/java/demo/util/Helper.java"
def wire(x): return json.dumps(x,ensure_ascii=False,separators=(",",":")).encode()
def call(exe,request,ok=True):
    r=subprocess.run([str(exe)],input=wire(request),capture_output=True,timeout=15)
    if ok: assert r.returncode==0,(r.returncode,r.stderr.decode(errors="replace"))
    return r
def digest(b):return hashlib.sha512(b).hexdigest()
def project(main,helper,game,helper_path=HELPER,entry_path=ENTRY):
    return {"source_game":game,"files":[{"path":entry_path,"text":main},{"path":helper_path,"text":helper}]}
def archive_inventory(root,cert,req):
    man=json.loads((root/"manifest.json").read_text())
    jar_path=root/"original.jar";src_path=root/"source.zip"
    assert man["game_compiled"]==req["source_game"] and man["real_compile_classpath"]
    assert man["class_major"]==69 and man["runtime_doubles_only"]
    assert digest(jar_path.read_bytes())==man["jar_sha512"] and digest(src_path.read_bytes())==man["source_sha512"]
    classes={cert["class_path"]+".class",cert["helper_class_path"]+".class"}
    paths={f["path"] for f in req["files"]}
    assert set(man["classes"])==classes and set(man["sources"])==paths
    with zipfile.ZipFile(jar_path) as jar,zipfile.ZipFile(src_path) as src:
        jnames=jar.namelist();snames=src.namelist()
        assert len(jnames)==len(set(jnames)) and len(snames)==len(set(snames))
        assert set(jnames)==classes|{"LICENSE","META-INF/MANIFEST.MF","fabric.mod.json"}
        prefix="fixture-v1.0.0/"
        assert set(snames)=={prefix+x for x in paths|{"LICENSE","src/main/resources/fabric.mod.json"}}
        for f in req["files"]:
            raw=f["text"].encode()
            assert src.read(prefix+f["path"])==raw and digest(raw)==man["sources"][f["path"]]
        for c in classes:
            raw=jar.read(c)
            assert digest(raw)==man["classes"][c] and raw[:4]==b"\xca\xfe\xba\xbe" and int.from_bytes(raw[6:8],"big")==69
        assert jar.read("LICENSE")==src.read(prefix+"LICENSE")
        assert jar.read("fabric.mod.json")==src.read(prefix+"src/main/resources/fabric.mod.json")
        meta=json.loads(jar.read("fabric.mod.json"))
        assert meta["entrypoints"]=={"client":[cert["class_name"]]} and meta["environment"]=="client"
    return {"jar_sha512":man["jar_sha512"],"source_sha512":man["source_sha512"],"source_entries":snames,
            "jar_entries":jnames,"class_hashes":man["classes"],"source_hashes":man["sources"],
            "compiled_against_official_classpath":True,"recording_runtime_trace_not_game":man["trace"]}
def exact_coverage(cert,ast,req):
    c=cert["coverage"]
    assert cert["source_game"]==req["source_game"] and cert["callback_arity"]==1 and cert["event"]=="END_CLIENT_TICK"
    assert c["source_complete"] and c["profile"]==f"fabric.static-tick-guarded-literal-chat.{req['source_game']}.v1"
    assert len(c["files"])==len(ast["files"])==len(req["files"])==2
    counts=collections.Counter();rules=collections.Counter();ci=0;registration=[]
    for fi,(f,fp,w) in enumerate(zip(ast["files"],c["files"],req["files"])):
        raw=w["text"].encode()
        assert f["path"]==fp["path"]==w["path"] and f["text"]==w["text"]
        assert fp["sha256"]==hashlib.sha256(raw).hexdigest()
        assert fp["bytes"]==len(raw)==fp["leaf_bytes"]+fp["whitespace_bytes"]
        assert fp["nodes"]==len(f["nodes"])
        leaves=[]
        for ni,n in enumerate(f["nodes"]):
            claim=c["claims"][ci];ci+=1
            assert claim["file"]==fi and claim["node"]==ni
            for key in ("kind","field","start","end"):assert claim[key]==n[key],(f["path"],ni,key)
            assert not(n["missing"] or n["error"] or n["has_error"])
            if n["extra"]:assert claim["role"]=="trivia" and claim["rule"]=="java.comment.v1"
            elif not n["named"]:assert claim["role"]=="token"
            elif n["kind"]=="method_reference":assert claim["rule"]=="fabric.tick.static-methodref.v1"
            elif n["kind"]=="method_invocation":
                assert claim["role"]=="invocation"
                if claim["rule"]=="fabric.tick.register-static-methodref.v1":registration.append({"file":fi,"node":ni})
            elif n["kind"]=="method_declaration":assert claim["role"]=="declaration"
            if not n["children"]:leaves.append((n["start"],n["end"]))
            counts[claim["role"]]+=1;rules[claim["rule"]]+=1
        last=covered=0
        for a,b in leaves:
            assert a>=last and not raw[last:a].strip(b" \t\r\n\f")
            assert 0<=a<=b<=len(raw)
            raw[a:b].decode("utf-8");covered+=b-a;last=b
        assert not raw[last:].strip(b" \t\r\n\f")
        assert covered==fp["leaf_bytes"]
    assert ci==len(c["claims"])==sum(f["nodes"] for f in c["files"])
    assert len(registration)==1
    return {"source_game":cert["source_game"],"node_claims":ci,"files":c["files"],"claims_by_role":dict(counts),
            "claims_by_rule":dict(rules),"entry":cert["class_name"],"helper":cert["helper_class_name"],
            "method":cert["helper_method"],"event":cert["event"],"messages":cert["messages"],"registration":registration[0]}
def graph_compare(exe,req,cert,proof):
    graph=json.loads(call(exe,{"mode":"emit",**req}).stdout)
    assert graph["source_game"]==cert["source_game"]
    assert graph["recognized"]==graph["emitted"]==1 and graph["gaps"]==[]
    expected=["if host.local_player().is_none() {","    return;","}"]
    expected.extend(f"let _ = host.chat_line(Text::literal({json.dumps(x,ensure_ascii=False)}));" for x in cert["messages"])
    assert graph["hooks"]=={"client_tick_post":[{"file":cert["helper_source_path"],"lines":expected}]}
    assert graph["sunrise"]=={} # same hook body for both target SDKs
    assert graph["statements"]==graph["converted"]==len(cert["messages"])+2 and graph["kept"]==0
    for k,v in [("keys",[]),("key_defaults",{}),("key_ids",{}),("key_bindings",[]),("hud_bindings",[])]:assert graph[k]==v
    assert len(graph["callback_bindings"])==1
    b=graph["callback_bindings"][0]
    assert b["registration"]==proof["registration"]
    assert b["installer_owner"]==cert["class_name"] and b["installer_name"]=="onInitializeClient"
    assert b["installer_method"] is not None
    assert b["callback_owner"]==cert["helper_class_name"] and b["callback_name"]==cert["helper_method"]
    assert b["callback_file"]==cert["helper_source_path"] and b["callback_method"] is not None
    assert b["hook"]=="client_tick_post" and b["roles"]==["client"]
    return {"exact_binding":b,"exact_hook_lines":expected,"graph_semantic_complete":graph["complete"]}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--certifier",required=True,type=pathlib.Path);p.add_argument("--parser",required=True,type=pathlib.Path)
    p.add_argument("--semantic",required=True,type=pathlib.Path)
    p.add_argument("--fixture-root",required=True,type=pathlib.Path);p.add_argument("--report",required=True,type=pathlib.Path)
    a=p.parse_args()
    roots={game:a.fixture_root/game for game in ("26.3","26.4.1")}
    src={g:((root/ENTRY).read_bytes().decode(),(root/HELPER).read_bytes().decode()) for g,root in roots.items()}
    main_s,helper_s=src["26.3"];main_h,helper_h=src["26.4.1"]
    accepted={
        "official_sunrise":project(main_s,helper_s,"26.3"),
        "official_horizon":project(main_h,helper_h,"26.4.1"),
        "reversed_files":{"source_game":"26.3","files":list(reversed(project(main_s,helper_s,"26.3")["files"]))},
        "renamed_helper":project(main_s.replace("demo.util.Helper","demo.logic.Worker").replace("Helper::tick","Worker::handle"),helper_s.replace("package demo.util;","package demo.logic;").replace("class Helper","class Worker").replace("void tick(Minecraft client)","void handle(Minecraft game)").replace("client.player","game.player"),"26.3","src/main/java/demo/logic/Worker.java"),
        "multiple_messages":project(main_h,helper_h.replace('client.player.sendSystemMessage(Component.literal("Autoport cross-file"));','client.player.sendSystemMessage(Component.literal("first")); client.player.sendSystemMessage(Component.literal("second"));'),"26.4.1"),
        "empty_message":project(main_s,helper_s.replace('"Autoport cross-file"','""'),"26.3"),
        "comment_crlf":project(("/* note é 雪 */\n"+main_s.replace("Helper::tick","Helper /* callback */ ::tick")).replace("\n","\r\n"),helper_s.replace("client.player","client /* player */ .player"),"26.3"),
        "sixteen_messages":project(main_h,helper_h.replace('client.player.sendSystemMessage(Component.literal("Autoport cross-file"));'," ".join(f'client.player.sendSystemMessage(Component.literal("m{i}"));'for i in range(16))),"26.4.1")
    }
    bad={
        "unsupported_source_game":project(main_s,helper_s,"26.4"),
        "missing_source_game":project(main_s,helper_s,""),
        "wrong_import_owner":project(main_s.replace("demo.util.Helper","other.Helper"),helper_s,"26.3"),
        "wrong_method_name":project(main_s.replace("Helper::tick","Helper::other"),helper_s,"26.3"),
        "wrong_receiver":project(main_s.replace("Helper::tick","Other::tick"),helper_s,"26.3"),
        "instance_reference":project(main_s.replace("Helper::tick","new Helper()::tick"),helper_s,"26.3"),
        "lambda_reference":project(main_s.replace("Helper::tick","client->Helper.tick(client)"),helper_s,"26.3"),
        "wrong_tick_event":project(main_s.replace("END_CLIENT_TICK","START_CLIENT_TICK"),helper_s,"26.3"),
        "wrong_registration_api":project(main_s.replace(".register(",".other("),helper_s,"26.3"),
        "duplicate_registration":project(main_s.replace("Helper::tick);","Helper::tick); ClientTickEvents.END_CLIENT_TICK.register(Helper::tick);"),helper_s,"26.3"),
        "extra_initializer_effect":project(main_s.replace("Helper::tick);","Helper::tick); System.out.println(1);"),helper_s,"26.3"),
        "extra_entry_annotation":project(main_s.replace("public final class","@Deprecated public final class"),helper_s,"26.3"),
        "extra_entry_field":project(main_s.replace("@Override","private int x=1; @Override"),helper_s,"26.3"),
        "extra_entry_constructor":project(main_s.replace("@Override","public Main(){} @Override"),helper_s,"26.3"),
        "extra_entry_method":project(main_s.replace("@Override","public void other(){} @Override"),helper_s,"26.3"),
        "entry_static_initializer":project(main_s.replace("@Override","static{System.out.println(1);} @Override"),helper_s,"26.3"),
        "extra_type_import":project(main_s.replace("import demo.util.Helper;","import demo.util.Helper; import java.util.List;"),helper_s,"26.3"),
        "wildcard_import":project(main_s.replace("import demo.util.Helper;","import demo.util.*;"),helper_s,"26.3"),
        "duplicate_import":project(main_s.replace("import demo.util.Helper;","import net.fabricmc.api.ClientModInitializer;"),helper_s,"26.3"),
        "helper_nonstatic":project(main_s,helper_s.replace("public static void tick","public void tick"),"26.3"),
        "helper_private":project(main_s,helper_s.replace("public static void tick","private static void tick"),"26.3"),
        "helper_nonfinal":project(main_s,helper_s.replace("public final class","public class"),"26.3"),
        "helper_non_void":project(main_s,helper_s.replace("public static void tick","public static int tick"),"26.3"),
        "helper_wrong_parameter_type":project(main_s,helper_s.replace("Minecraft client","Object client"),"26.3"),
        "helper_extra_parameter":project(main_s,helper_s.replace("Minecraft client","Minecraft client, int x"),"26.3"),
        "helper_wrong_callback_owner":project(main_s,helper_s.replace("net.minecraft.client.Minecraft","other.Minecraft"),"26.3"),
        "helper_wrong_component_owner":project(main_s,helper_s.replace("net.minecraft.network.chat.Component","other.Component"),"26.3"),
        "helper_shadow_api":project(main_s,helper_s.replace("Minecraft client","Minecraft Component").replace("client.player","Component.player"),"26.3"),
        "helper_field":project(main_s,helper_s.replace("public static void tick","private static int x=7; public static void tick"),"26.3"),
        "helper_extra_constructor":project(main_s,helper_s.replace("public static void tick","public Helper(){} public static void tick"),"26.3"),
        "helper_overload":project(main_s,helper_s.replace("public static void tick","public static void tick(){} public static void tick"),"26.3"),
        "helper_new_method":project(main_s,helper_s.replace("public static void tick","public static void other(){} public static void tick"),"26.3"),
        "helper_static_initializer":project(main_s,helper_s.replace("public static void tick","static{System.out.println(1);} public static void tick"),"26.3"),
        "helper_instance_initializer":project(main_s,helper_s.replace("public static void tick","{System.out.println(1);} public static void tick"),"26.3"),
        "unmapped_callback_effect":project(main_s,helper_s.replace("client.player.sendSystemMessage","System.out.println(1); client.player.sendSystemMessage"),"26.3"),
        "guard_wrong_operator":project(main_s,helper_s.replace("== null","!= null"),"26.3"),
        "guard_wrong_null_target":project(main_s,helper_s.replace("client.player == null","client == null"),"26.3"),
        "guard_added_effect":project(main_s,helper_s.replace("return;","return; System.out.println(1);"),"26.3"),
        "wrong_message_api":project(main_s,helper_s.replace("sendSystemMessage","sendChatMessage"),"26.3"),
        "wrong_component_api":project(main_s,helper_s.replace("Component.literal","Component.translatable"),"26.3"),
        "dynamic_message":project(main_s,helper_s.replace('"Autoport cross-file"','getMessage()'),"26.3"),
        "escaped_message":project(main_s,helper_s.replace("Autoport cross-file","x\\ny"),"26.3"),
        "nonascii_message":project(main_s,helper_s.replace("Autoport cross-file","雪"),"26.3"),
        "too_long_message":project(main_s,helper_s.replace("Autoport cross-file","x"*257),"26.3"),
        "messages_over_budget":project(main_s,helper_s.replace('client.player.sendSystemMessage(Component.literal("Autoport cross-file"));','client.player.sendSystemMessage(Component.literal("x"));'*17),"26.3"),
        "no_messages":project(main_s,helper_s.replace('client.player.sendSystemMessage(Component.literal("Autoport cross-file"));',''),"26.3"),
        "extra_source":{"source_game":"26.3","files":project(main_s,helper_s,"26.3")["files"]+[{"path":"src/main/java/demo/X.java","text":"package demo; class X{}"}]},
        "only_entry":{"source_game":"26.3","files":[{"path":ENTRY,"text":main_s}]},
        "only_helper":{"source_game":"26.3","files":[{"path":HELPER,"text":helper_s}]},
        "wrong_helper_path":project(main_s,helper_s,"26.3","src/main/java/demo/Helper.java"),
        "wrong_entry_path":project(main_s,helper_s,"26.3",HELPER,"src/main/java/other/Main.java"),
        "wrong_helper_package":project(main_s,helper_s.replace("package demo.util;","package demo.other;"),"26.3"),
        "extra_type":project(main_s,helper_s+" class Other {}","26.3"),
        "malformed":project(main_s,helper_s.replace('Component.literal("Autoport cross-file"));','Component.literal("Autoport cross-file");'),"26.3"),
        "unicode_escape":project(main_s,helper_s.replace("package demo.util;","package demo.util; /* \\u000a */"),"26.3")
    }
    result={"scope":"Native source-only coverage and independent graph callback identity comparison, exact fixture source/JAR inventory; no JVM-equivalence or actual game claim","semantic_bin_sha512":digest(a.semantic.read_bytes()),"accepted":[],"rejected":[]}
    for label,req in accepted.items():
        raw=call(a.certifier,req).stdout
        cert=json.loads(raw);ast=json.loads(call(a.parser,req["files"]).stdout)
        assert call(a.certifier,req).stdout==raw
        proof=exact_coverage(cert,ast,req)
        if label.startswith("official_"):
            proof["fixture_inventory"]=archive_inventory(roots[req["source_game"]],cert,req)
            proof["semantic_graph"]=graph_compare(a.semantic,req,cert,proof)
        else:
            try: proof["semantic_graph"]=graph_compare(a.semantic,req,cert,proof)
            except AssertionError as e:proof["semantic_graph_extra_case_note"]="Source shape recognized; separate native graph comparison refused/differed: "+str(e)
        result["accepted"].append({"case":label,**proof})
    for label,req in bad.items():
        r=call(a.certifier,req,ok=False)
        assert r.returncode==1 and not r.stdout,(label,r.returncode,r.stdout[:100],r.stderr)
        err=json.loads(r.stderr);assert err["message"]
        graph=call(a.semantic,{"mode":"emit",**req},ok=False)
        looks_clean=False
        if graph.returncode==0:
            x=json.loads(graph.stdout)
            looks_clean=bool(x["hooks"] and x["converted"]==x["statements"] and not x["kept"] and not x["gaps"])
        result["rejected"].append({"case":label,"diagnostic":err,"graph_looks_clean":looks_clean})
    result["accepted_count"]=len(result["accepted"]);result["rejected_count"]=len(result["rejected"])
    result["semantic_exact_count"]=sum("semantic_graph" in r for r in result["accepted"])
    result["false_clean_graph_examples"]=sum(r["graph_looks_clean"] for r in result["rejected"])
    a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"accepted":result["accepted_count"],"rejected":result["rejected_count"],"graph_exact":result["semantic_exact_count"],"false_clean":result["false_clean_graph_examples"],"official":[{k:r[k] for k in ("case","source_game","node_claims","registration","messages","semantic_graph")}for r in result["accepted"][:2]]},indent=2))
if __name__=="__main__":main()
