#!/usr/bin/env python3
"""Execute the exact verified MIT publisher class with recording doubles.

The registrar/queue/screen/renderer here are test doubles of the checked official
Java descriptors. The original JAR is not edited or decompiled. No game is launched.
"""
import argparse,hashlib,json,os,pathlib,subprocess,sys,zipfile
p=argparse.ArgumentParser();p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--jar',type=pathlib.Path,required=True);p.add_argument('--expected-sha512',required=True);p.add_argument('--wave2',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();sys.path.insert(0,str(a.wave2));from build_official_fixtures import modern_stubs,write_sources,compile
assert hashlib.sha512(a.jar.read_bytes()).hexdigest()==a.expected_sha512
a.out.mkdir(parents=True,exist_ok=False);stubs=modern_stubs()
stubs={k:v for k,v in stubs.items() if not k.endswith(('Runner.java','Component.java','MutableComponent.java','LocalPlayer.java','Minecraft.java','KeyMapping.java','InputConstants.java','KeyMappingHelper.java'))}
stubs.update({
'src/com/mojang/blaze3d/platform/InputConstants.java':'''package com.mojang.blaze3d.platform; public final class InputConstants { public static final int KEY_K=14; public enum Type { KEYBOARD } }''',
'src/net/minecraft/resources/Identifier.java':'''package net.minecraft.resources; public record Identifier(String namespace,String path){public static Identifier fromNamespaceAndPath(String n,String p){return new Identifier(n,p);} @Override public String toString(){return namespace+":"+path;}}''',
'src/net/minecraft/client/KeyMapping.java':'''package net.minecraft.client;
import net.minecraft.resources.Identifier;import com.mojang.blaze3d.platform.InputConstants;
public final class KeyMapping {
    public record Category(Identifier id){public static Category register(Identifier id){System.out.println("category:"+id);return new Category(id);}}
    public final String name;public final InputConstants.Type type;public final int key;public final Category category;private int clicks;
    public KeyMapping(String n,InputConstants.Type t,int k,Category c){name=n;type=t;key=k;category=c;}
    public void enqueue(int n){clicks+=n;} public int pending(){return clicks;}
    public boolean consumeClick(){boolean ok=clicks>0;if(ok)clicks--;System.out.println("consume:"+ok);return ok;}
}''',
'src/net/fabricmc/fabric/api/client/keymapping/v1/KeyMappingHelper.java':'''package net.fabricmc.fabric.api.client.keymapping.v1;import net.minecraft.client.KeyMapping;
public final class KeyMappingHelper {public static KeyMapping key;public static KeyMapping registerKeyMapping(KeyMapping v){if(key!=null)throw new AssertionError();key=v;System.out.println("key:"+v.name+":"+v.type+":"+v.key+":"+v.category.id());return v;}}''',
'src/net/minecraft/client/player/LocalPlayer.java':'''package net.minecraft.client.player; public final class LocalPlayer {}''',
'src/net/minecraft/client/gui/screens/Screen.java':'''package net.minecraft.client.gui.screens;public class Screen {}''',
'src/net/minecraft/client/gui/Gui.java':'''package net.minecraft.client.gui;import net.minecraft.client.gui.screens.Screen;public final class Gui{public Screen active;public Screen screen(){return active;}}''',
'src/net/minecraft/client/Minecraft.java':'''package net.minecraft.client;import net.minecraft.client.player.LocalPlayer;import net.minecraft.client.gui.Gui;public final class Minecraft{public LocalPlayer player;public final Gui gui=new Gui();}''',
'src/net/minecraft/client/gui/GuiGraphicsExtractor.java':'''package net.minecraft.client.gui;public final class GuiGraphicsExtractor{}''',
'src/net/fabricmc/fabric/api/client/rendering/v1/hud/HudElement.java':'''package net.fabricmc.fabric.api.client.rendering.v1.hud;import net.minecraft.client.gui.GuiGraphicsExtractor;public interface HudElement{void extractRenderState(GuiGraphicsExtractor graphics);}''',
'src/net/fabricmc/fabric/api/client/rendering/v1/hud/VanillaHudElements.java':'''package net.fabricmc.fabric.api.client.rendering.v1.hud;import net.minecraft.resources.Identifier;public final class VanillaHudElements{public static final Identifier SCOREBOARD=Identifier.fromNamespaceAndPath("minecraft","scoreboard");}''',
'src/net/fabricmc/fabric/api/client/rendering/v1/hud/HudElementRegistry.java':'''package net.fabricmc.fabric.api.client.rendering.v1.hud;
import java.util.function.Function;import net.minecraft.resources.Identifier;import net.minecraft.client.gui.GuiGraphicsExtractor;
public interface HudElementRegistry{
    class State {static HudElement body=x->System.out.println("original-draw");static int replacements=0;}
    static void replaceElement(Identifier id,Function<HudElement,HudElement> wrapper){if(!id.equals(VanillaHudElements.SCOREBOARD))throw new AssertionError();State.replacements++;State.body=wrapper.apply(State.body);System.out.println("replace:"+id);}
    static void draw(){State.body.extractRenderState(new GuiGraphicsExtractor());}
    static int count(){return State.replacements;}
}''',
'src/probe/ScoreboardRunner.java':'''package probe;
import eu.hmlabs.mods.hmscoreboardtoggle.HMScoreboardToggleClient;
import net.minecraft.client.Minecraft;import net.minecraft.client.player.LocalPlayer;import net.minecraft.client.gui.screens.Screen;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;import java.lang.reflect.Field;
public final class ScoreboardRunner {
    static final Minecraft client=new Minecraft();static final LocalPlayer player=new LocalPlayer();static final Screen screen=new Screen();static Field visible;
    static void check(String tag)throws Exception{System.out.println("draw:"+tag+":"+visible.getBoolean(null));HudElementRegistry.draw();System.out.println("pending:"+KeyMappingHelper.key.pending());}
    static void tick(String tag,int clicks,boolean present,boolean open)throws Exception{System.out.println("tick:"+tag+":"+clicks+":"+present+":"+open);client.player=present?player:null;client.gui.active=open?screen:null;KeyMappingHelper.key.enqueue(clicks);ClientTickEvents.fire(client);check(tag);}
    public static void main(String[] args)throws Exception{new HMScoreboardToggleClient().onInitializeClient();visible=HMScoreboardToggleClient.class.getDeclaredField("scoreboardVisible");visible.setAccessible(true);
        System.out.println("registrations:"+ClientTickEvents.count()+":"+HudElementRegistry.count());check("initial");
        tick("none",0,true,false);tick("no-player",2,false,false);tick("open-screen",1,true,true);tick("both-invalid",3,false,true);
        tick("first-toggle",1,true,false);tick("screen-hidden",3,true,true);tick("absent-hidden",1,false,false);tick("even",2,true,false);tick("odd",3,true,false);tick("no-click-visible",0,true,false);tick("two-even",2,true,false);tick("hide-again",1,true,false);tick("show-again",1,true,false);
    }
}'''
})
files=write_sources(a.out,stubs);classes=a.out/'classes';classes.mkdir();warning=compile(a.jdk/'bin/java',files,classes,[a.jar]);assert not (classes/'eu').exists()
r=subprocess.run([a.jdk/'bin/java','-cp',os.pathsep.join(map(str,[a.jar,classes])),'probe.ScoreboardRunner'],text=True,capture_output=True,timeout=20)
trace=r.stdout.splitlines();assert r.returncode==0,r.stderr
assert trace[:3]==['category:hm-scoreboard-toggle:main','key:key.hm-scoreboard-toggle.toggle_scoreboard:KEYBOARD:14:hm-scoreboard-toggle:main','replace:minecraft:scoreboard'];assert trace[3]=='registrations:1:1';assert all(t=='pending:0' for t in trace if t.startswith('pending:'))
for label,visible in [('initial',True),('no-player',True),('open-screen',True),('both-invalid',True),('first-toggle',False),('screen-hidden',False),('absent-hidden',False),('even',False),('odd',True),('hide-again',False),('show-again',True)]:
    i=trace.index(f'draw:{label}:{str(visible).lower()}');assert (trace[i+1]=='original-draw')==visible
result={'real_public_mit_original_jar_sha512':a.expected_sha512,'recording_doubles_only':True,'game_launched':False,'actual_published_class_executed_unchanged':True,'compile_warning':warning,'runtime_exit':r.returncode,'stderr':r.stderr,'trace':trace,'events':len(trace),'exact_queue_drained':True}
(a.out/'results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
