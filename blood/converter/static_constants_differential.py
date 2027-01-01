#!/usr/bin/env python3
"""Replay actual c059; verify Java f32 width and constant semantics with JVM and emitted Rust."""
import json, subprocess, pathlib, tempfile, os, sys
here=pathlib.Path(__file__).resolve().parent
capture=pathlib.Path(os.environ['HOPPER_CONSTANT_CAPTURE']).resolve()
files=json.loads((capture/'capture.json').read_text())['files']
original=json.loads((capture/'rust.stdout.json').read_text());before=json.loads((capture/'blood.stdout.json').read_text())
binary=pathlib.Path(sys.argv[1]).resolve()
def native(files):
    p=subprocess.run([str(binary)],input=json.dumps(files),capture_output=True,text=True,check=True,timeout=30)
    q=json.loads(p.stdout); q['classes']=q['classes']['files'];return {k:q[k] for k in ['classes','converted','hooks','kept','key_defaults','statements']}
after=native(files)
assert before['converted']==0 and original['converted']==after['converted']==4 and original['statements']==after['statements']==5
lines=after['hooks']['client_tick_post'][0]['lines']
assert lines[-1]=='// TODO (Java): foo(own + Y);'
assert 'f32' in lines[1] and 'f32' in lines[2]
edge_source='''import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Main { static final float ZERO=-0.0f; static final float EDGE=16777217; static final double D=2.0f; static final int WRAP=100000*100000;
void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{if(1 / ZERO < 0 && EDGE == 16777216.0f && D == 2.0) client.player.sendSystemMessage(Component.literal("edge" + WRAP));});}}'''
edge=native([{'path':'Edge.java','text':edge_source}]);assert edge['converted']==edge['statements']==2
prefix='struct Text; impl Text {fn literal<S: Into<String>>(s:S)->String{s.into()}}\nstruct Host; impl Host {fn chat_line(&self,s:String)->Result<(),()>{println!("{}",s);Ok(())}}\nfn main(){let host=Host;\n'
env=dict(os.environ)
rustc=os.environ.get('RUSTC','rustc')
java_base='''class ConstantRunner { static final int LIMIT=20*60; static final float SIZE=2; static final String NAME="a"; public static void main(String[] args){System.out.println(NAME+LIMIT);float half=1/SIZE;if(half>ConstantRunner.LIMIT)return;System.out.println("tail");}}'''
java_edge='''class ConstantRunner { static final float ZERO=-0.0f; static final float EDGE=16777217; static final double D=2.0f; static final int WRAP=100000*100000; public static void main(String[] args){if(1/ZERO<0 && EDGE==16777216.0f && D==2.0)System.out.println("edge"+WRAP);}}'''
proofs=[]
with tempfile.TemporaryDirectory() as tmp:
    d=pathlib.Path(tmp)
    for name,rs_lines,java_code,tail in [
        ('c059_candidate',lines,java_base,True),('c059_original',original['hooks']['client_tick_post'][0]['lines'],java_base,True),('f32_signed_zero_wrap_rounding',edge['hooks']['client_tick_post'][0]['lines'],java_edge,False)]:
        rs=prefix+'\n'.join(rs_lines)+('\nprintln!("tail");' if tail else '')+'\n}'
        (d/'Fragment.rs').write_text(rs);(d/'ConstantRunner.java').write_text(java_code)
        subprocess.run([rustc,'--edition=2021',str(d/'Fragment.rs'),'-o',str(d/'run')],env=env,capture_output=True,text=True,check=True,timeout=30)
        r=subprocess.run([str(d/'run')],capture_output=True,text=True,check=True,timeout=30)
        j=subprocess.run(['java',str(d/'ConstantRunner.java')],capture_output=True,text=True,check=True,timeout=30)
        assert r.stdout==j.stdout,(name,r.stdout,j.stdout)
        proofs.append({'case':name,'rustc_compile':True,'jvm_source_execute':True,'rust_stdout':r.stdout,'jvm_stdout':j.stdout,'rust_fragment':rs,'java_harness':java_code})
report={'scope':'Actual linked native converter of captured original c059; actual local Java source JVM vs emitted Rust fragment with recording host stub (not game proof)','c059_original':original,'c059_before':before,'c059_after':after,'c059_exact_json':after==original,'f32_edge':edge,'proofs':proofs}
(here/'static-constants-differential-results.json').write_text(json.dumps(report,indent=2)+'\n')
print('c059 before',before['converted'],'after',after['converted'],'original',original['converted'],'statements',after['statements'],'exact',after==original)
print('JVM/Rust exact behavior:',[(x['case'],x['rust_stdout']) for x in proofs])
