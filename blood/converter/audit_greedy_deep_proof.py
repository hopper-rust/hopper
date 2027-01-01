#!/usr/bin/env python3
"""Regression proof for the formerly inert greedy versus deeper literal tree.

Run exact static-import fixture through the native converter and equivalent
actual Brigadier calls on the JVM. The observable twin distinguishes the
selected literal/greedy handler. Both real SDK API source crates typecheck
the actual emitted code; their exact parser source's literal-priority
selection and greedy registration mapping are recorded separately.
"""
import argparse,hashlib,json,pathlib,re,tempfile
import command_typed_dispatch_proof as p

PREFIX='''import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback; import static net.fabricmc.fabric.api.client.command.v2.ClientCommands.literal; import static net.fabricmc.fabric.api.client.command.v2.ClientCommands.argument; import com.mojang.brigadier.arguments.StringArgumentType; import com.mojang.brigadier.arguments.IntegerArgumentType; import net.minecraft.network.chat.Component; class A { void init(){ClientCommandRegistrationCallback.EVENT.register((d,a)->{d.register('''
SUFFIX=');});}}'
RAW='literal("a").then(argument("rest", StringArgumentType.greedyString()).executes(c->{return 1;})).then(literal("b").then(literal("c").executes(c->{return 1;})))'
OBSERVABLE='literal("a").then(argument("rest", StringArgumentType.greedyString()).executes(c->{c.getSource().sendFeedback(Component.literal("greedy:"+StringArgumentType.getString(c,"rest")));return 1;})).then(literal("b").then(literal("c").executes(c->{c.getSource().sendFeedback(Component.literal("literal"));return 1;})))'
INPUTS=['a','a ','a b','a b c','a b c extra','a b x','a b  c','a b c ','a  b c','a b\tc','a\tb c','a x','a c b','a "b c"','a bx c','a b\t','a  b','a b  ','a  ','a \t']

def java_source(s):
    # The official Fabric convenience methods are represented by the same
    # generic static helpers as the other proof. Java source-launcher can't
    # import a default-package static method, so qualify only these exact
    # imported calls; command tree and real Brigadier builders are unchanged.
    return re.sub(r'(?<![\w.])(literal|argument)\(',r'ClientCommands.\1(',re.sub(r'\bimport static [\w.]+;','',s).replace('class A {','class Demo {'))

def main():
    pa=argparse.ArgumentParser(description=__doc__)
    for name in ('blood','prior','rustc','java','brigadier','cargo','sdk-horizon','sdk-sunrise'):
        pa.add_argument('--'+name,required=True,type=pathlib.Path)
    a=pa.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-greedy-deep-') as tmp:
        root=pathlib.Path(tmp);cases={};mods=[];calls=[];actual={}
        for tag,tree in [('exact',RAW),('observable',OBSERVABLE)]:
            src=PREFIX+tree+SUFFIX
            old=p.native(a.prior,src);n=p.native(a.blood,src)
            assert old['converted']==0 and n['converted']==n['statements']>0
            assert p.lines(n,'register_client_commands')=='event.commands.push(Command::new("a <rest:text>"));\nevent.commands.push(Command::new("a b c"));'
            rows=p.java_results(a.java,a.brigadier,root,java_source(src),INPUTS)
            by={r['input']:r for r in rows}
            assert by['a b c']['ok'] and by['a b c']['literals']==['a','b','c'] and by['a b c']['args']==[]
            for text in ['a b','a b x','a b c extra','a b  c','a b  ']:
                assert not by[text]['ok'],(tag,text,by[text])
            assert by['a  b c']['args']==[['rest','str',' b c']] and by['a x']['args']==[['rest','str','x']]
            if tag=='observable':
                assert by['a b c']['messages']==['literal'] and by['a  b c']['messages']==['greedy: b c']
            mods.append(p.fixture_module(tag,n,rows));calls.append(f'{tag}::probe();');actual[tag]=n
            cases[tag]={'prior_converted':old['converted'],'native_converted':n['converted'],'native_statements':n['statements'],'queries':rows}
        rs=root/'run.rs';exe=root/'run'
        rs.write_text(p.MOCK+'\n'+'\n'.join(mods)+'\nfn main(){'+''.join(calls)+'}')
        p.run([a.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
        sizes=[int(x) for x in p.run([exe]).splitlines()];assert sizes==[len(INPUTS)+2]*2
        sdk={}
        for target in ('horizon','sunrise'):
            src=getattr(a,'sdk_'+target).resolve()
            parser=src/'crates'/f'{target}-command'/'src/lib.rs'
            relevant=parser.read_text().split('    fn relevant(',1)[1].split('    fn parse_node(',1)[0]
            assert "rest.split(' ')" in relevant and 'Some(&l) => vec![l]' in relevant and 'None => arguments' in relevant
            reg=src/('crates/horizon-client/src/game/modding/native_server/argument_kinds.rs' if target=='horizon' else 'crates/sunrise-gameplay-common/src/game/modding/native_server/argument_kinds.rs')
            assert '"text" => (' in reg.read_text() and 'ArgType::Greedy' in reg.read_text()
            crate=root/f'sdk-{target}';(crate/'src').mkdir(parents=True)
            pkg=src/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text(f'[package]\nname="hopper-greedy-deep-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={{package="{target}-mod-api",path="{pkg}"}}\n')
            (crate/'src/lib.rs').write_text('#![allow(unused,dead_code)]\n'+'\n'.join(p.sdk_module(tag,n,target) for tag,n in actual.items()))
            p.run([a.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            sdk[target]={'actual_sdk_source_typecheck':'passed exact and observable','actual_parser_source_literal_priority':True,'actual_registration_greedy_mapping':True,'parser_source_sha256':hashlib.sha256(parser.read_bytes()).hexdigest(),'argument_mapping_sha256':hashlib.sha256(reg.read_bytes()).hexdigest()}
        print(json.dumps({'fixtures':cases,'real_brigadier_queries':len(INPUTS)*2,'matched_rust_runtime_cases_per_target':sum(sizes),'sdk':sdk,'scope':'Real JVM Brigadier registration/parser and actions, exact native generated Rust consuming its recorded typed invocation, both actual SDK source typechecks and parser/mapping source inspection. No game dispatcher execution or gameplay claim.'},indent=2))
if __name__=='__main__':main()
