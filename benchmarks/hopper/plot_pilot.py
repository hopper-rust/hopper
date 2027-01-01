import csv,sys,math,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import NullLocator
import numpy as np
src=Path(sys.argv[1]); out=Path(sys.argv[2])
rows={x['workload']:x for x in csv.DictReader((src/'pilot-public.csv').open())}
bg='#0c1018'; panel='#151c29'; rust='#8eaacc'; blood='#ff455d'; text='#f2f6fa'; dim='#b6c2d0'; grid='#354052'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':text,'axes.labelcolor':dim,'xtick.color':dim,'ytick.color':text})
fig=plt.figure(figsize=(15,10.3),dpi=170,facecolor=bg)
fig.text(.047,.945,'HOPPER',fontsize=40,fontweight='bold',color=text)
fig.text(.247,.945,'BLOOD',fontsize=40,fontweight='bold',color=blood)
fig.text(.420,.945,'VS RUST',fontsize=40,fontweight='bold',color=rust)
fig.text(.049,.903,'THE NATIVE PERFORMANCE PILOT    /    RELEASE BUILDS    /    BLOOD 0.0.29',fontsize=13,fontweight='bold',color=dim)
fig.text(.049,.87,'Matched outputs first. Measured speed second.',fontsize=19,color=text)
fig.text(.812,.904,'PRELIMINARY',fontsize=12,fontweight='bold',color='#ffc875')
fig.text(.81,.879,'Shared cloud machine',fontsize=10,color=dim)
def box(x,y,w,h):fig.patches.append(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.008,rounding_size=.013',facecolor=panel,edgecolor='#202b3a',lw=1,transform=fig.transFigure,zorder=-5))
def title(x,y,s,sub):fig.text(x,y,s,fontsize=16,fontweight='bold');fig.text(x,y-.028,sub,fontsize=10,color=dim)
def axes(x,y,w,h):
 a=fig.add_axes([x,y,w,h],facecolor=panel);[sp.set_visible(False) for sp in a.spines.values()];a.tick_params(length=0,labelsize=11);return a
box(.04,.425,.45,.395);box(.51,.425,.45,.395)
title(.06,.785,'01  LOCAL HTTP','Median latency • milliseconds • exact response JSON/bytes')
title(.53,.785,'02  LOCAL CHECK + CONVERT','Median end-to-end process latency • milliseconds')
def plot_pairs(a,names,labels,xmax):
 y=np.arange(len(names))[::-1];r=[float(rows[n]['rust_p50_ms']) for n in names];b=[float(rows[n]['blood_p50_ms']) for n in names]
 a.barh(y+.15,r,height=.25,color=rust,label='Rust',zorder=3);a.barh(y-.15,b,height=.25,color=blood,label='Blood',zorder=3)
 a.set_yticks(y,labels);a.set_xlim(0,xmax);a.grid(axis='x',color=grid,alpha=.6,zorder=0);a.set_axisbelow(True);a.tick_params(axis='x',labelsize=9)
 for ys,rr,bb in zip(y,r,b):
  a.text(rr+xmax*.012,ys+.15,f'{rr:.2f}',fontsize=9,color=rust,va='center')
  a.text(bb+xmax*.012,ys-.15,f'{bb:.2f}',fontsize=9,color=blood,va='center')
 a.set_ylim(-.55,len(names)-.45)
plot_pairs(axes(.185,.454,.285,.270),['/api/library','/api/library/full','/api/library/entries','/api/survey/find?q=Sodium','/api/builds'],['Library stats','Full library','Library entries','Survey find','Build list'],3.35)
plot_pairs(axes(.665,.454,.272,.270),['checker/craftable-items-1.9.0.jar','checker/synthetic.jar','convert/key_loop_in_a_tick','convert/chat_and_null_checks','convert/hud_drawing_and_messages'],['Craftable JAR','Synthetic JAR','Key loop','Chat / null check','HUD drawing'],43)
box(.04,.155,.45,.24);box(.51,.155,.45,.24)
title(.06,.36,'03  SERVER MEMORY','Peak RSS during warm full-library check')
title(.53,.36,'04  BUILD DIAGNOSTIC','Different pilot runs • one trial each • seconds')
r=float(rows['/api/library/full']['rust_p50_peak_rss_kib'])/1024;b=float(rows['/api/library/full']['blood_p50_peak_rss_kib'])/1024
for y,val,c,n in [(.29,r,rust,'RUST'),(.225,b,blood,'BLOOD')]:
 fig.text(.062,y,n,fontsize=11,fontweight='bold',color=c)
 fig.text(.185,y-0.012,f'{val:.1f} MiB',fontsize=24,fontweight='bold',color=c)
fig.text(.06,.177,'Blood server uses more memory in this pilot.',fontsize=10,color=dim)
# Build data explicitly labeled diagnostic, not paired.
fig.text(.53,.286,'COLD',fontsize=11,color=dim,fontweight='bold')
fig.text(.64,.273,'181.2s',fontsize=24,color=rust,fontweight='bold')
fig.text(.825,.273,'39.0s',fontsize=24,color=blood,fontweight='bold')
fig.text(.53,.218,'EDITED',fontsize=11,color=dim,fontweight='bold')
fig.text(.64,.205,'9.78s',fontsize=23,color=rust,fontweight='bold')
fig.text(.825,.205,'1.80s',fontsize=23,color=blood,fontweight='bold')
fig.text(.53,.172,'Non-paired n=1; not a definitive compile ratio.',fontsize=10,color='#ffc875')
fig.text(.048,.106,'READ THE RESULTS CAREFULLY',fontsize=12,fontweight='bold',color='#ffc875')
fig.text(.048,.078,'9 interleaved runtime samples per pair. Converter tests match six output fields but Blood avoids the original Rust CLI library-load cost.',fontsize=10.4,color=dim)
fig.text(.048,.053,'Checker outputs match; Blood also verifies a digest. The benchmark is not full-feature parity or launcher Rust compile performance.',fontsize=10.4,color=dim)
fig.text(.048,.027,'SOURCE: kwent1/hopper-blood • benchmarks/hopper • preliminary shared-machine measurements • lower latency is better',fontsize=9.5,color=dim)
fig.text(.82,.843,'● RUST',fontsize=11,color=rust,fontweight='bold');fig.text(.902,.843,'● BLOOD',fontsize=11,color=blood,fontweight='bold')
fig.savefig(out,facecolor=bg,bbox_inches=None,pad_inches=0)
