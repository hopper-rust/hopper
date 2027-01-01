"""Structurally valid synthetic JVM fixture; never executed in Minecraft."""
import json,struct,zipfile
from pathlib import Path
u2=lambda n:struct.pack(">H",n)
u4=lambda n:struct.pack(">I",n)

CLIENT="net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents"
SERVER="net/fabricmc/fabric/api/event/lifecycle/v1/ServerTickEvents"
HUD="net/fabricmc/fabric/api/client/rendering/v1/HudRenderCallback"
def cls(refs):
    # Java 21 classfile with public static init() referencing the Fabric event
    # field, invoking no game code. Valid constant pool, Code attribute and stack.
    pool=[]
    def add(v):pool.append(v);return len(pool)
    def txt(s):
        b=s.encode();return add(b"\x01"+u2(len(b))+b)
    def clazz(s):return add(b"\x07"+u2(txt(s)))
    self=clazz("qa/Main");parent=clazz("java/lang/Object")
    field_refs=[]
    for owner,member in refs:
        cls_owner=clazz(owner)
        nt=add(b"\x0c"+u2(txt(member))+u2(txt("Ljava/lang/Object;")))
        field_refs.append(add(b"\x09"+u2(cls_owner)+u2(nt)))
    init=txt("initialize");desc=txt("()V");code_name=txt("Code")
    body=b"".join(b"\xb2"+u2(field)+b"\x57" for field in field_refs)+b"\xb1"
    code=u2(1)+u2(0)+u4(len(body))+body+u2(0)+u2(0)
    method=u2(0x0009)+u2(init)+u2(desc)+u2(1)+u2(code_name)+u4(len(code))+code
    return bytes.fromhex("cafebabe00000041")+u2(len(pool)+1)+b"".join(pool)+u2(33)+u2(self)+u2(parent)+u2(0)+u2(0)+u2(1)+method+u2(0)

def jar(path,member="END_CLIENT_TICK",server=False,resources=False,refs=None,lang=None):
    metadata={"id":"small","name":"Small Mod","version":"1","license":"MIT","environment":"server" if server else "client","entrypoints":{"server" if server else "client":["qa.Main"]}}
    with zipfile.ZipFile(path,"w",compression=zipfile.ZIP_STORED) as z:
        z.writestr("fabric.mod.json",json.dumps(metadata))
        z.writestr("qa/Main.class",cls(refs or [(CLIENT,member)]))
        if resources:z.writestr("data/small/tags/item/unsupported.json","{}")
        if lang is not None:z.writestr("assets/small/lang/en_us.json",json.dumps(lang))

if __name__=="__main__":
    import sys
    if len(sys.argv) not in (2,3):raise SystemExit("usage: code_fixture.py OUTPUT.jar [flow-keys]")
    if len(sys.argv)==3:
        if sys.argv[2]!="flow-keys":raise SystemExit("unknown fixture mode")
        jar(Path(sys.argv[1]),refs=[("net/fabricmc/fabric/api/client/message/v1/ClientReceiveMessageEvents","ALLOW_CHAT"),(CLIENT,"END_CLIENT_TICK")],lang={"key.small.open":"Open","key.other.open":"Other","key.small.open_2":"Reserved"})
    else:jar(Path(sys.argv[1]),refs=[(CLIENT,"START_CLIENT_TICK"),(CLIENT,"END_CLIENT_TICK"),(HUD,"EVENT")])
