#!/usr/bin/env python3
"""Run the native trusted-local exporter on all six original JDK25 counter inputs."""
import argparse,hashlib,json,os,pathlib,subprocess,zipfile
def sha(data):return hashlib.sha512(data).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',required=True,type=pathlib.Path);p.add_argument('--network',required=True,type=pathlib.Path);p.add_argument('--library',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
    a.out.mkdir(parents=True,mode=0o700,exist_ok=False);caps=a.out/'captures';caps.mkdir(mode=0o700);rows=[]
    for m in json.loads((a.fixtures/'manifest.json').read_text()):
        name=m['name'];game=m['game_compiled'];target='horizon' if game=='26.4.1' else 'sunrise';date='2026-12-31' if target=='horizon' else '2026-12-02';root=a.fixtures/name/game;jar=root/'original.jar';source=root/'source.zip'
        jh=sha(jar.read_bytes());sh=sha(source.read_bytes());assert jh==m['jar_sha512'] and sh==m['source_sha512']
        slug=m['modrinth_slug'];repo=m['source_url'];pid='Synthetic'+name.replace('-','')+'1'
        cap={'schema':1,'modrinth_url':'https://modrinth.com/mod/'+slug,
             'project':{'id':pid,'project_type':'mod','slug':slug,'title':'Synthetic '+name+' official ABI','icon_url':None,'license':{'id':'MIT'},'source_url':repo,'loaders':['fabric'],'game_versions':m['games']},
             'version':{'project_id':pid,'id':'Release'+name.replace('-','')+'1','version_number':'1.0.0','loaders':['fabric'],'game_versions':m['games'],'files':[{'primary':True,'filename':slug+'.jar','url':'https://cdn.modrinth.com/data/'+slug+'.jar','size':jar.stat().st_size,'hashes':{'sha512':jh}}]},
             'source':{'repo':repo,'ref':{'name':'v1.0.0','tag':True},'license':'MIT'}}
        c=caps/f'{name}-{game}.json';c.write_text(json.dumps(cap,sort_keys=True,separators=(',',':')));ch=sha(c.read_bytes())
        output=a.out/f'{name}-{game}.zip'
        x=subprocess.run([str(a.network.resolve()),'--export-local',str(a.out.resolve()),output.name,str(a.library.resolve()),str(jar),jh,str(source),sh,str(c),ch,target,date,game],env=dict(os.environ,PATH='/no-network-tools'),text=True,capture_output=True,timeout=30)
        assert x.returncode==0,x.stderr
        summary=json.loads(x.stdout);assert output.is_file() and summary['basis']=='trusted_local_static_check' and not summary['remote_lookup'] and summary['source_files']==1
        with zipfile.ZipFile(output) as z:
            i=json.loads(z.read('index.json'));r=json.loads(z.read('report.json'));assert i['source']['class_count']==1 and i['source']['game']==game and i['source']['paths']==list(m['sources'])
            for path,h in m['sources'].items():assert sha(z.read('sources/'+path))==h
            scan=r['checked']['report']['scan'];assert scan['unknown']==[]
        rows.append({'name':name,'game':game,'target':target,'capture_path':str(c),'capture_sha512':ch,'original_jar_sha512':jh,'source_sha512':sh,'analysis_path':str(output),'analysis_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'summary':summary,'scan':scan})
    (a.out/'export-results.json').write_text(json.dumps({'synthetic_capture':True,'actual_cli':True,'network_tools_unavailable':True,'fixtures':rows},indent=2)+'\n')
    print([(r['name'],r['game'],r['analysis_path'])for r in rows])
if __name__=='__main__':main()
