#!/usr/bin/env python3
"""Append the fixed original public site resources to a native Hopper/Blood Linux ELF.

This is an offline packaging step, not an installer or an authenticity signature.
It never executes its input, follows no resource symlinks, and never overwrites the
output. The resulting server needs a mapping library, not loose site files.
"""
from __future__ import annotations
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import stat
import struct
import tempfile

MAGIC = b'HOPSITE1'
MIB = 1 << 20
CAP = 192 * MIB
PAGES = ('index.html', 'docs.html', 'auto-porter.html', 'library.html',
         'survey.html', 'roadmap.html', 'not-found.html', 'nav.html',
         'footer.html', 'site.css', 'check-worker.js')
FILES = [(f'server/static/{name}', 2 * MIB) for name in PAGES] + [
    ('server/static/security.txt', MIB),
    ('assets/logo.png', 8 * MIB), ('assets/og.png', 8 * MIB),
    ('ROADMAP.md', 2 * MIB), ('survey/all/survey.json', 64 * MIB),
    ('LICENSE', MIB), ('web/pkg/hopper_web.js', 8 * MIB),
    ('web/pkg/hopper_web_bg.wasm', 64 * MIB),
]

def read_public(root: Path, name: str, limit: int) -> bytes:
    # The source root is explicitly selected and trusted. Fixed descendants,
    # not request text, become paths. Refuse accidental symlink substitutions.
    p = root
    for component in Path(name).parts:
        p = p / component
        if p.is_symlink():
            raise ValueError(f'Symlink not accepted for {name}')
    fd = os.open(p, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as f:
        st = os.fstat(f.fileno())
        if not stat.S_ISREG(st.st_mode) or st.st_size > limit:
            raise ValueError(f'Not a bounded regular resource: {name}')
        result = f.read(limit + 1)
        if len(result) != st.st_size or len(result) > limit:
            raise ValueError(f'Incomplete or oversized resource: {name}')
    return result

def pack(binary: Path, root: Path, out: Path, mode: int, web_dir: Path | None) -> int:
    if mode not in (0,1,2,3) or (mode == 0) != (web_dir is None):
        raise ValueError('Inconsistent browser selection')
    if out.exists() or out.is_symlink():
        raise FileExistsError(f'Output must be new: {out}')
    if binary.is_symlink() or not binary.is_file() or not os.access(binary,os.X_OK):
        raise ValueError('Input must be a trusted executable regular file')
    if root.is_symlink() or not root.is_dir() or (web_dir is not None and (web_dir.is_symlink() or not web_dir.is_dir())):
        raise ValueError('Source and optional browser paths must be trusted directories')
    fd, tmp_name = tempfile.mkstemp(prefix='.hopper-public-',dir=out.parent)
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd,'wb') as dest, binary.open('rb') as src:
            h = src.read(20)
            if len(h) != 20 or h[:6] != b'\x7fELF\x02\x01' or int.from_bytes(h[18:20],'little') not in (62,183):
                raise ValueError('Expected x86-64 or AArch64 little-endian Linux ELF')
            src.seek(-16, os.SEEK_END)
            if src.read(8) == MAGIC:
                raise ValueError('Executable already has a public site pack')
            src.seek(0)
            shutil.copyfileobj(src,dest)
            start = dest.tell()
            dest.write(bytes([mode]))
            for name, limit in FILES:
                if name.startswith('web/pkg/'):
                    body = b'' if web_dir is None else read_public(web_dir, Path(name).name, limit)
                    if web_dir is not None:
                        if name.endswith('.js') and not body.decode('utf-8').strip():
                            raise ValueError('Empty browser JavaScript')
                        if name.endswith('.wasm') and not body.startswith(b'\0asm\1\0\0\0'):
                            raise ValueError('Missing browser WASM v1 header')
                else:
                    body = read_public(root,name,limit)
                dest.write(struct.pack('<Q',len(body)))
                dest.write(hashlib.sha256(name.encode('ascii')).digest())
                dest.write(hashlib.sha256(body).digest())
                dest.write(body)
            size = dest.tell() - start
            if size > CAP:
                raise ValueError('Embedded public site exceeds the total byte limit')
            dest.write(MAGIC + struct.pack('<Q',size))
            os.fchmod(dest.fileno(),0o755)
        os.link(tmp,out)
        return size
    finally:
        tmp.unlink(missing_ok=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--server',type=Path,required=True)
    parser.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--out',type=Path,required=True)
    choices=parser.add_mutually_exclusive_group()
    for key in ('stock-web','blood-check-web','blood-starter-web'):
        choices.add_argument('--'+key,type=Path,metavar='DIR')
    a=parser.parse_args()
    mode,folder=next(((i,p) for i,p in enumerate((None,a.stock_web,a.blood_check_web,a.blood_starter_web)) if p is not None),(0,None))
    size=pack(a.server,a.source,a.out,mode,folder)
    print(f'Packed {size} public-resource bytes. Start with --embedded-site --library PATH.')
if __name__=='__main__':
    main()
