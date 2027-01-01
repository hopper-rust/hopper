#!/usr/bin/env python3
"""Compile and run real Java switch class output from both Hopper implementations.

Inputs are original synthetic Java source; no decompilation or SDK is needed.
The Rust executable must be the unchanged original Hopper CLI, not a fallback
inside the Blood converter. Both executables receive the same source text.
"""

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


parser = argparse.ArgumentParser()
parser.add_argument("--rust", type=Path, required=True)
parser.add_argument("--blood", type=Path, required=True)
parser.add_argument("--upstream", type=Path, required=True)
parser.add_argument("--rustc", required=True)
args = parser.parse_args()
rust = args.rust.resolve()
blood = args.blood.resolve()
upstream = args.upstream.resolve()

# name, Java declarations, generated Rust expression, expected Rust Debug text
cases = [
    (
        "int_alternatives",
        "static int f(int n) {return switch(n) {default -> 9; case 1,-2 -> n+3; case 4 -> 8;};}",
        "[Demo::f(1), Demo::f(-2), Demo::f(4), Demo::f(0), Demo::f(i32::MIN)]",
        "[4, 1, 8, 9, 9]",
    ),
    (
        "string_alternatives",
        'static String f(String s) {String label = switch(s) {case "a", "é" -> s; case "" -> "empty"; default -> "other";};return label;}',
        '[Demo::f("a"), Demo::f("é"), Demo::f(""), Demo::f("missing")]',
        '["a", "é", "empty", "other"]',
    ),
    (
        "owned_string_selector",
        'static int f(String s) {return switch(s+"!") {case "a!" -> 12; case "b!" -> 13; default -> 0;};}',
        '[Demo::f("a"), Demo::f("b"), Demo::f(""), Demo::f("a!")]',
        "[12, 13, 0, 0]",
    ),
    (
        "narrow_selector",
        "static int f(byte n) {return switch(n) {case -128,127 -> 1; default -> 2;};}",
        "[Demo::f(-128), Demo::f(127), Demo::f(0)]",
        "[1, 1, 2]",
    ),
    (
        "nested_value",
        "static int f(int n) {return 1+switch(n) {case 0 -> switch(n) {case 0 -> 3;default -> 4;};default -> 5;};}",
        "[Demo::f(0), Demo::f(1), Demo::f(-7)]",
        "[4, 6, 6]",
    ),
    (
        "float_arm_width",
        "static float f(int n) {return switch(n) {case 0 -> 0.1f;default -> 0.2f;};}",
        "[Demo::f(0).to_bits(), Demo::f(1).to_bits()]",
        "[1036831949, 1045220557]",
    ),
    (
        "once_and_lazy",
        "private static int calls; static int hit(int x){calls++; return x;} static int f(int n){return switch(hit(n)){case 0 -> hit(11);default -> hit(22);};} static int count(){return calls;}",
        "{ let a=Demo::f(0); let b=Demo::count(); let c=Demo::f(1); (a,b,c,Demo::count()) }",
        "(11, 2, 22, 4)",
    ),
    (
        "statement_local_blocks",
        "static int f(int n){int s=0; switch(n){case 1,-2 -> s+=3;case 0 -> {int x=2;s+=x;} default -> s=5;}return s;}",
        "[Demo::f(1), Demo::f(-2), Demo::f(0), Demo::f(9)]",
        "[3, 3, 2, 5]",
    ),
    (
        "statement_missing_default",
        "static int f(int n){int s=1;if(n>0) switch(n){case 1 -> s=9;} else s=7;return s;}",
        "[Demo::f(1), Demo::f(2), Demo::f(0)]",
        "[9, 1, 7]",
    ),
    (
        "statement_instance_mutation",
        "private int score=0; int f(short n){switch(n){case 0 -> score++;default -> {score=2;}}return score;}",
        "{ let mut demo=Demo::new(); [demo.f(0),demo.f(0),demo.f(-1),demo.f(0)] }",
        "[1, 2, 2, 3]",
    ),
    (
        "statement_all_return",
        'static int f(String s){switch(s){default -> {return 2;} case "é", "x" -> {return 1;}}}',
        '[Demo::f("é"), Demo::f("x"), Demo::f("missing")]',
        "[1, 1, 2]",
    ),
    (
        "statement_once_and_lazy",
        "private static int calls; static int next(int x){calls++;return x;} static void mark(int x){calls+=x;} static int f(int n){switch(next(n)){case 1 -> mark(10);default -> mark(100);}return calls;}",
        "[Demo::f(1), Demo::f(0)]",
        "[11, 112]",
    ),
    (
        "statement_string_reassignment",
        'static String f(String s){String label=s+"!";switch(label){case "x!" -> label="changed";default -> label=label+"?";}return label;}',
        '[Demo::f("x"), Demo::f("y"), Demo::f("")]',
        '["changed", "y!?", "!?"]',
    ),
    (
        "statement_nested",
        "static int f(int n){int x=0;switch(n){case 1 -> {switch(n+1){case 2 -> x=3;default -> x=4;}}default -> x=5;}return x;}",
        "[Demo::f(1), Demo::f(0)]",
        "[3, 5]",
    ),
    (
        "colon_stacked_and_final",
        "static int f(int n){int x=1;switch(n){case 0:case 2:x+=3;break;case 1:x++;break;default:x=7;}return x;}",
        "[Demo::f(0), Demo::f(1), Demo::f(2), Demo::f(-9)]",
        "[4, 2, 4, 7]",
    ),
    (
        "colon_default_shared",
        "static int f(int n){int x=1;switch(n){default:case 0:x++;break;case 1:x=3;}return x;}",
        "[Demo::f(0), Demo::f(1), Demo::f(2)]",
        "[2, 3, 2]",
    ),
    (
        "colon_scoped_blocks",
        "static int f(int n){int x=1;switch(n){case 0:{int y=3;x+=y;break;}default:{x=7;}}return x;}",
        "[Demo::f(0), Demo::f(1)]",
        "[4, 7]",
    ),
    (
        "colon_returns",
        'static int f(String s){switch(s){case "é":return 1;case "b":return 2;default:return 3;}}',
        '[Demo::f("é"), Demo::f("b"), Demo::f("")]',
        "[1, 2, 3]",
    ),
    (
        "colon_missing_default_empty_final",
        "static int f(short n){int x=0;switch(n){case 0:x++;break;case -1:}return x;}",
        "[Demo::f(0), Demo::f(-1), Demo::f(2)]",
        "[1, 0, 0]",
    ),
    (
        "colon_break_does_not_exit_loop",
        "static int f(int n){int x=0;for(int i=0;i<n;i++){switch(i){case 0:x+=10;break;case 1:break;default:x++;}x+=2;}return x;}",
        "[Demo::f(0), Demo::f(1), Demo::f(2), Demo::f(3)]",
        "[0, 12, 14, 17]",
    ),
    (
        "colon_once_and_lazy",
        "private static int calls; static int hit(int x){calls++;return x;} static void mark(int x){calls+=x;} static int f(int n){switch(hit(n)){case 0:case 1:mark(10);break;default:mark(100);}return calls;}",
        "[Demo::f(1), Demo::f(2)]",
        "[11, 112]",
    ),
    (
        "colon_decrement_instance",
        "private int score=3; int f(byte n){switch(n){case -128:score--;break;case 0:score=7;break;default:}return score;}",
        "{let mut d=Demo::new(); [d.f(-128),d.f(1),d.f(0),d.f(-128)]}",
        "[2, 2, 7, 6]",
    ),
]

# These are deliberate fail-closed restrictions, not Java support claims.
refusals = {
    "colon_yield": "static int f(int n){return switch(n){case 0: yield 1; default: yield 2;};}",
    "block_yield": "static int f(int n){return switch(n){case 0 -> {yield 1;} default -> 2;};}",
    "duplicate_zero": "static int f(int n){return switch(n){case 0 -> 1;case -0 -> 2;default -> 3;};}",
    "missing_default": "static int f(int n){return switch(n){case 0 -> 1;};}",
    "mixed_numeric_arms": "static double f(int n){return switch(n){case 0 -> 1;default -> 2.0;};}",
    "null_label": "static int f(String n){return switch(n){case null -> 1;default -> 2;};}",
    "range_violation": "static int f(byte n){return switch(n){case 128 -> 1;default -> 2;};}",
    "colon_fallthrough": "static int f(int n){switch(n){case 0:n++;default:n--;}return n;}",
    "colon_shared_declaration": "private static int x; static int f(int n){switch(n){case 0:int x=1;break;default:x++;}return x;}",
    "colon_conditional_break": "static int f(int n){switch(n){case 0:if(n==0)break;default:n++;}return n;}",
    "colon_nested_break": "static int f(int n){switch(n){case 0:while(n<2){break;}break;default:n++;}return n;}",
    "colon_mixed_styles": "static int f(int n){switch(n){case 0:n++;break;default -> n--;}return n;}",
    "colon_labelled_break": "static int f(int n){switch(n){case 0:break outer;default:n++;}return n;}",
    "colon_duplicate_case": "static int f(int n){switch(n){case 0:n++;break;case -0:n--;break;default:n+=2;}return n;}",
    "colon_duplicate_default": "static int f(int n){switch(n){default:n++;break;default:n--;break;}return n;}",
    "colon_continue": "static int f(int n){for(int i=0;i<n;i++){switch(i){case 0:continue;default:n++;}}return n;}",
    "statement_break": "static int f(int n){while(n<2){switch(n){case 0 -> {break;}default -> n++;}}return n;}",
    "statement_continue": "static int f(int n){for(int i=0;i<n;i++){switch(i){case 0 -> {continue;}default -> n++;}}return n;}",
    "statement_value_not_effect": "static int f(int n){switch(n){case 0 -> 1;default -> n=3;}return n;}",
    "statement_unbraced_declaration": "static int f(int n){switch(n){case 0 -> int x=1;default -> n=2;}return n;}",
    "statement_duplicate_case": "static int f(int n){switch(n){case 0 -> n++;case -0 -> n--;default -> n+=2;}return n;}",
    "statement_null_case": "static int f(String n){switch(n){case null -> {return 1;}default -> {return 2;}}}",
    "statement_unknown_call": "static int f(int n){switch(n){case 0 -> unknown();default -> n=2;}return n;}",
}


def call(cmd, **kwargs):
    result = subprocess.run([str(x) for x in cmd], text=True, capture_output=True, timeout=120, **kwargs)
    if result.returncode:
        raise RuntimeError((cmd, result.stderr))
    return result.stdout


def convert(folder, declarations):
    folder.mkdir()
    source = "package demo; class Demo { " + declarations + " static int zz(int a){return a+1;} }"
    (folder / "Demo.java").write_text(source)
    old = json.loads(call([rust, "convert", folder, "--json"], cwd=upstream))
    new = json.loads(call([blood], input=json.dumps([{"path": "Demo.java", "text": source}]), cwd=upstream))
    return dict(old["classes"]).get("demo", ""), dict(new["classes"]["files"]).get("demo", "")


def compile_run(folder, code, expr):
    kept = (upstream / "core/src/convert/classes/kept.txt").read_text()
    source = "#![allow(dead_code,unused_variables,unused_mut,unused_parens)]\nmod classes {\n"
    source += kept + "\npub mod demo {\n" + code + "\n}\n}\nuse classes::demo::Demo;\n"
    source += 'fn main(){ println!("{:?}", ' + expr + "); }\n"
    file = folder.with_suffix(".rs")
    exe = folder.with_suffix(".bin")
    file.write_text(source)
    call([args.rustc, "--edition=2024", "--crate-name", "switch_probe", "-O", file, "-o", exe])
    return call([exe]).strip()


report = {"positive": {}, "safe_refusals": {}}
with tempfile.TemporaryDirectory(prefix="hopper-class-switch-") as scratch:
    work = Path(scratch)
    for name, declarations, expr, expected in cases:
        old, new = convert(work / name, declarations)
        if "pub fn f(" not in new:
            raise AssertionError((name, "Blood refused", new))
        new_value = compile_run(work / (name + "_blood"), new, expr)
        assert new_value == expected, (name, new_value, expected)
        if "pub fn f(" not in old:
            raise AssertionError((name, "original Rust refused", old))
        old_value = compile_run(work / (name + "_rust"), old, expr)
        assert old_value == new_value, (name, old_value, new_value)
        report["positive"][name] = {"upstream": old_value, "blood": new_value, "expected": expected}
    for name, declarations in refusals.items():
        _old, new = convert(work / name, declarations)
        assert "pub fn zz(" in new and "pub fn f(" not in new, (name, new)
        report["safe_refusals"][name] = True

print(json.dumps(report, indent=2, ensure_ascii=False))
