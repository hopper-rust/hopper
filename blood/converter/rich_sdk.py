#!/usr/bin/env python3
"""Compile actual emitted hooks against the staged official Horizon Rust API.
Execute actual generated fresh Text, logger and SDK DrawContext mock-observable code.
No in-game runtime, real network effect, or Sunrise SDK load is performed.
"""
import argparse,hashlib,json,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--sdk',required=True,type=pathlib.Path);p.add_argument('--cargo',required=True,type=pathlib.Path);p.add_argument('--report',type=pathlib.Path,default=pathlib.Path('rich-differential-results.json'));a=p.parse_args()
sdk=a.sdk.resolve();cases=json.loads(a.report.read_text())['cases'];functions=[];compiled=[];executed=[]
text_expect={
    'plain_factory':['alpha'],'fresh_append_string':['ab'],'fresh_append_component':['ab'],'empty_and_append':['ab'],
    'single_style':['a'],'style_chain':['a'],'style_varargs':['a'],'style_yarn':['a'],'translated_plain':['demo.title'],
    'fresh_copy_append':['ab'],'typed_text_local':['a'],'text_local_reuse':['a','a'],'text_local_copy_mutation':['ab','a'],
}
style_expect={
    'single_style':'assert_eq!(sent[0].style.color.as_deref(),Some("red"));',
    'style_chain':'assert_eq!(sent[0].style.color.as_deref(),Some("green")); assert_eq!(sent[0].style.bold,Some(true)); assert_eq!(sent[0].style.italic,Some(true));',
    'style_varargs':'assert_eq!(sent[0].style.underlined,Some(true)); assert_eq!(sent[0].style.bold,Some(true));',
    'style_yarn':'assert_eq!(sent[0].style.color.as_deref(),Some("gold")); assert_eq!(sent[0].style.strikethrough,Some(true));',
}
for name,case in cases.items():
    b=case['blood'];hk=b['hooks']
    if not b['converted'] or len(hk)!=1:continue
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
    if name in text_expect or name=='translated_args':
        observable=code.replace('let _ = host.chat_line(', 'sent.push(')
        assert 'host.' not in observable
        if name=='translated_args':
            check='match &sent[0].content { mod_api::text::TextContent::Translatable{key,arguments,..}=>{assert_eq!(key,"demo.title");assert_eq!(arguments.iter().map(Text::plain).collect::<Vec<_>>(),["alpha","beta","3","true"]);},other=>panic!("wrong content: {other:?}") }'
        else:
            expected='['+','.join(json.dumps(v) for v in text_expect[name])+']'
            check=f'assert_eq!(sent.iter().map(Text::plain).collect::<Vec<_>>(),{expected});'+style_expect.get(name,'')
        functions.append(f'#[test]\nfn run_{name}(){{let mut sent:Vec<Text>=Vec::new();\n{observable}\n{check}\n}}');executed.append(name)
    if name in ('rich_draw_text','plain_draw_dynamic','gradient','font_width_plain'):
        assert 'host.' not in code
        check={
            'rich_draw_text':'assert_eq!(draw.traces,vec!["rich:hi:Some(\\\"red\\\"):4:8:ffffffff:true"]);',
            'plain_draw_dynamic':'assert_eq!(draw.traces,vec!["text:count=3:4:8:ffffffff:true"]);',
            'gradient':'assert_eq!(draw.traces,vec!["gradient:[0.0, 1.0, 100.0, 11.0]:ff000000:ffffffff"]);',
            'font_width_plain':'assert_eq!(draw.traces,vec!["fill:[0.0, 0.0, 18.0, 9.0]:ff000000"]);',
        }[name]
        functions.append(f'#[test]\nfn run_{name}(){{let mut draw=ProbeDraw::default();\n{{let mut event=ProbeEvent{{draw:&mut draw}};\n{code}\n}}\n{check}\n}}');executed.append(name)
logger_lines=[]
for name in ('logger_literal','logger_format','logger_dynamic'):
    if name in compiled:
        logger_lines.extend(cases[name]['blood']['hooks']['client_tick_post'][0]['lines'])
if len(logger_lines)>0:
    functions.append('#[test]\nfn run_logger_trace(){log::set_logger(&LOG_CAPTURE).unwrap(); log::set_max_level(log::LevelFilter::Trace);\n'+ '\n'.join(logger_lines)+'\nassert_eq!(*LOG_CAPTURE.0.lock().unwrap(),vec!["INFO:hello","WARN:n=3 enabled=true","DEBUG:n=3"]);\n}')
    executed.append('logger_trace')
prefix=r'''
#![allow(unused_variables,unused_imports,unused_mut,dead_code,unused_parens,unused_assignments)]
use mod_api::*;
#[derive(Default)] struct ProbeDraw {traces:Vec<String>}
impl DrawContext for ProbeDraw {
    fn gui_paint(&mut self,draws:&[GuiDraw])->Result<(),TextFormError>{
        for op in draws { if let GuiDraw::Text{text,x,y,color,shadow}=op {
            self.traces.push(format!("rich:{}:{:?}:{}:{}:{:08x}:{}",text.plain(),text.style.color,x,y,color,shadow));
        }} Ok(())
    }
    fn text(&mut self,text:&str,at:[f32;2],argb:u32,shadow:bool){self.traces.push(format!("text:{}:{}:{}:{:08x}:{}",text,at[0],at[1],argb,shadow));}
    fn fill_gradient(&mut self,rect:[f32;4],top:u32,bottom:u32){self.traces.push(format!("gradient:{rect:?}:{top:08x}:{bottom:08x}"));}
    fn fill(&mut self,rect:[f32;4],argb:u32){self.traces.push(format!("fill:{rect:?}:{argb:08x}"));}
    fn text_width(&self,text:&str)->f32{6.0*text.len() as f32}
}
struct ProbeEvent<'a>{draw:&'a mut dyn DrawContext}
struct LogCapture(std::sync::Mutex<Vec<String>>);
impl log::Log for LogCapture {
 fn enabled(&self,_:&log::Metadata)->bool{true}
 fn log(&self,r:&log::Record){self.0.lock().unwrap().push(format!("{}:{}",r.level(),r.args()));}
 fn flush(&self){}
}
static LOG_CAPTURE:LogCapture=LogCapture(std::sync::Mutex::new(Vec::new()));
'''
body=prefix+'\n\n'.join(functions)+'\n'
with tempfile.TemporaryDirectory(prefix='hopper-rich-sdk-') as tmp:
    tmp=pathlib.Path(tmp);(tmp/'src').mkdir();(tmp/'src/lib.rs').write_text(body)
    (tmp/'Cargo.toml').write_text('[package]\nname="hopper-rich-sdk-proof"\nversion="0.0.0"\nedition="2024"\n[dependencies]\nhorizon-mod-api={path='+json.dumps(str(sdk))+'}\nlog="0.4"\n[workspace]\n')
    result={}
    for mode,cmd in [('check',['check','--offline','--tests']),('test',['test','--offline','--lib'])]:
        proc=subprocess.run([str(a.cargo.resolve()),*cmd],cwd=tmp,text=True,capture_output=True,timeout=180)
        result[mode]={'exit':proc.returncode,'stdout_tail':proc.stdout[-10000:],'stderr_tail':proc.stderr[-12000:]}
        if proc.returncode:result['generated_source']=body;break
    result.update({'sdk_crate':'horizon-mod-api','sdk_manifest_sha256':hashlib.sha256((sdk/'Cargo.toml').read_bytes()).hexdigest(),'generated_source_sha256':hashlib.sha256(body.encode()).hexdigest(),'compiled_hooks':compiled,'runtime_tests':executed,'sdk_actual':True,'in_game_tested':False})
    print(json.dumps(result,indent=2))
    if any(v.get('exit')!=0 for k,v in result.items() if k in ('check','test')):raise SystemExit(1)
