#!/usr/bin/env python3
"""Actual assistant negative/ref-diff regression; private test checkout only."""
import argparse,json,pathlib,subprocess,sys,os
p=argparse.ArgumentParser();p.add_argument('--assistant',type=pathlib.Path,required=True);p.add_argument('--upstream',type=pathlib.Path,required=True);p.add_argument('--blood',type=pathlib.Path,required=True);p.add_argument('--proof',type=pathlib.Path,required=True);p.add_argument('--rust-oracle',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False);rows=[]
def run(*args):return subprocess.run([str(a.assistant),*map(str,args)],capture_output=True,text=True,timeout=240)
actual=[('core/src/modrinth.rs','get'),('core/src/modrinth.rs','project_of'),('core/src/modrinth.rs','github_repo'),('core/src/jars.rs','write_whole'),('core/src/convert/classes/writer.rs','root'),('core/src/builds.rs','Target::hooks'),('core/src/original.rs','can_name'),('core/src/limits.rs','entry_name'),('core/src/convert/config.rs','number'),('core/src/mod_page.rs','license_file')]
for path,symbol in actual:
 q=run('draft',a.upstream,path,symbol,'proof.refusal');assert q.returncode==0,q.stderr;x=json.loads(q.stdout);d=x['draft'];assert d['status']=='refused' and d['blood'] is None and d['issues'];rows.append({'kind':'real_rust_refusal','ledger_id':x['ledger_id'],'status':d['status'],'issues':d['issues']})
repo=a.out/'private-git';(repo/'core/src').mkdir(parents=True)
file=repo/'core/src/demo.rs'
base=r'''pub fn unchanged(s: &str) -> bool { s.starts_with("λ") }
fn changed(s: &str) -> String { format!("é{s}") }
fn removed() -> bool { true }
struct X;
impl X { fn same() -> bool { true } }
trait Other { fn same() -> bool; }
impl Other for X { fn same() -> bool { false } }
unsafe fn unsafe_code(p: *const u8)->u8 { *p }
async fn async_code()->bool { true }
fn narrow(n:u64)->u8 { n as u8 }
fn unresolved(s:&str)->String { external::call(s) }
fn generic<T>(x:T)->T { x }
fn macro_unknown(x:u32)->u32 { strange!(x) }
fn fold_checked(jar:&[u8])->[u8;8] {jar.iter().fold(0u64,|s,b|(s ^ u64::from(*b))*2).to_le_bytes()}
fn fold_wrong_endian(jar:&[u8])->[u8;8] {jar.iter().fold(0u64,|s,b|(s ^ u64::from(*b)).wrapping_mul(2)).to_be_bytes()}
fn fold_u16(jar:&[u16])->[u8;8] {jar.iter().fold(0u64,|s,b|(s ^ u64::from(*b)).wrapping_mul(2)).to_le_bytes()}
fn map_effect(s:&str)->String {s.split('漢').map(|c| {println!("{c}");c}).collect::<Vec<_>>().join(",")}
fn map_capture(s:&str,t:&str)->String {s.split('漢').map(|c|format!("{c}:{t}")).collect::<Vec<_>>().join(",")}
fn map_vec(s:&str)->Vec<char> {let x:Vec<char>=s.chars().map(|c|c).take(5).collect();x}
fn map_side_effect(s:&str)->String {let x:String=s.chars().map(|c|{println!("{c}");c}).take(5).collect();x}
fn debug_unknown(s:&str)->String {format!("{:?}", s)}
fn debug_non_ascii(s:&str)->String {match s {"É" => format!("{:?}",s),_=>"".to_string()}}
fn debug_escape(s:&str)->String {match s {"a\\b" => format!("{:?}",s),_=>"".to_string()}}
fn debug_multi_arg(s:&str)->String {match s {"A" => format!("{:?} {}",s,"second"),_=>"".to_string()}}
fn debug_not_tail(s:&str)->String {match s {"A"=>{let s="é";format!("{:?}",s)},_=>"".to_string()}}
fn parse_wrong_width(a:&str,b:&str)->bool {let (Ok(a),Ok(b))=(a.parse::<i64>(),b.parse::<i64>()) else{return false};a.checked_add(b).is_none()}
fn parse_else_true(a:&str,b:&str)->bool {let (Ok(a),Ok(b))=(a.parse::<i32>(),b.parse::<i32>()) else{return true};a.checked_add(b).is_none()}
fn parse_effect(a:&str,b:&str)->bool {let (Ok(a),Ok(b))=({println!("x");a}.parse::<i32>(),b.parse::<i32>()) else{return false};a.checked_add(b).is_none()}
fn escapes_capture(s:&str,t:char)->bool {let mut chars=s.chars();let mut more=std::iter::from_fn(||chars.find(|c|*c=='!').and_then(|_|chars.next()));more.all(|c|c==t)}
fn escapes_reverse(s:&str)->bool {let mut chars=s.chars();let mut more=std::iter::from_fn(||chars.find(|c|*c=='!').and_then(|_|chars.next_back()));more.all(|c|c=='x')}
fn match_boundary_capture(s:&str,n:&str,t:char)->bool {let edge=|c:Option<char>|c.is_none_or(|c|c==t);s.match_indices(n).any(|(i,_)|edge(s[..i].chars().next_back())&&edge(s[i+n.len()..].chars().next()))}
fn match_wrong_index(s:&str,n:&str)->bool {let edge=|c:Option<char>|c.is_none_or(|c|c=='!');s.match_indices(n).any(|(i,_)|edge(s[..i].chars().next_back())&&edge(s[i..].chars().next()))}


fn split_effect(s:&str)->bool{s.split(';').any(|p|{println!("{p}");p.is_empty()})}
fn split_direction(s:&str)->bool{s.rsplit(';').any(|p|p.is_empty())}
fn split_empty_pattern(s:&str)->bool{s.split("").any(|p|p.is_empty())}
fn parse_float_field(s:&str)->bool{s.split_once(':').is_some_and(|(_,x)|x.parse::<f64>().is_ok())}
fn empty_once(s:&str)->bool{s.split_once("").is_some_and(|(a,b)|a==b)}
fn let_else_effect(s:&str)->bool{s.split(';').any(|p|{let Some(v)=p.strip_prefix("x") else{println!("");return false};v.is_empty()})}
fn iter_cfg(s:&str)->bool{s.split(';').any(|p|{#[cfg(windows)] let Some(v)=p.strip_prefix("x") else{return false};v.is_empty()})}
#[cfg(windows)] mod parent_cfg{pub fn getter()->bool{true}}
fn bad_guard(s:&str)->Option<String>{let marked=|r:&str|(!r.is_empty()&&r.bytes().all(|b|b.is_ascii_digit())).then_some(());let k=match s{_ if s.strip_prefix("a").and_then(marked).is_some() && external(s)=>s,_=>""};Some(format!("{k}"))}
fn classifier_capture(s:&str)->Option<String>{let marked=|r:&str|(!s.is_empty()&&r.bytes().all(|b|b.is_ascii_digit())).then_some(());let k=match s{_ if s.strip_prefix("a").and_then(marked).is_some()=>s,_=>""};Some(format!("{k}"))}

#[cfg(target_os="windows")]
fn conditional()->bool { true }
'''
def git(*args):return subprocess.check_output(['git','-C',str(repo),*args],text=True).strip()
file.write_text(base);git('init','-q');git('-c','user.name=Hopper QA','-c','user.email=qa@example.invalid','add','core/src/demo.rs');git('-c','user.name=Hopper QA','-c','user.email=qa@example.invalid','commit','-qm','first');old=git('rev-parse','HEAD')
newtext=base.replace('format!("é{s}")','format!("é:{s}")').replace('fn removed() -> bool { true }','fn added() -> bool { false }').replace('impl Other for X { fn same() -> bool { false } }','impl Other for X { fn same() -> bool { true } }')
file.write_text(newtext);git('-c','user.name=Hopper QA','-c','user.email=qa@example.invalid','add','core/src/demo.rs');git('-c','user.name=Hopper QA','-c','user.email=qa@example.invalid','commit','-qm','second');new=git('rev-parse','HEAD');before=(git('rev-parse','HEAD'),git('status','--porcelain'))
q=run('diff',repo,old,new,'core/src');assert q.returncode==0,q.stderr;d=json.loads(q.stdout);assert before==(git('rev-parse','HEAD'),git('status','--porcelain'));assert len(d['changes'])==4;assert {x['kind'] for x in d['changes']}=={'modified','removed','added'};assert any('<X as Other>::same' in x['ledger_id'] for x in d['changes']);assert not any('unchanged' in x['ledger_id'] for x in d['changes']);(a.out/'diff-results.json').write_text(json.dumps(d,indent=2)+'\n')
q=run('inventory',repo,'core/src/demo.rs');assert q.returncode==0;inv=json.loads(q.stdout);u=next(x for x in inv if x['rust_symbol']=='unchanged');assert u['source']=='pub fn unchanged(s: &str) -> bool { s.starts_with("λ") }' and u['body']=='{ s.starts_with("λ") }' and u['declaration'].startswith('pub fn');rows.append({'kind':'unicode_exact_span','source':u['source'],'declaration':u['declaration'],'body':u['body'],'exact':True});rows.append({'kind':'read_only_diff','old':old,'new':new,'changes':len(d['changes']),'working_tree_unchanged':True})
for symbol in ('unsafe_code','async_code','narrow','unresolved','generic','macro_unknown','conditional','fold_checked','fold_wrong_endian','fold_u16','map_effect','map_capture','map_vec','map_side_effect','debug_unknown','debug_non_ascii','debug_escape','debug_multi_arg','debug_not_tail','parse_wrong_width','parse_else_true','parse_effect','escapes_capture','escapes_reverse','match_boundary_capture','match_wrong_index','split_effect','split_direction','split_empty_pattern','parse_float_field','empty_once','let_else_effect','iter_cfg','parent_cfg::getter','bad_guard','classifier_capture'):
 q=run('draft',repo,'core/src/demo.rs',symbol,'proof.refusal');assert q.returncode==0;d=json.loads(q.stdout)['draft'];assert d['status']=='refused' and d['blood'] is None and d['issues'];rows.append({'kind':'synthetic_refusal','symbol':symbol,'issues':d['issues']})
for name,args in [('outside_path',('inventory',repo,'../outside.rs')),('missing_symbol',('draft',repo,'core/src/demo.rs','missing','proof.x')),('invalid_ref',('diff',repo,'not-a-local-ref',new,'core/src')),('invalid_namespace',('draft',repo,'core/src/demo.rs','unchanged','bad; code'))]:
 q=run(*args);assert q.returncode!=0;err=json.loads(q.stderr);assert err['status']=='error';rows.append({'kind':'structured_error','name':name,'exit':q.returncode,'message':err['message']})
# Deliberately incorrect explicit local oracle response verifies that mismatch
# cannot be interpreted as a successful exit, without editing generated drafts.
wrong=a.out/'wrong-oracle';wrong.write_text(f'#!{sys.executable}\nimport sys\nsys.stdin.read(); print("[]")\n');wrong.chmod(0o700)
q=run('verify',a.blood,a.proof/'blood',a.rust_oracle,wrong,a.proof/'cases.json');assert q.returncode==2,q.stderr;v=json.loads(q.stdout);assert v['status']=='differential_mismatch';rows.append({'kind':'differential_mismatch','exit':q.returncode,'status':v['status']})
invalid=a.out/'bad-blood';invalid.mkdir();(invalid/'package.blood').write_text('Package{name:"broken",version:"0.1.0",entry:"broken.main",toolchain:"0.0.29"}\n');(invalid/'main.blood').write_text('namespace broken\npub fn main() { definitely invalid syntax @@@ }\n')
q=run('verify',a.blood,invalid,a.rust_oracle,wrong,a.proof/'cases.json');assert q.returncode==2,q.stderr;v=json.loads(q.stdout);assert v['status']=='compiler_refused';rows.append({'kind':'compiler_refusal','exit':q.returncode,'status':v['status'],'compiler_exit':v['checks'][0]['exit']})
(a.out/'negative-results.json').write_text(json.dumps(rows,indent=2)+'\n');print('regression cases',len(rows),'all passed')
