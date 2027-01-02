#!/usr/bin/env python3
"""Independent native general source-coverage and typed graph reconciliation.

Exact source classification, exact local/window profile, and native graph
compatibility are tracked separately. This is not target SDK admission.
"""
import argparse,collections,hashlib,json,pathlib,subprocess,zipfile
SOURCE="src/main/java/demo/Main.java"

def wire(x):return json.dumps(x,ensure_ascii=False,separators=(",",":")).encode()
def run(exe,obj,ok=True):
    p=subprocess.run([str(exe)],input=wire(obj),capture_output=True,timeout=20)
    if ok:assert p.returncode==0,(p.returncode,p.stderr.decode(errors="replace"))
    return p
def sha(b):return hashlib.sha512(b).hexdigest()
def request(s,game="26.3",mode="classify",path=SOURCE):return {"files":[{"path":path,"text":s}],"source_game":game,"mode":mode}
def src(fields,registrations):
    return "package demo; import net.fabricmc.api.ClientModInitializer; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component; public final class Main implements ClientModInitializer {"+fields+" @Override public void onInitializeClient(){"+registrations+"}}"

def archive(root,c,req):
    man=json.loads((root/"manifest.json").read_text());j=root/"original.jar";z=root/"source.zip"
    assert man["game_compiled"]==req["source_game"] and man["real_compile_classpath"] and man["runtime_recording_doubles_only"] and man["class_major"]==69
    assert man["static_counter"] and man["threshold"]==c["low"] and man["sends_per_threshold"]==len(c["messages"])
    assert sha(j.read_bytes())==man["jar_sha512"] and sha(z.read_bytes())==man["source_sha512"]
    path=c["source_path"];klass=c["class_path"]+".class";pre="fixture-v1.0.0/"
    assert set(man["classes"])=={klass} and set(man["sources"])=={path}
    with zipfile.ZipFile(j) as jar,zipfile.ZipFile(z) as srcz:
        jn=jar.namelist();zn=srcz.namelist()
        assert len(jn)==len(set(jn)) and len(zn)==len(set(zn))
        assert set(jn)=={klass,"LICENSE","META-INF/MANIFEST.MF","fabric.mod.json"}
        assert set(zn)=={pre+path,pre+"LICENSE",pre+"src/main/resources/fabric.mod.json"}
        raw=req["files"][0]["text"].encode()
        assert raw==srcz.read(pre+path) and sha(raw)==man["sources"][path]
        b=jar.read(klass);assert sha(b)==man["classes"][klass] and b[:4]==b"\xca\xfe\xba\xbe" and int.from_bytes(b[6:8],"big")==69
        assert jar.read("LICENSE")==srcz.read(pre+"LICENSE") and jar.read("fabric.mod.json")==srcz.read(pre+"src/main/resources/fabric.mod.json")
        meta=json.loads(jar.read("fabric.mod.json"));assert meta["entrypoints"]=={"client":[c["class_name"]]} and meta["environment"]=="client"
    return {"jar_sha512":man["jar_sha512"],"source_sha512":man["source_sha512"],"jar_entries":jn,"source_entries":zn,
            "class_hashes":man["classes"],"source_hashes":man["sources"],"compiled_against_official_classpath":True,"recording_trace_not_live_game":man["trace"]}

def refnode(at):assert at["file"]==0;return at["node"]
def effects_from_arena(cb,graph_mode=False,stmt_map=None,expr_map=None,field_map=None,nodes=None):
    """Separate effect visitor: evaluation order and explicit path guards."""
    statements=cb["statements"];expressions=cb["expressions"];out=[]
    sm=stmt_map or {i:i for i in range(len(statements))}
    em=expr_map or {i:i for i in range(len(expressions))}
    fm=field_map or {f:f for f in cb["state_fields"]}
    def guard(s=None,e=None,condition=""):return {"statement":s,"expression":e,"condition":condition}
    def access(fid,at,kind,s,e,guards):
        out.append({"field_id":fm[fid],"at":at,"access":kind,"statement":sm[s],"expression":None if e is None else em[e],"guards":guards.copy()})
    def expr(i,s,guards):
        e=expressions[i]
        if e["op"]=="field_read":access(e["field_id"],e["at"],"read",s,i,guards)
        for j,child in enumerate(e["args"]):
            path=guards.copy()
            if j==1 and e["op"]=="and":path.append(guard(e=em[i],condition="rhs_if_lhs_true"))
            if j==1 and e["op"]=="or":path.append(guard(e=em[i],condition="rhs_if_lhs_false"))
            if j==1 and e["op"]=="select":path.append(guard(e=em[i],condition="selected_true"))
            if j==2 and e["op"]=="select":path.append(guard(e=em[i],condition="selected_false"))
            expr(child,s,path)
    def flags(i):
        s=statements[i];op=s["op"]
        if op=="return":return True,True
        if op=="block":return listflags(s["body"])
        if op=="if":
            a,b=listflags(s["body"]),listflags(s["otherwise"])
            return a[0] or b[0],bool(s["otherwise"]) and a[1] and b[1]
        return False,False
    def listflags(ids):
        vals=[flags(i) for i in ids]
        return any(x[0] for x in vals),bool(vals) and vals[-1][1]
    def roots(ids,guards):
        active=guards.copy()
        for i in ids:
            stmt(i,active)
            may,always=flags(i)
            if may and not always:active.append(guard(s=sm[i],condition="normal_continuation"))
    def target(s):
        if not graph_mode:return s["target"]
        a=nodes[refnode(s["at"])]
        child=[i for i in a["children"] if nodes[i]["named"] and not nodes[i]["extra"]]
        assert len(child)==1;ex=nodes[child[0]]
        if ex["kind"]=="assignment_expression":ids=[i for i in ex["children"] if nodes[i]["field"]=="left"]
        else:ids=[i for i in ex["children"] if nodes[i]["named"] and not nodes[i]["extra"]]
        assert len(ids)==1
        return {"file":0,"node":ids[0]}
    def stmt(i,guards):
        s=statements[i];field=s["field_id"]
        if field is not None and s["op"] in ("field_add","field_sub"):access(field,target(s),"read",i,None,guards)
        if s["expr"] is not None:expr(s["expr"],i,guards)
        if field is not None:access(field,target(s),"write",i,None,guards)
        if s["op"]=="if":
            roots(s["body"],guards+[guard(s=sm[i],condition="then")])
            if s["otherwise"] or (not graph_mode and s["has_else"]):
                roots(s["otherwise"],guards+[guard(s=sm[i],condition="else")])
        elif s["op"]=="block":roots(s["body"],guards)
    roots(cb["roots"],[])
    return out

def verify_source(c,ast,req,strict=False):
    fp=c["coverage"]["files"][0];f=ast["files"][0];raw=req["files"][0]["text"].encode();nodes=f["nodes"]
    assert c["source_game"]==req["source_game"] and c["coverage"]["source_complete"]
    prof=("fabric.local-boolean-window-tick." if strict else "fabric.general-typed-tick.classification.")+req["source_game"]+".v2"
    assert c["coverage"]["profile"]==prof
    if not strict:assert c["target_admitted"] is False
    assert f["path"]==fp["path"]==req["files"][0]["path"] and f["text"]==req["files"][0]["text"]
    assert fp["sha256"]==hashlib.sha256(raw).hexdigest() and fp["bytes"]==len(raw)==fp["leaf_bytes"]+fp["whitespace_bytes"]
    assert fp["nodes"]==len(nodes)==len(c["coverage"]["claims"])
    last=covered=0
    for i,(claim,n) in enumerate(zip(c["coverage"]["claims"],nodes)):
        assert claim["file"]==0 and claim["node"]==i
        for k in ("kind","field","start","end"):assert claim[k]==n[k]
        assert not(n["missing"]or n["error"]or n["has_error"])
        if not n["children"]:
            a,b=n["start"],n["end"];assert a>=last and not raw[last:a].strip(b" \t\n\r\f")
            raw[a:b].decode();covered+=b-a;last=b
    assert covered==fp["leaf_bytes"] and not raw[last:].strip(b" \t\n\r\f")
    callbacks=[c["callback"]] if strict else c["callbacks"]
    for i,cb in enumerate(callbacks):
        assert cb["id"]==i
        assert effects_from_arena(cb)==cb["effects"]
        assert set(cb["state_fields"])=={x["field_id"] for x in cb["effects"]}
        st=cb["statements"];ex=cb["expressions"]
        body=nodes[refnode(cb["body"])]
        seen_s=set();seen_e=set();statement_nodes=set()
        def ve(j):
            assert 0<=j<len(ex) and j not in seen_e;seen_e.add(j)
            e=ex[j];assert e["id"]==j
            for k in e["args"]:assert k<j;ve(k)
        def vs(j):
            assert 0<=j<len(st) and j not in seen_s;seen_s.add(j)
            s=st[j];assert s["id"]==j
            node=refnode(s["at"]);statement_nodes.add(node)
            if s["expr"] is not None:ve(s["expr"])
            for k in s["body"]+s["otherwise"]:assert k<j;vs(k)
        for j in cb["roots"]:vs(j)
        assert seen_s==set(range(len(st))) and seen_e==set(range(len(ex)))
        for j,n in enumerate(nodes):
            if body["start"]<=n["start"]<=n["end"]<=body["end"] and n["kind"] in ("local_variable_declaration","if_statement","return_statement","expression_statement"):
                assert j in statement_nodes
    return {"files":c["coverage"]["files"],"node_claims":len(nodes),"fields":c["fields"],
            "callbacks":callbacks,"source_game":c["source_game"]}

def atomic_names(fields):
    def base(s):
        out="";lower=False
        for c in s:
            if "A"<=c<="Z":out+=("_"if lower else "")+c;lower=False
            elif "a"<=c<="z":out+=c.upper();lower=True
            elif "0"<=c<="9":out+=c;lower=True
            elif c=="_":out+="_";lower=False
            else:raise AssertionError(c)
        return out
    names={f["id"]:base(f["name"]) for f in fields};raw=list(names.values());taken=set()
    for f in sorted(fields,key=lambda x:x["name"]):
        n=names[f["id"]]
        if n=="ID" or raw.count(n)>1 or n in taken:n=base(f["owner"].split(".")[-1]+"_"+f["name"])
        while n in taken:n+="_"
        taken.add(n);names[f["id"]]=n
    return names

def render_callback(cb,fields,local_ids):
    es=cb["expressions"];ss=cb["statements"]
    def expr(i):
        e=es[i];op=e["op"]
        if op=="int_literal":return str(e["integer"])
        if op=="bool_literal":return str(e["boolean"]).lower()
        if op=="field_read":return fields[e["field_id"]]+".load(Relaxed)"
        if op=="local_read":return f"local_{local_ids[e['local_id']]}"
        if op=="text_literal":return f"Text::literal({json.dumps(e['text'],ensure_ascii=False)})"
        if op=="player_absent":return "host.local_player().is_none()"
        if op=="player_present":return "host.local_player().is_some()"
        a=[expr(j) for j in e["args"]]
        if op=="select":return f"(if {a[0]} {{ {a[1]} }} else {{ {a[2]} }})"
        if op=="not":return f"!({a[0]})"
        if op=="neg":return f"(({a[0]}) as i32).wrapping_neg()"
        if op in ("add","sub","mul"):return f"(({a[0]}) as i32).wrapping_{op}({a[1]})"
        symbol={"eq":"==","ne":"!=","lt":"<","le":"<=","gt":">","ge":">=","and":"&&","or":"||"}[op]
        return f"({a[0]}) {symbol} ({a[1]})" if op in ("and","or") or es[e["args"][0]]["ty"]=="bool" else f"{a[0]} {symbol} {a[1]}"
    def indent(lines):return ["    "+x for x in lines]
    def roots(ids):return [line for i in ids for line in stmt(i)]
    def stmt(i):
        s=ss[i];op=s["op"]
        if op=="return":return ["return;"]
        if op=="block":return ["{"]+indent(roots(s["body"]))+["}"]
        v=expr(s["expr"])
        if op=="if":
            lines=[f"if {v} {{"]+indent(roots(s["body"]))
            if s["otherwise"]:lines+=["} else {"]+indent(roots(s["otherwise"]))
            return lines+["}"]
        if op=="chat":return [f"let _ = host.chat_line({v});"]
        if op=="local_decl":return [f"let mut local_{local_ids[s['local_id']]}: {es[s['expr']]['ty']} = {v};"]
        if s["field_id"] is not None:
            action={"field_add":"fetch_add","field_sub":"fetch_sub","field_store":"store"}[op]
            return [f"{fields[s['field_id']]}.{action}({v}, Relaxed);"]
        if s["local_id"] is not None:
            name=f"local_{local_ids[s['local_id']]}"
            if op=="local_store":return [f"{name} = {v};"]
            return [f"{name} = {name}.wrapping_{op.split('_')[1]}({v});"]
        raise AssertionError(s)
    return roots(cb["roots"])

def graph_compare(exe,req,c,ast,strict=False):
    g=json.loads(run(exe,{"mode":"emit","source_game":req["source_game"],"files":req["files"]}).stdout);nodes=ast["files"][0]["nodes"]
    callbacks=[c["callback"]] if strict else c["callbacks"]
    assert g["source_game"]==c["source_game"] and g["recognized"]==g["emitted"]==len(callbacks) and not g["gaps"],"graph callback refusal"
    assert len(g["callback_bindings"])==len(g["typed_callbacks"])==len(callbacks)
    fields={f["id"]:f for f in c["fields"]};names=atomic_names(c["fields"])
    used={x for cb in callbacks for x in cb["state_fields"]}
    assert len(g["state_variables"])==len(used)
    source_to_graph={}
    declarations=[]
    for s in g["state_variables"]:
        fs=[f for f in fields.values() if f["owner"]==s["owner"] and f["name"]==s["field_name"] and {"file":f["file"],"node":f["declarator"]}==s["declaration"]]
        assert len(fs)==1
        f=fs[0];assert f["id"] in used and s["initial"]==f["initial"] and s["ty"]=="i32"
        assert s["rust_name"]==names[f["id"]]
        dec=f'/// `{f["owner"].split(".")[-1]}.{f["name"]}` in the original.\nstatic {s["rust_name"]}: AtomicI32 = AtomicI32::new({f["initial"]});'
        assert s["rust_declaration"]==dec
        declarations.append([s["rust_name"],dec]);source_to_graph[f["id"]]=s["field_id"]
    assert set(source_to_graph)==used and g["variables"]==declarations
    inverse_fields={v:k for k,v in source_to_graph.items()}
    proofs=[];hooks=collections.defaultdict(list)
    for cb,b,t in zip(callbacks,g["callback_bindings"],g["typed_callbacks"]):
        assert cb["registration"]==b["registration"]==t["registration"] and cb["body"]==t["body"]
        assert b["installer_owner"]==c["class_name"] and b["installer_name"]=="onInitializeClient"
        assert b["callback_file"]==t["callback_file"]==c["source_path"] and b["callback_method"] is None and t["callback_method"] is None
        assert b["roles"]==["client"] and b["hook"]==t["hook"]==cb["hook"]
        assert set(t["state_fields"])=={source_to_graph[f]for f in cb["state_fields"]}
        lm={}
        assert len(cb["locals"])==len(t["locals"])
        for l in cb["locals"]:
            matches=[v for v in t["locals"] if v["declaration"]==l["declaration"] and v["name"]==l["name"] and v["ty"]==l["ty"]]
            assert len(matches)==1;v=matches[0]
            scope=cb["scopes"][l["scope"]]["at"];assert v["scope"]==scope
            assert v["visible_start"]==nodes[refnode(l["declaration"])]["start"] and v["visible_end"]==nodes[refnode(scope)]["end"]
            assert v["owner_method"]==b["installer_method"] and v["mutable_"]
            lm[l["id"]]=v["binding_id"]
        se=cb["expressions"];ss=cb["statements"];ge=t["expressions"];gs=t["statements"]
        em={};sm={}
        def compare_expr(si,gi):
            assert gi not in em and si not in em.values();em[gi]=si
            x=se[si];y=ge[gi]
            assert x["at"]==y["at"] and x["op"]==y["op"] and x["ty"]==y["ty"],(x,y)
            assert y["field_id"]==(None if x["field_id"] is None else source_to_graph[x["field_id"]])
            if x["op"] not in ("player_absent","player_present"):
                assert y["binding_id"]==(None if x["local_id"] is None else lm[x["local_id"]])
            else:assert y["binding_id"] is not None and y["binding_id"] not in lm.values()
            if x["integer"] is not None:assert x["integer"]==y["integer"]
            if x["boolean"] is not None:assert x["boolean"]==y["boolean"]
            if x["text"] is not None:assert x["text"]==y["text"]
            assert len(x["args"])==len(y["args"])
            for a,b in zip(x["args"],y["args"]):compare_expr(a,b)
        def compare_stmt(si,gi):
            assert gi not in sm and si not in sm.values();sm[gi]=si
            x=ss[si];y=gs[gi]
            assert x["at"]==y["at"] and x["op"]==y["op"],(x,y)
            assert y["field_id"]==(None if x["field_id"] is None else source_to_graph[x["field_id"]])
            assert y["binding_id"]==(None if x["local_id"] is None else lm[x["local_id"]])
            assert (x["expr"] is None)==(y["expr"] is None)
            if x["expr"] is not None:compare_expr(x["expr"],y["expr"])
            for name in ("body","otherwise"):
                assert len(x[name])==len(y[name])
                for a,b in zip(x[name],y[name]):compare_stmt(a,b)
        assert len(cb["roots"])==len(t["roots"])
        for a,b in zip(cb["roots"],t["roots"]):compare_stmt(a,b)
        assert set(em)==set(range(len(ge))) and set(em.values())==set(range(len(se))) and set(sm)==set(range(len(gs))) and set(sm.values())==set(range(len(ss)))
        graph_effects=effects_from_arena(t,True,sm,em,inverse_fields,nodes)
        assert graph_effects==cb["effects"],(graph_effects,cb["effects"])
        lines=render_callback(cb,names,lm)
        hooks[cb["hook"]].append({"file":c["source_path"],"lines":lines})
        proofs.append({"binding":b,"local_binding_map":lm,"statement_count":len(ss),"expression_count":len(se),"graph_effects":graph_effects,"exact_lines":lines})
    assert dict(hooks)==g["hooks"] and g["sunrise"]=={}
    expected_count=sum(s["op"]!="block" for cb in callbacks for s in cb["statements"])
    assert g["statements"]==g["converted"]==expected_count and g["kept"]==0
    for k,v in [("keys",[]),("key_defaults",{}),("key_ids",{}),("key_bindings",[]),("hud_bindings",[])]:assert g[k]==v
    dispatch={}
    for hook,blocks in hooks.items():
        lines=[]
        for i,block in enumerate(blocks):
            early=i+1<len(blocks) and any(l.strip()=="return;" for l in block["lines"])
            if early:lines.append(f"'listener{i}: {{")
            for line in block["lines"]:
                if early and line.strip()=="return;":lines.append("    "+line[:-7]+f"break 'listener{i};")
                elif early:lines.append("    "+line)
                else:lines.append(line)
            if early:lines.append("}")
        dispatch[hook]=lines
    assert g["tick_dispatch"]==dispatch and g["sunrise_tick_dispatch"]==dispatch
    return {"callbacks":proofs,"state_variables":g["state_variables"],"exact_tick_dispatch":dispatch,"graph_complete":g["complete"]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--certifier",required=True,type=pathlib.Path);p.add_argument("--parser",required=True,type=pathlib.Path)
    p.add_argument("--semantic",required=True,type=pathlib.Path);p.add_argument("--fixture-root",required=True,type=pathlib.Path)
    p.add_argument("--report",required=True,type=pathlib.Path)
    a=p.parse_args()
    strict={}
    for kind in ("typed","typed-multi"):
        for game in ("26.3","26.4.1"):
            root=a.fixture_root/kind/game;strict[f"{kind}-{game}"]=(root,request((root/SOURCE).read_bytes().decode(),game,"window"))
    s=strict["typed-26.3"][1]["files"][0]["text"]
    strict.update({
        "renamed_bindings":(None,request(s.replace("ticks","tickCount").replace("next","candidate").replace("reached","inRange"),"26.3","window")),
        "bounds_and_empty_message":(None,request(s.replace(">= 3",">= 1").replace("<= 5","<= 2147483647").replace('"Autoport typed"','""'),"26.4.1","window")),
        "comments_crlf":(None,request(("/* note é */\n"+s.replace("ticks + 1","ticks /* read */ + 1")).replace("\n","\r\n"),"26.3","window")),
        "sixteen_messages":(None,request(s.replace('client.player.sendSystemMessage(Component.literal("Autoport typed"));'," ".join(f'client.player.sendSystemMessage(Component.literal("m{i}"));'for i in range(16))),"26.3","window"))
    })
    general={
        "multiple_start_end":src("private static int ticks=0; private static int other=2;","ClientTickEvents.START_CLIENT_TICK.register(a->{int next=ticks+1; boolean ready=next>=3 && other<5; if(ready){ticks=next;}else{other-=1;}}); ClientTickEvents.END_CLIENT_TICK.register(b->{if(b.player==null)return; int next=ticks+other; boolean ready=next>0 || ticks<0; if(ready){ticks+=other;}else{other++;}});"),
        "multiple_same_hook_return_isolation":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(a->{if(a.player==null)return; ticks++; a.player.sendSystemMessage(Component.literal(\"one\"));}); ClientTickEvents.END_CLIENT_TICK.register(b->{ticks+=2;});"),
        "lexical_sibling_shadow":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(client->{if(client.player==null)return; {int ticks=1; ticks++;} {boolean ready=false; if(!ready){int v=ticks+1; ticks=v;}} {int v=3; v*=2;}});"),
        "ternary_and_wrapping":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(client->{int a=-(-2147483648); int b=a*2+1; boolean ok=(true||ticks>0)&&!(b==0); int n=ok?b:ticks; ticks=n;});"),
        "no_fields_local_bool":src("","ClientTickEvents.END_CLIENT_TICK.register(client->{boolean ok=true; int n=3; ok=ok&&n>=1; if(ok){client.player.sendSystemMessage(Component.literal(\"local\"));}else{n--;}});"),
        "opposite_player_check":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(client->{if(null!=client.player){ticks++;}else{ticks=0;}});"),
        "field_read_rhs_compound":src("private static int ticks=0; private static int other=1;","ClientTickEvents.END_CLIENT_TICK.register(client->{ticks+=other; other-=ticks;});"),
        "nested_else_if":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(client->{int n=ticks+1;if(n<2){ticks=n;}else if(n<=5){ticks=0;}else{ticks=n;}});"),
        "conditional_state_read":src("private static int ticks=0; private static int other=0;","ClientTickEvents.END_CLIENT_TICK.register(client->{if(client.player==null)return; boolean b=ticks>0 && other>0; int n=b?ticks:other; ticks=n;});"),
        "known_but_not_window":s.replace("next >= 3 && next <= 5","next >= 3 || next <= 5"),
        "known_but_unordered_window":s.replace("next >= 3 && next <= 5","next >= 6 && next <= 5"),
        "known_but_different_store":s.replace("ticks = next;","ticks = next+2;"),
    }
    unsupported={
        "local_self_reference":src("private static int n=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=n+1;});"),
        "out_of_scope_local":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{{int n=1;} n++;});"),
        "active_local_shadow":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=0; {int n=1; n++;}});"),
        "parameter_shadow":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{int c=1;});"),
        "wrong_initializer_type":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{boolean b=1;});"),
        "wrong_local_type":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=true;});"),
        "bool_compound_mutation":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{boolean b=true;b+=1;});"),
        "value_side_effect_not_yet_classified":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=ticks++;});"),
        "division_not_yet_classified":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=ticks/2;});"),
        "shift_not_yet_classified":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=ticks<<1;});"),
        "bitwise_not_yet_classified":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=~ticks;});"),
        "unknown_call":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=someCall();});"),
        "multi_declarator":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{int n=1,m=2;});"),
        "uninitialized_local":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{int n;});"),
        "non_int_bool_local":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{long n=1L;});"),
        "final_local":src("","ClientTickEvents.END_CLIENT_TICK.register(c->{final int n=1;});"),
        "return_both_branches_then_code":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{if(true){return;}else{return;} ticks++;});"),
        "unreachable_after_return":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{return;ticks++;});"),
        "static_mul_not_supported":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{ticks*=2;});"),
        "qualified_this":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{this.ticks++;});"),
        "unknown_field":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{ticks=other;});"),
        "loop":src("private static int ticks=0;","ClientTickEvents.END_CLIENT_TICK.register(c->{while(true){ticks++;}});"),
        "hidden_static_mutator":s.replace("@Override","static{ticks=2;} @Override"),
        "extra_method":s.replace("@Override","void other(){ticks++;} @Override"),
        "instance_field":s.replace("private static int","private int"),
        "dynamic_component":s.replace('Component.literal("Autoport typed")','Component.literal(next.toString())'),
        "wrong_api_import":s.replace("net.minecraft.network.chat.Component","foo.Component"),
        "extra_initializer_code":s.replace("        });","        }); System.out.println(1);"),
        "invalid_recovery":s.replace("next <= 5","next <= "),
        "unicode_preprocessing":s.replace("private static int","/* \\u000a */ private static int"),
        "unknown_event":s.replace("END_CLIENT_TICK","POST_CLIENT_TICK"),
    }
    result={"scope":"Source-only general typed lexical/short-circuit/multiple callback classification and exact window profile; graph IR/effects/dispatch reconciliation, no JVM/game admission claim","graph_binary_sha512":sha(a.semantic.read_bytes()),"strict":[],"general_only":[],"unsupported":[]}
    for label,(root,q) in strict.items():
        r=run(a.certifier,q);c=json.loads(r.stdout);ast=json.loads(run(a.parser,q["files"]).stdout)
        assert run(a.certifier,q).stdout==r.stdout
        proof=verify_source(c,ast,q,True)
        generic=json.loads(run(a.certifier,{**q,"mode":"classify"}).stdout)
        assert generic["callbacks"]==[c["callback"]] and generic["fields"]==c["fields"]
        proof["graph"]=graph_compare(a.semantic,q,c,ast,True)
        if root:proof["fixture_inventory"]=archive(root,c,q)
        result["strict"].append({"case":label,"low":c["low"],"high":c["high"],"messages":c["messages"],**proof})
    for label,text in general.items():
        q=request(text)
        r=run(a.certifier,q);c=json.loads(r.stdout);ast=json.loads(run(a.parser,q["files"]).stdout)
        proof=verify_source(c,ast,q)
        w=run(a.certifier,{**q,"mode":"window"},False);assert w.returncode==1 and not w.stdout
        try:proof["graph"]=graph_compare(a.semantic,q,c,ast)
        except AssertionError as err:proof["graph_difference"]="Independently classified source but graph reconciliation not exact: "+str(err)
        result["general_only"].append({"case":label,"strict_diagnostic":json.loads(w.stderr),**proof})
    for label,text in unsupported.items():
        q=request(text)
        r=run(a.certifier,q,False);w=run(a.certifier,{**q,"mode":"window"},False)
        assert r.returncode==w.returncode==1 and not r.stdout and not w.stdout,(label,r.returncode,w.returncode,r.stderr,w.stderr)
        g=run(a.semantic,{"files":q["files"],"source_game":q["source_game"],"mode":"emit"},False)
        looks=False
        if not g.returncode:
            x=json.loads(g.stdout);looks=bool(x["hooks"] and x["statements"]==x["converted"] and not x["gaps"] and not x["kept"])
        result["unsupported"].append({"case":label,"diagnostic":json.loads(r.stderr),"generic_graph_looks_clean":looks})
    result["strict_count"]=len(result["strict"]);result["general_only_count"]=len(result["general_only"])
    result["general_graph_exact"]=sum("graph" in x for x in result["general_only"])
    result["unsupported_count"]=len(result["unsupported"])
    result["unsupported_graph_looks_clean"]=sum(x["generic_graph_looks_clean"]for x in result["unsupported"])
    a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:result[k]for k in ("strict_count","general_only_count","general_graph_exact","unsupported_count","unsupported_graph_looks_clean")},indent=2))
    for x in result["general_only"]:
        if "graph_difference"in x:print(x["case"],x["graph_difference"][:300])
if __name__=="__main__":main()
