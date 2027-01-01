#!/usr/bin/env python3
"""Compare the actual pinned original example fixture inputs and native Blood outputs.

Raw ZIP encoder bytes may differ. Each ordered archive member payload, metadata
inventory, source Java, build selection and request metadata must match exactly.
Native conversion is measured separately from the independent upstream-projection
fixture (which isolates the generator and never claims native emitter parity).
"""
import argparse,hashlib,json,pathlib,zipfile,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--rust',required=True,type=pathlib.Path);p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--generator',type=pathlib.Path);p.add_argument('--library',type=pathlib.Path);p.add_argument('--core-data',type=pathlib.Path);p.add_argument('--require-projection-parity',action='store_true');p.add_argument('--require-native-parity',action='store_true');a=p.parse_args();R=a.rust;B=a.blood;sha=lambda data:hashlib.sha256(data).hexdigest()
rm=json.loads((R/'manifest.json').read_text());bm=json.loads((B/'manifest.json').read_text());assert rm==bm,(rm['builds'],bm['builds']);rows=[]
for x in rm['fixtures']:
 n=x['id'];r=R/'fixtures'/f'{n}.jar';b=B/'fixtures'/f'{n}.jar';
 with zipfile.ZipFile(r) as z,zipfile.ZipFile(b) as w:
  assert z.namelist()==w.namelist()==[i['path'] for i in x['files']],n
  members=[]
  for path in z.namelist():
   aa=z.read(path);bb=w.read(path);members.append({'path':path,'size':len(aa),'sha256':sha(aa),'bytes_equal':aa==bb})
  methods_equal=[i.compress_type for i in z.infolist()]==[i.compress_type for i in w.infolist()]
  rows.append({'name':n,'members':members,'all_members_exact':all(i['bytes_equal'] for i in members),'compression_methods_exact':methods_equal,'rust_zip_sha256':sha(r.read_bytes()),'blood_zip_sha256':sha(b.read_bytes()),'raw_zip_equal':r.read_bytes()==b.read_bytes()})
converted='converted';source_equal=(R/'fixtures'/f'{converted}.java').read_bytes()==(B/'fixtures'/f'{converted}.java').read_bytes();rc=json.loads((R/'fixtures'/f'{converted}.converted.json').read_bytes());bc=json.loads((B/'fixtures'/f'{converted}.converted.json').read_bytes());conversion={k:{'exact':rc[k]==bc.get(k),'rust_count':len(rc[k]) if isinstance(rc[k],(dict,list)) else rc[k] if isinstance(rc[k],(int,bool)) else None,'blood_count':len(bc.get(k,[])) if isinstance(bc.get(k), (dict,list)) else bc.get(k) if isinstance(bc.get(k),(int,bool)) else None} for k in rc}
reqs=[]
for x in rm['requests']:
 n=x['request'];r=json.loads((R/'requests'/n).read_bytes());b=json.loads((B/'requests'/n).read_bytes());reqs.append({'request':n,'metadata_exact':{k:v for k,v in r.items() if k!='converted'}=={k:v for k,v in b.items() if k!='converted'},'converted_exact':r['converted']==b['converted']})
report={'source_java_exact':source_equal,'inventory_exact':rm==bm,'fixtures':rows,'requests':reqs,'native_conversion_projection':conversion,'native_conversion_exact':rc==bc,'generator_matrix':[]}
if a.generator:
 assert a.library and a.core_data
 gen=a.out.parent/'generator-output';gen.mkdir(exist_ok=False)
 for mode in ('oracle-projection','native-converter'):
  folder=gen/mode;folder.mkdir()
  for x in rm['requests']:
   n=x['request'];id=x['id'];target=x['folder'];archive=folder/(n.removesuffix('.json')+'.zip');req=(R if mode=='oracle-projection' else B)/'requests'/n
   proc=subprocess.run([str(a.generator),'upstream-project',str(a.library),str(a.core_data),str(req),str(B/'fixtures'/f'{id}.jar'),str(archive)],capture_output=True,text=True,timeout=90)
   expected={str(p.relative_to(R/'projects'/target/id)):p.read_bytes() for p in (R/'projects'/target/id).rglob('*') if p.is_file()};got={}
   if proc.returncode==0 and archive.is_file():
    with zipfile.ZipFile(archive) as z:
     for path in z.namelist():
      if path.endswith('/'):continue
      parts=path.split('/',1);assert len(parts)==2 and parts[0] in (id,'neoforge_demo'),path
      got[parts[1]]=z.read(path)
   differences={k:{'rust_sha256':sha(expected[k]) if k in expected else None,'blood_sha256':sha(got[k]) if k in got else None} for k in sorted(expected.keys()|got.keys()) if expected.get(k)!=got.get(k)}
   report['generator_matrix'].append({'mode':mode,'request':n,'exit':proc.returncode,'stderr':proc.stderr[-2000:],'rust_members':len(expected),'blood_members':len(got),'exact':proc.returncode==0 and not differences,'differences':differences})
a.out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'fixture_members_exact':sum(i['all_members_exact']for i in rows),'fixtures':len(rows),'source_java_exact':source_equal,'request_metadata_exact':sum(i['metadata_exact']for i in reqs),'request_conversion_exact':sum(i['converted_exact']for i in reqs),'native_conversion_exact':rc==bc,'generator_exact':sum(i['exact']for i in report['generator_matrix']),'generator_total':len(report['generator_matrix'])},indent=2))
assert source_equal and all(i['all_members_exact'] and i['compression_methods_exact'] for i in rows) and all(i['metadata_exact'] for i in reqs)

if a.require_projection_parity: assert a.generator and all(i['exact'] for i in report['generator_matrix'] if i['mode']=='oracle-projection')
if a.require_native_parity: assert a.generator and all(i['exact'] for i in report['generator_matrix'] if i['mode']=='native-converter')
