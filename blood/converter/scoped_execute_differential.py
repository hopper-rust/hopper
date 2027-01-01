#!/usr/bin/env python3
"""Actual native integration vs pinned original Rust CLI, offline; compile and run emitted fragments separately."""
import json, pathlib, subprocess, tempfile, os, sys
here=pathlib.Path(__file__).resolve().parents[2]
up=pathlib.Path(os.environ['HOPPER_UPSTREAM_DIR']).resolve()
rust=pathlib.Path(os.environ['HOPPER_RUST_BIN']).resolve()
blood=pathlib.Path(sys.argv[1]).resolve()
base=json.loads(pathlib.Path(os.environ['HOPPER_AUDIT_FIXTURES']).read_text())
rows={row['case']:row for row in base['cases']}
execute=rows['a_return_in_execute_leaves_only_it/block0']['source']
comparison=rows['comparisons_in_other_expressions/block0']['source']
loop0=rows['an_incomplete_while_loop_stays_java/block0']['source']
loop1=rows['an_incomplete_while_loop_stays_java/block1']['source']
protected='client.execute(() -> { if (true) return; client.stop(); }); client.close();'
positive=execute.replace(protected,'client.execute(() -> { if (true) return; client.player.sendSystemMessage(Component.literal("inner")); }); client.player.sendSystemMessage(Component.literal("after"));')
negative=execute.replace(protected,'client.execute(() -> { if (unknown()) return; }); client.player.sendSystemMessage(Component.literal("after"));')
left=execute.replace(protected,'if (Objects.equals(1, 2) == false) return;').replace('import net.fabricmc','import java.util.Objects;\nimport net.fabricmc',1)
comparisons={'original_execute':execute,'known_execute':positive,'unknown_execute':negative,'original_comparison_unresolved':comparison,'imported_comparison':comparison.replace('import net.fabricmc','import java.util.Objects;\nimport net.fabricmc',1),'left_nested_comparison':left,'while_unknown_call':loop0,'while_unknown_update':loop1}
keys=['classes','converted','hooks','kept','key_defaults','statements']
out=[]
env={k:v for k,v in os.environ.items() if k not in ('HOPPER_RUST_BIN','HOPPER_BLOOD_NATIVE_CONVERT')}
with tempfile.TemporaryDirectory() as tmp:
    d=pathlib.Path(tmp)
    for name,source in comparisons.items():
        f=d/'Test.java'; f.write_text(source)
        a=subprocess.run([str(rust),'convert',str(d),'--library',str(up/'library'),'--json'],env=env,cwd=up,capture_output=True,text=True,check=True,timeout=30)
        b=subprocess.run([str(blood)],input=json.dumps([{'path':'Test.java','text':source}]),capture_output=True,text=True,check=True,timeout=30)
        ar,br=json.loads(a.stdout),json.loads(b.stdout);br['classes']=br['classes']['files'];br={k:br[k] for k in keys}
        out.append({'case':name,'exact':ar==br,'rust':ar,'blood':br})
    by={r['case']:r for r in out}
    assert by['original_execute']['exact']
    assert by['imported_comparison']['exact']
    assert by['original_comparison_unresolved']['blood']['converted']==0
    assert by['unknown_execute']['blood']['converted']==0
    assert by['while_unknown_call']['blood']['converted']==by['while_unknown_update']['blood']['converted']==0
    # Compile actual generated Rust fragments using local rustc and a minimal host
    # recording stub; this tests scope/precedence, not a game SDK or runtime.
    rustc=os.environ.get('RUSTC','rustc')
    compile_env=dict(os.environ)
    generated=[]
    for name,expected in [('known_execute','after\n'),('imported_comparison',''),('left_nested_comparison','')]:
        block=by[name]['blood']['hooks']['client_tick_post'][0]['lines']
        assert all(not line.strip().startswith('// TODO') for line in block)
        prefix='struct Text; impl Text {fn literal(s:&str)->String{s.into()}}\nstruct Host; impl Host {fn chat_line(&self,s:String)->Result<(),()>{println!("{}",s);Ok(())}}\nfn main(){let host=Host;\n'
        code=prefix+'\n'.join(block)+'\n}'
        file=d/'generated.rs';file.write_text(code)
        result=subprocess.run([rustc,'--edition=2021',str(file),'-o',str(d/'generated')],env=compile_env,capture_output=True,text=True,check=True,timeout=30)
        result=subprocess.run([str(d/'generated')],capture_output=True,text=True,check=True,timeout=30)
        assert result.stdout==expected,(name,result.stdout,expected)
        generated.append({'case':name,'rustc_compile':True,'expected_stdout':expected,'actual_stdout':result.stdout,'source':code})
report={'scope':'Actual linked Blood native converter vs unchanged pinned Rust CLI folder projection; generated Rust only local recording-stub execution, not game proof','cases':out,'generated_rust':generated,'exact':sum(r['exact'] for r in out),'count':len(out)}
(here/'blood/converter/scoped-execute-differential-results.json').write_text(json.dumps(report,indent=2)+'\n')
print([(r['case'],r['exact'],r['rust']['converted'],r['blood']['converted']) for r in out]);print('generated rust',len(generated))
