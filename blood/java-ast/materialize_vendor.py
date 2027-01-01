#!/usr/bin/env python3
"""Materialize the exact C source inputs pinned by the original Hopper Cargo.lock.

Uses Python's standard library and a verified bundled archive, not Cargo/Rust.
If the bundled archive is absent, the verified original crate archives and
tracked original top-level MIT notices can serve as a reconstruction source.
"""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import io
import tarfile
import urllib.request

ROOT = Path(__file__).resolve().parent
LOCK = ROOT / "vendor-files.sha256"
BUNDLE = ROOT / "vendor-sources.tar.gz"
BUNDLE_SHA256 = "690ab9e1a1afc20d263b1d6ee657b99c4b403f5d3701e844ccd20049ee1f2711"
CRATES = {
    ("tree-sitter","0.25.10"): (
        "78f873475d258561b06f1c595d93308a7ed124d9977cb26b148c2084a4a3cc87",
        "vendor/tree-sitter",
    ),
    ("tree-sitter-java","0.23.5"): (
        "0aa6cbcdc8c679b214e616fd3300da67da0e492e066df01bcf5a5921a71e90d6",
        "vendor/java",
    ),
}
MAX_ARCHIVE = 4 * 1024 * 1024

def digest(data):
    return hashlib.sha256(data).hexdigest()

def read_lock():
    out={}
    for line in LOCK.read_text(encoding="utf-8").splitlines():
        sha,name=line.split("  ",1)
        p=PurePosixPath(name)
        if len(sha)!=64 or any(c not in "0123456789abcdef" for c in sha) or p.is_absolute() or ".." in p.parts or not name.startswith("vendor/") or name in out:
            raise ValueError(f"invalid source lock entry {line!r}")
        out[name]=sha
    return out

def verified(name,expected):
    path=ROOT/name
    return path.is_file() and not path.is_symlink() and digest(path.read_bytes())==expected

def crate_bytes(name,version,sha,dirs):
    filename=f"{name}-{version}.crate"
    for d in dirs:
        p=d/filename
        if p.is_file():
            data=p.read_bytes()
            break
    else:
        url=f"https://static.crates.io/crates/{name}/{filename}"
        print(f"Downloading pinned {url}")
        with urllib.request.urlopen(url,timeout=60) as r:
            data=r.read(MAX_ARCHIVE+1)
    if len(data)>MAX_ARCHIVE or digest(data)!=sha:
        raise ValueError(f"{filename}: crate checksum mismatch")
    return data

def write_pinned(name,expected,contents):
    if digest(contents)!=expected:
        raise ValueError(f"Source checksum mismatch: {name}")
    target=ROOT/name
    if target.is_symlink() or any(a.is_symlink() for a in target.parents if a==ROOT or ROOT in a.parents):
        raise ValueError(f"Refusing symlink destination {target}")
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(contents)

def bundled_sources(expected):
    data=BUNDLE.read_bytes()
    if len(data)>MAX_ARCHIVE or digest(data)!=BUNDLE_SHA256:
        raise ValueError("Bundled source archive checksum mismatch")
    with tarfile.open(fileobj=io.BytesIO(data),mode="r:gz") as archive:
        regular = [m.name for m in archive if m.isreg()]
        if len(regular)!=len(expected) or set(regular)!=set(expected):
            raise ValueError("Bundled source archive inventory mismatch")
        for name,sha in expected.items():
            item=archive.getmember(name)
            if not item.isreg() or item.size>MAX_ARCHIVE:
                raise ValueError(f"Invalid bundle member: {name}")
            f=archive.extractfile(item)
            if f is None: raise ValueError(f"Missing regular file {name}")
            write_pinned(name,sha,f.read(MAX_ARCHIVE+1))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--crate-dir",type=Path,action="append",default=[],help="local verified .crate archive cache, may repeat")
    parser.add_argument("--verify-only",action="store_true",help="no network or writes")
    args=parser.parse_args()
    expected=read_lock()
    if args.verify_only:
        bad=[name for name,sha in expected.items() if not verified(name,sha)]
        if bad: raise SystemExit("Missing or mismatched source files: "+", ".join(bad))
        print(f"Verified {len(expected)} vendor files")
        return
    if all(verified(name,sha) for name,sha in expected.items()):
        print(f"Verified {len(expected)} vendor files")
        return
    if BUNDLE.is_file():
        bundled_sources(expected)
        if not all(verified(name,sha) for name,sha in expected.items()):
            raise ValueError("Bundled source verification failed")
        print(f"Verified/materialized {len(expected)} pinned vendor files from offline archive")
        return
    for name,sha in expected.items():
        if name in ("vendor/tree-sitter/LICENSE","vendor/java/LICENSE") and not verified(name,sha):
            raise SystemExit(f"Original license notice missing or changed: {name}")
    for (name,version),(sha,dest) in CRATES.items():
        selected={path:hashval for path,hashval in expected.items()
                  if path.startswith(dest+"/") and path!=dest+"/LICENSE"}
        if all(verified(path,hashval) for path,hashval in selected.items()):
            continue
        data=crate_bytes(name,version,sha,args.crate_dir)
        prefix=f"{name}-{version}/"
        with tarfile.open(fileobj=io.BytesIO(data),mode="r:gz") as archive:
            for destpath,hashval in selected.items():
                source=prefix+destpath[len(dest)+1:]
                item=archive.getmember(source)
                if not item.isreg() or item.size>MAX_ARCHIVE:
                    raise ValueError(f"Invalid pinned archive member: {source}")
                f=archive.extractfile(item)
                if f is None: raise ValueError(f"Missing regular file {source}")
                contents=f.read(MAX_ARCHIVE+1)
                write_pinned(destpath,hashval,contents)
    bad=[name for name,sha in expected.items() if not verified(name,sha)]
    if bad: raise SystemExit("Missing or mismatched source files: "+", ".join(bad))
    print(f"Verified/materialized {len(expected)} pinned vendor files")
if __name__=="__main__":
    main()
