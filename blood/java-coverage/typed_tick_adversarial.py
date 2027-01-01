#!/usr/bin/env python3
"""Independent native typed source arena, strict admission and semantic graph QA.

The two stages deliberately differ:
* reusable AST classifier recognizes bounded known typed operations and
  covers all source nodes, without admitting every such operation as a port;
* strict counter profile accepts only independently verified behavior.
"""
import argparse,collections,hashlib,json,pathlib,subprocess,zipfile
PATH="src/main/java/demo/Main.java"

def wire(x):return json.dumps(x,ensure_ascii=False,separators=(",",":")).encode()
def call(exe,obj,ok=True):
    r=subprocess.run([str(exe)],input=wire(obj),capture_output=True,timeout=15)
    if ok:assert r.returncode==0,(r.returncode,r.stderr.decode(errors="replace"))
    return r
def sha(b):return hashlib.sha512(b).hexdigest()
def req(text,game="26.3",path=PATH,mode="counter"):
    return {"mode":mode,"source_game":game,"files":[{"path":path,"text":text}]}
def archive_inventory(root,cert,request):
    man=json.loads((root/"manifest.json").read_text())
    j=root/"original.jar";s=root/"source.zip"
    assert man["game_compiled"]==request["source_game"] and man["real_compile_classpath"] and man["runtime_recording_doubles_only"] and man["class_major"]==69
    assert man["static_counter"] and man["threshold"]==cert["threshold"] and man["sends_per_threshold"]==len(cert["messages"])
    assert sha(j.read_bytes())==man["jar_sha512"] and sha(s.read_bytes())==man["source_sha512"]
    class_path=cert["class_path"]+".class";source_path=cert["source_path"]
    assert set(man["classes"])=={class_path} and set(man["sources"])=={source_path}
    with zipfile.ZipFile(j) as jar,zipfile.ZipFile(s) as src:
        jn=jar.namelist();sn=src.namelist()
        assert len(jn)==len(set(jn)) and len(sn)==len(set(sn))
        assert set(jn)=={class_path,"LICENSE","META-INF/MANIFEST.MF","fabric.mod.json"}
        pre="fixture-v1.0.0/"
        assert set(sn)=={pre+source_path,pre+"LICENSE",pre+"src/main/resources/fabric.mod.json"}
        b=request["files"][0]["text"].encode()
        assert src.read(pre+source_path)==b and sha(b)==man["sources"][source_path]
        c=jar.read(class_path);assert sha(c)==man["classes"][class_path] and c[:4]==b"\xca\xfe\xba\xbe" and int.from_bytes(c[6:8],"big")==69
        assert jar.read("LICENSE")==src.read(pre+"LICENSE") and jar.read("fabric.mod.json")==src.read(pre+"src/main/resources/fabric.mod.json")
        meta=json.loads(jar.read("fabric.mod.json"))
        assert meta["entrypoints"]=={"client":[cert["class_name"]]} and meta["environment"]=="client"
    return {"jar_sha512":man["jar_sha512"],"source_sha512":man["source_sha512"],"jar_entries":jn,"source_entries":sn,
            "class_hashes":man["classes"],"source_hashes":man["sources"],"compiled_against_official_classpath":True,
            "recording_trace_not_actual_game":man["trace"]}

def exact_coverage(cert,ast,request,strict=True):
    c=cert["coverage"];f=ast["files"][0];fp=c["files"][0];raw=request["files"][0]["text"].encode()
    assert cert["source_game"]==request["source_game"] and cert["callback_arity"]==1 and cert["event"]=="END_CLIENT_TICK"
    assert c["source_complete"] and len(c["files"])==len(ast["files"])==len(request["files"])==1
    profile=("fabric.stateful-static-counter-tick." if strict else "fabric.typed-static-tick.classification.")+request["source_game"]+".v1"
    assert c["profile"]==profile
    if not strict:assert cert["counter_admitted"] is False
    assert f["path"]==fp["path"]==request["files"][0]["path"] and f["text"]==request["files"][0]["text"]
    assert fp["sha256"]==hashlib.sha256(raw).hexdigest() and fp["bytes"]==len(raw)==fp["leaf_bytes"]+fp["whitespace_bytes"]
    assert fp["nodes"]==len(f["nodes"])==len(c["claims"])
    counts=collections.Counter();rules=collections.Counter();spans=[]
    for ni,(claim,n) in enumerate(zip(c["claims"],f["nodes"])):
        assert claim["file"]==0 and claim["node"]==ni
        for k in ("kind","start","end","field"):assert claim[k]==n[k],(ni,k)
        assert not(n["error"] or n["missing"] or n["has_error"])
        if n["extra"]:assert claim["role"]=="trivia" and claim["rule"]=="java.comment.v1"
        elif not n["named"]:assert claim["role"]=="token"
        elif n["kind"] in ("assignment_expression","update_expression"):assert claim["role"]=="mutation"
        if not n["children"]:spans.append((n["start"],n["end"]))
        counts[claim["role"]]+=1;rules[claim["rule"]]+=1
    last=covered=0
    for a,b in spans:
        assert a>=last and not raw[last:a].strip(b" \t\r\n\f") and 0<=a<=b<=len(raw)
        raw[a:b].decode();covered+=b-a;last=b
    assert not raw[last:].strip(b" \t\r\n\f") and covered==fp["leaf_bytes"]
    # Independently verify every typed operation and declared field against
    # actual native AST identity, span, source name, and reachability.
    fields=cert["fields"];ops=cert["operations"];roots=cert["roots"];seen=set();statement_nodes=set()
    nodes=f["nodes"]
    assert cert["registration"]["file"]==cert["body"]["file"]==0
    rn=nodes[cert["registration"]["node"]];bn=nodes[cert["body"]["node"]]
    assert rn["kind"]=="method_invocation" and bn["kind"]=="block" and rn["start"]<=bn["start"]<=bn["end"]<=rn["end"]
    def text(node):n=nodes[node];return raw[n["start"]:n["end"]].decode()
    for i,field in enumerate(fields):
        assert field["id"]==i and field["file"]==0 and field["is_static"] and field["type_name"]=="int" and field["owner"]==cert["class_name"]
        assert nodes[field["node"]]["kind"]=="field_declaration" and nodes[field["declarator"]]["kind"]=="variable_declarator"
        name=[n for n in nodes[field["declarator"]]["children"] if nodes[n]["field"]=="name"];assert len(name)==1 and text(name[0])==field["name"]
        assert int(text(field["initial_node"]).replace(" ",""))==field["initial"]
    def visit(i):
        assert i not in seen and 0<=i<len(ops);seen.add(i)
        o=ops[i];n=nodes[o["node"]]
        assert o["id"]==i and o["file"]==0 and o["node"] not in statement_nodes
        statement_nodes.add(o["node"])
        assert (o["start"],o["end"])==(n["start"],n["end"])
        assert bn["start"]<=n["start"]<=n["end"]<=bn["end"]
        assert n["kind"] in ("expression_statement","return_statement","if_statement")
        if o["field_id"] is not None:
            assert text(o["field_ref_node"])==fields[o["field_id"]]["name"]
        for child in o["children"]:
            assert i<child and o["start"]<=ops[child]["start"]<=ops[child]["end"]<=o["end"]
            visit(child)
    for i in roots:visit(i)
    assert seen==set(range(len(ops)))
    executable={i for i,n in enumerate(nodes) if n["kind"] in ("expression_statement","return_statement","if_statement") and bn["start"]<=n["start"]<=n["end"]<=bn["end"]}
    assert executable==statement_nodes
    return {"source_game":cert["source_game"],"nodes":fp["nodes"],"source_file":fp,
            "fields":fields,"registration":cert["registration"],"body":cert["body"],
            "typed_ops":ops,"roots":roots,"claims_by_role":dict(counts),"claims_by_rule":dict(rules)}

def atomic_name(field,owner):
    out="";lower=False
    for c in field:
        if "A"<=c<="Z":
            if lower:out+="_"
            out+=c;lower=False
        elif "a"<=c<="z":out+=c.upper();lower=True
        elif "0"<=c<="9":out+=c;lower=True
        elif c=="_":out+="_";lower=False
        else:raise AssertionError("unsafe source field")
    if out=="ID":return atomic_name(owner.split(".")[-1]+"_"+field,"")
    return out

def graph_compare(exe,request,cert,ast):
    q={"mode":"emit","files":request["files"],"source_game":request["source_game"]}
    g=json.loads(call(exe,q).stdout)
    assert g["source_game"]==cert["source_game"] and g["recognized"]==g["emitted"]==1 and g["gaps"]==[]
    assert len(g["callback_bindings"])==len(g["typed_callbacks"])==len(g["state_variables"])==1
    binding=g["callback_bindings"][0];t=g["typed_callbacks"][0];s=g["state_variables"][0];f=cert["fields"][0]
    assert binding["registration"]==t["registration"]==cert["registration"] and t["body"]==cert["body"]
    assert binding["installer_owner"]==cert["class_name"] and binding["installer_name"]=="onInitializeClient"
    assert binding["callback_file"]==t["callback_file"]==cert["source_path"] and binding["callback_method"] is None and t["callback_method"] is None
    assert binding["hook"]==t["hook"]=="client_tick_post" and binding["roles"]==["client"]
    assert s["owner"]==cert["class_name"]==f["owner"] and s["field_name"]==cert["field_name"]==f["name"]
    assert s["declaration"]=={"file":f["file"],"node":f["declarator"]} and s["ty"]=="i32" and s["initial"]==cert["initial"]
    assert t["state_fields"]==[s["field_id"]]
    name=atomic_name(f["name"],f["owner"])
    assert s["rust_name"]==name
    declaration=f'/// `{f["owner"].split(".")[-1]}.{f["name"]}` in the original.\nstatic {name}: AtomicI32 = AtomicI32::new(0);'
    assert s["rust_declaration"]==declaration and g["variables"]==[[name,declaration]]
    ops=cert["operations"];expr=t["expressions"];stmt=t["statements"];es=set();ss=set();so=set();nodes=ast["files"][0]["nodes"]
    def expression(i,kind,ty,at):
        assert 0<=i<len(expr) and i not in es;es.add(i)
        e=expr[i];assert e["op"]==kind and e["ty"]==ty and e["at"]=={"file":0,"node":at},(e,kind,ty,at)
        return e
    def walk(oi,si):
        assert oi not in so and si not in ss;so.add(oi);ss.add(si)
        o=ops[oi];z=stmt[si]
        assert z["at"]=={"file":o["file"],"node":o["node"]} and z["op"]==o["kind"] and z["otherwise"]==[]
        assert len(o["children"])==len(z["body"])
        assert z["binding_id"] is None
        if o["kind"]=="if":
            if o["operator"]=="player_absent":
                e=expression(z["expr"],"player_absent","bool",o["expression_node"])
                assert e["args"]==[] and e["binding_id"] is not None and e["field_id"] is None
            else:
                e=expression(z["expr"],"eq","bool",o["expression_node"]);assert len(e["args"])==2
                left=expression(e["args"][0],"field_read","i32",o["field_ref_node"])
                right=expression(e["args"][1],"int_literal","i32",o["value_node"])
                assert left["field_id"]==s["field_id"] and right["integer"]==o["value"]
        elif o["kind"]=="return":assert z["expr"] is None and not z["body"]
        elif o["kind"]=="field_add":
            assert z["field_id"]==s["field_id"]
            e=expression(z["expr"],"int_literal","i32",o["expression_node"]);assert e["integer"]==1==o["value"]
        elif o["kind"]=="field_store":
            assert z["field_id"]==s["field_id"]
            e=expression(z["expr"],"int_literal","i32",o["value_node"]);assert e["integer"]==0==o["value"]
        elif o["kind"]=="chat":
            # Graph text_literal expression refers to Component.literal(...),
            # not to the nested Java string_literal token itself.
            value_expr=nodes[nodes[o["value_node"]]["parent"]]["parent"]
            e=expression(z["expr"],"text_literal","text",value_expr);assert e["text"]==o["message"]
        else:raise AssertionError(o)
        for ca,cb in zip(o["children"],z["body"]):walk(ca,cb)
    assert len(cert["roots"])==len(t["roots"])
    for o,z in zip(cert["roots"],t["roots"]):walk(o,z)
    assert so==set(range(len(ops))) and ss==set(range(len(stmt))) and es==set(range(len(expr)))
    lines=["if host.local_player().is_none() {","    return;","}",f"{name}.fetch_add(1, Relaxed);",f"if {name}.load(Relaxed) == {cert['threshold']} {{"]
    lines.extend(f"    let _ = host.chat_line(Text::literal({json.dumps(msg,ensure_ascii=False)}));"for msg in cert["messages"])
    lines.extend([f"    {name}.store(0, Relaxed);","}"])
    assert g["hooks"]=={"client_tick_post":[{"file":cert["source_path"],"lines":lines}]} and g["sunrise"]=={}
    assert g["statements"]==g["converted"]==len(ops) and g["kept"]==0
    for k,v in [("keys",[]),("key_ids",{}),("key_defaults",{}),("key_bindings",[]),("hud_bindings",[])]:assert g[k]==v
    return {"exact_binding":binding,"exact_state_variable":s,"typed_statement_count":len(stmt),
        "typed_expression_count":len(expr),"exact_hook_lines":lines,"generic_complete":g["complete"]}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--certifier",required=True,type=pathlib.Path);p.add_argument("--parser",required=True,type=pathlib.Path)
    p.add_argument("--semantic",required=True,type=pathlib.Path);p.add_argument("--fixture-root",required=True,type=pathlib.Path)
    p.add_argument("--report",required=True,type=pathlib.Path);a=p.parse_args()
    official={}
    for name in ("counter","counter-one","counter-multi"):
        for game in ("26.3","26.4.1"):
            root=a.fixture_root/name/game
            official[f"{name}-{game}"]=(root,req((root/PATH).read_bytes().decode(),game))
    source=official["counter-26.3"][1]["files"][0]["text"]
    accepted=dict(official)
    accepted.update({
        "threshold_max":(None,req(source.replace("ticks == 3","ticks == 2147483647"))),
        "renamed_field":(None,req(source.replace("ticks","tickCount"))),
        "reserved_native_name":(None,req(source.replace("ticks","ID"))),
        "empty_message":(None,req(source.replace('"Autoport counter"','""'))),
        "sixteen_literal_messages":(None,req(source.replace('client.player.sendSystemMessage(Component.literal("Autoport counter"));'," ".join(f'client.player.sendSystemMessage(Component.literal("m{i}"));'for i in range(16))))),
        "comments_crlf":(None,req(("/* note é */\n"+source.replace("ticks++","ticks /*count*/ ++")).replace("\n","\r\n"))),
    })
    # Still fully classified typed operations, but deliberately not admitted
    # by the exact initialized-zero postfix/equality/reset source profile.
    broader={
        "counter_initial_nonzero":source.replace("ticks = 0;","ticks = 1;",1),
        "counter_initial_i32_minimum":source.replace("ticks = 0;","ticks = -2147483648;",1),
        "counter_threshold_zero":source.replace("ticks == 3","ticks == 0"),
        "counter_threshold_negative":source.replace("ticks == 3","ticks == -1"),
        "counter_compare_neq":source.replace("ticks == 3","ticks != 3"),
        "counter_compare_ge":source.replace("ticks == 3","ticks >= 3"),
        "counter_prefix_increment":source.replace("ticks++","++ticks"),
        "counter_compound_increment":source.replace("ticks++","ticks += 1"),
        "counter_decrement":source.replace("ticks++","ticks--"),
        "counter_negative_compound":source.replace("ticks++","ticks += -1"),
        "counter_store_reset_one":source.replace("                ticks = 0;","                ticks = 1;"),
        "counter_store_reset_negative_zero":source.replace("                ticks = 0;","                ticks = -0;"),
        "extra_typed_mutation":source.replace("ticks++;","ticks++; ticks += 2;"),
        "additional_typed_field":source.replace("private static int ticks = 0;","private static int ticks = 0; private static int other = 7;").replace("ticks++;","ticks++; other -= 2;"),
        "nested_type_condition":source.replace("ticks == 3","ticks == 3").replace('client.player.sendSystemMessage(Component.literal("Autoport counter"));','if(ticks > 0){client.player.sendSystemMessage(Component.literal("Autoport counter"));}'),
    }
    unsupported={
        "instance_field":source.replace("private static int","private int"),
        "final_field":source.replace("private static int","private static final int"),
        "volatile_field":source.replace("private static int","private static volatile int"),
        "long_field":source.replace("private static int","private static long"),
        "implicit_initial":source.replace("private static int ticks = 0;","private static int ticks;"),
        "initial_overflow":source.replace("ticks = 0;","ticks = 2147483648;",1),
        "initial_negative_overflow":source.replace("ticks = 0;","ticks = -2147483649;",1),
        "initial_hex":source.replace("ticks = 0;","ticks = 0x0;",1),
        "initial_octal":source.replace("ticks = 0;","ticks = 00;",1),
        "initial_dynamic":source.replace("ticks = 0;","ticks = counter();",1),
        "unknown_field":source.replace("ticks++","untracked++"),
        "captured_this":source.replace("ticks++","this.ticks++"),
        "unsupported_multiply":source.replace("ticks++","ticks *= 2"),
        "nonliteral_rhs":source.replace("ticks == 3","ticks == other"),
        "nonliteral_comparison":source.replace("ticks == 3","ticks == 1+2"),
        "unsigned_overflow_threshold":source.replace("ticks == 3","ticks == 2147483648"),
        "guard_wrong_target":source.replace("client.player == null","client == null"),
        "unmapped_guard_operator":source.replace("client.player == null","client.player != null"),
        "unmapped_chat_api":source.replace("sendSystemMessage","sendChatMessage"),
        "unmapped_component_api":source.replace("Component.literal","Component.translatable"),
        "unmapped_effect":source.replace("ticks++;","System.out.println(1); ticks++;"),
        "extra_local":source.replace("ticks++;","int n=3; ticks++;"),
        "arbitrary_while":source.replace("ticks++;","while(true){ticks++;}"),
        "untyped_if":source.replace("ticks++;","if(true){ticks++;}"),
        "extra_else":source.replace("                ticks = 0;","                ticks = 0;").replace("            }\n        });","            } else {ticks=1;}\n        });"),
        "field_shadow":source.replace("client ->","ticks ->").replace("client.player","ticks.player"),
        "api_shadow":source.replace("client ->","Component ->").replace("client.player","Component.player"),
        "extra_method":source.replace("@Override","public void other(){ticks++;} @Override"),
        "extra_constructor":source.replace("@Override","public Main(){} @Override"),
        "static_initializer":source.replace("@Override","static{ ticks=1; } @Override"),
        "instance_initializer":source.replace("@Override","{ ticks=1; } @Override"),
        "extra_annotation":source.replace("public final class","@Deprecated public final class"),
        "wrong_import":source.replace("net.minecraft.network.chat.Component","foreign.Component"),
        "extra_import":source.replace("import net.minecraft.network.chat.Component;","import net.minecraft.network.chat.Component; import java.util.List;"),
        "wrong_event":source.replace("END_CLIENT_TICK","START_CLIENT_TICK"),
        "extra_registration":source.replace("        });","        }); ClientTickEvents.END_CLIENT_TICK.register(client->{});"),
        "methodref":source.replace("client -> {","this::tick /*").replace("        });","        */);"),
        "escaped_literal":source.replace("Autoport counter","a\\nb"),
        "nonascii_literal":source.replace("Autoport counter","雪"),
        "literal_budget":source.replace("Autoport counter","a"*257),
        "malformed":source.replace("ticks == 3","ticks == "),
        "extra_declared_type":source+" class Another{}",
    }
    result={"scope":"Native typed AST source classification vs strict counter profile; independently verified graph typed arena/field IDs/refs/hook projection; JDK25 fixture inventory only, no original JVM or actual game equivalence claim","semantic_bin_sha512":sha(a.semantic.read_bytes()),"accepted":[],"classified_not_admitted":[],"unsupported":[]}
    for label,(root,request) in accepted.items():
        r=call(a.certifier,request);cert=json.loads(r.stdout)
        ast=json.loads(call(a.parser,request["files"]).stdout)
        assert call(a.certifier,request).stdout==r.stdout
        proof=exact_coverage(cert,ast,request)
        classified=json.loads(call(a.certifier,{**request,"mode":"classify"}).stdout)
        exact_coverage(classified,ast,{**request,"mode":"classify"},strict=False)
        assert classified["fields"]==cert["fields"] and classified["operations"]==cert["operations"] and classified["roots"]==cert["roots"]
        proof["strict_threshold"]=cert["threshold"];proof["messages"]=cert["messages"]
        proof["graph"]=graph_compare(a.semantic,request,cert,ast)
        if root:proof["fixture_inventory"]=archive_inventory(root,cert,request)
        result["accepted"].append({"case":label,**proof})
    def graph_looks_clean(request):
        g=call(a.semantic,{"mode":"emit","source_game":request["source_game"],"files":request["files"]},ok=False)
        if g.returncode:return False
        x=json.loads(g.stdout)
        return bool(x["hooks"] and x["converted"]==x["statements"] and not x["kept"] and not x["gaps"])
    for label,text in broader.items():
        request=req(text)
        r=call(a.certifier,request,ok=False)
        assert r.returncode==1 and not r.stdout,(label,r.stdout[:100],r.stderr)
        c=json.loads(call(a.certifier,{**request,"mode":"classify"}).stdout)
        ast=json.loads(call(a.parser,request["files"]).stdout)
        proof=exact_coverage(c,ast,{**request,"mode":"classify"},strict=False)
        result["classified_not_admitted"].append({"case":label,**proof,"strict_diagnostic":json.loads(r.stderr),"graph_looks_clean":graph_looks_clean(request)})
    for label,text in unsupported.items():
        request=req(text)
        c=call(a.certifier,{**request,"mode":"classify"},ok=False)
        r=call(a.certifier,request,ok=False)
        assert c.returncode==r.returncode==1 and not c.stdout and not r.stdout,(label,c.returncode,r.returncode,c.stderr,r.stderr)
        result["unsupported"].append({"case":label,"classification_diagnostic":json.loads(c.stderr),"strict_diagnostic":json.loads(r.stderr),"graph_looks_clean":graph_looks_clean(request)})
    result["accepted_count"]=len(result["accepted"]);result["classified_not_admitted_count"]=len(result["classified_not_admitted"])
    result["unsupported_count"]=len(result["unsupported"])
    result["false_clean_graph_examples"]=sum(x["graph_looks_clean"] for x in result["classified_not_admitted"]+result["unsupported"])
    a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ("accepted_count","classified_not_admitted_count","unsupported_count","false_clean_graph_examples")},indent=2))
if __name__=="__main__":main()
