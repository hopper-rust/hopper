#!/usr/bin/env python3
"""Compile and run original synthetic Fabric-shaped Java using JDK 21.

The adapters below are recording test doubles, not Minecraft/Fabric code. Only
the authored mod class and licensed mod metadata are packaged into its JAR.
No third-party source, game runtime, decompilation, or network access occurs.
"""
import argparse, hashlib, json, pathlib, subprocess, zipfile

SOURCE_PATH = "src/main/java/demo/Main.java"
SOURCE_URL = "https://github.com/example/autoport-fixture" # synthetic provenance, no network
def source_url(name):return SOURCE_URL if name=="guard" else SOURCE_URL+"-key"
MIT = """MIT License

Copyright (c) 2026 Hopper autoport QA fixture authors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
GUARD = '''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            client.player.sendSystemMessage(Component.literal("Autoport fixture"));
        });
    }
}
'''
KEY = '''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.minecraft.client.KeyMapping;
import com.mojang.blaze3d.platform.InputConstants;
import org.lwjgl.glfw.GLFW;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    private static final KeyMapping OPEN = new KeyMapping("key.autoport_fixture.open", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_O, KeyMapping.Category.MISC);
    @Override
    public void onInitializeClient() {
        KeyBindingHelper.registerKeyBinding(OPEN);
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            while (OPEN.consumeClick()) {
                client.player.sendSystemMessage(Component.literal("Autoport key"));
            }
        });
    }
}
'''
STUBS = {
"src/net/fabricmc/api/ClientModInitializer.java": '''package net.fabricmc.api;
public interface ClientModInitializer { void onInitializeClient(); }
''',
"src/net/minecraft/network/chat/Component.java": '''package net.minecraft.network.chat;
public interface Component {
    static MutableComponent literal(String text){return new MutableComponent(text);}
    String getString();
}
''',
"src/net/minecraft/network/chat/MutableComponent.java": '''package net.minecraft.network.chat;
public final class MutableComponent implements Component {
    private final String text;
    MutableComponent(String text){this.text=text;}
    public String getString(){return text;}
}
''',
"src/net/minecraft/client/player/LocalPlayer.java": '''package net.minecraft.client.player;
import net.minecraft.network.chat.Component;
public final class LocalPlayer {
    public void sendSystemMessage(Component message){System.out.println("message:"+message.getString());}
}
''',
"src/net/minecraft/client/Minecraft.java": '''package net.minecraft.client;
import net.minecraft.client.player.LocalPlayer;
public final class Minecraft { public LocalPlayer player; }
''',
"src/net/fabricmc/fabric/api/event/Event.java": '''package net.fabricmc.fabric.api.event;
public abstract class Event<T> {
    public abstract void register(T listener);
}
''',
"src/net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java": '''package net.fabricmc.fabric.api.client.event.lifecycle.v1;
import java.util.*;
import net.fabricmc.fabric.api.event.Event;
import net.minecraft.client.Minecraft;
public final class ClientTickEvents {
    public interface EndTick { void onEndTick(Minecraft client); }
    public static final Event<EndTick> END_CLIENT_TICK=new RecordingEvent();
    private static final class RecordingEvent extends Event<EndTick> {
        private final List<EndTick> hooks=new ArrayList<>();
        public void register(EndTick hook){hooks.add(hook);}
    }
    public static void fire(Minecraft c){for(EndTick h:((RecordingEvent)END_CLIENT_TICK).hooks)h.onEndTick(c);}
    public static int count(){return ((RecordingEvent)END_CLIENT_TICK).hooks.size();}
}
''',
"src/net/minecraft/client/KeyMapping.java": '''package net.minecraft.client;
import com.mojang.blaze3d.platform.InputConstants;
public final class KeyMapping {
    public enum Category { MISC }
    private int remaining;
    public final String name;
    public final int key;
    public KeyMapping(String name, InputConstants.Type type, int key, Category category){this.name=name;this.key=key;}
    public boolean consumeClick(){if(remaining==0)return false;remaining--;return true;}
    public void queue(int count){remaining+=count;}
    public int queued(){return remaining;}
}
''',
"src/com/mojang/blaze3d/platform/InputConstants.java": '''package com.mojang.blaze3d.platform;
public final class InputConstants { public enum Type { KEYSYM } }
''',
"src/org/lwjgl/glfw/GLFW.java": '''package org.lwjgl.glfw;
public final class GLFW { public static final int GLFW_KEY_O=79; }
''',
"src/net/fabricmc/fabric/api/client/keybinding/v1/KeyBindingHelper.java": '''package net.fabricmc.fabric.api.client.keybinding.v1;
import java.util.*;
import net.minecraft.client.KeyMapping;
public final class KeyBindingHelper {
    public static final List<KeyMapping> REGISTERED=new ArrayList<>();
    public static KeyMapping registerKeyBinding(KeyMapping key){REGISTERED.add(key);return key;}
}
''',
"src/probe/Runner.java": '''package probe;
import demo.Main;
import net.minecraft.client.Minecraft;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.player.LocalPlayer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
public final class Runner {
    public static void main(String[] args) {
        new Main().onInitializeClient();
        System.out.println("registrations:"+ClientTickEvents.count());
        System.out.println("keys:"+KeyBindingHelper.REGISTERED.size());
        KeyMapping key = KeyBindingHelper.REGISTERED.isEmpty()?null:KeyBindingHelper.REGISTERED.getFirst();
        if(key!=null)System.out.println("key:"+key.name+":"+key.key);
        Minecraft c=new Minecraft();
        System.out.println("tick:absent");
        if(key!=null)key.queue(2);
        ClientTickEvents.fire(c);
        if(key!=null)System.out.println("queued:"+key.queued());
        c.player=new LocalPlayer();
        System.out.println("tick:present");
        ClientTickEvents.fire(c);
        if(key!=null)System.out.println("queued:"+key.queued());
        System.out.println("tick:present-no-click");
        ClientTickEvents.fire(c);
        System.out.println("tick:present-three-clicks");
        if(key!=null)key.queue(3);
        ClientTickEvents.fire(c);
        if(key!=null)System.out.println("queued:"+key.queued());
    }
}
''',
}

def archive(path, entries):
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(entries.items()):
            i=zipfile.ZipInfo(name,(2026,12,31,0,0,0))
            i.create_system=3;i.external_attr=(0o100644<<16);i.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(i,data)
def sha(data):return hashlib.sha512(data).hexdigest()
def compile_fixture(root, java, name, source):
    root.mkdir(parents=True,exist_ok=False)
    meta={"schemaVersion":1,"id":"autoport_fixture","version":"1.0.0","name":"Synthetic Autoport Fixture","description":"Original synthetic autoport regression fixture, not a published mod.","authors":["Hopper QA"],"environment":"client","license":"MIT","entrypoints":{"client":["demo.Main"]},"depends":{"fabricloader":">=0.18.0","minecraft":">=26.3","fabric-api":"*"}}
    src=root/'src/demo/Main.java';src.parent.mkdir(parents=True);src.write_text(source)
    files=[src]
    for rel,text in STUBS.items():
        f=root/rel;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text);files.append(f)
    classes=root/'classes';classes.mkdir()
    subprocess.run([java,'-m','jdk.compiler/com.sun.tools.javac.Main','-source','21','-target','21','-encoding','UTF-8','-g:none','-d',str(classes),*map(str,files)],check=True,capture_output=True,text=True)
    # Execute the actual class in a fresh process, against recording doubles.
    trace=subprocess.check_output([java,'-cp',str(classes),'probe.Runner'],text=True).splitlines()
    original_class=(classes/'demo/Main.class').read_bytes()
    metadata=json.dumps(meta,separators=(',',':')).encode()
    jar=root/'original.jar';sources=root/'source.zip'
    archive(jar,{'fabric.mod.json':metadata,'LICENSE':MIT.encode(),'demo/Main.class':original_class,'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'})
    archive(sources,{'fixture-v1.0.0/LICENSE':MIT.encode(),'fixture-v1.0.0/'+SOURCE_PATH:source.encode(),'fixture-v1.0.0/src/main/resources/fabric.mod.json':metadata})
    result={'name':name,'synthetic':True,'source_url':source_url(name),'class_count':1,'source_path':SOURCE_PATH,
            'source_sha512':sha(sources.read_bytes()),'jar_sha512':sha(jar.read_bytes()),'class_sha512':sha(original_class),'java_source_sha512':sha(source.encode()),
            'trace':trace,'java_runtime':'JDK 21, recording API doubles (not game)'}
    (root/'manifest.json').write_text(json.dumps(result,indent=2)+'\n')
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=pathlib.Path);p.add_argument('--java',default='/usr/bin/java');a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    rows=[compile_fixture(a.out/name,a.java,name,src) for name,src in [('guard',GUARD),('key',KEY)]]
    print(json.dumps(rows,indent=2))
    (a.out/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
