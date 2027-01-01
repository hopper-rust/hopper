#!/usr/bin/env python3
"""Differentially check new string drafts against Rust on exact source fixtures.

The assistant emits the Blood definitions untouched. Python generates only the
oracle entry point and Blood assertions. No repository source is overwritten.
"""
import argparse
import json
import pathlib
import subprocess

p = argparse.ArgumentParser()
for key in ('assistant', 'blood', 'rustc', 'out'):
    p.add_argument('--' + key, type=pathlib.Path, required=True)
a = p.parse_args()
a.out.mkdir(parents=True, exist_ok=False)
work = a.out.resolve()
source = '''fn strip(s: &str) -> Option<&str> { s.strip_prefix('é') }
fn strip_or(s: &str) -> String { s.strip_suffix(".java").unwrap_or("").to_owned() }
fn ascii(s: &str) -> bool { s.is_ascii() }
fn split_unicode(s: &str) -> Option<String> { Some(s.rsplit('é').next()?.split('漢').next()?.to_owned()) }
fn filter_unicode(s: &str) -> String { s.strip_suffix(".java").filter(|t| t.starts_with('é')).map_or(format!("{s} fallback"), str::to_string) }
fn trim_unicode(s: &str) -> String { s.trim().to_owned() }
fn trim_start_unicode(s: &str) -> String { s.trim_start().to_owned() }
fn trim_end_unicode(s: &str) -> String { s.trim_end().to_owned() }
fn map_fields(s: &str) -> String { s.split('漢').map(|v| if v.is_empty() { String::new() } else { format!("[{v}]") }).collect::<Vec<_>>().join("é") }
fn map_scalars(s: &str) -> String { let x: String = s.chars().map(|c| if c == '漢' || c.is_control() { '😀' } else { c }).take(3).collect(); x }
fn map_zero(s: &str) -> String { let x: String = s.chars().map(|c| c).take(0).collect(); x }
fn split_empty(s:&str)->bool{s.split('漢').any(|x| x.is_empty())}
fn all_suffix(s:&str)->bool{s.split("..").all(|x|x.ends_with("!"))}
fn match_parts(hopper_text_it_0:&str)->bool{
    hopper_text_it_0.split(';').any(|value|{
        let Some(value)=value.strip_prefix("p=") else{return false};
        value.rsplit_once("..").is_some_and(|(left,right)| (left=="漢" || left=="") && right=="x")
    })
}
fn missing_ok(s:&str)->bool{
    s.split('é').all(|v|{let Some(q)=v.strip_suffix('!') else{return true};q.contains('a')})
}
fn parse_field(s:&str)->bool{s.split_once(':').is_some_and(|(_,value)|value.parse::<u64>().is_ok())}
fn split_join(s:&str)->String{s.split_whitespace().collect::<Vec<_>>().join("漢$$")}
fn tag(s:&str)->Option<String>{
    let accepted=|v:&str|(!v.is_empty() && v.bytes().all(|b|b.is_ascii_hexdigit())).then_some(());
    let resolver=match s {
      "known"=>"hit",
      _ if s.strip_suffix('!').and_then(accepted).is_some()=>"hex",
      "late"=>"other",
      _ =>{let body=s.strip_prefix("id:").filter(|p|p.len()<=3 && accepted(p).is_some())?;
           return Some(format!("rest:{body}"));}
    };Some(format!("[{resolver}]"))
}
'''
inputs = {
    'strip': ['ébanana', 'é', 'banana', 'e\u0301'],
    'strip_or': ['A.java.java', 'é.java', 'A.rs', '.java'],
    'ascii': ['', 'abc\n', 'é', '\u007f', '\u0080'],
    'split_unicode': ['', 'é', '漢', 'abc', 'aéλ漢bc', 'éaé漢c', 'x漢yéz', 'e\u0301漢a'],
    'filter_unicode': ['', 'é.java', 'é漢.java', 'abc.java', 'A.rs', 'é.java.java'],
    'map_fields': ['', '漢', '漢漢', 'a漢b', '漢a漢', '漢😀漢é漢', '$漢λ漢'],
    'map_scalars': ['', '漢', '漢λ😀a', 'a\x00b汉', '😀😀😀😀', '\x7f\x80x\x9f'],
    'map_zero': ['', 'abc', '😀漢'],

}
# Exercise every Rust White_Space scalar, neighboring nonmembers, and all-whitespace
# strings. This catches Blood's built-in ASCII-only trim mismatch.
ws = ''.join(chr(x) for x in (*range(9,14), 32, 133, 160, 5760, *range(8192,8203), 8232,8233,8239,8287,12288))
non = '\x00\x08\x0e\x1c\x1f\u180e\u200b\u202a\ufeff'
trim_inputs = ['', 'abc', ws, ws + '漢😀' + ws, ws + non + ws, ' ' + 'λ' + '\u00a0', non, '  x  y  ', *[c+'😀'+c for c in ws]]
for kind in ('trim_unicode','trim_start_unicode','trim_end_unicode'):
    inputs[kind]=trim_inputs
inputs["split_empty"]=["","漢","漢漢","a漢","a漢b","漢a","a漢漢b","é漢😀"]
inputs["all_suffix"]=["","!","!..!","!..","é!..漢!","....","!..!..!"]
inputs["match_parts"]=["", "p=漢..x", "p=漢..y", "xx;p=..x;", "p=漢..a..x","p=漢.x","漢..x","p=..", "p=..x;p=漢..x"]
inputs["missing_ok"]=["", "!", "yes", "a!", "ab!éé", "éz!", "漢éa!", "a!é!"]
inputs["parse_field"]=[":"+x for x in ("","+","0","+0","-0","18446744073709551615","18446744073709551616",
  "000000000000000000000000000000000000000000000000001", "0000018446744073709551615","++1"," 1","1\n","１","1_2")]+["1","a:1","2:4:5"]
inputs["split_join"]=["",ws,ws+"hi"+ws+"漢"+ws,"a$$ b","😀 a  "+non, "a"+"".join(ws)+"b"]
inputs["tag"]=["known","late","!","0!","0aeF!","g!","id:","id:A0f","id:AAAA","id:３","id:$","id:0","1","", "é!","id:a0"]
bool_fns={"ascii","split_empty","all_suffix","match_parts","missing_ok","parse_field"}
option_fns={"strip","split_unicode","tag"}
# Rust and Blood share Unicode control escapes; Blood additionally escapes dollar
# to avoid interpolation in generated oracle input/output strings.
def literal(s, blood=False):
    out='"'
    for c in s:
        if c in ('"','\\'): out += '\\'+c
        elif ord(c)<32 or ord(c)>=127: out += '\\u{'+format(ord(c),'x')+'}'
        elif blood and c=='$': out += '$$'
        else: out+=c
    return out+'"'

def run(args, **kwargs):
    return subprocess.run([str(x) for x in args], check=True, text=True, capture_output=True, timeout=180, **kwargs)

(work / 'input.rs').write_text(source)
statements = []
for fn, vals in inputs.items():
    for val in vals:
        # Serialize as hex so control chars and empty output cannot break framing.
        call = f'{fn}({literal(val)})'
        if fn in option_fns:
            statements.append(f'println!("{{}}", match {call} {{ Some(s) => format!("S{{}}", hex(&s)), None => "N".into() }});')
        elif fn not in bool_fns:
            statements.append(f'println!("S{{}}", hex(&{call}));')
        else:
            statements.append(f'println!("{{}}", {call});')
(work / 'oracle.rs').write_text(source + '\nfn hex(s: &str) -> String { s.as_bytes().iter().map(|b| format!("{b:02x}")).collect() }\nfn main() {\n' + '\n'.join(statements) + '\n}\n')
run([a.rustc.absolute(), work / 'oracle.rs', '-o', work / 'oracle'])
expected = iter(run([work / 'oracle']).stdout.splitlines())
project = work / 'blood'
project.mkdir()
(project / 'package.blood').write_text('Package{name:"translator-string-regress",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
assertions = []
records = []
for i, (fn, vals) in enumerate(inputs.items()):
    namespace = f'proof.f{i}'
    record = json.loads(run([a.assistant.resolve(), 'draft', work, 'input.rs', fn, namespace]).stdout)
    assert record['draft']['status'] == 'draft', record
    (project / f'f{i}.blood').write_text(record['draft']['blood'])
    for v in vals:
        raw = next(expected)
        if raw == 'N':
            want = '.None'
        elif raw.startswith('S'):
            want = literal(bytes.fromhex(raw[1:]).decode(),blood=True)
            if fn in option_fns:
                want = f'.Some({want})'
        else:
            assert raw in ('true', 'false'), raw
            want = raw
        assertions.append(f'    assert {namespace}.{fn}({literal(v,blood=True)}) == {want}')
        records.append({'function': fn, 'input': v, 'rust_expected': raw})
assert next(expected, None) is None
(project / 'main.blood').write_text('namespace proof\npub fn main() {}\ntest "Rust string oracle agreement" {\n' + '\n'.join(assertions) + '\n}\n')
checks = []
for command in (['check'], ['test', '--engine', 'vm'], ['test', '--engine', 'native']):
    outcome = run([a.blood.resolve(), *command], cwd=project)
    checks.append({'command': command, 'stdout': outcome.stdout, 'stderr': outcome.stderr})
(work / 'results.json').write_text(json.dumps({'cases': records, 'checks': checks}, indent=2) + '\n')
print(f'{len(records)} Rust/Blood string vectors passed both VM and native')
