#!/usr/bin/env python3
"""Exact matched release benchmark; never report timings if outputs differ."""
import argparse, json, os, pathlib, statistics, subprocess, tempfile, time, threading
p=argparse.ArgumentParser();p.add_argument('--rust',type=pathlib.Path,required=True);p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--library',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--pairs',type=int,default=31)
a=p.parse_args();env={k:v for k,v in os.environ.items() if not k.startswith("HOPPER_")}
with tempfile.TemporaryDirectory(prefix='hopper-bench-') as tmp:
 work=pathlib.Path(tmp);root=work/'java';root.mkdir()
 for i in range(48):
  (root/f'Mod{i:02d}.java').write_text(f'''package demo;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.minecraft.network.chat.Component;
class Mod{i:02d} {{ void init() {{ ClientTickEvents.END_CLIENT_TICK.register(client -> {{
if (client.player != null) {{ client.player.sendSystemMessage(Component.literal("sample-{i:02d}")); }}
}}); }} }}
''')
 def run(engine):
  exe=str((a.rust if engine=='rust' else a.blood).resolve())
  st=time.perf_counter_ns()
  with tempfile.TemporaryFile() as stdout, tempfile.TemporaryFile() as stderr:
   proc=subprocess.Popen([exe,'convert',str(root),'--json','--library',str(a.library.resolve())],stdout=stdout,stderr=stderr,env=env)
   watchdog=threading.Timer(120,proc.kill);watchdog.start()
   try: pid,status,usage=os.wait4(proc.pid,0);proc.returncode=os.waitstatus_to_exitcode(status)
   finally: watchdog.cancel()
   ms=(time.perf_counter_ns()-st)/1e6
   stdout.seek(0);stderr.seek(0)
   if proc.returncode!=0: raise RuntimeError(stderr.read().decode(errors='replace'))
   return stdout.read(),ms,usage.ru_maxrss

 r,_,_=run('rust');b,_,_=run('blood')
 if r!=b: raise SystemExit('Exact full JSON admission failed. No timing claim.')
 data={'rust':[],'blood':[]}
 for i in range(a.pairs):
  for name in (('rust','blood') if i%2==0 else ('blood','rust')):
   out,ms,rss=run(name)
   assert out==r
   data[name].append({'ms':ms,'rss_kib':rss})
 med={k:{'median_ms':statistics.median(x['ms'] for x in v),'median_rss_mib':statistics.median(x['rss_kib'] for x in v)/1024} for k,v in data.items()}
 receipt={'scope':'48 distinct imported Fabric tick listener files; paired alternating release processes, no network, warm filesystem; all full JSON outputs exact; no SDK or runtime speed claim','pairs':a.pairs,'admitted':True,'median':med,'speedup':med['rust']['median_ms']/med['blood']['median_ms'],'raw':data}
a.out.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({k:v for k,v in receipt.items() if k!='raw'},indent=2))
