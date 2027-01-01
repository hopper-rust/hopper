#!/usr/bin/env python3
"""Original Rust converter + generate vs old/new generator raw Java requests."""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import struct
import subprocess
import tempfile
import zipfile


def build_oracle(root,work,cargo):
    d=work/'original';(d/'src').mkdir(parents=True)
    shutil.copyfile(root/'Cargo.lock', d/'Cargo.lock')
    shutil.copyfile(pathlib.Path(__file__).with_name('native_upstream_source_oracle.rs'),d/'src/main.rs')
    (d/'Cargo.toml').write_text('[package]\nname="native-upstream-source-oracle"\nversion="0.1.0"\nedition="2024"\n[dependencies]\nhopper-core={path='+json.dumps(str(root/'core'))+',features=["convert"]}\nserde_json="1"\n')
    env=os.environ.copy(); target=pathlib.Path(env.get('CARGO_TARGET_DIR',d/'target')).absolute(); env['CARGO_TARGET_DIR']=str(target)
    subprocess.run([cargo,'build','--quiet','--manifest-path',d/'Cargo.toml'],check=True,env=env)
    return target/'debug/native-upstream-source-oracle'


def class_stub(name,hook=False):
    # Synthetic scanner-only constant pool, not runnable Java class.
    u2=lambda n:struct.pack(">H",n)
    utf=lambda s:b'\1'+u2(len(s.encode()))+s.encode()
    cp=utf(name)+b'\7'+u2(1)
    if hook:
        cp+=utf("net/fabricmc/fabric/api/client/event/lifecycle/v1/ClientTickEvents")+b'\7'+u2(3)+utf("END_CLIENT_TICK")+utf("()V")+b'\x0c'+u2(5)+u2(6)+b'\x0a'+u2(4)+u2(7)
    return bytes.fromhex('cafebabe00000041')+u2(9 if hook else 3)+cp+bytes.fromhex('0021000200000000000000000000')


def jar(path, classname, license='MIT', closed=False, hook=False):
    with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('fabric.mod.json',json.dumps({'schemaVersion':1,'id':'fixture_'+classname.lower(),'name':'Native source '+classname,'version':'1.0.0','environment':'client','license':license}))
        z.writestr('demo/'+classname+'.class',class_stub('demo/'+classname,hook))
        z.writestr('LICENSE','All rights reserved. No copying.' if closed else 'MIT synthetic fixture notice')


def members(path):
    with zipfile.ZipFile(path) as z:
        assert not z.testzip()
        return {i.filename:z.read(i) for i in z.infolist()}


def compare(expected,actual):
    return sorted(n for n in expected.keys()|actual.keys() if expected.get(n)!=actual.get(n))


def hash_bytes(b):return hashlib.sha256(b).hexdigest()


def meter_runtime(work, rustc, expected, actual):
    results=[]
    for label, module in (('original',expected),('native',actual)):
        d=work/label;d.mkdir()
        (d/'meter.rs').write_bytes(module)
        (d/'main.rs').write_text("""mod meter;
fn main() {
 for base in -20..=20 {
  for x in -10..=10 {
   let mut m=meter::Meter::new(base);
   println!("{} {} {} {} {} {} {} {}",base,x,m.advance(x),m.label(),m.total(x),m.calc(x),meter::Meter::twice(x),meter::Meter::sum(x));
   println!("{}",meter::Meter::sum2(x));
  }
 }
}
""")
        subprocess.run([rustc,'--edition=2024',d/'main.rs','-o',d/'meter'],check=True,capture_output=True,text=True)
        results.append(subprocess.check_output([d/'meter']))
    assert results[0]==results[1]
    return {'inputs':41*21,'stdout_sha256':hash_bytes(results[0]),'exact':True}



def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('repo','old','new','out'):p.add_argument('--'+k,required=True,type=pathlib.Path)
    p.add_argument('--cargo',default=os.environ.get('CARGO','cargo'));p.add_argument('--rustc',default=os.environ.get('RUSTC','rustc'));a=p.parse_args()
    root=a.repo.resolve();old=a.old.resolve();new=a.new.resolve()
    receipt=json.loads((root/'blood/reports/hybrid-classes-wave3-native-default-differential.json').read_text())
    fixtures={n:v['request'] for n,v in receipt['cases'].items()}
    fixtures['Main']=[{'path':'Main.java','text':'package demo; import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents; import net.minecraft.network.chat.Component; class Main {void init(){ClientTickEvents.END_CLIENT_TICK.register(c->{c.player.sendSystemMessage(Component.literal("Literal bridge"));});}}'}]
    rows=[];guards=[]
    with tempfile.TemporaryDirectory(prefix='hopper-native-generator-proof-') as tmp:
        work=pathlib.Path(tmp);oracle=build_oracle(root,work,a.cargo)
        for target in ('horizon','sunrise'):
            for name,files in fixtures.items():
                key=target+'-'+name; j=work/(key+'.jar');jar(j,name,hook=name=='Main')
                q={'target':target,'build':'newest','title':'Synthetic fixture','url':'','license':'MIT','converted_from':'https://example.test/synthetic','source_code':'https://example.test/synthetic','source_game':'26.4.1','java_files':files}
                r=work/(key+'.json');r.write_text(json.dumps(q))
                outputs={n:work/(key+'-'+n+'.zip') for n in ('original','old','new')}
                subprocess.run([oracle,root/'library',r,j,outputs['original']],check=True)
                before,after=[subprocess.run([exe,'upstream-project',root/'library',root/'core/data',r,j,outputs[mode]],capture_output=True,text=True,check=True) for exe,mode in [(old,'old'),(new,'new')]]
                ref,b,c=[members(outputs[k]) for k in ('original','old','new')]
                old_diffs=compare(ref,b);new_diffs=compare(ref,c)
                assert not any(n.endswith(('.hmod','.smod','.wasm','.class','.dll','.so')) for n in c)
                assert any(n.endswith('/LICENSE') and v==b'MIT synthetic fixture notice' for n,v in c.items())
                row={'target':target,'fixture':name,'members':len(ref),'old_differences':old_diffs,'new_differences':new_diffs,'old_exact':not old_diffs,'new_exact':not new_diffs,
                     'source_sha256':hash_bytes(json.dumps(files,sort_keys=True).encode())}
                if name=='Meter':
                    class_path=next(n for n in ref if n.endswith('/meter.rs'))
                    run_dir=work/(key+'-runtime');run_dir.mkdir()
                    row['generated_class_runtime']=meter_runtime(run_dir,a.rustc,ref[class_path],c[class_path])
                rows.append(row)
                print(key,old_diffs,'->',new_diffs,flush=True)
            # Typed-only/no-source regression is checked independently from raw path.
            j=work/(target+'-none.jar');jar(j,'None')
            q={'target':target,'build':'newest','title':'Synthetic fixture','url':'','license':'MIT','unconverted':'No source supplied','java_files':None}
            r=work/(target+'-none.json');r.write_text(json.dumps(q))
            outs={n:work/(target+'-none-'+n+'.zip') for n in ('original','old','new')}
            subprocess.run([oracle,root/'library',r,j,outs['original']],check=True)
            for k,exe in [('old',old),('new',new)]:
                subprocess.run([exe,'upstream-project',root/'library',root/'core/data',r,j,outs[k]],capture_output=True,check=True)
            ref=members(outs['original']);b=members(outs['old']);c=members(outs['new'])
            assert ref==b==c
            rows.append({'target':target,'fixture':'no-source','members':len(ref),'old_differences':[],'new_differences':[],'old_exact':True,'new_exact':True})
            q.update(converted={},converted_from='https://example.test/synthetic',unconverted=None)
            r=work/(target+'-typed.json');r.write_text(json.dumps(q))
            outs={n:work/(target+'-typed-'+n+'.zip') for n in ('original','old','new')}
            subprocess.run([oracle,root/'library',r,j,outs['original']],check=True)
            for k,exe in [('old',old),('new',new)]:
                subprocess.run([exe,'upstream-project',root/'library',root/'core/data',r,j,outs[k]],capture_output=True,check=True)
            ref=members(outs['original']);b=members(outs['old']);c=members(outs['new'])
            assert ref==b==c
            rows.append({'target':target,'fixture':'typed-empty','members':len(ref),'old_differences':[],'new_differences':[],'old_exact':True,'new_exact':True})
        # Protected paths: no conversion for private source, even when both
        # raw and typed input are present. For open inputs, conflict refuses.
        for refuse,closed,private,typed in [('raw-and-typed',False,False,True),('closed-license',True,False,False),('private',False,True,True)]:
            j=work/(refuse+'.jar');jar(j,'Guard','LicenseRef-Private' if private else 'MIT',closed=closed)
            q={'target':'horizon','build':'newest','title':'Guard','license':'LicenseRef-Private' if private else 'MIT','private':private,'java_files':[{'path':'SECRET.java','text':'class SECRET {}'}]}
            if typed:q['converted']={}
            req=work/(refuse+'.json');req.write_text(json.dumps(q));dest=work/(refuse+'.zip')
            run=subprocess.run([new,'upstream-project',root/'library',root/'core/data',req,j,dest],capture_output=True,text=True)
            if private:
                assert run.returncode==0,(run.stdout,run.stderr)
                m=members(dest)
                assert all(b'SECRET' not in data and b'MIT synthetic fixture notice' not in data for data in m.values())
                assert not any(n.endswith('/LICENSE') for n in m)
            else:assert run.returncode!=0 and not dest.exists(),(run.stdout,run.stderr)
            guards.append({'case':refuse,'pass':True,'exit':run.returncode,'output_exists':dest.exists(),'stdout':run.stdout,'stderr':run.stderr})
        result={'scope':'Synthetic raw Java generator CLI against original Rust convert::convert + generate::generate, actual ZIP member content only. No source/JVM equality, SDK compile, gameplay or installable package claim.',
                'rows':rows,'guards':guards,'old_exact':sum(r['old_exact'] for r in rows),'new_exact':sum(r['new_exact'] for r in rows),'total':len(rows),
                'old_binary_sha256':hash_bytes(old.read_bytes()),'new_binary_sha256':hash_bytes(new.read_bytes())}
        a.out.write_text(json.dumps(result,indent=2)+'\n')
        print({k:v for k,v in result.items() if k not in ('rows','guards')})
        assert result['new_exact']>result['old_exact'] and all(not r['new_differences'] or set(r['new_differences'])<=set(r['old_differences']) for r in rows)


if __name__=='__main__':main()
