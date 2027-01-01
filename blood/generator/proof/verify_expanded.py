#!/usr/bin/env python3
"""Actual native exporter expanded fixture -> Blood generator -> official Horizon reference checker."""
import argparse,hashlib,json,subprocess,tempfile,zipfile,tomllib
from pathlib import Path
from create_mixed_fixture import write_jar,js
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
PIN='3c2a1fe603b94e2752985245061be87a1a565e52a8f511487732099ebeda85029997154a1ab08febc4f92ae951c803e4e2485efc8435ae779369704755d0f149'
ORIGINAL='60724c4f7d68ed882aab86a2dddc9ebed928c8995cae43c4c23931097588aab0'
REMOTE='b3e3f70b47db17db2011c6cf5c689bb59a5ae7c75317283c6933c859f6a87303'
def sha(p,kind='sha256'):return hashlib.new(kind,p.read_bytes()).hexdigest()
def readzip(p):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        return {k:z.read(k) for k in z.namelist() if not k.endswith('/')}
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--generator',required=True,type=Path);ap.add_argument('--admission',required=True,type=Path);ap.add_argument('--hopper-source',required=True,type=Path);ap.add_argument('--jar',required=True,type=Path);ap.add_argument('--analysis',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);a=ap.parse_args();assert sha(a.jar,'sha512')==PIN
    gen=a.generator.resolve();adm=a.admission.resolve();original=readzip(a.jar);export=readzip(a.analysis);idx=json.loads(export['index.json']);report=json.loads(export['report.json']);scan=report['checked']['report']['scan'];url='https://modrinth.com/mod/'+report['checked']['slug'];assert idx['resource_selection']=={'take':None,'left':[]} and '26.4.1' in report['checked']['games']
    with tempfile.TemporaryDirectory(prefix='expanded-mapped-proof-') as td:
        work=Path(td)
        template=(ROOT/'source/qa/rust_reference.rs.in').read_text()
        for name,pin in [('original',ORIGINAL),('remote',REMOTE)]:
            p=a.hopper_source.resolve()/'core/src'/f'{name}.rs';assert sha(p)==pin;template=template.replace('"'+name.upper()+'_RS"',json.dumps(str(p)))
        (work/'ref.rs').write_text(template);reference=work/'reference';subprocess.run(['rustc','--edition=2024','-Awarnings','-O',work/'ref.rs','-o',reference],check=True)
        raw=subprocess.check_output([reference,'original','horizon',idx['build_date'],'false',scan['mod_id'],scan['version'],PIN,*original],text=True)
        assert raw.split('MANIFEST:\n',1)[1].split('\n#ENDMANIFEST',1)[0].encode()==export['original-jar.toml']
        assert raw.split('README:\n',1)[1].split('\n#ENDREADME',1)[0].encode()==export['original-files.md']
        def cli(exp,jar,digest,name):return subprocess.run([gen,'export-port',exp,jar,digest,url,work/name],capture_output=True,text=True)
        p=cli(a.analysis.resolve(),a.jar.resolve(),PIN,'expanded');assert p.returncode==0,p.stdout+p.stderr
        out=work/'expanded.hmod';contents=readzip(out);res={k:v for k,v in original.items() if k.startswith(('assets/','data/'))};assert res=={k:v for k,v in contents.items() if k.startswith(('assets/','data/'))} and len(res)==24
        assert contents['LICENSE.txt']==original['LICENSE'] and original['fabric.mod.json'] in contents['NOTICE-Port.txt']
        adm_result=subprocess.check_output([adm,out],text=True).strip().replace(str(out),out.name);assert 'errors=0' in adm_result and 'warnings=0' in adm_result
        types=sorted({json.loads(v)['type'] for k,v in res.items() if '/recipe/' in k});assert len(types)==9
        result={'source_sha512':PIN,'resources_byte_exact':24,'recipe_types':types,'hmod_sha256':sha(out),'admission':adm_result,'original_mit_exact':True,'original_rust_manifest_and_readme_exact':True,'actual_native_exporter_loopback':True,'negative_cases':[]}
        def starter(case,modified):
            jar=work/(case+'.jar');write_jar(jar,modified);digest=sha(jar,'sha512');manifest=dict(idx,sha512=digest,resources=[{'path':k,'size':len(v)} for k,v in modified.items() if k.startswith(('assets/','data/'))]);entries={'index.json':js(manifest),'report.json':js(report),'README.txt':b'Synthetic consumer mutation','licenses/jar/LICENSE':modified['LICENSE']};entries.update({'resources/'+k:v for k,v in modified.items() if k.startswith(('assets/','data/'))});exp=work/(case+'.analysis.zip')
            with zipfile.ZipFile(exp,'x') as z:
                for k,v in entries.items():z.writestr(k,v)
            p=cli(exp,jar,digest,case);assert p.returncode==0,p.stdout+p.stderr
            assert (work/(case+'.starter.zip')).is_file() and not (work/(case+'.hmod')).exists()
            notes=readzip(work/(case+'.starter.zip'));assert 'expanded_demo/PORTING.md' in notes and not any('/assets/' in k or '/data/' in k for k in notes)
            result['negative_cases'].append({'case':case,'starter_only':True,'reason':p.stdout.splitlines()[0]})
        pre='data/expanded_demo/';asset='assets/expanded_demo/'
        starter('tag_cycle',{**original,pre+'tags/item/materials.json':js({'values':['#expanded_demo:nested']})})
        starter('replace_shared_tag',{**original,'data/minecraft/tags/block/mineable/pickaxe.json':js({'replace':True,'values':['expanded_demo:glowstone_sample']})})
        starter('unknown_tag_id',{**original,pre+'tags/item/materials.json':js({'values':['unregistered:no_item']})})
        missing=dict(original);del missing[asset+'blockstates/glowstone_sample.json'];starter('missing_blockstate',missing)
        missing=dict(original);del missing[pre+'loot_table/blocks/glowstone_sample.json'];starter('missing_block_loot',missing)
        starter('unmapped_custom_template',{**original,pre+'horizon/item/token.json':js({'template':'minecraft:spawn_egg'})})
        starter('invalid_cookingtime',{**original,pre+'recipe/smelting.json':js({'type':'minecraft:smelting','ingredient':'minecraft:iron_ingot','result':{'id':'expanded_demo:token'},'cookingtime':0})})
        starter('custom_stack_count',{**original,pre+'recipe/smelting.json':js({'type':'minecraft:smelting','ingredient':'minecraft:iron_ingot','result':{'id':'expanded_demo:token','count':17}})})
        starter('unresolved_block_texture',{**original,asset+'models/block/glowstone_sample.json':js({'parent':'minecraft:block/cube_all','textures':{'all':'expanded_demo:block/missing'}})})
        starter('unsupported_blockstate_variants',{**original,asset+'blockstates/glowstone_sample.json':js({'variants':{'axis=x':{'model':'expanded_demo:block/glowstone_sample'}}})})
    a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
