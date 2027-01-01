#!/usr/bin/env python3
"""Exercise real Blood analysis and verified legacy store against original Rust slim."""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import zipfile


def archive(entries, method):
    stream=io.BytesIO()
    with zipfile.ZipFile(stream, 'w', method) as z:
        for name, body in entries:
            info=zipfile.ZipInfo(name,(2025,1,1,0,0,0)); info.compress_type=method
            z.writestr(info, body)
    return stream.getvalue()


def empty_class(name):
    u2=lambda x:struct.pack('>H',x)
    def utf(x):
        data=x.encode(); return b'\1'+u2(len(data))+data
    return (bytes.fromhex('cafebabe00000041')+u2(5)+utf(name)+b'\7'+u2(1)+utf('java/lang/Object')+b'\7'+u2(3)
            +u2(0x21)+u2(2)+u2(4)+u2(0)*4)


def fabric(id_, **extra):
    return json.dumps(dict(schemaVersion=1,id=id_,version='1.0.0',license='MIT',depends={'minecraft':'26.3'},**extra)).encode()


def fixtures():
    for method in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
        suffix='store' if method==zipfile.ZIP_STORED else 'deflate'
        resources=[('assets/demo/textures/block/ignored.png',b'fixture'*80000),
                   ('data/demo/recipe/r.json',b'{}'),('LICENSE',b'MIT synthetic fixture'),
                   ('assets/demo/lang/en_us.json',b'{"title":"fixture"}'),
                   ('assets/demo/lang/de_de.json',b'{"title":"demo"}')]
        code=[('demo/Main.class',empty_class('demo/Main')),('demo/Main$Child.class',empty_class('demo/Main$Child'))]
        yield 'plain_'+suffix,archive([('fabric.mod.json',fabric('demo')),*code,*resources],method)
        own=archive([('fabric.mod.json',fabric('demo-common')),('demo/Common.class',empty_class('demo/Common')),
                     ('assets/inner/textures/discard.bin',b'x'*500)],method)
        foreign=archive([('fabric.mod.json',fabric('other')),('foreign/Other.class',empty_class('foreign/Other'))],method)
        names=['META-INF/jars/demo-common.jar','META-INF/jars/foreign-1.jar']
        yield 'nested_'+suffix,archive([
            ('fabric.mod.json',fabric('demo',jars=[{'file':n} for n in names],mixins=['demo.mixins.json'])),
            ('demo.mixins.json',b'{"package":"demo","mixins":[]}'),*code,*resources,
            (names[0],own),(names[1],foreign)],method)
        yield 'content_'+suffix,archive([('fabric.mod.json',fabric('content_demo')),*resources],method)


def build_oracle(repo,work,cargo):
    oracle=work/'original'; (oracle/'src').mkdir(parents=True); shutil.copyfile(repo/'Cargo.lock',oracle/'Cargo.lock')
    (oracle/'Cargo.toml').write_text('[package]\nname="actual-slim-oracle"\nversion="0.1.0"\nedition="2024"\n'
        + '[dependencies]\nhopper-core={path='+json.dumps(str(repo/'core'))+'}\n')
    (oracle/'src/main.rs').write_text('''fn main() {
 let a:Vec<_>=std::env::args_os().collect();
 let slim=hopper_core::mod_page::slim(std::fs::File::open(&a[1]).unwrap()).unwrap();
 std::fs::write(&a[2],slim).unwrap();
}
''')
    env=os.environ.copy(); target=Path(env.get('CARGO_TARGET_DIR',oracle/'target')).absolute()
    env['CARGO_TARGET_DIR']=str(target)
    subprocess.run([cargo,'build','--manifest-path',oracle/'Cargo.toml','--quiet'],check=True,env=env)
    return target/'debug/actual-slim-oracle'


def raw(blob, info):
    at=info.header_offset
    n,x=struct.unpack_from('<HH',blob,at+26)
    start=at+30+n+x
    return blob[start:start+info.compress_size]


def verify(left,right,tally):
    with zipfile.ZipFile(io.BytesIO(left)) as rust, zipfile.ZipFile(io.BytesIO(right)) as blood:
        assert rust.namelist()==blood.namelist()
        for a,b in zip(rust.infolist(),blood.infolist()):
            tally['members']+=1
            assert a.compress_type==b.compress_type
            x=rust.read(a); y=blood.read(b)
            if a.filename.endswith('.jar') and x:
                tally['nested_archives']+=1; verify(x,y,tally)
            else:
                # Includes ordinary retained compressed entries and the newly
                # synthesized empty resource-folder markers. ZIP headers may differ.
                assert a.CRC==b.CRC and x==y and raw(left,a)==raw(right,b),a.filename
                tally['exact_leaf_payloads']+=1


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('repo','source-bin','cache-bin','out'):p.add_argument('--'+name,required=True,type=Path)
    p.add_argument('--cargo',default=os.environ.get('CARGO','cargo'));args=p.parse_args()
    repo=args.repo.resolve(); cases=[]
    with tempfile.TemporaryDirectory(prefix='hopper-slim-matrix-') as tmp:
        work=Path(tmp); oracle=build_oracle(repo,work,args.cargo)
        # The scanner needs a real library root, not a hidden empty-mapping shortcut.
        for label,wire in fixtures():
            cache=work/label; cache.mkdir(mode=0o700)
            jar=work/(label+'.jar'); jar.write_bytes(wire)
            f=work/(label+'.rust.zip'); subprocess.run([oracle,jar,f],check=True)
            digest=hashlib.sha512(wire).hexdigest()
            c=subprocess.run([args.cache_bin.resolve(),'store',cache,repo/'library','26.3','26.4.1',digest,'MIT',jar],capture_output=True,text=True)
            assert c.returncode==0,(label,c.stdout,c.stderr)
            receipt=json.loads(c.stdout); assert receipt['stored'] and receipt['analysis_only']
            native=next(cache.rglob('*.jar')).read_bytes()[:-8]; rust=f.read_bytes()
            assert len(native)==receipt['slim_bytes']
            inventory=json.loads(subprocess.check_output([args.source_bin.resolve(),'analysis-list',jar,'MIT','false']))
            with zipfile.ZipFile(io.BytesIO(rust)) as original:
                assert inventory['slim_entries']==original.namelist()
            assert inventory['slim_bytes']==len(native)
            tally={'fixture':label,'members':0,'exact_leaf_payloads':0,'nested_archives':0}
            verify(rust,native,tally); cases.append(tally)
    args.out.write_text(json.dumps({'original':'hopper_core::mod_page::slim on the unchanged Rust checkout',
       'native':'release source CLI analysis-list and verified legacy-slim-cache store; synthetic MIT input',
       'method':'ordered names, emitted methods, uncompressed leaf bytes, leaf CRCs, and raw compressed leaf bytes recursively; no container/header byte equality claim',
       'cases':cases},indent=2)+'\n')
    print('Exact recursive slim projection:',len(cases),'fixtures;',sum(c['members'] for c in cases),'members')


if __name__=='__main__':main()
