use super::{own::{Own,simple},Finder,text,state};use std::collections::BTreeSet;use tree_sitter::Node;use serde_json::{Value,json};
pub(super) struct Use<'t> {
    of: Option<state::Field<'t>>,
    name: &'t str,
    file: usize,
    node: Node<'t>,
    /// It is too many levels down to look at what is around it.
    deep: bool,
}

/// The most levels down.
const MAX_LEVELS: usize = 2 * super::MAX_HEIGHT;

pub(super) fn uses<'t>(own: &'t Own<'t>, nodes: &[Vec<Node<'t>>]) -> Vec<Use<'t>> {
    let names: BTreeSet<&str> = own.classes().iter().flat_map(|c| c.declared.keys().copied()).collect();
    let mut out = Vec::new();
    for (file, nodes) in nodes.iter().enumerate() {
        let (finder, src) = (Finder::new(own, file, nodes), own.files[file].text);
        // Where what is around a node ends.
        let mut ends: Vec<usize> = Vec::new();
        for &node in nodes {
            while ends.last().is_some_and(|end| node.start_byte() >= *end) {
                ends.pop();
            }
            ends.push(node.end_byte());
            let deep = ends.len() > MAX_LEVELS;
            let name = match node.kind() {
                "identifier" => Some(node),
                "field_access" => node.child_by_field_name("field"),
                _ => None,
            };
            let Some(name) = name.map(|n| text(n, src)).filter(|name| names.contains(name)) else { continue };
            if deep {
                out.push(Use { of: None, name, file, node, deep });
                continue;
            }
            // The `field` of `object.field`, a declaration's own name, and a method's.
            let part = |field: &str| node.parent().is_some_and(|p| p.child_by_field_name(field) == Some(node));
            if node.kind() == "identifier" && (part("field") || part("name")) {
                continue;
            }
            let variables = finder.variables(node);
            let of = own.field(finder.place(node), node, &variables);
            // A variable of the method.
            if of.is_none() && node.kind() == "identifier" && variables.contains(name) {
                continue;
            }
            out.push(Use { of, name, file, node, deep });
        }
    }
    out
}

fn may_change(of: &Use, shared: bool, src: &str) -> bool {
    let mut node = of.node;
    while let Some(up) = node.parent().filter(|p| p.kind() == "parenthesized_expression") {
        node = up;
    }
    let Some(up) = node.parent() else { return true };
    let is = |name: &str| up.child_by_field_name(name) == Some(node);
    match up.kind() {
        "assignment_expression" => is("left") || shared,
        "update_expression" => true,
        _ if !shared => false,
        "method_invocation" if is("object") => up.child_by_field_name("name").is_none_or(|n| !LOOK.contains(&text(n, src))),
        "field_access" => false,
        "array_access" if is("array") => up.parent().is_none_or(|p| match p.kind() {
            "assignment_expression" => p.child_by_field_name("left") == Some(up),
            "update_expression" | "array_access" => true,
            _ => false,
        }),
        "enhanced_for_statement" => false,
        "binary_expression" => false,
        _ => true,
    }
}

/// The methods of Java's lists that only look at them, and give nothing that changes them.
const LOOK: &[&str] =
    &["size", "isEmpty", "contains", "containsKey", "containsValue", "get", "getOrDefault", "indexOf", "length", "toString"];


pub(super) fn sites<'t>(own:&Own<'t>,nodes:&[Vec<Node<'t>>],field:state::Field<'t>,shared:bool,has_shared:bool)->Value{
   let of_class=&own.classes()[field.0];
   let mut known_all=true;let mut found=Vec::new();
   for of in uses(own,nodes).iter().filter(|u|u.name==field.1){
       let src=own.files[of.file].text;
       if of.deep{known_all=false;break;}
       let known=match of.of{
           Some(other) if other!=field=>continue,
           Some(_)=>true,
           None if of.node.kind()=="identifier"=>{
               let (one,every)=(format!("{}.{};",of_class.written,field.1),format!("{}.*;",of_class.written));
               if of.file!=of_class.place.file&&!src.contains(&one)&&!src.contains(&every){continue;}false
           },
           None=>{
               let object=of.node.child_by_field_name("object").map_or("",|o|text(o,src));
               if simple(object)!=of_class.written&&object!="this"{continue;}false
           }
       };
       if !has_shared&&!may_change(of,shared,src){continue;}
       found.push(json!({"file":of.file,"node":nodes[of.file].iter().position(|n|n.id()==of.node.id()).unwrap()}));
       let mut up=of.node.parent();let mut method=false;
       while let Some(n)=up{if n.kind()=="method_declaration"||n.kind()=="constructor_declaration"{method=true;break;}up=n.parent();}
       if !known||!method {known_all=false;break}
   }
   json!({"sites":found,"known":known_all})
}
