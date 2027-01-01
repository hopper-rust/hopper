#!/usr/bin/env python3
"""Original nested class capture and exact imported nested record caller.
Execute both actual converter outputs and compile actual Java fixture sources.
The intentionally unsupported ItemStack field gets only a JVM test stub;
no game API, mutable foreign identity or gameplay support is inferred."""
import argparse
import json
import pathlib
import re
import subprocess
import tempfile
P=pathlib.Path
ROOT=P(__file__).resolve().parents[2]
ORIGINAL=(ROOT/'core/src/convert/classes/tests.rs').read_text()
match=re.search(r'fn enums_records_and_objects\(\)\s*\{\s*let rust = one\(\s*"(class Demo \{[\s\S]*?\n\s*\})",',ORIGINAL)
assert match
RAW='package demo; '+match.group(1)
VALID=RAW.replace('package demo;','package demo; import net.minecraft.world.item.ItemStack;')
LINKED={
'demo/Demo.java':'''package demo; public class Demo{
public static final class Counter{private int count;public Counter(int n){this.count=n;}public int add(int n){count+=n;return count;}public int current(){return count;}}
public record Point(int x,int y){public Point plus(Point p){return new Point(x+p.x,y+p.y());}}
}''',
'witness/Witness.java':'''package witness;import demo.Demo.Point;import demo.Demo.Counter;public class Witness{
public static int point(int n){Point p=new Point(n,2);return p.plus(new Point(3,4)).x();}
public static int mutable(int n){Counter c=new Counter(n);return c.add(1);}
}'''}
REFUSE={
 'private_nested_record':{**LINKED,'demo/Demo.java':LINKED['demo/Demo.java'].replace('public record Point','record Point')},
 'private_outer_class':{**LINKED,'demo/Demo.java':LINKED['demo/Demo.java'].replace('public class Demo','class Demo')},
 'lookalike_import':{**LINKED,'witness/Witness.java':LINKED['witness/Witness.java'].replace('import demo.Demo.Point;','import other.Demo.Point;')},
 'wildcard_import':{**LINKED,'witness/Witness.java':LINKED['witness/Witness.java'].replace('import demo.Demo.Point;','import demo.Demo.*;')},
 'duplicate_import':{**LINKED,'witness/Witness.java':LINKED['witness/Witness.java'].replace('import demo.Demo.Point;','import demo.Demo.Point;import other.Point;')},
}
STRICT_RECORD_REFUSALS={
 'original_compact_constructor': 'class Main{record R(int x){R{if(x<0)throw new RuntimeException();}int f(){return x+1;}}}',
 'original_division': 'class Main{record R(int x){int f(){return x/-1;}}}',
 'original_constant_overflow': 'class Main{record R(int x){int f(){return (100000*100000)+x;}}}',
 'original_partial_record': 'class Main{record R(int x){int f(){return x+1;}Object g(){return unknown();}}}',
 'nested_self_constructor_with_compact_constructor': 'class Main{record R(int x){R{if(x<0)throw new RuntimeException();}R f(R o){return new R(x+o.x);}}}',
 'nested_self_constructor_division': 'class Main{record R(int x){R f(R o){return new R(x/o.x);}}}',
 'nested_self_constructor_constant_overflow': 'class Main{record R(int x){R f(R o){return new R((100000*100000)+o.x);}}}',
 'nested_self_constructor_partial_record': 'class Main{record R(int x){R f(R o){return new R(x+o.x);}Object g(){return unknown();}}}',
 'nested_self_constructor_unknown_accessor': 'class Main{record R(int x){R f(R o){return new R(o.unknown());}int unknown(){return x;}}}',
}
def run(argv, *, data=None, cwd=ROOT, timeout=180):
    r=subprocess.run([str(v) for v in argv],cwd=cwd,input=data,text=True,capture_output=True,timeout=timeout)
    if r.returncode:raise RuntimeError(f'{argv[0]} exit {r.returncode}: {r.stderr[-8000:]}')
    return r.stdout
def make_files(folder,files):
    folder.mkdir(parents=True,exist_ok=True)
    for name,text in files.items():
        f=folder/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(text)
def native(exe,files):
    return json.loads(run([exe],data=json.dumps([{'path':name,'text':v} for name,v in files.items()])))['classes']
def original(exe,folder,files):
    make_files(folder,files)
    return json.loads(run([exe,'convert',folder,'--json']))['classes']
def rust_trace(rustc,root,label,rows,which):
    modules='\n'.join('pub mod '+name+' {\n'+code+'\n}' for name,code in rows)
    if which=='nested':
        body='''use classes::demo::{Counter,Point,Side};let mut c=Counter{count:0};
let p=Point{x:2,y:7}.plus(&Point{x:3,y:-4});
println!("{}:{}:{}:{}:{}:{}",p.x,p.y,c.add(5),c.add(-2),Side::Left.at(),Side::Left.other().at());'''
    else:
        body='''use classes::demo::Counter;use classes::witness::Witness;
let mut c=Counter::new(7);
println!("{}:{}:{}:{}",Witness::point(2),Witness::point(-5),c.add(3),c.current());'''
    rs=root/(label+'.rs');exe=root/label
    rs.write_text('#![allow(unused,unused_parens)]\nmod classes{\n'+modules+'\n}\nfn main(){'+body+'}')
    run([rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
    return run([exe]).strip()
def jvm_trace(java,root,files,which):
    folder=root/('java-'+which)
    if which=='nested':
        files={**files,
          'net/minecraft/world/item/ItemStack.java':'package net.minecraft.world.item; public class ItemStack {}',
          'demo/Run.java':'''package demo;class Run{public static void main(String[] args){
Demo.Counter c=new Demo.Counter();Demo.Point p=new Demo.Point(2,7).plus(new Demo.Point(3,-4));
System.out.println(p.x()+":"+p.y()+":"+c.add(5)+":"+c.add(-2)+":"+Demo.Side.LEFT.at+":"+Demo.Side.LEFT.other().at);}}'''}
        main='demo.Run'
    else:
        files={**files,
            'witness/Run.java':'''package witness;import demo.Demo.Counter;public class Run{public static void main(String[] args){
Counter c=new Counter(7);System.out.println(Witness.point(2)+":"+Witness.point(-5)+":"+c.add(3)+":"+c.current());}}'''}
        main='witness.Run'
    make_files(folder,files)
    output=folder/'classes';output.mkdir()
    sources=[folder/name for name in files]
    run([java,'-XX:-UsePerfData','-m','jdk.compiler/com.sun.tools.javac.Main','-d',output,*sources])
    return run([java,'-XX:-UsePerfData','-cp',output,main]).strip()
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('blood','previous','rust-hopper','rustc','java','output'):ap.add_argument('--'+key,required=True,type=P)
    ap.add_argument('--cli',type=P)
    a=ap.parse_args();b=a.blood.resolve();p=a.previous.resolve();r=a.rust_hopper.resolve()
    with tempfile.TemporaryDirectory(prefix='hopper-nested-projection-proof-') as td:
        root=P(td)
        raw={'demo/Demo.java':RAW};valid={'demo/Demo.java':VALID}
        raw_old=native(p,raw);raw_new=native(b,raw)
        old_module=dict(raw_old['files'])['demo'];new_module=dict(raw_new['files'])['demo']
        assert raw_new['methods']==raw_old['methods']+2 and new_module.startswith(old_module)
        assert 'pub fn add(' in new_module and 'pub fn plus(' in new_module
        assert 'TODO (Java): none' in new_module and 'TODO (Java): stack' in new_module
        assert 'pub fn all(' not in new_module
        report={'actual_capture':{'old_methods':raw_old['methods'],'new_methods':raw_new['methods'],
                    'prior_enum_module_prefix_byte_identical':True,'unsupported_itemstack_todos':2,'outer_enum_consumer_still_not_emitted':True}}
        actual=native(b,valid);reference=original(r,root/'original-nested',valid)
        jvm=jvm_trace(a.java.resolve(),root,valid,'nested')
        old_run=rust_trace(a.rustc.resolve(),root,'reference-nested',reference,'nested')
        new_run=rust_trace(a.rustc.resolve(),root,'native-nested',actual['files'],'nested')
        assert jvm==old_run==new_run,(jvm,old_run,new_run)
        report['legitimate_import_nested_fixture']={'jvm_original_and_blood_output':jvm,'methods':actual['methods'],'left':actual['left']}
        linked_old=native(p,LINKED);linked=native(b,LINKED);linked_ref=original(r,root/'original-linked',LINKED)
        witness=dict(linked['files'])['witness']
        assert 'pub fn point(' in witness and 'use super::demo::Point as HopperForeign1Value' in witness and 'pub fn mutable(' not in witness
        jvm=jvm_trace(a.java.resolve(),root,LINKED,'linked')
        old_run=rust_trace(a.rustc.resolve(),root,'reference-linked',linked_ref,'linked')
        new_run=rust_trace(a.rustc.resolve(),root,'native-linked',linked['files'],'linked')
        assert jvm==old_run==new_run,(jvm,old_run,new_run)
        report['linked_public_record_and_constructor']={'previous_methods':linked_old['methods'],'new_methods':linked['methods'],
            'jvm_original_and_blood_output':jvm,'exact_import_reference_method_emitted':True,'mutable_foreign_call_refused':True}
        report['refusals']=[]
        for name,files in REFUSE.items():
            result=native(b,files)
            assert 'pub fn point(' not in dict(result['files']).get('witness',''), (name,result)
            report['refusals'].append(name)
        report['strict_previous_record_refusals']=[]
        for name,source in STRICT_RECORD_REFUSALS.items():
            files={'Main.java':source}
            old=native(p,files);new=native(b,files)
            assert old==new and not any('pub struct R' in code for _,code in new['files']),name
            report['strict_previous_record_refusals'].append(name)
        if a.cli:
            for name,fs in [('raw',raw),('linked',LINKED)]:
                cli=original(a.cli.resolve(),root/('cli-'+name),fs)
                assert cli==native(b,fs)['files'],name
            report['native_folder_entry']='raw and linked class modules identical to native backend'
    report['scope']='Actual original class test capture with legitimate ItemStack import added for JVM validation. Same Java source compiles/runs on JVM; original and Blood-generated Rust execute equal results. Exact qualified nested record import links closed immutable constructor/method/accessor; mutable foreign object/outer enum consumer remain unported. ItemStack is a stub only in the JVM fixture and explicitly unsupported in emitted class source. No game integration.'
    a.output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(report,ensure_ascii=False))
if __name__=='__main__':main()
