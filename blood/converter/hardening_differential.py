#!/usr/bin/env python3
"""Actual Rust CLI/core versus native Blood for focused listener/state hardening."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
for n in ('rust','blood','oracle','upstream'):p.add_argument('--'+n,required=True,type=pathlib.Path)
a=p.parse_args()
for n in ('rust','blood','oracle','upstream'):setattr(a,n,getattr(a,n).resolve())
def f(text):return [{'path':'Main.java','text':text}]
tick='import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;'
hud='import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;'
life='import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientLifecycleEvents;'
registry='import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry; import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;'
neo='import net.neoforged.neoforge.common.NeoForge; import net.neoforged.neoforge.client.event.ClientTickEvent; import net.neoforged.neoforge.client.event.RenderGuiEvent; import net.neoforged.bus.api.SubscribeEvent;'
fixtures={
 'shared_tick_hud':(f(tick+hud+'class Main {private static boolean enabled=true; void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{enabled=!enabled;});HudRenderCallback.EVENT.register((graphics,delta)->{if(enabled)graphics.fill(1,2,3,4,0xFFFFFFFF);});}}'),False),
 'shared_lifecycle_tick':(f(tick+life+'class Main {private static int n; void init(){ClientLifecycleEvents.CLIENT_STARTED.register(c->{n=4;});ClientTickEvents.END_CLIENT_TICK.register(c->{n++;});ClientLifecycleEvents.CLIENT_STOPPING.register(c->{n=0;});}}'),False),
 'shared_hud_registry_sunrise_layer':(f(tick+registry+'class Main {private static boolean enabled;void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{enabled=!enabled;}); HudElementRegistry.attachElementAfter(VanillaHudElements.ARMOR_BAR,Identifier.fromNamespaceAndPath("x","y"),(graphics,delta)->{if(enabled)graphics.fill(0,0,1,1,0xFFFFFFFF);});}}'),False),
 'shared_neo_tick_render':(f(neo+'class Main {private static boolean enabled;void init(){NeoForge.EVENT_BUS.addListener((ClientTickEvent.Post e)->{enabled=!enabled;});NeoForge.EVENT_BUS.addListener((RenderGuiEvent.Post e)->{if(enabled)e.getGuiGraphics().fill(0,0,1,1,0xFFFFFFFF);});}}'),False),
 'private_neo_annotation_state':(f(neo+'class Main {private static int n;@SubscribeEvent private void tick(ClientTickEvent.Post event){n++;}}'),False),
 'shared_chat_allow_state':(f(tick+'import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents; class Main {private static boolean enabled; void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{enabled=!enabled;});ClientReceiveMessageEvents.ALLOW_GAME.register((message,overlay)->{return enabled;});}}'),False),
 'private_neo_ref_state':(f(neo+'class Main {private static int n;void init(){NeoForge.EVENT_BUS.addListener(this::tick);}private void tick(ClientTickEvent.Post e){n++;}}'),False),
 'render_mutation_rolls_back':(f(tick+hud+'class Main {static int n;void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{n++;});HudRenderCallback.EVENT.register((graphics,delta)->{n++;});}}'),False),
 'annotated_and_referenced_state_uncertain':(f(neo+'class Main {static int n;void init(){NeoForge.EVENT_BUS.addListener(this::tick);}@SubscribeEvent private void tick(ClientTickEvent.Post e){n++;}}'),False),
 'shadowed_known_event_class':(f(tick+'class Main {void init(){Other ClientTickEvents=getOther();ClientTickEvents.END_CLIENT_TICK.register(c->{return;});}}'),False),
 'mismatched_explicit_neo_type':(f(neo+'class Main {void init(){NeoForge.EVENT_BUS.addListener(ClientTickEvent.Post.class,(ClientTickEvent.Pre e)->{return;});}}'),False),
 'library_nonprimitive_method_ref':(f('import net.fabricmc.fabric.api.event.player.AttackEntityCallback;class Main {void init(){AttackEntityCallback.EVENT.register(this::attack);} private InteractionResult attack(Player player){return InteractionResult.PASS;}}'),True),
}
keys=('hooks','key_defaults','classes','statements','converted','kept','settings','sunrise','variables')
shared=keys[:6]
def run(cmd,**kw):return json.loads(subprocess.run(cmd,text=True,capture_output=True,check=True,timeout=30,**kw).stdout)
result={}
for name,(files,mapped) in fixtures.items():
 with tempfile.TemporaryDirectory(prefix='hardening-diff-') as td:
  d=pathlib.Path(td);inp=d/'input';inp.mkdir();lib=d/'library';lib.mkdir()
  for src in files:(inp/src['path']).write_text(src['text'])
  maps=[]
  if mapped:
   maps=[{'class':'net.fabricmc.fabric.api.event.player.AttackEntityCallback','member':'EVENT','hook':'attack_entity'}]
   (lib/'entry.toml').write_text('[from]\nloader="fabric"\nclass="net.fabricmc.fabric.api.event.player.AttackEntityCallback"\nmember="EVENT"\n[to]\nhook="attack_entity"\n[info]\nstatus="direct"\nnotes="test"\nsince_api="0.2"\n')
  rust=run([str(a.oracle),str(lib)],input=json.dumps(files))
  cli=run([str(a.rust),'convert',str(inp),'--json','--library',str(lib)],cwd=a.upstream)
  blood=run([str(a.blood)],input=json.dumps({'files':files,'event_hooks':maps}));blood['classes']=blood['classes']['files']
  diff=[k for k in keys if rust[k]!=blood[k]];cli_diff=[k for k in shared if cli[k]!=blood[k]]
  result[name]={'exact':not diff,'cli_exact':not cli_diff,'diffs':diff,'cli_diffs':cli_diff,'oracle_cli_diffs':[k for k in shared if rust[k]!=cli[k]],'rust':{k:rust[k] for k in keys},'blood':{k:blood[k] for k in keys}}
print(json.dumps({'exact':sum(v['exact'] for v in result.values()),'cli_exact':sum(v['cli_exact'] for v in result.values()),'total':len(result),'cases':result},indent=2,ensure_ascii=False))
