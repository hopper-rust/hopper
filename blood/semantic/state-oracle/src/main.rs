use std::collections::{BTreeMap,BTreeSet};
use std::rc::Rc;
use tree_sitter::Node;
mod own;
use own::{Own,Place,Source};
mod mixin { use tree_sitter::Node; use super::{text,own::simple};
fn children<'t>(node: Node<'t>) -> Vec<Node<'t>> {
    node.named_children(&mut node.walk()).collect()
}

/// The annotations of a class or a method, by their simple names.
pub(super) fn annotations<'t>(node: Node<'t>, src: &'t str) -> Vec<(&'t str, Node<'t>)> {
    let modifiers = node.child(0).filter(|m| m.kind() == "modifiers").map(children).unwrap_or_default();
    let named = modifiers.into_iter().filter(|a| matches!(a.kind(), "annotation" | "marker_annotation"));
    named.filter_map(|a| Some((simple(text(a.child_by_field_name("name")?, src)), a))).collect()
}
}
fn resolve_type(ty: &str, imported: &BTreeMap<String, String>) -> String {
    let ty: String = ty.split('<').next().unwrap_or(ty).chars().filter(|c| !c.is_whitespace()).collect();
    let (first, rest) = ty.split_once('.').map_or((ty.as_str(), ""), |(f, r)| (f, r));
    match imported.get(first) {
        Some(full) if rest.is_empty() => full.clone(),
        Some(full) => format!("{full}.{rest}"),
        None => ty.clone(),
    }
}
fn variables<'s>(node: Node, src: &'s str) -> BTreeSet<&'s str> {
    let mut nodes = Vec::new();
    walk(node, &mut nodes);
    let mut out = BTreeSet::new();
    for n in nodes {
        match n.kind() {
            "variable_declarator"
            | "formal_parameter"
            | "catch_formal_parameter"
            | "enhanced_for_statement"
            | "resource"
            | "instanceof_expression" => out.extend(n.child_by_field_name("name").map(|name| text(name, src))),
            "lambda_expression" => {
                out.extend(n.child_by_field_name("parameters").filter(|p| p.kind() == "identifier").map(|p| text(p, src)));
            }
            "inferred_parameters" | "type_pattern" | "record_pattern_component" => {
                let names = n
                    .named_children(&mut n.walk())
                    .filter(|c| c.kind() == "identifier")
                    .map(|c| text(c, src))
                    .collect::<Vec<_>>();
                out.extend(names);
            }
            _ => {}
        }
    }
    out
}
struct Finder<'t> {
    own: &'t Own<'t>,
    file: usize,
    /// The bodies of the file's classes, and its methods, each before what is in it.
    bodies: Vec<(std::ops::Range<usize>, Option<usize>)>,
    methods: Vec<Node<'t>>,
    /// The variables of the methods looked at so far, by where they start.
    known: std::cell::RefCell<BTreeMap<usize, Rc<BTreeSet<&'t str>>>>,
}

impl<'t> Finder<'t> {
    /// `nodes` are all the file's.
    fn new(own: &'t Own<'t>, file: usize, nodes: &[Node<'t>]) -> Self {
        let method = |n: &&Node| matches!(n.kind(), "method_declaration" | "constructor_declaration" | "static_initializer");
        let methods = nodes.iter().filter(method).copied().collect();
        Finder { own, file, bodies: own.bodies(file, nodes), methods, known: Default::default() }
    }

    fn src(&self) -> &'t str {
        self.own.files[self.file].text
    }

    fn place(&self, node: Node) -> Place {
        let class = self.bodies.iter().rev().find(|(range, _)| range.contains(&node.start_byte())).and_then(|(_, c)| *c);
        Place { file: self.file, class }
    }

    /// The same for another file.
    fn of(&self, file: usize) -> Finder<'t> {
        let mut nodes = Vec::new();
        walk(self.own.files[file].tree.root_node(), &mut nodes);
        Finder::new(self.own, file, &nodes)
    }

    /// The variables a listener given in `node` can use: those of the method around it.
    fn variables(&self, node: Node<'t>) -> Rc<BTreeSet<&'t str>> {
        let around = self.methods.iter().rev().find(|m| m.byte_range().contains(&node.start_byte())).copied().unwrap_or(node);
        self.known.borrow_mut().entry(around.start_byte()).or_insert_with(|| Rc::new(variables(around, self.src()))).clone()
    }
}
fn text<'a>(node: Node, src: &'a str) -> &'a str {
    src.get(node.byte_range()).unwrap_or("")
}

/// `node` and everything in it, each before what is in it, in the order of the file. A loop, since
/// Java nested deep enough would overflow the stack.
fn walk<'t>(node: Node<'t>, out: &mut Vec<Node<'t>>) {
    let mut c = node.walk();
    loop {
        out.push(c.node());
        if c.goto_first_child() {
            continue;
        }
        while !c.goto_next_sibling() {
            if !c.goto_parent() {
                return;
            }
        }
    }
}

/// The simple names a file imports, to their full names.
fn imports(root: Node, src: &str) -> BTreeMap<String, String> {
    let mut out = BTreeMap::new();
    let mut c = root.walk();
    for node in root.children(&mut c) {
        if node.kind() == "import_declaration" {
            let full = text(node, src).trim_start_matches("import").trim().trim_end_matches(';').trim();
            if let Some(simple) = full.rsplit('.').next().filter(|s| *s != "*" && !full.starts_with("static")) {
                out.insert(simple.to_string(), full.to_string());
            }
        }
    }
    out
}


mod classes;mod state;mod kept;const MAX_HEIGHT:usize=64;
use serde_json::{Value,json};
use classes::{item,item_json};
fn num(v:&Value,key:&str)->usize{v[key].as_u64().unwrap() as usize}
fn at(v:&Value)->state::At{(num(v,"file"),num(v,"byte"))}
fn at_json(v:state::At)->Value{json!({"file":v.0,"byte":v.1})}
fn range(v:&Value)->(usize,std::ops::Range<usize>){(num(v,"file"),num(v,"start")..num(v,"end"))}
fn range_json(v:&(usize,std::ops::Range<usize>))->Value{json!({"file":v.0,"start":v.1.start,"end":v.1.end})}
fn written(v:&Value)->state::Written{state::Written{
converted:v["converted"].as_array().unwrap_or(&vec![]).iter().map(at).collect(),
kept:v["kept"].as_array().unwrap_or(&vec![]).iter().map(range).collect(),
used:v["used"].as_array().unwrap_or(&vec![]).iter().map(item).collect(),
listeners:v["listeners"].as_array().unwrap_or(&vec![]).iter().map(at).collect(),
given:v["given"].as_array().unwrap_or(&vec![]).iter().map(at).collect()}}
fn written_json(w:&state::Written)->Value{json!({"converted":w.converted.iter().copied().map(at_json).collect::<Vec<_>>(),"kept":w.kept.iter().map(range_json).collect::<Vec<_>>(),"used":w.used.iter().copied().map(item_json).collect::<Vec<_>>(),"listeners":w.listeners.iter().copied().map(at_json).collect::<Vec<_>>(),"given":w.given.iter().copied().map(at_json).collect::<Vec<_>>()})}
fn main(){
 use std::io::Read;let mut input=String::new();std::io::stdin().read_to_string(&mut input).unwrap();let v:Value=serde_json::from_str(&input).unwrap();
 if v["mode"]=="written-state"{
   let mut w=written(&v["written"]);let mut steps=Vec::new();
   for a in v["actions"].as_array().unwrap(){
      let before=w.len();let op=a["op"].as_str().unwrap();let mut suffix=None;
      let n=&a["checkpoint"];
      match op{"cut"=>w.cut((num(n,"converted"),num(n,"kept"),num(n,"used"))),"split"=>suffix=Some(written_json(&w.split((num(n,"converted"),num(n,"kept"),num(n,"used"))))),"add"=>w.add(written(&a["other"])),"len"=>{},_=>panic!()}
      steps.push(json!({"op":op,"before":{"converted":before.0,"kept":before.1,"used":before.2},"after":written_json(&w),"suffix":suffix}));
   }
   println!("{}",json!(steps));return;
 }
 let inputs:Vec<(String,String)>=v["files"].as_array().unwrap().iter().map(|f|(f["path"].as_str().unwrap().to_string(),f["text"].as_str().unwrap().to_string())).collect();
 let mut parser=tree_sitter::Parser::new();parser.set_language(&tree_sitter_java::LANGUAGE.into()).unwrap();
 let files:Vec<_>=inputs.iter().map(|(path,text)|Source{path,text,tree:parser.parse(text,None).unwrap()}).collect();
 let mut extended=BTreeSet::new();
 for f in &files{let mut ns=Vec::new();walk(f.tree.root_node(),&mut ns);for n in ns{
  if n.kind()=="superclass"{extended.extend(n.named_child(0).map(|t|own::simple(text(t,f.text))));}
  if n.kind()=="object_creation_expression"&&n.named_children(&mut n.walk()).any(|c|c.kind()=="class_body"){let ty=n.child_by_field_name("type").map(|t|text(t,f.text)).unwrap_or("");extended.insert(own::simple(ty));}
 }}
 let own=Own::new(&files,files.iter().map(|f|imports(f.tree.root_node(),f.text)).collect(),&extended);
 let nodes=state::nodes(&own);
 let class_for=|r:&Value|{let file=num(r,"file");let node=nodes[file][num(r,"node")];own.classes().iter().position(|c|c.place.file==file&&c.node.id()==node.id()).unwrap()};
 let fields:Vec<_>=v["field_ids"].as_array().unwrap().iter().map(|f|{let class=class_for(&f["owner"]);let name=f["name"].as_str().unwrap();let name=*own.classes()[class].declared.keys().find(|s|**s==name).unwrap();(num(f,"id"),(class,name))}).collect();
 let methods:Vec<_>=v["method_ids"].as_array().unwrap().iter().map(|m|{let class=class_for(&m["owner"]);let at=&m["at"];let node=nodes[num(at,"file")][num(at,"node")];(num(m,"id"),class,node)}).collect();
 let w=written(&v["written"]);let ready=classes::make(&own,&nodes,&v["ready"],&fields,&methods);
 let vars:Vec<_>=v["variables"].as_array().unwrap_or(&vec![]).iter().map(|n|n.as_u64().unwrap() as usize).collect();
 let previous:Vec<_>=v["stale"].as_array().unwrap_or(&vec![]).iter().map(|n|n.as_u64().unwrap() as usize).collect();
 let queries=v["queries"].as_array().unwrap_or(&vec![]).clone();
 let mut result=state::check_projection(&own,&nodes,&w,&ready,&fields,&queries,&vars,&previous,v["round"].as_u64().unwrap_or(0) as usize);
 result["nodes"]=json!(nodes.iter().enumerate().map(|(file,n)|n.iter().enumerate().map(|(i,_)|json!({"file":file,"node":i})).collect::<Vec<_>>()).collect::<Vec<_>>());
 result["needed"]=classes::needed_json(&ready,w.used.clone());
 result["changing"]=classes::changing_json(&ready,w.used.clone(),&fields,&v["ready"],&nodes);
 result["method_ranges"]=json!(ready.methods().map(|(f,r)|range_json(&(f,r))).collect::<Vec<_>>());
 result["field_sites"]=json!(v["retained_fields"].as_array().unwrap_or(&vec![]).iter().map(|p|{
   let id=num(p,"field_id");let field=fields.iter().find(|(i,_)|*i==id).unwrap().1;
   let mut out=kept::sites(&own,&nodes,field,p["shared"].as_bool().unwrap(),p["has_shared"].as_bool().unwrap());out["field_id"]=json!(id);out
 }).collect::<Vec<_>>());
 println!("{}",result);
}
