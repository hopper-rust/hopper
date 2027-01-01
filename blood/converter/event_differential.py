#!/usr/bin/env python3
"""Compare actual native converter, actual Rust CLI and direct Rust library-aware core."""
import argparse,json,pathlib,subprocess,tempfile
from event_library_export import export,names
p=argparse.ArgumentParser()
for field in ('rust','blood','oracle','upstream'):p.add_argument('--'+field,required=True,type=pathlib.Path)
a=p.parse_args()
for field in ('rust','blood','oracle','upstream'):setattr(a,field,getattr(a,field).resolve())
def f(path,text):return {'path':path,'text':text}
def main(code,members='',imports=''):
 return f('Main.java','package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; '+imports+' class Main {void init(){'+code+'} '+members+'}')
def tick(code):return main('ClientTickEvents.END_CLIENT_TICK.register(client->{'+code+'});')
neo='import net.neoforged.neoforge.common.NeoForge; import net.neoforged.neoforge.client.event.ClientTickEvent; import net.neoforged.bus.api.SubscribeEvent;'
custom_maps=[
 {'class':'net.fabricmc.demo.WorldEvents','member':'STARTED','hook':'server_started'},
 {'class':'net.fabricmc.demo.WorldEvents','member':'TICKED','hook':'client_tick_post'},
 {'class':'net.fabricmc.demo.WorldEvents','member':'SAVED','hook':'server_started_twice'},
 {'class':'net.fabricmc.demo.WorldEvents','member':'MADE','hook':'register'},
 {'class':'net.neoforged.neoforge.event.demo.HitEvent$Post','member':None,'hook':'attack_entity'},
]
library_fixtures=[
 f('W.java','''import net.fabricmc.demo.WorldEvents;
import net.neoforged.neoforge.event.demo.HitEvent;
class W {
 void init(){
    WorldEvents.STARTED.register(PHASE,server->{
      int players=0;
      if(server.isDedicated()){load(server);}
    });
    WorldEvents.STARTED.register(this::started);
    WorldEvents.STARTED.register(server->W.load(server));
    WorldEvents.SAVED.register(server->load(server));
    WorldEvents.MADE.register(server->load(server));
 }
 void started(MinecraftServer server){int started=1;}
 @SubscribeEvent void hit(HitEvent.Post event){event.setCanceled(true);}
}''')
]
custom_guard=[f('W.java','''import net.fabricmc.demo.WorldEvents;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class W {void init(boolean enabled,boolean other){
 if(enabled)WorldEvents.STARTED.register(server->load(server));
 if(other){
  WorldEvents.TICKED.register(server->load(server));
  ClientTickEvents.END_CLIENT_TICK.register(client->client.player.sendSystemMessage(Component.literal("tick")));
 }
}}''')]
fixtures={
 'instance_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(this::tick);','private void tick(Minecraft c){c.player.sendSystemMessage(Component.literal("Hi"));}')],'empty'),
 'same_class_static_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(Main::tick);','private static void tick(Minecraft c){c.player.sendSystemMessage(Component.literal("Hi"));}')],'empty'),
 'cross_file_static_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(Events::tick);',imports='import handlers.Events;'),f('Events.java','package handlers; public class Events {public static void tick(Minecraft c){c.player.sendSystemMessage(Component.literal("Hi"));}}')],'empty'),
 'cross_file_same_package_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(Events::tick);'),f('Events.java','package demo; class Events {public static void tick(Minecraft c){return;}}')],'empty'),
 'duplicate_body_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(this::tick);ClientTickEvents.END_CLIENT_TICK.register(this::tick);','private void tick(Minecraft c){return;}')],'empty'),
 'state_in_private_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(this::tick);','static int ticks; private void tick(Minecraft c){ticks++;if(ticks>3)ticks=0;}')],'empty'),
 'state_reused_method':([main('ClientTickEvents.END_CLIENT_TICK.register(this::tick);tick(null);','static int ticks; private void tick(Minecraft c){ticks++;}')],'empty'),
 'ambiguous_same_arity_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(this::tick);','void tick(Minecraft c){return;} void tick(Other c){return;}')],'empty'),
 'nonstatic_class_ref':([main('ClientTickEvents.END_CLIENT_TICK.register(Main::tick);','void tick(Minecraft c){return;}')],'empty'),
 'qualified_fabric_class':([main('net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents.END_CLIENT_TICK.register(c->{return;});')],'real'),
 'explicit_static_fabric_field':([main('END_CLIENT_TICK.register(c->{return;});',imports='import static net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents.END_CLIENT_TICK;')],'real'),
 'shadowed_static_fabric_field':([main('Event END_CLIENT_TICK=other(); END_CLIENT_TICK.register(c->{return;});',imports='import static net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents.END_CLIENT_TICK;')],'empty'),
 'phased_known_fabric':([main('ClientTickEvents.END_CLIENT_TICK.register(PHASE,c->{return;});')],'empty'),
 'neo_ref_and_annotation_once':([main('NeoForge.EVENT_BUS.addListener(this::tick);','@SubscribeEvent() private void tick(ClientTickEvent.Post event){return;}',neo)],'empty'),
 'neo_cross_file_static_ref':([main('NeoForge.EVENT_BUS.addListener(Events::tick);',imports=neo+' import handlers.Events;'),f('Events.java','package handlers; import net.neoforged.neoforge.client.event.ClientTickEvent; public class Events {public static void tick(ClientTickEvent.Post event){return;}}')],'empty'),
 'neo_typed_lambda':([main('NeoForge.EVENT_BUS.addListener((ClientTickEvent.Post e)->{return;});',imports=neo)],'empty'),
 'neo_explicit_class_arg':([main('NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class,e->{return;});',imports=neo)],'empty'),
 'neo_priority_annotation_retained':([main('','@SubscribeEvent(priority=EventPriority.HIGH) void tick(ClientTickEvent.Post e){return;}',neo)],'empty'),
 'official_chunk_library_only':([f('C.java','import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientChunkEvents; class C {void init(){ClientChunkEvents.CHUNK_LOAD.register((level,chunk)->{handle(chunk);});}}')],'real'),
 'official_neo_tick_library_only':([f('C.java','import net.neoforged.bus.api.SubscribeEvent; import net.neoforged.neoforge.event.tick.PlayerTickEvent; class C {@SubscribeEvent void tick(PlayerTickEvent.Post e){handle(e);}}')],'real'),
 'custom_library_only':(library_fixtures,'custom'),
 'shared_library_guard':(custom_guard,'custom'),
 'command_ref':([main('ClientCommandRegistrationCallback.EVENT.register(this::commands);','void commands(CommandDispatcher d,RegistryAccess a){d.register(ClientCommands.literal("hello").executes(c->{return 1;}));}', 'import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback; import net.fabricmc.fabric.api.client.command.v2.ClientCommands;')],'empty'),
 'player_level_alias':([tick('LocalPlayer p=client.player; ClientLevel level=client.level; if(p==null||level==null)return; p.sendSystemMessage(Component.literal("Hi")); p.connection.sendCommand("spawn");')],'empty'),
 'player_alias_escape':([tick('LocalPlayer p=client.player; consume(p); p.sendSystemMessage(Component.literal("Hi"));')],'empty'),
 'client_presence_simplification':([tick('if(client==null||client.level==null)return; if(client!=null&&client.getConnection()!=null&&!client.isPaused())client.player.sendSystemMessage(Component.literal("a")); if(null==client.world||client.player==null||client.isPaused())return; if(client==null)return;')],'empty'),
 'received_message_again':([f('A.java','import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents; class A {void init(){ClientReceiveMessageEvents.GAME.register((message,overlay)->Minecraft.getInstance().player.sendSystemMessage(message));}}')],'empty'),
}
def run(cmd,**kw):return json.loads(subprocess.run(cmd,text=True,capture_output=True,check=True,timeout=30,**kw).stdout)
shared=('hooks','key_defaults','classes','statements','converted','kept')
keys=shared+('settings','sunrise','variables')
official_maps=export(a.upstream/'library',names(a.upstream/'core/data/hooks.txt'))
results={}
for case,(files,mode) in fixtures.items():
 with tempfile.TemporaryDirectory(prefix='hopper-event-diff-') as tmp:
  root=pathlib.Path(tmp); inp=root/'input';inp.mkdir(); lib=root/'library';lib.mkdir()
  for src in files:(inp/src['path']).write_text(src['text'])
  if mode=='real':lib=a.upstream/'library';maps=official_maps
  elif mode=='custom':
   maps=custom_maps
   for i,m in enumerate(maps):
    text='[from]\nloader="fabric"\nclass='+json.dumps(m['class'])+'\n'+('member='+json.dumps(m['member'])+'\n' if m['member'] is not None else '')+'[to]\nhook='+json.dumps(m['hook'])+'\n[info]\nstatus="direct"\nnotes="test"\nsince_api="0.2"\n'
    (lib/f'{i:03}.toml').write_text(text)
  else:maps=[]
  oracle=run([str(a.oracle),str(lib)],input=json.dumps(files))
  cli=run([str(a.rust),'convert',str(inp),'--json','--library',str(lib)],cwd=a.upstream)
  blood=run([str(a.blood)],input=json.dumps({'files':files,'event_hooks':maps}))
  blood['classes']=blood['classes']['files']
  different=[k for k in keys if blood[k]!=oracle[k]]
  cli_different=[k for k in shared if blood[k]!=cli[k]]
  results[case]={'exact':not different,'cli_exact':not cli_different,'diffs':different,'cli_diffs':cli_different,'oracle_cli_diffs':[k for k in shared if oracle[k]!=cli[k]],'rust':{k:oracle[k] for k in keys},'blood':{k:blood[k] for k in keys},'maps':mode}
print(json.dumps({'exact':sum(v['exact'] for v in results.values()),'cli_exact':sum(v['cli_exact'] for v in results.values()),'total':len(results),'official_event_mappings':len(official_maps),'cases':results},ensure_ascii=False,indent=2))
