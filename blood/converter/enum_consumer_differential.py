#!/usr/bin/env python3
"""Run the actual original mixed-class capture and a valid imported enum/record project."""
import argparse
import json
import pathlib
import tempfile
from classes_nested_projection_differential import (
    RAW, VALID, native, original, run, make_files,
)
P=pathlib.Path
LINKED={
    'demo/Demo.java':'''package demo;
public class Demo{
 public enum Side{LEFT(1),FAR_RIGHT(2);public final int at;Side(int at){this.at=at;}public Side other(){return this==LEFT?FAR_RIGHT:LEFT;}}
 public record Point(int x,int y){public Point plus(Point p){return new Point(x+p.x,y+p.y());}}
 public static int all(Side side){int n=0;for(Side s:Side.values())n+=s.at;return n+side.at;}
}''',
    'witness/Use.java':'''package witness;import demo.Demo.Side;import demo.Demo.Point;public class Use{
 public static int choose(Side side,int n){return switch(side){case LEFT->new Point(n,side.at).x()+side.other().at;case FAR_RIGHT->new Point(side.at,n).y()-side.at;};}
 public static int sum(Side side){int n=0;for(Side s:Side.values())n+=s.at;return n+side.at;}
}''',
}
def altered(path,before,after):
    assert before in LINKED[path],before
    return {**LINKED,path:LINKED[path].replace(before,after)}
REFUSE={
    'wrong_enum_import':altered('witness/Use.java','import demo.Demo.Side;','import other.Demo.Side;'),
    'wildcard_enum_import':altered('witness/Use.java','import demo.Demo.Side;','import demo.Demo.*;'),
    'duplicate_import':altered('witness/Use.java','import demo.Demo.Side;','import demo.Demo.Side;import other.Side;'),
    'incomplete_switch':altered('witness/Use.java','case FAR_RIGHT->new Point(side.at,n).y()-side.at;',''),
    'duplicate_variant':altered('witness/Use.java','case FAR_RIGHT->','case LEFT->'),
    'unknown_variant':altered('witness/Use.java','case FAR_RIGHT->','case UNKNOWN->'),
    'unknown_member':altered('witness/Use.java','side.other().at','side.unknown().at'),
    'write_enum_local':altered('witness/Use.java','n+=s.at;','s=Side.LEFT;'),
    'write_enum_field':altered('witness/Use.java','n+=s.at;','s.at=5;'),
    'shadowed_enum_type':altered('witness/Use.java','int n){return switch(side)','int n){Side Side=side;return switch(side)'),
    'private_enum':altered('demo/Demo.java','public enum Side','enum Side'),
    'private_owner':altered('demo/Demo.java','public class Demo','class Demo'),
    'private_field':altered('demo/Demo.java','public final int at','private final int at'),
    'private_method':altered('demo/Demo.java','public Side other','Side other'),
    'private_record':altered('demo/Demo.java','public record Point','record Point'),
    'custom_record_constructor':altered('demo/Demo.java','public Point plus(Point p)','public Point{ x+=1; }public Point plus(Point p)'),
    'custom_record_accessor':altered('demo/Demo.java','public Point plus(Point p)','public int x(){return x+1;}public Point plus(Point p)'),
    'foreign_private_record_component':altered('witness/Use.java','new Point(n,side.at).x()','new Point(n,side.at).x'),
}
def jvm(java,root,files,kind):
    if kind=='raw':
        files={**files,
         'net/minecraft/world/item/ItemStack.java':'package net.minecraft.world.item; public class ItemStack {}',
         'demo/Run.java':'''package demo;class Run{public static void main(String[] args){
         Demo.Counter c=new Demo.Counter();Demo.Point p=new Demo.Point(2,7).plus(new Demo.Point(3,-4));
         System.out.println(Demo.all(Demo.Side.LEFT)+":"+Demo.all(Demo.Side.FAR_RIGHT)+":"+p.x()+":"+p.y()+":"+c.add(5)+":"+c.add(-2));}}'''}
        main='demo.Run'
    else:
        files={**files,
         'witness/Run.java':'''package witness;import demo.Demo;import demo.Demo.Side;class Run{public static void main(String[] args){
         for(Side s:Side.values()){for(int n:new int[]{Integer.MIN_VALUE,-7,0,5,Integer.MAX_VALUE})System.out.println(Demo.all(s)+":"+Use.sum(s)+":"+Use.choose(s,n));}}}'''}
        main='witness.Run'
    folder=root/('java-'+kind);make_files(folder,files);out=folder/'classes';out.mkdir()
    run([java,'-XX:-UsePerfData','-m','jdk.compiler/com.sun.tools.javac.Main','-d',out,*[folder/k for k in files]])
    return run([java,'-XX:-UsePerfData','-cp',out,main]).strip().splitlines()
def rust(rustc,root,rows,kind,label,checks):
    modules='\n'.join('pub mod '+name+' {\n'+code+'\n}' for name,code in rows)
    if kind=='raw':
        body='''use classes::demo::{Demo,Side,Point,Counter};let mut c=Counter{count:0};let p=Point{x:2,y:7}.plus(&Point{x:3,y:-4});
        println!("{}:{}:{}:{}:{}:{}",Demo::all(Side::Left),Demo::all(Side::FarRight),p.x,p.y,c.add(5),c.add(-2));'''
    else:
        body='''use classes::demo::{Demo,Side};use classes::use_::Use;
        for &s in Side::ALL{for n in [i32::MIN,-7,0,5,i32::MAX]{println!("{}:{}:{}",Demo::all(s),Use::sum(s),Use::choose(s,n));}}'''
    src=root/(label+'.rs');exe=root/label
    src.write_text('#![allow(unused,unused_parens)]\nmod classes{\n'+modules+'\n}\nfn main(){'+body+'}')
    run([rustc,'--edition=2024','-C','overflow-checks='+checks,src,'-o',exe])
    return run([exe]).strip().splitlines()
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for flag in ('blood','previous','rust-hopper','rustc','java','output'):ap.add_argument('--'+flag,required=True,type=P)
    ap.add_argument('--cli',type=P)
    a=ap.parse_args()
    b=a.blood.resolve();p=a.previous.resolve();r=a.rust_hopper.resolve()
    with tempfile.TemporaryDirectory(prefix='hopper-class-enum-proof-') as d:
        root=P(d);raw={'demo/Demo.java':RAW};valid={'demo/Demo.java':VALID}
        old=native(p,raw);new=native(b,raw)
        old_code=dict(old['files'])['demo'];new_code=dict(new['files'])['demo']
        assert new['methods']==old['methods']+1 and new['left']==old['left'] and new_code.startswith(old_code)
        assert 'pub fn all(' in new_code and 'Side::ALL.iter().copied()' in new_code
        ref=original(r,root/'original-raw',valid);ported=native(b,valid)
        expected=jvm(a.java.resolve(),root,valid,'raw')
        assert expected==rust(a.rustc.resolve(),root,ref,'raw','ref-raw','no')==rust(a.rustc.resolve(),root,ported['files'],'raw','blood-raw','yes'),expected
        receipt={'original_mixed_capture':{'methods_before':old['methods'],'methods_after':new['methods'],'previous_module_byte_prefix_retained':True,'explicit_unsupported_todos':new['left'],'jvm_reference_native':expected}}
        old=native(p,LINKED);new=native(b,LINKED)
        assert new['methods']==old['methods']+3
        assert dict(new['files'])['demo'].startswith(dict(old['files'])['demo'])
        caller=dict(new['files'])['use_']
        assert 'pub fn choose(' in caller and 'pub fn sum(' in caller and 'match side' in caller
        assert '::Side as HopperEnumValue' in caller and '::Point as HopperEnumValue' in caller
        ref=original(r,root/'original-linked',LINKED)
        expected=jvm(a.java.resolve(),root,LINKED,'linked')
        assert expected==rust(a.rustc.resolve(),root,ref,'linked','ref-linked','no')==rust(a.rustc.resolve(),root,new['files'],'linked','blood-linked','yes'),expected
        receipt['exact_public_nested_enum_record_imports']={'reported_methods_before':old['methods'],'reported_methods_after':new['methods'],'previous_provider_module_prefix_byte_identical':True,'original_jvm_native_traces':expected,'boundary_values':[-2147483648,-7,0,5,2147483647],'native_checked_arithmetic':True}
        receipt['refusals']=[]
        for name,files in REFUSE.items():
            out=native(b,files)
            body=dict(out['files']).get('use_','')
            assert 'pub fn choose(' not in body and 'pub fn sum(' not in body,(name,body)
            receipt['refusals'].append(name)
        if a.cli:
            for name,files in [('raw',raw),('linked',LINKED)]:
                assert original(a.cli.resolve(),root/('cli-'+name),files)==native(b,files)['files']
            receipt['native_folder_entry']='raw and linked modules identical to backend'
    receipt['scope']='Original captured nested enum values foreach plus exact public nested enum/record imports, exhaustively matched actual variants, immutable constructor/accessor and zero-argument enum methods. Scalar locals only; no unsupported constructors, mutable objects, reflection, wildcard imports or gameplay.'
    a.output.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
if __name__=='__main__':main()
