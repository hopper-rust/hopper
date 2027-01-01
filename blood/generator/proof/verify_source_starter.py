#!/usr/bin/env python3
"""Opt-in source-starter proof: original synthetic Java, verified source ZIP, actual Blood converter."""
import argparse,hashlib,json,struct,subprocess,tempfile,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def js(x):return json.dumps(x,separators=(',',':')).encode()
def checksum(path):return hashlib.sha512(path.read_bytes()).hexdigest()
def dump(path,entries):
    with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED) as z:
        for n,b in sorted(entries.items()):
            i=zipfile.ZipInfo(n,(2026,12,31,23,20,0));i.compress_type=zipfile.ZIP_DEFLATED;i.create_system=3;i.external_attr=0x1800000;z.writestr(i,b)
def cls(name):
    def text(v):
        b=v.encode();return b'\1'+struct.pack('>H',len(b))+b
    return bytes.fromhex('cafebabe000000410003')+text(name)+b'\7\0\1'+struct.pack('>HHHHHHH',33,2,0,0,0,0,0)
def run(generator,license_path,output,starter_output=None):
    license=license_path.read_bytes();src=b'''package demo;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
class Main {
    void init() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            client.player.sendSystemMessage(Component.literal("fixture"));
            MissingSDKMethod.unported();
        });
    }
}
'''
    rel='src/main/java/demo/Main.java';source_url='https://github.com/demo/source-fixture';mod_url='https://modrinth.com/mod/source-fixture'
    with tempfile.TemporaryDirectory(prefix='trusted-source-starter-') as td:
        root=Path(td);jar=root/'original.jar';source=root/'source.zip';export=root/'analysis.zip'
        dump(jar,{'fabric.mod.json':js({'id':'source_demo','name':'Synthetic source fixture','version':'1.0.0','authors':['Hopper fixture'],'license':'MIT','entrypoints':{'client':['demo.Main']}}),'LICENSE':license,'demo/Main.class':cls('demo/Main'),'demo/Main$Nested.class':cls('demo/Main$Nested')})
        dump(source,{'repo-pinned/LICENSE':license,'repo-pinned/'+rel:src});js_sha=checksum(jar);source_sha=checksum(source)
        report={'checked':{'slug':'source-fixture','games':['26.4.1'],'report':{'license':{'id':'MIT'},'scan':{'mod_id':'source_demo','version':'1.0.0','classes':1,'mixins':0,'only_files':False,'unknown':[{'name':'MissingSDKMethod'}]}}},'evidence':{'sha512_verified':True,'port_verified':False}}
        index={'target':'horizon','build_date':'2026-12-31','project_license':'MIT','source_license_asserted':'MIT','sha512':js_sha,'resource_selection':None,'resources':[],'source':{'source_url':source_url,'ref_value':'synthetic-fixture-ref','game':'26.4.1','class_count':1,'paths':[rel]},'jar_notices':['LICENSE'],'source_notices':['LICENSE'],'note':'Synthetic consumer verification fixture'}
        entries={'index.json':js(index),'report.json':js(report),'README.txt':b'Synthetic consumer verification fixture.','licenses/jar/LICENSE':license,'licenses/source/LICENSE':license,'sources/'+rel:src};dump(export,entries)
        def cli(ex,sa,sha,url,name):return subprocess.run([generator,'export-port-source',ex,jar,js_sha,mod_url,sa,sha,url,root/name],capture_output=True,text=True)
        p=cli(export,source,source_sha,source_url,'converted');assert p.returncode==0,p.stdout+p.stderr
        out=root/'converted.starter.zip';assert out.is_file() and not (root/'converted.hmod').exists()
        with zipfile.ZipFile(out) as z:
            files=z.namelist();report=json.loads(z.read('source_demo/CONVERSION-REPORT.json'));notes=z.read('source_demo/PORTING.md').decode();rust=z.read('source_demo/src/lib.rs').decode()
            assert report['complete'] is False and report['statements']>0 and report['hooks']
            assert 'MissingSDKMethod' in notes and 'TODO:' in notes and 'Local generic converter (INCOMPLETE)' in notes
            assert 'impl Hooks for HopperPort {}' in rust and 'sendSystemMessage' not in rust and 'MissingSDKMethod' not in rust
            assert all(not n.endswith('.java') for n in files) and z.read('source_demo/source-notices/LICENSE')==license
            assert source_sha.encode() in z.read('source_demo/NOTICE-Source-Provenance.txt')
        cases=[]
        def refused(name,ex=export,sa=source,sha=source_sha,url=source_url):
            t=cli(ex,sa,sha,url,name);assert t.returncode!=0,t.stdout+t.stderr
            assert not (root/(name+'.starter.zip')).exists() and not (root/(name+'.hmod')).exists();cases.append(name)
        refused('wrong_source_sha',sha='ff'*64);refused('wrong_source_url',url='https://github.com/other/source')
        bad_export=root/'altered-export.zip';dump(bad_export,{**entries,'sources/'+rel:src+b'// tampered'});refused('altered_selected_source',ex=bad_export)
        missing=root/'missing-source.zip';dump(missing,{'repo-pinned/LICENSE':license,'repo-pinned/other.java':src});refused('missing_source_file',sa=missing,sha=checksum(missing))
        bad_notice=root/'bad-notice.zip';dump(bad_notice,{'repo-pinned/LICENSE':b'abbreviated MIT','repo-pinned/'+rel:src});refused('conflicting_source_notice',sa=bad_notice,sha=checksum(bad_notice))
        mismatch=root/'unmatched-source.zip';badindex=dict(index);badindex['source']=dict(index['source'],paths=['src/main/java/demo/Other.java']);badentries={k:v for k,v in entries.items() if k!='sources/'+rel};badentries.update({'index.json':js(badindex),'sources/src/main/java/demo/Other.java':src});dump(mismatch,badentries);refused('wrong_original_class_identity',ex=mismatch)
        result={'fixture':'original synthetic Java and archive, not public repository lookup or actual exporter transport','trusted_jar_sha512':js_sha,'trusted_source_sha512':source_sha,'starter_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'actual_converter_output':{'complete':report['complete'],'statements':report['statements'],'converted':report['converted'],'kept':report['kept'],'hooks':list(report['hooks'])},'inert_rust':True,'no_original_java_source_files':True,'canonical_source_notice_exact':True,'refused_no_artifact':cases}
        if starter_output:
            with starter_output.open('xb') as dst:dst.write(out.read_bytes())
        output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('generator',type=Path);ap.add_argument('--license',type=Path,default=ROOT/'LICENSE');ap.add_argument('--output',type=Path,required=True);ap.add_argument('--starter-output',type=Path);a=ap.parse_args();run(a.generator.resolve(),a.license,a.output,a.starter_output)
