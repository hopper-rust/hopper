#!/usr/bin/env python3
"""Verify the new native converter preserves all earlier converter corpus outcomes."""
import argparse,hashlib,importlib.util,json,pathlib,subprocess
p=argparse.ArgumentParser()
for n in ("legacy","native","corpus","upstream","starter","output"):p.add_argument("--"+n,required=True)
a=p.parse_args();root=pathlib.Path(a.corpus);up=pathlib.Path(a.upstream)
def sha(b):return hashlib.sha256(b).hexdigest()
def load(name,start,end):
    s=(root/name).read_text()
    # Only local authored fixture definitions, not their tool execution loops.
    prefix=s[s.index(start):s.index(end,s.index(start))]
    scope={"json":json,"pathlib":pathlib}
    exec(compile(prefix,str(root/name),"exec"),scope)
    return scope
suites=[
 ("own_differential.py","def f(","def run("),
 ("expression_differential.py","TICK=","keys=("),
 ("flow_differential.py","def tick(","def run("),
 ("event_differential.py","def f(","def run("),
 ("config_command_differential.py","def file(","def run("),
 ("state_differential.py","def source(","def proj("),
 ("mixin_differential.py",'imports="""',"def project("),
 ("rich-differential.py","TICK=","keys=("),
 ("hardening_differential.py","def f(","keys=(")
]
spec=importlib.util.spec_from_file_location("event_export",root/"event_library_export.py")
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
official=module.export(up/"library",module.names(up/"core/data/hooks.txt"))
rows=[]
for name,start,end in suites:
    scope=load(name,start,end)
    for case,raw in scope["fixtures"].items():
        mode=None
        if isinstance(raw,tuple):files,mode=raw
        elif isinstance(raw,str):files=[{"path":"Main.java","text":raw}]
        elif isinstance(raw,dict):files=[raw]
        else:files=raw
        request=files
        if name=="event_differential.py":
            maps=official if mode=="real" else scope["custom_maps"] if mode=="custom" else []
            request={"files":files,"event_hooks":maps}
        if name=="hardening_differential.py":
            maps=[{"class":"net.fabricmc.fabric.api.event.player.AttackEntityCallback","member":"EVENT","hook":"attack_entity"}] if mode else []
            request={"files":files,"event_hooks":maps}
        rows.append((name,case,request))
    if name=="own_differential.py":
        for case,(paths,game,loader) in scope["copies"].items():
            rows.append((name,"copy/"+case,{"files":scope["copyfiles"](paths),"game":game,"loader":loader}))
starter=pathlib.Path(a.starter)
rows.append(("original-starters","converted.java",[{"path":"Converted.java","text":starter.read_text()}]))
result=[]
for suite,case,request in rows:
    raw=json.dumps(request).encode()
    old=subprocess.check_output([a.legacy],input=raw)
    new=subprocess.check_output([a.native],input=raw)
    if old!=new:
        o=json.loads(old);n=json.loads(new)
        raise AssertionError((suite,case,{k:(o[k],n[k]) for k in o if o[k]!=n[k]}))
    result.append({"suite":suite,"case":case,"request_sha256":sha(raw),"output_sha256":sha(old),"byte_identical":True})
report={"count":len(result),"all_byte_identical":True,"suites":{s:sum(r["suite"]==s for r in result) for s in sorted({r["suite"] for r in result})},"cases":result}
pathlib.Path(a.output).write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps({k:v for k,v in report.items() if k!="cases"}))
