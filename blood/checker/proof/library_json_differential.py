#!/usr/bin/env python3
"""Direct original Library::from_json/load vs Blood, complete fields and class index.

All malformed JSON cases are synthetic; source and proof inputs stay local. The
production Rust and Blood source are unchanged by the disposable oracle build.
"""
import argparse
import copy
import hashlib
import itertools
import json
import re
from pathlib import Path
import shutil
import subprocess
import tempfile

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--repo', type=Path, required=True, help='Blood port repository')
p.add_argument('--upstream', type=Path, required=True, help='Unmodified Rust Hopper checkout')
p.add_argument('--blood', default='blood')
p.add_argument('--cargo', default='cargo')
p.add_argument('--out', type=Path, required=True)
a = p.parse_args()
repo = a.repo.resolve(strict=True)
upstream = a.upstream.resolve(strict=True)
here = Path(__file__).resolve().parent

def run(args, **kwargs):
    result=subprocess.run(list(map(str,args)), capture_output=True, text=True, timeout=500, **kwargs)
    if result.returncode:
        raise RuntimeError(f"{args}: {result.stdout}\n{result.stderr}")
    return result.stdout

with tempfile.TemporaryDirectory(prefix='hopper-library-json-') as temp:
    tmp = Path(temp)
    blood = tmp/'blood'
    blood.mkdir()
    for name in ('checker','metadata','classfile','modrinth'):
        shutil.copytree(repo/'blood'/name,blood/name,ignore=shutil.ignore_patterns('.blood','target','__pycache__'))
    (blood/'workspace.blood').write_text('Workspace { members: ["checker", "metadata", "classfile", "modrinth"], toolchain: "0.0.29" }\n')
    locks = re.findall(r'    LockedDep \{.*?\n    \}', (repo/'blood/package.lock').read_text(), re.S)
    selected = [block for block in locks if re.search(r'name: "(?:toml|zip)"', block)]
    assert len(selected)==2
    (blood/'package.lock').write_text('Lock {\n  deps: [\n'+'\n'.join(selected)+'\n  ]\n}\n')
    shutil.copy2(here/'library_json_probe.blood.in',blood/'checker/probe.blood')
    (blood/'checker/probe_main.blood').write_text('namespace hopper.checker.library_probe\npub fn main()->u8 needs {std.sys.Env,std.sys.Stdio,std.sys.Fs} {hopper.checker.library_probe_main()}\n')
    native = tmp/'blood-library-probe'
    run([a.blood,'build','hopper.checker.library_probe.main','--offline','-o',native],cwd=blood)
    rust = tmp/'rust'
    (rust/'src').mkdir(parents=True)
    (rust/'Cargo.toml').write_text('[package]\nname="library-proof"\nversion="0.1.0"\nedition="2024"\n[workspace]\n[dependencies]\nhopper-core={path='+json.dumps(str(upstream/'core'))+'}\nserde_json="1"\n')
    shutil.copy2(here/'library_json_oracle.rs.in',rust/'src/main.rs')
    run([a.cargo,'build','--offline','--quiet'],cwd=rust)
    oracle = rust/'target/debug/library-proof'
    queries=[];names=[]
    def add(name, value):
        names.append(name);queries.append(json.dumps(value,ensure_ascii=False))
    def raw(name,value):
        names.append(name);queries.append(value)
    f={'loader':'fabric','class':'pkg.Outer$Inner','member':'call','aliases':['pkg.Alias','pkg.Alias#member','pkg.Outer$Child']}
    t={'hook':'h','host':'host','api':'sdk::api','rust':'r','missing':None}
    i={'status':'partial','notes':'Notes 日本語','since_api':'26.3','minor':True,'seen_in':['example']}
    s={'hook':None,'host':None,'api':'sun::api','rust':None,'notes':'sun','status':'direct'}
    fields = {'from': f, 'to': t, 'info': i, 'sunrise': s}
    entry = {'id':'stable', **fields}
    for choices in itertools.product([False,True], repeat=5):
        # Each struct can independently be object/sequence, including the top-level Entry.
        payload=[list(fields[k].values()) if choices[n] else fields[k] for n,k in enumerate(fields)]
        add('forms-'+''.join(map(lambda x:str(int(x)),choices)),[payload if choices[4] else dict(id='stable',**dict(zip(fields,payload)))])
    add('empty',[])
    add('all trailing defaults',[[[f['loader'],f['class'],None],[None]*5,[i['status'],i['notes'],i['since_api']]]])
    for section,data in fields.items():
        for n in range(len(data)+2):
            value=list(data.values())[:n]
            if n>len(data):value+=['extra']
            add('arity-'+section+'-'+str(n),[dict(entry,**{section:value})])
        for key in data:
            candidate=copy.deepcopy(entry);candidate[section][key]=None
            add('null-'+section+'-'+key,[candidate])
            candidate=copy.deepcopy(entry);candidate[section].pop(key)
            add('missing-'+section+'-'+key,[candidate])
    for val in [None,True,0,'str',[],[1],{'x':None}]:
        for section in fields:
            add('invalid-'+section+'-'+repr(val),[dict(entry,**{section:val})])
    for val in [None,True,0,'str',[],[1],{}]:add('entry-'+repr(val),[val])
    for val in [None,True,0,'str',{}]:add('root-'+repr(val),val)
    add('extra unknown fields',[dict(entry,from_=None,extra=[None,{'x':[None]}])])
    add('unknown nested fields',[dict(entry,**{'from':dict(f,future=[None])})])
    add('non-string id',[dict(entry,id=[None])])
    add('duplicate entry IDs',[entry,dict(entry,**{'from':dict(f,**{'class':'other.Duplicate'})})])
    raw('duplicate keys','[{"id":"first","id":"last","from":{"loader":"fabric","class":"first","class":"last"},"to":{},"info":{"status":"direct","notes":"x","since_api":"1"}}]')
    raw('isolated surrogate',json.dumps([entry]).replace('Notes ',r'\uD800'))
    raw('trailing content',json.dumps([entry])+' []')
    raw('trailing comma','[{},]')
    raw('numeric overflow','[1e999]')
    raw('duplicate valid override invalid','[{"id":"a","from":{"loader":"fabric","class":null,"class":"last"},"to":{},"info":{"status":"direct","notes":"x","since_api":"1"}}]')
    cases=tmp/'cases.json';cases.write_text(json.dumps(queries,ensure_ascii=True));left=json.loads(run([oracle,cases]));right=json.loads(run([native,cases]));assert len(left)==len(right)==len(names)
    exact=0;refused=0;diagnostic_differences=[];differences=[]
    for label,x,y in zip(names,left,right):
        if x==y:exact+=1
        elif x.get('ok') is False and y.get('ok') is False:
            refused+=1;diagnostic_differences.append({'case':label,'rust':x['error'],'blood':y['error']})
        else:differences.append({'case':label,'rust':x,'blood':y})
    # Compare the original checked-in mapping corpus from production TOML and JSON paths.
    lib=upstream/'library';rust_load=json.loads(run([oracle,'--load',lib]));blood_load=json.loads(run([native,'--load',lib]));
    if rust_load!=blood_load:differences.append({'case':'full-toml-corpus','rust_entries':len(rust_load.get('entries',[])),'blood_entries':len(blood_load.get('entries',[]))})
    corpus=tmp/'full.json';corpus.write_text(json.dumps([json.dumps(rust_load['entries'],ensure_ascii=False)],ensure_ascii=True))
    rust_json=json.loads(run([oracle,corpus]));blood_json=json.loads(run([native,corpus]));
    if rust_json!=blood_json:differences.append({'case':'full-json-corpus','rust_entries':len(rust_json[0].get('entries',[])),'blood_entries':len(blood_json[0].get('entries',[]))})
    result={'pass':not differences,'upstream_revision':run(['git','rev-parse','HEAD'],cwd=upstream).strip(),'synthetic_cases':len(names),'exact_complete_results':exact,'same_refusal_different_diagnostic':refused,'diagnostic_differences':diagnostic_differences,'full_corpus':{'entries':len(rust_load['entries']),'known_classes':len(rust_load['known_classes']),'toml_exact':rust_load==blood_load,'json_exact':rust_json==blood_json},'differences':differences,'scope':'All parsed Entry wire fields, ordered entries and sorted known classes; errors compared by refusal when parser messages differ. No claim of exact malformed diagnostic prose or sparse I/O.'}
    a.out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n'); print(json.dumps({k:v for k,v in result.items() if k not in ('diagnostic_differences','differences')},indent=2));assert not differences,differences[:4]
