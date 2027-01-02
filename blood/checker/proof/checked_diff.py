#!/usr/bin/env python3
"""Exercise actual Hopper's stopped, version plan, and downloaded-jar report, offline."""
from pathlib import Path
import argparse, json, hashlib, tempfile, subprocess,runpy,copy,shutil
root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--rust',type=Path,required=True);p.add_argument('--out',type=Path);a=p.parse_args()
rb,bb=a.rust.resolve(),a.blood.resolve()
def run(args):return subprocess.run(list(map(str,args)),text=True,capture_output=True,timeout=120)
with tempfile.TemporaryDirectory() as t:
    tmp=Path(t);lib=tmp/'lib';(lib/'types').mkdir(parents=True);shutil.copy2(root/'library/types/minecraft-get-instance.toml',lib/'types')
    shutil.copy2(root/'blood/qa/fixtures.py',tmp/'fixtures.py');gen=runpy.run_path(str(tmp/'fixtures.py'))
    cap=tmp/'input.json';n=0;guard=[]
    def capture(license,ver,jar,games):
        data=jar.read_bytes();size=len(data);sha=hashlib.sha512(data).hexdigest()
        f={'size':size,'url':'https://cdn.modrinth.com/data/example/a.jar','filename':'Example.jar','primary':True,'hashes':{'sha512':sha}}
        return {'slug':'https://modrinth.com/mod/example', 'project':{'project_type':'mod','slug':'example','title':'This\nmod','license':{'id':license},'icon_url':None,'loaders':['fabric','neoforge']},
                'versions':[{'id':'ABC9','version_number':ver,'game_versions':games,'loaders':['fabric'],'files':[dict(f,primary=False,filename='not-primary.jar'),f]}]}
    def parity(input,jar,private=False,library=None):
        global n
        cap.write_text(json.dumps(input));flags=['--private'] if private else []
        r=run([rb,library or lib,jar,cap,*flags]);b=run([bb,library or lib,'--checked',jar,cap,*flags])
        assert (r.returncode,b.returncode)==(0,0),(r.stderr,b.stderr)
        assert json.loads(r.stdout)==json.loads(b.stdout),(r.stdout,b.stdout)
        n+=1;return json.loads(b.stdout)
    def rejects(tag,input,jar,error):
        cap.write_text(json.dumps(input));b=run([bb,lib,'--checked',jar,cap]);assert b.returncode and error in b.stderr,(tag,b.stderr);guard.append(tag)
    for jar_name in ('data_recipe','plain_fabric','mixin_game','mixin_foreign','fabric_known_api','bundle_same_mod','neoforge_client'):
        jar=tmp/'fixtures'/f'{jar_name}.jar'
        for license,priv in [('MIT',False),('LicenseRef-Synthetic',True)]:
            for games in ([],['26.3','26.4.1']):
                inp=capture(license,'1.2.3',jar,games)
                if games:inp['game']=games[0]
                d=parity(inp,jar,priv)
                assert d['file']=='Example.jar' and (d.get('games') or [])==games
    jar=tmp/'fixtures/data_recipe.jar'
    for license in ('All rights reserved','Unknown','LicenseRef-Synthetic'):
        i=capture(license,'x',jar,[]); del i['versions'];d=parity(i,tmp/'missing.jar',False,tmp/'missing_library')
        assert d['version'] is None and d['file'] is None and d['report']['scan'] is None
    base=capture('MIT','x',jar,['26.4.1'])
    for key,mod,msg in [('missing_digest',lambda f:f.pop('hashes'),'has no SHA-512'),('wrong_digest',lambda f:f['hashes'].update(sha512='f'*128),'SHA-512 digest'),
        ('wrong_size',lambda f:f.update(size=f['size']+1),'does not match the captured file\'s size')]:
        i=copy.deepcopy(base);mod(i['versions'][0]['files'][1]);rejects(key,i,jar,msg)
    i=copy.deepcopy(base);i['project']['project_type']='modpack';rejects('wrong_project_type',i,jar,'not a mod')
    i=copy.deepcopy(base);i['versions'][0]['files'][1]['url']='https://example.org/not-allowed.jar';rejects('non_cdn',i,jar,"isn't on Modrinth's CDN")
    i=copy.deepcopy(base);i['game']=7;rejects('malformed_game',i,jar,'must be a string')
    i=copy.deepcopy(base);i['game']='x/y';rejects('invalid_game',i,jar,'invalid Minecraft')
    report={'exact_complete_envelopes':n,'integrity_and_input_refusals':guard,'live_network':False,'oracle':'hopper_core::mod_page::{read_project,stopped,plan,report}'}
if a.out:a.out.write_text(json.dumps(report,indent=2)+'\n')
print(report)
