"""Actual survey.py driver with real native and upstream Rust workers; only registry listing is fixture-provided."""
import contextlib,copy,importlib.util,io,json,os,sys,tempfile
from pathlib import Path
from unittest import mock

def compare_survey(work,rust,blood,files,projects,version,project,log):
 spec=importlib.util.spec_from_file_location('survey_proof',work/'scripts/survey.py')
 survey=importlib.util.module_from_spec(spec);spec.loader.exec_module(survey)
 names=['data','code','arr'];raw_projects={};raw_versions={}
 for i,name in enumerate(names):
  pr=copy.deepcopy(projects[name]);pr['id']='pr'+str(i);ver='version'+str(i);pr['versions']=[ver]
  raw_projects[pr['id']]=pr
  v=version(name);v['id']=ver;v['project_id']=pr['id'];raw_versions[ver]=v
 class Fake(survey.Modrinth):
  def get(self,path,**q):
   if path=='/tag/game_version':return [{'version':'26.3','version_type':'release'}]
   if path=='/search':
    hits=[dict(project_id=pr['id'],slug=pr['slug'],title=pr['title'],downloads=i+1) for i,pr in enumerate(raw_projects.values())]
    return {'total_hits':len(hits),'hits':hits[q['offset']:q['offset']+q['limit']]}
   if path=='/projects':return [raw_projects[i] for i in json.loads(q['ids']) if i in raw_projects]
   if path=='/versions':return [raw_versions[i] for i in json.loads(q['ids']) if i in raw_versions]
   raise AssertionError(f'Unexpected survey metadata route: {path}')
  def wait(self):pass
  def slow_down(self,seconds):raise AssertionError('Unexpected rate limit')
 cases=[]
 with tempfile.TemporaryDirectory(prefix='survey-driver-proof-',dir=work) as d:
  w=Path(d);results=[]
  for kind,exe in [('rust',rust),('blood',blood)]:
   out=w/kind;cache=w/(kind+'-jars');args=['survey.py','--mods','all','--jobs','2','--jars',str(cache),'--jars-limit','0.001','--library',str(work/'library'),'--hopper',str(exe),'--out',str(out)]
   env={k:v for k,v in os.environ.items() if k not in ('HOPPER_BLOOD_NATIVE_WORKER','HOPPER_RUST_BIN','HOPPER_BLOOD_WORKER_REPORT_DIR','HOPPER_BLOOD_WORKER_CACHE_BYTES')}
   def run(extra):
    log.clear()
    with mock.patch.object(survey,'Modrinth',Fake),mock.patch.object(sys,'argv',args+extra),mock.patch.dict(os.environ,env,clear=True),mock.patch.object(survey.os,'nice',lambda _:0,create=True),contextlib.redirect_stdout(io.StringIO()):
     survey.main()
    meta=json.loads((out/'mods.json').read_text());report_dir=out/'reports'/meta['report_generation']
    return {'report_bytes':{name:(report_dir/(name+'.json')).read_bytes() for name in names},'summary':json.loads((out/'survey.json').read_text()),'markdown':(out/'README.md').read_text(),'requests':sorted(log),'generation':meta['report_generation']}
   first=run(['--fresh']);again=run([])
   cases.append({'case':kind+' actual survey fresh and resume','pass':first['report_bytes']==again['report_bytes'] and first['summary']==again['summary'] and first['generation']==again['generation'] and bool(first['requests']) and not again['requests'],'reports':len(first['report_bytes']),'requests_first':first['requests'],'requests_resume':again['requests']})
   if kind=='blood':
    cases.append({'case':'survey automatically selected native full cache and exact report root','pass':(cache/'blood-full-v1').is_dir() and len(list((cache/'blood-full-v1').glob('*.jar')))==2})
   results.append(first)
  a,b=results
  cases.append({'case':'actual upstream worker and default Blood worker exact report and survey summary','pass':a['report_bytes']==b['report_bytes'] and a['summary']==b['summary'] and a['markdown']==b['markdown'] and a['requests']==b['requests'],'report_bytes_equal':a['report_bytes']==b['report_bytes'],'summary_equal':a['summary']==b['summary'],'markdown_equal':a['markdown']==b['markdown'],'request_paths_equal':a['requests']==b['requests'],'verdicts':b['summary']['verdicts'],'expected_mods':b['summary']['expected_mods']})
 return {'pass':all(c['pass'] for c in cases),'cases':cases,'boundary':'Real patched original survey.py driver and actual Rust/native worker binaries. Only registry listing/metadata and loopback HTTPS destinations instrumented. No live remote requests or mods run.'}
