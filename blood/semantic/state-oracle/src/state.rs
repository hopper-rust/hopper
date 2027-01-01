use super::{Own,Finder,text,walk,mixin::annotations,own::{is,simple},classes::{Ready,Used}};
use std::collections::{BTreeMap,BTreeSet};
use tree_sitter::Node;
pub(super) type Field<'t> = (usize, &'t str);
/// Where a piece of code starts: its file and byte.
pub(super) type At = (usize, usize);

/// What became of the code that translators have written.
#[derive(Clone, Default)]
pub(super) struct Written {
    /// The changes of fields, the calls and the method references that are Rust now.
    pub converted: Vec<At>,
    /// The code that stayed Java, by its file: that wins, since code can be written in more than one place.
    pub kept: Vec<(usize, std::ops::Range<usize>)>,
    /// What it uses of the mod's classes.
    pub used: Vec<Used>,
    /// The code of the listeners, and what names a method as one.
    pub listeners: Vec<At>,
    pub given: Vec<At>,
}

impl Written {
    /// How much there is, for [`Written::cut`].
    pub fn len(&self) -> (usize, usize, usize) {
        (self.converted.len(), self.kept.len(), self.used.len())
    }

    /// Forgets what came after that: that code is written again, or not at all.
    pub fn cut(&mut self, (converted, kept, used): (usize, usize, usize)) {
        self.used.truncate(used);
        self.converted.truncate(converted);
        self.kept.truncate(kept);
    }

    /// Takes what came after that out of it.
    pub fn split(&mut self, (converted, kept, used): (usize, usize, usize)) -> Written {
        Written {
            converted: self.converted.split_off(converted),
            kept: self.kept.split_off(kept),
            used: self.used.split_off(used),
            ..Written::default()
        }
    }

    pub fn add(&mut self, other: Written) {
        self.converted.extend(other.converted);
        self.kept.extend(other.kept);
        self.used.extend(other.used);
        self.listeners.extend(other.listeners);
        self.given.extend(other.given);
    }
}

pub struct State<'t>(std::marker::PhantomData<&'t ()>);
impl<'t> State<'t>{pub fn stale(own: &'t Own<'t>, nodes: &[Vec<Node<'t>>], written: &Written, classes: &Ready<'t>) -> BTreeSet<Field<'t>> {
        let fields = classes.changing(written.used.iter().copied());
        if fields.is_empty() {
            return BTreeSet::new();
        }
        let mut check = Check::new(own, nodes, written);
        check.methods = classes.methods().collect();
        let runs = |(file, node): &(usize, Node<'t>)| {
            check.is_converted(*file, *node) && check.runs_converted(*file, *node, &mut BTreeSet::new())
        };
        fields.into_iter().filter(|(_, sites)| !sites.iter().all(runs)).map(|(field, _)| field).collect()
    }
}
fn imports_static(src: &str, class: &str, name: &str) -> bool {
    src.split(';').any(|statement| {
        let Some(last) = statement.lines().map(str::trim).rfind(|l| !l.is_empty()) else { return false };
        let Some(path) = last.strip_prefix("import static ") else { return false };
        path.trim()
            .rsplit_once('.')
            .is_some_and(|(of, member)| (member == name || member == "*") && of.rsplit('.').next() == Some(class))
    })
}

struct Check<'o, 't> {
    own: &'t Own<'t>,
    finders: Vec<Finder<'t>>,
    written: &'o Written,
    converted: BTreeSet<At>,
    listeners: BTreeSet<At>,
    given: BTreeSet<At>,
    /// The code that changes something, by the name of that.
    changes: BTreeMap<&'t str, Vec<(usize, Node<'t>, Node<'t>)>>,
    /// The calls and method references, by the method's name.
    calls: BTreeMap<&'t str, Vec<(usize, Node<'t>)>>,
    /// The methods that are Rust in the port's classes.
    methods: Vec<(usize, std::ops::Range<usize>)>,
}

impl<'o, 't> Check<'o, 't> {
    fn new(own: &'t Own<'t>, nodes: &[Vec<Node<'t>>], written: &'o Written) -> Self {
        let (mut changes, mut calls) = (BTreeMap::<_, Vec<_>>::new(), BTreeMap::<_, Vec<_>>::new());
        for (i, (file, nodes)) in own.files.iter().zip(nodes).enumerate() {
            for &n in nodes {
                let changed = match n.kind() {
                    "assignment_expression" => n.child_by_field_name("left"),
                    "update_expression" => n.named_children(&mut n.walk()).find(|c| !c.kind().ends_with("comment")),
                    "method_invocation" => {
                        calls.entry(n.child_by_field_name("name").map_or("", |m| text(m, file.text))).or_default().push((i, n));
                        None
                    }
                    "method_reference" => {
                        let name = text(n, file.text).rsplit("::").next().unwrap_or("").trim();
                        calls.entry(name).or_default().push((i, n));
                        None
                    }
                    _ => None,
                };
                if let Some(to) = changed {
                    let name = text(to, file.text).rsplit('.').next().unwrap_or("").trim();
                    changes.entry(name).or_default().push((i, n, to));
                }
            }
        }
        Check {
            own,
            finders: nodes.iter().enumerate().map(|(i, nodes)| Finder::new(own, i, nodes)).collect(),
            written,
            converted: written.converted.iter().copied().collect(),
            listeners: written.listeners.iter().copied().collect(),
            given: written.given.iter().copied().collect(),
            changes,
            calls,
            methods: Vec::new(),
        }
    }

    fn is_converted(&self, file: usize, node: Node) -> bool {
        let at = node.start_byte();
        if self.methods.iter().any(|(f, range)| *f == file && range.contains(&at)) {
            return true;
        }
        self.converted.contains(&(file, at)) && !self.written.kept.iter().any(|(f, range)| *f == file && range.contains(&at))
    }

    /// Whether something changes a field, and all that does is converted code.
    fn only_converted(&self, field: Field<'t>) -> bool {
        let class = &self.own.classes()[field.0];
        let private = is(class.declared[field.1].0, "private");
        let mut any = false;
        for &(file, change, to) in self.changes.get(field.1).map_or(&[][..], Vec::as_slice) {
            if private && file != class.place.file {
                continue;
            }
            let finder = &self.finders[file];
            match self.own.field(finder.place(to), to, &finder.variables(to)) {
                Some(other) if other != field => continue,
                Some(_) => {}
                // A variable of that name, in a class that hasn't the field.
                None if to.kind() == "identifier"
                    && file != class.place.file
                    && !class.open
                    && !imports_static(self.own.files[file].text, class.written, field.1) =>
                {
                    continue;
                }
                None => return false,
            }
            if !self.is_converted(file, change) || !self.runs_converted(file, change, &mut BTreeSet::new()) {
                return false;
            }
            any = true;
        }
        any
    }

    /// Whether code runs only as part of a converted listener.
    fn runs_converted(&self, file: usize, code: Node<'t>, seen: &mut BTreeSet<At>) -> bool {
        let mut node = Some(code);
        let mut listener = false;
        while let Some(n) = node {
            listener |= self.listeners.contains(&(file, n.start_byte()));
            match n.kind() {
                "lambda_expression" if listener => return true,
                "method_declaration" => {
                    let known = !seen.insert((file, n.start_byte()));
                    return known || self.called_converted(file, n, listener, seen);
                }
                "class_body" | "enum_body" | "interface_body" => return false,
                _ => {}
            }
            node = n.parent();
        }
        false
    }

    /// Whether something calls a method, and each call is converted code.
    fn called_converted(&self, file: usize, method: Node<'t>, listener: bool, seen: &mut BTreeSet<At>) -> bool {
        let src = self.own.files[file].text;
        let overrides = method.child(0).filter(|m| m.kind() == "modifiers").is_some_and(|m| text(m, src).contains("@Override"));
        if overrides && !listener {
            return false;
        }
        let Some(name) = method.child_by_field_name("name").map(|n| text(n, src)) else { return false };
        let place = self.finders[file].place(method);
        let class = place.class.map_or("", |c| self.own.classes()[c].written);
        let takes = method.child_by_field_name("parameters").map_or(0, args);
        let body = method.child_by_field_name("body").map(|b| (file, b.start_byte()));
        let mut any = listener;
        for &(at, call) in self.calls.get(name).map_or(&[][..], Vec::as_slice) {
            if is(method, "private") && at != file {
                continue;
            }
            let (finder, other) = (&self.finders[at], self.own.files[at].text);
            let place = finder.place(call);
            let found = if call.kind() == "method_reference" {
                self.own.referenced(place, call, None, &finder.variables(call))
            } else {
                self.own.called(place, call, &finder.variables(call))
            };
            if found.is_some_and(|f| Some(f.key()) != body) {
                continue;
            }
            if self.given.contains(&(at, call.start_byte())) {
                any = true;
                continue;
            }
            if found.is_none() {
                let object = match call.kind() {
                    "method_reference" => call.named_child(0),
                    _ if call.child_by_field_name("arguments").map_or(0, args) != takes => continue,
                    _ => call.child_by_field_name("object"),
                };
                // A class's own method is called by the class's name, or without one where it is known.
                let elsewhere = match object {
                    Some(o) => simple(text(o, other)) != class,
                    None => at != file && !other.contains(&format!("{class}.{name}")) && !other.contains(&format!("{class}.*")),
                };
                if is(method, "static") && elsewhere {
                    continue;
                }
            }
            if !self.is_converted(at, call) || !self.runs_converted(at, call, seen) {
                return false;
            }
            any = true;
        }
        any
    }
}

fn args(list: Node) -> usize {
    list.named_children(&mut list.walk()).filter(|a| !a.kind().ends_with("comment")).count()
}

/// All nodes of each file.
pub(super) fn nodes<'t>(own: &Own<'t>) -> Vec<Vec<Node<'t>>> {
    let all = own.files.iter().map(|f| {
        let mut nodes = Vec::new();
        walk(f.tree.root_node(), &mut nodes);
        nodes
    });
    all.collect()
}


use serde_json::{Value,json};
pub fn check_projection<'t>(own:&Own<'t>,nodes:&[Vec<Node<'t>>],written:&Written,ready:&Ready<'t>,fields:&[(usize,Field<'t>)],queries:&[Value],vars:&[usize],previous:&[usize],round:usize)->Value{
    let mut check=Check::new(own,nodes,written);
    check.methods=ready.methods().collect();
    let site_queries:Vec<_>=queries.iter().map(|q|{let file=q["file"].as_u64().unwrap() as usize;let node=q["node"].as_u64().unwrap() as usize;
      let n=nodes[file][node];json!({"node":q,"converted":check.is_converted(file,n),"runs_converted":check.runs_converted(file,n,&mut BTreeSet::new())})}).collect();
    let plain=Check::new(own,nodes,written);
    let field_queries:Vec<_>=vars.iter().map(|id|{let f=fields.iter().find(|(i,_)|i==id).unwrap().1;
      json!({"field_id":id,"only_converted":plain.only_converted(f)})}).collect();
    let original=State::stale(own,nodes,written,ready);
    let mut stale:Vec<_>=original.into_iter().map(|f|fields.iter().find(|(_,v)|*v==f).unwrap().0).collect();stale.sort();
    let mut more:Vec<_>=stale.iter().filter(|f|!previous.contains(f)).copied().collect();more.sort();
    let mut next_stale=previous.to_vec();next_stale.extend(&more);next_stale.sort();
    let mut kept_vars=Vec::new();let mut removed=Vec::new();
    for id in vars{let f=fields.iter().find(|(i,_)|i==id).unwrap().1;if plain.only_converted(f){kept_vars.push(*id)}else{removed.push(*id)}}
    let converged=removed.is_empty()&&more.is_empty();let r=if converged{round}else{round+1};
    if !converged&&r==8{kept_vars.clear()}
    json!({"site_queries":site_queries,"field_queries":field_queries,"stale":stale,"round":{"variables":kept_vars,"stale":next_stale,"removed":removed,"new_stale":more,"round":r,"converged":converged,"classes_enabled":r<8}})
}
