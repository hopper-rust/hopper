#!/usr/bin/env python3
"""Canonical complete regular TOML mapping identity for explicit immutable worker opt-in.
Matches checker/immutable_snapshot.blood, no trust in mtime/build ID.
No writes unless --out provided, no network or Hopper execution.
"""
import argparse,hashlib,json,os,pathlib,stat
P=pathlib.Path

def fingerprint(root):
    root=P(root).absolute();st=root.lstat()
    if not stat.S_ISDIR(st.st_mode):raise RuntimeError('immutable library root must be non-link directory')
    rows=[];seen=set();total=0;dirs=0
    for base,subdirs,files in os.walk(root,followlinks=False):
        dirs+=1
        if dirs>16384 or len(subdirs)+len(files)>65536:raise RuntimeError('immutable directory bound')
        # Exact original loader does not descend link-directory entries.
        subdirs[:]=[x for x in subdirs if not (P(base)/x).is_symlink()]
        for f in files:
            if not f.endswith('.toml'):continue
            p=P(base)/f;rel=p.relative_to(root).as_posix()
            if not rel.isascii() or not 0<len(rel)<=512 or rel in seen or '\\' in rel or ':' in rel or any(ord(c)<32 or ord(c)==127 for c in rel) or any(s in ('','.','..') for s in rel.split('/')):raise RuntimeError('nonportable/duplicate mapping path '+rel)
            if len(rows)>=16384:raise RuntimeError('immutable mapping file count bound')
            fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
            try:
                meta=os.fstat(fd)
                if not stat.S_ISREG(meta.st_mode) or meta.st_size>1<<20:raise RuntimeError('not bounded regular mapping '+rel)
                h=hashlib.sha256();n=0
                while chunk:=os.read(fd,1<<16):
                    n+=len(chunk)
                    if n>1<<20 or total+n>64<<20:raise RuntimeError('immutable mapping byte bound')
                    h.update(chunk)
                if n!=meta.st_size:raise RuntimeError('mapping changed while captured '+rel)
                total+=n
            finally:os.close(fd)
            rows.append((rel,h.hexdigest()));seen.add(rel)
    manifest=''.join(f'{len(rel)}:{rel}:{h}\n' for rel,h in sorted(rows)).encode('ascii')
    return dict(sha256=hashlib.sha256(manifest).hexdigest(),files=len(rows),bytes=total,manifest_format='sorted ASCII relative .toml path UTF8 byte length:path:exact SHA256 hex\\n',root=str(root))

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('library',type=P);p.add_argument('--out',type=P);a=p.parse_args();r=fingerprint(a.library)
 if a.out:
  with a.out.open('x') as f:json.dump(r,f,indent=2);f.write('\n')
 print(r['sha256'])
