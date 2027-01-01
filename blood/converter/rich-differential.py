#!/usr/bin/env python3
"""Actual native Blood vs unchanged direct Rust core converter, with complete per-case output."""
import argparse,json,subprocess
p=argparse.ArgumentParser();p.add_argument('--blood',required=True);p.add_argument('--rust',required=True);a=p.parse_args()
TICK='import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;'
HUD='import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback; import net.minecraft.client.Minecraft;'
CHAT='import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents; import net.minecraft.client.Minecraft;'
M='import net.minecraft.network.chat.Component; import net.minecraft.network.chat.MutableComponent; import net.minecraft.ChatFormatting;'
Y='import net.minecraft.text.Text; import net.minecraft.text.MutableText; import net.minecraft.util.Formatting;'
LOGGER='import org.slf4j.Logger; import org.slf4j.LoggerFactory;'
def f(body,imports='',event='tick',fields=''):
    if event=='tick':start=TICK;registration='ClientTickEvents.END_CLIENT_TICK.register(client->{'+body+'});'
    elif event=='hud':start=HUD;registration='HudRenderCallback.EVENT.register((g,delta)->{'+body+'});'
    else:start=CHAT;registration='ClientReceiveMessageEvents.GAME.register((message,overlay)->{'+body+'});'
    return [{'path':'Main.java','text':start+' '+imports+' class Main {'+fields+' void init(){'+registration+'}}'}]
def send(value):return 'client.player.sendSystemMessage('+value+');'
def text(s):return 'Component.literal('+json.dumps(s)+')'
yes=send(text('yes'))
fixtures={
 'plain_factory':f(send('Component.literal("alpha")'),M),
 'fresh_append_string':f(send('Component.literal("a").append("b")'),M),
 'fresh_append_component':f(send('Component.literal("a").append(Component.literal("b"))'),M),
 'empty_and_append':f(send('Component.empty().append("a").append(Component.literal("b"))'),M),
 'single_style':f(send('Component.literal("a").withStyle(ChatFormatting.RED)'),M),
 'style_chain':f(send('Component.literal("a").withStyle(ChatFormatting.GREEN).withStyle(ChatFormatting.BOLD).withStyle(ChatFormatting.ITALIC)'),M),
 'style_varargs':f(send('Component.literal("a").withStyle(ChatFormatting.RED, ChatFormatting.BOLD, ChatFormatting.UNDERLINE)'),M),
 'style_yarn':f(send('Text.literal("a").formatted(Formatting.GOLD,Formatting.STRIKETHROUGH)'),Y),
 'translated_plain':f(send('Component.translatable("demo.title")'),M),
 'translated_args':f(send('Component.translatable("demo.title",Component.literal("alpha"),"beta",3,true)'),M),
 'fresh_copy_append':f(send('Component.literal("a").copy().append("b")'),M),
 'typed_text_local':f('MutableComponent t=Component.literal("a"); '+send('t'),M),
 'text_local_reuse':f('MutableComponent t=Component.literal("a"); '+send('t')+send('t'),M),
 'text_local_copy_mutation':f('MutableComponent t=Component.literal("a"); '+send('t.copy().append("b")')+send('t'),M),
 'text_shared_mutation_refusal':f('MutableComponent t=Component.literal("a"); t.append("b"); '+send('t'),M),
 'message_copy_style':f('Minecraft.getInstance().player.sendSystemMessage(message.copy().withStyle(ChatFormatting.RED));',M,event='chat'),
 'message_mutation_refusal':f('Minecraft.getInstance().player.sendSystemMessage(message.append("changed"));',M,event='chat'),
 'component_string_read':f('String value=Component.literal("alpha").getString(); if(value.equals("alpha")){'+yes+'}',M),
 'local_text_string_read':f('Component t=Component.literal("alpha"); String s=t.getString(); if(s.startsWith("a")){'+send('t')+'}',M),
 'style_reset_refusal':f(send('Component.literal("a").withStyle(ChatFormatting.RESET)'),M),
 'fake_component_refusal':f(send('Component.literal("a")'),'import demo.fake.Component;'),
 'logger_literal':f('LOGGER.info("hello");',LOGGER,fields='private static final Logger LOGGER=LoggerFactory.getLogger(Main.class);'),
 'logger_format':f('int n=3; boolean b=true; LOGGER.warn("n={} enabled={}",n,b);',LOGGER,fields='private static final Logger LOGGER=LoggerFactory.getLogger(Main.class);'),
 'logger_dynamic':f('String label="n="+3; LOGGER.debug(label);',LOGGER,fields='private static final Logger LOGGER=LoggerFactory.getLogger(Main.class);'),
 'logger_unsafe_format':f('LOGGER.info("bad {named}",1);',LOGGER,fields='private static final Logger LOGGER=LoggerFactory.getLogger(Main.class);'),
 'fake_logger_refusal':f('LOGGER.info("hello");','import fake.Logger;',fields='private static final Logger LOGGER=FakeLogger.get();'),
 'screen_gui_close':f('client.gui.setScreen(null);',M),
 'screen_current_null':f('if(null==client.currentScreen){'+yes+'}',M),
 'screen_global_closed':f('if(Minecraft.getInstance().gui.screen()!=null){Minecraft.getInstance().gui.setScreen(null);}',M),
 'dynamic_chat':f('String s="say "+3; client.getConnection().sendChat(s);',M),
 'dynamic_command':f('String s="spawn "+3; client.player.connection.sendCommand(s);',M),
 'overlay_hud':f('client.gui.setOverlayMessage(Component.literal("hello"),false);',M),
 'overlay_dynamic_color_refusal':f('client.gui.setOverlayMessage(Component.literal("hello"),true);',M),
 'player_overlay':f('client.player.sendOverlayMessage(Component.literal("a"));',M),
 'rich_draw_text':f('g.text(Minecraft.getInstance().font,Component.literal("hi").withStyle(ChatFormatting.RED),4,8,0xFFFFFFFF,true);',M,event='hud'),
 'plain_draw_dynamic':f('String s="count="+3; boolean shadow=true; g.drawString(Minecraft.getInstance().font,s,4,8,0xFFFFFFFF,shadow);',M,event='hud'),
 'centered_rich_text':f('g.centeredText(Minecraft.getInstance().font,Component.literal("hello"),100,12,0xFFFFFFFF);',M,event='hud'),
 'font_width_plain':f('String s="abc"; int width=Minecraft.getInstance().font.width(s); g.fill(0,0,width,9,0xFF000000);',M,event='hud'),
 'font_width_rich':f('Component t=Component.literal("abc").withStyle(ChatFormatting.BOLD); int width=Minecraft.getInstance().font.width(t); g.fill(0,0,width,9,0xFF000000);',M,event='hud'),
 'gradient':f('g.fillGradient(0,1,100,12,0xFF000000,0xFFFFFFFF);',M,event='hud'),
 'player_position':f('double x=client.player.getX(); double y=client.player.getY(); double z=client.player.getZ(); if(x>0.0&&y>0.0&&z>0.0){'+yes+'}',M),
 'player_rotation':f('float yaw=client.player.getYRot(); float pitch=client.player.getXRot(); if(yaw>0.0f&&pitch<0.0f){'+yes+'}',M),
 'player_alive':f('if(client.player.isAlive()){'+yes+'}',M),
 'world_time':f('long t=client.level.getGameTime(); long d=client.level.getOverworldClockTime(); if(t>0L&&d>0L){'+yes+'}',M),
 'unknown_world_refusal':f('long t=client.level.getUnknownTime(); if(t>0L){'+yes+'}',M),
 'draw_pose_refusal':f('g.pose().translate(3,4); g.fill(0,0,12,12,0xFFFFFFFF); g.text(Minecraft.getInstance().font,Component.literal("hi"),4,8,0xFFFFFFFF,true);',M,event='hud'),
 'unknown_rich_shadow_refusal':f('g.text(Minecraft.getInstance().font,Component.literal("hi"),4,8,0xFFFFFFFF,unknown());',M,event='hud'),
}
keys=('hooks','sunrise','variables','settings','statements','converted','kept','key_defaults')
out={}
for name,files in fixtures.items():
    def run(exe):return json.loads(subprocess.run([exe],input=json.dumps(files),capture_output=True,text=True,check=True,timeout=30).stdout)
    blood=run(a.blood);rust=run(a.rust);diffs=[k for k in keys if blood[k]!=rust[k]]
    out[name]={'exact':not diffs,'diffs':diffs,'blood':{k:blood[k] for k in keys},'rust':{k:rust[k] for k in keys},'files':files}
print(json.dumps({'exact':sum(v['exact'] for v in out.values()),'total':len(out),'cases':out},indent=2))
