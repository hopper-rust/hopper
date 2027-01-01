#!/usr/bin/env python3
"""Exact SDK case restrictions and target-specific whole-root omission.

The actual Brigadier JAR supplies case-sensitive Java behavior. Horizon's
emitted Rust receives the recorded typed invocation (or existing legacy
raw line), while Sunrise retains only completely eligible roots. Actual
pinned SDK source typechecks and parser source predicates are recorded.
"""
import argparse,hashlib,json,pathlib,tempfile
import command_typed_dispatch_proof as p
TYPED=p.SOURCE.replace('$body','''d.register(ClientCommands.literal("Wide").then(ClientCommands.argument("value",LongArgumentType.longArg()).executes(c->{c.getSource().sendFeedback(Component.literal("wide="+LongArgumentType.getLong(c,"value")));return 1;})));
d.register(ClientCommands.literal("root").then(ClientCommands.literal("List").executes(c->{c.getSource().sendFeedback(Component.literal("literal"));return 1;})).then(ClientCommands.argument("msg",StringArgumentType.string()).executes(c->{c.getSource().sendFeedback(Component.literal("fallback="+StringArgumentType.getString(c,"msg")));return 1;})));
d.register(ClientCommands.literal("safe").then(ClientCommands.argument("Wide",LongArgumentType.longArg()).executes(c->{c.getSource().sendFeedback(Component.literal("safe="+LongArgumentType.getLong(c,"Wide")));return 1;})));''')
LEGACY=p.SOURCE.replace('$body','''d.register(ClientCommands.literal("Legacy").then(ClientCommands.literal("lower").executes(c->{c.getSource().sendFeedback(Component.literal("legacy"));return 1;})));
d.register(ClientCommands.literal("local").then(ClientCommands.literal("UP").executes(c->{c.getSource().sendFeedback(Component.literal("up"));return 1;})).then(ClientCommands.literal("down").executes(c->{c.getSource().sendFeedback(Component.literal("down"));return 1;})));
d.register(ClientCommands.literal("plain").executes(c->{c.getSource().sendFeedback(Component.literal("plain"));return 1;}));''')
CASES={
 'typed':(TYPED,['Wide 2147483648','wide 2147483648','Wide -9223372036854775808','root List','root list','root List extra','root "List"','root "with spaces"','root','safe 9223372036854775807','safe -1'],'safe'),
 'legacy':(LEGACY,['Legacy lower','legacy lower','local UP','local up','local down','local','local UP extra','plain','Plain'],'plain'),
}
def fixture(tag,n,rows,safe):
    # The generated usage normalizes an argument's *name*, not its value or
    # the case-sensitive literal path. Simulate SDK's descriptor name using
    # the actual same Java typed value from Brigadier.
    cases=[]
    for original in rows:
        r=dict(original,args=[[name.lower(),kind,v] for name,kind,v in original['args']])
        want_sun=r['ok'] and r['literals'][0]==safe
        cases.append(f'({p.rs_string(r["input"])},{p.rs_invocation(r)},{str(r["ok"]).lower()},{str(want_sun).lower()},{p.rs_vec(r["messages"])})')
    reg=p.lines(n,'register_client_commands');sun=p.lines(n,'register_client_commands','sunrise');hook=p.lines(n,'command')
    return f'''mod {tag}{{use super::*;
fn register(event:&mut Registration){{{reg}}}
fn sunrise(event:&mut Registration){{{sun}}}
fn horizon(host:&mut Host,event:&mut Event)->Flow{{{hook}
Flow::Continue}}
pub fn probe(){{
let mut hr=Registration{{commands:vec![]}};register(&mut hr);
let mut sr=Registration{{commands:vec![]}};sunrise(&mut sr);
assert_eq!(hr.commands.len(),4);assert_eq!(sr.commands.len(),1);
assert_eq!(sr.commands[0].usage.split_whitespace().next(),Some("{safe}"));
for (line,input,ok,sun_ok,messages) in [{','.join(cases)}]{{
let mut host=Host{{input:input.clone(),messages:vec![],parses:std::cell::Cell::new(0)}};
let result=horizon(&mut host,&mut Event{{command:line}});
assert_eq!(result==Flow::Cancel,ok,"Horizon {{line}}");assert_eq!(host.messages,messages,"Horizon {{line}}");
host.messages.clear();let mut count=0;
if let Some(inv)=input.as_ref(){{for cmd in &sr.commands{{if cmd.usage.split_whitespace().next()==inv.literals.first().map(String::as_str)&& (cmd.exec.as_ref().unwrap())(&mut host,inv)==Some(1){{count+=1}}}}}}
assert_eq!(count,usize::from(sun_ok),"Sunrise {{line}}");
assert_eq!(host.messages,if sun_ok{{messages}}else{{vec![]}},"Sunrise {{line}}");
}}
println!("{{}}",{len(cases)});
}}
}}'''
def main():
    pa=argparse.ArgumentParser(description=__doc__)
    for name in ('blood','prior','rustc','java','brigadier','cargo','sdk-horizon','sdk-sunrise'):
        pa.add_argument('--'+name,required=True,type=pathlib.Path)
    a=pa.parse_args()
    with tempfile.TemporaryDirectory(prefix='hopper-command-sunrise-case-') as tmp:
        root=pathlib.Path(tmp);results={};actual={};modules=[];calls=[]
        for tag,(src,inputs,safe) in CASES.items():
            before=p.native(a.prior,src);n=p.native(a.blood,src)
            assert p.lines(before,'register_client_commands')==p.lines(n,'register_client_commands')
            assert p.lines(before,'command')==p.lines(n,'command')
            sun=p.lines(n,'register_client_commands','sunrise')
            roots=('Wide','root') if tag=='typed' else ('Legacy','local')
            for name in roots:
                assert f'TODO: port /{name}' in sun and f'Command::new("{name}' not in sun
            active=[line for line in sun.splitlines() if line.startswith('event.commands.push(')]
            assert len(active)==1 and active[0].startswith(f'event.commands.push(Command::new("{safe}')
            if tag=='typed':assert '<wide:long>' in active[0]
            rows=p.java_results(a.java,a.brigadier,root,src,inputs)
            modules.append(fixture(tag,n,rows,safe));calls.append(f'{tag}::probe();');actual[tag]=n
            results[tag]={'horizon_output_unchanged':True,'sunrise_active_usage':active[0],'sunrise_omitted_roots':roots,'queries':rows}
        rs=root/'run.rs';exe=root/'run';rs.write_text(p.MOCK+'\n'+'\n'.join(modules)+'\nfn main(){'+''.join(calls)+'}')
        p.run([a.rustc,'--edition=2024','-C','overflow-checks=yes',rs,'-o',exe])
        counts=[int(x) for x in p.run([exe]).splitlines()];assert counts==[len(x[1]) for x in CASES.values()]
        sdk={}
        for target in ('horizon','sunrise'):
            src=getattr(a,'sdk_'+target).resolve()
            mapping=src/('crates/horizon-client/src/game/modding/native_server/argument_kinds.rs' if target=='horizon' else 'crates/sunrise-gameplay-common/src/game/modding/native_server/argument_kinds.rs')
            predicate=mapping.read_text().split('fn command_word(',1)[1].split('///',1)[0]
            assert ('c.is_ascii_alphanumeric()' if target=='horizon' else 'c.is_ascii_lowercase()') in predicate
            crate=root/f'sdk-{target}';(crate/'src').mkdir(parents=True);pkg=src/'crates'/f'{target}-mod-api'
            (crate/'Cargo.toml').write_text(f'[package]\nname="hopper-command-sunrise-case-check"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\nmod_api={{package="{target}-mod-api",path="{pkg}"}}\n')
            (crate/'src/lib.rs').write_text('#![allow(unused,dead_code)]\n'+'\n'.join(p.sdk_module(tag,n,target) for tag,n in actual.items()))
            p.run([a.cargo,'check','--offline','--manifest-path',crate/'Cargo.toml'],cwd=crate,timeout=450)
            sdk[target]={'actual_source_typecheck':'passed both fixtures','actual_command_word_predicate':predicate.strip(),'mapping_sha256':hashlib.sha256(mapping.read_bytes()).hexdigest()}
        print(json.dumps({'fixtures':results,'actual_brigadier_queries':sum(counts),'native_runtime_checks_per_target':sum(counts),'sdk':sdk,'scope':'Actual official JVM Brigadier and native emitted Rust with recorded typed invocations; Sunrise whole-root refusal and independent lowercase registration. Actual official SDK source typechecks and exact registration grammar inspected; not game dispatcher runtime.'},indent=2))
if __name__=='__main__':main()
