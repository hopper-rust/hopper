#!/usr/bin/env python3
"""Authenticate exact pinned Horizon SDK assets and seed a fresh private mirror state.

The stock CLI independently re-verifies the publisher signatures and pins. No
custom keys, expired/older roles records, edited lists or verification bypass.
Input files must be fetched from the public official release/distribution URLs.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import subprocess
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

PIN = 'b7fad5b4222906033b3a3621924169e9256b1eee'
TAG = 'sdk-'+PIN
REQUIRED = ('sdk.json', 'surface.json', 'calls.json', 'api-source.tar.xz',
            'build-data.tar.xz', 'api-x86_64-unknown-linux-gnu.tar.xz',
            'runtime-x86_64-unknown-linux-gnu.tar.xz')


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def signed_by(keys, signatures, message):
    valid = set()
    for key in keys:
        for signature in signatures:
            try:
                Ed25519PublicKey.from_public_bytes(base64.b64decode(key, validate=True)).verify(
                    base64.b64decode(signature, validate=True), message)
                valid.add(key)
            except InvalidSignature:
                pass
    return valid


def envelope(p, role, keys, threshold=1):
    e = json.loads(p.read_bytes())
    assert set(e) == {'payload', 'signatures'}
    payload = base64.b64decode(e['payload'], validate=True)
    signers = signed_by(keys, e['signatures'], f'horizon dist v2 {role}\n'.encode() + payload)
    assert len(signers) >= threshold, f'{p.name} has insufficient valid signatures'
    parsed = json.loads(payload)
    assert parsed['role'] == role and parsed['format'] == 2
    return parsed, sorted(signers)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=lambda s: Path(s).resolve()); p.add_argument('mirror', type=lambda s: Path(s).resolve())
    p.add_argument('new_game_home', type=lambda s: Path(s).resolve()); p.add_argument('receipt', type=lambda s: Path(s).resolve()); a=p.parse_args()
    assert subprocess.check_output(['git','-C',str(a.source),'rev-parse','HEAD'],text=True).strip()==PIN
    signer=a.source/'crates/horizon-release-sign'
    assert not subprocess.check_output(['git','-C',str(a.source),'status','--porcelain','--','crates/horizon-release-sign'],text=True).strip()
    read_lines=lambda path:[s for s in path.read_text().splitlines() if s.strip() and not s.startswith('#')]
    pinned=read_lines(signer/'release-keys.txt'); root_lines=read_lines(signer/'root-keys.txt')
    threshold=int(root_lines[0].split()[1]); root_keys=root_lines[1:]
    roles, root_signers=envelope(signer/'roles-1.json','roles',root_keys,threshold)
    assert roles['epoch']==1 and roles['root']['keys']==root_keys and roles['root']['threshold']==threshold
    signed_list=a.mirror/'dist/releases.json'
    release, dist_signers=envelope(signed_list,'releases',roles['releases'])
    assert release['epoch']==roles['epoch'] and release['seq']>=roles['floors']['releases']
    tags=[x for x in release['tags'] if x['tag']==TAG]; assert len(tags)==1
    tag=tags[0]; listed={x['name']:x for x in tag['files']}
    sdk=a.mirror/'sdks'/TAG; sums=(sdk/'SHA256SUMS').read_bytes()
    signatures=(sdk/'SHA256SUMS.sig').read_text().splitlines()
    pub_signers=signed_by(pinned,signatures,f'horizon release {TAG}\n'.encode()+sums)
    assert pub_signers and hashlib.sha256(sums).hexdigest()==tag['sums']
    expected={}
    for line in sums.decode('ascii').splitlines():
        h,n=line.split('  ',1); assert n not in expected and Path(n).name==n; expected[n]=h
    checks={}
    for n in REQUIRED:
        file=sdk/n; h=digest(file); size=file.stat().st_size
        assert expected[n]==h==listed[n]['sha256'] and size==listed[n]['size'],n
        checks[n]={'sha256':h,'bytes':size,'signed_release_and_dist_match':True}
    metadata=json.loads((sdk/'sdk.json').read_bytes()); assert metadata['build']['commit']==PIN and metadata['build']['game']=='26.4.1'
    assert metadata['package_format']==6 and metadata['toolchain']['rust']=='1.99.1'
    # Use the stock CLI's documented mirror and its ordinary private
    # authenticated list cache, with built-in signed epoch-1 roles. The release
    # envelope is copied verbatim; this is a brand-new state (no rollback).
    a.new_game_home.mkdir(mode=0o700,exist_ok=False)
    root_text=f'threshold {threshold}\n'+''.join(base64.b64encode(x).decode()+'\n' for x in sorted(base64.b64decode(k) for k in root_keys))
    root_id=hashlib.sha256(root_text.encode()).hexdigest()[:16]
    records=a.new_game_home/'cargo-horizon-mod/dist'; records.mkdir(mode=0o700,parents=True)
    state=records/root_id; state.mkdir(mode=0o700)
    # The unmodified stock snapshot treats absence of its ordinary lock file
    # as uninitialized state; provide it before installing the signed record.
    fd=os.open(state/'.lock', os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    os.close(fd)
    fd=os.open(state/'releases.json', os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'wb') as f:f.write(signed_list.read_bytes())
    result={'sdk':PIN,'game':'26.4.1','rust':'1.99.1','root_signers':root_signers,'publisher_signers':sorted(pub_signers),
            'dist_signers':dist_signers,'dist_epoch':release['epoch'],'dist_seq':release['seq'],
            'dist_issued_at':release['issued_at'],'dist_sha256':digest(signed_list),
            'signed_sdk_assets':checks,'stock_verification_not_yet_performed':True}
    a.receipt.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
