#!/usr/bin/env python3
"""Real modern Java HUD fixtures with independently hashed controlled captures.
Verify the standalone local exporter admits the capture, but complete-only
native local autoport refuses the unsupported behavior before stock build.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--generator',required=True,type=pathlib.Path);p.add_argument('--exporter',required=True,type=pathlib.Path);p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--fixtures',required=True,type=pathlib.Path);p.add_argument('--horizon-tool',required=True,type=pathlib.Path);p.add_argument('--sunrise-tool',required=True,type=pathlib.Path);p.add_argument('--work',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
sha512=lambda f:hashlib.sha512(f.read_bytes()).hexdigest()
sha256=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
a.work.mkdir(exist_ok=True,parents=True);rows=[]
with tempfile.TemporaryDirectory(prefix='real-local-unsupported-hud-',dir=a.work) as t:
 w=pathlib.Path(t)
 for profile in ['crosshair','hotbar']:
  for target,game,date,ext,tool in [('sunrise','26.3','2026-12-02','.smod',a.sunrise_tool),('horizon','26.4.1','2026-12-31','.hmod',a.horizon_tool)]:
   name=f'hud-{profile}-{target}';root=a.fixtures/f'fixtures-{profile}'/name/game;m=json.loads((root/'manifest.json').read_text());jar=root/'original.jar';source=root/'source.zip';jh=sha512(jar);sh=sha512(source)
   assert jh==m['jar_sha512'] and sh==m['source_sha512']
   # Known controlled fixture metadata only, not a live registry assertion.
   slug=m['modrinth_slug'];repo=m['source_url'];pid='Synthetic'+name.replace('-','')+'1';games=m['games']
   cap={'schema':1,'modrinth_url':'https://modrinth.com/mod/'+slug,'project':{'project_type':'mod','id':pid,'slug':slug,'title':'Synthetic unsupported '+profile,'icon_url':None,'license':{'id':'MIT'},'source_url':repo,'loaders':['fabric'],'game_versions':games},'version':{'id':'Release'+name.replace('-','')+'1','project_id':pid,'version_number':'1.0.0','loaders':['fabric'],'game_versions':games,'files':[{'primary':True,'filename':slug+'.jar','url':'https://cdn.modrinth.com/data/'+slug+'.jar','size':jar.stat().st_size,'hashes':{'sha512':jh}}]},'source':{'repo':repo,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
   cf=w/(name+'-capture.json');cf.write_text(json.dumps(cap,sort_keys=True,separators=(',',':')));ch=sha512(cf)
   manual=w/(name+'-standalone-analysis');manual.mkdir(mode=0o700)
   e=subprocess.run([str(a.exporter.resolve()),'--export-local',str(manual),'analysis.zip',str(a.library.resolve()),str(jar),jh,str(source),sh,str(cf),ch,target,date,game],capture_output=True,text=True,timeout=90)
   if e.returncode:raise RuntimeError(f'authentic fixture local exporter unexpectedly refused: {name} {e.stderr}')
   summary=json.loads(e.stdout);assert summary['basis']=='trusted_local_static_check' and summary['remote_lookup'] is False and summary['sha512_verified']
   dest=w/name;dest.mkdir();base=dest/'final'
   r=subprocess.run([str(a.blood.resolve()),'autoport-local-verified',target,str(a.library.resolve()),str(jar),jh,str(source),sh,str(cf),ch,str(base),'--stock-tool',str(tool.resolve()),sha256(tool)],env=os.environ|{'HOPPER_BLOOD_GENERATOR_BIN':str(a.generator.resolve())},capture_output=True,text=True,timeout=120)
   refused=r.returncode!=0 and not list(dest.iterdir()) and 'Stock-verified' not in r.stdout and 'delegating' in r.stderr
   rows.append({'fixture':name,'target':target,'pass':refused,'real_local_capture_export_admitted':True,'capture_sha512':ch,'no_remote_lookup':True,'actual_complete_producer_reached':('delegating' in r.stderr),'no_final_artifact':not list(dest.iterdir()),'stderr':r.stderr.strip()[-500:]})
result={'pass':all(x['pass'] for x in rows),'cases':len(rows),'results':rows,'boundary':'Actual JDK-compiled synthetic HUD fixture bytes plus controlled independently hashed local capture. Analysis can succeed while unsupported complete autoport refuses; no stock package is claimed.'}
a.out.write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items()if k!='results'});assert result['pass']
