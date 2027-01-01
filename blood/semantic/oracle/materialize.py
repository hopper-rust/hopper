#!/usr/bin/env python3
"""Build a transparent test oracle from the pinned original Rust Own and Finder.

The original source files are not modified. For test-only inspection, copy the
entire original own.rs verbatim, plus exact standalone helper functions and
Finder's class/scope lookup methods from convert/mod.rs and mixin.rs. The
oracle driver only projects resolved method/field declarations to source
coordinates. Original Hopper's production code remains the comparison source.
"""
import argparse,hashlib,json,pathlib,re
p=argparse.ArgumentParser();p.add_argument("--upstream",required=True,type=pathlib.Path);a=p.parse_args()
src=a.upstream.resolve()/"core/src/convert"
dest=pathlib.Path(__file__).resolve().parent/"src";dest.mkdir(exist_ok=True)
mod=(src/"mod.rs").read_text(); mix=(src/"mixin.rs").read_text()
def between(text,start,end):
    x=text.index(start);y=text.index(end,x)
    return text[x:y].strip()+"\n"
own=(src/"own.rs").read_bytes()
(dest/"own.rs").write_bytes(own)
helpers=between(mod,"fn resolve_type(","/// The type of a method's first parameter")
helpers+=between(mod,"fn variables<'s>(","/// A listener's code")
helpers+=between(mod,"struct Finder<'t>","    /// The method that a method reference names.")+"}\n"
helpers+=between(mod,"fn text<'a>(","/// What the converter must know")
# The final slice contains exact text/walk/imports and comments only (stop before Overview).
annotations=between(mix,"fn children<'t>(","/// What an annotation gives")
driver=r'''
#[derive(serde::Deserialize)]
struct Input { path: String, text: String }

fn main() {
    use std::io::Read;
    let mut stdin = String::new(); std::io::stdin().read_to_string(&mut stdin).unwrap();
    let inputs: Vec<Input> = serde_json::from_str(&stdin).unwrap();
    let mut parser = tree_sitter::Parser::new();
    parser.set_language(&tree_sitter_java::LANGUAGE.into()).unwrap();
    let files: Vec<_> = inputs.iter().map(|f| Source {
        path: &f.path, text: &f.text, tree: parser.parse(&f.text, None).unwrap()
    }).collect();
    let mut extended = BTreeSet::new();
    for Source {text:src,tree,..} in &files {
        let mut nodes=Vec::new();
        walk(tree.root_node(),&mut nodes);
        for node in nodes {
            if node.kind()=="superclass" {
                extended.extend(node.named_child(0).map(|t| own::simple(text(t,src))));
            }
            if node.kind()=="object_creation_expression" && node.named_children(&mut node.walk()).any(|c|c.kind()=="class_body"){
                let ty=node.child_by_field_name("type").map(|t|text(t,src)).unwrap_or("");
                extended.insert(own::simple(ty));
            }
        }
    }
    let imports=files.iter().map(|f|imports(f.tree.root_node(),f.text)).collect();
    let own=Own::new(&files,imports,&extended);
    let mut calls=Vec::new();let mut fields=Vec::new();let mut classes=Vec::new();
    for c in own.classes(){
        let mut method_nodes=Vec::new();
        for m in c.all_methods(){method_nodes.push(serde_json::json!({"name":text(m.child_by_field_name("name").unwrap(),files[c.place.file].text),"start":m.start_byte()}));}
        classes.push(serde_json::json!({"file":c.place.file,"start":c.node.start_byte(),"name":c.written,"methods":method_nodes}));
    }
    for (file, f) in files.iter().enumerate(){
        let mut nodes=Vec::new();walk(f.tree.root_node(),&mut nodes);
        let finder=Finder::new(&own,file,&nodes);
        for n in nodes {
            let place=finder.place(n);
            let variables=finder.variables(n);
            let kind=n.kind();
            if kind=="method_invocation" || kind=="method_reference" {
                let target=if kind=="method_invocation"{own.called(place,n,&variables)} else{own.referenced(place,n,None,&variables)};
                let target=target.map(|m|serde_json::json!({"file":m.place.file,"start":m.node.start_byte()}));
                calls.push(serde_json::json!({"file":file,"start":n.start_byte(),"end":n.end_byte(),"kind":kind,"text":text(n,f.text),"target":target}));
            }
            // Identifier declarations and field-access name children are filtered by the consumer's
            // matching source coordinates; the original field resolver runs without new semantics.
            if kind=="identifier" || kind=="field_access" {
                if let Some((class,name))=own.field(place,n,&variables){
                    let c=&own.classes()[class];
                    fields.push(serde_json::json!({"file":file,"start":n.start_byte(),"end":n.end_byte(),"class_file":c.place.file,
                        "class_start":c.node.start_byte(),"name":name,"text":text(n,f.text)}));
                }
            }
        }
    }
    println!("{}",serde_json::json!({"classes":classes,"calls":calls,"fields":fields}));
}
'''
prefix='use std::collections::{BTreeMap,BTreeSet};\nuse std::rc::Rc;\nuse tree_sitter::Node;\nmod own;\nuse own::{Own,Place,Source};\nmod mixin { use tree_sitter::Node; use super::{text,own::simple};\n'+annotations+'}\n'
(dest/"main.rs").write_text(prefix+helpers+driver)
manifest={"upstream":"core/src/convert","sources":{x:hashlib.sha256((src/x).read_bytes()).hexdigest() for x in ["own.rs","mod.rs","mixin.rs"]},"own_rs_copy_sha256":hashlib.sha256((dest/"own.rs").read_bytes()).hexdigest()}
(dest.parent/"source-proof.json").write_text(json.dumps(manifest,indent=2)+"\n")
