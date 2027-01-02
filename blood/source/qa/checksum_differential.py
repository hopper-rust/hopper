#!/usr/bin/env python3
"""Literal original Rust FNV cache trailer vs native Blood, exact bytes."""
import argparse,hashlib,json,pathlib,random,subprocess,tempfile
if not __debug__:
 raise SystemExit("Checksum differential verification requires Python assertions; remove -O/PYTHONOPTIMIZE")
p=argparse.ArgumentParser();p.add_argument("--binary",required=True,type=pathlib.Path);p.add_argument("--upstream",required=True,type=pathlib.Path);p.add_argument("--rustc",required=True,type=pathlib.Path);p.add_argument("--out",required=True,type=pathlib.Path);a=p.parse_args()
binary=a.binary.resolve(strict=True)
source=(a.upstream/"core/src/jars.rs").read_text()
start=source.index("fn checksum(");end=source.index("\n}",start)+2
fn=source[start:end]
with tempfile.TemporaryDirectory(prefix="hopper-checksum-") as d:
 root=pathlib.Path(d);src=root/"oracle.rs";exe=root/"oracle"
 src.write_text(fn+'\nuse std::io::Read;fn main(){let mut b=Vec::new();std::io::stdin().read_to_end(&mut b).unwrap();for x in checksum(&b){print!("{x:02x}");}println!();}')
 subprocess.run([a.rustc,"--edition=2024",src,"-O","-o",exe],check=True)
 rng=random.Random(611);data=[b"",b"hello",b"slim",bytes(range(256)),b"\x00"*1000,b"\xff"*1000]
 data += [bytes(rng.randrange(256) for _ in range(n)) for n in [1,2,3,7,8,9,16,32,127,256,511,1024,2048,4096]*3]
 rows=[]
 for i,b in enumerate(data):
  r=subprocess.check_output([exe],input=b).strip().decode();n=subprocess.check_output([binary],input=b).strip().decode();assert r==n,(i,r,n);rows.append({"bytes":len(b),"input_sha256":hashlib.sha256(b).hexdigest(),"trailer_le":n})
 result={"original_function_sha256":hashlib.sha256(fn.encode()).hexdigest(),"exact":len(rows),"rows":rows,"scope":"FNV corruption checksum only, not original SHA512 authentication"}
 a.out.write_text(json.dumps(result,indent=2)+"\n");print("exact",len(rows))
