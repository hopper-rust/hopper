#!/usr/bin/env python3
"""JDK25 symbolic integer constant encoding and threshold-edge fixtures."""
import argparse,json,pathlib
from build_counter import build,BASE,GAMES
def main():
    p=argparse.ArgumentParser();p.add_argument('--api-root',type=pathlib.Path,required=True);p.add_argument('--jdk',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=False);rows=[]
    for threshold in (127,128,32768,2147483647):
        name='counter-'+str(threshold);source=BASE.replace('ticks == 3','ticks == '+str(threshold))
        rs=[build(a.out/name/g,a.jdk,a.api_root,name,g,source,threshold,1) for g in GAMES]
        assert rs[0]['jar_sha512']==rs[1]['jar_sha512'] and rs[0]['source_sha512']==rs[1]['source_sha512'] and rs[0]['trace']==rs[1]['trace']
        for row in rs:
            trace=row['trace'];before=trace.index('instrumentation:set-max')
            assert not any(s.startswith('message:')for s in trace[:before])
            i=trace.index('tick:instrumented-threshold')
            assert trace[i+1:i+3]==['message:Autoport counter','counter:0']
        rows.extend(rs)
    (a.out/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
if __name__=='__main__':main()
