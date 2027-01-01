#!/usr/bin/env python3
"""Build a fresh local Linux Hopper/Blood server directory and optional tar.gz.

No Rust compiler, Cargo, wasm-bindgen, release upload or deployment is invoked.
The default build includes the native CLI and all included Blood backends, plus
the actual import-free browser WASM and its upstream-compatible JS bridge.
A no-browser build preserves the original /web/ 404 fallback.
"""
from __future__ import annotations
import argparse,gzip,hashlib,json,os,pathlib,platform,re,shutil,stat,subprocess,tarfile,tempfile
from pathlib import Path,PurePosixPath

VERSION='0.0.29'
BACKENDS={
 'HOPPER_BLOOD_CHECKER_BIN':'hopper-checker',
 'HOPPER_BLOOD_CONVERTER_BIN':'hopper-converter',
 'HOPPER_BLOOD_GENERATOR_BIN':'hopper-generator',
 'HOPPER_BLOOD_SERVER_BIN':'hopper-server-blood',
 'HOPPER_BLOOD_MODRINTH_BIN':'hopper-modrinth-probe',
 'HOPPER_BLOOD_SOURCE_BIN':'hopper-source',
 'HOPPER_BLOOD_SERVER_DATA_BIN':'hopper-server-data',
 'HOPPER_BLOOD_NETWORK_BIN':'hopper-network',
}
REQUIRED_NATIVE={'hopper-blood',*BACKENDS.values()}
STATIC=('index.html','docs.html','auto-porter.html','library.html','survey.html','roadmap.html','not-found.html','nav.html','footer.html','site.css','check-worker.js','security.txt')
ALLOWED_ARCH={'x86_64':62,'aarch64':183}
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def regular(p):
    return p.is_file() and not p.is_symlink() and stat.S_ISREG(p.lstat().st_mode)
def trust_file(root,rel):
    path=root/rel
    if not regular(path) or any(x.is_symlink() for x in path.parents if x==root or root in x.parents):
        raise ValueError(f"Missing/nonregular/symlink source: {rel}")
    return path
def copy(root,rel,out):
    src=trust_file(root,rel);dst=out/rel;dst.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(src,dst);dst.chmod(0o644)
def write(path,text,mode=0o644):
    path.write_text(text,encoding='utf-8',newline='\n');path.chmod(mode)
def run(cmd,cwd,env=None):
    print('+',*(str(x) for x in cmd),flush=True);subprocess.run([str(x) for x in cmd],cwd=cwd,env=env,check=True)
def elf_machine(path):
    with path.open('rb') as f:b=f.read(20)
    if len(b)<20 or b[:4]!=b'\x7fELF' or b[4:6]!=b'\x02\x01':raise ValueError(f"{path.name}: not a 64-bit little-endian Linux ELF")
    return int.from_bytes(b[18:20],'little')
def uleb(b,i):
    n=0
    for sh in range(0,35,7):
        if i>=len(b):raise ValueError('truncated wasm LEB')
        x=b[i];i+=1;n|=(x&127)<<sh
        if x<128:
            if n>0xffffffff:raise ValueError('wasm LEB overflow')
            return n,i
    raise ValueError('wasm LEB overflow')
def wasm_contract(path):
    data=path.read_bytes();assert 8<=len(data)<=64<<20
    if data[:8]!=b'\x00asm\x01\x00\x00\x00':raise ValueError('bad WASM header')
    i=8;imports=0;exports=set();seen=set()
    while i<len(data):
        ident=data[i];i+=1;size,i=uleb(data,i);end=i+size
        if end>len(data):raise ValueError('truncated WASM section')
        if ident and ident in seen:raise ValueError('duplicate WASM section')
        if ident:seen.add(ident)
        if ident==2:
            imports,k=uleb(data,i)
            if imports or k!=end:raise ValueError('browser WASM must be import-free')
        if ident==7:
            count,k=uleb(data,i)
            if count>4096:raise ValueError('oversized WASM export list')
            for _ in range(count):
                n,k=uleb(data,k)
                if k+n+1>end:raise ValueError('truncated WASM export')
                name=data[k:k+n].decode('utf-8');k+=n;k+=1
                _,k=uleb(data,k)
                if name in exports:raise ValueError('duplicate WASM export name')
                exports.add(name)
            if k!=end:raise ValueError('trailing WASM export section data')
        i=end
    required={'hopper_browser_request','hopper_browser_check','blood_alloc','blood_free','memory'}
    if not required<=exports:raise ValueError('missing browser WASM ABI exports: '+str(sorted(required-exports)))
    return {'imports':imports,'required_exports':sorted(required),'size':len(data)}
def build_browser(root,out,blood):
    env={**os.environ,'BLOOD':str(blood)}
    run(['sh',root/'blood/browser/build_browser.sh',out],root,env)
    js=out/'hopper_web.js';wasm=out/'hopper_web_bg.wasm'
    if not regular(js) or not regular(wasm) or not js.stat().st_size:raise ValueError('browser build missing complete JS/WASM pair')
    js.read_text(encoding='utf-8')
    return wasm_contract(wasm)
def files(root):
    for p in sorted(root.rglob('*')):
        if p.is_symlink() or not (p.is_file() or p.is_dir()):raise ValueError(f"Refusing nonregular bundle entry: {p}")
        if p.is_file():yield p
def inventory(root):
    return [{'path':p.relative_to(root).as_posix(),'sha256':sha(p),'size':p.stat().st_size,'mode':format(stat.S_IMODE(p.stat().st_mode),'04o')}
            for p in files(root) if p!=root/'BUNDLE.json']
def verify(root):
    root=root.resolve();p=root/'BUNDLE.json'
    if not regular(p):raise ValueError('Missing bundle manifest')
    manifest=json.loads(p.read_text(encoding='utf-8'))
    if manifest.get('schema')!=1 or manifest.get('blood')!=VERSION or manifest.get('arch') not in ALLOWED_ARCH:raise ValueError('unknown bundle schema/toolchain/arch')
    if manifest['files']!=inventory(root):raise ValueError('bundle inventory/hash/size/mode mismatch')
    required={'hopper-server','bin/hopper-server-blood','ROADMAP.md','LICENSE','survey/all/survey.json',*[f'server/static/{x}' for x in STATIC],'assets/logo.png','assets/og.png'}
    present={r['path'] for r in manifest['files']}
    if manifest['with_cli']:required|={'hopper','scripts/survey.py',*[f'bin/{n}' for n in REQUIRED_NATIVE]}
    if not required<=present:raise ValueError('required files missing: '+str(sorted(required-present)))
    for f in (root/'bin').iterdir():
        if elf_machine(f)!=ALLOWED_ARCH[manifest['arch']]:raise ValueError('wrong ELF architecture')
    if manifest['browser']:
        if wasm_contract(root/'web/pkg/hopper_web_bg.wasm')!=manifest['wasm_contract']:raise ValueError('browser ABI mismatch')
        trust_file(root,'web/pkg/hopper_web.js')
    elif (root/'web/pkg').exists():raise ValueError('no-browser bundle unexpectedly supplies web/pkg')
    return manifest
def archive_bundle(root,out):
    out=out.absolute()
    if out.exists() or out.is_symlink():raise ValueError('archive destination already exists')
    if not out.parent.is_dir():raise ValueError('archive parent missing')
    fd,tmp=tempfile.mkstemp(prefix='.hopper-archive-',dir=out.parent);os.close(fd)
    tmp=Path(tmp)
    try:
        with tmp.open('wb') as raw,gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as gz,tarfile.open(fileobj=gz,mode='w',format=tarfile.PAX_FORMAT) as tar:
            for p in [root,*sorted(root.rglob('*'))]:
                if p.is_symlink():raise ValueError('symlink in archive')
                name=PurePosixPath('hopper-server')/p.relative_to(root).as_posix()
                info=tar.gettarinfo(str(p),arcname=str(name));info.uid=info.gid=0;info.uname=info.gname='';info.mtime=0;info.pax_headers={}
                if info.isfile():
                    with p.open('rb') as f:tar.addfile(info,f)
                elif info.isdir():tar.addfile(info)
                else:raise ValueError('nonregular archive member')
        os.link(tmp,out) # atomic no-overwrite in the explicit trusted parent
    finally:tmp.unlink(missing_ok=True)
def build(a):
    root=a.source.resolve();out=a.out.absolute()
    if out.exists() or out.is_symlink():raise ValueError('bundle output must be new')
    if not out.parent.is_dir() or out.parent.is_symlink():raise ValueError('bundle parent must exist and be trusted')
    if platform.system()!='Linux' or platform.machine() not in ALLOWED_ARCH:raise ValueError('build on native x86_64 or aarch64 Linux; no guessed cross-compiler')
    arch=platform.machine()
    blood=shutil.which(a.blood) if not os.path.isabs(a.blood) else a.blood
    if not blood or not regular(Path(blood)):raise ValueError('trusted Blood executable not found')
    version=subprocess.check_output([blood,'--version'],text=True).strip()
    if not re.match(r'^blood 0\.0\.29(?:\s|$)',version):raise ValueError('Blood 0.0.29 required')
    lock=trust_file(root,'blood/package.lock');lock_hash=sha(lock)
    with tempfile.TemporaryDirectory(prefix='.hopper-server-build-',dir=out.parent) as tmp:
        stage=Path(tmp)/'stage';stage.mkdir(mode=0o755);bin_dir=stage/'bin';bin_dir.mkdir()
        if a.server_only:
            # Same native compiler entry and official locked dependency graph.
            run([blood,'pkg','fetch'],root/'blood')
            run([blood,'--frozen','check'],root/'blood')
            run([blood,'--frozen','build','hopper.server.main','--release','-o',bin_dir/'hopper-server-blood'],root/'blood')
        else:
            # Use the official project build entry, never invoke Cargo or Rust.
            env={**os.environ,'BLOOD':str(blood),'HOPPER_BLOOD_OUT':str(bin_dir)}
            run(['bash',root/'blood/build.sh'],root,env)
        for b in bin_dir.iterdir():
            if not regular(b) or elf_machine(b)!=ALLOWED_ARCH[arch]:raise ValueError('unexpected native artifact '+b.name)
            b.chmod(0o755)
        for name in STATIC:copy(root,f'server/static/{name}',stage)
        for rel in ('assets/logo.png','assets/og.png','ROADMAP.md','LICENSE','survey/all/survey.json'):copy(root,rel,stage)
        source_library=root/'library'
        if source_library.is_symlink():raise ValueError('symlink library root')
        for p in files(source_library):
            if p.suffix.lower() not in ('.toml','.md'):raise ValueError(f'unexpected library file: {p.relative_to(root)}')
            copy(root,p.relative_to(root),stage)
        browser_requested=not a.no_browser
        wasm=None
        if browser_requested:
            wasm=build_browser(root,stage/'web/pkg',blood)
        if sha(lock)!=lock_hash:raise ValueError('package lock changed during build')
        # Launcher owns the packaged public asset root; flags remain available.
        launch='#!/bin/sh\nset -eu\nroot=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)\ncd "$root"\n'
        if browser_requested:launch+='exec "$root/bin/hopper-server-blood" --root "$root" --blood-web-starter-dir "$root/web/pkg" "$@"\n'
        else:launch+='exec "$root/bin/hopper-server-blood" --root "$root" "$@"\n'
        write(stage/'hopper-server',launch,0o755)
        if not a.server_only:
            copy(root,'scripts/survey.py',stage)
            cli='#!/bin/sh\nset -eu\nroot=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)\nif [ "${1:-}" = server ]; then shift; exec "$root/hopper-server" "$@"; fi\n'
            for name,b in sorted(BACKENDS.items()):cli+=f'export {name}="$root/bin/{b}"\n'
            cli+='unset HOPPER_RUST_BIN HOPPER_RUST_SERVER_BIN\nexec "$root/bin/hopper-blood" "$@"\n'
            write(stage/'hopper',cli,0o755)
        shutil.copyfile(Path(__file__).resolve(),stage/'verify-bundle.py')
        (stage/'verify-bundle.py').chmod(0o644)
        write(stage/'README.txt','Native Hopper/Blood local server bundle. No Rust/Cargo/wasm-bindgen runtime.\n'
              'Verify complete directory: python3 verify-bundle.py verify .\n'
              'Run: ./hopper-server --listen 127.0.0.1:8080 --no-cache\n'
              'Add --live-modrinth only for explicit allowlisted live checking.\n'
              'Optional --trusted-cloudflare-proxy only behind a private trusted ingress. Do not expose publicly.\n'
              'Browser checker/starter remains a restricted implementation; original behavior gaps remain explicit.\n'
              'If CLI included: ./hopper builds; unsupported compatibility routes fail closed without Rust.\n'
              'Survey: python3 scripts/survey.py --hopper ./hopper ... (explicit external operation).\n'
              'Restart server to adopt updated mapping/assets; do not modify the verified bundle unnoticed.\n')
        manifest={'schema':1,'blood':VERSION,'arch':arch,'target':arch+'-unknown-linux-gnu','package_lock_sha256':lock_hash,
                  'with_cli':not a.server_only,'browser':browser_requested,'wasm_contract':wasm,
                  'boundary':'local verified output only; no public deploy or registry release; no Rust runtime in bundle',
                  'files':inventory(stage)}
        write(stage/'BUNDLE.json',json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
        verify(stage)
        if out.exists() or out.is_symlink():raise ValueError('destination appeared during build')
        stage.rename(out)
    if a.archive:archive_bundle(out,a.archive)
    print(json.dumps({'bundle':str(out),'arch':arch,'browser':browser_requested,'with_cli':not a.server_only,'files':len(manifest['files']),'archive':str(a.archive) if a.archive else None},indent=2))
def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True);b=sub.add_parser('build');b.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[2]);b.add_argument('--out',type=Path,required=True);b.add_argument('--archive',type=Path);b.add_argument('--blood',default=os.environ.get('BLOOD','blood'));b.add_argument('--no-browser',action='store_true');b.add_argument('--server-only',action='store_true');v=sub.add_parser('verify');v.add_argument('bundle',type=Path);a=p.parse_args()
    if a.action=='build':build(a)
    else:
        m=verify(a.bundle);print(f"Verified {len(m['files'])} files, {m['arch']}, Blood {m['blood']}, browser={m['browser']}, CLI={m['with_cli']}")
if __name__=='__main__':main()
