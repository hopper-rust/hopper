#!/usr/bin/env python3
"""Fetch only the pinned official Linux mod SDK assets and verify the publisher signature."""
import argparse, base64, hashlib, json, os, pathlib, shutil, tarfile, urllib.request
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

PIN = '814d486a73389a36d02a4e5b1e04e43edd13a439'
TAG = 'sdk-' + PIN
BASE = 'https://github.com/sunrise-org/sunrise/releases/download/' + TAG + '/'
# From the official pinned crates/sunrise-release-sign/release-keys.txt. This pin is not trusted from the download itself.
PUBLIC_KEY = 'r53xb3cuafGxZSicLz06KC+xXp9NJdPH8snNmXo5pAc='
ASSETS = ('sdk.json', 'surface.json', 'api-source.tar.xz', 'api-x86_64-unknown-linux-gnu.tar.xz',
          'runtime-x86_64-unknown-linux-gnu.tar.xz', 'build-data.tar.xz', 'tool-x86_64-unknown-linux-gnu.tar.xz')

def fetch(dir, name, limit):
    f = dir / name
    if f.is_file():
        if f.stat().st_size > limit:
            raise ValueError(f'{name}: oversized existing file')
        return f
    tmp = dir / (name + '.part')
    req = urllib.request.Request(BASE + name, headers={'User-Agent': 'Hopper-Sunrise-SDK-proof/1'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r, tmp.open('wb') as w:
            n=0
            for chunk in iter(lambda:r.read(1024*1024), b''):
                n += len(chunk)
                if n>limit: raise ValueError(f'{name}: exceeds download limit')
                w.write(chunk)
        tmp.replace(f)
    finally:
        tmp.unlink(missing_ok=True)
    return f

def sha256(path):
    with path.open('rb') as f: return hashlib.file_digest(f, 'sha256').hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=pathlib.Path)
    args=parser.parse_args(); p=args.cache.resolve(); d=p/'sdks'/TAG; d.mkdir(parents=True,exist_ok=True)
    sums=fetch(d,'SHA256SUMS',64*1024).read_bytes(); sig=fetch(d,'SHA256SUMS.sig',16*1024).read_text()
    key=Ed25519PublicKey.from_public_bytes(base64.b64decode(PUBLIC_KEY,validate=True))
    msg=f'horizon release {TAG}\n'.encode()+sums
    # This pinned release has exactly one known signature.
    key.verify(base64.b64decode(sig.strip(),validate=True),msg)
    records={}
    for line in sums.decode('ascii').splitlines():
        digest,name=line.split('  ',1)
        if len(digest)!=64 or pathlib.PurePosixPath(name).name!=name or name in records:
            raise ValueError('invalid signed checksum list')
        records[name]=digest
    for name in ASSETS:
        f=fetch(d,name,200*1024*1024)
        if sha256(f)!=records[name]: raise ValueError(f'{name}: signed digest mismatch')
        print(f'{name}: verified {records[name]}')
    sdk=json.loads((d/'sdk.json').read_bytes())
    assert sdk['build']['commit']==PIN and sdk['build']['game']=='26.3' and sdk['toolchain']['rust']=='1.99.1' and sdk['package_format']==6
    for name in ASSETS:
        if name in sdk['assets']:
            assert sdk['assets'][name]['sha256']==records[name] and sdk['assets'][name]['size']==(d/name).stat().st_size
    # No whole archive extraction or untrusted executable. Only the authenticated stock tool.
    dst=p/'tool'/'cargo-sunrise-mod'; dst.parent.mkdir(exist_ok=True)
    with tarfile.open(d/'tool-x86_64-unknown-linux-gnu.tar.xz','r:xz') as tar:
        member=tar.getmember('./cargo-sunrise-mod')
        if not member.isfile() or not 0 < member.size < 100*1024*1024:
            raise ValueError('unexpected tool archive member')
        with tar.extractfile(member) as r, dst.open('wb') as w: shutil.copyfileobj(r,w)
        dst.chmod(0o755)
    print('Verified pinned Sunrise signed SDK mirror:', d)
    print('Tool:', dst)

if __name__=='__main__': main()
