#!/usr/bin/env python3
"""Original static tick counter Java 25 fixtures against actual publisher APIs.

Normal traces observe shared class state, absent-player behavior, threshold reset
and ordered chat. A second fixture initialization after clearing only the recording
listener roster proves class-static lifetime. Explicit test-only injected MAX_VALUE
wrap is out-of-domain instrumentation, not ordinary reachable behavior.
"""
import argparse,json,pathlib,sys,subprocess,os
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'autoport-wave2'))
from build_official_fixtures import MIT,archive,sha,verified_cp,compile,write_sources,modern_stubs
GAMES=('26.3','26.4.1')
BASE='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    private static int ticks = 0;
    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            ticks++;
            if (ticks == 3) {
                client.player.sendSystemMessage(Component.literal("Autoport counter"));
                ticks = 0;
            }
        });
    }
}
'''
MULTI=BASE.replace('                ticks = 0;', '                client.player.sendSystemMessage(Component.literal("Second line"));\n                client.player.sendSystemMessage(Component.literal("Third line"));\n                ticks = 0;')
RUNNER='''package probe;
import demo.Main;
import net.minecraft.client.Minecraft;
import net.minecraft.client.player.LocalPlayer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import java.lang.reflect.Field;
public final class Runner {
    private static final Minecraft client=new Minecraft();
    private static final LocalPlayer player=new LocalPlayer();
    private static Field counter;
    static void state()throws Exception{System.out.println("counter:"+counter.getInt(null));}
    static void tick(String label,boolean present)throws Exception{
        System.out.println("tick:"+label);
        client.player=present?player:null;
        ClientTickEvents.fire(client);
        state();
    }
    public static void main(String[] args)throws Exception {
        new Main().onInitializeClient();
        counter=Main.class.getDeclaredField("ticks");counter.setAccessible(true);
        System.out.println("registrations:"+ClientTickEvents.count());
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
        // Test-only listener roster reset. Not a real Fabric runtime operation.
        // Static Java class state must survive even when the initializer object is replaced.
        System.out.println("factory:second");
        ClientTickEvents.clearRecording();
        new Main().onInitializeClient();
        System.out.println("registrations:"+ClientTickEvents.count());state();
        tick("second-present-1",true);
        tick("second-present-2",true);
        tick("second-present-3",true);
        // Positive reset threshold ordinarily makes overflow unreachable. This
        // explicitly injected state checks JVM wrap semantics, not normal gameplay.
        System.out.println("instrumentation:set-max");counter.setInt(null,Integer.MAX_VALUE);state();
        tick("instrumented-absent",false);
        tick("instrumented-wrap",true);
        System.out.println("instrumentation:reset-zero");counter.setInt(null,0);state();
        tick("after-instrumentation",true);
    }
}
'''
def build(root,jdk,api,name,game,source,threshold,sends):
    root.mkdir(parents=True,exist_ok=False)
    java=jdk/'bin/java';javap=jdk/'bin/javap'
    path='src/main/java/demo/Main.java';src=write_sources(root,{path:source})
    classes=root/'official-classes';classes.mkdir();warning=compile(java,src,classes,verified_cp(api,game))
    raw=(classes/'demo/Main.class').read_bytes()
    assert [p.relative_to(classes).as_posix() for p in classes.rglob('*.class')]==['demo/Main.class'] and int.from_bytes(raw[6:8],'big')==69
    meta={'schemaVersion':1,'id':'autoport_fixture','version':'1.0.0','name':'Synthetic '+name+' fixture','description':'Authored synthetic JDK25 static counter, official API compile and recording runtime proof.','authors':['Hopper QA'],'environment':'client','license':'MIT','entrypoints':{'client':['demo.Main']},'depends':{'fabricloader':'>=0.20.1','minecraft':'>=26.3','fabric-api':'*'}}
    mb=json.dumps(meta,separators=(',',':')).encode();jar=root/'original.jar';source_zip=root/'source.zip'
    archive(jar,{'demo/Main.class':raw,'fabric.mod.json':mb,'LICENSE':MIT.encode(),'META-INF/MANIFEST.MF':b'Manifest-Version: 1.0\r\n\r\n'})
    archive(source_zip,{'fixture-v1.0.0/LICENSE':MIT.encode(),'fixture-v1.0.0/'+path:source.encode(),'fixture-v1.0.0/src/main/resources/fabric.mod.json':mb})
    doubles=modern_stubs();runner=RUNNER
    if threshold>3:runner=runner.replace('        System.out.println("instrumentation:reset-zero");',f'        System.out.println("instrumentation:threshold-minus-one");counter.setInt(null,{threshold-1});state();\n        tick("instrumented-threshold",true);\n        System.out.println("instrumentation:reset-zero");')
    doubles['src/probe/Runner.java']=runner
    listener='src/net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents.java'
    doubles[listener]=doubles[listener].replace('public static int count(){return ((RecordingEvent)END_CLIENT_TICK).hooks.size();}', 'public static int count(){return ((RecordingEvent)END_CLIENT_TICK).hooks.size();}\n    public static void clearRecording(){((RecordingEvent)END_CLIENT_TICK).hooks.clear();}')
    assert 'clearRecording' in doubles[listener]
    stub_files=write_sources(root/'recording-inputs',doubles);stub_dir=root/'recording-classes';stub_dir.mkdir()
    stub_warning=compile(java,stub_files,stub_dir,[jar]);assert not (stub_dir/'demo').exists()
    trace=subprocess.check_output([java,'-cp',os.pathsep.join(map(str,[jar,stub_dir])),'probe.Runner'],text=True).splitlines()
    # Confirm wrapped state and no message on absent player by observed JVM state.
    where=trace.index('tick:instrumented-wrap');assert trace[where+1]=='counter:-2147483648'
    assert (classes/'demo/Main.class').read_bytes()==raw
    inspect=subprocess.check_output([javap,'-c','-p','-v','-classpath',str(jar),'demo.Main'],text=True)
    (root/'demo.Main.javap.txt').write_text(inspect)
    m={'name':name,'game_compiled':game,'games':list(GAMES),'modrinth_slug':'autoport-'+name,'source_url':'https://github.com/example/autoport-fixture-'+name,'synthetic':True,'real_compile_classpath':True,'runtime_recording_doubles_only':True,
       'class_major':69,'static_counter':True,'threshold':threshold,'sends_per_threshold':sends,'normal_overflow_reachable':False,'explicit_wrap_instrumentation':True,
       'java_version':subprocess.check_output([java,'-version'],stderr=subprocess.STDOUT,text=True).strip(),'jar_sha512':sha(jar.read_bytes()),'source_sha512':sha(source_zip.read_bytes()),'classes':{'demo/Main.class':sha(raw)},'sources':{path:sha(source.encode())},'trace':trace,'javac_warnings':warning,'stub_warnings':stub_warning}
    (root/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
    return m
def main():
    p=argparse.ArgumentParser();p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    for name,s,t,count in [('counter',BASE,3,1),('counter-one',BASE.replace('ticks == 3','ticks == 1'),1,1),('counter-multi',MULTI,3,3)]:
        result=[build(a.out/name/g,a.jdk,a.api_root,name,g,s,t,count) for g in GAMES]
        assert result[0]['jar_sha512']==result[1]['jar_sha512'] and result[0]['source_sha512']==result[1]['source_sha512'] and result[0]['trace']==result[1]['trace']
        rows.extend(result)
    (a.out/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
