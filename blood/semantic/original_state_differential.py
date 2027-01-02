#!/usr/bin/env python3
"""Actual original Rust State/Ready/Written source-site differential."""
import argparse,hashlib,json,pathlib,subprocess
p=argparse.ArgumentParser()
for n in ("blood","rust","ast","output"):p.add_argument("--"+n,required=True)
a=p.parse_args()
def run(bin,x):return json.loads(subprocess.check_output([str(bin)],input=json.dumps(x).encode()))
def at(file,byte):return {"file":file,"byte":byte}
def rng(file,start,end):return {"file":file,"start":start,"end":end}
def item(k,o,i):return {"kind":k,"owner":o,"index":i}
def length(c,k,u):return {"converted":c,"kept":k,"used":u}
written_cases=[]
for name,initial,ops in [
 ("split-add-cut",{"converted":[at(0,1),at(1,2)],"kept":[rng(0,1,5)],"used":[item(0,0,2),item(1,3,4)],"listeners":[at(2,3)],"given":[at(1,2)]},[
 {"op":"len"},{"op":"split","checkpoint":length(1,0,1)},{"op":"add","other":{"converted":[at(1,2)],"kept":[rng(0,1,5)],"used":[item(1,3,4)]}},{"op":"cut","checkpoint":length(9,9,9)},{"op":"cut","checkpoint":length(0,0,0)},{"op":"add","other":{"converted":[at(2,3)],"listeners":[at(0,1)],"given":[at(0,1),at(2,3)]}}]),
 ("duplicate-suffix",{"converted":[at(2,7),at(2,7),at(0,5)],"used":[item(1,1,2),item(1,1,2)],"listeners":[at(9,4)]},[{"op":"split","checkpoint":length(1,0,1)},{"op":"add","other":{"converted":[at(2,7),at(0,5)],"used":[item(1,1,2)],"listeners":[at(9,4)]}},{"op":"len"}]),
 ("empty",{},[{"op":"split","checkpoint":length(0,0,0)},{"op":"cut","checkpoint":length(100,100,100)},{"op":"add","other":{"given":[at(1,2)]}},{"op":"len"}])
]:
    req={"mode":"written-state","written":initial,"actions":ops}
    x=run(a.blood,req);y=run(a.rust,req);assert x==y,(name,x,y)
    written_cases.append({"name":name,"request":req,"blood":x,"rust":y})
imp='package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; '
def main(body,path="Main.java"):return [{"path":path,"text":imp+" public final class Main {"+body+"}"}]
base="private static int ticks=0; static int read(){return ticks;} static void write(){ticks++;}"
reg="void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{if(read()>0)write();});}"
cases=[]
def add(name,files,retained,field_names,used,converted=(),kept=(),listener=True,given=True,vars=None,prev=None,round=0,project=True,shared=(),has_shared=()):
    cases.append(dict(name=name,files=files,retained=retained,field_names=field_names,used=used,converted=converted,kept=kept,listener=listener,given=given,vars=vars,prev=prev or [],round=round,project=project,shared=shared,has_shared=has_shared))
add("retained_all_calls",main(base+reg),["read","write"],["ticks"],["read"],["read()","write()"])
add("retained_missing_call",main(base+reg),["read","write"],["ticks"],["read"],["read()"])
add("kept_call_wins",main(base+reg),["read","write"],["ticks"],["read"],["read()","write()"],["write()"])
add("retained_method_range_wins",main(base+reg),["read","write"],["ticks"],["read"],["read()","write()"],["ticks++"])
add("unused_writer",main(base+"void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{if(read()>0)return;});}"),["read","write"],["ticks"],["read"],["read()"])
add("outside_writer",main(base+reg+"void outside(){write();}"),["read","write"],["ticks"],["read"],["read()","write()"])
add("recursive_writer",main("private static int ticks;static int read(){return ticks;}static void write(){ticks++;write();}"),["read","write"],["ticks"],["read"],[],listener=False)
add("direct_listener_state",main("private static int ticks;void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{ticks++;});}"),[],[],[],["ticks++"],vars=["ticks"],project=False)
add("direct_listener_kept",main("private static int ticks;void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{ticks++;});}"),[],[],[],["ticks++"],["ticks++"],vars=["ticks"],project=False)
add("method_reference_given",main("private static int ticks;static void tick(Minecraft c){ticks++;}void init(){ClientTickEvents.END_CLIENT_TICK.register(Main::tick);}"),[],[],[],["ticks++"],vars=["ticks"],project=False)
add("method_reference_without_given",main("private static int ticks;static void tick(Minecraft c){ticks++;}void init(){ClientTickEvents.END_CLIENT_TICK.register(Main::tick);}"),[],[],[],["ticks++"],vars=["ticks"],project=False,given=False)
add("two_fields_one_stale",main("private static int a,b;static int read(){return a+b;}static void writeA(){a++;}static void writeB(){b++;}void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{if(read()>0)writeA();});}"),["read","writeA","writeB"],["a","b"],["read"],["read()","writeA()"])
add("round_no_new_stale",main("private static int a,b;static int read(){return a+b;}static void writeA(){a++;}static void writeB(){b++;}void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{if(read()>0)writeA();});}"),["read","writeA","writeB"],["a","b"],["read"],["read()","writeA()"],vars=[],prev=["b"],round=3)
add("max_round_reset",main("private static int a,b;void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{a++;});}void outside(){b++;}"),[],[],[],["a++"],vars=["a","b"],round=7,project=False)
add("cross_file_outside",main(base.replace("static void write","public static void write")+reg)+[{"path":"Other.java","text":"package demo; class Other {void f(){Main.write();}}"}],["read","write"],["ticks"],["read"],["read()","write()"])
add("unrelated_static_name",main(base+reg)+[{"path":"Other.java","text":"package demo; class Other {void f(){unknown.write();}}"}],["read","write"],["ticks"],["read"],["read()","write()"])
add("override_not_listener",main("private static int ticks;@Override public void run(){ticks++;}"),["run"],["ticks"],["ticks"],["ticks++"],vars=["ticks"],listener=False)
add("local_shadow_same_file",main("private static int ticks;void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{int ticks=1;ticks++;});}"),[],[],[],["ticks++"],vars=["ticks"],project=False)
add("list_sites",main("static java.util.List<Integer> values=new java.util.ArrayList<>();static int read(){return values.size();}static void write(){values.add(1);}void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{read();write();});}"),[],["values"],[],["read()","write()"],vars=[],project=False,shared=["values"])
add("array_sites",main("static int[] values={1,2};static int read(){return values.length;}static void write(){values[0]++;}"),[],["values"],[],[],vars=[],listener=False,project=False,shared=["values"])
add("nested_shared_sites",main("static java.util.List<java.util.List<Integer>> values=new java.util.ArrayList<>();static int read(){return values.size();}static void write(){values.clear();}"),[],["values"],[],[],vars=[],listener=False,project=False,shared=["values"],has_shared=["values"])
add("dependency_cycle",main(base+reg),["read","write"],["ticks"],["read"],["read()","write()"],project=True)
rows=[]
for case in cases:
    fs=case["files"];graph=run(a.blood,fs);ast=run(a.ast,fs)["files"]
    classes=graph["classes"];fields=graph["fields"];methods=graph["methods"]
    def mid(name):return next(m["id"] for m in methods if m["name"]==name)
    def fid(name):return next(f["id"] for f in fields if f["name"]==name)
    def text(i,j):
        n=ast[i]["nodes"][j];return ast[i]["text"].encode()[n["start"]:n["end"]].decode()
    def nodes_of(kind=None,text_value=None):
        for i,f in enumerate(ast):
            for j,n in enumerate(f["nodes"]):
                if (kind is None or n["kind"]==kind) and (text_value is None or text(i,j)==text_value):yield i,j,n
    def sites_for(texts):
        out=[]
        for wanted in texts:
            # Only first relevant source node; the outside same spelling is
            # intentionally left unconverted in cross/outside fixtures.
            for i,j,n in nodes_of(text_value=wanted):
                if n["kind"] in ("method_invocation","assignment_expression","update_expression"):
                    out.append(at(i,n["start"]));break
            else:raise AssertionError((case["name"],wanted))
        return out
    converted=sites_for(case["converted"]);kept_ranges=[]
    for wanted in case["kept"]:
        i,j,n=next((i,j,n) for i,j,n in nodes_of(text_value=wanted) if n["kind"] in ("method_invocation","assignment_expression","update_expression"))
        kept_ranges.append(rng(i,n["start"],n["end"]))
    listeners=[];given=[]
    if case["listener"]:
        for i,j,n in nodes_of("lambda_expression"):
            b=next(k for k in n["children"] if ast[i]["nodes"][k]["field"]=="body")
            listeners.append(at(i,ast[i]["nodes"][b]["start"]))
            if case["given"]:given.append(at(i,n["start"]))
        for i,j,n in nodes_of("method_reference"):
            # This fixture targets the unique declared static tick method.
            m=next(m for m in methods if m["name"]=="tick");b=m["body"]
            listeners.append(at(b["file"],ast[b["file"]]["nodes"][b["node"]]["start"]))
            if case["given"]:given.append(at(i,n["start"]))
    policies=[{"field_id":fid(n),"shared":n in case["shared"],"has_shared":n in case["has_shared"]} for n in case["field_names"]]
    used=[item(0,0,mid(n)) for n in case["used"] if any(m["name"]==n for m in methods)]
    ready={"written":[],"fields":[],"methods":[]}
    # Nonproject diagnostic with class mutation field sites tests the
    # original kept::may_change independently of other Ready dependencies.
    queries=[{"file":i,"node":j} for i,j,n in nodes_of() if n["kind"] in ("update_expression","assignment_expression","method_invocation","method_reference")]
    vars=[fid(n) for n in (case["field_names"] if case["vars"] is None else case["vars"])]
    prev=[fid(n) for n in case["prev"]]
    req={"mode":"state-pass","files":fs,"written":{"converted":converted,"kept":kept_ranges,"used":used,"listeners":listeners,"given":given},"ready":ready,"variables":vars,"stale":prev,"round":case["round"],"queries":queries,"project_ready":case["project"],"retained_methods":[mid(n) for n in case["retained"]],"retained_fields":policies}
    b=run(a.blood,req)
    for name in case["used"]:
        if not any(m["name"]==name for m in methods):
            field=next(f for f in b["ready"]["fields"] if f["field_id"]==fid(name))
            req["written"]["used"].append(field["item"])
    if req["written"]["used"]!=used or any(not any(m["name"]==n for m in methods) for n in case["used"]):b=run(a.blood,req)
    # Explicit dependency cycle from actual graph-retained items.
    if case["name"]=="dependency_cycle":
        ready=b["ready"]
        read_item=item(0,0,mid("read"));write_item=item(0,0,mid("write"))
        ready["written"][0]["needs"].append(write_item)
        ready["written"][1]["needs"].append(read_item)
        req["ready"]=ready;req["project_ready"]=False;b=run(a.blood,req)
    rust_req=dict(req);rust_req["ready"]=b["ready"]
    rust_req["field_ids"]=[{"id":f["id"],"owner":classes[f["owner"]]["at"],"name":f["name"]} for f in fields]
    rust_req["method_ids"]=[{"id":m["id"],"owner":classes[m["owner"]]["at"],"at":m["at"]} for m in methods]
    r=run(a.rust,rust_req)
    keys=["nodes","needed","changing","method_ranges","stale","round","site_queries","field_queries","field_sites"]
    differences=[k for k in keys if b[k]!=r[k]]
    assert not differences,(case["name"],differences,{k:b[k] for k in differences},{k:r[k] for k in differences})
    print(case["name"],"exact stale",b["stale"])
    rows.append({"name":case["name"],"request":req,"rust_request":rust_req,"ready":b["ready"],"blood":{k:b[k] for k in keys},"rust":r})
# The fixed-point driver consumes independently supplied re-emitted round
# products; compare sequential decisions of literal original Rust stale/check.
first=next(row for row in rows if row["name"]=="two_fields_one_stale")
w1=first["request"]["written"]
w2=json.loads(json.dumps(w1));w2["used"]=[item(0,0,1)]
evidence=[{"written":w1,"ready":first["ready"]},{"written":w2,"ready":first["ready"]}]
req={"mode":"state-fixpoint","files":first["request"]["files"],"variables":[],"evidence":evidence}
blood_fix=run(a.blood,req)
trace=[];variables=[];stale=[];round=0
for e in evidence:
    test=dict(first["rust_request"]);test.update(e);test.update({"variables":variables,"stale":stale,"round":round})
    rust=run(a.rust,test)["round"];trace.append(rust);variables=rust["variables"];stale=rust["stale"];round=rust["round"]
    if rust["converged"]:break
assert blood_fix=={"trace":trace,"variables":variables,"stale":stale,"converged":trace[-1]["converged"]}
assert blood_fix["converged"] and len(trace)==2
missing=run(a.blood,{**req,"evidence":evidence[:1]})
assert not missing["converged"] and len(missing["trace"])==1
fixpoint={"request":req,"blood":blood_fix,"rust_trace":trace,"missing_round_refused_convergence":missing}
print("actual sequential Ready fixpoint exact",len(trace))
report={"summary":{"written_transactions":len(written_cases),"state_graph_cases":len(rows),"exact":len(rows)+len(written_cases)+1,"sequential_fixpoint":1},"native_sha512":hashlib.sha512(pathlib.Path(a.blood).read_bytes()).hexdigest(),"rust_oracle_sha512":hashlib.sha512(pathlib.Path(a.rust).read_bytes()).hexdigest(),"written":written_cases,"state":rows,"fixpoint":fixpoint}
pathlib.Path(a.output).write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(report["summary"]))
