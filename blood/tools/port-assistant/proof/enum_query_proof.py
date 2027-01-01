#!/usr/bin/env python3
"""Compile unedited assistant enum/entry-walk drafts; compare exact original Rust.

No production files or enum fields are substituted. Inputs and oracle wrappers
are generated, Rust function/type declarations come from assistant AST spans.
"""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import random
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
for key in ('assistant', 'upstream', 'blood', 'rustc', 'out'):
    parser.add_argument('--' + key, type=Path, required=True)
a = parser.parse_args()
w = a.out.resolve()
w.mkdir(parents=True, exist_ok=False)
b = w / 'blood'
b.mkdir()
rng = random.Random(0xB100D)

def run(args, **kw):
    return subprocess.run([str(x) for x in args], check=True, capture_output=True, text=True, timeout=180, **kw)

def literal(s, blood=False):
    out = '"'
    for c in s:
        if c in ('"', '\\'):
            out += '\\' + c
        elif ord(c) < 32 or ord(c) >= 127:
            out += '\\u{' + format(ord(c), 'x') + '}'
        elif c == '$' and blood:
            out += '$$'
        else:
            out += c
    return out + '"'

SOURCE = 'core/src/convert/commands.rs'
records = {}
for mod, symbol in [('quoted', 'has_quoted'), ('dispatch', 'exposed'), ('ordering', 'Tried::order')]:
    rec = json.loads(run([a.assistant.resolve(), 'draft', a.upstream.resolve(), SOURCE, symbol, 'proof.' + mod]).stdout)
    assert rec['draft']['status'] == 'draft', rec
    assert 'Part' in rec['supporting_type_sources'], rec
    records[mod] = rec
    (b / (mod + '.blood')).write_text(rec['draft']['blood'])
assert all(r['supporting_type_sources']['Part'] == records['ordering']['supporting_type_sources']['Part']
           for r in records.values())

parts = [('W', 'a'), ('W', 'b'), ('W', ''), ('W', '漢$'), ('W', 'x'),
         ('A', 'a', 'quoted', None), ('A', 'a', 'word', None),
         ('A', 'a', 'word', ''), ('A', 'a', 'word', '(1)'),
         ('A', 'a', 'integer', '(1)'), ('A', 'b', 'text', None),
         ('A', '漢$', 'quoted', 'Ω')]
sequences = [()] + [(p,) for p in parts] + list(itertools.product(parts, repeat=2))
queries = [(s,) for s in sequences]
# Full singleton Cartesian product plus 500 random longer/adversarial pairs.
pairs = list(itertools.product(sequences[:len(parts)+1], repeat=2))
pairs += [(s, s) for s in sequences]
pairs += [(s, s[:1]) for s in sequences[len(parts)+1:]]
for _ in range(500):
    # Shared prefixes stress literal-vs-argument selection after multiple nodes.
    common = tuple(rng.choice(parts) for _ in range(rng.randrange(0, 5)))
    left = common + tuple(rng.choice(parts) for _ in range(rng.randrange(0, 5)))
    right = common + tuple(rng.choice(parts) for _ in range(rng.randrange(0, 5)))
    pairs.append((left, right))
calls = [()] + sequences[1:40] + [((parts[0]), parts[5]), ((parts[6]), parts[10]), ((parts[5]), parts[9]), ((parts[0]), parts[10])]
calls += [tuple(rng.choice(parts) for _ in range(rng.randrange(0, 8))) for _ in range(90)]

def part(p, ns=None):
    if ns is None:
        if p[0] == 'W':
            return 'Part::Word(' + literal(p[1]) + '.into())'
        only = 'None' if p[3] is None else 'Some(' + literal(p[3]) + '.into())'
        return f'Part::Arg{{name:{literal(p[1])}.into(),kind:{literal(p[2])},only:{only}}}'
    e = f'proof.{ns}.Part'
    if p[0] == 'W':
        return f'{e}.Word({literal(p[1], True)})'
    only = '.None' if p[3] is None else '.Some(' + literal(p[3], True) + ')'
    return f'{e}.Arg{{name:{literal(p[1], True)},kind:{literal(p[2], True)},only:{only}}}'

def sequence(s, ns=None):
    return '[' + ','.join(part(p, ns) for p in s) + ']'

def indices(s, blood=False):
    return '[' + ','.join(str(parts.index(p)) + ('u64' if blood else 'usize') for p in s) + ']'

# Exact Rust source. The small loops reuse a fixed pool rather than ask
# rustc to optimize thousands of individually unrolled allocations.
src = 'use std::collections::BTreeMap;\n' + records['ordering']['supporting_type_sources']['Part'] + '\n'
src += records['ordering']['supporting_type_sources']['Tried'] + '\n'
src += records['quoted']['source'] + '\n' + records['dispatch']['source'] + '\nimpl Tried{\n' + records['ordering']['source'] + '\n}\n'
src += """
fn dump(t:&Tried, result:Vec<usize>) {
    let output=result.iter().map(ToString::to_string).collect::<Vec<_>>().join(",");
    let snapshot=t.nodes.iter().map(|((p,n),v)|format!("{}:{}:{}",p,n.bytes().map(|b|format!("{b:02x}")).collect::<String>(),v)).collect::<Vec<_>>().join(";");
    println!("{output}|{snapshot}")
}
fn pick(pool:&[Part],ids:&[usize])->Vec<Part>{ids.iter().map(|i|pool[*i].clone()).collect()}
fn main(){
"""
src += 'let pool=' + sequence(parts) + ';\n'
src += 'let queries:&[&[usize]]=&[' + ','.join('&'+indices(q[0]) for q in queries) + '];\n'
src += 'for q in queries{println!("{}",has_quoted(&pick(&pool,q)));}\n'
src += 'let pairs:&[(&[usize],&[usize])]=&[' + ','.join('(&'+indices(l)+',&'+indices(r)+')' for l,r in pairs) + '];\n'
src += 'for (l,r) in pairs{println!("{}",exposed(&pick(&pool,l),&pick(&pool,r)));}\n'
src += 'let calls:&[&[usize]]=&[' + ','.join('&'+indices(q) for q in calls) + '];\n'
src += 'let mut tried=Tried::default(); for q in calls{let out=tried.order(&pick(&pool,q));dump(&tried,out);}\n'
src += '\n}\n'
(w / 'original.rs').write_text(src)
run([a.rustc.resolve(), '--edition=2024', '-O', w/'original.rs','-o', w/'oracle'])
oracle = run([w/'oracle']).stdout.splitlines()
assert len(oracle) == len(queries)+len(pairs)+len(calls)
it = iter(oracle)
assertions = []
receipt = {'quoted': [], 'dispatch': [], 'ordering': []}
helpers=[]
for mod in receipt:
    name='proof.'+mod+'.Part'
    helpers.append(f'fn pick_{mod}(pool:[{name}],ids:[u64])->Vec<{name}>{{let out:Vec<{name}>=[];for i in ids{{out.push(pool[i].clone())}};out}}')
for mod, symbol, cases in [('quoted','has_quoted',queries),('dispatch','exposed',pairs)]:
    rows = []
    for q in cases:
        result = next(it)
        assert result in ('true','false')
        rows.append('('+','.join(indices(s,True) for s in q)+','+result+')')
        receipt[mod].append({'args': q, 'rust_result': result == 'true'})
    args='Vec<(Vec<u64>,bool)>' if mod=='quoted' else 'Vec<(Vec<u64>,Vec<u64>,bool)>'
    check=(f'for (ids,want) in cases{{assert proof.{mod}.{symbol}(pick_{mod}(pool,ids))==want}}'
           if mod=='quoted' else f'for (l,r,want) in cases{{assert proof.{mod}.{symbol}(pick_{mod}(pool,l),pick_{mod}(pool,r))==want}}')
    for i in range(0,len(rows),100):
        assertions.append(f'test "{mod} exact batch {i}" {{let pool={sequence(parts,mod)};let cases:{args}=['+','.join(rows[i:i+100])+'];'+check+'}')
# Keep persistent map state and compare every key after every call with a tiny
# independent incremental expected map, not duplicated assertions.
rows = []
old_state = {}
for n,s in enumerate(calls):
    line = next(it)
    output, snapshot = line.split('|',1)
    order = [int(v) for v in output.split(',') if v]
    state = {}
    for entry in snapshot.split(';'):
        if not entry:
            continue
        parent,name,id_ = entry.split(':')
        state[int(parent),bytes.fromhex(name).decode()] = int(id_)
    additions=[]
    for (parent,name),value in state.items():
        if old_state.get((parent,name))!=value:
            additions.append(f'({parent}u64,{literal(name,True)},{value}u64)')
    assert old_state.keys()<=state.keys()
    rows.append('('+indices(s,True)+',['+','.join(f'{id_}u64' for id_ in order)+'],['+','.join(additions)+'])')
    receipt['ordering'].append({'args': [s], 'rust_result':order, 'rust_state_size':len(state),
                                'rust_state_sha256':hashlib.sha256(snapshot.encode()).hexdigest()})
    old_state=state
assert next(it,None) is None
assertions.append('test "stateful original BTreeMap insertion walk" {\n'
                  +'let tried=proof.ordering.Tried{nodes:std.BTreeMap.new<(u64,str),u64>()};'
                  +'let expected=std.BTreeMap.new<(u64,str),u64>();'
                  +f'let pool={sequence(parts,"ordering")};'
                  +'let cases:Vec<(Vec<u64>,Vec<u64>,Vec<(u64,str,u64)>)>=['+','.join(rows)+'];'
                  +"""
    for (ids,want,additions) in cases{
        assert proof.ordering.order(mut tried,pick_ordering(pool,ids))==want
        for (parent,name,value) in additions{expected.insert((parent,name.clone()),value)}
        assert tried.nodes.len()==expected.len()
        for key in expected.keys_cloned(){assert tried.nodes.get_cloned(key)==expected.get_cloned(key)}
    }
}
""")
(b/'main.blood').write_text('namespace proof\npub fn main() {}\n'+'\n'.join(helpers)+'\n'+'\n'.join(assertions)+'\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
checks = []
for cmd in (['--all-errors','check'],['test','--engine','vm'],['test','--engine','native']):
    outcome=run([a.blood.resolve(),*cmd],cwd=b)
    checks.append({'command':cmd,'stdout':outcome.stdout,'stderr':outcome.stderr})
    print(outcome.stdout.strip(),flush=True)
assert all((b/(k+'.blood')).read_text()==r['draft']['blood'] for k,r in records.items())
result={'scope':'Original command enum, exact original Rust functions, unchanged generated Blood and stateful oracle. Isolated development drafts; not production execution or declaration promotion.',
        'records': records, 'case_counts': {k:len(v) for k,v in receipt.items()}, 'compiled_rust_output_sha256':hashlib.sha256('\n'.join(oracle).encode()).hexdigest(),
        'checks':checks,'cases':receipt,'final_ordering_state_entries':len(old_state),'actual_blood_source_unchanged':True}
(w/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print('exact Rust-derived cases',result['case_counts'],flush=True)
