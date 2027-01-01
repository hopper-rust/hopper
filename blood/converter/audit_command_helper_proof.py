#!/usr/bin/env python3
"""Actual captured command helper and omitted-sibling source inputs.
Build the Blood converter separately; execute its real emitted Rust with a
recording host double. No Minecraft, no Java-runtime or broad parity claim.
"""
import argparse,json,pathlib,subprocess,tempfile,hashlib
p=argparse.ArgumentParser();p.add_argument('--converter',type=pathlib.Path,required=True);p.add_argument('--rust-cli',type=pathlib.Path,required=True);p.add_argument('--rustc',type=pathlib.Path,required=True);p.add_argument('--captures',type=pathlib.Path,required=True);p.add_argument('--library',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
def source(name):
 return json.loads((a.captures/name/'capture.json').read_text())['files'][0]['text']
def valid_helper(raw):
 imports='''import net.fabricmc.fabric.api.client.command.v2.ClientCommands;
import net.fabricmc.fabric.api.client.command.v2.FabricClientCommandSource;
import com.mojang.brigadier.context.CommandContext;
import net.minecraft.network.chat.Component;
'''
 return imports+raw.replace('int hello(CommandContext context)', 'private int hello(CommandContext<FabricClientCommandSource> context)').replace('Text.literal','Component.literal')
def native(src):
 r=subprocess.run([str(a.converter.resolve())],input=json.dumps([{'path':'Test.java','text':src}]),text=True,capture_output=True,check=True,timeout=60)
 return json.loads(r.stdout)
def original(src,w):
 d=w/'original-java';d.mkdir(exist_ok=True);(d/'Test.java').write_text(src)
 r=subprocess.run([str(a.rust_cli.resolve()),'convert',str(d),'--library',str(a.library.resolve()),'--json'],text=True,capture_output=True,check=True,timeout=60)
 return json.loads(r.stdout)
def projection(c):return dict(classes=c['classes']['files'],converted=c['converted'],hooks=c['hooks'],kept=c['kept'],key_defaults=c['key_defaults'],statements=c['statements'])
def run_rust(w,name,body,cases,sunrise=None):
 harness='''enum Flow {Continue,Cancel}
struct Event<'a>{command:&'a str}
struct Text(String);
impl Text { fn literal(s:impl Into<String>)->Self{Self(s.into())}}
struct Host{seen:Vec<String>}
impl Host{fn chat_line(&mut self,t:Text){self.seen.push(t.0);}}
fn run(event:Event,host:&mut Host)->Flow{
'''+body+'''
Flow::Continue
}
'''+('fn sunrise(host:&mut Host)->Option<i32>{\n'+sunrise+'\n}\n' if sunrise else '')+'''
fn main(){for command in std::env::args().skip(1){let mut host=Host{seen:vec![]};
 let _=run(Event{command:&command},&mut host);
 println!("{}",host.seen.first().map(String::as_str).unwrap_or("none"));
}}
'''
 if sunrise:
  harness=harness.replace('fn main(){','fn main(){let mut h=Host{seen:vec![]};assert_eq!(sunrise(&mut h),Some(1));assert_eq!(h.seen,vec!["Hi".to_string()]);')
 rs=w/(name+'.rs');rs.write_text(harness);exe=w/name
 r=subprocess.run([str(a.rustc.resolve()),'--edition=2024',str(rs),'-o',str(exe)],text=True,capture_output=True,timeout=60)
 assert r.returncode==0,r.stderr
 ran=subprocess.run([str(exe),*[q for q,_ in cases]],text=True,capture_output=True,check=True,timeout=60)
 seen=ran.stdout.strip().splitlines()
 checks=[dict(command=q,expected=expected,actual=result,pass_=result==expected) for (q,expected),result in zip(cases,seen)]
 assert len(checks)==len(cases) and all(c['pass_'] for c in checks)
 return dict(actual_emitted_rust_compiled=True,sunrise_closure_compiled_and_executed=bool(sunrise),checks=checks)
rows=[]
with tempfile.TemporaryDirectory(prefix='hopper-helper-proof-') as td:
 w=pathlib.Path(td)
 for case in ['c004','c005']:
  raw=source(case);valid=valid_helper(raw);r=original(valid,w);n=native(valid);raw_n=native(raw)
  proj=projection(n)
  assert n['converted']==n['statements']==4 and proj==r,(r,proj)
  assert raw_n['converted']==0 and 'command' not in raw_n['hooks']
  lines=n['hooks']['command'][0]['lines'];sun=n['sunrise']['register_client_commands'][0]['lines']
  assert sun[0].endswith(' {') and sun[-1]=='}));'
  runtime=run_rust(w,case,'\n'.join(lines),[('a','Hi'),('a extra','none'),('not-a','none')],'\n'.join(sun[1:-1]))
  rows.append(dict(case=case,raw_unresolved_refused=True,valid_complete_imports_and_private_helper=True,original_exact_projection=True,converted=n['converted'],statements=n['statements'],generated_horizon_lines=lines,generated_sunrise_lines=sun,runtime=runtime))
 for case in ['c006']:
  r=native(valid_helper(source(case)))
  assert r['converted']==0 and 'command' not in r['hooks']
  rows.append(dict(case=case,unknown_helper_refused=True))
 raw=source('c160');valid='import net.minecraft.network.chat.Component;\n'+raw
 r=original(valid,w);n=native(valid);raw_n=native(raw)
 assert n['converted']==r['converted']==raw_n['converted']==9 and n['statements']==r['statements']==17
 lines=n['hooks']['command'][0]['lines']
 order=[l for l in lines if l.startswith('// /')]
 assert order==['// /pick help','// /group right <message:word>','// /word <message:word>']
 cases=[('pick help','help'),('pick word','none'),('group right text','right'),('group left text','none'),('group fallback','none'),('word hello','word'),('group right bad!','none'),('tree first label value','none')]
 runtime=run_rust(w,'c160','\n'.join(lines),cases)
 rows.append(dict(case='c160',original_converted=r['converted'],native_converted=n['converted'],native_raw_converted=raw_n['converted'],statements=n['statements'],native_order=order,generated_horizon_lines=lines,runtime=runtime))
ret={'pass':True,'converter_sha256':hashlib.sha256(a.converter.read_bytes()).hexdigest(),'rows':rows,'actual_rust_runtime_cases':sum(len(r.get('runtime',{}).get('checks',[])) for r in rows),'boundary':'Actual Blood converter and emitted Rust recording host. Valid source counterpart explicitly imports types and uses nonvirtual closed helper. Raw unresolved helper and unknown call remain TODO. No real Brigadier runtime or game.'
}
a.out.write_text(json.dumps(ret,indent=2)+'\n');print('exact valid helper projections 2/2; c160 9/17; emitted Rust runtime',ret['actual_rust_runtime_cases'],'PASS')
