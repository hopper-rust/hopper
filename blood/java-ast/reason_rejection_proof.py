#!/usr/bin/env python3
"""Check original generic reason helper directly and preserve exact UTF-8 payloads."""
import argparse, hashlib, json, pathlib, re, subprocess, tempfile

p=argparse.ArgumentParser();p.add_argument("--rustc",default="rustc");p.add_argument("--out",type=pathlib.Path,required=True);a=p.parse_args()
root=pathlib.Path(__file__).resolve().parents[2]
src=(root/"core/src/convert/classes.rs").read_text()
fn=re.search(r"fn no<T>\(why: impl Into<String>\) -> Res<T> \{\s*Err\(why.into\(\)\)\s*\}",src).group()
with tempfile.TemporaryDirectory() as d:
 d=pathlib.Path(d)
 (d/"oracle.rs").write_text('type Res<T> = Result<T,String>;\n'+fn+'''
fn main() {
    let a=no::<i64>("unknown class: Ω").unwrap_err();
    let b=no::<Vec<String>>("").unwrap_err();
    let c=no::<()>("nullable / parse recovery").unwrap_err();
    for s in [a,b,c] { println!("{}",s); }
}
''')
 subprocess.run([a.rustc,str(d/"oracle.rs"),"-o",str(d/"oracle")],check=True)
 expected=subprocess.check_output([str(d/"oracle")],text=True).splitlines()
 assert expected==["unknown class: Ω","","nullable / parse recovery"]
a.out.write_text(json.dumps({"original_function_sha256":hashlib.sha256(fn.encode()).hexdigest(),"original_reason_values":expected,"native_reference_test":"original reason-bearing polymorphic class rejection preserves exact text","native_actual_writer_test":"native class method rejection returns reason through actual writer","scope":"Exact reason-bearing helper, not arbitrary unsupported AST coverage or new user-facing TODO diagnostics."},ensure_ascii=False,indent=2)+"\n")
print("3 exact original generic reason tests")
