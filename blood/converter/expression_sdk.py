#!/usr/bin/env python3
"""Typecheck native converter output against the real pinned Horizon API and execute
pure generated arithmetic/boolean/string fragments inside the API-linked Rust test crate.
No game/runtime host claimed. A local SDK checkout and offline Cargo cache are required.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--sdk',required=True,type=pathlib.Path);p.add_argument('--cargo',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('expression-differential-results.json'));a=p.parse_args()
sdk=a.sdk.resolve();cases=json.loads(a.report.read_text())['cases']
functions=[];compiled=[];runtime=[]
pure={'integer_arithmetic','long_literal','double_arithmetic','double_cast_int_local','decimal_shapes','math_int','math_double','long_promotion','string_conditions','objects_equals','explicit_cast','overflow_int','overflow_long','float_width','float_arithmetic','float_to_double','math_nan','math_signed_zero','math_nonshadowing','string_owned_alias','hex_signed','hex_long_signed','decimal_underscores','mutable_long','mutable_long_wrap'}
for name,case in cases.items():
    b=case['blood'];hk=b['hooks']
    if b['converted']==0 or len(hk)!=1:continue
    hook,blocks=next(iter(hk.items()))
    if len(blocks)!=1:continue
    lines=blocks[0]['lines']
    if any(l.strip().startswith('// TODO') for l in lines):continue
    if hook=='client_tick_post':signature='host: &mut dyn ClientHost, event: &mut ClientTickPostEvent';ret='';tail=''
    elif hook=='render_gui_post':signature="host: &dyn ClientHost, event: &mut RenderGuiPostEvent<'_>";ret='';tail=''
    elif hook=='client_chat_received':signature="host: &mut dyn ClientHost, event: &mut ClientChatReceivedEvent<'_>";ret=' -> Flow';tail='\nFlow::Continue'
    else:continue
    code='\n'.join(lines)
    functions.append(f'pub fn hook_{name}({signature}){ret}{{\n{code}{tail}\n}}');compiled.append(name)
    if name in pure:
        observable=code.replace('let _ = host.chat_line(Text::literal("yes"));','hit = true;')
        if 'host.' in observable or 'event.' in observable:raise RuntimeError(name+' not pure after replacing output marker')
        # The two mutable-long examples intentionally test different comparisons: the
        # wrapping counter crosses to negative, and the ordinary counter remains positive.
        functions.append(f'#[test]\nfn run_{name}(){{let mut hit=false;\n{observable}\nassert!(hit,"{name}");\n}}');runtime.append(name)
    elif name=='string_literal_concat':
        observable=code.replace('let _ = host.chat_line(Text::literal(label));','assert_eq!(label,"count: 5");')
        if 'host.' in observable:raise RuntimeError('unexpected string fixture output')
        functions.append(f'#[test]\nfn run_{name}(){{\n{observable}\n}}');runtime.append(name)
body='#![allow(unused_variables,unused_imports,unused_mut,dead_code,unused_parens,unused_assignments)]\nuse mod_api::*;\n'+'\n\n'.join(functions)+'\n'
with tempfile.TemporaryDirectory(prefix='hopper-expression-sdk-') as tmp:
    tmp=pathlib.Path(tmp);(tmp/'src').mkdir();(tmp/'src/lib.rs').write_text(body)
    (tmp/'Cargo.toml').write_text('[package]\nname="hopper-expression-sdk-proof"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path='+json.dumps(str(sdk))+'}\n[workspace]\n')
    result={}
    for mode,cmd in [('check',['check','--offline','--tests']),('test',['test','--offline','--lib'])]:
        proc=subprocess.run([str(a.cargo.resolve()),*cmd],cwd=tmp,text=True,capture_output=True,timeout=240)
        result[mode]={'exit':proc.returncode,'stdout_tail':proc.stdout[-10000:],'stderr_tail':proc.stderr[-12000:]}
        if proc.returncode:
            result['generated_source']=body;break
    result.update({'sdk_crate':'horizon-mod-api','sdk_manifest_sha256':hashlib.sha256((sdk/'Cargo.toml').read_bytes()).hexdigest(),'generated_source_sha256':hashlib.sha256(body.encode()).hexdigest(),'compiled_hooks':compiled,'runtime_tests':runtime,'sdk_actual':True,'in_game_tested':False})
    print(json.dumps(result,indent=2))
    if any(v.get('exit')!=0 for k,v in result.items() if k in ('check','test')):raise SystemExit(1)
