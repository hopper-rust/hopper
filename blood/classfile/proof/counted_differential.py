#!/usr/bin/env python3
"""Test actual original Counted Read+Seek function bodies against native Blood.
Extract original bodies unchanged; only the independent oracle driver is new."""
import argparse,hashlib,json,pathlib,random,re,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument("--binary",required=True,type=pathlib.Path);p.add_argument("--upstream",required=True,type=pathlib.Path);p.add_argument("--rustc",required=True,type=pathlib.Path);p.add_argument("--out",required=True,type=pathlib.Path);a=p.parse_args()
original=(a.upstream/"core/src/limits.rs").read_text()
# The exact struct, default, original budget/error/read/end-record methods,
# then original generic Counted Read and Seek impl; exclude ZIP-only methods.
consts=original[original.index("pub(crate) const MAX_FILE"):original.index("/// What is left of each limit")]
struct=original[original.index("pub(crate) struct Limits"):original.index("impl Limits {")]
methods=original[original.index("impl Limits {"):original.index("    /// Opens a jar.")]
counted=original[original.index("pub(crate) struct Counted"):original.index("/// A jar entry's name.")]
driver=r'''
use std::io::Cursor;
fn main(){
    let a:Vec<String>=std::env::args().collect();
    let d:Vec<u8>=a[1].as_bytes().chunks(2).map(|x|u8::from_str_radix(std::str::from_utf8(x).unwrap(),16).unwrap()).collect();
    let limits=Limits::default();limits.opening.set(a[2]=="1");limits.list.set(a[3].parse().unwrap());limits.unpacked.set(a[4].parse().unwrap());limits.files.set(a[5].parse().unwrap());
    let mut cursor=Counted{jar:Cursor::new(d),limits:&limits};
    for op in &a[6..]{
        let (kind,arg)=op.split_once(':').unwrap();
        let result:Result<String>=if kind=="read"{
            let mut buf=vec![0;arg.parse().unwrap()];
            cursor.read(&mut buf).map(|n|buf[..n].iter().map(|x|format!("{x:02x}")).collect())
        } else {
            let seek=match kind{"start"=>SeekFrom::Start(arg.parse().unwrap()),"end"=>SeekFrom::End(arg.parse().unwrap()),_=>SeekFrom::Current(arg.parse().unwrap())};
            cursor.seek(seek).map(|v|v.to_string())
        };
        let(ok,out,err)=match result{Ok(s)=>("1",s,String::new()),Err(e)=>("0",String::new(),e.to_string())};
        println!("{ok}|{out}|{err}|{}|{}|{}|{}",cursor.stream_position().unwrap(),limits.list.get(),limits.unpacked.get(),limits.error());
    }
}
'''
def original_rows(ex,q):
    args=[str(ex),q["hex"],"1" if q["opening"] else "0",str(q["list"]),str(q["unpacked"]),str(q["files"])]
    for op in q["ops"]:args.append(op["kind"]+":"+str(op.get("count",0) if op["kind"] in ("start","read") else op.get("offset",0)))
    ret=[]
    for line in subprocess.check_output(args,text=True).splitlines():
        ok,out,err,pos,ls,unpacked,limit=line.split("|")
        ret.append(dict(ok=ok=="1",output=out,error=err,position=int(pos),list=int(ls),unpacked=int(unpacked),limit_error=limit))
    return ret
def native(q):return json.loads(subprocess.check_output([a.binary],input=json.dumps(q),text=True))
with tempfile.TemporaryDirectory(prefix="counted-original-") as td:
    td=pathlib.Path(td);src=td/"oracle.rs";ex=td/"oracle"
    src.write_text("use std::cell::Cell;use std::io::{Error,Read,Result,Seek,SeekFrom};\n"+consts+struct+methods+"}\n"+counted+driver)
    subprocess.run([a.rustc,"--edition=2024","-Awarnings",src,"-o",ex],check=True)
    rng=random.Random(824);cases=[];steps=0
    def row(kind,n):return {"kind":kind,"count":n} if kind in ("read","start") else {"kind":kind,"offset":n}
    def run(label,data,opening,ls,unpacked,files,ops,allow_sticky=False):
        global steps
        q=dict(hex=data.hex(),opening=opening,list=ls,unpacked=unpacked,files=files,ops=ops)
        r=original_rows(ex,q);b=native(q)
        if allow_sticky:
            assert r[:-1]==b[:-1] and r[-1]["error"]==b[-1]["error"] and r[-1]["position"]>b[-1]["position"],(label,r,b)
        else:assert r==b,(label,r,b)
        steps+=len(r)
        cases.append({"case":label,"operations":len(r),"exact":not allow_sticky,"deliberate_pre_read_sticky":allow_sticky})
    for i in range(64):
        data=bytes(rng.randrange(256) for _ in range(rng.randrange(1,128)))
        ops=[]
        for _ in range(12):
            kind=rng.choice(("read","start","end","current"))
            ops.append(row(kind,rng.randrange(0,100) if kind in ("read","start") else rng.randrange(-130,130)))
        run(f"random-{i}",data,i%2==0,8192,8192,100,ops)
    run("field-limit",b"1234",True,8192,8192,100,[row("read",4097)])
    run("directory-budget",b"abcdef",True,3,100,100,[row("read",2),row("read",2)])
    run("unpacked-budget",b"abcdef",False,100,3,100,[row("read",2),row("read",2)])
    run("after-sticky-stronger",b"abcdef",True,3,100,100,[row("read",2),row("read",2),row("read",1)],True)
    run("u64-extremes",b"",False,100,100,100,[row("start",2**64-1),row("current",1),row("current",-(2**63)),row("end",-(2**63)),row("read",1)])
    z=bytearray(56);z[:4]=b"PK\x06\x06";z[4]=44;z[32]=2
    run("zip64-file-count",z,True,8192,100,1,[row("read",56)])
    z[32]=0;z[4:12]=(44+4097).to_bytes(8,"little")
    run("zip64-field-size",z,True,8192,100,100,[row("read",56)])
    result={"original_sha256":hashlib.sha256(original.encode()).hexdigest(),"native_exact_cases":sum(x["exact"] for x in cases),"deliberate_differences":1,"operations":steps,"cases":cases,"scope":"memory-backed cursor/limits; generic streamed ZIP parser remains separate"}
    a.out.write_text(json.dumps(result,indent=2)+"\n");print({k:v for k,v in result.items() if k!="cases"})
