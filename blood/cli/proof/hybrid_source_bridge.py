#!/usr/bin/env python3
"""Offline current Hopper source-port bridge: compare actual native CLI outputs."""
import argparse,hashlib,json,os,pathlib,subprocess,zipfile
p=argparse.ArgumentParser()
for k in ('candidate','baseline','fixture','work','output'):
 p.add_argument('--'+k,type=pathlib.Path,required=True)
a=p.parse_args();root=pathlib.Path(__file__).resolve().parents[3];a.work.mkdir(parents=True,exist_ok=True)
sha=lambda f:hashlib.sha512(f.read_bytes()).hexdigest()
j=a.fixture/'original.jar';s=a.fixture/'source.zip'
manifest=json.loads((a.fixture/'manifest.json').read_text())
assert manifest['synthetic'] and sha(j)==manifest['jar_sha512'] and sha(s)==manifest['source_sha512']
with zipfile.ZipFile(s) as ar:
 member=next(n for n in ar.namelist() if n.endswith('/demo/Main.java'))
 notice=ar.read(next(n for n in ar.namelist() if n.endswith('/LICENSE')))
def variant(name,java):
 out=a.work/(name+'.zip')
 with zipfile.ZipFile(s) as original, zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as changed:
  for i in original.infolist():changed.writestr(i,java.encode() if i.filename==member else original.read(i))
 return out
# Deliberately use the same synthetic JAR outer class for additional source-selection
# tests. These variants test selected source conversion only, not JAR/Java bytecode equivalence.
prefix='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
private boolean yes(boolean b){return b;}
private String message(){return "Native bridge fixture";}
@Override public void onInitializeClient(){
ClientTickEvents.END_CLIENT_TICK.register(c->{'''
positive=variant('proved-return', prefix+'if(yes(true)) c.player.sendSystemMessage(Component.literal(message()));'+ '});}}')
negative=variant('unknown-effect',prefix+'if(yes(true)) c.player.sendSystemMessage(Component.literal(message())); Unknown.call();'+'});}}')
env={k:v for k,v in os.environ.items() if k not in ('HOPPER_RUST_BIN','HOPPER_BLOOD_GENERATOR_BIN','HOPPER_BLOOD_NATIVE_PORT','HOPPER_BLOOD_NATIVE_CONVERT')}
env.update(HOPPER_BLOOD_CORE_DATA_DIR=str(root/'core/data'),HTTP_PROXY='http://127.0.0.1:1',HTTPS_PROXY='http://127.0.0.1:1',ALL_PROXY='http://127.0.0.1:1')
rows=[]
for target,commit in [('horizon','b7fad5b4222906033b3a3621924169e9256b1eee'),('sunrise','814d486a73389a36d02a4e5b1e04e43edd13a439')]:
 for case,source in [('existing',s),('proved-return',positive),('unknown-effect',negative)]:
  outputs={}
  for label,binary in [('baseline',a.baseline),('candidate',a.candidate)]:
   out=a.work/f'{target}-{case}-{label}'
   if out.exists():raise RuntimeError(f'output exists: {out}')
   command=[str(binary.resolve()),'port-source',str(j),'--license','MIT','--jar-sha512',sha(j),'--source-archive',str(source),'--source-sha512',sha(source),'--source-license','MIT','--source-url',manifest['source_url'],'--target',target,'--build',commit,'--library',str(root/'library'),'--out',str(out)]
   run=subprocess.run(command,cwd=root,env=env,text=True,capture_output=True,timeout=120)
   result={'returncode':run.returncode,'stderr':run.stderr}
   if run.returncode==0:
    receipt=json.loads((out/'NOTICE-SOURCE-STARTER.json').read_text())
    code=(out/'src/lib.rs').read_text()
    result.update(code=code,license_preserved=(out/'source-notices/LICENSE').read_bytes()==notice,
      source_receipt=receipt,source_only=not any(f.suffix in ('.so','.dll','.dylib','.hmod','.smod','.wasm','.class') for f in out.rglob('*') if f.is_file()),
      notices_ok=receipt['source_archive_sha512']==sha(source) and receipt['original_jar_sha512']==sha(j) and receipt['complete'] is False and receipt['sdk_compilation_verified'] is False and receipt['source_bytecode_verified'] is False and receipt['gameplay_verified'] is False)
   outputs[label]=result
  before,after=outputs['baseline'],outputs['candidate']
  passed=False
  if all(r['returncode']==0 and r['license_preserved'] and r['source_only'] and r['notices_ok'] for r in outputs.values()):
   if case=='existing':passed=before['code']==after['code'] and 'Autoport fixture' in after['code']
   elif case=='proved-return':passed='TODO (Java)' in before['code'] and 'host.chat_line(Text::literal("Native bridge fixture"))' in after['code'] and 'TODO (Java)' not in after['code']
   else:passed=before['code']==after['code'] and 'TODO (Java)' in after['code']
  rows.append(dict(target=target,case=case,passed=passed,outputs=outputs))
report=dict(scope='Current Blood native source-port CLI, independently digested synthetic archives and actual selected outer class; extra source variants are not compiled counterparts of reused synthetic JAR. Generated Rust source only; no package/game/bytecode equivalence claims.',
            baseline_sha512=sha(a.baseline),candidate_sha512=sha(a.candidate),total=len(rows),passed=sum(r['passed'] for r in rows),rows=rows)
a.output.write_text(json.dumps(report,indent=2)+'\n')
print('Source port bridge:',[(x['target'],x['case'],x['passed']) for x in rows])
raise SystemExit(0 if report['passed']==report['total'] else 1)
