#!/usr/bin/env python3
"""Prove portable class ARGB and String.format against both converters and a JVM oracle."""
import argparse
import json
import pathlib
import subprocess
import tempfile

P = pathlib.Path
REPO = P(__file__).resolve().parents[2]
p = argparse.ArgumentParser(description=__doc__)
for key in ('rust','blood','previous','rustc','java','output'):
    p.add_argument('--'+key, required=True, type=P)
a=p.parse_args()
RUST,BLOOD,PREVIOUS,RUSTC,JAVA=(getattr(a,key).resolve() for key in ('rust','blood','previous','rustc','java'))
def run(args, data=None):
    return subprocess.run([str(x) for x in args],cwd=REPO,input=data,text=True,
                          capture_output=True,timeout=90,check=True).stdout
def request(files):
    return json.dumps([{'path':n,'text':v} for n,v in files.items()])
def converted(folder,files):
    folder.mkdir()
    for n,v in files.items():
        f=folder/n;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(v)
    old=json.loads(run([RUST,'convert',folder,'--json']))['classes']
    before=json.loads(run([PREVIOUS],request(files)))['classes']
    new=json.loads(run([BLOOD],request(files)))['classes']
    return old,before,new

COLOR_METHODS=[
    ('rgb','int r,int g,int b','color(r,g,b)','-1,256,19'),
    ('argb','int a,int r,int g,int b','color(a,r,g,b)','-4,19,256,-1'),
    ('paint','int a,int c','color(a,c)','17,-123'),
    ('tint','float a,int c','color(a,c)','0.5,-123'),
    ('white','float a','white(a)','0.125'),
    ('black','int a','black(a)','240'),
    ('opaque','int c','opaque(c)','-2147483648'),
    ('alpha','int c','alpha(c)','-775533'),
    ('red','int c','red(c)','-775533'),
    ('green','int c','green(c)','-775533'),
    ('blue','int c','blue(c)','-775533'),
    ('originalRedDiv','int c','red(c+1)/2','-775533'),
    ('originalWhiteHalf','float a','white(a/2)','0.75'),
    ('originalRgb','int r,int g','color(r,g,0)','-3,130'),
]
COLOR_DEMO='import net.minecraft.util.ARGB; class Demo {'+''.join('public static int '+n+'('+sig+'){return ARGB.'+body+';}' for n,sig,body,_ in COLOR_METHODS)+'}'
COLOR_WITNESS='class Witness{public static int f(int x){return Demo.red(x)+Demo.green(x)+Demo.blue(x);}public static int g(int x){return Demo.paint(-1,x);} }'
# Independent integer-bit arithmetic and f32 alpha source model of the original
# Hopper ARGB contract. This is not a copy of nor execution of Minecraft's API.
COLOR_ORACLE='''class ARGB{
static int color(int r,int g,int b){return color(255,r,g,b);}
static int color(int a,int r,int g,int b){return (a*16777216)+((r&255)*65536)+((g&255)*256)+(b&255);}
static int color(int a,int c){return (a*16777216)+(c&16777215);}
static int color(float a,int c){return color((int)Math.floor(a*255.0f),c);}
static int white(float a){return color(a,16777215);}
static int black(int a){return a*16777216;}
static int opaque(int c){return c|0xff000000;}
static int alpha(int c){return (int)(Integer.toUnsignedLong(c)/16777216)%256;}
static int red(int c){return (int)(Integer.toUnsignedLong(c)/65536)%256;}
static int green(int c){return (int)(Integer.toUnsignedLong(c)/256)%256;}
static int blue(int c){return (int)(Integer.toUnsignedLong(c)%256);}
}'''
FMT_DEMO='''class Demo {
public static String f(String s,int n,boolean ready){return String.format("{%s}: %d/%03d, %s%%",s,n,n,ready);}
public static String g(long n){return String.format("Ω%d",n);}
public static String h(String s){return String.format("[%s]{%%}",s);}
}'''
FMT_WITNESS='''class Witness{public static String f(String s,int n){return Demo.f(s,n,true).trim();} public static String g(long n){return Demo.g(n).concat("!");}}'''

def rust_name(name):
    return ''.join(('_'+c.lower() if c.isupper() else c) for c in name)
def evaluate(root, label, rows, exercise):
    modules='\n'.join('mod '+n+' {\n'+code+'\n}' for n,code in rows)
    src=root/(label+'.rs'); exe=root/label
    src.write_text('#![allow(unused,unused_parens)]\n'+modules+'\nuse demo::Demo; use witness::Witness;\nfn main(){'+exercise+'}')
    run([RUSTC,'--edition=2024','-O',src,'-o',exe])
    return run([exe]).splitlines()
def main_java(root,source):
    src=root/'Main.java';src.write_text(source)
    return run([JAVA,src]).splitlines()
with tempfile.TemporaryDirectory(prefix='hopper-class-static-proof-') as td:
    root=P(td);report={}
    for lane,demo,witness in [('color',COLOR_DEMO,COLOR_WITNESS),('format',FMT_DEMO,FMT_WITNESS)]:
        lane_dir=root/lane
        old,before,new=converted(lane_dir,{'Demo.java':demo,'Witness.java':witness})
        singleton={'Demo.java':demo}
        old_single=json.loads(run([PREVIOUS],request(singleton)))['classes']
        new_single=json.loads(run([BLOOD],request(singleton)))['classes']
        assert old_single==new_single, (lane,'closed native class displaced')
        if lane=='color':
            rust_calls=[f'Demo::{rust_name(n)}({args})' for n,_,_,args in COLOR_METHODS]
            java_calls=[f'Demo.{n}({args+("f" if sig.startswith("float") and "," not in args else "")})' for n,sig,_,args in COLOR_METHODS]
            # Java float literal suffix applies to the first argument only.
            java_calls[3]='Demo.tint(0.5f,-123)'
            rust_calls += ['Witness::f(-775533)','Witness::g(123456)']
            java_calls += ['Witness.f(-775533)','Witness.g(123456)']
            java_source=COLOR_ORACLE+demo.removeprefix('import net.minecraft.util.ARGB; ')+witness
        else:
            rust_calls=['Demo::f("Ω🎵",3,true)','Demo::f("x",-7,false)','Demo::f("",0,true)',
                        'Demo::g(-9223372036854775807_i64)','Demo::h("😀{}")',
                        'Witness::f("x",127)','Witness::g(9223372036854775807_i64)']
            java_calls=[x.replace('::','.').replace('_i64','L') for x in rust_calls]
            java_source=demo+witness
        exercise=''.join('println!("{}",'+v+');' for v in rust_calls)
        java_program='class Main{public static void main(String[] args){java.util.Locale.setDefault(java.util.Locale.ROOT);'+''.join('System.out.println('+v+');' for v in java_calls)+'}}'+java_source
        base_output=evaluate(lane_dir,'reference',old,exercise)
        blood_output=evaluate(lane_dir,'native',new['files'],exercise)
        jvm=main_java(lane_dir,java_program)
        assert base_output==blood_output==jvm, (lane,base_output,blood_output,jvm)
        assert new['methods']>before['methods'],(lane,before['methods'],new['methods'])
        report[lane]={'previous_methods':before['methods'],'new_methods':new['methods'],
                      'new_left':new['left'],'observations':len(jvm),'jvm_outputs':jvm,
                      'previous_singleton_class_result_unchanged':True}
    refusal_cases={
        'missing_argb_import':'class Demo{ static int f(int n){return ARGB.red(n);} }',
        'lookalike_argb_import':'import other.ARGB; class Demo{static int f(int n){return ARGB.red(n);}}',
        'ambiguous_argb_import':'import other.ARGB; import net.minecraft.util.ARGB; class Demo{static int f(int n){return ARGB.red(n);}}',
        'shadow_argb_field':'import net.minecraft.util.ARGB;class Demo{static int ARGB;static int f(int n){return ARGB.red(n);}}',
        'shadow_generic_argb':'import net.minecraft.util.ARGB;class Demo{static Holder<Integer> ARGB;static int f(int n){return ARGB.red(n);}}',
        'shadow_array_argb':'import net.minecraft.util.ARGB;class Demo{static Object[] ARGB;static int f(int n){return ARGB.red(n);}}',
        'shadow_generic_string':'class Demo{static Holder<Integer> String;static boolean f(int n){return String.format("%d",n).isEmpty();}}',
        'shadow_compound_argb':'import net.minecraft.util.ARGB;class Demo{static Object first, ARGB;static int f(int n){return ARGB.red(n);}}',
        'wrong_argb_width':'import net.minecraft.util.ARGB;class Demo{static int f(long n){return ARGB.red(n);}}',
        'unknown_argb_member':'import net.minecraft.util.ARGB;class Demo{static int f(int n){return ARGB.someMethod(n);}}',
        'shadow_string_import':'import some.String;class Demo{static boolean f(int n){return String.format("%d",n).isEmpty();}}',
        'unknown_wildcard_string':'import some.*;class Demo{static boolean f(int n){return String.format("%d",n).isEmpty();}}',
        'runtime_format':'class Demo{static String f(String s){return String.format(s,1);}}',
        'malformed_zero_width':'class Demo{static String f(int n){return String.format("%00d",n);}}',
        'precision_format':'class Demo{static String f(double x){return String.format("%.1f",x);}}',
        'locale_overload':'import java.util.Locale;class Demo{static String f(int n){return String.format(Locale.FRANCE,"%d",n);}}',
        'missing_arg':'class Demo{static String f(int n){return String.format("%d%s",n);}}',
        'extra_arg':'class Demo{static String f(int n){return String.format("%s",n,n);}}',
        'nullable_arg':'class Demo{static String f(int n){return String.format("%s",null);}}',
    }
    report['refusals']=[]
    for name,demo in refusal_cases.items():
        demo=demo[:demo.rfind('}')]+ ' static int safe(int x){return x+1;} }'
        result=json.loads(run([BLOOD],request({'Demo.java':demo,'Witness.java':'class Witness{}'})))['classes']
        code=dict(result['files'])['demo']
        assert 'pub fn safe(' in code and 'pub fn f(' not in code,(name,code)
        report['refusals'].append(name)
    report['scope']='Actual two-file native converter and original Rust CLI; compiled Rust executed. Actual Java 21 root-locale literal formatting; independently authored Java packed-bit/f32 arithmetic model, not Minecraft API runtime.'
a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({k:(v if not isinstance(v,dict) else {x:y for x,y in v.items() if x!='jvm_outputs'}) for k,v in report.items()})
