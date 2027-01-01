#!/usr/bin/env python3
"""Exercise private disk cache creation, restart, aging and no-follow on actual TCP."""
import argparse,json,os,tempfile,time
from pathlib import Path
from smoke_concurrency import request,server

MARKER='Hopper Blood cache generation\n'
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for n in ('blood','root','out'):ap.add_argument('--'+n,required=True,type=Path)
    a=ap.parse_args()
    evidence={}
    with tempfile.TemporaryDirectory(prefix='hopper-cache-proof-') as tmp:
        root=Path(tmp);fs=root/'fixtures.json';cache=root/'deep'/'private'/'cache'
        rows=[]
        for slug in ('fresh','stale','protected'):
            rows.append({'lookup':slug,'game':None,'project':{'slug':slug,'title':slug,'icon_url':None,'license':'MIT','source_url':None},
                         'version':{'id':'v1','number':'1','file_name':'fixture.jar','file_url':'https://cdn.modrinth.com/data/x/v1/fixture.jar','size':1,'sha512':None,'games':['26.3']},
                         'stopped':False,'report':{'fixture':slug}})
        fs.write_text(json.dumps(rows))
        def start(path=cache):return server(a.blood.resolve(),[a.root.resolve(),'{PORT}','--fixtures',fs,'--cache',path],a.root.resolve(),'/health')
        def hit(port,slug,kind):
            s,h,b=request(port,'/api/check?mod='+slug);assert s==200 and h['x-hopper-fixture']=='true' and h['x-hopper-cache']==kind,(slug,s,h,b)
            assert json.loads(b)['fixture']==slug
        with start() as (port,_):
            for slug in ('fresh','stale','protected'):hit(port,slug,'miss');hit(port,slug,'hit')
        generations=list(cache.iterdir());assert len(generations)==1
        gen=generations[0];assert len(gen.name)==16 and (gen/'.hopper-cache').read_text()==MARKER
        evidence['nested_absolute_directory_created']=True
        reports={slug:next((gen/slug).rglob('check.json')) for slug in ('fresh','stale','protected')}
        now=time.time();stale=now-31*86400;old_read=now-86400
        os.utime(reports['stale'],(stale,stale));os.utime(reports['fresh'],(old_read,old_read))
        os.utime(gen/'.hopper-cache',(stale,stale))
        # A prior owned generation, foreign Rust-owned generation, unknown generation,
        # and an owned-looking tree containing a symlink.
        previous=cache/'0000000000000000';previous.mkdir();(previous/'.hopper-cache').write_text(MARKER);(previous/'owned').write_text('old')
        linked=cache/'1111111111111111';linked.mkdir();(linked/'.hopper-cache').write_text(MARKER)
        outside=root/'outside';outside.mkdir();secret=outside/'must-not-follow';secret.write_text('not a cached result')
        (linked/'link').symlink_to(secret)
        rust=cache/'2222222222222222';rust.mkdir();(rust/'.hopper-cache').write_text('Hopper cache generation\n');(rust/'keep').write_text('rust')
        foreign=cache/'3333333333333333';foreign.mkdir();(foreign/'keep').write_text('foreign')
        if gen in (previous,linked,rust,foreign):raise AssertionError('synthetic generation name collision')
        # A final symlink at a report path must be neither consumed nor overwritten.
        reports['protected'].unlink();reports['protected'].symlink_to(secret)
        with start() as (port,_):
            assert not previous.exists();assert linked.is_dir() and (linked/'link').is_symlink()
            assert (rust/'keep').read_text()=='rust' and (foreign/'keep').read_text()=='foreign'
            assert not reports['stale'].exists();assert reports['fresh'].is_file() and (gen/'.hopper-cache').read_text()==MARKER
            hit(port,'fresh','hit');assert reports['fresh'].stat().st_mtime>old_read
            hit(port,'stale','miss');assert reports['stale'].is_file()
            hit(port,'protected','miss');assert reports['protected'].is_symlink() and secret.read_text()=='not a cached result'
        evidence['restart']={'fresh_hit':True,'fresh_disk_mtime_touched':True,'31_day_old_report_pruned_and_regenerated':True,
                             'owner_marker_not_aged':True,'previous_owned_generation_pruned':True,'foreign_rust_and_unmarked_preserved':True,
                             'owned_symlink_tree_preserved':True,'report_symlink_not_followed_or_overwritten':True}
        reports['protected'].unlink() # only disposable test file
        rows[0]['report']['changed']=True;fs.write_text(json.dumps(rows))
        with start() as (port,_):
            assert not gen.exists()
            s,h,b=request(port,'/api/check?mod=fresh');assert s==200 and h['x-hopper-cache']=='miss' and json.loads(b)['changed']
            assert linked.is_dir() and rust.is_dir() and foreign.is_dir()
        evidence['changed_fixture_generation_invalidated']=True
        root_link=root/'ancestor';root_link.symlink_to(outside,target_is_directory=True)
        with start(root_link/'nested'/'cache') as (port,_):
            hit(port,'fresh','miss');hit(port,'fresh','hit')
            assert not (outside/'nested').exists()
        evidence['symlink_ancestor_falls_back_to_memory_without_writes']=True
        with start(root/'not-created'/'..'/'outside'/'cache') as (port,_):
            hit(port,'fresh','miss');hit(port,'fresh','hit')
            assert not (root/'not-created').exists() and not (outside/'cache').exists()
        evidence['parent_traversal_refused_before_writes']=True
        evidence['boundary']='Actual production native server, explicit labelled offline fixture reports only; no live remote lookup or hostile concurrent filesystem guarantees.'
        evidence['pass']=True
    with a.out.open('x') as f:json.dump(evidence,f,indent=2);f.write('\n')
    print(json.dumps(evidence,indent=2))
if __name__=='__main__':main()
