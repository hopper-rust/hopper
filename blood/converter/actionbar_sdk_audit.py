#!/usr/bin/env python3
"""Run actual native converter on captured/explicit Java, typecheck real emitted hooks with both pinned SDK sources."""
import argparse,hashlib,json,pathlib,subprocess
p=argparse.ArgumentParser()
for name in ('binary','capture','horizon-sdk','sunrise-sdk','cargo','work','output'):
 p.add_argument('--'+name,required=True,type=pathlib.Path)
a=p.parse_args();a.work.mkdir(parents=True,exist_ok=True)
capture=json.loads((a.capture/'capture.json').read_text())
original=json.loads((a.capture/'rust.stdout.json').read_text())
# Documented 1.21.11 Window overload (Fabric Yarn InputUtil.isKeyPressed(Window,int),
# Mojang InputConstants.isKeyDown(Window,int)); 26.3 vanilla constants replace GLFW.
# See https://maven.fabricmc.net/docs/yarn-1.21.11%2Bbuild.6/net/minecraft/client/util/InputUtil.html
# and https://fabricmc.net/2026/09/15/263.html .
base='''package demo; import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import com.mojang.blaze3d.platform.InputConstants; import net.minecraft.network.chat.Component;
import org.lwjgl.glfw.GLFW; public final class Main implements ClientModInitializer {
 public void onInitializeClient(){ClientTickEvents.END_CLIENT_TICK.register(client->{'''
ending='});}}'
old=base+'if(InputConstants.isKeyDown(client.getWindow(),GLFW.GLFW_KEY_LEFT_SHIFT)){client.setScreen(null);}'+ending
modern=old.replace('import org.lwjgl.glfw.GLFW; ','').replace('GLFW.GLFW_KEY_LEFT_SHIFT','InputConstants.KEY_LSHIFT')
valid_bar=base.replace('import org.lwjgl.glfw.GLFW; ','')+'''
 client.player.displayClientMessage(Component.literal(client.isPaused() ? "a" : "b"),true);
 client.player.sendOverlayMessage(Component.literal("a").append(Component.literal("b")).append("c"));
 client.gui.hud.setOverlayMessage(Component.empty(),false);
 client.gui.hud.setOverlayMessage(Component.empty(),true);
 if(client.player.isFallFlying()&&!client.player.onGround())return;
 assert client.player!=null;
'''+ending
def convert(files):
 proc=subprocess.run([str(a.binary.resolve())],input=json.dumps(files),text=True,capture_output=True,timeout=120)
 if proc.returncode:raise RuntimeError(proc.stderr)
 return json.loads(proc.stdout)
cases={
 'captured_c036':convert(capture['files']),
 'explicit_actionbar':convert([{'path':'Main.java','text':valid_bar}]),
 'explicit_glfw_window':convert([{'path':'Main.java','text':old}]),
 'explicit_vanilla_window':convert([{'path':'Main.java','text':modern}]),
}
c=cases['captured_c036']
assert all(c[k]==original[k] for k in ('hooks','converted','statements','kept','key_defaults'))
assert c['classes']['files']==original['classes']==[]
for n in ('explicit_glfw_window','explicit_vanilla_window'):
 assert cases[n]['converted']==cases[n]['statements']==2
 assert cases[n]['hooks']['client_tick_post'][0]['lines']==['if host.is_key_down("key.keyboard.left.shift") {','    host.close_screen();','}']
assert cases['explicit_actionbar']['converted']==6 and cases['explicit_actionbar']['statements']==7
sha=lambda b:hashlib.sha256(b).hexdigest()
receipts={}
for target,sdk in [('horizon',a.horizon_sdk),('sunrise',a.sunrise_sdk)]:
 root=a.work/target;root.mkdir(exist_ok=True);(root/'src').mkdir(exist_ok=True)
 functions=[]
 for name,converted in cases.items():
  target_hooks=converted['hooks']
  if target=='sunrise' and 'client_tick_post' in converted['sunrise']:
   target_hooks=converted['sunrise']
  lines=target_hooks['client_tick_post'][0]['lines']
  functions.append('pub fn '+name+'(host:&mut dyn ClientHost,_event:&mut ClientTickPostEvent){\n'+'\n'.join(lines)+'\n}')
 if target=='horizon':
  # Execute actual SDK Text operations extracted from emitted fragments. The
  # host pause state is substituted with the test input only; real host calls
  # remain typechecked separately, not asserted to have run in game.
  actual=cases['captured_c036']['hooks']['client_tick_post'][0]['lines'][:3]
  expr=[line.removeprefix('let _ = host.show_action_bar(').removesuffix(');').replace('host.is_paused()','paused') for line in actual]
  functions.append('#[test] fn generated_text_values(){for paused in [false,true]{let sent=vec!['+','.join(expr)+'];assert_eq!(sent.iter().map(Text::plain).collect::<Vec<_>>(),vec![if paused{"a"}else{"b"},"abc",""]);}}')
 body='#![allow(unused_variables,unused_imports,dead_code)]\nuse mod_api::*;\n'+'\n\n'.join(functions)+'\n'
 (root/'src/lib.rs').write_text(body)
 (root/'Cargo.toml').write_text('[package]\nname="hopper-actionbar-audit-'+target+'"\nversion="0.0.0"\nedition="2024"\n[dependencies]\n'+target+'-mod-api={path='+json.dumps(str(sdk.resolve()))+'}\n[workspace]\n')
 proc=subprocess.run([str(a.cargo.absolute()),'check','--offline','--tests','-j','1'],cwd=root,text=True,capture_output=True,timeout=300)
 receipt={'check_exit':proc.returncode,'check_stderr_tail':proc.stderr[-12000:],'check_stdout_tail':proc.stdout[-12000:],'generated_rust_sha256':sha(body.encode()),'sdk_manifest_sha256':sha((sdk/'Cargo.toml').read_bytes())}
 if proc.returncode==0 and target=='horizon':
  run=subprocess.run([str(a.cargo.absolute()),'test','--offline','--lib','-j','1'],cwd=root,text=True,capture_output=True,timeout=300)
  receipt.update(text_runtime_test_exit=run.returncode,text_runtime_test_stdout=run.stdout[-12000:],text_runtime_test_stderr_tail=run.stderr[-12000:])
 receipts[target]=receipt
report={'scope':'Actual native converter output, exact stored original c036 projection, explicit source variants, real pinned target SDK Rust typechecks and Horizon Text-only runtime projection. No game, source-bytecode or stock package verification claim. Raw c163 without imports remains inert.',
 'input_c036_sha256':capture['sha256'],'converter_sha256':sha(a.binary.read_bytes()),'cases':cases,'sdk':receipts,
 'signature_sources':['https://maven.fabricmc.net/docs/yarn-1.21.11%2Bbuild.6/net/minecraft/client/util/InputUtil.html','https://fabricmc.net/2026/09/15/263.html']}
a.output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipts.items()},indent=2))
raise SystemExit(0 if all(x['check_exit']==0 for x in receipts.values()) and receipts['horizon'].get('text_runtime_test_exit')==0 else 1)
