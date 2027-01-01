// Test oracle only: exactly the original Hopper Cargo.lock grammar and runtime.
// Never linked to the Blood AST parser executable.
use serde::{Deserialize, Serialize};
use std::io::{self, Read};
use tree_sitter::{Node, Parser};

#[derive(Deserialize, Serialize)]
struct SourceFile { path: String, text: String }
#[derive(Serialize)]
struct AstNode {
    kind: String,
    start: usize,
    end: usize,
    field: Option<String>,
    children: Vec<usize>,
    parent: Option<usize>,
    named: bool,
    extra: bool,
    error: bool,
    missing: bool,
    has_error: bool,
}
#[derive(Serialize)]
struct AstFile {
    path: String,
    text: String,
    root: usize,
    nodes: Vec<AstNode>,
}
#[derive(Serialize)]
struct AstProject { files: Vec<AstFile> }

fn push(nodes: &mut Vec<AstNode>, node: Node<'_>, parent: Option<usize>, field: Option<&str>) -> usize {
    let id = nodes.len();
    nodes.push(AstNode {
        kind: node.kind().to_owned(), start: node.start_byte(), end: node.end_byte(),
        field: field.map(str::to_owned), children: Vec::new(), parent,
        named: node.is_named(), extra: node.is_extra(), error: node.is_error(),
        missing: node.is_missing(), has_error: node.has_error(),
    });
    let mut cursor = node.walk();
    let mut named_children = Vec::new();
    let mut first_fields = std::collections::BTreeMap::new();
    if cursor.goto_first_child() {
        let mut index = 0u32;
        loop {
            let field = cursor.field_name();
            let direct = node.field_name_for_child(index);
            if field != direct {
                eprintln!("cursor/direct field distinction: {} child {} {}: {:?} != {:?}", node.kind(), index, cursor.node().kind(), field, direct);
            }
            if cursor.node().is_named() { named_children.push(cursor.node()); }
            if let Some(name) = field { first_fields.entry(name).or_insert(cursor.node()); }
            let child = push(nodes, cursor.node(), Some(id), field);
            nodes[id].children.push(child);
            assert_eq!(node.child(index as usize), Some(cursor.node()));
            index += 1;
            if !cursor.goto_next_sibling() { break; }
        }
        assert_eq!(index as usize, node.child_count());
    }
    assert_eq!(node.named_children(&mut node.walk()).collect::<Vec<_>>(), named_children);
    for (name,first) in first_fields {
        let selected = node.child_by_field_name(name);
        if node.is_error() {
            assert_eq!(selected, None);
            eprintln!("ERROR edge label preserved, direct field lookup None: {} field {} {:?}",node.kind(),name,first.kind());
        } else {
            assert_eq!(selected, Some(first), "ordinary first-field lookup");
        }
    }
    id
}
fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let files: Vec<SourceFile> = serde_json::from_str(&input).unwrap();
    let mut parser = Parser::new();
    parser.set_language(&tree_sitter_java::LANGUAGE.into()).expect("Java grammar");
    let files = files.into_iter().map(|f| {
        let tree = parser.parse(&f.text, None).expect("parse");
        let mut nodes = Vec::new();
        let root = push(&mut nodes, tree.root_node(), None, None);
        AstFile { path:f.path, text:f.text, root, nodes }
    }).collect();
    println!("{}",serde_json::to_string(&AstProject {files}).unwrap());
}
