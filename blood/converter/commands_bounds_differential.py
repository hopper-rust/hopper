#!/usr/bin/env python3
"""Compare Blood command fragments to actual upstream and execute range guards.

The runtime harness models the declared host arguments and Flow return values,
not the engine's dispatcher or game. The original converter keeps its bound
and requires expressions as TODOs; these particular improvements intentionally
change that partial projection.
"""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile


def run(exe, tree):
    files = [{"path": "Demo.java", "text": (
        "import net.fabricmc.fabric.api.client.command.v2.ClientCommandRegistrationCallback; "
        "import net.fabricmc.fabric.api.client.command.v2.ClientCommands; "
        "import com.mojang.brigadier.arguments.DoubleArgumentType; "
        "class Demo { void init(){ClientCommandRegistrationCallback.EVENT.register((d,a)->{"
        "d.register(" + tree + ");});}}"
    )}]
    return json.loads(subprocess.run([str(exe)], input=json.dumps(files),
        capture_output=True, text=True, timeout=20, check=True).stdout)


def projection(c):
    return {k: c[k] for k in ("hooks", "sunrise", "statements", "converted")}


def strip_requirements(blocks):
    return [[line for line in block["lines"] if "// TODO (Java): only if .requires" not in line]
            for block in blocks]


def executable_checks(c, rustc):
    hcode = "\n".join(c["hooks"]["command"][0]["lines"])
    scode = "\n".join(c["sunrise"]["register_client_commands"][0]["lines"])
    program = r"""
#![allow(dead_code, unused_variables)]
#[derive(Debug, PartialEq)] enum Flow { Continue, Cancel }
struct Event { command: String, commands: Vec<Command> }
struct Host;
enum CommandArgumentValue { Number(f64) }
struct Invocation(f64);
impl Invocation {
    fn argument(&self,k:&str)->Option<&CommandArgumentValue>{
        let _=k; None
    }
}
struct ActualInvocation(CommandArgumentValue);
impl ActualInvocation {
    fn argument(&self,k:&str)->Option<&CommandArgumentValue>{
        if k=="value" {Some(&self.0)} else {None}
    }
}
struct Command { code: Option<Box<dyn Fn(&mut Host,&ActualInvocation)->Option<i32>>> }
impl Command {
    fn new(_: &str)->Self { Self{code:None} }
    fn executes_client(mut self, f: impl Fn(&mut Host,&ActualInvocation)->Option<i32>+'static)->Self {
        self.code=Some(Box::new(f));self
    }
}
fn horizon(input:&str)->Flow {let event=Event{command:input.to_owned(),commands:vec![]};
""" + hcode + r"""
Flow::Continue}
fn sunrise(value:f64)->Option<i32>{let mut event=Event{command:String::new(),commands:vec![]};
""" + scode + r"""
(event.commands[0].code.as_ref().unwrap())(&mut Host,&ActualInvocation(CommandArgumentValue::Number(value)))
}
fn main(){
    for input in ["scale -0.5","scale 0","scale 2.5","scale .5","scale 2.4999999999999996"] {
        assert_eq!(horizon(input),Flow::Cancel,"{}",input);
    }
    for input in ["scale -0.5000000000000001","scale 2.5000000000000004","scale -1",
                  "scale NaN","scale inf","scale 1e0","scale +1","scale .","scale 1.2.3","scale"] {
        assert_eq!(horizon(input),Flow::Continue,"{}",input);
    }
    for v in [-0.5,0.0,2.5,0.5,2.4999999999999996]{assert_eq!(sunrise(v),Some(1));}
    for v in [-0.5000000000000001,2.5000000000000004,-1.0,f64::NAN,f64::INFINITY,f64::NEG_INFINITY]{
        assert_eq!(sunrise(v),None);
    }
}
"""
    with tempfile.TemporaryDirectory(prefix="command-bound-proof-") as td:
        src = Path(td)/"main.rs"; exe=Path(td)/"case"
        src.write_text(program)
        build = subprocess.run([str(rustc), "--edition=2024", str(src), "-o", str(exe)],
            capture_output=True, text=True, timeout=30)
        if build.returncode:
            return {"compiled":False,"ran":False,"stderr":build.stderr}
        executed = subprocess.run([str(exe)], capture_output=True, text=True, timeout=5)
        return {"compiled":True,"ran":executed.returncode==0,"stderr":executed.stderr,
                "horizon_cases":15,"sunrise_cases":11}


def main():
    p=argparse.ArgumentParser()
    for name in ("blood","oracle","rustc"):
        p.add_argument("--"+name,required=True,type=Path)
    args=p.parse_args()
    cases={
        "true_guard":'ClientCommands.literal("safe").requires(s->true).executes(c->{return 1;})',
        "bounded_double":'ClientCommands.literal("scale").then(ClientCommands.argument("value",DoubleArgumentType.doubleArg(-0.5,2.5)).executes(c->{return 1;}))',
        "unknown_permission":'ClientCommands.literal("admin").requires(FabricClientCommandSource::attended).executes(c->{return 1;})',
    }
    outcomes={}
    for name,tree in cases.items():
        blood=run(args.blood,tree);rust=run(args.oracle,tree)
        if name=="true_guard":
            exact_ignoring_original_todo=(
                blood["hooks"]["register_client_commands"]==rust["hooks"]["register_client_commands"]
                and strip_requirements(blood["hooks"]["command"])==strip_requirements(rust["hooks"]["command"])
                and strip_requirements(blood["sunrise"]["register_client_commands"])==
                    strip_requirements(rust["sunrise"]["register_client_commands"])
            )
            passed=exact_ignoring_original_todo and blood["converted"]==blood["statements"]
            evidence={"exact_ignoring_constant_true_todo":exact_ignoring_original_todo}
        elif name=="bounded_double":
            runtime=executable_checks(blood,args.rustc)
            # Original kind() uses a dotted string split and even declines this
            # decimal-bound usage; record the real result rather than assuming
            # it emitted its usual TODO.
            original_registration=rust["hooks"].get("register_client_commands",[])
            new_registration=blood["hooks"]["register_client_commands"]
            acceptable_registration=not original_registration or new_registration==original_registration
            passed=acceptable_registration and runtime["compiled"] and runtime["ran"] and blood["converted"]<blood["statements"]
            evidence={"original_refused_decimal_registration":not original_registration,
                      "runtime":runtime}
        else:
            passed=("command" not in blood["hooks"] and all(
                line.startswith("// TODO (Java):")
                for block in blood["hooks"].get("register_client_commands",[])
                for line in block["lines"]
            ))
            evidence={"unknown_permission_inert":passed}
        outcomes[name]={"passed":passed,"evidence":evidence,"rust":projection(rust),"blood":projection(blood)}
    result={"passed":sum(v["passed"] for v in outcomes.values()),"total":len(outcomes),"cases":outcomes}
    print(json.dumps(result, indent=2))
    if result["passed"]!=result["total"]: raise SystemExit(1)


if __name__=="__main__":
    main()
