#!/usr/bin/env python3
"""Original Hopper and native Blood, executable JVM/generated Rust numeric
listener fixtures, historical flow and expression replay, optional pinned SDK checks.
Host doubles are deterministic; no gameplay or package admission is claimed.
"""
import argparse, hashlib, json, pathlib, re, subprocess, tempfile
import hook_value_wave_proof as h

def yes(label,cond):
    return 'if('+cond+'){'+h.say('"'+label+':yes"')+'}else{'+h.say('"'+label+':no"')+'}'
def value(label,var):
    return h.say('"'+label+'="+ '+var)
CASES={
 'mutable_f32': 'float f=16777216.0f; f++; '+yes('f32','f==16777216.0f'),
 'compound_promotion_rounding':'float f=16777216.0f; f+=1.00000003; '+yes('promote','f==16777218.0f'),
 'floating_remainder_and_nan':'float f=-7.5f; f%=2.0; double d=0.0; d/=0.0; '+yes('remnan','f==-1.5f&&d!=d'),
 'negative_zero':'float f=-0.0f; f*=2.0; '+yes('negzero','1.0f/f<0.0f'),
 'branch_float':'float f=2.0f; if(client.isPaused()){f*=3.0;}else{f+=1.0;} '+yes('branch','f==6.0f||f==3.0f'),
 'float_inside_counted':'float f=0.25f; for(int i=0;i<3;i++){f+=0.25f;} '+yes('floop','f==1.0f'),
 'double_widen_and_inc':'double d=2.0; float f=0.5f; d+=f; d++; d-=1L; '+yes('double','d==2.5'),
 'linear_wrap':'int n=2147483646; n+=1; n++; '+value('linear','n'),
 'nested_scope_wrap':'{int n=2147483647; n++; '+value('scope','n')+'}',
 'outer_wrap_range':'int n=2147483647; for(int i=0;i<3;i++){n++;} '+value('range','n'),
 'changed_counter':'int n=0; for(int i=0;i<3;i++){i++;n++;} '+value('counter','n'),
 'changed_bound':'int limit=3; int n=0; for(int i=0;i<limit;i++){limit--;n++;} '+value('bound','n')+value('limit','limit'),
 'bitwise_counter':'int n=0; for(int i=0;i<3;i++){i|=1;n++;} '+value('bitwise','n'),
 'compound_wrapping_range':'int n=2147483647;for(int i=0;i<2;i++){n+=1;n*=2;} '+value('compound','n'),
 'integer_div_rem_wrap':'int n=2147483647;for(int i=0;i<2;i++){n+=1;n/=-1;n%=-1;} '+value('divrem','n'),
 'wrap_while':'int n=2147483647; while(n>0){n++;} '+value('while','n'),
 'lower_wrap_while':'int n=-2147483648; while(n<0){n--;} '+value('lower','n'),
 'wrap_do':'int n=2147483647; do{n++;}while(n>0); '+value('do','n'),
 'wrap_do_false':'int n=2147483647;do{n++;}while(false); '+value('dofalse','n'),
 'changed_while_bound':'int n=0;int limit=5;while(n<limit){n+=2;limit--;} '+value('whilebound','n')+value('whilelimit','limit'),
}
GUARDS={
 'huge_do_wrap':'int n=2147483647;do{n++;}while(n<3);',
 'infinite_inclusive':'int n=0;for(int i=0;i<=2147483647;i++){n++;}',
 'range_budget':'int n=0;for(int i=0;i<1000001;i++){n++;}',
 'while_budget':'int n=0;while(n<1000001){n++;}',
 'wrong_progress':'int n=0;for(int i=0;i<3;i++){i--;n++;}',
 'branch_changes_bound':'int limit=3;int n=0;for(int i=0;i<limit;i++){if(i>0)limit++;n++;}',
 'skipped_while_progress':'int n=2;while(n>0){if(n==1)continue;n--;}',
 'unknown_control_rhs':'int n=1;while(n>0){n+=unknown();}',
 'zero_integer_divisor':'int n=1;for(int i=0;i<2;i++){n/=0;}',
 'unknown_float_rhs':'float f=1.0f;f+=unknown();'+yes('unknown','f>0.0f'),
}
RUST_HOST='''
#![allow(unused, unused_parens)]
struct Host(bool);
impl Host {
    fn is_paused(&self) -> bool {self.0}
    fn chat_line(&self,msg:Text)->Result<(),()> {println!("{}",msg.0);Ok(())}
}
struct Text(String);
impl Text {fn literal(s:impl Into<String>)->Self{Text(s.into())}}
'''
def java_expected(work,java):
    src='''
class Main {
 record Client(boolean paused) { static final Player player=new Player(); boolean isPaused(){return paused;} }
 static class Player {void sendSystemMessage(String msg){System.out.println(msg);}}
 static class Component {static String literal(String v){return v;}}
 '''+'\n'.join(f'static void entry{i}(Client client){{{body}}}' for i,body in enumerate(CASES.values()))+' public static void main(String[] args){for(boolean p:new boolean[]{false,true}) {'+''.join(f'entry{i}(new Client(p));' for i in range(len(CASES)))+'}}}'
    f=work/'Main.java';f.write_text(src)
    return h.run([java,'-Dfile.encoding=UTF-8',f])

def native_run(work,rustc,lines):
    src=RUST_HOST+'\n'.join(f'fn entry{i}(host:&Host){{\n'+'\n'.join(code)+'\n}' for i,code in enumerate(lines))
    src+='\nfn main(){for p in [false,true] {'+''.join(f'entry{i}(&Host(p));' for i in range(len(lines)))+'}}\n'
    f=work/'main.rs';f.write_text(src);exe=work/'run'
    h.run([rustc,'--edition=2024','-C','overflow-checks=yes',f,'-o',exe])
    return h.run([exe])

def sdk_check(work,cargo,sdk,target,lines):
    lib=work/('sdk-'+target)
    lib.mkdir();(lib/'src').mkdir()
    api=sdk.resolve()/'crates'/f'{target}-mod-api'
    assert (api/'Cargo.toml').is_file()
    (lib/'Cargo.toml').write_text('[package]\nname="hopper-numeric-hook-wave-proof"\nversion="0.0.0"\nedition="2024"\n[workspace]\n[dependencies]\n'+f'mod_api={{package="{target}-mod-api",path="{api}"}}\n')
    text='#![allow(unused, unused_parens)]\nuse mod_api::Text;\n'+'\n'.join(f'fn entry{i}(host:&mut dyn mod_api::ClientHost){{\n'+'\n'.join(code)+'\n}' for i,code in enumerate(lines))
    (lib/'src/lib.rs').write_text(text)
    p=subprocess.run([cargo,'check','--manifest-path',str(lib/'Cargo.toml')],cwd=lib,text=True,capture_output=True,timeout=450)
    if p.returncode:raise RuntimeError(p.stderr[-12000:])
    return {'fixtures':len(lines),'cargo_check':'passed'}

def historical(old,new):
    root=pathlib.Path(__file__).parent
    suites={}
    for name,start,end in [('flow_differential.py','def tick(','def run('),('expression_differential.py','TICK=','keys=(')]:
        script=(root/name).read_text();scope={'json':json,'pathlib':pathlib}
        exec(compile(script[script.index(start):script.index(end,script.index(start))],name,'exec'),scope)
        changed=[];lost=[];total=0;exact=0
        for case,raw in scope['fixtures'].items():
            files=[{'path':'Main.java','text':raw}] if isinstance(raw,str) else [raw] if isinstance(raw,dict) else raw
            request=json.dumps(files)
            a=json.loads(h.run([old],data=request));b=json.loads(h.run([new],data=request));total+=1
            if a==b:exact+=1
            else:
                changed.append({'fixture':case,'before':[a['converted'],a['statements']],'after':[b['converted'],b['statements']]})
                if b['converted']<a['converted']:lost.append(case)
        assert not lost,(name,lost)
        suites[name]={'total':total,'exact_prior_reports':exact,'changed':changed,'lower_conversion_counts':lost}
    return suites

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--blood',required=True,type=pathlib.Path);p.add_argument('--rust-hopper',required=True,type=pathlib.Path)
    p.add_argument('--baseline-blood',type=pathlib.Path);p.add_argument('--rustc',default='rustc');p.add_argument('--java',default='java');p.add_argument('--cargo',default='cargo')
    p.add_argument('--sdk-horizon',type=pathlib.Path);p.add_argument('--sdk-sunrise',type=pathlib.Path)
    z=p.parse_args();out={};reported={};negative={};native={};runtime={}
    with tempfile.TemporaryDirectory(prefix='hopper-numeric-wave-') as temp:
        work=pathlib.Path(temp);tree=work/'src';tree.mkdir()
        expected=java_expected(work,z.java)
        assert ':no' not in expected,expected
        for name,body in CASES.items():
            (tree/'Test.java').write_text(h.source(body))
            ref=json.loads(h.run([z.rust_hopper.resolve(),'convert',tree,'--json'],cwd=h.ROOT))
            r=h.convert(z.blood.resolve(),body)
            assert r['statements']==r['converted'] and r['converted']>0 and not r['complete'],(name,r)
            assert not any('TODO (Java)' in line for line in h.blocks(r,'hooks')),(name,r)
            result={'blood':[r['converted'],r['statements']],'original_hopper':[ref['converted'],ref['statements']],'exact_horizon_hook':ref['hooks']==r['hooks']}
            if z.baseline_blood:
                prior=h.convert(z.baseline_blood.resolve(),body);result['prior_blood']=[prior['converted'],prior['statements']]
            reported[name]=result;native[name]=r
        for name,body in GUARDS.items():
            r=h.convert(z.blood.resolve(),body)
            assert r['converted']==0 and not r['complete'],(name,r)
            negative[name]='inert TODO'
        for target in ('horizon','sunrise'):
            lines=[h.blocks(r,'hooks' if target=='horizon' else 'sunrise') for r in native.values()]
            actual=native_run(work,z.rustc,lines)
            assert actual==expected,(target,actual,expected)
            runtime[target]={'fixtures':len(lines),'host_states':2,'output_lines':len(actual.splitlines()),'sha256':h.sha(actual)}
            sdk=getattr(z,'sdk_'+target)
            if sdk:runtime[target]['actual_sdk_typecheck']=sdk_check(work,z.cargo,sdk,target,lines)
    out={'fixtures':reported,'guards':negative,'runtime':runtime,'java':h.run([z.java,'--version']).splitlines()[0],
         'rustc':h.run([z.rustc,'--version']).strip(),
         'scope':'Actual generated native Rust (overflow checks on) vs source-launched JVM, deterministic chat/paused host; original Hopper counts recorded separately, not all original Rust arithmetic is JVM-exact. No gameplay or package admission.'}
    if z.baseline_blood:out['historical_replay']=historical(z.baseline_blood.resolve(),z.blood.resolve())
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
