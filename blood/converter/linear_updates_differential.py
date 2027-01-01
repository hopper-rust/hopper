#!/usr/bin/env python3
"""Test admitted Java primitive locals against the actual upstream Rust core.

The source fixtures below are authored, not borrowed mods. Compare every shared
core report field, execute the actual emitted Rust hook lines under *debug* and
optimized overflow behavior, and compare observations with the same arithmetic
compiled and executed on a real Java 21 runtime. Unsupported calls are never
invented in emitted hooks; tests measure only the supported prefix. No SDK,
game loading, network or complete-mod claim.
"""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

FIELDS = ("classes", "hooks", "sunrise", "settings", "statements", "converted",
          "kept", "key_defaults")
SUPPLEMENTAL_SOURCE = """package demo;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
public class Demo implements ClientModInitializer {
    public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            int count = 1;
            count += 1;
            unknownUnsupportedMethod();
        });
    }
    private void unknownUnsupportedMethod() {}
}
"""


def run(exe, source):
    p = subprocess.run([str(exe)], input=json.dumps([{"path": "Demo.java", "text": source}]),
                       text=True, capture_output=True, timeout=30, check=True)
    j = json.loads(p.stdout)
    if isinstance(j["classes"], dict):
        j["classes"] = j["classes"]["files"]
    return {k: j[k] for k in FIELDS}


def listener(code):
    return ("import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;\n"
            "class Demo { void init() { ClientTickEvents.END_CLIENT_TICK.register(client -> {\n"
            + code + "\n}); }}\n")


def lines(j):
    return j["hooks"]["client_tick_post"][0]["lines"]


def behavior(text, code, values, expected, rustc, java):
    """Compare the admitted arithmetic, not the unknown method or entire callback."""
    with tempfile.TemporaryDirectory(prefix="linear-int-proof-") as wd:
        d = Path(wd)
        rs = d / "main.rs"
        prints = "\n".join('println!("{}", ' + v + ');' for v in values)
        rs.write_text("#![allow(unused_variables,unused_assignments)]\nfn main() {\n"
                      + "\n".join(text) + "\n" + prints + "\n}\n")
        jsrc = d / "Proof.java"
        prints = "\n".join("System.out.println(" + v + ");" for v in values)
        jsrc.write_text("class Proof { public static void main(String[] args) {\n"
                        + code + "\n" + prints + "\n}}\n")
        # JDK itself supplies javac; this works even when javac isn't on PATH.
        jc = subprocess.run([str(java), "-m", "jdk.compiler/com.sun.tools.javac.Main",
                             "-source", "21", "-target", "21", "-d", str(d), str(jsrc)],
                            capture_output=True, text=True, timeout=30)
        if jc.returncode:
            return {"pass": False, "java_compile_error": jc.stderr}
        jr = subprocess.run([str(java), "-cp", str(d), "Proof"], capture_output=True,
                            text=True, timeout=10)
        expected_text = "".join(f"{n}\n" for n in expected)
        result = {"java": {"exit": jr.returncode, "stdout": jr.stdout, "stderr": jr.stderr},
                  "expected": expected_text, "rust": {}}
        ok = jr.returncode == 0 and jr.stdout == expected_text
        for profile, flags in (("debug", ["-C", "overflow-checks=yes"]),
                               ("release", ["-O", "-C", "overflow-checks=no"])):
            exe = d / profile
            build = subprocess.run([str(rustc), "--edition=2024", *flags, str(rs), "-o", str(exe)],
                                   text=True, capture_output=True, timeout=30)
            if build.returncode:
                result["rust"][profile] = {"compiled": False, "error": build.stderr}
                ok = False
                continue
            p = subprocess.run([str(exe)], text=True, capture_output=True, timeout=5)
            result["rust"][profile] = {"compiled": True, "exit": p.returncode,
                                        "stdout": p.stdout, "stderr": p.stderr}
            ok = ok and p.returncode == 0 and p.stdout == jr.stdout
        result["pass"] = ok
        return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ("blood", "oracle", "rustc", "java"):
        p.add_argument("--" + arg, required=True, type=Path)
    p.add_argument("--upstream", required=True, type=Path)
    p.add_argument("--rust-cli", type=Path)
    p.add_argument("--blood-cli", type=Path)
    p.add_argument("--library", type=Path)
    args = p.parse_args()
    cases = [
        ("supplemental_callback", SUPPLEMENTAL_SOURCE, "int count=1; count+=1;",
         ["count"], [2], "exact"),
        ("linear_arithmetic", listener("int score=3;score-=2;score*=5;score++;score+=-2;"),
         "int score=3;score-=2;score*=5;score++;score+=-2;", ["score"], [4], "exact"),
        ("signed_wrap", listener("int n=2147483647;n+=1;n-=1;n*=2;"),
         "int n=2147483647;n+=1;n-=1;n*=2;", ["n"], [-2], "wrap"),
        ("independent_locals", listener("int a=7;int b=2;a+=3;b*=4;a-=1;b+=-1;"),
         "int a=7;int b=2;a+=3;b*=4;a-=1;b+=-1;", ["a", "b"], [9, 7], "exact"),
        ("unknown_callback_reads_local", listener("int n=1;n+=1;unknown(n);"),
         None, None, None, "refusal"),
        ("unknown_assignment", listener("int n=1;n+=1;n=unknown();"),
         None, None, None, "refusal"),
        ("unknown_rhs", listener("int n=1;n+=unknown();"),
         None, None, None, "refusal"),
        ("self_reference", listener("int n=1;n*=n;"),
         None, None, None, "refusal"),
        ("nested_mutation", listener("int n=1;n+=1;{n++;}"),
         None, None, None, "refusal"),
        ("branch_mutation", listener("int n=1;n+=1;if(client.player!=null)n++;"),
         None, None, None, "refusal"),
        ("prior_bitwise", listener("int n=1;n|=2147483647;n+=1;"),
         None, None, None, "refusal"),
        ("later_increment_overflow", listener("int n=2147483646;n+=1;n++;"),
         None, None, None, "refusal"),
        ("long_narrowing", listener("int n=1;n+=1L;"),
         None, None, None, "refusal"),
    ]
    results = {}
    for name, src, code, values, expected, mode in cases:
        b, r = run(args.blood, src), run(args.oracle, src)
        exact = b == r
        info = {"mode": mode, "exact": exact, "blood": b, "rust": r}
        if mode == "refusal":
            ok = b["converted"] == 0 and all(x.startswith("// TODO (Java):") for x in lines(b))
        else:
            rt = behavior(lines(b), code, values, expected, args.rustc, args.java)
            info["runtime"] = rt
            ok = rt["pass"] and (exact if mode == "exact" else (
                b["converted"] == r["converted"] == b["statements"] == r["statements"] == 4
                and all(f"wrapping_{op}" in "\n".join(lines(b)) for op in ("add", "sub", "mul"))
                and not exact))
        info["pass"] = ok
        results[name] = info
    report = {"pinned_upstream": subprocess.check_output(
        ["git", "-C", str(args.upstream), "rev-parse", "HEAD"], text=True).strip(),
        "cases": results, "total": len(results),
        "passed": sum(x["pass"] for x in results.values()),
        "exact_shared_core_fields": sum(x["exact"] for x in results.values()),
        "java_version": subprocess.run([str(args.java), "-version"],
                                       capture_output=True, text=True).stderr.strip(),
        "rustc_version": subprocess.check_output([str(args.rustc), "--version"], text=True).strip()}
    if args.rust_cli and args.blood_cli and args.library:
        # Run the same existing supplemental parity runner, no network paths.
        script = Path(__file__).resolve().parents[1] / "qa/supplemental-native-parity/hopper_parity.py"
        with tempfile.TemporaryDirectory(prefix="linear-int-cli-") as wd:
            out = Path(wd) / "run"
            p = subprocess.run(["python3", str(script), "--out", str(out),
                                "--rust", str(args.rust_cli), "--blood", str(args.blood_cli),
                                "--library", str(args.library)], text=True, capture_output=True,
                               timeout=120)
            checks = json.loads((out / "parity.json").read_text())
            callback = checks[0]
            exact_cli = (callback["rust"]["exit"] == callback["blood"]["exit"] == 0 and
                         json.loads(callback["rust"]["stdout"]) == json.loads(callback["blood"]["stdout"]))
            report["supplemental_cli"] = {"exit": p.returncode, "stdout": p.stdout,
                                          "stderr": p.stderr,
                                          "exact_convert_projection": exact_cli,
                                          "results": checks}
    print(json.dumps(report, indent=2))
    cli = report.get("supplemental_cli")
    return int(report["total"] != report["passed"] or
               (cli is not None and (cli["exit"] != 0 or not cli["exact_convert_projection"])))


if __name__ == "__main__":
    raise SystemExit(main())
