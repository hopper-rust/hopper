#!/usr/bin/env python3
"""Independent native source-coverage QA. No Java code is executed."""
import argparse, collections, hashlib, json, pathlib, subprocess

SOURCE_PATH="src/main/java/demo/Main.java"
def payload(text,path=SOURCE_PATH):
    return [{"path":path,"text":text}]
def call(exe,files,want=True):
    p=subprocess.run([str(exe)],input=json.dumps(files,ensure_ascii=False).encode(),capture_output=True,timeout=10)
    if want and p.returncode!=0:
        raise AssertionError((p.returncode,p.stderr.decode(errors="replace")))
    return p
def check_positive(cert,ast,requested):
    assert cert["coverage"]["source_complete"]
    assert len(cert["coverage"]["files"])==len(ast["files"])==len(requested)==1
    f=ast["files"][0]; fp=cert["coverage"]["files"][0]; raw=requested[0]["text"].encode()
    assert f["path"]==requested[0]["path"]==fp["path"]
    assert fp["sha256"]==hashlib.sha256(raw).hexdigest()
    assert fp["bytes"]==len(raw)==fp["leaf_bytes"]+fp["whitespace_bytes"]
    assert len(f["nodes"])==fp["nodes"]==len(cert["coverage"]["claims"])
    leaves=[]; counts=collections.Counter(); rules=collections.Counter()
    for i,(claim,node) in enumerate(zip(cert["coverage"]["claims"],f["nodes"])):
        assert claim["node"]==i and claim["file"]==0
        for key in ("kind","field","start","end"): assert claim[key]==node[key],(i,key)
        assert not (node["missing"] or node["error"] or node["has_error"])
        if node["extra"]:
            assert node["kind"] in ("line_comment","block_comment")
            assert claim["role"]=="trivia" and claim["rule"]=="java.comment.v1"
        elif not node["named"]: assert claim["role"]=="token"
        elif node["kind"]=="method_declaration": assert claim["role"]=="declaration"
        elif node["kind"]=="marker_annotation": assert claim["role"]=="annotation"
        elif node["kind"]=="method_invocation": assert claim["role"]=="invocation"
        elif node["kind"]=="if_statement": assert claim["role"]=="control"
        if not node["children"]: leaves.append((node["start"],node["end"]))
        counts[claim["role"]]+=1;rules[claim["rule"]]+=1
    last=0;covered=0
    for a,b in leaves:
        assert a>=last and raw[last:a].strip(b" \t\n\r\f")==b""
        assert 0<=a<=b<=len(raw)
        raw[a:b].decode("utf-8")
        covered+=b-a;last=b
    assert raw[last:].strip(b" \t\n\r\f")==b""
    assert covered==fp["leaf_bytes"]
    return {"source_sha256":fp["sha256"],"nodes":len(f["nodes"]),"covered_bytes":covered,
            "whitespace_bytes":fp["whitespace_bytes"],"claims_by_role":dict(counts),
            "claims_by_rule":dict(rules),"messages":cert["messages"]}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--certifier",required=True,type=pathlib.Path)
    p.add_argument("--parser",required=True,type=pathlib.Path)
    p.add_argument("--guard",required=True,type=pathlib.Path)
    p.add_argument("--key",required=True,type=pathlib.Path)
    p.add_argument("--report",required=True,type=pathlib.Path)
    a=p.parse_args()
    g=a.guard.read_bytes().decode("utf-8");k=a.key.read_bytes().decode("utf-8")
    positives={
        "actual_guard": (payload(g),["Autoport fixture"]),
        "plain_empty_message": (payload(g.replace('"Autoport fixture"','""')),[""]),
        "renamed_type_package_lambda": (payload(g.replace("package demo;","package p.deep;").replace("class Main ","class Example ").replace("client ->","game ->").replace("client.player","game.player"),"src/main/java/p/deep/Example.java"),["Autoport fixture"]),
        "comments_and_crlf": (payload(("/* leading é 雪 */\n"+g.replace("package demo;","package /* note */ demo;").replace("client.player == null","client /*go*/ . player == null")+"\n// tail\n").replace("\n","\r\n")),["Autoport fixture"]),
        "multiple_messages": (payload(g.replace('client.player.sendSystemMessage(Component.literal("Autoport fixture"));','client.player.sendSystemMessage(Component.literal("first")); client.player.sendSystemMessage(Component.literal("second"));')),["first","second"]),
        "import_order": (payload(g.replace("import net.minecraft.network.chat.Component;\n","").replace("import net.fabricmc.api.ClientModInitializer;","import net.minecraft.network.chat.Component;\nimport net.fabricmc.api.ClientModInitializer;")),["Autoport fixture"]),
        "sixteen_messages": (payload(g.replace('client.player.sendSystemMessage(Component.literal("Autoport fixture"));', " ".join(f'client.player.sendSystemMessage(Component.literal("n{i}"));' for i in range(16)))),[f"n{i}" for i in range(16)]),
    }
    # Mirror the independent effects/QA team's negative cases, plus escaped
    # preprocessing, source-binding and profile boundaries unique to this gate.
    bad={
        'unused_import':payload(g.replace('import net.minecraft.network.chat.Component;', 'import net.minecraft.network.chat.Component;\nimport java.util.UUID;')),
        'extra_annotation':payload(g.replace('public final class Main','@Deprecated\npublic final class Main')),
        'additional_method':payload(g.replace('    @Override','    public void extra() { System.out.println("unported"); }\n    @Override')),
        'static_initializer':payload(g.replace('    @Override','    static { System.out.println("unported"); }\n    @Override')),
        'instance_initializer':payload(g.replace('    @Override','    { System.out.println("unported"); }\n    @Override')),
        'extra_field':payload(g.replace('    @Override','    private int count=7;\n    @Override')),
        'constructor':payload(g.replace('    @Override','    public Main() { System.out.println("unported"); }\n    @Override')),
        'initializer_side_effect':payload(g.replace('        ClientTickEvents.END_CLIENT_TICK','        System.out.println("unported");\n        ClientTickEvents.END_CLIENT_TICK')),
        'initializer_after_registration':payload(g.replace('        });','        });\n        System.out.println("unported");')),
        'extra_type':payload(g+'class Hidden { static { System.out.println("unported"); } }\n'),
        'nested_type':payload(g.replace('    @Override','    static class Hidden { private static int x=7; }\n    @Override')),
        'extra_source_file':payload(g)+[{'path':'src/main/java/demo/Hidden.java','text':'package demo; class Hidden { static { System.out.println("unported"); } }'}],
        'unmapped_callback_effect':payload(g.replace('            client.player.sendSystemMessage','            System.out.println("unported");\n            client.player.sendSystemMessage')),
        'overflow_expression':payload(g.replace('            client.player.sendSystemMessage(Component.literal("Autoport fixture"));','            int n=2147483647; n++;\n            if (n < 0) client.player.sendSystemMessage(Component.literal("wrapped"));')),
        'unreviewed_static_import':payload(g.replace('import net.minecraft.network.chat.Component;','import net.minecraft.network.chat.Component;\nimport static java.lang.System.out;')),
        'unreviewed_extra_key_init':payload(k.replace('        KeyBindingHelper.registerKeyBinding(OPEN);','        KeyBindingHelper.registerKeyBinding(OPEN);\n        KeyBindingHelper.registerKeyBinding(OPEN);')),
        'extra_interface':payload(g.replace('implements ClientModInitializer','implements ClientModInitializer, Runnable').replace('    @Override','    public void run() {}\n    @Override')),
        'wrong_import_owner':payload(g.replace('net.minecraft.network.chat.Component','other.Component')),
        'malformed_tree':payload(g.replace('public void onInitializeClient() {','public void onInitializeClient( {')),
        'key_profile_not_yet_admitted':payload(k),
        'source_path_mismatch':payload(g,"src/main/java/other/Main.java"),
        'duplicate_source':payload(g)*2,
        'wrong_guard_operator':payload(g.replace('== null','!= null')),
        'guard_extra_condition':payload(g.replace('== null','== null || true')),
        'guard_else':payload(g.replace('return;','return; else System.out.println("extra");')),
        'other_chat_api':payload(g.replace('sendSystemMessage','sendChatMessage')),
        'other_component_api':payload(g.replace('Component.literal','Component.translatable')),
        'lambda_shadow':payload(g.replace('client ->','Component ->').replace('client.player','Component.player')),
        'class_shadow':payload(g.replace('class Main ','class Component '),"src/main/java/demo/Component.java"),
        'escape_in_comment':payload(g.replace('package demo;','package demo; /* \\u000a */')),
        'escaped_literal':payload(g.replace('Autoport fixture','x\\ny')),
        'nonascii_literal':payload(g.replace('Autoport fixture','雪')),
        'literal_too_long':payload(g.replace('Autoport fixture','a'*257)),
        'too_many_messages': payload(g.replace('client.player.sendSystemMessage(Component.literal("Autoport fixture"));', 'client.player.sendSystemMessage(Component.literal("x"));'*17)),
        'no_messages':payload(g.replace('client.player.sendSystemMessage(Component.literal("Autoport fixture"));','')),
        'unknown_trailing_bytes':payload(g+'\x00'),
        'duplicate_import':payload(g.replace('import net.minecraft.network.chat.Component;','import net.fabricmc.api.ClientModInitializer;')),
        'extra_parameter':payload(g.replace('onInitializeClient()','onInitializeClient(int i)')),
        'extra_method_type_parameter':payload(g.replace('public void onInitializeClient','public <T> void onInitializeClient')),
        'throws_clause':payload(g.replace('onInitializeClient() {','onInitializeClient() throws Exception {')),
    }
    result={"scope":"native AST whole-source guarded Fabric literal-chat source gate; no bytecode, metadata, source acquisition, SDK or game-runtime admission claim","accepted":[],"rejected":[]}
    for label,(files,messages) in positives.items():
        cert=json.loads(call(a.certifier,files).stdout);ast=json.loads(call(a.parser,files).stdout)
        assert cert["messages"]==messages
        assert call(a.certifier,files).stdout==json.dumps(cert,ensure_ascii=False,separators=(",",":")).encode()+b"\n"
        result["accepted"].append({"case":label,**check_positive(cert,ast,files)})
    for label,files in bad.items():
        r=call(a.certifier,files,want=False)
        assert r.returncode==1 and not r.stdout,(label,r.returncode,r.stdout[:200],r.stderr)
        failure=json.loads(r.stderr)
        assert failure["message"] and "start" in failure and "end" in failure
        result["rejected"].append({"case":label,"diagnostic":failure})
    result["accepted_count"]=len(result["accepted"]);result["rejected_count"]=len(result["rejected"])
    a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"accepted":result["accepted_count"],"rejected":result["rejected_count"],"actual_guard":result["accepted"][0]},indent=2))
if __name__=="__main__":main()
