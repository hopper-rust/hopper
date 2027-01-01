import csv,sys,json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
src=Path(sys.argv[1]); out=Path(sys.argv[2]); build=Path(sys.argv[3]) if len(sys.argv)>3 else None
rows={x['workload']:x for x in csv.DictReader((src/'final-runtime-public.csv').open())}
bg='#0c1018'; panel='#151c29'; rust='#8eaacc'; blood='#ff455d'; text='#f2f6fa'; dim='#b6c2d0'; grid='#354052'; amber='#ffc875'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':text,'axes.labelcolor':dim,'xtick.color':dim,'ytick.color':text})
fig=plt.figure(figsize=(15,11.4),dpi=175,facecolor=bg)
fig.text(.047,.951,'HOPPER',fontsize=39,fontweight='bold',color=text)
fig.text(.247,.951,'BLOOD',fontsize=39,fontweight='bold',color=blood)
fig.text(.420,.951,'VS RUST',fontsize=39,fontweight='bold',color=rust)
fig.text(.049,.915,'STRICT FINAL RUNTIME BENCHMARK   /   RELEASE BUILDS   /   BLOOD 0.0.29',fontsize=12.5,fontweight='bold',color=dim)
fig.text(.049,.884,'15 exact-output workloads. 31 interleaved samples per pair.',fontsize=17,color=text)
fig.text(.80,.921,'QUIET WINDOW',fontsize=12,fontweight='bold',color='#7fe3bd')
fig.text(.80,.895,'Linux shared cloud',fontsize=10,color=dim)
fig.text(.82,.862,'● RUST',fontsize=11,color=rust,fontweight='bold');fig.text(.902,.862,'● BLOOD',fontsize=11,color=blood,fontweight='bold')
def box(x,y,w,h):fig.patches.append(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.008,rounding_size=.013',facecolor=panel,edgecolor='#202b3a',lw=1,transform=fig.transFigure,zorder=-5))
def title(x,y,s,sub):fig.text(x,y,s,fontsize=15,fontweight='bold');fig.text(x,y-.025,sub,fontsize=10,color=dim)
def axes(x,y,w,h):
 a=fig.add_axes([x,y,w,h],facecolor=panel);[sp.set_visible(False) for sp in a.spines.values()];a.tick_params(length=0,labelsize=10.6);return a
def plot_pairs(a,names,labels,xmax,fmt='.2f'):
 y=np.arange(len(names))[::-1];r=[float(rows[n]['rust_p50_ms']) for n in names];b=[float(rows[n]['blood_p50_ms']) for n in names]
 a.barh(y+.15,r,height=.25,color=rust,zorder=3);a.barh(y-.15,b,height=.25,color=blood,zorder=3);a.set_yticks(y,labels);a.set_xlim(0,xmax);a.grid(axis='x',color=grid,alpha=.6,zorder=0);a.set_axisbelow(True);a.tick_params(axis='x',labelsize=9)
 for ys,rr,bb in zip(y,r,b):
  a.text(rr+xmax*.012,ys+.15,format(rr,fmt),fontsize=9,color=rust,va='center');a.text(bb+xmax*.012,ys-.15,format(bb,fmt),fontsize=9,color=blood,va='center')
 a.set_ylim(-.55,len(names)-.45)
box(.04,.515,.45,.322);box(.51,.515,.45,.322)
title(.06,.806,'01  LOCAL HTTP','Median latency • ms • exact full responses')
plot_pairs(axes(.185,.540,.285,.214),['/api/library','/api/library/full','/api/library/entries','/api/survey/find?q=Sodium','/api/builds'],['Library stats','Full library','Library entries','Survey find','Build list'],2.85)
title(.53,.806,'02  JAVA CONVERSION','Median latency • ms • entire original result JSON')
plot_pairs(axes(.665,.625,.27,.128),['convert_exact/key_loop_in_a_tick','convert_exact/chat_and_null_checks','convert_exact/hud_drawing_and_messages'],['Key loop','Chat / null','HUD drawing'],1.95)
fig.text(.53,.588,'1.58–1.73× faster on these three exact fixtures',fontsize=13,color='#7fe3bd',fontweight='bold')
fig.text(.53,.550,'Direct original Rust core oracle; not a CLI library-load advantage.',fontsize=10,color=dim)
box(.04,.276,.45,.209);box(.51,.276,.45,.209)
title(.06,.454,'03  LOCAL JAR CHECKING','Median process latency • ms • exact full reports')
plot_pairs(axes(.185,.300,.285,.098),['checker/synthetic.jar','checker/trusted_0_craftable-items-1.9.0.jar'],['Synthetic JAR','Craftable JAR'],45)
title(.53,.454,'04  BROWSER STARTER','Median fresh-process latency • ms • exact ZIP contents')
plot_pairs(axes(.675,.300,.26,.098),['browser_starter/data','browser_starter/flow_keys_scaffold'],['Resource-only','Flow / key'],420,fmt='.1f')
box(.04,.096,.45,.150);box(.51,.096,.45,.150)
fig.text(.06,.218,'05  SERVER MEMORY',fontsize=15,fontweight='bold')
r=float(rows['/api/library/full']['rust_p50_peak_rss_kib'])/1024;b=float(rows['/api/library/full']['blood_p50_peak_rss_kib'])/1024
fig.text(.062,.184,'Peak RSS • warm full-library response',fontsize=10,color=dim)
fig.text(.064,.126,f'{r:.1f} MiB',fontsize=25,color=rust,fontweight='bold');fig.text(.292,.126,f'{b:.1f} MiB',fontsize=25,color=blood,fontweight='bold')
fig.text(.53,.218,'06  BUILD DIAGNOSTIC',fontsize=15,fontweight='bold')
if build and build.exists():
 x=json.load(build.open());s=x.get('build_summary',{})
 if all(k in s and 'compiler_cold' in s[k] for k in ('rust','blood')):
  rr=s['rust']['compiler_cold']['p50_ms']/1000;bb=s['blood']['compiler_cold']['p50_ms']/1000
  re=s['rust']['edited_warm']['p50_ms']/1000;be=s['blood']['edited_warm']['p50_ms']/1000
  fig.text(.53,.184,'Cold server release build • one paired trial',fontsize=10,color=amber)
  fig.text(.535,.139,f'{rr:.1f}s',fontsize=24,color=rust,fontweight='bold');fig.text(.78,.139,f'{bb:.1f}s',fontsize=24,color=blood,fontweight='bold')
  fig.text(.53,.108,f'Edited: {re:.2f}s Rust / {be:.2f}s Blood • differing coverage',fontsize=10,color=dim)
 else:
  fig.text(.53,.184,'Final build trial incomplete; no comparative ratio.',fontsize=10,color=amber)
  fig.text(.53,.139,'See earlier diagnostic pilot',fontsize=17,color=dim)
else:
 fig.text(.53,.184,'Server compilation is separate from runtime.',fontsize=10,color=dim)
 fig.text(.53,.139,'End-user native compile remains Rust.',fontsize=16,color=text,fontweight='bold')
fig.text(.048,.060,'SCOPE: Blood checks digest/embedded license extra; browser includes fresh Node + WASM startup. Not warm browser latency or .hmod launcher compile.',fontsize=10,color=dim)
fig.text(.048,.036,'SOURCE: kwent1/hopper-blood  •  benchmarks/hopper/strict-final  •  31 runs/pair, 5 server starts  •  lower latency is better',fontsize=9.5,color=dim)
fig.savefig(out,facecolor=bg,bbox_inches=None,pad_inches=0)
