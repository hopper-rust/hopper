#!/usr/bin/env python3
"""Actual Rust converter CLI versus opt-in Blood converter for structural mixins."""
import argparse,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser()
p.add_argument('--rust',required=True,type=pathlib.Path)
p.add_argument('--blood',required=True,type=pathlib.Path)
p.add_argument('--upstream',required=True,type=pathlib.Path)
a=p.parse_args()
a.rust=a.rust.resolve();a.blood=a.blood.resolve();a.upstream=a.upstream.resolve()
imports="""package demo;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Gui;
import net.minecraft.client.gui.Hud;
import net.minecraft.client.multiplayer.ClientPacketListener;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
"""
def source(target,body):
 return imports+'\n'+target+'\nabstract class DemoMixin {\n'+body+'\n}\n'
def inject(method,at,params,body,opt=''):
 return '@Inject(method = "'+method+'", at = '+at+opt+')\nprivate void demo('+params+') { '+body+' }'
draw='graphics.fill(0, 0, 10, 10, 0xFF00FF00);'
hide='if (!Minecraft.getInstance().isPaused()) { ci.cancel(); }'
say='this.player.sendSystemMessage(Component.literal("Hi"));'
params='GuiGraphicsExtractor graphics, DeltaTracker counter, CallbackInfo ci'
fixtures={
 'tick_head':source('@Mixin(Minecraft.class)',inject('tick()V','@At("HEAD")','CallbackInfo ci',say)),
 'tick_return_shadow_guard':source('@Mixin(Minecraft.class)','@Shadow @Nullable public LocalPlayer player;\n'+inject('tick()V','@At("RETURN")','CallbackInfo ci','if (player == null) return; '+say)),
 'tick_tail_named_at_and_target':source('@Mixin(targets = "net.minecraft.client.Minecraft")',inject('Lnet/minecraft/client/Minecraft;tick()V','@At(value = "TAIL")','CallbackInfo ci',say)),
 'hud_tail_draw':source('@Mixin(Hud.class)',inject('extractRenderState','@At("TAIL")',params,draw)),
 'hud_head_draw':source('@Mixin(Hud.class)',inject('extractRenderState','@At("HEAD")',params,draw)),
 'chat_layer_return':source('@Mixin(Hud.class)',inject('extractChat','@At("RETURN")',params,draw)),
 'crosshair_head_cancel':source('@Mixin(Hud.class)',inject('extractCrosshair','@At("HEAD")',params,hide,', cancellable = true')),
 'hud_head_cancel':source('@Mixin(Hud.class)',inject('extractRenderState','@At("HEAD")',params,hide,', cancellable = true')),
 'tick_head_cancel_retained':source('@Mixin(Minecraft.class)',inject('tick','@At("HEAD")','CallbackInfo ci','ci.cancel();',', cancellable = true')),
 'tick_invoke_retained':source('@Mixin(Minecraft.class)',inject('tick','@At(value="INVOKE", target="Lnet/minecraft/A;b()V")','CallbackInfo ci',say)),
 'login_tail':source('@Mixin(ClientPacketListener.class)',inject('handleLogin','@At("TAIL")','CallbackInfo ci','return;')),
 'hud_food_kept':source('@Mixin(Hud.class)',inject('extractFood','@At("HEAD")','GuiGraphicsExtractor graphics, Player player, int y, int x, CallbackInfo ci',hide,', cancellable = true')),
 'unknown_target':source('@Mixin(Minecraft.class)',inject('noSuchMethod','@At("HEAD")','CallbackInfo ci',say)),
 'wrapmethod_retained':source('@Mixin(Minecraft.class)','@WrapMethod(method="tick") private void demo() { go(); }'),
}
def project(o,blood):
 return {k:(o[k]['files'] if k=='classes' and blood else o[k]) for k in ('hooks','key_defaults','statements','converted','kept','classes')}
results={}
for name,text in fixtures.items():
 with tempfile.TemporaryDirectory(prefix='converter-mixin-diff-') as d:
  (pathlib.Path(d)/'DemoMixin.java').write_text(text)
  r=subprocess.run([str(a.rust),'convert',d,'--library',str(a.upstream/'library'),'--json'],cwd=a.upstream,text=True,capture_output=True,check=True,timeout=20)
  b=subprocess.run([str(a.blood)],input=json.dumps([{'path':'DemoMixin.java','text':text}]),text=True,capture_output=True,check=True,timeout=20)
  rj=project(json.loads(r.stdout),False);bj=project(json.loads(b.stdout),True)
  diff={k:{'rust':rj[k],'blood':bj[k]} for k in rj if rj[k]!=bj[k]}
  results[name]={'match':not diff,'differences':diff,'rust':rj,'blood':bj}
print(json.dumps({'exact':sum(x['match'] for x in results.values()),'total':len(results),'cases':results},ensure_ascii=False,indent=2))
