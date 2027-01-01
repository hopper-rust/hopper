#!/usr/bin/env python3
"""Actual JDK25 compile + JVM recording proof for typed int/bool/else profile.

Uses the preceding stateful builder, but its new test-only runner additionally
injects both boundary sides of the compound Boolean test (normally unreachable
after the reset at the low boundary). No production fixture includes the runner.
"""
import argparse,json,pathlib,sys
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'autoport-stateful'))
import build_counter as counter
SOURCE='''package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
public final class Main implements ClientModInitializer {
    private static int ticks = 0;
    @Override
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.player == null) return;
            int next = ticks + 1;
            boolean reached = next >= 3 && next <= 5;
            if (reached) {
                client.player.sendSystemMessage(Component.literal("Autoport typed"));
                ticks = 0;
            } else {
                ticks = next;
            }
        });
    }
}
'''
MULTI=SOURCE.replace('                ticks = 0;','                client.player.sendSystemMessage(Component.literal("Second typed line"));\n                client.player.sendSystemMessage(Component.literal("Third typed line"));\n                ticks = 0;')
CASES=[('typed',SOURCE,1),('typed-multi',MULTI,3)]
INJECTED=[('low-minus-one',1,'next-two',2,False),('low',2,'next-three',0,True),('high',4,'next-five',0,True),('high-plus-one',5,'next-six',6,False)]
def augment_runner(old):
    marker='        System.out.println("instrumentation:reset-zero");'
    rows=[]
    for name,before,label,_,_ in INJECTED:
        rows.append(f'        System.out.println("instrumentation:{name}");counter.setInt(null,{before});state();\n        tick("instrumented-{label}",true);')
    return old.replace(marker,'\n'.join(rows)+'\n'+marker)
def main():
    p=argparse.ArgumentParser();p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    counter.RUNNER=augment_runner(counter.RUNNER)
    for name,source,sends in CASES:
        result=[counter.build(a.out/name/g,a.jdk,a.api_root,name,g,source,3,sends) for g in counter.GAMES]
        assert result[0]['jar_sha512']==result[1]['jar_sha512'] and result[0]['source_sha512']==result[1]['source_sha512'] and result[0]['trace']==result[1]['trace']
        for row in result:
            trace=row['trace']
            for _,_,label,after,sent in INJECTED:
                at=trace.index('tick:instrumented-'+label)
                assert trace[at+1+sends*int(sent)]==f'counter:{after}',trace[at:at+6]
                assert sum(x.startswith('message:') for x in trace[at+1:at+1+sends*int(sent)])==sends*int(sent)
            row.update({'profile':'typed_static_int_bool_else','comparison_low':3,'comparison_high':5,'instrumented_compound_boundaries':INJECTED})
            (a.out/name/row['game_compiled']/'manifest.json').write_text(json.dumps(row,indent=2)+'\n')
        rows.extend(result)
    (a.out/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n')
    print([(r['name'],r['game_compiled'],len(r['trace'])) for r in rows])
if __name__=='__main__':main()
