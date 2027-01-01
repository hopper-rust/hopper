#!/usr/bin/env python3
"""Exercise the real native server ELF, not only reader helpers.

No external network or mod is accessed. Compare exact status/body and selected
representation and security headers on private loopback listeners. The optional
Rust oracle is the original matching, no-browser Hopper server. The synthetic
browser pair verifies byte serving, not a WASM ABI or gameplay.
"""
import argparse
from contextlib import closing, contextmanager
import hashlib
import http.client
import json
from pathlib import Path
import platform
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pack_site import pack

PATHS=('/', '/docs', '/auto-porter', '/library', '/survey', '/roadmap',
       '/404-not-here', '/api/missing', '/site.css', '/logo.png','/favicon.ico',
       '/og.png','/.well-known/security.txt','/sitemap.xml','/ports','/api/builds',
       '/api/library','/api/library/full','/api/library/entries','/api/survey',
       '/api/survey/find?q=Sodium','/web/check-worker.js','/web/hopper_web.js',
       '/web/hopper_web_bg.wasm')
HEADERS=('content-type','cache-control','location','x-frame-options','content-security-policy')

def response(port,path,method='GET'):
    with closing(http.client.HTTPConnection('127.0.0.1',port,timeout=30)) as h:
        h.request(method,path)
        answer=h.getresponse()
        return answer.status,tuple((answer.getheader(k) or '') for k in HEADERS),answer.read()

@contextmanager
def started(program,args,cwd):
    with socket.socket() as s:
        s.bind(('127.0.0.1',0)); port=s.getsockname()[1]
    with tempfile.TemporaryFile() as log:
        p=subprocess.Popen([str(program),'--listen',f'127.0.0.1:{port}','--no-cache',*map(str,args)],cwd=cwd,
                           stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT)
        try:
            stop=time.monotonic()+120
            while time.monotonic()<stop:
                if p.poll() is not None:
                    log.seek(0);raise RuntimeError(log.read().decode(errors='replace')[-1200:])
                try:
                    if response(port,'/docs')[0]==200:break
                except OSError:pass
                time.sleep(.1)
            else:raise TimeoutError('Server did not become ready')
            yield port
        finally:
            if p.poll() is None:
                p.terminate()
                try:p.wait(timeout=12)
                except subprocess.TimeoutExpired:p.kill();p.wait()

def fail_closed(exe, root, extra=(), expected=b'Cannot read validated public resources in this executable'):
    p=subprocess.run([str(exe),'--embedded-site','--library',str(root/'library'),*extra],
                     capture_output=True,timeout=30)
    assert p.returncode!=0 and expected in p.stderr,p.stderr[-500:]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('blood',type=Path)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--rust',type=Path)
    parser.add_argument('--blood-web',type=Path,help='Optional actual freshly built native browser starter directory')
    parser.add_argument('--out',type=Path)
    a=parser.parse_args()
    root=a.root.resolve(); source=a.blood.resolve()
    rows=[]
    with tempfile.TemporaryDirectory(prefix='hopper-site-') as tmp:
        d=Path(tmp); empty=d/'empty';empty.mkdir()
        server=d/'packed'; size=pack(source,root,server,0,None)
        try:pack(source,root,server,0,None)
        except FileExistsError:pass
        else:raise AssertionError('Existing output must never be overwritten')
        opts=['--original-pages','--library',root/'library']
        with started(source,['--root',root,*opts],empty) as loose, started(server,['--embedded-site',*opts],empty) as packed:
            for path in PATHS:
                for method in ('GET','HEAD'):
                    left=response(loose,path,method);actual=response(packed,path,method)
                    assert actual==left,(method,path,'loose/packed difference')
                    rows.append((method,path,actual))
            if a.rust:
                with started(a.rust.resolve(),['--library',root/'library'],empty) as rust:
                    for method,path,actual in rows:
                        other=response(rust,path,method)
                        assert actual[0:1]+actual[2:] == other[0:1]+other[2:],(method,path,'Rust status/body difference')
                        # Axum adds no frame headers to a few early middleware
                        # results; compare same-representation headers for Rust.
                        assert actual[1][:3]==other[1][:3],(method,path,'Rust representation header difference',actual[1],other[1])
        assert not list(empty.iterdir()), 'runtime wrote to its clean working directory'
        # Negative cases: modified public bytes, missing pack, partial trailer,
        # and conflicting source selection must not fall back to disk assets.
        fail_closed(source,root)
        damaged=d/'damaged'
        image=bytearray(server.read_bytes())
        image[len(image)-size-16+1+72]^=1 # first page's first byte
        damaged.write_bytes(image);damaged.chmod(0o755);fail_closed(damaged,root)
        cut=d/'truncated';cut.write_bytes(server.read_bytes()[:-5]);cut.chmod(0o755);fail_closed(cut,root)
        fail_closed(server,root,['--web-dir',str(root)],b'Choose embedded or loose browser resources, not both')
        # A different pack mode, with explicit stock-shaped test bytes. It
        # must serve the actual pair and version the worker, not merely say 200.
        web=d/'web';web.mkdir();js=b'// test-only stock file\n';wasm=b'\x00asm\x01\x00\x00\x00'
        (web/'hopper_web.js').write_bytes(js);(web/'hopper_web_bg.wasm').write_bytes(wasm)
        browser=d/'with-browser';pack(source,root,browser,1,web)
        denied_web=d/'bad-web';denied_web.mkdir()
        (denied_web/'hopper_web.js').symlink_to(web/'hopper_web.js')
        rejected=d/'rejected-output'
        try:pack(source,root,rejected,1,denied_web)
        except ValueError:pass
        else:raise AssertionError('Packer followed a resource symlink')
        assert not rejected.exists()
        with started(source,['--root',root,'--web-dir',web,*opts],empty) as loose,started(browser,['--embedded-site',*opts],empty) as packed:
            for path in ('/','/web/check-worker.js','/web/hopper_web.js','/web/hopper_web_bg.wasm'):
                assert response(packed,path)==response(loose,path),(path,'browser pair difference')
            for path,body in [('/web/hopper_web.js',js),('/web/hopper_web_bg.wasm',wasm)]:
                assert response(packed,path)[2]==body
        bridge=None
        if a.blood_web:
            actual_browser=d/'with-blood-browser'
            pack(source,root,actual_browser,3,a.blood_web.resolve())
            with started(actual_browser,['--embedded-site','--library',root/'library'],empty) as port:
                browser_tools=root/'blood/browser'; plain=d/'resource.jar'; code=d/'code.jar'
                subprocess.run([sys.executable,browser_tools/'make_fixture.py',plain],check=True)
                subprocess.run([sys.executable,browser_tools/'code_fixture.py',code,'flow-keys'],check=True)
                node=shutil.which('node')
                if not node:raise RuntimeError('Node is required to execute the WASM bridge proof')
                bridge=subprocess.check_output([node,browser_tools/'verify_worker_bridge.mjs',
                                               f'http://127.0.0.1:{port}',plain,code],text=True,timeout=120).strip()
        assert not list(empty.iterdir())
        def sha(path):
            with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
        result={'blood':'0.0.29','system':platform.system(),'arch':platform.machine(),
                'native_server_sha256':sha(source),'packed_sha256':sha(server),
                'original_server_sha256':sha(a.rust) if a.rust else None,'resource_payload_bytes':size,'external_mappings':True,
                'loose_vs_single_elf_identical':len(rows),'no_browser_rust_comparisons':len(rows) if a.rust else 0,
                'rust_fields':'status, full body, content-type, cache-control, location',
                'fixture_browser_routes':4,'startup_refusals':4,'packer_refusals':2,'clean_working_directory':True,
                'actual_blood_wasm_worker':bridge,'scope':'local public HTTP resources, no live Modrinth/production/gameplay test; fixture browser bytes are not a runtime ABI proof'}
        print(json.dumps(result,indent=2))
        if a.out:a.out.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':
    main()
