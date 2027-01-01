#!/usr/bin/env python3
"""Verify actual analysis exports -> Blood generator -> official Rust content admission.
Original Rust comparison is its external-JAR resource recommendation, not equivalent packaging.
"""
import argparse,hashlib,json,subprocess,tempfile,zipfile,tomllib
from pathlib import Path
from create_mixed_fixture import fixture,write_jar,js
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
MIXED='e5434e395f6e3952e343733557770171cd11ca1cf6f3448414da7a816abb81b9373ea5253b588689eb0dc70ef63d20bb16ab09d067f648d5d761804fe23d8053'
CRAFT='1c42ff7e69cfa7b589b0a5bb6a0591cb2e94929fb40d6bc5b250b23bb03a73a3b12a2161b88e06102cb671359a739a5b4b5e54953fe7c78a497904896e68e2f3'
PIN_ORIGINAL='60724c4f7d68ed882aab86a2dddc9ebed928c8995cae43c4c23931097588aab0'
PIN_REMOTE='b3e3f70b47db17db2011c6cf5c689bb59a5ae7c75317283c6933c859f6a87303'
def readzip(p):
    with zipfile.ZipFile(p) as z:
        assert z.testzip() is None
        return {n:z.read(n) for n in z.namelist() if not n.endswith('/')}
def writezip(p,entries):
    with zipfile.ZipFile(p,'x') as z:
        for n,b in entries.items():z.writestr(n,b)
def sha512(p):return hashlib.sha512(p.read_bytes()).hexdigest()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--generator',required=True,type=Path);ap.add_argument('--admission',required=True,type=Path);ap.add_argument('--hopper-source',required=True,type=Path);ap.add_argument('--mixed-jar',required=True,type=Path);ap.add_argument('--mixed-export',required=True,type=Path);ap.add_argument('--craftable-jar',required=True,type=Path);ap.add_argument('--craftable-export',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);args=ap.parse_args()
    result={'actual_exports':[],'negative_consumer_fixtures':[],'tampering':[]}
    generator=args.generator.resolve();admission=args.admission.resolve()
    with tempfile.TemporaryDirectory(prefix='verified-export-port-') as td:
        work=Path(td)
        template=(ROOT/'source/qa/rust_reference.rs.in').read_text()
        for name,pin in [('original',PIN_ORIGINAL),('remote',PIN_REMOTE)]:
            p=args.hopper_source.resolve()/'core/src'/f'{name}.rs';assert digest(p)==pin
            template=template.replace('"'+name.upper()+'_RS"',json.dumps(str(p)))
        (work/'reference.rs').write_text(template);reference=work/'reference'
        subprocess.run(['rustc','--edition=2024','-Awarnings','-O',work/'reference.rs','-o',reference],check=True)
        def cli(export,jar,sha,url,stem):
            return subprocess.run([generator,'export-port',export,jar,sha,url,work/stem],capture_output=True,text=True)
        for name,jar,export,expected,slug,count in [('mixed',args.mixed_jar,args.mixed_export,MIXED,'data',5),('craftable',args.craftable_jar,args.craftable_export,CRAFT,'craftable-items-mod',125)]:
            assert sha512(jar)==expected
            original=readzip(jar);ex=readzip(export);idx=json.loads(ex['index.json']);report=json.loads(ex['report.json']);scan=report['checked']['report']['scan']
            assert idx['resource_selection']=={'take':None,'left':[]} and report['checked']['slug']==slug and '26.4.1' in report['checked']['games']
            raw=subprocess.check_output([reference,'original','horizon',idx['build_date'],'false',scan['mod_id'],scan['version'],expected,*original],text=True)
            assert raw.split('MANIFEST:\n',1)[1].split('\n#ENDMANIFEST',1)[0].encode()==ex['original-jar.toml']
            assert raw.split('README:\n',1)[1].split('\n#ENDREADME',1)[0].encode()==ex['original-files.md']
            p=cli(export.resolve(),jar.resolve(),expected,'https://modrinth.com/mod/'+slug,name);assert p.returncode==0,p.stdout+p.stderr
            out=work/(name+'.hmod');assert out.is_file() and not (work/(name+'.starter.zip')).exists()
            official=subprocess.check_output([admission,out],text=True).strip().replace(str(out),out.name);contents=readzip(out)
            res={k:v for k,v in original.items() if k.startswith(('assets/','data/'))};assert len(res)==count
            assert res=={k:v for k,v in contents.items() if k.startswith(('assets/','data/'))}
            assert contents['LICENSE.txt']==original.get('LICENSE.txt',original.get('LICENSE'))
            assert original['fabric.mod.json'] in contents['NOTICE-Port.txt']
            m=tomllib.loads(contents['horizon-mod.toml'].decode());assert m['version']==scan['version']
            repeat=cli(export.resolve(),jar.resolve(),expected,'https://modrinth.com/mod/'+slug,name);assert repeat.returncode!=0
            result['actual_exports'].append({'case':name,'resource_count':count,'byte_exact':True,'original_mit_exact':True,'original_metadata_attribution_preserved':True,'original_rust_manifest_and_readme_exact':True,'source_sha512':expected,'hmod_sha256':digest(out),'manifest_version':m['version'],'authors':m['authors'],'admission':official,'no_overwrite':True})
        mixed=readzip(args.mixed_export);base=readzip(args.mixed_jar);url='https://modrinth.com/mod/data';jar=args.mixed_jar.resolve()
        def refused(case,modified,sha=MIXED,source=url):
            path=work/(case+'.zip');writezip(path,modified);p=cli(path,jar,sha,source,case)
            assert p.returncode!=0,p.stdout+p.stderr
            assert not (work/(case+'.hmod')).exists() and not (work/(case+'.starter.zip')).exists()
            result['tampering'].append({'case':case,'refused_no_artifact':True})
        resource='resources/assets/mixed_demo/lang/en_us.json'
        refused('altered_resource',{**mixed,resource:b'{"item.minecraft.apple":"Changed"}'})
        drop=dict(mixed);del drop[resource];idx=json.loads(drop['index.json']);idx['resources']=[x for x in idx['resources'] if 'resources/'+x['path']!=resource];drop['index.json']=js(idx);refused('omitted_selected_resource',drop)
        refused('undeclared_extra',{**mixed,'undeclared.txt':b'extra'})
        refused('altered_notice',{**mixed,'licenses/jar/LICENSE':b'changed'})
        refused('wrong_digest',mixed,'00'*64)
        refused('wrong_url',mixed,MIXED,'https://modrinth.com/mod/not-data')
        refused('file_directory_collision',{**mixed,'resources/assets':b'collision'})
        refused('traversal',{**mixed,'resources/../escaped.txt':b'bad'})
        wrong=dict(mixed);rep=json.loads(wrong['report.json']);rep['evidence']['sha512_verified']=False;wrong['report.json']=js(rep);refused('unverified_report',wrong)
        # Consumer-only adversarial fixtures; they deliberately do not claim to be real producer output.
        def starter(case,entries,game='26.4.1',code=False):
            j=work/(case+'.jar');write_jar(j,entries);sha=sha512(j)
            idx=json.loads(mixed['index.json']);idx.update(sha512=sha,resources=[{'path':n,'size':len(b)} for n,b in entries.items() if n.startswith(('data/','assets/'))])
            report=json.loads(mixed['report.json']);report['checked']['games']=[game]
            if code:report['checked']['report']['scan'].update(classes=1,only_files=False,unknown=[{'name':'SyntheticMissingSDKMethod'}])
            ex={'index.json':js(idx),'report.json':js(report),'README.txt':b'Synthetic consumer-only negative fixture.','licenses/jar/LICENSE':entries['LICENSE']}
            ex.update({'resources/'+n:b for n,b in entries.items() if n.startswith(('assets/','data/'))})
            z=work/(case+'.analysis.zip');writezip(z,ex);p=cli(z,j,sha,url,case);assert p.returncode==0,p.stdout+p.stderr
            out=work/(case+'.starter.zip');assert out.is_file() and not (work/(case+'.hmod')).exists();f=readzip(out);notes=f['mixed_demo/PORTING.md'].decode();assert 'INCOMPLETE' in notes and not any('/assets/' in n or '/data/' in n for n in f)
            if code:assert 'SyntheticMissingSDKMethod' in notes
            result['negative_consumer_fixtures'].append({'case':case,'starter_only':True,'reason':p.stdout.splitlines()[0]})
        starter('invalid_model_reference',{**base,'assets/mixed_demo/models/item/apple.json':js({'parent':'minecraft:item/generated','textures':{'layer0':'mixed_demo:item/missing'}})})
        starter('unknown_function',{**base,'data/mixed_demo/function/example.mcfunction':b'say omitted behavior is forbidden'})
        starter('invalid_png',{**base,'assets/mixed_demo/textures/item/apple.png':b'invalid PNG'})
        starter('animated_or_trailing_png',{**base,'assets/mixed_demo/textures/item/apple.png':base['assets/mixed_demo/textures/item/apple.png']+b'trailing'})
        starter('wrong_resource_format',{**base,'pack.mcmeta':js({'pack':{'min_format':129,'max_format':129,'description':'wrong format'}})})
        starter('wrong_published_game',base,game='26.3')
        meta=json.loads(base['fabric.mod.json']);meta['entrypoints']={'main':['demo.Main']}
        starter('java_requires_missing_api',{**base,'fabric.mod.json':js(meta),'demo/Main.class':b'synthetic class marker'},code=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
