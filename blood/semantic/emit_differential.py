#!/usr/bin/env python3
import argparse,hashlib,pathlib,subprocess,json
p=argparse.ArgumentParser()
p.add_argument("--blood-bin",required=True);p.add_argument("--rust-bin",required=True);p.add_argument("--output",required=True)
opt=p.parse_args()
EM=opt.blood_bin;OR=opt.rust_bin
tickimp='import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.client.Minecraft; import net.minecraft.network.chat.Component;'
hudimp='import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry; import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements; import net.minecraft.resources.Identifier; import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback; import net.minecraft.client.gui.GuiGraphicsExtractor; import net.minecraft.client.DeltaTracker;'
def single(imports,decl):return [{'path':'Main.java','text':imports+' class Main {'+decl+'}'}]
def tick(body,event='END_CLIENT_TICK',extra=''):return single(tickimp,extra+' void init(){ClientTickEvents.'+event+'.register(client->{'+body+'});}')
def layer(action,layer='ARMOR_BAR',body='g.fill(0,0,4,4,0xFF000000);',factory='Identifier.fromNamespaceAndPath("x","a")'):
 arg=(f'VanillaHudElements.{layer},' if action.startswith('attach') else '')+factory+', (g,d)->{'+body+'}'
 return 'HudElementRegistry.'+action+'('+arg+');'
cases={
'start':tick('client.player.sendSystemMessage(Component.literal("Hello"));','START_CLIENT_TICK'),
'three_actions':tick('client.player.sendOverlayMessage(Component.literal("Overlay"));client.gui.setOverlayMessage(Component.literal("Again"),false);client.getConnection().sendChat("Hi");client.gui.setScreen(null);'),
'guard':tick('if(client.player!=null){client.player.sendSystemMessage(Component.literal("Hi"));}'),
'guard_else':tick('if(client.player==null){client.getConnection().sendChat("Hi");}else{client.player.sendSystemMessage(Component.literal("Else"));}'),
'early':tick('if(client.player==null)return;client.player.sendSystemMessage(Component.literal("Hi"));'),
'this-ref':single(tickimp,'private void callback(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));} void init(){ClientTickEvents.END_CLIENT_TICK.register(this::callback);}'),
'static-local':single(tickimp,'static void callback(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));} void init(){ClientTickEvents.END_CLIENT_TICK.register(Main::callback);}'),
'negative':single(hudimp,'void init(){HudRenderCallback.EVENT.register((g,d)->{g.fill(-1,2,4,9,0xFF123456);});}'),
'before_chat':single(hudimp,'void init(){'+layer('attachElementBefore','CHAT')+'}'),
'addFirst':single(hudimp,'void init(){'+layer('addFirst')+'}'),
'addLast':single(hudimp,'void init(){'+layer('addLast')+'}'),
'id_parse':single(hudimp,'void init(){'+layer('attachElementAfter','FOOD_BAR',factory='Identifier.parse("x:a")')+'}'),
'mixed_layer':single(hudimp,'void init(){'+layer('attachElementAfter','ARMOR_BAR')+layer('attachElementAfter','CHAT')+'}'),
'expr_lambda':single(hudimp,'void init(){HudRenderCallback.EVENT.register((g,d)->g.fill(1,2,4,8,0xFF000000));}'),
'typed_lambda':single(hudimp,'void init(){HudRenderCallback.EVENT.register((GuiGraphicsExtractor g,DeltaTracker d)->{g.fill(1,2,4,8,0xFF000000);});}'),
'helper_args':tick('helper(client,"Hi");',extra='private void helper(Minecraft client,String s){client.player.sendSystemMessage(Component.literal(s));}'),
'unsupported':tick('client.player.sendSystemMessage(Component.literal("Hi"));Unknown.call();'),
'constructor_side_effect':single(tickimp,'void init(){ClientTickEvents.END_CLIENT_TICK.register(new Main()::callback);} private void callback(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));}'),
'static_init':single(tickimp,'static{Unknown.call();} static void callback(Minecraft client){client.player.sendSystemMessage(Component.literal("Hi"));} void init(){ClientTickEvents.END_CLIENT_TICK.register(Main::callback);}'),
'conditional':single(tickimp,'void init(boolean yes){if(yes){ClientTickEvents.END_CLIENT_TICK.register(client->{client.player.sendSystemMessage(Component.literal("Hi"));});}}'),
'wrong_import':single('import fake.ClientTickEvents; import net.minecraft.network.chat.Component;','void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{client.player.sendSystemMessage(Component.literal("Hi"));});}'),
'overload':single(tickimp,'private void draw(Minecraft c){c.player.sendSystemMessage(Component.literal("x"));} private void draw(String c){} void init(){ClientTickEvents.END_CLIENT_TICK.register(this::draw);}'),
'complex_rect':single(hudimp,'void init(){HudRenderCallback.EVENT.register((g,d)->{g.fill(1+2,2,4,8,0xFF000000);});}'),
'recursive':tick('loop(client);',extra='private void loop(Minecraft c){loop(c);}'),
}
def run(bin,f):
 p=subprocess.run([bin],input=json.dumps(f),text=True,capture_output=True,check=True);return json.loads(p.stdout)

# Official source-game API shapes; the independent JDK fixture compiles both.
hud_main={"path":"demo/Main.java","text":'package demo; import net.fabricmc.api.ClientModInitializer; import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry; import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements; import net.minecraft.resources.Identifier; import demo.util.Helper; public final class Main implements ClientModInitializer {@Override public void onInitializeClient(){HudElementRegistry.attachElementAfter(VanillaHudElements.ARMOR_BAR,Identifier.fromNamespaceAndPath("x","a"),Helper::draw);}}'}
hud_binary={"path":"demo/util/Helper.java","text":'package demo.util; import net.minecraft.client.gui.GuiGraphicsExtractor; import net.minecraft.client.DeltaTracker; public final class Helper {public static void draw(GuiGraphicsExtractor graphics,DeltaTracker delta){graphics.fill(0,0,4,4,0xFF000000);}}'}
hud_unary={"path":"demo/util/Helper.java","text":'package demo.util; import net.minecraft.client.gui.GuiGraphicsExtractor; public final class Helper {public static void draw(GuiGraphicsExtractor graphics){graphics.fill(0,0,4,4,0xFF000000);}}'}
cases["cross_file_26_3"]=[hud_main,hud_binary]
cases["cross_file_tick"]=[
 {"path":"demo/Main.java","text":'package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import demo.util.Helper; import net.minecraft.client.Minecraft; import net.minecraft.network.chat.Component; class Main {private void greet(Minecraft mc,String text){if(mc.player==null)return; mc.player.sendSystemMessage(Component.literal(text));} void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{greet(client,"Hi");Helper.more(client);});}}'},
 {"path":"demo/util/Helper.java","text":'package demo.util; import net.minecraft.client.Minecraft; import net.minecraft.network.chat.Component; public final class Helper {public static void more(Minecraft client){client.player.sendSystemMessage(Component.literal("More"));}}'}
]
cases["plain_hud_lambda"]=single(hudimp,'void init(){HudRenderCallback.EVENT.register((g,d)->{g.fill(1,2,11,12,0xFF000000);});}')
cases["shadowed_component"]=single(tickimp,'static class Component{static Component literal(String x){return null;}} void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{c.player.sendSystemMessage(Component.literal("Hi"));});}')
cases["shadowed_registry"]=single(tickimp,'class X{void register(Object o){}} class Events{X END_CLIENT_TICK;} Events ClientTickEvents; void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{c.player.sendSystemMessage(Component.literal("Hi"));});}')
refuse={"unsupported","constructor_side_effect","static_init","conditional","wrong_import","overload","complex_rect","recursive","shadowed_component","shadowed_registry"}
keys=("hooks","sunrise","converted","statements","kept")
def blood(files,version=""):
    return run(EM,{"mode":"emit","source_game":version,"files":files})
rows=[]
for name,files in cases.items():
    version="26.3" if name=="cross_file_26_3" else ""
    a=blood(files,version);b=run(OR,files)
    assert not a["complete"], (name,a)
    if name in refuse:
        assert a["emitted"]==0 and not a["hooks"] and not a["sunrise"],(name,a)
        status="conservative_refusal"
    else:
        assert a["emitted"]>0 and not a["gaps"],(name,a)
        assert all(a[k]==b[k] for k in keys),(name,a,b)
        status="exact"
    rows.append({"case":name,"status":status,"source_game":version,"files":files,"blood":a,"upstream":{k:b[k] for k in keys}})
unary=blood([hud_main,hud_unary],"26.4.1")
older=blood([hud_main,hud_binary],"26.3")
upstream=run(OR,[hud_main,hud_unary])
assert not upstream["hooks"] and upstream["converted"]==0
assert all(unary[k]==older[k] for k in keys) and unary["emitted"]==1 and not unary["gaps"]
rows.append({"case":"cross_file_26_4_1_unary","status":"new_verified_api_shape","source_game":"26.4.1","files":[hud_main,hud_unary],"blood":unary,"upstream":{k:upstream[k] for k in keys}})
for name,files,version in [
 ("binary_on_26_4_1",[hud_main,hud_binary],"26.4.1"),
 ("unary_on_26_3",[hud_main,hud_unary],"26.3"),
 ("unverified_source_game",[hud_main,hud_unary],"99"),
 ("malformed_source",[{"path":"Main.java","text":tickimp+' class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{c.player.sendSystemMessage(Component.literal("Hi"));});}'}],"")
]:
    a=blood(files,version)
    assert a["emitted"]==0 and a["gaps"] and not a["complete"],(name,a)
    rows.append({"case":name,"status":"conservative_refusal","source_game":version,"files":files,"blood":a})
both=dict(hud_unary)
both["text"]='package demo.util; import net.minecraft.client.gui.GuiGraphicsExtractor; import net.minecraft.client.DeltaTracker; public final class Helper {public static void draw(GuiGraphicsExtractor g){g.fill(0,0,4,4,0xFF000000);}public static void draw(GuiGraphicsExtractor g,DeltaTracker d){g.fill(1,1,4,4,0xFF000000);}}'
a=blood([hud_main,both])
assert a["emitted"]==0 and a["gaps"]
assert blood([hud_main,both],"26.4.1")["emitted"]==1 and blood([hud_main,both],"26.3")["emitted"]==1
rows.append({"case":"overload_requires_source_game","status":"conservative_refusal","files":[hud_main,both],"blood":a})
summary={t:sum(r["status"]==t for r in rows) for t in sorted({r["status"] for r in rows})}
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
report={"summary":summary,"input_protocol":"{mode:emit,source_game,files}","blood_bin_sha256":sha(EM),"rust_oracle_bin_sha256":sha(OR),"cases":rows}
pathlib.Path(opt.output).write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(summary,sort_keys=True))
