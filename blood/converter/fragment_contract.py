#!/usr/bin/env python3
"""Actual native converter JSON text-resource copy contract; no upstream resource analogy."""
import argparse,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--blood',required=True,type=pathlib.Path);a=p.parse_args()
def r(path,text):return {'path':path,'text':text}
files=[
 r('src/main/resources/assets/test/lang/en_us.json','{"hello":"base"}\n'),
 r('versions/26.4/src/main/resources/assets/test/lang/en_us.json','{ "hello": "new 🐇" }\r\n'),
 r('versions/26.3/src/main/resources/assets/test/lang/en_us.json','old'),
 r('fabric/src/main/resources/test.properties','x=1\ny=2\n'),
 r('neoforge/src/main/resources/test.properties','x=3\n'),
 r('src/main/resources/../escape.json','invalid'),
 r('src/main/resources/CON.json','invalid'),
 r('src/main/resources/raw.png','not a text fragment'),
 r('src/main/resources/a:b.toml','invalid'),
 r('src/main/resources/../resources/x.toml','invalid'),
]
def req(data):
 q=subprocess.run([str(a.blood.resolve())],input=json.dumps(data,ensure_ascii=False),text=True,capture_output=True,timeout=20)
 return (q.returncode,json.loads(q.stdout) if q.returncode==0 else q.stderr)
cases={}
for loader,index in [('fabric',3),('neoforge',4)]:
 code,out=req({'files':[],'game':'26.4','loader':loader,'resources':files})
 expected=[{'source_path':files[1]['path'],'path':'assets/test/lang/en_us.json','text':files[1]['text']},{'source_path':files[index]['path'],'path':'test.properties','text':files[index]['text']}]
 cases[loader]={'pass':code==0 and out['resource_fragments']==expected,'actual':out['resource_fragments'],'expected':expected}
code,out=req({'files':[],'resources':[files[0]]})
cases['missing_version_context']={'pass':code!=0,'status':code}
code,out=req({'files':[],'selected_resources':[{'source_path':'../../x','path':'../../escape.json','text':'bad'}]})
cases['untrusted_preselection']={'pass':code!=0 or out['resource_fragments']==[],'status':code,'actual':out.get('resource_fragments',[]) if code==0 else []}
code,out=req({'files':[],'game':'26.4','loader':'fabric','resources':[r('src/main/resources/a.json','x'*1048577)]})
cases['individual_size_limit']={'pass':code==0 and out['resource_fragments']==[],'status':code}
summary={'passed':sum(v['pass'] for v in cases.values()),'total':len(cases),'cases':cases};print(json.dumps(summary,indent=2,ensure_ascii=False))
if summary['passed']!=summary['total']:raise SystemExit(1)
