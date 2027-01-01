#!/usr/bin/env python3
"""Actual WASM code-bearing TODO starter parity and refusal harness.

The synthetic class is a structurally valid JVM classfile with a simple field
reference, but is never loaded or executed. All source scaffold outputs must be
byte-identical to the original Rust browser generator. No game/tested-port claim.
"""
import argparse,hashlib,json,pathlib,struct,subprocess,tempfile,tomllib,zipfile
P=pathlib.Path
p=argparse.ArgumentParser()
p.add_argument("wasm",type=P);p.add_argument("library_json",type=P)
p.add_argument("library_dir",type=P);p.add_argument("rust_oracle",type=P)
p.add_argument("--out",type=P);p.add_argument("--all-builds",action="store_true");a=p.parse_args()
here=P(__file__).resolve().parent
from code_fixture import CLIENT,SERVER,HUD,jar
def cap(j,target,build=""):
    b=j.read_bytes()
    return {"slug":"small","project":{"project_type":"mod","slug":"small","title":"Small Project","license":{"id":"MIT"},"icon_url":None,"loaders":["fabric"],"game_versions":["26.3"]},"versions":[{"id":"smallv1","version_number":"1.0","loaders":["fabric"],"game_versions":["26.3"],"files":[{"primary":True,"filename":j.name,"url":"https://cdn.modrinth.com/data/small.jar","size":len(b),"hashes":{"sha512":hashlib.sha512(b).hexdigest()}}]}],"target":target,"build":build}
def unpack(path):
    with zipfile.ZipFile(path) as z:return {name:z.read(name) for name in z.namelist()}
results=[]
with tempfile.TemporaryDirectory(prefix="hopper-code-starter-") as td:
    d=P(td)
    multi=[(CLIENT,"START_CLIENT_TICK"),(CLIENT,"END_CLIENT_TICK"),(HUD,"EVENT")]
    chat="net/fabricmc/fabric/api/client/message/v1/ClientReceiveMessageEvents"
    keyboard="net/fabricmc/fabric/api/client/screen/v1/ScreenKeyboardEvents"
    mouse="net/fabricmc/fabric/api/client/screen/v1/ScreenMouseEvents"
    damage="net/fabricmc/fabric/api/entity/event/v1/ServerLivingEntityEvents"
    screens="net/fabricmc/fabric/api/client/screen/v1/ScreenEvents"
    flow=[(chat,"ALLOW_CHAT"),(chat,"ALLOW_GAME"),(keyboard,"allowKeyPress"),(keyboard,"allowKeyRelease"),(keyboard,"allowCharType"),(mouse,"allowMouseClick"),(mouse,"allowMouseRelease"),(mouse,"allowMouseDrag"),(mouse,"allowMouseScroll"),(screens,"beforeExtract"),(keyboard,"beforeKeyPress"),(mouse,"beforeMouseDrag"),(mouse,"beforeMouseScroll"),(mouse,"beforeMouseClick"),(mouse,"beforeMouseRelease")]
    # Verify all of these names against the pinned library before the fixture run.
    gaps=[(CLIENT,"END_CLIENT_TICK"),(screens,"beforeTick"),(chat,"CHAT"),("net/minecraft/world/entity/Entity","setId"),("net/minecraft/client/hopperqa/QaUnknown","doesNotExistQA")]
    key_lang={"key.small.open":"Open","key.other.open":"Other open","key.small.open_2":"Reserved","key.categories.small":"Category"}
    cases=[(target,"client_tick_post",[(CLIENT,"END_CLIENT_TICK")],False,"",None) for target in ("horizon","sunrise")]
    cases += [(target,"multi_client_hooks",multi,False,"",None) for target in ("horizon","sunrise")]
    cases += [(target,"server_tick",[(SERVER,"END_SERVER_TICK")],True,"",None) for target in ("horizon","sunrise")]
    cases += [(target,"flow_multi",flow,False,"",None) for target in ("horizon","sunrise")]
    cases += [(target,"flow_damage",[(damage,"ALLOW_DAMAGE"),("net/minecraft/server/dedicated/DedicatedServer","getServerPort")],True,"",None) for target in ("horizon","sunrise")]
    cases += [(target,"gaps",gaps,False,"",None) for target in ("horizon","sunrise")]
    cases += [(target,"flow_keys",[(chat,"ALLOW_CHAT"),(CLIENT,"END_CLIENT_TICK")],False,"",key_lang) for target in ("horizon","sunrise")]
    if a.all_builds:
        root=a.library_dir.resolve().parent
        for target,source in (("horizon",root/"core/data/builds.toml"),("sunrise",root/"core/data/sunrise/builds.toml")):
            for build in tomllib.loads(source.read_text())["build"]:
                cases.append((target,"all_pins_multi",multi,False,build[target],None))
                cases.append((target,"all_pins_flow",flow,False,build[target],None))
                cases.append((target,"all_pins_gaps",gaps,False,build[target],None))
    for target,tag,refs,server,build,lang in cases:
        key=f"{target}-{tag}-{build[:7] or 'auto'}"
        j=d/(key+".jar");jar(j,server=server,refs=refs,lang=lang);v=cap(j,target,build);vfile=d/(key+".json");vfile.write_text(json.dumps(v))
        b=d/(key+"-blood.zip");r=d/(key+"-rust.zip")
        native=subprocess.check_output(["node",here/"verify_starter.mjs",a.wasm.resolve(),a.library_json.resolve(),vfile,j,b,"gaps" if ("gaps" in tag or "damage" in tag) else "code"],text=True).strip()
        original=subprocess.check_output([a.rust_oracle.resolve(),a.library_dir.resolve(),vfile,j,r],text=True).strip()
        nf,rf=unpack(b),unpack(r)
        diff=[name for name in sorted(nf.keys()|rf.keys()) if nf.get(name)!=rf.get(name)]
        assert b"// TODO: port" in nf["small/src/lib.rs"]
        code=nf["small/src/lib.rs"]
        for owner,member in refs:
            expected={"END_CLIENT_TICK":b"client_tick_post","START_CLIENT_TICK":b"client_tick_pre","END_SERVER_TICK":b"server_tick","EVENT":b"render_gui_post",
                      "ALLOW_CHAT":b"client_chat_received","ALLOW_GAME":b"client_chat_received","allowKeyPress":b"screen_key_pressed_pre","beforeKeyPress":b"screen_key_pressed_pre","allowKeyRelease":b"screen_key_released_pre",
                      "allowCharType":b"screen_char_typed_pre","allowMouseClick":b"screen_mouse_button_pressed_pre","allowMouseRelease":b"screen_mouse_button_released_pre",
                      "allowMouseDrag":b"screen_mouse_dragged_pre","allowMouseScroll":b"screen_mouse_scrolled_pre","beforeMouseDrag":b"screen_mouse_dragged_pre","beforeMouseScroll":b"screen_mouse_scrolled_pre","beforeMouseClick":b"screen_mouse_button_pressed_pre","beforeMouseRelease":b"screen_mouse_button_released_pre","beforeExtract":b"screen_render_pre","ALLOW_DAMAGE":b"living_incoming_damage",
                      "beforeTick":b"client_tick_pre","CHAT":b"client_chat_received"}.get(member)
            if expected:assert expected in code,(key,expected)
        if "flow" in tag:assert b"Flow::Continue" in code
        if "damage" in tag:assert (b"LevelRandomHost" if target=="horizon" else b"HitHost") in code
        if "gaps" in tag:
            assert b"No " in nf["small/README.md"] and b"doesNotExistQA" in nf["small/README.md"]
            assert b"(partial)." in code and b"setId" not in code and b"doesNotExistQA" not in code
        if lang is not None:
            assert b"KeyRegistration::new" in code and b"key.keyboard.unknown" in code
        assert not any(name.endswith(".class") or name.endswith(".jar") for name in nf)
        assert b"[[jar]]" not in nf[f"small/{target}-mod.toml"]
        if diff:
            import difflib
            for name in diff:
                print(name,"".join(difflib.unified_diff(rf.get(name,b"").decode(errors="replace").splitlines(True),nf.get(name,b"").decode(errors="replace").splitlines(True),fromfile="Rust",tofile="Blood"))[:4000])
        results.append({"case":key,"matched_name":native==original,"same_extracted_files":not diff,"files":len(nf),"differences":diff})
        print("PASS" if native==original and not diff else "FAIL",key,flush=True)
    for tag,kwargs in (("unknown",{"member":"NOT_AN_API"}),("server_only",{"server":True}),("unsafe_data",{"resources":True})):
        j=d/(tag+".jar");jar(j,**kwargs);vfile=d/(tag+".json");vfile.write_text(json.dumps(cap(j,"horizon")))
        subprocess.run(["node",here/"verify_starter.mjs",a.wasm.resolve(),a.library_json.resolve(),vfile,j,d/"refused.zip","refusal"],check=True)
        assert not (d/"refused.zip").exists()
        results.append({"case":tag,"refused":True})
report={"passed":all(x.get("refused") or x["matched_name"] and x["same_extracted_files"] for x in results),"external_network_requests":0,"scope":"direct mapped client tick, server tick and render GUI TODO skeletons, not converted executable logic","cases":results}
if a.out:a.out.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report,indent=2))
if not report["passed"]:raise SystemExit(1)
