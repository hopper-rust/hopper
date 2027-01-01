#!/usr/bin/env python3
"""Audit two named original writers against the real native converter, without loading the game."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

ap=argparse.ArgumentParser(description=__doc__)
for name in ('rust','blood','rustc','java','output'):
    ap.add_argument('--'+name, required=True, type=Path)
a=ap.parse_args()
repo=Path(__file__).resolve().parents[2]
def run(cmd,*,data=None):
    return subprocess.run([str(v) for v in cmd],input=data,text=True,capture_output=True,cwd=repo,timeout=45,check=True).stdout
def convert(folder,src):
    folder.mkdir()
    (folder/'Demo.java').write_text(src)
    old=dict(json.loads(run([a.rust.resolve(),'convert',folder,'--json']))['classes'])['demo']
    new=dict(json.loads(run([a.blood.resolve()],data=json.dumps([{'path':'Demo.java','text':src}])))['classes']['files'])['demo']
    return old,new
def audit(folder,src,exercise):
    old,new=convert(folder,src)
    assert old==new, (folder.name,'generated modules differ')
    outputs=[]
    for tag,code in [('original',old),('blood',new)]:
        rs=folder/(tag+'.rs');binary=folder/tag
        rs.write_text('#![allow(unused,unused_parens)]\nmod demo {\n'+code+'\n}\nuse demo::Demo; fn main(){'+exercise+'}')
        run([a.rustc.resolve(),'--edition=2024','-O',rs,'-o',binary])
        outputs.append(run([binary]).splitlines())
    assert outputs[0]==outputs[1]
    return outputs[0]
with tempfile.TemporaryDirectory(prefix='native-class-named-') as td:
    base=Path(td)
    color_methods=[
      ('rgb','int r,int g,int b','color(r,g,b)','-1,256,19'),('argb','int a,int r,int g,int b','color(a,r,g,b)','-4,19,256,-1'),
      ('paint','int a,int c','color(a,c)','17,-123'),('tint','float a,int c','color(a,c)','0.5,-123'),
      ('white','float a','white(a)','0.125'),('black','int a','black(a)','240'),('opaque','int c','opaque(c)','-2147483648'),
      ('alpha','int c','alpha(c)','-775533'),('red','int c','red(c)','-775533'),('green','int c','green(c)','-775533'),('blue','int c','blue(c)','-775533'),
    ]
    color='import net.minecraft.util.ARGB; class Demo {'+''.join('static int '+n+'('+p+'){return ARGB.'+call+';}' for n,p,call,args in color_methods)+'}'
    values=audit(base/'colors', color, ''.join('println!("{}",Demo::'+n+'('+args+'));' for n,p,call,args in color_methods))
    assert len(values)==11
    # Compare JDK 21 with the original and Blood code, for a declared locale;
    # no general default-locale, arbitrary-format or game runtime claim.
    fmt='class Demo { static String value(String s,int n){return String.format("{%s}: %d/%02d%%",s,n,n);} }'
    args=['"Ω",3','"x",0','"{}%",-7','"🎵",127']
    fmt_values=audit(base/'format',fmt,''.join('println!("{}",Demo::value('+v+'));' for v in args))
    java=base/'Main.java';java.write_text('class Main { public static void main(String[] args){java.util.Locale.setDefault(java.util.Locale.ROOT);'+''.join('System.out.println(Demo.value('+v+'));' for v in args)+'}}'+fmt)
    assert fmt_values==run([a.java.resolve(),java]).splitlines()
    refuses={}
    for name,src in [('float_rounding','class Demo{static String f(double x){return String.format("%.1f",x);}static int safe(int x){return x+1;}}'),
                     ('shadowed_argb','import other.ARGB;class Demo{static int f(int x){return ARGB.red(x);}static int safe(int x){return x+1;}}')]:
        old,new=convert(base/name,src)
        assert 'pub fn f(' not in new and 'pub fn safe(' in new
        refuses[name]={'blood_refused':True,'original_refused':'pub fn f(' not in old}
    result={'scope':'Single-source closed native class entry, exact original Rust module text and executable output. No in-game/graphics/locale-general claim.',
            'color':{'writer':'Writer::color','module_bytes_identical':True,'signed_i32_outputs':dict(zip((x[0] for x in color_methods),map(int,values)))},
            'formatted':{'writer':'Writer::formatted','module_bytes_identical':True,'java_root_locale_output':fmt_values},'refusals':refuses}
a.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print('2 exact original modules, 11 color observations, 4 original Java text observations, 2 deliberate refusals')
