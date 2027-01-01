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
