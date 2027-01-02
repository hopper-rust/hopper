#!/usr/bin/env python3
"""Exercise entire public license and metadata outputs; retain parser-specific refusals."""
from pathlib import Path
import argparse, json, tempfile, subprocess, zipfile,random,re,collections
root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--rust',type=Path,required=True);p.add_argument('--out',type=Path);p.add_argument('--differences',type=Path);a=p.parse_args()
rb,bb=a.rust.resolve(),a.blood.resolve()
cases=[]
def add(op,**kw):cases.append(dict(op=op,**kw))
core=(root/'core/src/license.rs').read_text()
def strings(name):return re.findall('"([^"]+)"',re.search(r'const '+name+r':[^=]+?=\s*&\[(.*?)\];',core,re.S).group(1))
ids=list(dict.fromkeys(strings('PERMISSIVE')+strings('COPYLEFT')+['','','ARR','All Rights Reserved','LicenseRef-Custom','Unknown','GPL','Apache License, Version 2.0','BSD','MIT OR Apache-2.0','MIT AND ISC','ISC AND MIT AND 0BSD','GPL-2.0+','CC-BY-NC-4.0','CC-BY-ND-4.0','CC0','Русская лицензия','İ','Café','see LICENSE','MIT\u000bAND Apache-2.0']))
for name in ids:
    for v in [name,name.lower(),name.upper(),'  '+name+' ']:add('check',text=v)
    for typed in ids:add('conflict',text=name,typed=typed)
for text in ['all rights reserved.','Copyright 2023\nALL rights RESERVED','ARR','ALL—rights RESERVED','Rights reserved','',
             'All rights reserved. Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted.',
             'All rights reserved. Permission to use, copy, modify, and/or distribute this software for any purpose, except resale.',
             'All rights reserved. '+('word '*3000)+'Permission to use, copy, modify, and distribute this software for any purpose with or without fee is hereby granted.']:
    add('closed-text',text=text)
def meta(**files):
    add('read',**files);add('licenses',**files)
fm='{"id":"toy","version":"1","name":"Toy","license":"MIT"}'
tom="license='MIT'\n[[mods]]\nmodId='toy'\nversion='1'\n"
for fab in [fm,'\ufeff\ufeff'+fm,'{}','null','[]','1','{"name":"a\nb"}','{bad}', ' {"license":0,"id":"x","id":"last"}', '{"license":{"Z":2,"A":1}}','{"license":null}','{"license":["MIT", "BSD-2-Clause"]}',
            '{"id":"i\\u0001d","authors":["A\\u0001B",{"name":"Zoë"},5],"environment":"cl\\nient","description":"one\\ntwo","depends":{"x":"*","z":"*"}}',
            '{"license":["MIT",true,"ARR"]}','{"version":"\\uD800"}','{"version":"\\uD83D\\uDE03"}','{"license":2.125}','{"license":-1.0}',
            '{"license":{"a":1,"b":[2,3],"a":"q"}}']:
    meta(fabric=fab)
for l in ("'MIT'",'3','-2.0','true','["MIT", "ISC"]','[true,"MIT"]','[""]','1979-05-27','1979-05-27t07:32:00z','1979-05-27 07:32:00.01000000000-00:00','07:32:00.00000','1979-05-27T07:32:00.123456789987654+02:30','+inf','nan','{ x = 1, a = "hello" }','{ when = 1979-05-27, n = +inf }'):
    meta(neoforge='license='+l+'\n[[mods]]\nmodId="toy"\nversion="${file.jarVersion}"\nauthors=["A", "B"]\nlicense='+l+'\n',manifest='Implementation-Version: 3.0\r\n')
for files in [{'neoforge':"[[mods]]\nmodId=1979-05-27\nversion=+inf\nauthors=[1979-05-27,'person']"}, {},{'neoforge':'[[mods]]\nmodId="x"\n'},{'forge':tom},{'fabric':fm,'neoforge':tom,'forge':tom},{'fabric':fm,'neoforge':'bad??'},{'neoforge':'mods = true'},{'neoforge':'license = "MIT"\n[mods]\nlicense="ISC"'},
              {'neoforge':'\ufeff\ufeff'+tom},{'fabric':'null','forge':'I am invalid'},{'neoforge':'bad??'},{'neoforge':'[[mods]]\nmodId="demo"\nlicense="MIT"\n[[mods]]\nmodId="x"\nlicense="ARR"'}]:meta(**files)
rng=random.Random(64851)
for _ in range(100):
    choices=lambda vs: rng.choice(vs)
    d={'id':choices(['demo','1','ÄBC','foo','bar']),'name':choices(['Abc',3,'A\rB','É','J\x00K']), 'license':choices(['MIT','ARR',['MIT','ISC'],[{'x':2}],'','Apache-2.0',False]),
       'authors':choices([['A',None],['A',{'name':'B'}],['X\tY'],None]),'depends':{i:'*' for i in rng.sample(['java','minecraft','quilt_loader','fabric-loader','foo','foo\nbar','fabric-widget-v1','fabric-x','architectury'],3)}}
    meta(fabric=json.dumps(d,ensure_ascii=False))
with tempfile.TemporaryDirectory() as folder:
    tmp=Path(folder);j=tmp/'q.json';exact=collections.Counter();diagnostics=[];diffs=[]
    def result(args):
        r=subprocess.run(list(map(str,args)),capture_output=True,text=True,timeout=120)
        if r.returncode:raise AssertionError((r.args,r.stderr[:1000]))
        return json.loads(r.stdout)
    for i in range(0,len(cases),500):
        rows=cases[i:i+500];j.write_text(json.dumps(rows,ensure_ascii=False));left=result([rb,j]);right=result([bb,'--metadata-policy',j])
        assert len(left)==len(right)==len(rows)
        for q,l,r in zip(rows,left,right):
            if l==r:exact[q['op']]+=1
            elif q['op']=='read' and l.get('ok') is False and r.get('ok') is False:diagnostics.append({'case':q,'rust':l['error'],'blood':r['error']})
            else:diffs.append({'case':q,'rust':l,'blood':r})
    checked=0
    for names in ([],['fabric.mod.json'],['META-INF/neoforge.mods.toml'],['META-INF/mods.toml'],['META-INF/neoforge.mods.toml','fabric.mod.json'],['fabric.mod.json','META-INF/mods.toml'],['Fabric.mod.json'],['nested/fabric.mod.json'],['META-INF/'],['mod.json']):
        f=tmp/'jar.zip'
        with zipfile.ZipFile(f,'w') as z:
            for name in names:z.writestr(name,b'')
        assert result([bb,'--loader-of',f,'MIT'])==result([rb,'--loader-of',f]);checked+=1
    f.write_bytes(b'this is not a JAR');assert result([bb,'--loader-of',f,'MIT'])==result([rb,'--loader-of',f]); checked+=1
    refused=subprocess.run([str(bb),'--loader-of',str(tmp/'nonexistent.jar'),'All rights reserved'],text=True,capture_output=True)
    assert refused.returncode and 'rights reserved' in refused.stderr
    summary={'status':'fail' if diffs else 'pass','cases':len(cases),'exact':dict(exact),'same_refusal_different_parser_text':len(diagnostics),
             'loader_of_exact':checked,'license_before_read':True,'unresolved':len(diffs)}
    if a.out:a.out.write_text(json.dumps(summary,indent=2)+'\n')
    if a.differences:a.differences.write_text(json.dumps({'mismatches':diffs,'diagnostics':diagnostics},indent=2,ensure_ascii=False)+'\n')
    print(summary)
    if diffs:raise SystemExit(f"{len(diffs)} differences. First: {str(diffs[0])[:750]}")
