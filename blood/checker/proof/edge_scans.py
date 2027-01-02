#!/usr/bin/env python3
"""Synthetic loader, nested-library, checksum, and error-order fixtures; never execute classes."""
from pathlib import Path
from io import BytesIO
import argparse,json,zipfile,tempfile,shutil,runpy,subprocess,struct
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--blood',type=Path,required=True);p.add_argument('--rust',type=Path,required=True);p.add_argument('--out',type=Path);p.add_argument('--record-before',action='store_true');a=p.parse_args()
bb,rb=a.blood.resolve(),a.rust.resolve()
root=Path(__file__).resolve().parents[3]
with tempfile.TemporaryDirectory() as d:
    tmp=Path(d);source=tmp/'fixtures.py';shutil.copy2(root/'blood/qa/fixtures.py',source);g=runpy.run_path(str(source));folder=tmp/'fixtures';data={}
    jar=g['jar'];meta=g['meta'];cls=g['cls'];good=g['good'];res=g['resource'];mod=g['mod'];old=('qa/Old.class',cls('qa/Old','net/minecraft/class_310','method_1551'))
    def stored(items):return jar(items,compression=zipfile.ZIP_STORED)
    def mark_checksum(raw,name):
        # Simulate a single bit of transfer damage in a stored fixture body; leave headers unchanged.
        mem=bytearray(raw)
        with zipfile.ZipFile(BytesIO(raw)) as z:f=z.getinfo(name)
        n,x=struct.unpack_from('<HH',mem,f.header_offset+26);mem[f.header_offset+30+n+x]^=1
        return bytes(mem)
    def part(primary,other=()):return stored([('fabric.mod.json',primary),*other])
    def outer(parts,**extra):return mod([good,*[('META-INF/jars/'+n,v) for n,v in parts]],id='demo',name='Demo',jars=[{'file':'META-INF/jars/'+n} for n,v in parts],**extra)
    own=meta(id='demo-core',name='Demo Core')
    for e in ['foreign','selected']:
        primary=meta(id='foreign') if e=='foreign' else own
        for which in ['META-INF/neoforge.mods.toml','META-INF/mods.toml','META-INF/MANIFEST.MF','sample/Part.class','META-INF/services/example.Service']:
            payload=({'META-INF/neoforge.mods.toml':b'license="MIT"\n','META-INF/mods.toml':b'license="MIT"\n','META-INF/MANIFEST.MF':b'Specification-Version: 1.3','sample/Part.class':cls('sample/Part','net/minecraft/client/Minecraft','getInstance'),'META-INF/services/example.Service':b'example.Provider'})[which]
            name='demo-core.jar' if e=='selected' else 'library.jar'
            data[e+'_bad_'+which.rsplit('/',1)[-1].replace('.','_')]=outer([(name,mark_checksum(part(primary,[(which,payload)]),which))])
    data['selected_manifest_omitted']=outer([('demo-core.jar',part(own,[('META-INF/MANIFEST.MF',b'\xff\xff'),good]))])
    data['empty_bundled_jar']=outer([('empty.jar',b'')]);data['wrapped_non_zip']=outer([('empty.jar',b'plain')])
    for n in [0,1,8,21]:data[f'short_zip_{n}']=b'x'*n
    data['old_before_missing_metadata']=jar([old]);data['old_before_bad_fabric']=jar([('fabric.mod.json',b'not json'),old])
    data['old_before_bad_neo']=jar([('META-INF/neoforge.mods.toml',b'not toml'),old]);data['legacy_loader_before_old_names']=jar([('META-INF/mods.toml',b'license="MIT"'),old])
    for n in ['fabric.mod.json','META-INF/mods.toml','top/Example.class','META-INF/jars/nested.jar']:
        payload=meta() if n=='fabric.mod.json' else (b'license="MIT"' if n.endswith('.toml') else (good[1] if n.endswith('.class') else mod()))
        entries=[] if n=='fabric.mod.json' else [('fabric.mod.json',meta())]
        raw=stored([*entries,(n,payload)])
        data['root_bad_'+n.split('/')[-1].replace('.','_')]=mark_checksum(raw,n)
    # The Rust core reports a scan for some selected inner files whose alternate
    # metadata cannot declare a license; our local mode must refuse consistently
    # when its stricter independent embedded-license check applies.
    deliberate={'selected_bad_neoforge_mods_toml','selected_bad_mods_toml'}
    for key,blob in data.items():(folder/(key+'.jar')).write_bytes(blob)
    lib=tmp/'lib.json';lib.write_text('[]')
    spec=tmp/'input.json';spec.write_text(json.dumps([{'file':k+'.jar','spdx':'MIT'} for k in data]))
    r=subprocess.run([rb,lib,folder,spec],capture_output=True,text=True,check=True);expected=json.loads(r.stdout)
    if not isinstance(expected,list) or len(expected)!=len(data):
        raise SystemExit("Rust oracle must return exactly one row per input JAR")
    if any(not isinstance(x,dict) or x.get('file')!=k+'.jar' for k,x in zip(data,expected,strict=True)):
        raise SystemExit("Rust oracle returned rows in a different order from input JARs")
    equal=[];gated=[];diffs=[]
    for k,x in zip(data,expected,strict=True):
        b=subprocess.run([bb,lib,'--jar-report',folder/(k+'.jar'),'MIT'],capture_output=True,text=True)
        y={'file':k+'.jar','report':json.loads(b.stdout) if not b.returncode else None,'error':b.stderr.strip() if b.returncode else None}
        if x==y:equal.append(k)
        elif k in deliberate and y['report'] and y['report']['scan'] is None and y['report']['verdict']=='cant_port' and x['report'] and x['report']['scan'] is not None:gated.append(k)
        else:diffs.append({'case':k,'rust':x['error'] or x['report'],'blood':y['error'] or y['report']})
    out={'cases':len(data),'exact':equal,'deliberate_local_license_blocks':gated,'different':diffs}
    if a.out:a.out.write_text(json.dumps(out,indent=2)+'\n')
    print(f"{len(equal)} exact; {len(gated)} local license blocks; {len(diffs)} differences: {[d['case'] for d in diffs]}")
    if not a.record_before and diffs:raise SystemExit(1)
