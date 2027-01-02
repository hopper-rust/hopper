#!/usr/bin/env python3
"""Independent official key-click AST source certificate QA."""
import argparse, json, pathlib
from adversarial import call,check_positive,payload

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--certifier",required=True,type=pathlib.Path)
    p.add_argument("--parser",required=True,type=pathlib.Path)
    p.add_argument("--guard",required=True,type=pathlib.Path)
    p.add_argument("--key",required=True,type=pathlib.Path)
    p.add_argument("--old-key",required=True,type=pathlib.Path)
    p.add_argument("--glfw-key",required=True,type=pathlib.Path,help="superseded corrected-name but GLFW-based source")
    p.add_argument("--report",required=True,type=pathlib.Path)
    p.add_argument("--fixture-label",default="authored corrected official API source shape; no JVM claim")
    p.add_argument("--multi",type=pathlib.Path,help="optional canonical multi-message Java QA source")
    p.add_argument("--multi-report",type=pathlib.Path,help="write independent multi-message source report")
    a=p.parse_args()
    s=a.key.read_bytes().decode("utf-8")
    g=a.guard.read_bytes().decode("utf-8")
    old=a.old_key.read_bytes().decode("utf-8")
    glfw=a.glfw_key.read_bytes().decode("utf-8")
    # The current official API spelling is required; do not silently rewrite
    # an old fixture in this proof runner.
    assert "keymapping.v1.KeyMappingHelper" in s and "KeyMappingHelper.registerKeyMapping" in s and "Type.KEYBOARD" in s and "InputConstants.KEY_O" in s and "GLFW" not in s
    accepted={
        "official_key_shape":(payload(s),"OPEN","key.autoport_fixture.open","open",18,["Autoport key"]),
        "key_a":(payload(s.replace("KEY_O","KEY_A")),"OPEN","key.autoport_fixture.open","open",4,["Autoport key"]),
        "key_z":(payload(s.replace("KEY_O","KEY_Z")),"OPEN","key.autoport_fixture.open","open",29,["Autoport key"]),
        "renamed_field_lang_action":(payload(s.replace("OPEN","TOGGLE").replace("key.autoport_fixture.open","key.demo.toggle_now")),"TOGGLE","key.demo.toggle_now","toggle_now",18,["Autoport key"]),
        "multiple_literal_messages":(payload(s.replace('client.player.sendSystemMessage(Component.literal("Autoport key"));','client.player.sendSystemMessage(Component.literal("first")); client.player.sendSystemMessage(Component.literal("second"));')),"OPEN","key.autoport_fixture.open","open",18,["first","second"]),
        "comments_and_crlf":(payload(("/* note */\n"+s.replace("OPEN.consumeClick()","OPEN /* loop */ .consumeClick()")+"\n// end\n").replace("\n","\r\n")),"OPEN","key.autoport_fixture.open","open",18,["Autoport key"]),
    }
    bad={
        "legacy_fixture":payload(old),
        "superseded_modern_glfw_fixture":payload(glfw),
        "glfw_receiver_without_import":payload(s.replace("InputConstants.KEY_O","GLFW.GLFW_KEY_O")),
        "guard_profile_only":payload(g),
        "wrong_import_owner":payload(s.replace("net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper","other.KeyMappingHelper")),
        "legacy_register_name":payload(s.replace(".registerKeyMapping(",".registerKeyBinding(")),
        "legacy_input_type":payload(s.replace("Type.KEYBOARD","Type.KEYSYM")),
        "wrong_input_type":payload(s.replace("Type.KEYBOARD","Type.MOUSE")),
        "non_letter_sdl_key":payload(s.replace("KEY_O","KEY_SPACE")),
        "numeric_sdl_key":payload(s.replace("KEY_O","KEY_1")),
        "literal_key_code":payload(s.replace("InputConstants.KEY_O","18")),
        "wrong_category":payload(s.replace("Category.MISC","Category.MOVEMENT")),
        "legacy_string_category":payload(s.replace("KeyMapping.Category.MISC",'"misc"')),
        "wrong_language_prefix":payload(s.replace("key.autoport_fixture.open","bind.autoport_fixture.open")),
        "wrong_language_parts":payload(s.replace("key.autoport_fixture.open","key.autoport_fixture.open.more")),
        "uppercase_language_action":payload(s.replace("key.autoport_fixture.open","key.autoport_fixture.Open")),
        "symbol_language_action":payload(s.replace("key.autoport_fixture.open","key.autoport_fixture.open-now")),
        "empty_language_action":payload(s.replace("key.autoport_fixture.open","key.autoport_fixture.")),
        "empty_mod_id":payload(s.replace("key.autoport_fixture.open","key..open")),
        "non_final_field":payload(s.replace("private static final","private static")),
        "non_static_field":payload(s.replace("private static final","private final")),
        "wrong_field_type":payload(s.replace("final KeyMapping OPEN","final Object OPEN")),
        "extra_field":payload(s.replace("@Override","private static int n=7; @Override")),
        "extra_field_declarator":payload(s.replace("KeyMapping.Category.MISC);","KeyMapping.Category.MISC), OTHER = null;")),
        "mismatched_registration":payload(s.replace("registerKeyMapping(OPEN)","registerKeyMapping(OTHER)")),
        "duplicate_registration":payload(s.replace("KeyMappingHelper.registerKeyMapping(OPEN);","KeyMappingHelper.registerKeyMapping(OPEN); KeyMappingHelper.registerKeyMapping(OPEN);")),
        "missing_registration":payload(s.replace("KeyMappingHelper.registerKeyMapping(OPEN);","")),
        "registration_wrong_order":payload(s.replace("KeyMappingHelper.registerKeyMapping(OPEN);","").replace("        });","        }); KeyMappingHelper.registerKeyMapping(OPEN);")),
        "wrong_use_field":payload(s.replace("OPEN.consumeClick()","OTHER.consumeClick()")),
        "wrong_click_method":payload(s.replace("consumeClick()","isDown()")),
        "click_with_argument":payload(s.replace("consumeClick()","consumeClick(1)")),
        "if_instead_of_while":payload(s.replace("while (OPEN.consumeClick())","if (OPEN.consumeClick())")),
        "no_guard":payload(s.replace("if (client.player == null) return;","")),
        "wrong_guard":payload(s.replace("== null","!= null")),
        "extra_callback":payload(s.replace("while (OPEN.consumeClick()) {","while (OPEN.consumeClick()) { System.out.println(1);")),
        "extra_statement_after_loop":payload(s.replace("        });","        client.player.sendSystemMessage(Component.literal(\"extra\")); });")),
        "no_loop_body":payload(s.replace('client.player.sendSystemMessage(Component.literal("Autoport key"));','')),
        "extra_method":payload(s.replace("@Override","void x(){} @Override")),
        "extra_class":payload(s+" class Hidden {}"),
        "extra_source":payload(s)+payload("package demo; class Hidden {}","src/main/java/demo/Hidden.java"),
        "malformed":payload(s.replace("while (OPEN.consumeClick()) {","while (OPEN.consumeClick() {")),
        "field_api_shadow":payload(s.replace("OPEN","Component")),
        "lambda_field_shadow":payload(s.replace("client ->","OPEN ->").replace("client.player","OPEN.player")),
        "lambda_api_shadow":payload(s.replace("client ->","GLFW ->").replace("client.player","GLFW.player")),
        "message_escape":payload(s.replace("Autoport key","a\\nb")),
        "wrong_source_path":payload(s,"src/main/java/other/Main.java"),
    }
    result={"scope":"official Fabric key AST source certificate only; independent JVM and SDK proof required","source_fixture":a.fixture_label,"accepted":[],"rejected":[]}
    for label,(files,field,lang,key_id,code,messages) in accepted.items():
        cert=json.loads(call(a.certifier,files).stdout)
        ast=json.loads(call(a.parser,files).stdout)
        proof=check_positive(cert,ast,files)
        assert cert["coverage"]["profile"]=="fabric.guarded-key-click-literal-chat.v1"
        assert cert["messages"]==messages
        assert cert["key"]==dict(field_name=field,lang_key=lang,key_id=key_id,sdl_scancode=code,default_key=f"key.keyboard.{chr(code-4+97)}",category="MISC")
        assert call(a.certifier,files).stdout==json.dumps(cert,ensure_ascii=False,separators=(",",":")).encode()+b"\n"
        result["accepted"].append({"case":label,"key":cert["key"],**proof})
    for label,files in bad.items():
        r=call(a.certifier,files,want=False)
        assert r.returncode==1 and not r.stdout,(label,r.returncode,r.stdout[:100],r.stderr)
        error=json.loads(r.stderr)
        assert error["message"]
        result["rejected"].append({"case":label,"diagnostic":error})
    if a.multi:
        files=payload(a.multi.read_bytes().decode("utf-8"))
        cert=json.loads(call(a.certifier,files).stdout)
        ast=json.loads(call(a.parser,files).stdout)
        proof=check_positive(cert,ast,files)
        assert cert["messages"]==["Autoport key","Second line","Third line"]
        assert cert["key"]==result["accepted"][0]["key"]
        assert a.multi_report
        a.multi_report.write_text(json.dumps({
            "source_fixture":"Canonical modern API QA wave2 source-inputs/key-multi/Main.java; source AST only",
            "key":cert["key"],**proof},ensure_ascii=False,indent=2)+"\n")
    result["accepted_count"]=len(result["accepted"]);result["rejected_count"]=len(result["rejected"])
    a.report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"accepted":result["accepted_count"],"rejected":result["rejected_count"],"official_key":result["accepted"][0]},indent=2))
if __name__=="__main__":main()
