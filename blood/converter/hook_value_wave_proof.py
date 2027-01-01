#!/usr/bin/env python3
"""Check generated listener bodies against an independent Java oracle, without SDK/network.

--blood takes the actual JSON converter executable; --rust-hopper takes original Hopper.
Runtime uses the same original Java bodies with minimal chat/tick host stubs, not a game.
The fixtures are built locally and use no network or game files.
"""
import argparse
import hashlib
import json
import pathlib
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
IMPORTS = ('import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; '
           'import net.minecraft.network.chat.Component; ')

def source(body):
    return IMPORTS + 'class Test {void init(){ClientTickEvents.END_CLIENT_TICK.register(client->{'+body+'});}}'

def say(value):
    return 'client.player.sendSystemMessage(Component.literal('+value+'));'

CASES = {
    'utf16_length': 'String s="A😀Ω"; int n=s.length(); '+say('"units="+n'),
    'trim_not_unicode_whitespace': 'String s="  A  "; String out=s.trim(); '+say('out'),
    'replace_all_literal_nonoverlap': 'String s="AAA😀A"; String t=s.replace("AA","π"); '+say('t'),
    'concat_owned_receiver_reuse': 'String s="seed"+1; String t=s.concat("😀"); '+say('t')+say('s'),
    'replace_with_owned_string': 'String s="X X"; String a="word"+1; String t=s.replace("X",a); '+say('t')+say('a'),
    'temporary_chain': 'String t="  A😀A  ".trim().replace("A","π").concat("!"); int n=t.length(); '+say('t.toString()')+say('"n="+n'),
    'ternary_true_hierarchy': 'boolean a=client.isPaused(); boolean b=true; int x=a?b?2:3:b?4:5; '+say('"x="+x'),
    'ternary_false_hierarchy': 'boolean a=client.isPaused(); boolean b=false; int x=a?b?2:3:b?4:5; '+say('"x="+x'),
    'ternary_mixed_width': 'boolean a=client.isPaused(); long x=a?1:!a?4000000000L:3; '+say('"x="+x'),
    'at_int_min': 'int n=0x80000000; int x=-n; '+say('"x="+x'),
    'at_long_min': 'long n=0x8000000000000000L; long x=-n; '+say('"x="+x'),
    'runtime_negation': 'int n=client.isPaused()?7:-8; int x=-n; '+say('"x="+x'),
}
REFUSE = {
    'empty_needle_surrogate_boundary': '"😀".replace("",".").length()',
    'char_overload': '"aba".replace(\'a\',\'b\').length()',
    'unknown_receiver': 'unknown().length()',
    'wrong_concat_type': '"abc".concat(12).length()',
    'unknown_negation': '-unknown()',
    'unproved_nested_arm': 'true ? 1 : false ? 2 : unknown()',
    'missing_outer_colon': 'true ? false ? 1 : 2',
    'unmatched_colon': 'true ? 1 : 2 : 3',
}

def run(cmd, *, data=None, cwd=None):
    result=subprocess.run(list(map(str, cmd)), input=data, cwd=cwd, text=True,
                          capture_output=True, timeout=90)
    if result.returncode:
        raise RuntimeError(f"{cmd[0]} exited {result.returncode}: {result.stderr[:3000]}")
    return result.stdout

def convert(exe, body):
    args = [{'path':'Test.java','text':source(body)}]
    return json.loads(run([exe],data=json.dumps(args)))

def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()

def blocks(report, target):
    routes=report.get(target,{})
    return [line for b in routes.get('client_tick_post', report['hooks']['client_tick_post'])
            for line in b['lines']]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--blood', required=True, type=pathlib.Path)
    parser.add_argument('--rust-hopper', required=True, type=pathlib.Path)
    parser.add_argument('--baseline-blood', type=pathlib.Path, help='unmodified Blood converter from the same starting fork revision')
    parser.add_argument('--rustc', default='rustc')
    parser.add_argument('--java', default='java')
    args=parser.parse_args()
    blood=args.blood.resolve(); orig=args.rust_hopper.resolve()
    reports={}; native_bodies={}; java_methods=[]
    with tempfile.TemporaryDirectory(prefix='hopper-listener-value-') as temp:
        work=pathlib.Path(temp); tree=work/'sources'; tree.mkdir()
        for i,(name,body) in enumerate(CASES.items()):
            (tree/'Test.java').write_text(source(body))
            base=json.loads(run([orig,'convert',tree,'--json'],cwd=ROOT))
            result=convert(blood,body)
            lines=blocks(result,'hooks')
            assert result['converted']==result['statements'] and lines and not any('TODO' in l for l in lines), (name,result)
            assert not result['complete']
            reports[name]={'original_hopper':[base['converted'],base['statements']],
                           'blood':[result['converted'],result['statements']],
                           'identical_horizon_hook':base['hooks']==result['hooks']}
            if args.baseline_blood:
                old=convert(args.baseline_blood.resolve(),body)
                reports[name]['previous_blood']=[old['converted'],old['statements']]
            native_bodies[name]=[blocks(result,t) for t in ['hooks','sunrise']]
            java_methods.append(f'static void entry{i}(Client client){{{body}}}')
        guards={}
        for name,expr in REFUSE.items():
            result=convert(blood,'int n='+expr+'; if(n>0){'+say('"bad"')+'}')
            lines=blocks(result,'hooks')
            assert result['converted']==0 and all(l.strip().startswith('// TODO (Java):') for l in lines),(name,result)
            assert not result['complete']
            guards[name]='inert TODO'
        java_calls=''.join(f'entry{i}(new Client(p));' for i in range(len(CASES)))
        java_src="""
class Main {
 record Client(boolean paused) { static final Player player=new Player(); boolean isPaused(){return paused;} }
 static class Player {void sendSystemMessage(String msg){System.out.println(msg);}}
 static class Component {static String literal(String v){return v;}}
 """ + '\n'.join(java_methods) + 'public static void main(String[] args){for(boolean p:new boolean[]{false,true}){'+java_calls+'}}}'
        (work/'Main.java').write_text(java_src)
        expected=run([args.java,'-Dfile.encoding=UTF-8',work/'Main.java'])
        runtime={}
        for idx,target in enumerate(['horizon','sunrise']):
            rust_src="""
#![allow(unused, unused_parens)]
struct Host(bool);
impl Host {
    fn is_paused(&self) -> bool {self.0}
    fn chat_line(&self,msg:Text) -> Result<(),()> {println!("{}",msg.0);Ok(())}
}
struct Text(String);
impl Text { fn literal(s:impl Into<String>) -> Self { Text(s.into()) } }
"""
            for i,name in enumerate(CASES):
                rust_src+=f'fn entry{i}(host:&Host){{\n'+'\n'.join(native_bodies[name][idx])+'\n}\n'
            rust_src+='fn main(){for p in [false,true] {'+''.join(f'entry{i}(&Host(p));' for i in range(len(CASES)))+'}}\n'
            (work/'main.rs').write_text(rust_src)
            run([args.rustc,'--edition=2021','-C','overflow-checks=yes',work/'main.rs','-o',work/'actual'])
            actual=run([work/'actual'])
            assert actual==expected, (target,actual,expected)
            runtime[target]={'cases':len(CASES),'paused_states':2,'output_lines':len(actual.splitlines()),'stdout_sha256':sha(actual)}
    print(json.dumps({'upstream_reference':'4162e3b (original Rust source in fork)',
                      'java_version':subprocess.run([args.java,'--version'],text=True,capture_output=True).stdout.splitlines()[0],
                      'rustc_version':run([args.rustc,'--version']).strip(),
                      'cases':reports,'guards':guards,'runtime':runtime,
                      'scope':'Synthetic original Java listener bodies, equivalent generated Rust with minimal host doubles; no gameplay or arbitrary mod proof.'},indent=2))
if __name__=='__main__': main()
