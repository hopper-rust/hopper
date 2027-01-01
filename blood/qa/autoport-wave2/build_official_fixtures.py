#!/usr/bin/env python3
"""Build original synthetic Java against SHA-verified *actual* target game/API JARs.

No recording double is present on the mod compilation classpath. Separately build
recording doubles and the runner, then execute the exact original mod JAR bytes
on OpenJDK 25; no real Minecraft game/runtime launch or third-party code copy.
"""
import argparse,hashlib,json,os,pathlib,subprocess,sys,zipfile
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'autoport'))
from create_fixtures import MIT,STUBS,archive
GAMES=('26.3','26.4.1')
KEY='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.minecraft.client.KeyMapping;
import com.mojang.blaze3d.platform.InputConstants;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    private static final KeyMapping OPEN = new KeyMapping("key.autoport_fixture.open", InputConstants.Type.KEYBOARD, InputConstants.KEY_O, KeyMapping.Category.MISC);
    @Override
    public void onInitializeClient() {
        KeyMappingHelper.registerKeyMapping(OPEN);
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            while (OPEN.consumeClick()) {
                client.player.sendSystemMessage(Component.literal("Autoport key"));
            }
        });
    }
}
'''
KEY_MULTI=KEY.replace('                client.player.sendSystemMessage(Component.literal("Autoport key"));','                client.player.sendSystemMessage(Component.literal("Autoport key"));\n                client.player.sendSystemMessage(Component.literal("Second line"));\n                client.player.sendSystemMessage(Component.literal("Third line"));')
HUD='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;
import net.minecraft.resources.Identifier;
import demo.util.Helper;
public final class Main implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        HudElementRegistry.attachElementAfter(VanillaHudElements.ARMOR_BAR, Identifier.fromNamespaceAndPath("x", "a"), Helper::draw);
    }
}
'''
HELPER_263='''package demo.util;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.DeltaTracker;
public final class Helper {
    public static void draw(GuiGraphicsExtractor graphics, DeltaTracker delta) {
        graphics.fill(0,0,4,4,0xFF000000);
    }
}
'''
HUD_HOTBAR=HUD.replace("ARMOR_BAR","HOTBAR").replace('"x", "a"','"autoport_fixture", "hud"')
HUD_CROSSHAIR=HUD_HOTBAR.replace("HOTBAR","CROSSHAIR")
HELPER_264=HELPER_263.replace('import net.minecraft.client.DeltaTracker;\n','').replace('GuiGraphicsExtractor graphics, DeltaTracker delta','GuiGraphicsExtractor graphics')
def sha(x):return hashlib.sha512(x).hexdigest()
def write_sources(root,items):
    files=[]
    for rel,text in items.items():
        f=root/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text);files.append(f)
    return files
def compile(java,files,classes,classpath=None):
    args=[str(java),'-m','jdk.compiler/com.sun.tools.javac.Main','--release','25','-encoding','UTF-8','-g:none','-proc:none','-d',str(classes)]
    if classpath:args+=['-classpath',os.pathsep.join(map(str,classpath))]
    p=subprocess.run([*args,*map(str,files)],capture_output=True,text=True)
    if p.returncode:raise RuntimeError(p.stderr)
    return p.stderr
def verified_cp(root,game):
    fabric=json.loads((root/'fabric-api-receipts.json').read_text())[game]
    mc=json.loads((root/'mojang-receipts.json').read_text())[game]
    def verify(p,want):
        assert p.is_file() and hashlib.sha1(p.read_bytes()).hexdigest()==want,p;return p
    folder=root/game;cp=[verify(folder/'minecraft-client.jar',mc['client_sha1'])]
    for x in fabric:cp.append(verify(folder/x['name'],x['sha1']))
    for x in mc['libs']:
        # No native library/classifier is needed to compile authored source.
        if len(x['name'].split(':'))!=3:continue
        cp.append(verify(folder/x['url'].split('/')[-1],x['sha1']))
    return cp
def modern_stubs():
    out={}
    for path,src in STUBS.items():
        if path=='src/org/lwjgl/glfw/GLFW.java':continue
        if 'KeyBindingHelper' in path: path=path.replace('keybinding/v1/KeyBindingHelper','keymapping/v1/KeyMappingHelper')
        src=src.replace('keybinding.v1','keymapping.v1').replace('KeyBindingHelper','KeyMappingHelper').replace('registerKeyBinding','registerKeyMapping')
        if path.endswith('InputConstants.java'):
            src='''package com.mojang.blaze3d.platform;
public final class InputConstants { public static final int KEY_O=18; public enum Type { KEYBOARD } }
'''
        if path.endswith('KeyMapping.java'):
            src=src.replace('public enum Category { MISC }','public record Category(String id) {public static final Category MISC=new Category("misc");}')
        if path.endswith('KeyMappingHelper.java'):
            src=src.replace('REGISTERED.add(key);return key;', 'if(REGISTERED.stream().anyMatch(x->x.name.equals(key.name)))throw new IllegalArgumentException("duplicate key");REGISTERED.add(key);return key;')
        out[path]=src
    return out
def hud_stubs(game,hotbar=False,crosshair=False):
    out={
"src/net/fabricmc/api/ClientModInitializer.java":STUBS["src/net/fabricmc/api/ClientModInitializer.java"],
"src/net/minecraft/client/DeltaTracker.java":'''package net.minecraft.client; public interface DeltaTracker {}''',
"src/net/minecraft/resources/Identifier.java":'''package net.minecraft.resources;
public final class Identifier {
    private final String name;
    private Identifier(String namespace,String path){name=namespace+":"+path;}
    public static Identifier fromNamespaceAndPath(String namespace,String path){return new Identifier(namespace,path);}
    public static Identifier withDefaultNamespace(String path){return new Identifier("minecraft",path);}
    @Override public String toString(){return name;}
}
''',
"src/net/minecraft/client/gui/GuiGraphicsExtractor.java":'''package net.minecraft.client.gui;
public final class GuiGraphicsExtractor {
    public void fill(int x1,int y1,int x2,int y2,int argb){
        System.out.printf("fill:%d:%d:%d:%d:%08x%n",x1,y1,x2-x1,y2-y1,argb);
    }
}
''',
"src/net/fabricmc/fabric/api/client/rendering/v1/hud/VanillaHudElements.java":'''package net.fabricmc.fabric.api.client.rendering.v1.hud;
import net.minecraft.resources.Identifier;
public final class VanillaHudElements { public static final Identifier ARMOR_BAR=Identifier.withDefaultNamespace("armor_bar"); }
''',
"src/net/fabricmc/fabric/api/client/rendering/v1/hud/HudElementRegistry.java":'''package net.fabricmc.fabric.api.client.rendering.v1.hud;
import net.minecraft.resources.Identifier;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.DeltaTracker;
import java.util.*;
public interface HudElementRegistry {
    record Entry(Identifier layer,Identifier id,HudElement element) {}
    List<Entry> REGISTERED=new ArrayList<>();
    static void attachElementAfter(Identifier layer,Identifier id,HudElement element){
        REGISTERED.add(new Entry(layer,id,element));
        System.out.println("registration:"+layer+":"+id);
    }
    static void after(Identifier layer){
        for(Entry entry:REGISTERED)if(entry.layer.toString().equals(layer.toString()))CALL
    }
}
'''.replace('CALL','entry.element.extractRenderState(new GuiGraphicsExtractor(),new DeltaTracker(){});' if game=='26.3' else 'entry.element.extractRenderState(new GuiGraphicsExtractor());'),
"src/probe/Runner.java":'''package probe;
import demo.Main;
import net.minecraft.resources.Identifier;
import net.fabricmc.fabric.api.client.rendering.v1.hud.*;
public final class Runner {
    public static void main(String[] args) {
        new Main().onInitializeClient();
        System.out.println("registrations:"+HudElementRegistry.REGISTERED.size());
        System.out.println("layer:other");
        HudElementRegistry.after(Identifier.withDefaultNamespace("crosshair"));
        System.out.println("layer:armor");
        HudElementRegistry.after(VanillaHudElements.ARMOR_BAR);
        System.out.println("layer:other");
        HudElementRegistry.after(Identifier.withDefaultNamespace("hotbar"));
        System.out.println("layer:armor");
        HudElementRegistry.after(VanillaHudElements.ARMOR_BAR);
    }
}
'''
}
    if game=='26.3':
        out['src/net/fabricmc/fabric/api/client/rendering/v1/hud/HudElement.java']='''package net.fabricmc.fabric.api.client.rendering.v1.hud;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.DeltaTracker;
public interface HudElement { void extractRenderState(GuiGraphicsExtractor graphics,DeltaTracker delta); }
'''
    else:
        out['src/net/minecraft/client/gui/components/Updatable.java']='''package net.minecraft.client.gui.components; import net.minecraft.client.DeltaTracker; public interface Updatable {void update(DeltaTracker delta);}'''
        out['src/net/fabricmc/fabric/api/client/rendering/v1/hud/HudElement.java']='''package net.fabricmc.fabric.api.client.rendering.v1.hud;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.DeltaTracker;
import net.minecraft.client.gui.components.Updatable;
public interface HudElement extends Updatable {
    @Override default void update(DeltaTracker delta){}
    void extractRenderState(GuiGraphicsExtractor graphics);
}
'''
    if hotbar or crosshair:
        vanilla='src/net/fabricmc/fabric/api/client/rendering/v1/hud/VanillaHudElements.java'
        registry='src/net/fabricmc/fabric/api/client/rendering/v1/hud/HudElementRegistry.java'
        runner='src/probe/Runner.java'
        out[vanilla]=out[vanilla].replace('ARMOR_BAR','HOTBAR').replace('armor_bar','hotbar')
        # Fabric's documented inherited Hud.isHidden condition: the attached
        # element does not draw in a hidden HUD, independent of the anchor body.
        out[registry]=out[registry].replace('static void after(Identifier layer){','static void after(Identifier layer,boolean hidden){\n        if(hidden)return;')
        out[runner]='''package probe;
import demo.Main;
import net.minecraft.resources.Identifier;
import net.fabricmc.fabric.api.client.rendering.v1.hud.*;
public final class Runner {
    static void frame(boolean hidden) {
        System.out.println("frame:"+(hidden?"hidden":"visible"));
        System.out.println("layer:other-before");
        HudElementRegistry.after(Identifier.withDefaultNamespace("crosshair"),hidden);
        System.out.println("layer:hotbar");
        HudElementRegistry.after(VanillaHudElements.HOTBAR,hidden);
        System.out.println("layer:other-after");
        HudElementRegistry.after(Identifier.withDefaultNamespace("effects"),hidden);
    }
    public static void main(String[] args) {
        new Main().onInitializeClient();
        System.out.println("registrations:"+HudElementRegistry.REGISTERED.size());
        frame(false);frame(true);frame(false);
    }
}
'''
    if crosshair:
        out[vanilla]=out[vanilla].replace('HOTBAR','CROSSHAIR').replace('hotbar','crosshair')
        out[runner]='''package probe;
import demo.Main;
import net.minecraft.resources.Identifier;
import net.fabricmc.fabric.api.client.rendering.v1.hud.*;
public final class Runner {
    static void frame(boolean hidden,boolean vanillaCrosshairPainted) {
        System.out.println("frame:"+(hidden?"hidden":vanillaCrosshairPainted?"visible-normal":"visible-anchor-skipped"));
        System.out.println("layer:other-before");
        HudElementRegistry.after(Identifier.withDefaultNamespace("misc_overlays"),hidden);
        System.out.println("layer:crosshair");
        // Fabric always visits the relative layer in a visible HUD walk. Its
        // render condition is inherited from Hud.isHidden, not anchor body paint.
        HudElementRegistry.after(VanillaHudElements.CROSSHAIR,hidden);
        System.out.println("layer:other-after");
        HudElementRegistry.after(Identifier.withDefaultNamespace("hotbar"),hidden);
    }
    public static void main(String[] args) {
        new Main().onInitializeClient();
        System.out.println("registrations:"+HudElementRegistry.REGISTERED.size());
        frame(false,true);frame(false,false);frame(true,false);frame(false,true);
    }
}
'''
    return out
def build(root,jdk,api,name,game,sources,all_games):
    root.mkdir(parents=True,exist_ok=False)
    java=jdk/'bin/java';javap=jdk/'bin/javap'
    files=write_sources(root,sources);classes=root/'official-classes';classes.mkdir()
    warnings=compile(java,files,classes,verified_cp(api,game))
    byteclasses={p.relative_to(classes).as_posix():p.read_bytes() for p in classes.rglob('*.class')}
    expected={'demo/Main.class'}|({'demo/util/Helper.class'} if len(sources)==2 else set());assert set(byteclasses)==expected
    assert all(int.from_bytes(x[6:8],'big')==69 for x in byteclasses.values())
    # All archives exclude SDK jars and recording doubles.
    label='Synthetic '+name+' fixture'
    meta={"schemaVersion":1,"id":"autoport_fixture","version":"1.0.0","name":label,"description":"Original synthetic JDK25 fixture compiled against real publisher APIs; recording runtime proof only.","authors":["Hopper QA"],"environment":"client","license":"MIT","entrypoints":{"client":["demo.Main"]},"depends":{"fabricloader":">=0.20.1","minecraft":">=26.3" if len(all_games)>1 else game,"fabric-api":"*"}}
    metadata=json.dumps(meta,separators=(',',':')).encode();jar=root/'original.jar';source=root/'source.zip'
    archive(jar,{**byteclasses,'fabric.mod.json':metadata,'LICENSE':MIT.encode(),'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'})
    archive(source,{'fixture-v1.0.0/LICENSE':MIT.encode(),**{'fixture-v1.0.0/'+rel:text.encode() for rel,text in sources.items()},'fixture-v1.0.0/src/main/resources/fabric.mod.json':metadata})
    # JVM playback of exact official-compiled bytes, not recompilation against stubs.
    doubles=hud_stubs(game,'hotbar' in name,'crosshair' in name) if name.startswith('hud') else modern_stubs()
    stub_files=write_sources(root/'recording-inputs',doubles);stub_dir=root/'recording-classes';stub_dir.mkdir()
    stub_warnings=compile(java,stub_files,stub_dir,[jar])
    assert not list(stub_dir.glob('demo/**/*.class')) and not (stub_dir/'demo').exists()
    trace=subprocess.check_output([java,'-cp',os.pathsep.join(map(str,[jar,stub_dir])),'probe.Runner'],text=True).splitlines()
    assert all(sha((classes/p).read_bytes())==sha(data) for p,data in byteclasses.items())
    dis={}
    for path,raw in byteclasses.items():
        cls=path.removesuffix('.class').replace('/','.')
        dis[cls]=subprocess.check_output([javap,'-c','-p','-v','-classpath',str(jar),cls],text=True)
        (root/f'{cls}.javap.txt').write_text(dis[cls])
    slug='autoport-'+name;url='https://github.com/example/autoport-fixture-'+name
    manifest={'name':name,'game_compiled':game,'games':list(all_games),'modrinth_slug':slug,'source_url':url,'synthetic':True,'real_compile_classpath':True,'runtime_doubles_only':True,
          'java_version':subprocess.check_output([java,'-version'],stderr=subprocess.STDOUT,text=True).strip(),'jar_sha512':sha(jar.read_bytes()),'source_sha512':sha(source.read_bytes()),
          'class_major':69,'classes':{p:sha(data) for p,data in byteclasses.items()},'sources':{p:sha(s.encode()) for p,s in sources.items()},'trace':trace,'javac_warnings':warnings,'stub_warnings':stub_warnings}
    # Preserve exact javap proof as separate evidence, not decompile. Only authored classes.
    (root/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    return manifest
def main():
    p=argparse.ArgumentParser();p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--only-hotbar',action='store_true');p.add_argument('--only-crosshair',action='store_true');a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    for name,source in ([] if a.only_hotbar or a.only_crosshair else [('key',KEY),('key-multi',KEY_MULTI)]):
        results=[build(a.out/name/g,a.jdk,a.api_root,name,g,{'src/main/java/demo/Main.java':source},GAMES) for g in GAMES]
        # Same published code/source across the two game releases is allowed only when actual
        # independently compiled bytes, metadata, archive and traces are all exactly equal.
        assert results[0]['jar_sha512']==results[1]['jar_sha512'] and results[0]['source_sha512']==results[1]['source_sha512'] and results[0]['trace']==results[1]['trace'],results
        rows.extend(results)
    hud_cases = [('hud-crosshair-sunrise','26.3',HELPER_263),('hud-crosshair-horizon','26.4.1',HELPER_264)] if a.only_crosshair else [('hud-hotbar-sunrise','26.3',HELPER_263),('hud-hotbar-horizon','26.4.1',HELPER_264)] if a.only_hotbar else [('hud-sunrise','26.3',HELPER_263),('hud-horizon','26.4.1',HELPER_264),('hud-hotbar-sunrise','26.3',HELPER_263),('hud-hotbar-horizon','26.4.1',HELPER_264),('hud-crosshair-sunrise','26.3',HELPER_263),('hud-crosshair-horizon','26.4.1',HELPER_264)]
    for name,game,helper in hud_cases:
        rows.append(build(a.out/name/game,a.jdk,a.api_root,name,game,{'src/main/java/demo/Main.java':HUD_CROSSHAIR if 'crosshair' in name else HUD_HOTBAR if 'hotbar' in name else HUD,'src/main/java/demo/util/Helper.java':helper},[game]))
    (a.out/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
