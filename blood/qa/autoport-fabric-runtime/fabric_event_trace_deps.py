#!/usr/bin/env python3
"""Use real publisher Fabric lifecycle/EventFactory classes with the original classfile.

Only Minecraft client/player APIs are recording doubles; actual Component/MutableComponent are used. Actual Fabric
registration and END_CLIENT_TICK invoker are used, avoiding a replacement event.
The game is not launched. Normal single registration only; no test-only
reinstallation or injected overflow in this supplementary proof.
"""
import argparse,json,pathlib,sys,subprocess,os,hashlib
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'autoport-wave2'))
from build_official_fixtures import verified_cp,compile,write_sources,modern_stubs
RUNNER='''package probe;
import demo.Main;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import java.lang.reflect.Field;
public final class ActualRunner {
    private static final Minecraft client=new Minecraft();
    private static final LocalPlayer player=new LocalPlayer();
    private static Field counter;
    static void state()throws Exception{System.out.println("counter:"+counter.getInt(null));}
    static void tick(String label,boolean present)throws Exception{
        System.out.println("tick:"+label);
        client.player=present?player:null;
        ClientTickEvents.END_CLIENT_TICK.invoker().onEndTick(client);
        state();
    }
    public static void main(String[] args)throws Exception {
        new Main().onInitializeClient();
        counter=Main.class.getDeclaredField("ticks");counter.setAccessible(true);
        System.out.println("initial");state();
        tick("absent-start",false);
        tick("present-1",true);
        tick("absent-between",false);
        tick("present-2",true);
        tick("present-3",true);
        tick("present-cycle2-1",true);
        tick("present-cycle2-2",true);
        tick("absent-cycle2",false);
        tick("present-cycle2-3",true);
        tick("before-second-factory",true);
    }
}
'''
def main():
    p=argparse.ArgumentParser();p.add_argument('--fixtures',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--extra-deps',type=pathlib.Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    for m in json.loads((a.fixtures/'manifest.json').read_text()):
        name=m['name'];game=m['game_compiled'];r=a.out/f'{name}-{game}';r.mkdir();jar=a.fixtures/name/game/'original.jar'
        cp=verified_cp(a.api_root,game)
        for receipt in json.loads((a.extra_deps/'receipts.json').read_bytes()):
            if receipt['game']!=game:continue
            f=a.extra_deps/game/receipt['file'];assert hashlib.sha1(f.read_bytes()).hexdigest()==receipt['sha1'];cp.append(f)
        d=modern_stubs();subset={k:v for k,v in d.items() if k in ('src/net/minecraft/client/Minecraft.java','src/net/minecraft/client/player/LocalPlayer.java')}
        subset['src/probe/ActualRunner.java']=RUNNER
        # The official API references several client level signatures; the actual
        # Minecraft ClientLevel class remains available from the verified client.
        files=write_sources(r,subset);classes=r/'classes';classes.mkdir()
        expected=m['trace'][m['trace'].index('initial'):m['trace'].index('factory:second')]
        try:compile(a.jdk/'bin/java',files,classes,[jar,*cp])
        except RuntimeError as e:rows.append({'name':name,'game':game,'compile_exit':1,'stderr':str(e),'exact_trace':False});continue
        assert not (classes/'net/fabricmc').exists() and not (classes/'demo').exists()
        p=subprocess.run([a.jdk/'bin/java','-cp',os.pathsep.join(map(str,[jar,classes,*cp])),'probe.ActualRunner'],text=True,capture_output=True,timeout=20)
        rows.append({'name':name,'game':game,'compile_exit':0,'runtime_exit':p.returncode,'expected_normal_trace':expected,'actual_fabric_trace':p.stdout.splitlines(),'stderr':p.stderr[-4000:],'exact_trace':p.returncode==0 and p.stdout.splitlines()==expected})
    result={'original_jdk25_jar_bytes':True,'actual_fabric_event_module':True,'minecraft_recording_doubles':True,'actual_component_text':True,'game_launched':False,'no_fabric_stubs':True,'rows':rows}
    (a.out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps([{'name':x['name'],'game':x['game'],'exact_trace':x['exact_trace'],'runtime_exit':x.get('runtime_exit'),'stderr':x['stderr'][:160]}for x in rows],indent=2))
    if not all(r['exact_trace'] for r in rows):raise SystemExit(1)
if __name__=='__main__':main()
