#!/usr/bin/env python3
"""Compare actual native classfile structural inventory to official javap.
Only authored fixture classes are examined; no third-party code is read."""
import argparse, hashlib, json, pathlib, re, struct, subprocess, tempfile, zipfile

def call(binary, data):
    r=subprocess.run([binary],input=data,capture_output=True,timeout=15)
    if r.returncode: raise RuntimeError(r.stderr.decode(errors="replace"))
    return json.loads(r.stdout)

def javap_methods(text):
    methods=[];current=None;switch=None
    for line in text.splitlines():
        if line.strip()=="Code:":
            current=[];methods.append(current);switch=None
            continue
        # javap -c -s emits indented instruction rows; switch rows are deeper.
        match=re.match(r'^\s+(\d+):\s+([a-z][a-z0-9_]*)(?:\s+(.*))?$',line)
        if current is not None and match:
            pc,op,arg=match.groups(); inst={"pc":int(pc),"mnemonic":op,"targets":[]}
            current.append(inst);switch=None
            if op.startswith("if") or op in ("goto","goto_w"):
                inst["targets"]=[int(arg.split()[0])]
            if op in ("tableswitch","lookupswitch"): switch=inst
            continue
        if switch is not None:
            case=re.match(r'^\s+(?:-?\d+|default):\s+(\d+)\s*$',line)
            if case: switch["targets"].append(int(case.group(1)))
            if line.strip()=="}": switch=None
    return methods

def compare(binary,javap,path,data,label):
    got=call(binary,data)
    text=subprocess.check_output([javap,"-c","-p","-s",str(path)],text=True)
    expected=javap_methods(text)
    actual=[m["layout"]["instructions"] for m in got["methods"] if m["layout"] is not None]
    assert len(actual)==len(expected),(label,len(actual),len(expected))
    edges=0;instructions=0
    for a,b in zip(actual,expected):
        assert [i["pc"] for i in a]==[i["pc"] for i in b],(label,a,b)
        for x,y in zip(a,b):
            assert sorted(x["branch_targets"])==sorted(y["targets"]),(label,x,y)
            edges+=len(x["branch_targets"]);instructions+=1
    return {"name":label,"sha256":hashlib.sha256(data).hexdigest(),"methods":len(actual),
            "instructions":instructions,"explicit_edges":edges,
            "exception_regions":sum(len(m["exceptions"]) for m in got["methods"]),
            "wide":sum(i["opcode"]==196 for a in actual for i in a),
            "switches":sum(i["opcode"] in (170,171) for a in actual for i in a)}

def minimal_class(code, max_locals=1, flags=0x0009, duplicate_code=False):
    # Fresh minimal authored byte-level negative fixture, no disassembly input.
    u2=lambda n:struct.pack(">H",n)
    u4=lambda n:struct.pack(">I",n)
    utf=lambda x:b"\x01"+u2(len(x))+x
    cp=[utf(b"LayoutNegative"),b"\x07"+u2(1),utf(b"java/lang/Object"),b"\x07"+u2(3),utf(b"f"),utf(b"()V"),utf(b"Code")]
    header=b"\xca\xfe\xba\xbe"+u2(0)+u2(69)+u2(len(cp)+1)+b"".join(cp)
    body=u2(0x0021)+u2(2)+u2(4)+u2(0)+u2(0)+u2(1)
    contents=u2(2)+u2(max_locals)+u4(len(code))+code+u2(0)+u2(0)
    attr=u2(7)+u4(len(contents))+contents
    return header+body+u2(flags)+u2(5)+u2(6)+u2(2 if duplicate_code else 1)+attr*(2 if duplicate_code else 1)+u2(0)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--binary",required=True);p.add_argument("--jdk",required=True,type=pathlib.Path)
    p.add_argument("--fixture-root",action="append",type=pathlib.Path,default=[])
    p.add_argument("--out",type=pathlib.Path,required=True);args=p.parse_args()
    javap=args.jdk/"bin/javap";javac=args.jdk/"bin/javac"
    with tempfile.TemporaryDirectory(prefix="hopper-layout-") as td:
        root=pathlib.Path(td)
        source=root/"LayoutFixture.java"
        # Nonconstant locals keep >255 local slots live; javac emits WIDE.
        locals_="".join(f"int n{i}=x+{i};" for i in range(270))
        use="+".join(f"n{i}" for i in range(270))
        source.write_text(
            "public final class LayoutFixture { static long l=1234567890123L;"
            "static double d=2.5; static int dense(int n){switch(n){case 0:return 2;case 1:return 3;case 2:return 4;default:return 0;}}"
            "static int sparse(int n){switch(n){case -999:return 1;case 999:return 2;default:return 0;}}"
            "static int except(int n){try{return 100/n;}catch(ArithmeticException e){return -1;}}"
            "static int wide(int x){"+locals_+"n269++;return "+use+";}"
            "static int flow(int n){int s=0;while(n>0){s+=n--;if(s>100)break;}return s;}"
            "static Object array(){return new int[2][3];}"
            "static Runnable lambda(){return ()->System.out.println(\"hello\");}"
            "static synchronized int sync(){return 3;} }")
        subprocess.run([javac,"--release","25","-g","-d",str(root),str(source)],check=True)
        custom=root/"LayoutFixture.class";data=custom.read_bytes()
        rows=[compare(args.binary,javap,custom,data,"authored-layout-wide-switch-exception")]
        assert rows[0]["wide"]>0 and rows[0]["switches"]==2 and rows[0]["exception_regions"]>0
        for n,fixture_root in enumerate(args.fixture_root):
            for jar in sorted(fixture_root.rglob("original.jar")):
                with zipfile.ZipFile(jar) as z:
                    for name in sorted(z.namelist()):
                        if not name.endswith(".class"):continue
                        raw=z.read(name); tmp=root/"Input.class";tmp.write_bytes(raw)
                        rows.append(compare(args.binary,javap,tmp,raw,f"fixture-set-{n}/{jar.relative_to(fixture_root)}/{name}"))
        negatives=[]
        for name,raw in [("empty",b""),("truncated-magic",data[:3]),("truncated-pool",data[:30]),("truncated-middle",data[:len(data)//2]),("truncated-end",data[:-1]),("trailing",data+b"\0"),("invalid-magic",b"bad!"+data[4:]),("unsupported-major",data[:6]+b"\0\x01"+data[8:]),
                ("constant-pool-wrong-tag",minimal_class(b"\xb2\x00\x01\xb1")),
                ("constant-pool-out-of-range",minimal_class(b"\x12\xff\xb1")),
                ("local-oob",minimal_class(b"\x15\x01\xb1")),
                ("category2-local-oob",minimal_class(b"\x1e\xb1")),
                ("duplicate-code",minimal_class(b"\xb1",duplicate_code=True)),
                ("abstract-code",minimal_class(b"\xb1",flags=0x0401))]:
            result=subprocess.run([args.binary],input=raw,capture_output=True,timeout=15)
            assert result.returncode!=0 and not result.stdout,(name,result)
            negatives.append(name)
        result={"oracle":subprocess.check_output([javap,"-version"],text=True).strip(),
                "scope":"exact instruction offsets and explicit branch target multisets, normal CFG only; not JVM type verification",
                "class_count":len(rows),"methods":sum(r["methods"] for r in rows),
                "instructions":sum(r["instructions"] for r in rows),"explicit_edges":sum(r["explicit_edges"] for r in rows),
                "negatives":negatives,"rows":rows}
        args.out.write_text(json.dumps(result,indent=2)+"\n");print(json.dumps({k:v for k,v in result.items() if k!="rows"},indent=2))
if __name__=="__main__":main()
