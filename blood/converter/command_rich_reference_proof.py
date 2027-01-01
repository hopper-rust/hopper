#!/usr/bin/env python3
"""Real Brigadier method-reference and bounded local-expression callbacks.

Actual official JVM Brigadier registration/parser/action execution,
native emitted Rust consuming the recorded typed invocation, original
Hopper emitted Rust on supported valid cases, and both exact SDK checks.
"""
import argparse,hashlib,json,pathlib,tempfile
import command_typed_dispatch_proof as p
ROOT=pathlib.Path(__file__).resolve().parents[2]
TESTS=(ROOT/'blood/converter/command_rich_reference_tests.blood').read_text()
SOURCE=TESTS.split('priv fn crr_source(tree:str,methods:str="",prefix:str="")->str{\n    "')[1].split('"\n}')[0]
def raw(name):return TESTS.split(f'priv fn crr_{name}()->str{{\n    r#"')[1].split('"#\n}')[0]
def source(tree,methods='',prefix=''):
    return SOURCE.replace('$tree',tree).replace('$methods',methods).replace('$prefix',prefix)
REF=source(raw('reference_tree'),raw('reference_methods'))
RICH=source(raw('rich_tree'))
CALC=p.source('ClientCommands.literal("calc").then(ClientCommands.argument("n",IntegerArgumentType.integer()).executes(c->{int n=IntegerArgumentType.getInteger(c,"n");int doubled=n*2;if(n>0){c.getSource().sendFeedback(Component.literal("yes="+doubled));}else{c.getSource().sendFeedback(Component.literal("no="+doubled));}return 1;}))')
FINAL_TREE='ClientCommands.literal("get").then(ClientCommands.argument("n",IntegerArgumentType.integer()).executes(this::get))'
FINAL_BODY='int get(CommandContext<FabricClientCommandSource> ctx){int n=IntegerArgumentType.getInteger(ctx,"n");if(n>0){ctx.getSource().sendFeedback(Component.literal("yes"));}else{ctx.getSource().sendFeedback(Component.literal("no"));}return 1;}'
FINAL=source(FINAL_TREE,FINAL_BODY,'final')
CASES={
 'references':(REF,['act','act show','act -5','act 0','act 5','act -6','act 6','act +1','act show extra','act unknown','act  1','act ','act 2147483648']),
 'rich':(RICH,['report 2147483647 true "long name"','report 0 true ""','report 1 true "😀"','report 2 true "😀x"','report -1 true a','report -2147483648 false "x"','report 2147483647 false y','report 3 false "a b"','report 3 true "a \\"quote\\""','report 0 false "😀x"','report 3 yes a','report 2147483648 true a','report 2 true','report 2 true "unterminated','report +1 true a','report  2 true a']),
 'calc':(CALC,['calc -3','calc 0','calc 3','calc 1073741823','calc 1073741824','calc 2147483647','calc -2147483648','calc -2147483649','calc +1','calc']),
 'final_owner':(FINAL,['get -2147483648','get 0','get 1','get 2147483647','get -1','get +1','get x','get']),
}
# Original arithmetic uses its older i64/raw matcher, so compare only
# valid source inputs without Java i32 overflow on the original path.
p.ORIGINAL_VALID.update({'references':{'act','act show','act -5','act 0','act 5'},'calc':{'calc -3','calc 0','calc 3','calc 1073741823'},'final_owner':{'get -2147483648','get 0','get 1','get 2147483647','get -1'}})
GUARDS={
 'virtual_reference':source(FINAL_TREE,FINAL_BODY),
 'overloaded_reference':source(FINAL_TREE,FINAL_BODY+' int get(int value){return 1;}','final'),
 'raw_context':REF.replace('CommandContext<FabricClientCommandSource> ctx','CommandContext ctx'),
 'unknown_source':RICH.replace('source.sendFeedback(feedback);','unknown(ctx);source.sendFeedback(feedback);'),
 'unproved_divisor':RICH.replace('int half=n/2;','int half=n/n;'),
 'zero_divisor':RICH.replace('int half=n/2;','int half=n/0;'),
 'early_return':RICH.replace('if(name.length()>2)source.sendFeedback(Component.literal("long"));','if(name.length()>2)return 1;'),
 'branch_escape':RICH.replace('return 1;','source.sendFeedback(Component.literal(feedback));return 1;'),
 'mutation':RICH.replace('int sum=n+1;','int sum=n+1;sum++;'),
 'fake_context':REF.replace('com.mojang.brigadier.context.CommandContext','other.CommandContext'),
 'string_lookalike':RICH.replace('import net.minecraft.network.chat.Component;','import other.String; import net.minecraft.network.chat.Component;'),
 'overlapping_reference':source('ClientCommands.literal("x").then(ClientCommands.argument("name",StringArgumentType.word()).executes(this::name)).then(ClientCommands.argument("n",IntegerArgumentType.integer()).executes(c->{return 1;}))','private int name(CommandContext<FabricClientCommandSource> ctx){ctx.getSource().sendFeedback(Component.literal("name"));return 1;}'),
}
def main():
    pa=argparse.ArgumentParser(description=__doc__)
    for name in ('blood','prior','rust-hopper','rustc','java','brigadier','cargo','sdk-horizon','sdk-sunrise'):
        pa.add_argument('--'+name,required=True,type=pathlib.Path)
    a=pa.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-command-rich-reference-') as tmp:
        root=pathlib.Path(tmp);results={};actual={};modules=[];calls=[];orig=[];old_calls=[];old_count=0;java_count=0
        for tag,(src,inputs) in CASES.items():
            n=p.native(a.blood,src);prior=p.native(a.prior,src);old=p.original(a.rust_hopper,src,root/f'old-{tag}')
            assert n['converted']==n['statements']>0 and 'TODO' not in p.lines(n,'register_client_commands') and 'TODO' not in p.lines(n,'register_client_commands','sunrise'),(tag,n)
            assert prior['converted']==0,(tag,prior)
            rows=p.java_results(a.java,a.brigadier,root,src,inputs)
            modules.append(p.fixture_module(tag,n,rows));calls.append(f'{tag}::probe();');actual[tag]=n;java_count+=len(rows)
            om,count=p.old_module(tag,old,rows)
            if om:orig.append(om);old_calls.append(f'old_{tag}::probe();');old_count+=count
            results[tag]={'prior_converted':prior['converted'],'native_converted':n['converted'],'native_statements':n['statements'],'original_converted':old['converted'],'original_statements':old['statements'],'original_valid_runtime_checks':count,'java_queries':rows}
        # Real Java int overflow and Java UTF-16 length must be independently
        # observed, not inferred from the generated Rust itself.
        rich={r['input']:r for r in results['rich']['java_queries']}
        assert rich['report 2147483647 true "long name"']['messages']==['long name:-2147483648:4294967295','long']
        assert rich['report 1 true "😀"']['messages']==['😀:2:2147483649']
        assert rich['report 2 true "😀x"']['messages']==['😀x:3:2147483650','long']
        assert rich['report -2147483648 false "x"']['messages']==['half=-1073741824:1']
        calc={r['input']:r for r in results['calc']['java_queries']}
        assert calc['calc 2147483647']['messages']==['yes=-2'] and calc['calc -2147483648']['messages']==['no=0']
        guards={}
        for tag,src in GUARDS.items():
            n=p.native(a.blood,src);h=p.lines(n,'command')
            assert n['converted']==0 and not h,(tag,n)
            guards[tag]='whole affected registration inert'
        missing=source('ClientCommands.literal("act").then(ClientCommands.literal("missing").executes(this::unknown)).then(ClientCommands.literal("safe").executes(c->{return 1;}))')
        n=p.native(a.blood,missing)
        assert n['converted']==2 and '/act safe' in p.lines(n,'command') and '/act missing' not in p.lines(n,'command')
        guards['unknown_reference_disjoint_literal']='only disjoint safe literal emitted'
        rs=root/'native.rs';exe=root/'native'
        rs.write_text(p.MOCK+'\n'+'\n'.join(modules+orig)+'\nfn main(){'+''.join(calls+old_calls)+'}')
        p.run([a.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
        counts=[int(x) for x in p.run([exe]).splitlines()];assert counts==[len(x[1])+2 for x in CASES.values()],counts
        sdk={}
        for target in ('horizon','sunrise'):
            src=getattr(a,'sdk_'+target).resolve();crate=root/f'sdk-{target}';(crate/'src').mkdir(parents=True);pkg=src/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text(f'[package]\nname="hopper-command-rich-reference-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={{package="{target}-mod-api",path="{pkg}"}}\n')
            (crate/'src/lib.rs').write_text('#![allow(unused,dead_code)]\n'+'\n'.join(p.sdk_module(tag,n,target) for tag,n in actual.items()))
            p.run([a.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            sdk[target]={'actual_pinned_source_typecheck':'passed four fixtures'}
        print(json.dumps({'base':'26e4e0a','brigadier_sha256':hashlib.sha256(a.brigadier.read_bytes()).hexdigest(),'real_brigadier_queries':java_count,'matched_native_runtime_checks_per_target':sum(counts),'original_valid_runtime_checks':old_count,'fixtures':results,'guards':guards,'sdk':sdk,'scope':'Official Brigadier JVM parses and executes source; Fabric feedback/Text doubles only record. Native emitted Rust consumes recorded typed invocation with Java-width wrapping and UTF-16 length, and matches feedback. Both exact SDK source typechecks, not game dispatcher or package admission. Original executed only on source-supported valid non-overflow inputs.'},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
