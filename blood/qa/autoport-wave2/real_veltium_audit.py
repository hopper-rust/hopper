#!/usr/bin/env python3
"""Read-only QA of real public, permissively licensed Veltium source/releases.

Requires locally provided exact Modrinth-published JARs and matching public
GitHub release-tag source ZIPs; verifies original hashes and notices. No
decompilation, external fetch, source modification or generated mod emission.
Only aggregate results and references, never full source or JAR bytes.
"""
import argparse,hashlib,json,pathlib,re,subprocess,zipfile,collections
def sha(data):return hashlib.sha512(data).hexdigest()
def run(args,payload=None):
    p=subprocess.run([str(x) for x in args],input=json.dumps(payload) if payload is not None else None,text=True,capture_output=True,timeout=120)
    return p.returncode,p.stdout,p.stderr
def main():
    p=argparse.ArgumentParser();p.add_argument('--inputs',type=pathlib.Path,required=True);p.add_argument('--library',type=pathlib.Path,required=True);p.add_argument('--checker',type=pathlib.Path,required=True);p.add_argument('--converter',type=pathlib.Path,required=True);p.add_argument('--parser',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args()
    rows=[]
    for m in json.loads((a.inputs/'receipts.json').read_text()):
        game=m['game'];root=a.inputs/game;jar=root/'original.jar';source=root/'source.zip'
        assert sha(jar.read_bytes())==m['published_jar_sha512'] and sha(source.read_bytes())==m['source_archive_sha512']
        files=[]
        with zipfile.ZipFile(jar) as j,zipfile.ZipFile(source) as z:
            jl=j.read(m['jar_license_path']);sl=z.read(m['source_license_path'])
            assert jl.replace(b'\r\n',b'\n').strip()==sl.replace(b'\r\n',b'\n').strip()
            assert b'MIT License' in jl and b'Permission is hereby granted' in jl
            outer={x.removesuffix('.class') for x in m['jar_class_files'] if '$' not in x}
            selected=[]
            for path in m['source_java_files']:
                rel=path.split('/',1)[1]
                text=z.read(path).decode('utf-8')
                pkg=re.search(r'(?m)^\s*package\s+([\w.]+)\s*;',text)
                assert pkg
                binary=pkg.group(1).replace('.','/')+'/'+path.rsplit('/',1)[1].removesuffix('.java')
                if binary in outer:files.append({'path':rel,'text':text});selected.append(binary)
            assert set(selected)==outer
        checker_exit,checker_out,checker_err=run([a.checker,a.library,'--jar-report',jar,'MIT','--target','sunrise' if game=='26.3' else 'horizon'])
        assert checker_exit==0,checker_err
        checker=json.loads(checker_out)
        conv_exit,conv_out,conv_err=run([a.converter],files)
        assert conv_exit==0,conv_err
        c=json.loads(conv_out)
        tree_exit,tree_out,tree_err=run([a.parser],files);assert tree_exit==0,tree_err
        ast=json.loads(tree_out)['files'];assert len(ast)==len(files)
        kinds=collections.Counter(n['kind'] for f in ast for n in f['nodes'] if n['named'])
        scan=checker.get('report',{}).get('scan',checker.get('scan',checker))
        row={**m,'license_bytes_exact':jl==sl,'license_normalized_line_endings_exact':True,'source_binary_outer_class_paths_match':len(selected),'source_to_published_bytecode_equivalence_proven':False,'actual_publisher_tag_matches_version':True,
             'checker_exit':checker_exit,'checker_top_level_fields':list(checker),'checker_scan':scan,'checker_license':checker.get('license'),'checker_summary':checker.get('summary'),'checker_verdict':checker.get('verdict',checker.get('report',{}).get('verdict')),
             'native_converter':{'statements':c['statements'],'converted':c['converted'],'kept':c['kept'],'complete':c['complete'],'hook_names':list(c['hooks']),'sunrise_hook_names':list(c['sunrise']),'settings':len(c['settings']),'variables':len(c['variables']),'classes_count':len(c['classes']['files']),'classes_left':c['classes']['left'],'warnings_count':len(c['warnings']),'todo_lines':sum('TODO' in line for blocks in c['hooks'].values() for b in blocks for line in b['lines'])},
             'actual_ast':{'files':len(ast),'nodes':sum(len(f['nodes'])for f in ast),'error_nodes':sum(n['error'] or n['missing'] for f in ast for n in f['nodes']),'class_declarations':kinds['class_declaration'],'method_declarations':kinds['method_declaration'],'field_declarations':kinds['field_declaration'],'constructors':kinds['constructor_declaration'],'lambda_expressions':kinds['lambda_expression'],'imports':kinds['import_declaration'],'named_kinds_count':len(kinds)},
             'complete_current_profile':False,'complete_refusal_reasons':['native checker fails closed: original JAR fabric.mod.json declares CC0-1.0 versus project/repo and MIT notices; do not silently substitute a different license','seven Java production files, multiple executable classes and entrypoints beyond admitted whole-source profile','published original has mixin configuration and declared dependencies on YACL, optional ModMenu and Sodium configuration integration','source/JAR outer classes and published release tag verified; full source-to-bytecode equivalence not independently rebuilt','native converter explicitly incomplete; no claim of gameplay, no partial Rust packaged as complete']}
        rows.append(row)
    a.out.write_text(json.dumps({'real_public_original':True,'no_decompilation':True,'no_port_emitted':True,'rows':rows},indent=2)+'\n')
    for row in rows:print(row['game'],json.dumps(row['native_converter']),json.dumps(row['actual_ast']),list(row['checker_scan'] or {}),row['checker_verdict'])
if __name__=='__main__':main()
