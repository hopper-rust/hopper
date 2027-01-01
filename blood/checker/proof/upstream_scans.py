#!/usr/bin/env python3
"""Replay the pinned Rust checker's *own real test inputs* against native Blood.

A temporary #[cfg(test)] tap captures bytes + mappings just before original
test calls enter scan. The report oracle is an independent unmodified Rust core.
No foreign JVM bytecode is executed or decompiled, no network is used.
"""
from pathlib import Path
import argparse,json,subprocess,tempfile,os,shutil,hashlib,collections
root=Path(__file__).resolve().parents[3]
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--rust',type=Path,required=True);p.add_argument('--out',type=Path);p.add_argument('--captures',type=Path,help='keep/reuse local synthetic fixtures');p.add_argument('--differences',type=Path);p.add_argument('--single',action='store_true',help='pre-batch Blood CLI')
a=p.parse_args();bb=a.blood.resolve();rb=a.rust.resolve()
def run(argv,cwd=None,env=None,timeout=180):
    return subprocess.run(list(map(str,argv)),cwd=cwd,env=env,capture_output=True,text=True,timeout=timeout)
def export(where,overlay):
    # Never modify the source tree or its tests. Link each unchanged file/subdirectory.
    overlay.mkdir()
    for child in root.iterdir():
        if child.name!='core':(overlay/child.name).symlink_to(child,target_is_directory=child.is_dir())
    (overlay/'core').mkdir()
    for child in (root/'core').iterdir():
        if child.name!='src':(overlay/'core'/child.name).symlink_to(child,target_is_directory=child.is_dir())
    (overlay/'core/src').mkdir()
    for child in (root/'core/src').iterdir():
        if child.name!='lib.rs':(overlay/'core/src'/child.name).symlink_to(child,target_is_directory=child.is_dir())
    s=(root/'core/src/lib.rs').read_text()
    signature='pub fn scan(library: &Library, jar: &[u8]) -> Result<Scan, CheckError> {'
    assert s.count(signature)==1
    tap=r'''
    #[cfg(test)]
    if let Some(dir) = std::env::var_os("HOPPER_CAPTURE_SCANS") {
        use std::{io::Write,hash::{DefaultHasher,Hash,Hasher}};
        let dir=std::path::PathBuf::from(dir);
        let thread=std::thread::current();
        let test=thread.name().unwrap_or("unnamed");
        let test=test.strip_prefix("tests::").unwrap_or(test);
        let bytes=serde_json::to_vec(&library.entries).unwrap();
        let digest=|b:&[u8]| {let mut h=DefaultHasher::new();b.hash(&mut h);format!("{:016x}",h.finish())};
        let lib=digest(&bytes);let id=digest(jar);let fname=format!("{}-{}.jar",test,id);
        std::fs::write(dir.join("jars").join(&fname),jar).unwrap();
        let dest=dir.join("libraries").join(format!("{lib}.json"));
        if !dest.exists(){std::fs::write(dest,bytes).unwrap();}
        let mut log=std::fs::OpenOptions::new().create(true).append(true).open(dir.join("sources.tsv")).unwrap();
        writeln!(log,"{lib}\t{fname}\t{test}").unwrap();
    }
'''
    (overlay/'core/src/lib.rs').write_text(s.replace(signature,signature+tap))
    import re
    # Ordinary functionality, not stress/oversize inputs. Each group below is
    # included by name so adding a stress fixture upstream cannot silently run it.
    selected=[x for x in re.findall(r'#\[test\]\s*fn\s+(\w+)',s) if any(k in x for k in ('mixin','optional','bundled','requires','library_','code_','minecraft','only_files','neoforge','declared_fabric','older','old_names','old_version','old_or','names_from_before','names_in_a_jar','annotations_are_followed','entry_point','environment','files','other_mods','bundle','version','starts','same_mod','sound_definitions')) and not any(k in x for k in ('too_deep','over_a_limit','counts_what_it','counts_once','annotations_nested'))]
    assert selected
    env=dict(os.environ,HOPPER_CAPTURE_SCANS=str(where))
    with (where/'cargo-capture.log').open('w') as f:
        r=subprocess.run(['cargo','test','--locked','--offline','-p','hopper-core','--lib','--',*[f'tests::{s}' for s in selected],'--test-threads=1'],cwd=overlay,env=env,stdout=f,stderr=subprocess.STDOUT,timeout=600)
    if r.returncode: raise RuntimeError((where/'cargo-capture.log').read_text()[-3500:])
    (where/'complete').write_text(str(len(selected)))
with tempfile.TemporaryDirectory() as t:
    tmp=Path(t);where=a.captures.resolve() if a.captures else tmp/'captured';where.mkdir(exist_ok=True)
    for d in ['jars','libraries']:(where/d).mkdir(exist_ok=True)
    if not (where/'complete').exists():export(where,tmp/'overlay')
    rows=sorted(set(tuple(line.strip().split('\t')) for line in (where/'sources.tsv').read_text().splitlines()))
    batches=collections.defaultdict(list)
    for lib,name,test in rows:batches[lib].append((name,test))
    result={'collected_tests':int((where/'complete').read_text()),'tests_emitting_inputs':len({n for _,_,n in rows}),
            'unique_jar_library_inputs':len(rows),'mapping_sets':len(batches),'input_contract':'captured argument to upstream scan(): Rust analysis-directory placeholders are meaningful','exact_reports':0,'exact_refusals':0,'different_diagnostics':0,
            'unexpected':0,'per_test':{},'label':'unmodified Rust check_for vs native Blood '+('--jar-report' if a.single else '--jar-batch')+', same upstream JAR and real mapping set'}
    unexpected=[];diagnostics=[]
    for lib,ns in batches.items():
        mapping=where/'libraries'/f'{lib}.json';folder=where/'jars';spec=tmp/'batch.json'
        spec.write_text(json.dumps([{'file':name,'spdx':'MIT','already_slimmed':True} for name,test in ns]))
        ref=run([rb,mapping,folder,spec]);assert ref.returncode==0,ref.stderr
        expected=json.loads(ref.stdout)
        if a.single:
            actual=[]
            for name,test in ns:
                one=run([bb,mapping,'--jar-report',folder/name,'MIT','--already-slimmed'])
                actual.append({'file':name,'report':json.loads(one.stdout) if not one.returncode else None,'error':one.stderr.strip() if one.returncode else None})
        else:
            got=run([bb,mapping,'--jar-batch',folder,spec]);assert got.returncode==0,got.stderr
            actual=json.loads(got.stdout)
        assert len(actual)==len(expected)==len(ns)
        for (name,test),x,y in zip(ns,expected,actual):
            result['per_test'][test]=result['per_test'].get(test,0)+1
            if x==y:
                result['exact_refusals' if x['error'] else 'exact_reports']+=1
            elif x['error'] and y['error']:
                result['different_diagnostics']+=1;diagnostics.append({'test':test,'file':name,'rust':x['error'],'blood':y['error']})
            else:
                result['unexpected']+=1;unexpected.append({'test':test,'file':name,'lib':lib,'rust':x,'blood':y})
    result['status']='fail' if unexpected else 'pass'
    if a.out:a.out.write_text(json.dumps(result,indent=2)+'\n')
    if a.differences:a.differences.write_text(json.dumps({'behavior':unexpected,'diagnostics':diagnostics},indent=2)+'\n')
    print({k:v for k,v in result.items() if k!='per_test'})
    if unexpected:raise SystemExit('first difference: '+unexpected[0]['test']+' '+unexpected[0]['file'])
