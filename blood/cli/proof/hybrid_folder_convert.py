#!/usr/bin/env python3
"""Real unchanged Hopper Rust CLI vs native nested Java directory command; offline."""
import argparse,json,pathlib,re,subprocess,tempfile,os
p=argparse.ArgumentParser();p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--rust',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
base=pathlib.Path(__file__).resolve().parents[3];lib=base/'library'
source=(base/'core/src/convert/tests.rs').read_text()
cases=["key_loop_in_a_tick","audit_h11_colliding_source_keys_get_distinct_ids","chat_and_null_checks","hud_drawing_and_messages","hud_elements_by_layer","join_and_leave","more_client_rules","neoforge_subscribed_tick","neoforge_add_listener_draws","neoforge_chat_cancel_and_guard","neoforge_hud_layers","an_event_registration_under_a_condition_stays_java","a_command_registration_callback_under_a_condition_stays_java","a_registration_keeps_its_outer_conditions","a_registration_in_a_catch_keeps_the_try","a_shared_registration_guard_is_written_once_per_hook","client_commands","a_quoted_command_argument_is_not_a_word","a_command_argument_named_like_rusts_own_words","neoforge_lazy_key_mapping"]
fixtures={}
for name in cases:
 m=re.search(r'fn '+name+r'\(\) \{\s*let c = run\(r#"(.*?)"#\);',source,re.S)
 assert m,name
 fixtures[name]={'src/client/java/demo/Test.java':m[1]}
fixtures.update({
 'empty_folder':{},
 'empty_java':{'src/demo/A.java':''},
 'nested_sorted_files':{'z/Z.java':'class Z {}','src/main/java/A.java':'class A {}','src/client/B.java':'class B {}'},
 'two_independent_ticks':{
     'z/Z.java':'import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class Z { void init(){ ClientTickEvents.END_CLIENT_TICK.register(client -> { if (client.isPaused()) return; }); } }',
     'a/A.java':'import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class A { void init(){ ClientTickEvents.END_CLIENT_TICK.register(client -> { if (client.isPaused()) return; }); } }',
 },
 'unrecognized_source':{'src/demo/Unknown.java':'import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; class T { void init(){ ClientTickEvents.END_CLIENT_TICK.register(client -> { unknownBehaviour(); }); } }'},
 'library_event':{'src/demo/Event.java':'import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents; class T { void init(){ ServerLifecycleEvents.SERVER_STARTED.register(server -> { server.getPlayerList().reloadResources(); }); } }'},
})
def run(exe,verb,d,as_json,library=lib,env=None):
 args=[str(exe.resolve()),verb,str(d),'--library',str(library)]
 if as_json:args.append('--json')
 return subprocess.run(args,cwd=base,capture_output=True,text=True,timeout=120,env=env)
rows=[];guards=[]
with tempfile.TemporaryDirectory(prefix='hopper-folder-convert-') as t:
 work=pathlib.Path(t)
 for n,files in fixtures.items():
  d=work/n;d.mkdir()
  for rel,src in files.items():
   p=d/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(src)
  (d/'ignored.txt').write_text('not Java')
  (d/'Ignored.JAVA').write_text('not lower-case Java suffix')
  r=run(a.rust,'convert',d,True);b=run(a.blood,'convert',d,True,env={k:v for k,v in os.environ.items() if k not in ['HOPPER_RUST_BIN','HOPPER_BLOOD_NATIVE_CONVERT']})
  assert r.returncode==b.returncode==0,(n,r.stderr,b.stderr)
  x=json.loads(r.stdout);y=json.loads(b.stdout);assert x.keys()==y.keys(),(n,x.keys(),y.keys());diff=[k for k in x if x[k]!=y[k]]
  rt=run(a.rust,'convert',d,False);bt=run(a.blood,'convert',d,False,env={k:v for k,v in os.environ.items() if k not in ['HOPPER_RUST_BIN','HOPPER_BLOOD_NATIVE_CONVERT']})
  assert rt.returncode==bt.returncode==0 and 'Native Blood conversion analysis only' in b.stderr and 'not a complete port' in bt.stderr
  rows.append({'case':n,'files':len(files),'json_fields_exact':not diff,'json_text_exact':r.stdout==b.stdout,'text_report_exact':rt.stdout==bt.stdout,'different_json_fields':diff,'rust_converted':x['converted'],'blood_converted':y['converted'],'rust_kept':x['kept'],'blood_kept':y['kept'],'explicit_analysis_notice':True})
 for name,create in [('nonexistent',lambda d:None),('source_symlink',lambda d:d.symlink_to(work/'empty_folder',target_is_directory=True)),('nested_symlink',lambda d:(d.mkdir(),(d/'foreign.java').symlink_to(work/'unrecognized_source'/'src/demo/Unknown.java'))),('invalid_utf8',lambda d:(d.mkdir(),(d/'Bad.java').write_bytes(b'\xff'))),('oversized_java',lambda d:(d.mkdir(),(d/'Huge.java').write_bytes(b'x'*1048577))),('not_directory',lambda d:d.write_text('not a directory'))]:
  d=work/name;create(d);x=run(a.blood,'convert-native',d,True);guards.append({'case':name,'pass':x.returncode==1 and not x.stdout,'stderr':x.stderr.strip()})
 import os
 opt=run(a.blood,'convert',work/'empty_folder',True,env=os.environ|{'HOPPER_BLOOD_NATIVE_CONVERT':'native'})
 direct=run(a.blood,'convert-native',work/'empty_folder',True)
 guards.append({'case':'explicit original verb native opt-in','pass':opt.returncode==0 and opt.stdout==direct.stdout and 'Native Blood conversion analysis only' in opt.stderr})
 fallback=run(a.blood,'convert',work/'empty_folder',True,env=os.environ|{'HOPPER_RUST_BIN':str(a.rust.resolve()),'HOPPER_BLOOD_NATIVE_CONVERT':'rust'})
 original=run(a.rust,'convert',work/'empty_folder',True)
 guards.append({'case':'explicit original Rust compatibility still works','pass':fallback.returncode==0 and fallback.stdout==original.stdout})
summary={'cases':len(rows),'exact_json_fields':sum(x['json_fields_exact'] for x in rows),'exact_json_bytes':sum(x['json_text_exact'] for x in rows),'exact_text_reports':sum(x['text_report_exact'] for x in rows),'guard_count':len(guards),'guards_passed':sum(x['pass'] for x in guards),'rows':rows,'guards':guards,'boundary':'The native analysis projection matches original CLI on the exact subset; converter semantic differences are listed and no complete mod is claimed.'}
a.out.write_text(json.dumps(summary,indent=2)+'\n');print({k:v for k,v in summary.items() if k not in ('rows','guards')})
assert all(x['pass'] for x in guards) and summary['exact_json_fields']>=10 and summary['exact_text_reports']>=10
