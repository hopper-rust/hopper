#!/usr/bin/env python3
"""Build exact two-class owned static tick ref against both real publisher APIs."""
import argparse,json,pathlib
from build_official_fixtures import build
MAIN='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import demo.util.Helper;
public final class Main implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(Helper::tick);
    }
}
'''
HELPER='''package demo.util;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;
public final class Helper {
    public static void tick(Minecraft client) {
        if (client.player == null) return;
        client.player.sendSystemMessage(Component.literal("Autoport cross-file"));
    }
}
'''
def main():
    p=argparse.ArgumentParser();p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False)
    name='cross-tick';games=('26.3','26.4.1');sources={'src/main/java/demo/Main.java':MAIN,'src/main/java/demo/util/Helper.java':HELPER}
    rows=[build(a.out/name/g,a.jdk,a.api_root,name,g,sources,games) for g in games]
    assert rows[0]['jar_sha512']==rows[1]['jar_sha512'] and rows[0]['source_sha512']==rows[1]['source_sha512'] and rows[0]['trace']==rows[1]['trace']
    (a.out/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
