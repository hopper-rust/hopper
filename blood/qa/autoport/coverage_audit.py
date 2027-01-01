#!/usr/bin/env python3
"""Independent adversarial QA of whole-source coverage for two fixture grammar shapes.

The parser is the native tree-sitter Java AST adapter. This is a *test certificate*,
not a production admission oracle: the accepted templates are exactly the authored
fixture sources, and the independent JDK build and recorded JAR/source hashes bind
the proof. Real production admission must prove source/bytecode and target output
coverage itself, not trust caller-supplied certificate JSON or converter counters.
"""
import argparse,collections,hashlib,json,pathlib,subprocess,zipfile
from create_fixtures import GUARD,KEY,MIT,SOURCE_PATH
def digest(x):return hashlib.sha512(x).hexdigest()
def call(bin,payload):
    p=subprocess.run([str(bin)],input=json.dumps(payload),text=True,capture_output=True)
    if p.returncode: raise ValueError(p.stderr or 'process refusal')
    return json.loads(p.stdout)
def ast(parser, files):
    return call(parser,files)['files']
def rigor(file):
    raw=file['text'].encode();nodes=file['nodes'];visited=set();leaves=[];accounted=[]
    def walk(i,parent):
        assert i not in visited and 0<=i<len(nodes);visited.add(i)
        n=nodes[i];assert n['parent']==parent and not (n['error'] or n['missing'] or n['has_error'])
        assert 0<=n['start']<=n['end']<=len(raw)
        if parent is not None:
            q=nodes[parent];assert q['start']<=n['start']<=n['end']<=q['end']
        if not n['children']:leaves.append((n['start'],n['end']))
        # All nodes belong to a known template position and must match it exactly.
        chain=[];a=i
        while a is not None:
            chain.append(nodes[a]['kind']);a=nodes[a]['parent']
        if 'lambda_expression' in chain:role='callback-body'
        elif 'field_declaration' in chain:role='field-declaration'
        elif 'method_declaration' in chain:role='initializer-declaration'
        elif 'import_declaration' in chain:role='import'
        elif 'package_declaration' in chain:role='package'
        else:role='class-envelope'
        accounted.append({'id':i,'kind':n['kind'],'start':n['start'],'end':n['end'],'accounted_as':role})
        for child in n['children']:walk(child,i)
    walk(file['root'],None)
    assert visited==set(range(len(nodes))) and nodes[file['root']]['start']==0 and nodes[file['root']]['end']==len(raw)
    last=0
    for a,b in sorted(leaves):
        assert a>=last and raw[last:a].strip(b' \t\n\r\f')==b''
        last=b
    assert raw[last:].strip(b' \t\n\r\f')==b''
    # Exact token values and node/edge topology, excluding whitespace only.
    shape=[(n['kind'],n['field'],n['named'],n['extra'],tuple(n['children']),n['parent'],
            None if n['children'] else raw[n['start']:n['end']].decode()) for n in nodes]
    return shape,accounted
def payload(src):return [{'path':SOURCE_PATH,'text':src}]
def metadata_ok(root, manifest, source_bytes):
    jar=root/'original.jar';src=root/'source.zip'
    assert digest(jar.read_bytes())==manifest['jar_sha512']
    assert digest(src.read_bytes())==manifest['source_sha512']
    with zipfile.ZipFile(jar) as j,zipfile.ZipFile(src) as s:
        assert len(j.namelist())==len(set(j.namelist())) and len(s.namelist())==len(set(s.namelist()))
        assert set(j.namelist())=={'fabric.mod.json','LICENSE','demo/Main.class','META-INF/MANIFEST.MF'}
        assert set(s.namelist())=={'fixture-v1.0.0/LICENSE','fixture-v1.0.0/'+SOURCE_PATH,'fixture-v1.0.0/src/main/resources/fabric.mod.json'}
        assert digest(j.read('demo/Main.class'))==manifest['class_sha512']
        assert j.read('LICENSE')==s.read('fixture-v1.0.0/LICENSE')==MIT.encode()
        assert s.read('fixture-v1.0.0/'+SOURCE_PATH)==source_bytes
        assert s.read('fixture-v1.0.0/src/main/resources/fabric.mod.json')==j.read('fabric.mod.json')
        meta=json.loads(j.read('fabric.mod.json'))
        assert meta['license']=='MIT' and meta['id']=='autoport_fixture' and meta['entrypoints']=={'client':['demo.Main']} and meta['environment']=='client'
        assert meta['depends']=={'fabricloader':'>=0.18.0','minecraft':'>=26.3','fabric-api':'*'}
        return {'jar_entries':j.namelist(),'source_entries':s.namelist(),'dependencies':meta['depends']}
def count_clean(r):
    return r['converted']==r['statements'] and r['statements']>0 and r['kept']==0 and not r['warnings'] and not r['classes']['left'] and not any('TODO' in line for blocks in r['hooks'].values() for b in blocks for line in b['lines'])
def main():
    p=argparse.ArgumentParser();p.add_argument('--parser',required=True,type=pathlib.Path);p.add_argument('--converter',required=True,type=pathlib.Path);p.add_argument('--fixtures',required=True,type=pathlib.Path);p.add_argument('--out',required=True,type=pathlib.Path);a=p.parse_args()
    templates={};certificates=[]
    for name,expected in [('guard',GUARD),('key',KEY)]:
        root=a.fixtures/name;man=json.loads((root/'manifest.json').read_text());source=(root/'src/demo/Main.java').read_text()
        assert source==expected and digest(source.encode())==man['java_source_sha512']
        f=ast(a.parser,payload(source));assert len(f)==1 and f[0]['path']==SOURCE_PATH
        templates[name],ids=rigor(f[0]);inv=metadata_ok(root,man,source.encode())
        report=call(a.converter,payload(source));assert count_clean(report) and set(report['hooks'])=={'client_tick_post'} and not report['sunrise']
        certificates.append({'name':name,'all_ast_nodes_accounted':len(ids),'node_role_counts':dict(collections.Counter(x['accounted_as'] for x in ids)),**inv,
            'jar_sha512':man['jar_sha512'],'source_archive_sha512':man['source_sha512'],'source_text_sha512':man['java_source_sha512'],'nodes':ids,
            'converter':{'statements':report['statements'],'converted':report['converted'],'complete':report['complete'],'horizon':report['hooks'],'sunrise_override':report['sunrise']}})
    bad={
        'unused_import':payload(GUARD.replace('import net.minecraft.network.chat.Component;', 'import net.minecraft.network.chat.Component;\nimport java.util.UUID;')),
        'extra_annotation':payload(GUARD.replace('public final class Main','@Deprecated\npublic final class Main')),
        'additional_method':payload(GUARD.replace('    @Override','    public void extra() { System.out.println("unported"); }\n    @Override')),
        'static_initializer':payload(GUARD.replace('    @Override','    static { System.out.println("unported"); }\n    @Override')),
        'instance_initializer':payload(GUARD.replace('    @Override','    { System.out.println("unported"); }\n    @Override')),
        'extra_field':payload(GUARD.replace('    @Override','    private int count=7;\n    @Override')),
        'constructor':payload(GUARD.replace('    @Override','    public Main() { System.out.println("unported"); }\n    @Override')),
        'initializer_side_effect':payload(GUARD.replace('        ClientTickEvents.END_CLIENT_TICK','        System.out.println("unported");\n        ClientTickEvents.END_CLIENT_TICK')),
        'initializer_after_registration':payload(GUARD.replace('        });','        });\n        System.out.println("unported");')),
        'extra_type':payload(GUARD+'class Hidden { static { System.out.println("unported"); } }\n'),
        'nested_type':payload(GUARD.replace('    @Override','    static class Hidden { private static int x=7; }\n    @Override')),
        'extra_source_file':payload(GUARD)+[{'path':'src/main/java/demo/Hidden.java','text':'package demo; class Hidden { static { System.out.println("unported"); } }'}],
        'unmapped_callback_effect':payload(GUARD.replace('            client.player.sendSystemMessage','            System.out.println("unported");\n            client.player.sendSystemMessage')),
        'overflow_expression':payload(GUARD.replace('            client.player.sendSystemMessage(Component.literal("Autoport fixture"));','            int n=2147483647; n++;\n            if (n < 0) client.player.sendSystemMessage(Component.literal("wrapped"));')),
        'unreviewed_static_import':payload(GUARD.replace('import net.minecraft.network.chat.Component;','import net.minecraft.network.chat.Component;\nimport static java.lang.System.out;')),
        'unreviewed_extra_key_init':payload(KEY.replace('        KeyBindingHelper.registerKeyBinding(OPEN);','        KeyBindingHelper.registerKeyBinding(OPEN);\n        KeyBindingHelper.registerKeyBinding(OPEN);')),
        'extra_interface':payload(GUARD.replace('implements ClientModInitializer','implements ClientModInitializer, Runnable').replace('    @Override','    public void run() {}\n    @Override')),
        'wrong_import_owner':payload(GUARD.replace('net.minecraft.network.chat.Component','other.Component')),
        'malformed_tree':payload(GUARD.replace('public void onInitializeClient() {','public void onInitializeClient( {')),
    }
    rejected=[]
    for name,files in bad.items():
        accepted=False;reason='unaccounted source shape'
        try:
            fs=ast(a.parser,files)
            if len(fs)==1:
                shape,ids=rigor(fs[0]);accepted=shape in templates.values()
            else:reason='extra Java compilation units'
        except (ValueError,AssertionError,KeyError):reason='invalid AST or parse refusal'
        assert not accepted,name
        row={'name':name,'admitted':False,'reason':reason}
        try:
            r=call(a.converter,files)
            row.update(converter_looks_clean=count_clean(r),statements=r['statements'],converted=r['converted'],kept=r['kept'],warnings=r['warnings'],classes=r['classes'],hooks=r['hooks'])
        except ValueError as e:row['converter_refused']=str(e)
        rejected.append(row)
    result={'scope':'exact authored synthetic Java fixture AST templates and verified artifact inventory; not production acceptance and not an exhaustive proof of the Java language',
            'all_ast_file_ids_accounted':True,'fixtures':certificates,'refused':rejected,'false_clean_counter_examples':sum(bool(x.get('converter_looks_clean')) for x in rejected)}
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'accepted_fixtures':[(x['name'],x['all_ast_nodes_accounted'])for x in certificates],'adversarial_rejected':len(rejected),'false_clean_counter_examples':result['false_clean_counter_examples']},indent=2))
if __name__=='__main__':main()
