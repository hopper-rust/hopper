#!/usr/bin/env python3
"""Run the real Blood converter and unmodified Rust core on identical hook source snippets."""
import argparse,json,pathlib,subprocess
p=argparse.ArgumentParser();p.add_argument('--blood',required=True);p.add_argument('--rust',required=True);a=p.parse_args()
TICK='import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;'
HUD='import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback; import net.minecraft.client.Minecraft;'
CHAT='import net.fabricmc.fabric.api.client.message.v1.ClientReceiveMessageEvents; import net.minecraft.client.Minecraft;'
def f(body,imports='',event='tick'):
    if event=='tick':start=TICK;registration='ClientTickEvents.END_CLIENT_TICK.register(client->{'+body+'});'
    elif event=='hud':start=HUD;registration='HudRenderCallback.EVENT.register((g,delta)->{'+body+'});'
    else:start=CHAT;registration='ClientReceiveMessageEvents.GAME.register((message,overlay)->{'+body+'});'
    return [{'path':'Main.java','text':start+' '+imports+' class Main {void init(){'+registration+'}}'}]
msg='client.player.sendSystemMessage(Component.literal("yes"));'
chat='Minecraft.getInstance().player.sendSystemMessage(Component.literal("matched"));'
fixtures={
 'pause_local':f('boolean paused=client.isPaused(); if(!paused){'+msg+'}'),
 'player_ground':f('if(client.player!=null&&client.player.onGround()){'+msg+'}'),
 'player_swimming':f('if(client.player.isSwimming()){'+msg+'}'),
 'player_fall_flying':f('if(client.player.isFallFlying()){'+msg+'}'),
 'integer_arithmetic':f('int count=2+3*4; if(count>10){'+msg+'}'),
 'long_literal':f('long count=3; if(count>1L){'+msg+'}'),
 'long_clock':f('long clock=System.currentTimeMillis(); if(clock>0L){'+msg+'}'),
 'double_arithmetic':f('double value=2.5+3; if(value>4.0){'+msg+'}'),
 'double_cast_int_local':f('int n=2; double value=n; if(value>=2.0){'+msg+'}'),
 'decimal_shapes':f('double value=.5+5.; if(value>1e0){'+msg+'}'),
 'math_int':f('int score=Math.max(2,5); if(score==5){'+msg+'}'),
 'math_double':f('double score=Math.min(2,5.5); if(score==2.0){'+msg+'}'),
 'long_promotion':f('int n=3; long count=n; if(count>1L){'+msg+'}'),
 'boolean_ternary':f('int n=client.isPaused()?1:2; if(n==2){'+msg+'}'),
 'string_literal_concat':f('String label="count: "+(2+3); client.player.sendSystemMessage(Component.literal(label));'),
 'string_conditions':f('String label="alpha"; if(label.startsWith("a")&&label.contains("ph")&&!label.isEmpty()&&label.endsWith("a")&&label.equals("alpha")){'+msg+'}'),
 'objects_equals':f('String label="alpha"; if(Objects.equals(label,"alpha")){'+msg+'}',imports='import java.util.Objects;'),
 'message_text':f('String plain=message.getString(); if(plain.startsWith("hello")&&!plain.isEmpty()){'+chat+'}',event='chat'),
 'message_reuse':f('String plain=message.getString(); if(plain.contains("hello")){Minecraft.getInstance().player.sendSystemMessage(Component.literal(plain)); Minecraft.getInstance().player.sendSystemMessage(Component.literal(plain));}',event='chat'),
 'hud_dimensions':f('int width=Minecraft.getInstance().getWindow().getGuiScaledWidth(); int height=Minecraft.getInstance().getWindow().getGuiScaledHeight(); g.fill(width/2,0,width,height,0xFFFFFFFF);',event='hud'),
 'hud_math':f('int width=Minecraft.getInstance().getWindow().getGuiScaledWidth(); g.fill(0,0,Math.min(width,100),16,0xFF000000);',event='hud'),
 'explicit_cast':f('int n=(int)2.5; if(n==2){'+msg+'}'),
 'overflow_int':f('int n=2147483647+1; if(n<0){'+msg+'}'),
 'overflow_long':f('long n=9223372036854775807L+1L; if(n<0L){'+msg+'}'),
 'zero_divisor_refusal':f('int n=10; int zero=0; int q=n/zero; if(q==0){'+msg+'}'),
 'float_width':f('float value=0.1f; if(value>0.0){'+msg+'}'),
 'string_identity_refusal':f('String label="alpha"; if(label=="alpha"){'+msg+'}'),
 'unknown_value_refusal':f('int x=client.getUnsupportedValue(); if(x>0){'+msg+'}'),
 'shadow_math_refusal':f('int n=Math.min(1,2); if(n>0){'+msg+'}',imports='import custom.Math;'),
 'mutable_long':f('long n=3L; n++; if(n>0){'+msg+'}'),
 'float_arithmetic':f('float value=16777216.0f+1.0f; if(value==16777216.0f){'+msg+'}'),
 'float_to_double':f('float value=0.1f; double widened=value; if(widened>0.1){'+msg+'}'),
 'math_nan':f('double a=0.0/0.0; double n=Math.min(a,1.0); if(n!=n){'+msg+'}'),
 'math_nonshadowing':f('double a=3.0; double b=2.0; double n=Math.max(b,a); if(n==3.0){'+msg+'}'),
 'math_signed_zero':f('double n=Math.min(-0.0,0.0); if(1.0/n<0.0){'+msg+'}'),
 'mutable_long_wrap':f('long n=9223372036854775807L; n++; if(n<0L){'+msg+'}'),
 'mutable_boolean':f('boolean b=client.isPaused(); b=true; if(b){'+msg+'}'),
 'known_key_state':f('if(InputConstants.isKeyDown(client.getWindow().handle(),GLFW.GLFW_KEY_LEFT_SHIFT)){'+msg+'}',imports='import com.mojang.blaze3d.platform.InputConstants; import org.lwjgl.glfw.GLFW;'),
 'unknown_key_state_refusal':f('if(InputConstants.isKeyDown(sideEffect(),GLFW.GLFW_KEY_LEFT_SHIFT)){'+msg+'}',imports='import com.mojang.blaze3d.platform.InputConstants; import org.lwjgl.glfw.GLFW;'),
 'unsupported_mutable_float':f('float n=0.5f; n++; if(n>0.0){'+msg+'}'),
 'string_owned_alias':f('String a="x"+1; String b=a; if(a.equals("x1")&&b.equals("x1")){'+msg+'}'),
 'string_owned_parentheses':f('String a="x"+1; client.player.sendSystemMessage(Component.literal((a))); client.player.sendSystemMessage(Component.literal(a));'),
 'hex_signed':f('int n=0xFFFFFFFF; if(n<0){'+msg+'}'),
 'hex_long_signed':f('long n=0xFFFFFFFFFFFFFFFFL; if(n<0L){'+msg+'}'),
 'decimal_underscores':f('int n=1_000; if(n==1000){'+msg+'}'),
 'clock_draw_refusal':f('g.fill((int)System.currentTimeMillis(),0,10,10,0xFF000000);',event='hud'),
}
keys=('hooks','sunrise','variables','settings','statements','converted','kept','key_defaults')
out={}
for name,files in fixtures.items():
    def run(exe):return json.loads(subprocess.run([exe],input=json.dumps(files),capture_output=True,text=True,check=True,timeout=30).stdout)
    blood=run(a.blood);rust=run(a.rust);diffs=[k for k in keys if blood[k]!=rust[k]]
    out[name]={'exact':not diffs,'diffs':diffs,'blood':{k:blood[k] for k in keys},'rust':{k:rust[k] for k in keys},'files':files}
print(json.dumps({'exact':sum(v['exact'] for v in out.values()),'total':len(out),'cases':out},indent=2))
