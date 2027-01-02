#!/usr/bin/env python3
"""Extract exact Rust rules from the pinned Hopper source, only for differential testing."""
import argparse, hashlib, json, pathlib, re
p=argparse.ArgumentParser()
p.add_argument("--upstream",type=pathlib.Path,required=True)
a=p.parse_args()
root=a.upstream.resolve()/ "core/src/convert"
dest=pathlib.Path(__file__).resolve().parent/"src"
dest.mkdir(exist_ok=True)
sources={n:(root/(n+".rs")).read_text(encoding="utf-8") for n in ("mod","own","classes","mixin","java")}
sources["game"]=(root/"classes/game.rs").read_text(encoding="utf-8")
manifest=[]
def block(file,signature):
    text=sources[file]
    start=text.index(signature)
    # Extract the complete function using its original indentation and closing brace;
    # all selected functions have a standalone closing brace at the same indentation.
    indent=len(signature)-len(signature.lstrip(" "))
    end=text.index("\n"+" "*indent+"}",start)+indent+2
    code=text[start:end]+"\n"
    manifest.append(dict(path="core/src/convert/"+("classes/game.rs" if file=="game" else file+".rs"),signature=signature,start_line=text[:start].count("\n")+1,end_line=text[:end].count("\n")+1,sha256=hashlib.sha256(code.encode()).hexdigest()))
    return code
def section(file,start,end):
    text=sources[file];x=text.index(start);y=text.index(end,x)
    return text[x:y]
own=sources["own"]
# Preserve original own.rs exactly, then append projection-only accessors in its own
# module for private names and named-child function. No original function is altered.
(dest/"own.rs").write_text(own+'''
pub(super) fn probe_name<'a>(class: &'a Class<'_>) -> &'a str { &class.name }
pub(super) fn probe_extends(class: &Class<'_>) -> bool { class.extends }
pub(super) fn probe_children<'t>(node: Node<'t>) -> Vec<Node<'t>> { children(node) }
''', encoding="utf-8")
for sig in ["fn children<'t>(", "pub(super) fn is(", "pub(super) fn simple(", "    pub fn new(", "    fn add(", "    fn members(", "    pub fn class(", "    fn around(", "    pub fn place("]:
    block("own",sig)
top="use std::collections::{BTreeMap,BTreeSet};\nuse tree_sitter::Node;\nmod own;\nuse own::{Own,Source};\n"
top+=block("mod","fn resolve_type(")+block("mod","fn text<'a>(")+block("mod","fn walk<'t>(")+block("mod","fn imports(")+block("mod","fn code_size(")
mix=block("mixin","fn children<'t>(")+block("mixin","pub(super) fn annotations<'t>(")
top+="mod mixin {use tree_sitter::Node; use super::{text,own::simple};\n"+mix+"}\n"
java="".join(block("java",s) for s in ["pub fn snake(","pub fn variable(","fn named<'t>(","pub(super) fn height(","fn is_code("])
# Original functions stay unchanged/private; test-only accessors call them.
top+="mod java {use tree_sitter::Node;use super::walk;\n"+java+"""
pub(super) fn probe_named<'t>(n:Node<'t>)->Vec<Node<'t>>{named(n)}
pub(super) fn probe_is_code(n:Node)->bool{is_code(n)}
}
"""
c="use tree_sitter::Node;use std::collections::BTreeSet;use super::{own::{Own,Class,Place,is,simple},java,text};\n"
c+="mod game {\n"+section("game","#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]","/// Minecraft's directions").replace("pub(in crate::convert) enum Game","pub(super) enum Game")
c+="impl Game {\n"+"".join(block("game",s) for s in ["    pub fn of_class(","    pub fn is_copy(","    pub fn is_key(","    pub fn is_lent(","    pub fn is_known(","    pub fn rust("])+"}\n}\nuse game::Game;\n"
c+=section("classes","#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]","impl Ty {")
c+="impl Ty {\n"+"".join(block("classes",s) for s in ["    fn is_copy(","    fn is_number(","    fn is_whole(","    fn is_shared(","    fn is_key(","    fn has_shared(","    fn rust(","    fn borrowed(","    fn is_lent(","    fn is_known(","    fn maybe(","    fn zero("])+"}\n"
c+=block("classes","fn link(")
c+=section("classes","type Res<T>","/// What is written as Rust")
c+=section("classes","struct Field<'t>","struct Method<'t>")
c+=section("classes","#[derive(Debug, Clone, Copy, PartialEq, Eq)]\nenum Shape","struct All<'a, 't>")
c+="".join(block("classes",s) for s in ["fn children<'t>(","fn part<'t>(","fn inner(","fn all_nodes<'t>(","fn pascal(","fn snake(","fn variable(","fn shout(","fn components<'t>(","fn first_look<'t>("])
c+="struct All<'a,'t>{own:&'a Own<'t>,classes:Vec<Info<'t>>}\n"
c+="impl<'t> All<'_, 't> {\n"+"".join(block("classes",s) for s in ["    fn src(","    fn place(","    fn kept_ty(","    fn ty(","    fn game(","    fn boxed(","    fn field_type(","    fn fields("])+"}\n"
c+=(dest.parent/"classes_driver.rs").read_text(encoding="utf-8")
top+="mod classes {\n"+c+"}\n"
top+=(dest.parent/"driver.rs").read_text(encoding="utf-8")
(dest/"main.rs").write_text(top, encoding="utf-8")
(dest.parent/"source-proof.json").write_text(json.dumps({"source_files":{n:hashlib.sha256(t.encode()).hexdigest() for n,t in sources.items()},"exact_functions":manifest},indent=2)+"\n", encoding="utf-8")
