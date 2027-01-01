#!/usr/bin/env python3
"""Whole-source ownership and Java-copy parity against actual Rust converter/core."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for k in ('rust','blood','oracle','upstream'):p.add_argument('--'+k,required=True,type=pathlib.Path)
a=p.parse_args()
for k in ('rust','blood','oracle','upstream'):setattr(a,k,getattr(a,k).resolve())
def f(path,text):return {'path':path,'text':text}
def main(code,members='',imports=''):
 return f('Main.java','package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; '+imports+' class Main {'+members+' void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{'+code+'});}}')
def two(before,after,members='static int n;'):
 return f('Main.java','package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main {'+members+' void init(){ClientTickEvents.START_CLIENT_TICK.register(c->{'+before+'}); ClientTickEvents.END_CLIENT_TICK.register(c->{'+after+'});}}')
state=f('State.java','package demo; class State {static int ticks; static final int LIMIT=20*60;}')
fixtures={
 'private_with_other_class':[main('n++;','private static int n;'),f('Other.java','package demo; class Other {int n; void f(){n=4;}}')],
 'shared_two_ticks':[two('n++;','if(n>3)n=0;','private static int n;')],
 'shared_readonly_second_tick':[two('n++;','if(n>3)return;','private static int n;')],
 'qualified_package_state':[main('State.ticks++; if(State.ticks>State.LIMIT)State.ticks=0;'),state],
 'static_import_package_state':[main('ticks++; if(ticks>LIMIT)ticks=0;','','import static demo.State.ticks; import static demo.State.LIMIT;'),state],
 'qualified_public_constant':[main('n=Limits.LIMIT;','private static int n;','import config.Limits;'),f('Limits.java','package config; public class Limits {public static final int LIMIT=20*60;}')],
 'static_import_public_constant':[main('n=LIMIT;','private static int n;','import static config.Limits.LIMIT;'),f('Limits.java','package config; public class Limits {public static final int LIMIT=20*60;}')],
 'cross_file_qualified_write':[main('State.ticks++;'),state,f('Other.java','package demo; class Other {void reset(){State.ticks=0;}}')],
 'cross_file_static_import_write':[main('State.ticks++;'),state,f('Other.java','package demo; import static demo.State.ticks; class Other {void reset(){ticks=0;}}')],
 'cross_file_wildcard_write':[main('State.ticks++;'),state,f('Other.java','package demo; import static demo.State.*; class Other {void reset(){ticks=0;}}')],
 'cross_file_instance_style_write':[main('State.ticks++;'),state,f('Other.java','package demo; class Other {void reset(State value){value.ticks=0;}}')],
 'transaction_across_two_ticks':[two('n++;','n++;other.run(()->n=1);')],
 'singleton_instance':[f('Main.java','import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main implements ClientModInitializer {private long last=-1L; static int ticks; void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{ticks++; this.last=ticks;});}}')],
 'singleton_constructed_elsewhere':[f('Main.java','import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main implements ClientModInitializer {private long last=-1L; static int ticks; void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{ticks++; this.last=ticks;});}}'),f('Other.java','class Other {Object o=new Main();}')],
 'duplicate_and_ID_names':[main('A.n++; B.n++; ID++;','private static int ID;'),f('A.java','package demo; class A {static int n;}'),f('B.java','package demo; class B {static int n;}')],
 'logger_literal':[main('n++;','static int n; static final Logger LOG=LoggerFactory.getLogger(Main.class);')],
 'reflection_other_file':[main('n++;','static int n;'),f('Other.java','class Other {void f(){Main.class.getDeclaredFields();}}')],
 'unreachable_write':[main('if(c==null)n++;','static int n;')],
 'mutable_class_not_initializer':[main('this.n++;','private int n;')],
 'private_ref_multi_file':[f('Main.java','package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Main {private static int n; void init(){ClientTickEvents.END_CLIENT_TICK.register(this::tick);} private void tick(Minecraft c){n++;}}'),f('Other.java','package demo; class Other {}')],
 'public_mutable_not_admitted':[main('n++;','public static int n;')],
 'incomplete_lexical_source':[main('n++;','private static int n;'),f('Broken.java','class Broken { /* unclosed')],
}
# Each selected source emits one known hook, so actual Blood hook paths also expose source selection.
def copyfiles(paths):
 result=[]
 for path in paths:
  name=pathlib.PurePosixPath(path).stem;pkg=path.rsplit('/',2)[-2]
  # fixtures have a fixed package demo except explicitly nested package cases.
  if '/java/' in path:pkg=path.split('/java/',1)[1].rsplit('/',1)[0].replace('/','.')
  elif 'remappedSrc/' in path:pkg=path.split('remappedSrc/',1)[1].rsplit('/',1)[0].replace('/','.')
  result.append(f(path,'package '+pkg+'; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class '+name+' {void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{return;});}}'))
 return result
versions=["src/main/java/demo/Main.java","src/main/java/demo/Other.java","versions/1.21.9-1.21.11/src/main/java/demo/Main.java","versions/26.4/src/main/java/demo/Main.java","versions/shared/26.x/src/main/java/demo/Main.java"]
copies={
 'exact_version':(versions,'26.4','fabric'),
 'patch_version':(versions,'26.4.1','fabric'),
 'wide_version':(versions,'26.3','fabric'),
 'old_range':(versions,'1.21.10','fabric'),
 'unknown_game':(versions,'invalid','fabric'),
 'version_only_other':(["mc/1.20.1/src/main/java/demo/Old.java","mc/26.2/src/main/java/demo/Older.java","mc/26.3/src/main/java/demo/New.java","mc/27.1/src/main/java/demo/Later.java"],'26.4.1','fabric'),
 'equal_end_tie':(["versions/26.1-26.3/src/main/java/demo/A.java","versions/26.2-26.3/src/main/java/demo/A.java"],'26.4','fabric'),
 'loader_rank_fabric':(["common/src/main/java/demo/A.java","Fabric/src/main/java/demo/A.java","neoforge/src/main/java/demo/A.java","remappedSrc/demo/B.java","src/main/java/demo/B.java"],'26.3','fabric'),
 'loader_rank_neo':(["common/src/main/java/demo/A.java","Fabric/src/main/java/demo/A.java","neoforge/src/main/java/demo/A.java","remappedSrc/demo/B.java","src/main/java/demo/B.java"],'26.3','neoforge'),
 'version_like_package':(["src/main/java/demo/v1_20_1/A.java","src/main/java/demo/v1_21/A.java","lib-2.5/src/main/java/lib/A.java"],'26.4.1','fabric'),
 'varied_folder_spelling':(["fabric-1.21.9-1.21.10/src/main/java/demo/A.java","fabric-26.1-26.1.2/src/main/java/demo/A.java","legacy/src/v1_20_1/java/demo/B.java","legacy/src/v26_1/java/demo/B.java","versions/1.20.1-fabric/src/main/java/demo/C.java","versions/mc26.1/src/main/java/demo/D.java","versions/mc26.2/src/main/java/demo/D.java"],'26.1.1','fabric'),
}
def run(cmd,**kw):return json.loads(subprocess.run(cmd,text=True,capture_output=True,check=True,timeout=30,**kw).stdout)
keys=('hooks','key_defaults','classes','statements','converted','kept','settings','sunrise','variables')
shared=keys[:6]
results={}
for case,files in fixtures.items():
 with tempfile.TemporaryDirectory(prefix='own-state-diff-') as tmp:
  root=pathlib.Path(tmp);inp=root/'input';inp.mkdir();lib=root/'library';lib.mkdir()
  for src in files:(inp/src['path']).write_text(src['text'])
  rust=run([str(a.oracle),str(lib)],input=json.dumps(files))
  cli=run([str(a.rust),'convert',str(inp),'--json','--library',str(lib)],cwd=a.upstream)
  blood=run([str(a.blood)],input=json.dumps(files));blood['classes']=blood['classes']['files']
  diff=[k for k in keys if rust[k]!=blood[k]];cd=[k for k in shared if cli[k]!=blood[k]]
  results[case]={'exact':not diff,'cli_exact':not cd,'diffs':diff,'cli_diffs':cd,'oracle_cli_diffs':[k for k in shared if cli[k]!=rust[k]],'rust':{k:rust[k] for k in keys},'blood':{k:blood[k] for k in keys}}
copy_results={}
for case,(paths,game,loader) in copies.items():
 req={'files':copyfiles(paths),'game':game,'loader':loader}
 rust=run([str(a.oracle)],input=json.dumps(req))
 blood=run([str(a.blood)],input=json.dumps(req));blood['classes']=blood['classes']['files']
 actual=[x['file'] for x in blood['hooks'].get('client_tick_post',[])]
 diff=[k for k in keys if rust[k]!=blood[k]]
 copy_results[case]={'exact':not diff and actual==rust['selected_paths'],'diffs':diff,'rust_paths':rust['selected_paths'],'blood_paths':actual}
print(json.dumps({'exact':sum(v['exact'] for v in results.values()),'cli_exact':sum(v['cli_exact'] for v in results.values()),'total':len(results),'cases':results,'copy_exact':sum(v['exact'] for v in copy_results.values()),'copy_total':len(copy_results),'copies':copy_results},indent=2,ensure_ascii=False))
