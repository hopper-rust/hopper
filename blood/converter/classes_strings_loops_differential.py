#!/usr/bin/env python3
"""Run actual Hopper converters, compile both emitted Rust modules and execute the same Java source."""
import argparse
import json
import pathlib
import subprocess
import tempfile

P = pathlib.Path
REPO = P(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
for arg in ('rust', 'blood', 'rustc', 'java', 'output'):
    parser.add_argument('--' + arg, required=True, type=P)
parser.add_argument('--previous', type=P, help='native converter built from the unmodified fork commit')
options = parser.parse_args()
previously_emitted = {}
singleton_stability = {}
RUST, BLOOD, RUSTC, JAVA = (getattr(options, key).resolve() for key in ('rust', 'blood', 'rustc', 'java'))

# Match upstream core/src/convert/classes/tests.rs::statements verbatim for the
# first body. Each one has a second source file: the closed single-class AST
# fallback cannot disguise a missing lexical class-writer rule.
CASES = [
    ('upstream_moving_bound', 'int f(int n)', 'for (int i = 0; i < n; i++) { if (i == 3) continue; n--; } return n;', ['0','1','5','12','30']),
    ('descending_nested', 'int f(int n)', 'int sum=0; for(int i=n;i>=1;--i){for(int j=0;j<3;j++){if(j==1)continue;sum+=j;} while(sum<1){sum++;continue;} if(i==2)continue;sum+=i;}return sum;', ['0','1','2','7']),
    ('mutable_counter', 'int f(int n)', 'int sum=0;for(int i=0;i<=n;++i){sum+=i;if(i==2)i++;if(i==5)break;}int i=3;return sum+i;', ['-2','1','3','6','8']),
    ('nested_moving_for', 'int f(int n)', 'int sum=0;for(int i=n;i>0;i--){for(int j=i;j>=1;--j){if(j==2)continue;sum+=j;}if(i==2)continue;sum+=i;}return sum;', ['0','1','2','6']),
    ('text_predicates', 'boolean f(String value,String prefix,String suffix)', 'return value.contains(prefix)&&value.startsWith(prefix)&&value.endsWith(suffix);',
        ['"Ω😀x","Ω","x"','"a😀","😀","😀"','"","",""','" x "," ","x"']),
    ('trim_concat_repeat', 'String f(String value,String tail,int count)', 'String out=value.trim().concat(tail);return out.repeat(count).toString();',
        ['" Ω😀 ","!",2','"　wide　","",1','" whitespace ","𝄞",0','"","",5']),
    ('replace_nonempty', 'String f(String value,String tail)', 'return value.replace("😀",tail).replace("ab","ab!").trim();',
        ['" 😀ab😀 ","Ω"','"ab",""','"😀😀",""','"😀","😀"']),
    ('owned_value_reuse','String f(String value,String tail)', 'String middle=value.concat(tail);String part=middle.trim();return part.concat(middle).concat(tail);',
        ['" hi ","!"','" Ω ","🎵"','"",""']),
]

REFUSE=[
    ('dynamic_replace','String f(String a,String n){return a.replace(n,"!");}'),
    ('empty_replace','String f(String a){return a.replace("","!");}'),
    ('default_locale','String f(String a){return a.toLowerCase();}'),
    ('offset_overload','boolean f(String a){return a.startsWith("x",1);}'),
    ('wrong_repeat_type','String f(String s,long n){return s.repeat(n);}'),
    ('nonunit_update','int f(int n){for(int i=0;i<n;i+=2){n--;}return n;}'),
    ('labelled_continue','int f(int n){outer: for(int i=n;i>0;--i){continue outer;}return n;}'),
]

def call(args, *, cwd=REPO, input=None):
    return subprocess.run([str(x) for x in args], cwd=cwd, input=input, text=True,
                          check=True, capture_output=True, timeout=40).stdout

def observed(directory, methods):
    files = {'Demo.java': 'class Demo { static '+methods+' static int sentinel(int n){return n+1;} }',
             'Witness.java': 'class Witness { static int twice(int n){return n*2;} }'}
    directory.mkdir()
    for path, source in files.items():
        (directory/path).write_text(source)
    rust = json.loads(call([RUST, 'convert', directory, '--json']))
    req = [{'path':path, 'text':text} for path,text in files.items()]
    blood = json.loads(call([BLOOD], input=json.dumps(req)))
    if options.previous:
        old_blood = json.loads(call([options.previous.resolve()], input=json.dumps(req)))
        previously_emitted[directory.name] = 'pub fn f(' in dict(old_blood['classes']['files']).get('demo', '')
        # Multi-file additions must not displace a fully proved single-file AST
        # module that the previous native implementation already produced.
        if directory.name in {case[0] for case in CASES}:
            only = json.dumps(req[:1])
            before = json.loads(call([options.previous.resolve()], input=only))['classes']
            after = json.loads(call([BLOOD], input=only))['classes']
            assert 'pub fn f(' in dict(before['files']).get('demo', ''), directory.name
            assert before == after, ('single-source native class changed', directory.name)
            singleton_stability[directory.name] = True
    return (dict(rust['classes'])['demo'], dict(blood['classes']['files'])['demo'])

with tempfile.TemporaryDirectory(prefix='hopper-string-counted-loops-') as tmp:
    root=P(tmp); java_parts=[]; probes=[]; runs=[[],[]]; results={'matched':{},'refusals':{}}
    for name,sig,body,args in CASES:
        code=f'{sig} {{ {body} }}'
        modules=observed(root/name,code)
        for run, mod in zip(runs,modules):
            assert 'pub fn f(' in mod, (name,mod)
            identifiers=[]
            for i,arg in enumerate(args):
                identifiers.append(f'print_value("{name}:{i}", Demo::f({arg}));')
            run.append('mod '+name+' { use super::print_value; mod demo {\n'+mod+'\n} pub fn run(){use demo::Demo;'+''.join(identifiers)+'} }')
        java_parts.append('static class F'+name+' { static '+code+' }')
        probes += [f'printValue("{name}:{i}", F{name}.f({arg}));' for i,arg in enumerate(args)]
    java_src='import java.nio.charset.StandardCharsets; import java.util.HexFormat; class Main {'+''.join(java_parts)+'''
    static void printValue(String tag,Object v){System.out.println(tag+" "+HexFormat.of().formatHex(String.valueOf(v).getBytes(StandardCharsets.UTF_8)));}
    public static void main(String[] args){'''+''.join(probes)+'} }'
    (root/'Main.java').write_text(java_src)
    canon=call([JAVA,root/'Main.java']).splitlines()
    for i,parts in enumerate(runs):
        rs=root/f'probe{i}.rs'; exe=root/f'probe{i}'
        rs.write_text('''#![allow(unused, unreachable_code)]
fn print_value(tag:&str,v:impl ToString){print!("{} ",tag);for b in v.to_string().as_bytes(){print!("{b:02x}");}println!();}
'''+ '\n'.join(parts)+'\nfn main(){'+''.join(n+'::run();' for n,*_ in CASES)+'}')
        call([RUSTC,'--edition=2024','-O',rs,'-o',exe])
        actual=call([exe]).splitlines()
        assert actual==canon, [(a,b) for a,b in zip(actual,canon) if a!=b]
    for name,*_,args in CASES:
        results['matched'][name] = [s.partition(' ')[2] for s in canon if s.startswith(name+':')]
        assert len(results['matched'][name])==len(args)
    for name,method in REFUSE:
        old,new=observed(root/name,method)
        assert 'pub fn f(' not in new and 'pub fn sentinel(' in new, (name,new)
        results['refusals'][name]={'blood_refused':True,'original_refused':'pub fn f(' not in old}
    # Deliberate Java fidelity improvement: even on an empty receiver a negative
    # repeat count must fail. Don't ask the original usize cast to allocate huge storage.
    _,new=observed(root/'negative_repeat','String f(String a,int n){return a.repeat(n);}')
    rs=root/'negative.rs'; exe=root/'negative'
    rs.write_text('#![allow(unused)]\nmod demo{\n'+new+'\n}\nfn main(){assert!(std::panic::catch_unwind(||demo::Demo::f("",-1)).is_err());}')
    call([RUSTC,'--edition=2024',rs,'-o',exe]);call([exe])
    (root/'Negative.java').write_text('class Negative{public static void main(String[] a){try{"".repeat(-1);throw new AssertionError();}catch(IllegalArgumentException expected){}}}')
    call([JAVA,root/'Negative.java'])
    results.update({'scope':'original Rust CLI and native Blood converter; two-file input; executed both emitted Rust modules and original Java through Java 21; hex is UTF-8 stdout value',
                    'fixtures':len(CASES),'matched_observations':len(canon),'negative_repeat_rejected_by_java_and_blood_output':True})
    if options.previous:
        results['prior_fork_emitted_method'] = {name: previously_emitted[name] for name,*_ in CASES}
        results['previous_singleton_class_results_unchanged'] = singleton_stability
options.output.write_text(json.dumps(results,indent=2)+'\n')
print(f"{len(CASES)} class fixtures, {len(canon)} matching Java/Rust/Blood observations, {len(REFUSE)} safe refusals, negative repeat guard")
