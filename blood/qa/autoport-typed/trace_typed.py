#!/usr/bin/env python3
"""Actual unchanged typed-body source archive trace via signed SDK registrars.

Reuses the stateful signed recorder but injects the same low/high compound
condition boundaries as the original JVM runner and compares every event.
"""
import pathlib,sys
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'autoport-stateful'))
import trace_counter
from build_typed import INJECTED

def main():
    rows=[]
    for name,before,label,_,_ in INJECTED:
        rows.append(f'println!("instrumentation:{name}");super::TICKS.store({before},Ordering::Relaxed);state();tick(&mut host,"instrumented-{label}",true);')
    assert 'INSTRUMENTED_THRESHOLD' in trace_counter.HARNESS
    trace_counter.HARNESS=trace_counter.HARNESS.replace('INSTRUMENTED_THRESHOLD','\n'.join(rows))
    if '--cases' not in sys.argv:sys.argv.extend(['--cases','typed','typed-multi'])
    trace_counter.main()
if __name__=='__main__':main()
