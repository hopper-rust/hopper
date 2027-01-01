//! Development-only, fail-closed Rust AST inventory and Blood draft assistant.
//! Not a production transpiler; no writes, fetches, or automatic edits.
mod aggregate;
mod collection_fields;
mod enum_queries;
mod option_dispatch;
mod option_flow;
mod scalar_text;
mod text_iter;
use proc_macro2::Span;
use quote::ToTokens;
use serde::Serialize;
use serde_json::{Value, json};
use std::result::Result;
use std::{
    collections::{BTreeMap, BTreeSet},
    env, fs,
    io::{Read, Write},
    path::{Component, Path},
    process::{Command, Output, Stdio},
    thread,
    time::{Duration, Instant},
};
use syn::{
    parse::Parser,
    punctuated::Punctuated,
    spanned::Spanned,
    token::Comma,
    visit::{self, Visit},
    *,
};
const MAX_SOURCE: usize = 8 * 1024 * 1024;
fn tokens(t: &impl ToTokens) -> String {
    t.to_token_stream().to_string()
}
fn span_text(src: &str, span: Span) -> String {
    let lines: Vec<&str> = src.split_inclusive('\n').collect();
    let at = |p: proc_macro2::LineColumn| -> Option<usize> {
        if p.line == lines.len() + 1 && p.column == 0 && src.ends_with('\n') {
            return Some(src.len());
        }
        if p.line == 0 || p.line > lines.len() {
            return None;
        }
        let l = lines[p.line - 1];
        let base = lines[..p.line - 1].iter().map(|x| x.len()).sum::<usize>();
        let column = if p.column == l.chars().count() { Some(l.len()) } else { l.char_indices().nth(p.column).map(|(i, _)| i) };
        column.map(|i| base + i)
    };
    match (at(span.start()), at(span.end())) {
        (Some(a), Some(b)) if a <= b => src.get(a..b).unwrap_or_default().into(),
        _ => String::new(),
    }
}
#[derive(Serialize, Clone)]
struct Issue {
    line: usize,
    column: usize,
    construct: String,
    message: String,
}
fn issue(span: Span, construct: &str, message: impl Into<String>) -> Issue {
    let p = span.start();
    Issue { line: p.line, column: p.column, construct: construct.into(), message: message.into() }
}
#[derive(Serialize, Default)]
struct Dependencies {
    calls: BTreeSet<String>,
    methods: BTreeSet<String>,
    macros: BTreeSet<String>,
    type_paths: BTreeSet<String>,
    value_paths: BTreeSet<String>,
}
impl<'a> Visit<'a> for Dependencies {
    fn visit_expr_call(&mut self, e: &'a ExprCall) {
        if let Expr::Path(p) = &*e.func {
            self.calls.insert(tokens(&p.path));
        } else {
            self.calls.insert("<dynamic call>".into());
        }
        visit::visit_expr_call(self, e)
    }
    fn visit_expr_method_call(&mut self, e: &'a ExprMethodCall) {
        self.methods.insert(e.method.to_string());
        visit::visit_expr_method_call(self, e)
    }
    fn visit_macro(&mut self, m: &'a Macro) {
        self.macros.insert(tokens(&m.path));
        visit::visit_macro(self, m)
    }
    fn visit_type_path(&mut self, t: &'a TypePath) {
        self.type_paths.insert(tokens(&t.path));
        visit::visit_type_path(self, t)
    }
    fn visit_expr_path(&mut self, p: &'a ExprPath) {
        self.value_paths.insert(tokens(&p.path));
        visit::visit_expr_path(self, p)
    }
}
#[derive(Clone)]
struct Found {
    symbol: String,
    // Optional spelling used by the original human-reviewed ledger. Not a canonical ID.
    trait_ledger_alias: Option<String>,
    kind: String,
    sig: Signature,
    body: Option<Block>,
    span: Span,
    attrs: Vec<Attribute>,
    constants: BTreeMap<String, Expr>,
    local_enums: BTreeMap<String, ItemEnum>,
    local_structs: BTreeMap<String, ItemStruct>,
    btree_map_imported: bool,
    local_names: BTreeSet<String>,
    glob_import: bool,
    local_functions: std::rc::Rc<BTreeMap<String, ItemFn>>,
    local_items: std::rc::Rc<Vec<Item>>,
    source_context: Option<(String, String)>,
}
fn last_path(p: &syn::Path) -> String {
    p.segments.last().map(|s| s.ident.to_string()).unwrap_or_default()
}
fn owner(ty: &Type) -> String {
    match ty {
        Type::Path(p) => last_path(&p.path),
        _ => tokens(ty),
    }
}
fn collect(items: &[Item], prefix: &str, inherited: &BTreeMap<String, Expr>, ancestor_cfg: &[Attribute], out: &mut Vec<Found>) {
    fn extend_cfg(prefix: &[Attribute], extra: &[Attribute]) -> Vec<Attribute> {
        prefix.iter().chain(extra.iter().filter(|a| a.path().is_ident("cfg") || a.path().is_ident("cfg_attr"))).cloned().collect()
    }
    let mut constants = inherited.clone();
    for i in items {
        if let Item::Const(c) = i {
            constants.insert(c.ident.to_string(), (*c.expr).clone());
        }
    }
    // Only declarations in this exact Rust module, never inherited from an
    // ancestor or guessed from an import. Ambiguous type names are refused.
    let mut local_enums = BTreeMap::new();
    let mut duplicate_enums = BTreeSet::new();
    for i in items {
        if let Item::Enum(e) = i {
            let name = e.ident.to_string();
            if local_enums.insert(name.clone(), e.clone()).is_some() {
                duplicate_enums.insert(name);
            }
        }
    }
    for name in duplicate_enums {
        local_enums.remove(&name);
    }
    let mut local_structs = BTreeMap::new();
    let mut seen_structs = BTreeSet::new();
    let mut btree_map_imported = false;
    for i in items {
        match i {
            Item::Struct(st) => {
                let n = st.ident.to_string();
                if seen_structs.insert(n.clone()) {
                    local_structs.insert(n, st.clone());
                } else {
                    local_structs.remove(&n);
                }
            }
            Item::Use(u)
                if u.attrs.iter().all(|a| a.path().is_ident("doc")) && tokens(&u.tree) == "std :: collections :: BTreeMap" =>
            {
                btree_map_imported = true
            }
            _ => {}
        }
    }
    // No aliased/custom BTreeMap or conditional local collection schema.
    if items.iter().any(|i| match i {
        Item::Struct(s) => s.ident == "BTreeMap",
        Item::Type(t) => t.ident == "BTreeMap",
        Item::Enum(e) => e.ident == "BTreeMap",
        _ => false,
    }) {
        btree_map_imported = false
    }
    fn imported_names(t: &UseTree, parent: Option<&Ident>, names: &mut BTreeSet<String>, glob: &mut bool) {
        match t {
            UseTree::Path(p) => imported_names(&p.tree, Some(&p.ident), names, glob),
            UseTree::Name(n) => {
                if n.ident == "self" {
                    // foo::{self,T} imports the precise name foo, not a
                    // glob. super::{self,...} cannot be resolved syntactically.
                    if let Some(parent) = parent.filter(|p| !matches!(p.to_string().as_str(), "super" | "crate" | "self")) {
                        names.insert(parent.to_string());
                    } else {
                        *glob = true;
                    }
                } else {
                    names.insert(n.ident.to_string());
                }
            }
            UseTree::Rename(n) => {
                names.insert(n.rename.to_string());
            }
            UseTree::Group(g) => {
                for t in &g.items {
                    imported_names(t, parent, names, glob)
                }
            }
            UseTree::Glob(_) => *glob = true,
        }
    }
    let mut local_names = BTreeSet::new();
    let mut glob_import = false;
    for i in items {
        match i {
            Item::Use(u) => imported_names(&u.tree, None, &mut local_names, &mut glob_import),
            Item::Const(c) => {
                local_names.insert(c.ident.to_string());
            }
            Item::Static(c) => {
                local_names.insert(c.ident.to_string());
            }
            Item::Struct(c) => {
                local_names.insert(c.ident.to_string());
            }
            Item::Enum(c) => {
                local_names.insert(c.ident.to_string());
            }
            Item::Type(c) => {
                local_names.insert(c.ident.to_string());
            }
            Item::Mod(c) => {
                local_names.insert(c.ident.to_string());
            }
            Item::Macro(c) => {
                if let Some(n) = &c.ident {
                    local_names.insert(n.to_string());
                }
            }
            _ => {}
        }
    }
    local_names.extend(constants.keys().cloned());
    let mut local_functions = BTreeMap::new();
    let mut duplicated = BTreeSet::new();
    for item in items {
        if let Item::Fn(f) = item {
            let name = f.sig.ident.to_string();
            if local_functions.insert(name.clone(), f.clone()).is_some() {
                duplicated.insert(name);
            }
        }
    }
    for name in duplicated {
        local_functions.remove(&name);
    }
    let local_functions = std::rc::Rc::new(local_functions);
    let local_items = std::rc::Rc::new(items.to_vec());
    let qualify = |s: &str| {
        if prefix.is_empty() { s.to_owned() } else { format!("{prefix}::{s}") }
    };
    for i in items {
        match i {
            Item::Fn(f) => out.push(Found {
                symbol: qualify(&f.sig.ident.to_string()),
                trait_ledger_alias: None,
                kind: "function".into(),
                sig: f.sig.clone(),
                body: Some((*f.block).clone()),
                span: f.span(),
                attrs: ancestor_cfg.iter().chain(&f.attrs).cloned().collect(),
                constants: constants.clone(),
                local_enums: local_enums.clone(),
                local_structs: local_structs.clone(),
                btree_map_imported,
                local_names: local_names.clone(),
                glob_import,
                local_functions: local_functions.clone(),
                local_items: local_items.clone(),
                source_context: None,
            }),
            Item::Impl(im) => {
                let o = if let Some((_, path, _)) = &im.trait_ {
                    format!("<{} as {}>", tokens(&im.self_ty), tokens(path))
                } else {
                    owner(&im.self_ty)
                };
                for m in &im.items {
                    if let ImplItem::Fn(f) = m {
                        out.push(Found {
                            symbol: qualify(&format!("{o}::{}", f.sig.ident)),
                            trait_ledger_alias: im.trait_.as_ref().and_then(|(_, path, _)| {
                                if path.leading_colon.is_some() || path.segments.len() != 1 {
                                    return None;
                                }
                                let Type::Path(p) = im.self_ty.as_ref() else { return None };
                                if p.qself.is_some() || p.path.leading_colon.is_some() || p.path.segments.len() != 1 {
                                    return None;
                                }
                                Some(qualify(&format!(
                                    "{} as {}::{}",
                                    p.path.segments[0].ident, path.segments[0].ident, f.sig.ident
                                )))
                            }),
                            kind: if im.trait_.is_some() { "trait_impl_method" } else { "method" }.into(),
                            sig: f.sig.clone(),
                            body: Some(f.block.clone()),
                            span: f.span(),
                            attrs: extend_cfg(ancestor_cfg, &im.attrs).into_iter().chain(f.attrs.iter().cloned()).collect(),
                            constants: constants.clone(),
                            local_enums: local_enums.clone(),
                            local_structs: local_structs.clone(),
                            btree_map_imported,
                            local_names: local_names.clone(),
                            glob_import,
                            local_functions: local_functions.clone(),
                            local_items: local_items.clone(),
                            source_context: None,
                        });
                    }
                }
            }
            Item::Trait(tr) => {
                for m in &tr.items {
                    if let TraitItem::Fn(f) = m {
                        out.push(Found {
                            symbol: qualify(&format!("{}::{}", tr.ident, f.sig.ident)),
                            trait_ledger_alias: None,
                            kind: "trait_method".into(),
                            sig: f.sig.clone(),
                            body: f.default.clone(),
                            span: f.span(),
                            attrs: extend_cfg(ancestor_cfg, &tr.attrs).into_iter().chain(f.attrs.iter().cloned()).collect(),
                            constants: constants.clone(),
                            local_enums: local_enums.clone(),
                            local_structs: local_structs.clone(),
                            btree_map_imported,
                            local_names: local_names.clone(),
                            glob_import,
                            local_functions: local_functions.clone(),
                            local_items: local_items.clone(),
                            source_context: None,
                        });
                    }
                }
            }
            Item::Mod(m) => {
                if let Some((_, items)) = &m.content {
                    collect(items, &qualify(&m.ident.to_string()), &constants, &extend_cfg(ancestor_cfg, &m.attrs), out)
                }
            }
            _ => {}
        }
    }
}
fn parse(src: &str) -> Result<Vec<Found>, String> {
    let f = syn::parse_file(src).map_err(|e| format!("Rust parse failed: {e}"))?;
    let mut all = vec![];
    collect(&f.items, "", &BTreeMap::new(), &f.attrs, &mut all);
    Ok(all)
}
fn parse_context(src: &str, root: &str, path: &str) -> Result<Vec<Found>, String> {
    let mut f = parse(src)?;
    for decl in &mut f {
        // Cross-file aliases only at the file's direct module level.
        if decl.symbol.matches("::").count() <= usize::from(decl.kind == "method") {
            decl.source_context = Some((root.into(), path.into()));
        }
    }
    Ok(f)
}
#[derive(Clone, Copy, PartialEq, Eq)]
enum K {
    Str,
    Num,
    Bool,
    Char,
    Byte,
    Vec,
    OptStr,
    CharIndices,
    Other,
}
#[derive(Clone)]
struct Ty {
    blood: String,
    k: K,
}
fn ty(t: &Type) -> Result<Ty, Issue> {
    let make = |b: &str, k| Ok(Ty { blood: b.into(), k });
    match t {
        Type::Reference(r) if r.mutability.is_none() => ty(&r.elem),
        Type::Path(p) if p.qself.is_none() => {
            let name = last_path(&p.path);
            match name.as_str() {
                "str" | "String" => make("str", K::Str),
                "bool" => make("bool", K::Bool),
                "usize" => make("u64", K::Num),
                "isize" => make("i64", K::Num),
                "u8" => make("u8", K::Byte),
                "u16" | "u32" | "u64" | "i8" | "i16" | "i32" | "i64" | "f32" | "f64" => make(&name, K::Num),
                "char" => make("u32", K::Char),
                "Option" | "Vec" => {
                    let seg = p.path.segments.last().unwrap();
                    let PathArguments::AngleBracketed(a) = &seg.arguments else {
                        return Err(issue(t.span(), "type", "Missing generic element type"));
                    };
                    let args = a
                        .args
                        .iter()
                        .filter_map(|x| if let GenericArgument::Type(t) = x { Some(t) } else { None })
                        .collect::<Vec<_>>();
                    if args.len() != 1 {
                        return Err(issue(t.span(), "type", "Expected one generic element"));
                    }
                    let e = ty(args[0])?;
                    make(
                        &format!("{name}<{}>", e.blood),
                        if name == "Vec" {
                            K::Vec
                        } else if e.k == K::Str {
                            K::OptStr
                        } else {
                            K::Other
                        },
                    )
                }
                _ => Err(issue(t.span(), "type", format!("No proven Blood type mapping for `{}`", tokens(t)))),
            }
        }
        Type::Slice(s) => {
            let e = ty(&s.elem)?;
            make(&format!("[{}]", e.blood), K::Vec)
        }
        Type::Array(a)
            if matches!(&*a.elem, Type::Path(p) if p.path.is_ident("u8"))
                && matches!(&a.len, Expr::Lit(l) if matches!(&l.lit, Lit::Int(n) if n.base10_parse::<u64>().ok() == Some(8))) =>
        {
            make("[u8; 8]", K::Vec)
        }
        Type::Tuple(t) if t.elems.is_empty() => make("()", K::Other),
        _ => Err(issue(t.span(), "type", format!("Unsupported type `{}`", tokens(t)))),
    }
}
fn bstr(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            '$' => out.push_str("$$"),
            c if c.is_control() => out.push_str(&format!("\\u{{{:x}}}", c as u32)),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}
fn ident(s: &str) -> String {
    let s = s.strip_prefix("r#").unwrap_or(s);
    if [
        "fn",
        "type",
        "match",
        "let",
        "move",
        "pub",
        "mut",
        "priv",
        "as",
        "return",
        "self",
        "loop",
        "while",
        "for",
        "in",
        "else",
        "if",
        "continue",
        "break",
        "fail",
        "try",
        "catch",
        "needs",
        "fails",
        "namespace",
    ]
    .contains(&s)
    {
        format!("{s}_rust")
    } else {
        s.to_owned()
    }
}
fn safe_widen(a: &str, b: &str) -> bool {
    let rank = |x: &str| match x {
        "u8" => Some((0, 8)),
        "u16" => Some((0, 16)),
        "u32" => Some((0, 32)),
        "u64" => Some((0, 64)),
        "i8" => Some((1, 8)),
        "i16" => Some((1, 16)),
        "i32" => Some((1, 32)),
        "i64" => Some((1, 64)),
        "f32" => Some((2, 32)),
        "f64" => Some((2, 64)),
        _ => None,
    };
    matches!((rank(a),rank(b)),(Some((x,n)),Some((y,m))) if x==y&&n<m)
}
fn split_first(e: &Expr) -> Option<(&Expr, char, bool)> {
    let Expr::MethodCall(next) = e else { return None };
    if next.method != "next" || !next.args.is_empty() || next.turbofish.is_some() {
        return None;
    }
    let Expr::MethodCall(split) = &*next.receiver else { return None };
    let reverse = match split.method.to_string().as_str() {
        "split" => false,
        "rsplit" => true,
        _ => return None,
    };
    if split.args.len() != 1 || split.turbofish.is_some() {
        return None;
    }
    let Expr::Lit(lit) = &split.args[0] else { return None };
    let Lit::Char(delimiter) = &lit.lit else { return None };
    Some((&split.receiver, delimiter.value(), reverse))
}
// Small reusable AST recognizers. These never interpret token strings as Rust
// or silently accept effects inside closure bodies.
fn unparen(e: &Expr) -> &Expr {
    match e {
        Expr::Paren(p) => unparen(&p.expr),
        Expr::Group(g) => unparen(&g.expr),
        _ => e,
    }
}
fn method_call<'a>(e: &'a Expr, name: &str, arity: usize) -> Option<&'a ExprMethodCall> {
    let Expr::MethodCall(m) = unparen(e) else { return None };
    (m.method == name && m.args.len() == arity && m.turbofish.is_none()).then_some(m)
}
fn plain_binding(p: &Pat) -> Option<String> {
    let Pat::Ident(p) = p else { return None };
    (p.by_ref.is_none() && p.mutability.is_none() && p.subpat.is_none()).then(|| p.ident.to_string())
}
fn local_path(e: &Expr, var: &str) -> bool {
    matches!(unparen(e), Expr::Path(p) if p.qself.is_none() && p.path.is_ident(var))
}
fn plain_closure(e: &Expr, n: usize) -> Option<(&ExprClosure, Vec<String>)> {
    let Expr::Closure(c) = unparen(e) else { return None };
    if c.capture.is_some()
        || c.asyncness.is_some()
        || c.movability.is_some()
        || c.constness.is_some()
        || c.lifetimes.is_some()
        || !matches!(c.output, ReturnType::Default)
        || c.inputs.len() != n
    {
        return None;
    }
    let names = c.inputs.iter().map(plain_binding).collect::<Option<Vec<_>>>()?;
    if names.iter().collect::<BTreeSet<_>>().len() != n {
        return None;
    }
    Some((c, names))
}
fn single_tail(b: &Block) -> Option<&Expr> {
    match b.stmts.as_slice() {
        [Stmt::Expr(e, None)] => Some(e),
        _ => None,
    }
}
fn unsigned_u64(e: &Expr, explicit: bool) -> Option<String> {
    let Expr::Lit(l) = unparen(e) else { return None };
    let Lit::Int(n) = &l.lit else { return None };
    if (n.suffix() == "u64" || (!explicit && n.suffix().is_empty())) && n.base10_parse::<u64>().is_ok() {
        Some(format!("{}u64", n.base10_parse::<u64>().ok()?))
    } else {
        None
    }
}
fn exact_path(e: &Expr, a: &str, b: &str) -> bool {
    matches!(unparen(e),Expr::Path(p) if p.qself.is_none() && p.path.leading_colon.is_none() && p.path.segments.len()==2
      && p.path.segments[0].ident==a && p.path.segments[1].ident==b && p.path.segments.iter().all(|s|s.arguments.is_none()))
}
// Rust char::is_control is Unicode General Category Cc, exactly C0/C1.
fn rust_whitespace(cp: &str) -> String {
    format!(
        "(({cp} >= 9u32 && {cp} <= 13u32) || {cp} == 32u32 || {cp} == 133u32 || {cp} == 160u32 || {cp} == 5760u32 || ({cp} >= 8192u32 && {cp} <= 8202u32) || {cp} == 8232u32 || {cp} == 8233u32 || {cp} == 8239u32 || {cp} == 8287u32 || {cp} == 12288u32)"
    )
}
fn debug_safe_ascii(s: &str) -> bool {
    s.bytes().all(|b| (32..=126).contains(&b) && b != b'"' && b != b'\\')
}
fn debug_safe_pattern(p: &Pat) -> bool {
    match p {
        Pat::Lit(l) => matches!(&l.lit,Lit::Str(s) if debug_safe_ascii(&s.value())),
        Pat::Or(o) => o.cases.iter().all(debug_safe_pattern),
        _ => false,
    }
}
fn scalar_pred(e: &Expr, var: &str) -> Option<String> {
    let n = ident(var);
    match unparen(e) {
        Expr::Lit(l) if matches!(&l.lit, Lit::Bool(_)) => Some(tokens(&l.lit)),
        Expr::MethodCall(m)
            if m.method == "is_control" && m.args.is_empty() && m.turbofish.is_none() && local_path(&m.receiver, var) =>
        {
            Some(format!("({n} <= 31u32 || ({n} >= 127u32 && {n} <= 159u32))"))
        }
        Expr::MethodCall(m) if m.args.is_empty() && m.turbofish.is_none() && local_path(&m.receiver, var) => {
            let class = match m.method.to_string().as_str() {
                "is_ascii_alphanumeric" => {
                    format!("(({n}>=48u32 && {n}<=57u32)||({n}>=65u32 && {n}<=90u32)||({n}>=97u32 && {n}<=122u32))")
                }
                "is_ascii_alphabetic" => format!("(({n}>=65u32 && {n}<=90u32)||({n}>=97u32 && {n}<=122u32))"),
                "is_ascii_digit" => format!("({n}>=48u32 && {n}<=57u32)"),
                "is_ascii" => format!("({n}<128u32)"),
                _ => return None,
            };
            Some(class)
        }
        Expr::Unary(u) if matches!(u.op, UnOp::Not(_)) => Some(format!("!({})", scalar_pred(&u.expr, var)?)),
        Expr::Binary(b) if matches!(b.op, BinOp::And(_) | BinOp::Or(_)) => {
            Some(format!("({} {} {})", scalar_pred(&b.left, var)?, tokens(&b.op), scalar_pred(&b.right, var)?))
        }
        Expr::Binary(b) if matches!(b.op, BinOp::Eq(_) | BinOp::Ne(_)) => {
            let scalar_atom = |e: &Expr| {
                if local_path(e, var) {
                    Some(n.clone())
                } else if let Expr::Lit(l) = unparen(e) {
                    if let Lit::Char(c) = &l.lit { Some(format!("{}u32", c.value() as u32)) } else { None }
                } else {
                    None
                }
            };
            Some(format!("({} {} {})", scalar_atom(&b.left)?, tokens(&b.op), scalar_atom(&b.right)?))
        }
        Expr::Macro(m) if m.mac.path.is_ident("matches") => {
            let parser = |input: syn::parse::ParseStream| -> syn::Result<(Expr, Pat)> {
                let e = input.parse::<Expr>()?;
                input.parse::<Token![,]>()?;
                let p = Pat::parse_multi_with_leading_vert(input)?;
                if !input.is_empty() {
                    return Err(input.error("literal char alternatives only"));
                }
                Ok((e, p))
            };
            let (e, p) = parser.parse2(m.mac.tokens.clone()).ok()?;
            if !local_path(&e, var) {
                return None;
            }
            fn chars(p: &Pat, out: &mut Vec<u32>) -> bool {
                match p {
                    Pat::Lit(l) if matches!(&l.lit, Lit::Char(_)) => {
                        if let Lit::Char(c) = &l.lit {
                            out.push(c.value() as u32)
                        };
                        true
                    }
                    Pat::Or(o) => o.cases.iter().all(|p| chars(p, out)),
                    _ => false,
                }
            }
            let mut cs = vec![];
            if !chars(&p, &mut cs) || cs.is_empty() {
                return None;
            }
            Some(format!("({})", cs.into_iter().map(|c| format!("{n}=={c}u32")).collect::<Vec<_>>().join(" || ")))
        }
        _ => None,
    }
}
fn scalar_value(e: &Expr, var: &str) -> Option<String> {
    if local_path(e, var) {
        return Some(ident(var));
    }
    match unparen(e) {
        Expr::Lit(l) => {
            if let Lit::Char(c) = &l.lit {
                Some(format!("{}u32", c.value() as u32))
            } else {
                None
            }
        }
        Expr::Block(b) => scalar_value(single_tail(&b.block)?, var),
        Expr::If(i) => Some(format!(
            "if {} {{ {} }} else {{ {} }}",
            scalar_pred(&i.cond, var)?,
            scalar_value(single_tail(&i.then_branch)?, var)?,
            scalar_value(&i.else_branch.as_ref()?.1, var)?
        )),
        _ => None,
    }
}
fn string_map_value(e: &Expr, var: &str) -> Option<String> {
    if local_path(e, var) {
        return Some(format!("{}.clone()", ident(var)));
    }
    match unparen(e) {
        Expr::Lit(l) => {
            if let Lit::Str(s) = &l.lit {
                Some(bstr(&s.value()))
            } else {
                None
            }
        }
        Expr::Call(c) if c.args.is_empty() && exact_path(&c.func, "String", "new") => Some(bstr("")),
        Expr::MethodCall(m)
            if matches!(m.method.to_string().as_str(), "to_string" | "to_owned" | "clone")
                && m.args.is_empty()
                && m.turbofish.is_none()
                && local_path(&m.receiver, var) =>
        {
            Some(format!("{}.clone()", ident(var)))
        }
        Expr::Block(b) => string_map_value(single_tail(&b.block)?, var),
        Expr::If(i) if method_call(&i.cond, "is_empty", 0).is_some_and(|m| local_path(&m.receiver, var)) => Some(format!(
            "if {}.is_empty() {{ {} }} else {{ {} }}",
            ident(var),
            string_map_value(single_tail(&i.then_branch)?, var)?,
            string_map_value(&i.else_branch.as_ref()?.1, var)?
        )),
        // One captured string item and no explicit args. Reject every other
        // format field and escaped brace form rather than guessing its meaning.
        Expr::Macro(m) if m.mac.path.is_ident("format") => {
            let s = syn::parse2::<syn::LitStr>(m.mac.tokens.clone()).ok()?.value();
            let mark = format!("{{{var}}}");
            let (pre, post) = s.split_once(&mark)?;
            if pre.contains(['{', '}']) || post.contains(['{', '}']) {
                return None;
            }
            let pre = bstr(pre);
            let post = bstr(post);
            Some(format!("\"{}${{{}}}{}\"", &pre[1..pre.len() - 1], ident(var), &post[1..post.len() - 1]))
        }
        _ => None,
    }
}
fn path_local(e: &Expr) -> Option<String> {
    let Expr::Path(p) = unparen(e) else { return None };
    if p.qself.is_some()
        || p.path.leading_colon.is_some()
        || p.path.segments.len() != 1
        || !p.path.segments[0].arguments.is_none()
    {
        return None;
    }
    Some(last_path(&p.path))
}
fn exact_init(l: &Local, mutable: bool) -> Option<(String, &Expr)> {
    let Pat::Ident(p) = &l.pat else { return None };
    if p.by_ref.is_some() || p.subpat.is_some() || p.mutability.is_some() != mutable {
        return None;
    }
    let i = l.init.as_ref()?;
    if i.diverge.is_some() {
        return None;
    }
    Some((p.ident.to_string(), &i.expr))
}
fn closure_without_parameters(e: &Expr) -> Option<&Expr> {
    let (cl, _) = plain_closure(e, 0)?;
    Some(&cl.body)
}
fn literal_char(e: &Expr) -> Option<char> {
    let Expr::Lit(l) = unparen(e) else { return None };
    let Lit::Char(c) = &l.lit else { return None };
    Some(c.value())
}
fn parsed_i32_source(e: &Expr) -> Option<&Expr> {
    let Expr::MethodCall(m) = unparen(e) else { return None };
    if m.method != "parse" || !m.args.is_empty() {
        return None;
    }
    let a = m.turbofish.as_ref()?;
    if a.args.len() != 1
        || !matches!(&a.args[0],GenericArgument::Type(Type::Path(p)) if p.qself.is_none()&&p.path.is_ident("i32"))
    {
        return None;
    }
    Some(&m.receiver)
}
fn ok_binding(p: &Pat) -> Option<String> {
    let Pat::TupleStruct(p) = p else { return None };
    if p.qself.is_some() || !p.path.is_ident("Ok") || p.elems.len() != 1 {
        return None;
    }
    plain_binding(&p.elems[0])
}
struct E {
    env: BTreeMap<String, K>,
    types: BTreeMap<String, String>,
    constants: BTreeMap<String, Expr>,
    issues: Vec<Issue>,
    locals: BTreeSet<String>,
    debug_ascii: BTreeSet<String>,
    closure_depth: usize,
}
impl E {
    fn reject(&mut self, span: Span, what: &str, why: impl Into<String>) -> String {
        self.issues.push(issue(span, what, why));
        "<REFUSED>".into()
    }
    fn infer(&self, e: &Expr) -> K {
        match e {
            Expr::Lit(l) => match l.lit {
                Lit::Str(_) => K::Str,
                Lit::Bool(_) => K::Bool,
                Lit::Char(_) => K::Char,
                Lit::Byte(_) => K::Byte,
                Lit::Int(_) | Lit::Float(_) => K::Num,
                Lit::ByteStr(_) => K::Vec,
                _ => K::Other,
            },
            Expr::Path(p) => {
                let n = last_path(&p.path);
                self.env
                    .get(&n)
                    .copied()
                    .or_else(|| {
                        self.constants.get(&n).and_then(|x| if matches!(x, Expr::Lit(_)) { Some(self.infer(x)) } else { None })
                    })
                    .unwrap_or(K::Other)
            }
            Expr::MethodCall(m) => match m.method.to_string().as_str() {
                "len" => K::Num,
                "char_indices" if self.infer(&m.receiver) == K::Str => K::CharIndices,
                "strip_prefix" | "strip_suffix" if self.infer(&m.receiver) == K::Str => K::OptStr,
                "filter" if self.infer(&m.receiver) == K::OptStr => K::OptStr,
                "map_or" if self.infer(&m.receiver) == K::OptStr => K::Str,
                "unwrap_or" if self.infer(&m.receiver) == K::OptStr => K::Str,
                "is_empty"
                | "contains"
                | "starts_with"
                | "ends_with"
                | "eq_ignore_ascii_case"
                | "is_ascii_lowercase"
                | "is_ascii_uppercase"
                | "is_ascii_digit"
                | "is_ascii_alphanumeric"
                | "is_ascii"
                | "is_some"
                | "is_none" => K::Bool,
                "trim" | "trim_start" | "trim_end" | "to_ascii_lowercase" | "to_ascii_uppercase" | "to_string" | "to_owned"
                | "clone" | "replace" | "as_str" => self.infer(&m.receiver),
                "repeat" if self.infer(&m.receiver) == K::Str => K::Str,
                "join" if self.typed_str_collection(&m.receiver).is_some() => K::Str,
                _ => K::Other,
            },
            Expr::Try(t) if split_first(&t.expr).is_some_and(|(s, _, _)| self.infer(s) == K::Str) => K::Str,
            Expr::Macro(m) if last_path(&m.mac.path) == "format" => K::Str,
            Expr::Paren(p) => self.infer(&p.expr),
            Expr::Group(p) => self.infer(&p.expr),
            Expr::Reference(r) => self.infer(&r.expr),
            Expr::Binary(b) => match b.op {
                BinOp::Eq(_)
                | BinOp::Ne(_)
                | BinOp::Lt(_)
                | BinOp::Le(_)
                | BinOp::Gt(_)
                | BinOp::Ge(_)
                | BinOp::And(_)
                | BinOp::Or(_) => K::Bool,
                _ => self.infer(&b.left),
            },
            _ => K::Other,
        }
    }
    // Keep guards within proven read-only boolean expressions. Rust guards can
    // also run arbitrary side effects; the Blood match guard cannot, so do not
    // silently translate those, borrow-bound guards, or arbitrary predicates.
    fn pure_bool_guard(&self, e: &Expr) -> bool {
        match e {
            Expr::Path(p) if p.qself.is_none() && p.path.segments.len() == 1 => {
                self.env.get(&last_path(&p.path)) == Some(&K::Bool)
            }
            Expr::Lit(l) => matches!(l.lit, Lit::Bool(_)),
            Expr::Unary(u) if matches!(u.op, UnOp::Not(_)) => self.pure_bool_guard(&u.expr),
            Expr::Binary(b) if matches!(b.op, BinOp::And(_) | BinOp::Or(_) | BinOp::Eq(_) | BinOp::Ne(_)) => {
                self.pure_bool_guard(&b.left) && self.pure_bool_guard(&b.right)
            }
            Expr::Paren(p) => self.pure_bool_guard(&p.expr),
            Expr::Group(g) => self.pure_bool_guard(&g.expr),
            _ => false,
        }
    }
    fn typed_str_collection(&self, e: &Expr) -> Option<&str> {
        match e {
            Expr::Path(p) if p.qself.is_none() && p.path.segments.len() == 1 => {
                let t = self.types.get(&last_path(&p.path))?.as_str();
                matches!(t, "[str]" | "Vec<str>").then_some(t)
            }
            Expr::Paren(p) => self.typed_str_collection(&p.expr),
            Expr::Group(g) => self.typed_str_collection(&g.expr),
            _ => None,
        }
    }
    fn u64_count(&self, e: &Expr) -> bool {
        match e {
            Expr::Path(p) if p.qself.is_none() && p.path.segments.len() == 1 => {
                self.types.get(&last_path(&p.path)).is_some_and(|t| t == "u64")
            }
            Expr::Lit(l) => matches!(&l.lit, Lit::Int(i) if matches!(i.suffix(), "" | "usize" | "u64")),
            Expr::MethodCall(m) if m.method == "len" && m.args.is_empty() => matches!(self.infer(&m.receiver), K::Str | K::Vec),
            Expr::Paren(p) => self.u64_count(&p.expr),
            Expr::Group(g) => self.u64_count(&g.expr),
            _ => false,
        }
    }
    // A generated local must never shadow a user binding or an inlined
    // constant when lowering a multi-expression receiver.
    fn fresh_temp(&self, role: &str) -> String {
        for i in 0usize.. {
            let s = format!("hopper_{role}_{i}");
            if !self.env.contains_key(&s) && !self.constants.contains_key(&s) {
                return s;
            }
        }
        unreachable!()
    }
    // Contextually typed Rust String collection, never Vec<char>: a pure
    // one-scalar-to-one-scalar map, then finite take, then collect.
    fn char_map_collect(&mut self, e: &Expr) -> Option<String> {
        let collect = method_call(e, "collect", 0)?;
        let take = method_call(&collect.receiver, "take", 1)?;
        // Rust take's count is usize, not an arbitrary numeric expression.
        let Expr::Lit(count_lit) = unparen(&take.args[0]) else { return None };
        let Lit::Int(count_lit) = &count_lit.lit else { return None };
        if !matches!(count_lit.suffix(), "" | "usize") {
            return None;
        }
        let count = format!("{}u64", count_lit.base10_parse::<u64>().ok()?);
        let map = method_call(&take.receiver, "map", 1)?;
        let chars = method_call(&map.receiver, "chars", 0)?;
        if self.infer(&chars.receiver) != K::Str {
            return None;
        }
        let (cl, names) = plain_closure(&map.args[0], 1)?;
        let var = &names[0];
        let value = scalar_value(&cl.body, var)?;
        let src = self.expr(&chars.receiver);
        let old = self.env.insert(var.clone(), K::Char);
        let out = self.fresh_temp("char_output");
        let n = self.fresh_temp("char_count");
        if let Some(k) = old {
            self.env.insert(var.clone(), k);
        } else {
            self.env.remove(var);
        }
        Some(format!(
            "({{ let {out} = \"\"; let {n}=0u64; for {} in ({src}).chars() {{ if {n} >= {count} {{ break }}; std.text.push_scalar(mut {out}, {value}); {n} = {n}+1u64 }}; {out} }})",
            ident(var)
        ))
    }

    // split with a nonempty literal char; closed pure owned-string map;
    // explicit Vec<_> collection and join. Every field is visited in source
    // order, including empty/trailing fields, and source is evaluated once.
    fn split_map_join(&mut self, m: &ExprMethodCall) -> Option<String> {
        if m.method != "join" || m.args.len() != 1 || m.turbofish.is_some() {
            return None;
        }
        let Expr::Lit(sep) = unparen(&m.args[0]) else { return None };
        let Lit::Str(sep) = &sep.lit else { return None };
        let Expr::MethodCall(collect) = unparen(&m.receiver) else { return None };
        let generic = collect.turbofish.as_ref()?;
        if collect.method != "collect" || !collect.args.is_empty() || generic.args.len() != 1 {
            return None;
        }
        let GenericArgument::Type(Type::Path(t)) = &generic.args[0] else { return None };
        if t.qself.is_some() || t.path.leading_colon.is_some() || t.path.segments.len() != 1 || t.path.segments[0].ident != "Vec"
        {
            return None;
        }
        let PathArguments::AngleBracketed(a) = &t.path.segments[0].arguments else { return None };
        if a.args.len() != 1 || !matches!(&a.args[0], GenericArgument::Type(Type::Infer(_))) {
            return None;
        }
        let map = method_call(&collect.receiver, "map", 1)?;
        let split = method_call(&map.receiver, "split", 1)?;
        let Expr::Lit(delim) = unparen(&split.args[0]) else { return None };
        let Lit::Char(delim) = &delim.lit else { return None };
        if self.infer(&split.receiver) != K::Str {
            return None;
        }
        let (cl, names) = plain_closure(&map.args[0], 1)?;
        let var = &names[0];
        let value = string_map_value(&cl.body, var)?;
        let src = self.expr(&split.receiver);
        let old = self.env.insert(var.clone(), K::Str);
        let vec = self.fresh_temp("split_fields");
        if let Some(k) = old {
            self.env.insert(var.clone(), k);
        } else {
            self.env.remove(var);
        }
        Some(format!(
            "({{ let {vec}:Vec<str>=[]; for {} in std.text.split({src}, {}) {{ {vec}.push({value}) }}; std.text.join({vec}, {}) }})",
            ident(var),
            bstr(&delim.value().to_string()),
            bstr(&sep.value())
        ))
    }

    // u64 left fold of bytes with an explicit literal u64 seed and the
    // exact accumulator-xor-widened-byte, wrapping literal multiply update.
    // The to_le_bytes return remains a fixed eight-byte array.
    fn wrapping_byte_fold_le(&mut self, m: &ExprMethodCall) -> Option<String> {
        if m.method != "to_le_bytes" || !m.args.is_empty() || m.turbofish.is_some() {
            return None;
        }
        let fold = method_call(&m.receiver, "fold", 2)?;
        let seed = unsigned_u64(&fold.args[0], true)?;
        let iter = method_call(&fold.receiver, "iter", 0)?;
        if !matches!(unparen(&iter.receiver),Expr::Path(p) if p.qself.is_none() && p.path.segments.len()==1 && self.types.get(&last_path(&p.path)).is_some_and(|t|t=="[u8]"||t=="Vec<u8>"))
        {
            return None;
        }
        let (cl, names) = plain_closure(&fold.args[1], 2)?;
        let mul = method_call(&cl.body, "wrapping_mul", 1)?;
        let factor = unsigned_u64(&mul.args[0], false)?;
        let Expr::Binary(xor) = unparen(&mul.receiver) else { return None };
        if !matches!(xor.op, BinOp::BitXor(_)) || !local_path(&xor.left, &names[0]) {
            return None;
        }
        let Expr::Call(conv) = unparen(&xor.right) else { return None };
        if conv.args.len() != 1 || !exact_path(&conv.func, "u64", "from") {
            return None;
        }
        let Expr::Unary(deref) = unparen(&conv.args[0]) else { return None };
        if !matches!(deref.op, UnOp::Deref(_)) || !local_path(&deref.expr, &names[1]) {
            return None;
        }
        let source = self.expr(&iter.receiver);
        let sum = self.fresh_temp("fold_sum");
        let byte = self.fresh_temp("fold_byte");
        let dst = self.fresh_temp("fold_bytes");
        Some(format!(
            "({{ let {sum}={seed}; for {byte} in {source} {{ {sum}=({sum} ^ {byte}.to_u64()).wrapping_mul({factor}) }}; let {dst}:[u8; 8]=[0u8;8]; std.bytes.store_u64_le_slice(mut {dst}, 0u64, {sum}); {dst} }})"
        ))
    }

    fn rust_trim(&self, source: &str, method: &str) -> String {
        // Rust str::trim uses Unicode White_Space; Blood trim uses ASCII
        // whitespace. Scan UTF-8 scalar boundaries, not arbitrary bytes.
        let src = self.fresh_temp("trim_src");
        let lo = self.fresh_temp("trim_lo");
        let hi = self.fresh_temp("trim_hi");
        let pos = self.fresh_temp("trim_index");
        let cp = self.fresh_temp("trim_scalar");
        let seen = self.fresh_temp("trim_seen");
        let ws = rust_whitespace(&cp);
        let width =
            format!("(if {cp}<128u32 {{1u64}} else if {cp}<2048u32 {{2u64}} else if {cp}<65536u32 {{3u64}} else {{4u64}})");
        let start = if method == "trim_end" { "0u64".to_owned() } else { lo.clone() };
        let end = if method == "trim_start" { format!("{src}.len()") } else { hi.clone() };
        format!(
            "({{ let {src}={source}; let {lo}=0u64; let {hi}=0u64; let {seen}=false; for ({pos},{cp}) in {src}.char_indices() {{ if !{ws} {{ if !{seen} {{ {lo}={pos}; {seen}=true }}; {hi}={pos}+{width} }} }}; if !{seen} {{ \"\" }} else {{ {src}[{start}..{end}].clone() }} }})"
        )
    }
    fn debug_safe_value(&self, e: &Expr) -> bool {
        match unparen(e) {
            Expr::Lit(l) => matches!(&l.lit,Lit::Str(s) if debug_safe_ascii(&s.value())),
            Expr::Path(p) => p.qself.is_none() && p.path.segments.len() == 1 && self.debug_ascii.contains(&last_path(&p.path)),
            Expr::MethodCall(m)
                if matches!(
                    m.method.to_string().as_str(),
                    "to_ascii_lowercase" | "to_ascii_uppercase" | "to_owned" | "to_string"
                ) && m.args.is_empty()
                    && m.turbofish.is_none() =>
            {
                self.debug_safe_value(&m.receiver)
            }
            _ => false,
        }
    }
    fn expr(&mut self, e: &Expr) -> String {
        match e {
            Expr::Lit(l) => match &l.lit {
                Lit::Str(s) => bstr(&s.value()),
                Lit::Bool(b) => b.value.to_string(),
                Lit::Int(n) => {
                    let suf = n.suffix();
                    let text = n.to_string();
                    if suf == "usize" {
                        format!("{}u64", &text[..text.len() - suf.len()])
                    } else if suf == "isize" {
                        format!("{}i64", &text[..text.len() - suf.len()])
                    } else {
                        text
                    }
                }
                Lit::Float(n) => n.to_string(),
                Lit::Char(c) => format!("{}u32", c.value() as u32),
                Lit::Byte(c) => format!("{}u8", c.value()),
                Lit::ByteStr(s) => format!("[{}]", s.value().iter().map(|x| format!("{x}u8")).collect::<Vec<_>>().join(", ")),
                _ => self.reject(e.span(), "literal", "Unsupported Rust literal"),
            },
            Expr::Path(p) if p.qself.is_none() => {
                let n = last_path(&p.path);
                if p.path.segments.len() == 1 {
                    if self.env.contains_key(&n) {
                        ident(&n)
                    } else if let Some(c) = self.constants.get(&n).cloned() {
                        if matches!(c, Expr::Lit(_)) {
                            self.expr(&c)
                        } else {
                            self.reject(e.span(), "constant", "Nonliteral constant requires reviewed mapping")
                        }
                    } else if n == "None" {
                        ".None".into()
                    } else {
                        self.reject(e.span(), "path", format!("Unresolved value `{n}`"))
                    }
                } else {
                    self.reject(e.span(), "path", format!("Unresolved qualified value `{}`", tokens(&p.path)))
                }
            }
            Expr::Paren(p) => format!("({})", self.expr(&p.expr)),
            Expr::Group(g) => self.expr(&g.expr),
            Expr::Reference(r) if r.mutability.is_none() => self.expr(&r.expr),
            Expr::Try(t) => {
                // Rust's str split(nonempty char).next() is always Some,
                // including empty source, absent separator, and trailing
                // separator. Evaluate source exactly once and use the owned
                // string half of Blood's proven split_once/rsplit_once.
                if let Some((source, delimiter, reverse)) = split_first(&t.expr) {
                    if self.infer(source) == K::Str {
                        let subject = self.expr(source);
                        let temp = self.fresh_temp("split_source");
                        let sep = bstr(&delimiter.to_string());
                        let method = if reverse { "rsplit_once" } else { "split_once" };
                        let field = if reverse { "after" } else { "before" };
                        return format!(
                            "({{ let {temp} = {subject}; match try std.text.{method}({temp}, {sep}) {{ .Ok {{value}} => value.{field}, .Err {{..}} => {temp}.clone() }} }})"
                        );
                    }
                }
                self.reject(
                    e.span(),
                    "try",
                    "Only str split/rsplit with a literal char followed immediately by next()? has a proven Option-free lowering",
                )
            }
            Expr::Unary(u) => {
                let op = match u.op {
                    UnOp::Not(_) => "!",
                    UnOp::Neg(_) => "-",
                    _ => {
                        return self.reject(
                            e.span(),
                            "unary",
                            "Dereference and other unary operators require ownership/type proof",
                        );
                    }
                };
                format!("({op}{})", self.expr(&u.expr))
            }
            Expr::Binary(b) => {
                let op = tokens(&b.op);
                if [
                    "+", "-", "*", "/", "%", "&&", "||", "==", "!=", "<", ">", "<=", ">=", "&", "|", "^", "<<", ">>", "+=", "-=",
                    "*=", "/=", "%=",
                ]
                .contains(&op.as_str())
                {
                    if op == "+" && (self.infer(&b.left) == K::Str || self.infer(&b.right) == K::Str) {
                        return self.reject(
                            e.span(),
                            "binary",
                            "String addition requires explicit ownership and interpolation mapping",
                        );
                    }
                    format!("({} {op} {})", self.expr(&b.left), self.expr(&b.right))
                } else {
                    self.reject(e.span(), "binary", format!("Unmapped operator `{op}`"))
                }
            }
            Expr::Assign(a) => format!("{} = {}", self.expr(&a.left), self.expr(&a.right)),
            Expr::If(i) => {
                let c = self.expr(&i.cond);
                let body = self.block(&i.then_branch);
                let suffix = if let Some((_, e)) = &i.else_branch { format!(" else {}", self.expr(e)) } else { "".into() };
                format!("if {c} {body}{suffix}")
            }
            Expr::Block(b) => self.block(&b.block),
            Expr::Return(r) => {
                if let Some(v) = &r.expr {
                    format!("return {}", self.expr(v))
                } else {
                    "return".into()
                }
            }
            Expr::MethodCall(m) => self.method(m),
            Expr::Macro(m) => self.mac(&m.mac),
            Expr::Call(c) => {
                if let Expr::Path(p) = &*c.func {
                    let n = last_path(&p.path);
                    if p.path.segments.len() == 1 && n == "Some" && c.args.len() == 1 {
                        return format!(".Some({})", self.expr(&c.args[0]));
                    }
                }
                self.reject(
                    e.span(),
                    "call",
                    format!("Unresolved function call `{}`; map dependency before drafting", tokens(&c.func)),
                )
            }
            Expr::Match(m) => {
                let subject = self.expr(&m.expr);
                let mut arms = Vec::new();
                for a in &m.arms {
                    let p = self.pattern(&a.pat);
                    let guard =
                        match &a.guard {
                            Some((_, guard)) if self.pure_bool_guard(guard) => format!(" if {}", self.expr(guard)),
                            Some(_) => return self.reject(
                                a.span(),
                                "match",
                                "Guarded match requires a plain, read-only typed boolean expression (no calls or side effects)",
                            ),
                            None => String::new(),
                        };
                    // Refine only a direct format tail in a literal-only arm;
                    // no intervening statements or mutating argument evaluations.
                    let saved = std::mem::take(&mut self.debug_ascii);
                    let tail = match unparen(&a.body) {
                        Expr::Block(b) => single_tail(&b.block).map(unparen),
                        e => Some(e),
                    };
                    if a.guard.is_none() && debug_safe_pattern(&a.pat) && matches!(tail, Some(Expr::Macro(_))) {
                        if let Some(var) = path_local(&m.expr) {
                            if self.env.get(&var) == Some(&K::Str) {
                                self.debug_ascii.insert(var);
                            }
                        }
                    }
                    let v = self.expr(&a.body);
                    self.debug_ascii = saved;
                    arms.push(format!("{p}{guard} => {v}"))
                }
                format!("match {subject} {{ {} }}", arms.join(", "))
            }
            Expr::Cast(c) => {
                let t = match ty(&c.ty) {
                    Ok(t) => t,
                    Err(i) => {
                        self.issues.push(i);
                        return "<REFUSED>".into();
                    }
                };
                let from = if let Expr::Path(p) = &*c.expr { self.types.get(&last_path(&p.path)).cloned() } else { None };
                if from.as_deref() == Some(&t.blood) {
                    self.expr(&c.expr)
                } else if from.as_ref().is_some_and(|f| safe_widen(f, &t.blood)) {
                    format!("({}).to_{}()", self.expr(&c.expr), t.blood)
                } else {
                    self.reject(e.span(),"cast","Only identical-width mapped types or proven widening primitive casts are drafted; narrowing/unknown casts require review")
                }
            }
            _ => self.reject(
                e.span(),
                "expression",
                format!("No proven draft rule for `{}`", tokens(e).chars().take(160).collect::<String>()),
            ),
        }
    }
    fn pattern(&mut self, p: &Pat) -> String {
        match p {
            Pat::Wild(_) => "_".into(),
            Pat::Lit(l) => self.expr(&Expr::Lit(l.clone())),
            Pat::Or(o) => o.cases.iter().map(|p| self.pattern(p)).collect::<Vec<_>>().join(" | "),
            Pat::Path(p) if last_path(&p.path) == "None" => ".None".into(),
            _ => self.reject(p.span(), "pattern", format!("Unmapped match pattern `{}`", tokens(p))),
        }
    }
    fn method(&mut self, m: &ExprMethodCall) -> String {
        if let Some(code) = text_iter::emit(self, m) {
            return code;
        }
        let name = m.method.to_string();
        let k = self.infer(&m.receiver);
        if name == "is_none" && m.args.is_empty() && m.turbofish.is_none() {
            if let Expr::MethodCall(op) = unparen(&m.receiver) {
                let n = op.method.to_string();
                if matches!(n.as_str(), "checked_add" | "checked_sub" | "checked_mul")
                    && op.args.len() == 1
                    && op.turbofish.is_none()
                    && [&*op.receiver, &op.args[0]]
                        .iter()
                        .all(|e| path_local(e).is_some_and(|v| self.types.get(&v).is_some_and(|t| t == "i32")))
                {
                    let r = self.expr(&op.receiver);
                    let a = self.expr(&op.args[0]);
                    return format!("(match try std.i32.{n}({r},{a}) {{ .Ok {{..}} => false, .Err {{..}} => true }})");
                }
            }
        }
        if let Some(v) = self.wrapping_byte_fold_le(m) {
            return v;
        }
        if let Some(v) = self.split_map_join(m) {
            return v;
        }
        // Option<&str>::filter only invokes the read-only predicate for Some.
        // Keep the initial subset precisely a single string predicate over the
        // plain closure parameter with a literal pattern, with no captures.
        if name == "filter" && k == K::OptStr && m.args.len() == 1 && m.turbofish.is_none() {
            if let Expr::Closure(cl) = &m.args[0] {
                if cl.capture.is_none() && cl.inputs.len() == 1 && cl.asyncness.is_none() {
                    if let Pat::Ident(p) = &cl.inputs[0] {
                        if p.by_ref.is_none() && p.mutability.is_none() && p.subpat.is_none() {
                            if let Expr::MethodCall(pred) = &*cl.body {
                                if matches!(pred.method.to_string().as_str(), "starts_with" | "ends_with" | "contains")
                                    && matches!(&*pred.receiver, Expr::Path(e) if e.path.is_ident(&p.ident))
                                    && pred.args.len() == 1
                                    && pred.turbofish.is_none()
                                {
                                    if let Expr::Lit(lit) = &pred.args[0] {
                                        let pattern = match &lit.lit {
                                            Lit::Str(s) => Some(s.value()),
                                            Lit::Char(c) => Some(c.value().to_string()),
                                            _ => None,
                                        };
                                        if let Some(pattern) = pattern {
                                            let value = self.fresh_temp("filter_value");
                                            let receiver = self.expr(&m.receiver);
                                            let pattern = bstr(&pattern);
                                            let method = pred.method.to_string();
                                            return format!(
                                                "(match {receiver} {{ .Some({value}) => if {value}.{method}({pattern}) {{ Option.Some<str>({value}.clone()) }} else {{ Option.None<str> }}, .None => Option.None<str> }})"
                                            );
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
            return self.reject(
                m.span(),
                "method",
                "Option<str>::filter only supports a read-only closure calling a string predicate with a literal pattern",
            );
        }
        // Unlike a fallback operator, Rust map_or evaluates its fallback
        // eagerly, even when the option is Some. Preserve that order, and
        // only accept the known str::to_string conversion (not arbitrary map).
        if name == "map_or" && k == K::OptStr && m.args.len() == 2 && m.turbofish.is_none() {
            if self.infer(&m.args[0]) == K::Str
                && matches!(&m.args[1], Expr::Path(p) if p.qself.is_none() && p.path.leading_colon.is_none() && p.path.segments.len()==2 && p.path.segments[0].ident=="str" && p.path.segments[1].ident=="to_string" && p.path.segments.iter().all(|s| s.arguments.is_none()))
            {
                let receiver = self.expr(&m.receiver);
                let default = self.expr(&m.args[0]);
                let option = self.fresh_temp("map_option");
                let fallback = self.fresh_temp("map_fallback");
                let value = self.fresh_temp("map_value");
                return format!(
                    "({{ let {option} = {receiver}; let {fallback} = {default}; match {option} {{ .Some({value}) => {value}.clone(), .None => {fallback}.clone() }} }})"
                );
            }
            return self.reject(
                m.span(),
                "method",
                "Option<str>::map_or only supports a string default and str::to_string mapper",
            );
        }
        // A bounded, typed char_indices iterator pattern. Preserve UTF-8 byte
        // offsets and closure-local bindings; only a final bool.then_some(u64)
        // is proven here, not arbitrary Rust iterator or closure semantics.
        if name == "find_map" && k == K::CharIndices && m.args.len() == 1 {
            if let Expr::Closure(cl) = &m.args[0] {
                if cl.inputs.len() == 1 && cl.capture.is_none() {
                    if let Pat::Tuple(tuple) = &cl.inputs[0] {
                        if tuple.elems.len() == 2 {
                            if let (Pat::Ident(i), Pat::Ident(c)) = (&tuple.elems[0], &tuple.elems[1]) {
                                let index = i.ident.to_string();
                                let scalar = c.ident.to_string();
                                let simple =
                                    |p: &syn::PatIdent| p.by_ref.is_none() && p.mutability.is_none() && p.subpat.is_none();
                                if simple(i)
                                    && simple(c)
                                    && index != scalar
                                    && matches!(&*cl.body, Expr::Block(b) if matches!(b.block.stmts.last(), Some(Stmt::Expr(Expr::MethodCall(t), None)) if t.method == "then_some" && t.args.len() == 1 && matches!(&t.args[0], Expr::Path(p) if p.path.is_ident(&index))))
                                {
                                    struct EarlyExit(bool);
                                    impl<'ast> Visit<'ast> for EarlyExit {
                                        fn visit_expr_return(&mut self, _: &'ast syn::ExprReturn) {
                                            self.0 = true;
                                        }
                                        fn visit_expr_break(&mut self, _: &'ast syn::ExprBreak) {
                                            self.0 = true;
                                        }
                                        fn visit_expr_continue(&mut self, _: &'ast syn::ExprContinue) {
                                            self.0 = true;
                                        }
                                        fn visit_expr_closure(&mut self, _: &'ast syn::ExprClosure) {
                                            self.0 = true;
                                        }
                                        fn visit_expr_try(&mut self, _: &'ast syn::ExprTry) {
                                            self.0 = true;
                                        }
                                    }
                                    let mut control = EarlyExit(false);
                                    control.visit_expr(&cl.body);
                                    if control.0 {
                                        return self.reject(
                                            cl.span(),
                                            "closure",
                                            "Early exit and nested closures require review",
                                        );
                                    }
                                    let r = self.expr(&m.receiver);
                                    let saved_env = self.env.clone();
                                    let saved_types = self.types.clone();
                                    self.env.insert(index.clone(), K::Num);
                                    self.types.insert(index.clone(), "u64".into());
                                    self.env.insert(scalar.clone(), K::Char);
                                    self.types.insert(scalar.clone(), "u32".into());
                                    self.closure_depth += 1;
                                    let body = self.expr(&cl.body);
                                    self.closure_depth -= 1;
                                    self.env = saved_env;
                                    self.types = saved_types;
                                    return format!(
                                        "(for ({}, {}) in {r} {{ match {body} {{ .Some(value) => break Option.Some<u64>(value), .None => {{}} }} }} else {{ Option.None<u64> }})",
                                        ident(&index),
                                        ident(&scalar)
                                    );
                                }
                            }
                        }
                    }
                }
            }
        }
        if matches!(name.as_str(), "all" | "any") && m.args.len() == 1 {
            if let Expr::MethodCall(it) = &*m.receiver {
                if it.args.is_empty() && matches!(it.method.to_string().as_str(), "chars" | "bytes") {
                    if let Expr::Closure(cl) = &m.args[0] {
                        if cl.inputs.len() == 1 {
                            if let Pat::Ident(v) = &cl.inputs[0] {
                                let src = self.expr(&it.receiver);
                                let old =
                                    self.env.insert(v.ident.to_string(), if it.method == "chars" { K::Char } else { K::Byte });
                                let old_ty = self
                                    .types
                                    .insert(v.ident.to_string(), if it.method == "chars" { "u32".into() } else { "u8".into() });
                                self.closure_depth += 1;
                                let pred = self.expr(&cl.body);
                                self.closure_depth -= 1;
                                if let Some(k) = old {
                                    self.env.insert(v.ident.to_string(), k);
                                } else {
                                    self.env.remove(&v.ident.to_string());
                                }
                                if let Some(t) = old_ty {
                                    self.types.insert(v.ident.to_string(), t);
                                } else {
                                    self.types.remove(&v.ident.to_string());
                                }
                                let seq = if it.method == "chars" {
                                    format!("({src}).chars()")
                                } else {
                                    format!("std.bytes.of_str({src})")
                                };
                                let var = ident(&v.ident.to_string());
                                return if name == "all" {
                                    format!("(for {var} in {seq} {{ if !({pred}) {{ break false }} }} else {{ true }})")
                                } else {
                                    format!("(for {var} in {seq} {{ if {pred} {{ break true }} }} else {{ false }})")
                                };
                            }
                        }
                    }
                }
            }
        }
        let r = self.expr(&m.receiver);
        let args = m
            .args
            .iter()
            .map(|x| {
                if k == K::Str
                    && matches!(
                        name.as_str(),
                        "contains" | "starts_with" | "ends_with" | "replace" | "strip_prefix" | "strip_suffix"
                    )
                {
                    if let Expr::Lit(l) = x {
                        if let Lit::Char(c) = &l.lit {
                            return bstr(&c.value().to_string());
                        }
                    }
                    self.expr(x)
                } else {
                    self.expr(x)
                }
            })
            .collect::<Vec<_>>();
        let ar = args.join(", ");
        let n = args.len();
        match (name.as_str(), k, n) {
            ("char_indices", K::Str, 0) => format!("({r}).char_indices()"),
            ("then_some", K::Bool, 1) if matches!(&m.args[0], Expr::Path(p) if p.path.segments.len()==1 && self.types.get(&last_path(&p.path)).is_some_and(|t| t=="u64")) =>
            {
                format!("(if {r} {{ Option.Some<u64>({ar}) }} else {{ Option.None<u64> }})")
            }
            ("len" | "is_empty", K::Str | K::Vec, 0) => format!("({r}).{name}()"),
            ("starts_with" | "ends_with" | "contains", K::Str, 1) => {
                if self.infer(&m.args[0]) == K::Char && !matches!(&m.args[0], Expr::Lit(_)) {
                    format!("({r}).{name}(std.text.from_scalar({ar}))")
                } else {
                    format!("({r}).{name}({ar})")
                }
            }
            ("strip_prefix" | "strip_suffix", K::Str, 1)
                if self.infer(&m.args[0]) == K::Str || matches!(&m.args[0], Expr::Lit(l) if matches!(l.lit, Lit::Char(_))) =>
            {
                format!(
                    "(match try ({r}).{name}({ar}) {{ .Ok {{value}} => Option.Some<str>(value), .Err {{..}} => Option.None<str> }})"
                )
            }
            ("unwrap_or", K::OptStr, 1) if matches!(&m.args[0], Expr::Lit(l) if matches!(l.lit, Lit::Str(_))) => {
                format!("(({r}) ?? {ar})")
            }
            ("is_ascii", K::Str, 0) => format!("std.text.is_ascii({r})"),
            ("is_ascii", K::Char, 0) => format!("(({r}) < 128u32)"),
            ("is_ascii", K::Byte, 0) => format!("(({r}) < 128u8)"),
            ("repeat", K::Str, 1) if self.u64_count(&m.args[0]) => format!("std.text.repeat({r}, {ar})"),
            ("join", K::Vec, 1) if self.infer(&m.args[0]) == K::Str => match self.typed_str_collection(&m.receiver) {
                Some("[str]") => format!("std.text.join(({r}).to_vec(), {ar})"),
                Some("Vec<str>") => format!("std.text.join({r}, {ar})"),
                _ => self.reject(m.span(), "method", "join requires a known string slice or string vector"),
            },
            ("replace", K::Str, 2) => format!("({r}).replace({ar})"),
            ("trim" | "trim_start" | "trim_end", K::Str, 0) => self.rust_trim(&r, &name),
            ("clone" | "to_string" | "to_owned" | "as_str", K::Str, 0) => format!("({r}).clone()"),
            ("to_ascii_lowercase", K::Str, 0) => format!("std.text.ascii_lower_str({r})"),
            ("to_ascii_uppercase", K::Str, 0) => format!("std.text.ascii_upper_str({r})"),
            ("eq_ignore_ascii_case", K::Str, 1) => {
                format!("(std.text.ascii_lower_str({r}) == std.text.ascii_lower_str({ar}))")
            }
            (
                "is_ascii_lowercase"
                | "is_ascii_uppercase"
                | "is_ascii_digit"
                | "is_ascii_alphanumeric"
                | "is_ascii_alphabetic"
                | "is_ascii_hexdigit"
                | "is_ascii_whitespace",
                K::Byte | K::Char,
                0,
            ) => {
                let f = match name.as_str() {
                    "is_ascii_lowercase" => "is_ascii_lower",
                    "is_ascii_uppercase" => "is_ascii_upper",
                    "is_ascii_alphanumeric" => "is_ascii_alnum",
                    "is_ascii_alphabetic" => "is_ascii_alpha",
                    "is_ascii_whitespace" => "is_ascii_space",
                    x => x,
                };
                if k == K::Char {
                    format!("(({r}) < 128u32 && std.text.{f}(({r}).to_u8()))")
                } else {
                    format!("std.text.{f}({r})")
                }
            }
            ("is_some", K::Other | K::OptStr, 0) => format!("({r} is .Some)"),
            ("is_none", K::Other | K::OptStr, 0) => format!("({r} is .None)"),
            ("min" | "max", K::Num | K::Byte, 1) => format!("std.num.{name}({r}, {ar})"),
            _ => {
                self.reject(m.span(), "method", format!("No proven mapping for `{name}` on inferred receiver; review dependency"))
            }
        }
    }
    fn mac(&mut self, m: &Macro) -> String {
        let name = last_path(&m.path);
        if name == "format" {
            let parser = Punctuated::<Expr, Comma>::parse_terminated;
            let Ok(a) = parser.parse2(m.tokens.clone()) else {
                return self.reject(m.span(), "macro", "Malformed format arguments");
            };
            let Some(Expr::Lit(l)) = a.first() else {
                return self.reject(m.span(), "macro", "Dynamic format string");
            };
            let Lit::Str(s) = &l.lit else {
                return self.reject(m.span(), "macro", "Nonliteral format string");
            };
            let format_text = s.value();
            let mut fmt = format_text.chars().peekable();
            let mut out = String::from("\"");
            let mut pos = 1;
            while let Some(c) = fmt.next() {
                if c == '{' {
                    if fmt.peek() == Some(&'{') {
                        fmt.next();
                        out.push('{');
                        continue;
                    }
                    let mut key = String::new();
                    let mut closed = false;
                    for x in fmt.by_ref() {
                        if x == '}' {
                            closed = true;
                            break;
                        }
                        key.push(x)
                    }
                    if !closed {
                        return self.reject(m.span(), "format", "Unterminated format field");
                    }
                    let debug = key == ":?";
                    let value = if key.is_empty() || debug {
                        if pos >= a.len() {
                            return self.reject(m.span(), "format", "Missing positional argument");
                        }
                        if debug && (a.len() != 2 || !self.debug_safe_value(&a[pos])) {
                            return self.reject(m.span(),"format","Debug formatting requires one printable, unescaped ASCII string proven by literal or exact match arm");
                        }
                        let v = self.expr(&a[pos]);
                        pos += 1;
                        v
                    } else if key.chars().all(|c| c.is_ascii_alphanumeric() || c == '_')
                        && key.chars().next().is_some_and(|c| !c.is_ascii_digit())
                    {
                        if self.env.contains_key(&key) {
                            ident(&key)
                        } else if let Some(x) = self.constants.get(&key).cloned() {
                            self.expr(&x)
                        } else {
                            return self.reject(m.span(), "format", format!("Unresolved format capture {key}"));
                        }
                    } else {
                        return self.reject(m.span(), "format", format!("Format specifier `{key}` requires review"));
                    };
                    if debug {
                        out.push('\\');
                        out.push('"');
                    }
                    out.push_str("${");
                    out.push_str(&value);
                    out.push('}');
                    if debug {
                        out.push('\\');
                        out.push('"');
                    }
                } else if c == '}' && fmt.peek() == Some(&'}') {
                    fmt.next();
                    out.push('}')
                } else {
                    let e = bstr(&c.to_string());
                    out.push_str(&e[1..e.len() - 1])
                }
            }
            if pos != a.len() {
                return self.reject(m.span(), "format", "Unused or named explicit format arguments require review");
            };
            out.push('"');
            out
        } else if name == "matches" {
            let parser = |input: syn::parse::ParseStream| -> syn::Result<(Expr, Pat)> {
                let e = input.parse::<Expr>()?;
                input.parse::<Token![,]>()?;
                let p = Pat::parse_multi_with_leading_vert(input)?;
                if input.peek(Token![,]) {
                    input.parse::<Token![,]>()?;
                }
                if !input.is_empty() {
                    return Err(input.error("Guarded/nonliteral matches! requires review"));
                }
                Ok((e, p))
            };
            match parser.parse2(m.tokens.clone()) {
                Ok((v, p)) => format!("(match {} {{ {} => true, _ => false }})", self.expr(&v), self.pattern(&p)),
                Err(_) => self.reject(m.span(), "macro", "Unsupported matches! pattern/guard"),
            }
        } else {
            self.reject(m.span(), "macro", format!("Macro `{name}` requires explicit expansion/review"))
        }
    }
    fn parsed_i32_pair(&mut self, l: &Local) -> Option<Vec<String>> {
        // The let-else return must return from the generated function, never
        // from a Rust closure that was transformed into an inline Blood loop.
        if self.closure_depth != 0 {
            return None;
        }

        let Pat::Tuple(p) = &l.pat else { return None };
        if p.elems.len() != 2 {
            return None;
        }
        let names = [ok_binding(&p.elems[0])?, ok_binding(&p.elems[1])?];
        if names[0] == names[1] {
            return None;
        }
        let init = l.init.as_ref()?;
        let (_, diverge) = init.diverge.as_ref()?;
        let Expr::Block(b) = unparen(diverge) else { return None };
        let Expr::Return(ret) = single_tail(&b.block)? else { return None };
        if !matches!(ret.expr.as_deref(),Some(Expr::Lit(l)) if matches!(&l.lit,Lit::Bool(v) if !v.value)) {
            return None;
        }
        let Expr::Tuple(t) = unparen(&init.expr) else { return None };
        if t.elems.len() != 2 {
            return None;
        }
        let sources = [parsed_i32_source(&t.elems[0])?, parsed_i32_source(&t.elems[1])?];
        if !sources.iter().all(|e| path_local(e).is_some_and(|n| self.env.get(&n) == Some(&K::Str))) {
            return None;
        }
        let source = [self.expr(sources[0]), self.expr(sources[1])];
        // Insert new binding names before allocating generated locals, avoiding
        // collisions, but only after evaluating the original source expressions.
        for n in &names {
            self.env.insert(n.clone(), K::Num);
            self.types.insert(n.clone(), "i32".into());
            self.locals.insert(n.clone());
        }
        let a = self.fresh_temp("parse_first");
        let b = self.fresh_temp("parse_second");
        Some(vec![
            format!("let {a}:Option<i32> = try std.num.parse_i32({})", source[0]),
            format!("let {b}:Option<i32> = try std.num.parse_i32({})", source[1]),
            format!("let {}:i32 = match {a} {{ .Some(value) => value, .None => return false }}", ident(&names[0])),
            format!("let {}:i32 = match {b} {{ .Some(value) => value, .None => return false }}", ident(&names[1])),
        ])
    }

    // A two-local iterator setup yielding the scalar immediately after each
    // separator. The Rust scanner consumes both separator and following scalar;
    // a terminal separator yields None and stops, never invokes the predicate.
    fn escaped_all_block(&mut self, b: &Block) -> Option<String> {
        let [Stmt::Local(chars), Stmt::Local(escapes), Stmt::Expr(tail, None)] = b.stmts.as_slice() else { return None };
        let (char_name, char_init) = exact_init(chars, true)?;
        let (esc_name, esc_init) = exact_init(escapes, true)?;
        if char_name == esc_name {
            return None;
        }
        let chars = method_call(char_init, "chars", 0)?;
        let src_name = path_local(&chars.receiver)?;
        if self.env.get(&src_name) != Some(&K::Str) || [&char_name, &esc_name].contains(&&src_name) {
            return None;
        }
        let Expr::Call(from) = unparen(esc_init) else { return None };
        if !matches!(unparen(&from.func),Expr::Path(p) if p.qself.is_none() && p.path.leading_colon.is_none() && p.path.segments.len()==3 && p.path.segments[0].ident=="std"&&p.path.segments[1].ident=="iter"&&p.path.segments[2].ident=="from_fn"&&p.path.segments.iter().all(|s|s.arguments.is_none()))
            || from.args.len() != 1
        {
            return None;
        }
        let closure = closure_without_parameters(&from.args[0])?;
        let and_then = method_call(closure, "and_then", 1)?;
        let Expr::Closure(then) = unparen(&and_then.args[0]) else { return None };
        if then.capture.is_some()
            || then.asyncness.is_some()
            || then.constness.is_some()
            || then.movability.is_some()
            || then.lifetimes.is_some()
            || then.inputs.len() != 1
            || !matches!(then.inputs[0], Pat::Wild(_))
            || !matches!(then.output, ReturnType::Default)
        {
            return None;
        }
        if !method_call(&then.body, "next", 0).is_some_and(|m| local_path(&m.receiver, &char_name)) {
            return None;
        }
        let find = method_call(&and_then.receiver, "find", 1)?;
        if !local_path(&find.receiver, &char_name) {
            return None;
        }
        let (pred, vars) = plain_closure(&find.args[0], 1)?;
        let Expr::Binary(eq) = unparen(&pred.body) else { return None };
        if !matches!(eq.op, BinOp::Eq(_)) {
            return None;
        }
        let Expr::Unary(deref) = unparen(&eq.left) else { return None };
        if !matches!(deref.op, UnOp::Deref(_)) || !local_path(&deref.expr, &vars[0]) {
            return None;
        }
        let delim = literal_char(&eq.right)?;
        // Support direct all or a pure, same-source prefix conjunct. The
        // prefix remains short-circuiting and the stream is never materialized.
        let (prefix, all) = if let Expr::Binary(and) = unparen(tail) {
            if !matches!(and.op, BinOp::And(_)) {
                return None;
            }
            let Expr::Unary(not) = unparen(&and.left) else { return None };
            if !matches!(not.op, UnOp::Not(_)) {
                return None;
            }
            let start = method_call(&not.expr, "starts_with", 1)?;
            if !local_path(&start.receiver, &src_name)
                || !matches!(unparen(&start.args[0]),Expr::Lit(l) if matches!(&l.lit,Lit::Str(_)|Lit::Char(_)))
            {
                return None;
            }
            (Some(&*and.left), method_call(&and.right, "all", 1)?)
        } else {
            (None, method_call(tail, "all", 1)?)
        };
        if !local_path(&all.receiver, &esc_name) {
            return None;
        }
        let (cl, names) = plain_closure(&all.args[0], 1)?;
        let var = &names[0];
        let predicate = scalar_pred(&cl.body, var)?;
        let old = self.env.insert(var.clone(), K::Char);
        let pending = self.fresh_temp("escaped_pending");
        if let Some(k) = old {
            self.env.insert(var.clone(), k);
        } else {
            self.env.remove(var);
        }
        let src = self.expr(&chars.receiver);
        let scan = format!(
            "({{ let {pending}=false; for {} in ({src}).chars() {{ if {pending} {{ if !({predicate}) {{break false}}; {pending}=false }} else if {}=={}u32 {{ {pending}=true }} }} else {{true}} }})",
            ident(var),
            ident(var),
            delim as u32
        );
        let value = if let Some(prefix) = prefix { format!("({} && {scan})", self.expr(prefix)) } else { scan };
        Some(format!("{{ {value} }}"))
    }

    // A closed Option<char>::is_none_or predicate applied to both exact
    // boundaries of each nonoverlapping substring match. Empty needle matches
    // every UTF-8 scalar boundary including the end, as in Rust.
    fn bounded_match_any_block(&mut self, b: &Block) -> Option<String> {
        let [Stmt::Local(edge), Stmt::Expr(tail, None)] = b.stmts.as_slice() else { return None };
        let (edge_name, init) = exact_init(edge, false)?;
        let Expr::Closure(cl) = unparen(init) else { return None };
        if cl.capture.is_some()
            || cl.asyncness.is_some()
            || cl.constness.is_some()
            || cl.movability.is_some()
            || cl.lifetimes.is_some()
            || cl.inputs.len() != 1
            || !matches!(cl.output, ReturnType::Default)
        {
            return None;
        }
        let Pat::Type(t) = &cl.inputs[0] else { return None };
        let opt = plain_binding(&t.pat)?;
        let Type::Path(tp) = &*t.ty else { return None };
        if tp.qself.is_some()
            || tp.path.leading_colon.is_some()
            || tp.path.segments.len() != 1
            || tp.path.segments[0].ident != "Option"
        {
            return None;
        }
        let PathArguments::AngleBracketed(a) = &tp.path.segments[0].arguments else { return None };
        if a.args.len() != 1
            || !matches!(&a.args[0],GenericArgument::Type(Type::Path(p)) if p.qself.is_none()&&p.path.is_ident("char"))
        {
            return None;
        }
        let guard = method_call(&cl.body, "is_none_or", 1)?;
        if !local_path(&guard.receiver, &opt) {
            return None;
        }
        let (pred, vars) = plain_closure(&guard.args[0], 1)?;
        let var = &vars[0];
        let predicate = scalar_pred(&pred.body, var)?;
        let any = method_call(tail, "any", 1)?;
        let indices = method_call(&any.receiver, "match_indices", 1)?;
        let line = path_local(&indices.receiver)?;
        let needle = path_local(&indices.args[0])?;
        if [&line, &needle].iter().any(|v| self.env.get(*v) != Some(&K::Str) || **v == edge_name) {
            return None;
        }
        let Expr::Closure(test) = unparen(&any.args[0]) else { return None };
        if test.capture.is_some()
            || test.asyncness.is_some()
            || test.constness.is_some()
            || test.movability.is_some()
            || test.lifetimes.is_some()
            || test.inputs.len() != 1
            || !matches!(test.output, ReturnType::Default)
        {
            return None;
        }
        let Pat::Tuple(t) = &test.inputs[0] else { return None };
        if t.elems.len() != 2 || !matches!(t.elems[1], Pat::Wild(_)) {
            return None;
        }
        let at = plain_binding(&t.elems[0])?;
        if at == line || at == needle || at == edge_name {
            return None;
        }
        let Expr::Binary(and) = unparen(&test.body) else { return None };
        if !matches!(and.op, BinOp::And(_)) {
            return None;
        }
        // Verify both calls evaluate exactly the boundaries of the matched
        // source substring; arbitrary indices or predicates are refused.
        let verify = |e: &Expr, before: bool| -> Option<()> {
            let Expr::Call(c) = unparen(e) else { return None };
            if c.args.len() != 1 || !local_path(&c.func, &edge_name) {
                return None;
            }
            let step = method_call(&c.args[0], if before { "next_back" } else { "next" }, 0)?;
            let chars = method_call(&step.receiver, "chars", 0)?;
            let Expr::Index(i) = unparen(&chars.receiver) else { return None };
            if !local_path(&i.expr, &line) {
                return None;
            }
            let Expr::Range(r) = unparen(&i.index) else { return None };
            if !matches!(r.limits, RangeLimits::HalfOpen(_)) {
                return None;
            }
            if before {
                if r.start.is_some() || !r.end.as_ref().is_some_and(|e| local_path(e, &at)) {
                    return None;
                }
            } else {
                if r.end.is_some() {
                    return None;
                }
                let Expr::Binary(add) = unparen(r.start.as_ref()?) else { return None };
                if !matches!(add.op, BinOp::Add(_))
                    || !local_path(&add.left, &at)
                    || !method_call(&add.right, "len", 0).is_some_and(|m| local_path(&m.receiver, &needle))
                {
                    return None;
                }
            }
            Some(())
        };
        verify(&and.left, true)?;
        verify(&and.right, false)?;
        let old = self.env.insert(var.clone(), K::Char);
        let src = self.fresh_temp("match_src");
        let pat = self.fresh_temp("match_needle");
        let pos = self.fresh_temp("match_from");
        let hit = self.fresh_temp("match_hit");
        let end = self.fresh_temp("match_end");
        let found = self.fresh_temp("match_found");
        if let Some(k) = old {
            self.env.insert(var.clone(), k);
        } else {
            self.env.remove(var);
        }
        let v = ident(var);
        // Each successful string search returns a valid scalar boundary. For
        // zero-length matches explicitly advance by one scalar, not a byte.
        Some(format!(
            "{{ let {src}={}; let {pat}={}; let {pos}=0u64; let {found}=false; while {pos}<={src}.len() {{ let {hit}=match try std.text.find_from({src},{pat},{pos}) {{ .Ok {{value}}=>value,.Err {{..}}=>break }}; let {end}={hit}+{pat}.len(); if ({hit}==0u64 || ({{ let {v}=std.text.scalar_at({src},std.text.char_start_before({src},{hit})); {predicate} }})) && ({end}=={src}.len() || ({{ let {v}=std.text.scalar_at({src},{end}); {predicate} }})) {{ {found}=true; break }}; if {pat}.is_empty() {{ if {end}=={src}.len() {{break}}; let {v}=std.text.scalar_at({src},{end}); {pos}={end}+(if {v}<128u32 {{1u64}} else if {v}<2048u32 {{2u64}} else if {v}<65536u32 {{3u64}} else {{4u64}}) }} else {{ {pos}={end} }} }}; {found} }}",
            ident(&line),
            ident(&needle)
        ))
    }

    fn block(&mut self, b: &Block) -> String {
        if let Some(v) = self.escaped_all_block(b) {
            return v;
        }
        if let Some(v) = self.bounded_match_any_block(b) {
            return v;
        }
        let saved_env = self.env.clone();
        let saved_types = self.types.clone();
        let saved_locals = self.locals.clone();
        let mut lines = Vec::new();
        for st in &b.stmts {
            match st {
                Stmt::Local(l) => {
                    if let Some(rows) = self.parsed_i32_pair(l) {
                        lines.extend(rows);
                        continue;
                    }
                    let (p, t) = match &l.pat {
                        Pat::Ident(p) => (p, None),
                        Pat::Type(p) => {
                            if let Pat::Ident(i) = &*p.pat {
                                (i, Some(&*p.ty))
                            } else {
                                lines.push(self.reject(l.span(), "let", "Only identifier bindings drafted"));
                                continue;
                            }
                        }
                        _ => {
                            lines.push(self.reject(l.span(), "let", "Destructuring/let-else needs ownership review"));
                            continue;
                        }
                    };
                    if p.by_ref.is_some() || p.subpat.is_some() {
                        lines.push(self.reject(p.span(), "let", "Reference bindings and @ patterns require ownership review"));
                        continue;
                    }
                    let Some(init) = &l.init else {
                        lines.push(self.reject(l.span(), "let", "Uninitialized local"));
                        continue;
                    };
                    if init.diverge.is_some() {
                        lines.push(self.reject(l.span(), "let", "let-else not drafted"));
                        continue;
                    }
                    let k = self.infer(&init.expr);
                    let expr = if t.is_some_and(|t| ty(t).is_ok_and(|t| t.k == K::Str)) {
                        self.char_map_collect(&init.expr).unwrap_or_else(|| self.expr(&init.expr))
                    } else {
                        self.expr(&init.expr)
                    };
                    let name = p.ident.to_string();
                    let annotation = if let Some(t) = t {
                        match ty(t) {
                            Ok(v) => {
                                self.env.insert(name.clone(), v.k);
                                self.types.insert(name.clone(), v.blood.clone());
                                format!(": {}", v.blood)
                            }
                            Err(i) => {
                                self.issues.push(i);
                                "".into()
                            }
                        }
                    } else {
                        self.env.insert(name.clone(), k);
                        self.types.remove(&name);
                        "".into()
                    };
                    self.locals.insert(name.clone());
                    lines.push(format!("let {}{annotation} = {expr}", ident(&name)))
                }
                Stmt::Expr(e, semi) => {
                    let v = self.expr(e);
                    lines.push(if semi.is_some() && !matches!(e, Expr::If(_) | Expr::Block(_)) { format!("{v};") } else { v })
                }
                Stmt::Macro(m) => lines.push(self.mac(&m.mac)),
                _ => lines.push(self.reject(st.span(), "statement", "Nested declarations require manual review")),
            }
        }
        self.env = saved_env;
        self.types = saved_types;
        self.locals = saved_locals;
        format!(
            "{{\n{}\n}}",
            lines
                .iter()
                .map(|x| x.lines().map(|l| format!("    {l}")).collect::<Vec<_>>().join("\n"))
                .collect::<Vec<_>>()
                .join("\n")
        )
    }
}
#[derive(Serialize)]
struct Draft {
    status: String,
    blood: Option<String>,
    issues: Vec<Issue>,
    assumptions: Vec<String>,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    supporting_types: Vec<String>,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    supporting_functions: Vec<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    field_projection: Option<collection_fields::Projection>,
    #[serde(skip_serializing_if = "Vec::is_empty")]
    aggregate_evidence: Vec<aggregate::Evidence>,
}
fn draft(f: &Found, namespace: &str) -> Draft {
    let mut e = E {
        env: BTreeMap::new(),
        types: BTreeMap::new(),
        constants: f.constants.clone(),
        issues: vec![],
        locals: BTreeSet::new(),
        debug_ascii: BTreeSet::new(),
        closure_depth: 0,
    };
    let mut args = vec![];
    struct Cfg(bool);
    impl<'a> Visit<'a> for Cfg {
        fn visit_attribute(&mut self, a: &'a Attribute) {
            self.0 |= a.path().is_ident("cfg") || a.path().is_ident("cfg_attr");
        }
    }
    let mut conditional = Cfg(false);
    for a in &f.attrs {
        conditional.visit_attribute(a)
    }
    conditional.visit_signature(&f.sig);
    if let Some(body) = &f.body {
        conditional.visit_block(body)
    }
    if conditional.0 {
        e.issues.push(issue(f.span, "cfg", "Conditional Rust declaration: select target configuration explicitly before porting"))
    }
    if f.sig.asyncness.is_some()
        || f.sig.unsafety.is_some()
        || f.sig.abi.is_some()
        || !f.sig.generics.params.is_empty()
        || f.sig.variadic.is_some()
    {
        e.issues.push(issue(
            f.sig.span(),
            "signature",
            "Async/unsafe/extern/generic/variadic signatures require manual effect/ABI mapping",
        ))
    }
    if e.issues.is_empty() {
        if let Some((code, supporting_types)) = enum_queries::emit(f, namespace) {
            return Draft {
                status:"draft".into(), blood:Some(code), issues:vec![], supporting_types, supporting_functions:vec![],field_projection:None,aggregate_evidence:vec![], assumptions:vec![
                    "Same-module enum/struct declarations are emitted. Read-only queries preserve source order; recognized map-entry methods have explicit mutable receiver adapters.".into(),
                    "Rust String and immutable &str map to Blood str; usize maps to u64. Review integration ownership and compiler-check the draft.".into(),
                    "No generated code is applied or considered parity until reviewed and differential-tested.".into()
                ]
            };
        }
    }
    for a in &f.sig.inputs {
        match a {
            FnArg::Typed(t) => {
                if let Pat::Ident(p) = &*t.pat {
                    if p.mutability.is_some() || p.by_ref.is_some() {
                        e.issues.push(issue(p.span(), "parameter", "Mutable/ref parameter ownership requires manual review"));
                        continue;
                    }
                    match ty(&t.ty) {
                        Ok(v) => {
                            let n = p.ident.to_string();
                            args.push(format!("{}: {}", ident(&n), v.blood));
                            e.env.insert(n.clone(), v.k);
                            e.types.insert(n, v.blood);
                        }
                        Err(i) => e.issues.push(i),
                    }
                } else {
                    e.issues.push(issue(t.span(), "parameter", "Destructured parameter"))
                }
            }
            FnArg::Receiver(r) => {
                e.issues.push(issue(r.span(), "receiver", "Rust self receiver and ownership not automatically mapped"))
            }
        }
    }
    let ret = match &f.sig.output {
        ReturnType::Default => String::new(),
        ReturnType::Type(_, t) => match ty(t) {
            Ok(v) if v.blood == "()" => String::new(),
            Ok(v) => format!(" -> {}", v.blood),
            Err(i) => {
                e.issues.push(i);
                String::new()
            }
        },
    };
    let body = if let Some(b) = &f.body {
        if ret == " -> Option<str>" { option_dispatch::emit(&mut e, b).unwrap_or_else(|| e.block(b)) } else { e.block(b) }
    } else {
        e.reject(f.span, "body", "No implementation body")
    };
    let name = ident(&f.sig.ident.to_string());
    let code = if e.issues.is_empty() {
        Some(format!(
            "namespace {namespace}\n\n// DRAFT only: {}. Review ownership, effects and differential tests.\npub fn {name}({}){ret} {body}\n",
            f.symbol,
            args.join(", ")
        ))
    } else {
        None
    };
    if code.is_none() && !conditional.0 {
        if let Some((blood, supporting_functions)) = option_flow::emit(f, namespace) {
            return Draft{status:"draft".into(),blood:Some(blood),issues:vec![],supporting_types:vec![],supporting_functions,field_projection:None,aggregate_evidence:vec![], assumptions:vec![
                "Closed Option<String> flow; all captured strings are read-only and pieces are owned where retained.".into(),
                "Same-module pure helpers are included only from their independently accepted actual AST draft. No recursive or unresolved calls.".into(),
                "Unicode uppercase follows this Rust compiler's char property; verify compiler versions and run differential tests before integration.".into()
            ]};
        }
    }
    if code.is_none() && !conditional.0 {
        if let Some(blood) = scalar_text::emit(f, namespace) {
            return Draft{status:"draft".into(),blood:Some(blood),issues:vec![],supporting_types:vec![],supporting_functions:vec![],field_projection:None,aggregate_evidence:vec![],assumptions:vec![
                "Closed string-builder effects on local values only. Rust immutable strings become Blood str; scalar indices and byte indices remain distinct.".into(),
                "Full Unicode case predicates and scalar expansions derive from this actual Rust compiler. Verify using the pinned toolchain and actual oracles.".into(),
                "No generated code is applied or considered parity until reviewed and differential-tested.".into()
            ]};
        }
    }
    if code.is_none() && !conditional.0 {
        if let Some((blood, supporting_types, field_projection)) = collection_fields::emit(f, namespace) {
            return Draft{status:"draft".into(),blood:Some(blood),issues:vec![],supporting_types,supporting_functions:vec![],field_projection:Some(field_projection),aggregate_evidence:vec![],assumptions:vec![
                "Field-projection adapter: passes only the original touched, disjoint receiver fields. Preserve all other original owner fields.".into(),
                "Opaque value types must be mapped to reviewed Blood payloads with equivalent value/drop/clone semantics. No unresolved field layout is guessed.".into(),
                "Borrowed accessors carry lender provenance; do not replace view results with ownership-changing copies.".into(),
                "No generated code is applied or considered parity until reviewed and differential-tested.".into()
            ]};
        }
    }
    if code.is_none() && !conditional.0 {
        if let Some((blood, aggregate_evidence)) = aggregate::emit(f, namespace) {
            return Draft {status:"draft".into(),blood:Some(blood),issues:vec![],supporting_types:vec![],supporting_functions:vec![],field_projection:None,aggregate_evidence,assumptions:vec![
                "Closed aggregate draft: all record/enum layouts and called methods are derived from explicitly resolved Rust sources, including recursive boxed payloads.".into(),
                "impl Into<String> parameters require original conversion at callsite; Rust references become read-only Blood parameters. No inferred foreign effects or trait implementations.".into(),
                "No generated code is applied or considered parity until reviewed and differential-tested.".into()
            ]};
        }
    }
    Draft {
        status: if code.is_some() { "draft" } else { "refused" }.into(),
        blood: code,
        issues: e.issues,
        supporting_types: vec![],
        supporting_functions: vec![],
        field_projection: None,
        aggregate_evidence:vec![],
        assumptions: vec![
            "Syntactic subset only; no Rust typechecking, lifetime/trait or macro resolution".into(),
            "usize/isize mapped to 64-bit; integer overflow, panic and Unicode semantics require differential tests".into(),
            "No generated code is applied or considered parity until reviewed and compiler-tested".into(),
        ],
    }
}
#[derive(Serialize)]
struct Record {
    ledger_id: String,
    rust_file: String,
    rust_symbol: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    trait_ledger_alias: Option<String>,
    declaration_line: usize,
    kind: String,
    start_line: usize,
    end_line: usize,
    signature: String,
    declaration: String,
    body: Option<String>,
    source: String,
    attributes: Vec<String>,
    dependencies: Dependencies,
    #[serde(skip_serializing_if = "BTreeMap::is_empty")]
    supporting_type_sources: BTreeMap<String, String>,
    #[serde(skip_serializing_if = "BTreeMap::is_empty")]
    supporting_function_sources: BTreeMap<String, String>,
    draft: Option<Draft>,
}
fn record(src: &str, path: &str, f: &Found, ns: Option<&str>) -> Record {
    let mut d = Dependencies::default();
    d.visit_signature(&f.sig);
    if let Some(b) = &f.body {
        d.visit_block(b)
    }
    let source = span_text(src, f.span);
    let body = f.body.as_ref().map(|b| span_text(src, b.span()));
    let declaration = body.as_ref().and_then(|b| source.strip_suffix(b)).unwrap_or(&source).to_owned();
    let draft = ns.map(|n| draft(f, n));
    let supporting_type_sources = draft
        .as_ref()
        .map(|draft| {
            draft
                .supporting_types
                .iter()
                .filter_map(|name| {
                    let span =
                        f.local_enums.get(name).map(Spanned::span).or_else(|| f.local_structs.get(name).map(Spanned::span))?;
                    Some((name.clone(), span_text(src, span)))
                })
                .collect()
        })
        .unwrap_or_default();
    let supporting_function_sources = draft
        .as_ref()
        .map(|d| {
            d.supporting_functions
                .iter()
                .filter_map(|name| Some((name.clone(), span_text(src, f.local_functions.get(name)?.span()))))
                .collect()
        })
        .unwrap_or_default();
    Record {
        ledger_id: format!("{path}::{}", f.symbol),
        rust_file: path.into(),
        rust_symbol: f.symbol.clone(),
        trait_ledger_alias: f.trait_ledger_alias.clone(),
        declaration_line: f.sig.fn_token.span().start().line,
        kind: f.kind.clone(),
        start_line: f.span.start().line,
        end_line: f.span.end().line,
        signature: span_text(src, f.sig.span()),
        declaration,
        body,
        source,
        attributes: f.attrs.iter().map(tokens).collect(),
        dependencies: d,
        supporting_type_sources,
        supporting_function_sources,
        draft,
    }
}
fn safe_rel(s: &str) -> Result<(), String> {
    let p = Path::new(s);
    if s.is_empty() || p.is_absolute() || p.components().any(|x| !matches!(x, Component::Normal(_))) || !s.ends_with(".rs") {
        return Err("Expected a relative .rs path under the explicit root".into());
    }
    Ok(())
}
fn bounded(path: &Path) -> Result<String, String> {
    let meta = fs::metadata(path).map_err(|e| e.to_string())?;
    if !meta.is_file() || meta.len() > MAX_SOURCE as u64 {
        return Err("Source exceeds 8 MiB or is not regular".into());
    }
    let mut v = Vec::new();
    fs::File::open(path)
        .map_err(|e| e.to_string())?
        .take((MAX_SOURCE + 1) as u64)
        .read_to_end(&mut v)
        .map_err(|e| e.to_string())?;
    if v.len() > MAX_SOURCE {
        return Err("Source grew beyond 8 MiB".into());
    }
    String::from_utf8(v).map_err(|e| e.to_string())
}
fn source(root: &str, path: &str) -> Result<String, String> {
    safe_rel(path)?;
    let base = fs::canonicalize(root).map_err(|e| e.to_string())?;
    let p = fs::canonicalize(base.join(path)).map_err(|e| e.to_string())?;
    if !p.starts_with(&base) {
        return Err("Source resolves outside explicit root".into());
    }
    bounded(&p)
}
// Explicit local subprocesses only: bounded capture + timeout, no shell.
// On timeout kill the direct child; do not claim process-group supervision.
fn capture(cmd: &mut Command, input: Option<Vec<u8>>, cap: usize, seconds: u64) -> Result<Output, String> {
    cmd.stdin(if input.is_some() { Stdio::piped() } else { Stdio::null() }).stdout(Stdio::piped()).stderr(Stdio::piped());
    let mut child = cmd.spawn().map_err(|e| e.to_string())?;
    let stdout = child.stdout.take().ok_or("no child stdout")?;
    let stderr = child.stderr.take().ok_or("no child stderr")?;
    let reader = move |mut pipe: Box<dyn Read + Send>| -> Result<Vec<u8>, String> {
        let mut out = vec![];
        pipe.by_ref().take((cap + 1) as u64).read_to_end(&mut out).map_err(|e| e.to_string())?;
        if out.len() > cap { Err("Child output exceeded capture cap".into()) } else { Ok(out) }
    };
    let a = thread::spawn(move || reader(Box::new(stdout)));
    let err_reader = move || -> Result<Vec<u8>, String> {
        let mut pipe = stderr;
        let mut out = vec![];
        pipe.by_ref().take((cap + 1) as u64).read_to_end(&mut out).map_err(|e| e.to_string())?;
        if out.len() > cap { Err("Child error output exceeded capture cap".into()) } else { Ok(out) }
    };
    let b = thread::spawn(err_reader);
    let writer = input.map(|bytes| {
        let mut pipe = child.stdin.take().expect("piped stdin");
        thread::spawn(move || pipe.write_all(&bytes).map_err(|e| e.to_string()))
    });
    let deadline = Instant::now() + Duration::from_secs(seconds);
    let status = loop {
        if let Some(s) = child.try_wait().map_err(|e| e.to_string())? {
            break s;
        }
        if Instant::now() >= deadline {
            let _ = child.kill();
            let _ = child.wait();
            return Err(format!("Child exceeded {seconds}s timeout"));
        }
        thread::sleep(Duration::from_millis(10))
    };
    if let Some(w) = writer {
        w.join().map_err(|_| "stdin writer panicked")??
    }
    // A hostile descendant could retain a pipe; caller-selected programs are
    // trusted local dev tools. Bound the direct child and wait for readers.
    let stdout = a.join().map_err(|_| "stdout reader panicked")??;
    let stderr = b.join().map_err(|_| "stderr reader panicked")??;
    Ok(Output { status, stdout, stderr })
}
fn git(root: &str, args: &[&str]) -> Result<Vec<u8>, String> {
    let mut cmd = Command::new("git");
    cmd.arg("-C")
        .arg(root)
        .arg("--literal-pathspecs")
        .args(args)
        .env("GIT_OPTIONAL_LOCKS", "0")
        .env("GIT_NO_LAZY_FETCH", "1")
        .env("GIT_TERMINAL_PROMPT", "0");
    let out = capture(&mut cmd, None, MAX_SOURCE * 8, 30)?;
    if !out.status.success() {
        return Err(String::from_utf8_lossy(&out.stderr).trim().into());
    }
    Ok(out.stdout)
}
fn commit(root: &str, reference: &str) -> Result<String, String> {
    if reference.is_empty() || reference.starts_with('-') {
        return Err("Invalid explicit local ref".into());
    }
    let q = format!("{reference}^{{commit}}");
    let s = String::from_utf8(git(root, &["rev-parse", "--verify", "--end-of-options", &q])?)
        .map_err(|e| e.to_string())?
        .trim()
        .to_owned();
    if s.len() < 40 || !s.bytes().all(|c| c.is_ascii_hexdigit()) {
        return Err("Ref did not resolve to a local commit".into());
    }
    Ok(s)
}
fn git_source(root: &str, hash: &str, path: &str) -> Result<Option<String>, String> {
    let listed = git(root, &["ls-tree", "-z", hash, "--", path])?;
    if listed.is_empty() {
        return Ok(None);
    }
    let spec = format!("{hash}:{path}");
    if git(root, &["cat-file", "-t", &spec])? != b"blob\n" {
        return Err("Changed source is not a blob".into());
    }
    let v = git(root, &["cat-file", "blob", &spec])?;
    if v.len() > MAX_SOURCE {
        return Err("Old/new source exceeds 8 MiB".into());
    }
    Ok(Some(String::from_utf8(v).map_err(|e| e.to_string())?))
}
fn diff(root: &str, old: &str, new: &str, prefix: &str) -> Result<Value, String> {
    let p = Path::new(prefix);
    if p.is_absolute() || p.components().any(|x| !matches!(x, Component::Normal(_))) {
        return Err("Expected relative repository prefix".into());
    }
    let a = commit(root, old)?;
    let b = commit(root, new)?;
    let files =
        git(root, &["diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-only", "-z", &a, &b, "--", prefix])?;
    let mut changes = vec![];
    let mut changed_rust_files = Vec::new();
    for path in files.split(|x| *x == 0).filter(|x| !x.is_empty()) {
        let p = std::str::from_utf8(path).map_err(|e| e.to_string())?;
        if !p.ends_with(".rs") {
            continue;
        }
        safe_rel(p)?;
        changed_rust_files.push(p.to_owned());
        let old = git_source(root, &a, p)?;
        let new = git_source(root, &b, p)?;
        let get = |s: &Option<String>| -> Result<BTreeMap<String, Record>, String> {
            if let Some(s) = s {
                let mut out = BTreeMap::new();
                for f in parse(s)? {
                    let symbol = f.symbol.clone();
                    if out.insert(symbol.clone(), record(s, p, &f, None)).is_some() {
                        return Err(format!("Ambiguous duplicate symbol in {p}: {symbol}; inspect cfg-qualified declarations"));
                    }
                }
                Ok(out)
            } else {
                Ok(BTreeMap::new())
            }
        };
        let lhs = get(&old)?;
        let rhs = get(&new)?;
        let keys = lhs.keys().chain(rhs.keys()).collect::<BTreeSet<_>>();
        for k in keys {
            match (lhs.get(k), rhs.get(k)) {
                (Some(x), Some(y)) if x.source != y.source => {
                    changes.push(json!({"kind":"modified","ledger_id":y.ledger_id,"old":x,"new":y}))
                }
                (None, Some(y)) => changes.push(json!({"kind":"added","ledger_id":y.ledger_id,"new":y})),
                (Some(x), None) => changes.push(json!({"kind":"removed","ledger_id":x.ledger_id,"old":x})),
                _ => {}
            }
        }
    }
    Ok(
        json!({"old_commit":a,"new_commit":b,"read_only":true,"changed_rust_files":changed_rust_files,"changes":changes,"limitations":"Function-source changes only; constants, types, macros and configuration may change behavior without a function-source diff."}),
    )
}
fn run_json(exe: &str, args: &[String], input: &Value) -> Result<Value, String> {
    if !Path::new(exe).is_absolute() {
        return Err("Oracle executable must be an absolute local path".into());
    }
    let bytes = serde_json::to_vec(input).map_err(|e| e.to_string())?;
    if bytes.len() > MAX_SOURCE {
        return Err("Case payload too large".into());
    }
    let mut cmd = Command::new(exe);
    cmd.args(args);
    let o = capture(&mut cmd, Some(bytes), MAX_SOURCE, 30)?;
    if !o.status.success() {
        return Err(format!(
            "Oracle exit {:?}: {}",
            o.status.code(),
            String::from_utf8_lossy(&o.stderr).chars().take(2048).collect::<String>()
        ));
    }
    serde_json::from_slice(&o.stdout).map_err(|e| format!("Invalid JSON oracle output: {e}"))
}
fn verify(blood: &str, workspace: &str, rust: &str, other: &str, cases: &str) -> Result<Value, String> {
    if !Path::new(blood).is_absolute() {
        return Err("Blood compiler must be an absolute local path".into());
    }
    let mut checks = vec![];
    for args in [
        &["--json", "--frozen", "check"][..],
        &["--json", "--frozen", "test", "--engine", "vm"][..],
        &["--json", "--frozen", "test", "--engine", "native"][..],
    ] {
        let mut cmd = Command::new(blood);
        cmd.args(args).current_dir(workspace).env("BLOOD_JOBS", "1");
        let o = capture(&mut cmd, None, MAX_SOURCE * 2, 180)?;
        let ok = o.status.success();
        checks.push(json!({"command":args,"exit":o.status.code(),"stdout":String::from_utf8_lossy(&o.stdout),"stderr":String::from_utf8_lossy(&o.stderr)}));
        if !ok {
            return Ok(json!({"status":"compiler_refused","checks":checks,"cases":[]}));
        }
    }
    let input: Value = serde_json::from_str(&bounded(Path::new(cases))?).map_err(|e| e.to_string())?;
    let a = run_json(rust, &[], &input)?;
    let b = run_json(other, &[], &input)?;
    Ok(
        json!({"status":if a==b{"differential_equal"}else{"differential_mismatch"},"checks":checks,"cases_input":input,"rust":a,"blood":b,"review_required":true}),
    )
}
// Exact source spans for local AST type declarations (no resolution or
// source mutation). Used to compile original type/declaration witnesses.
fn type_source(src: &str, path: &str, name: &str) -> Result<Value, String> {
    let file = syn::parse_file(src).map_err(|e| format!("Rust parse failed: {e}"))?;
    fn visit(items: &[Item], prefix: &str, out: &mut Vec<(String, String, Span)>) {
        for i in items {
            let qualify = |n: &str| if prefix.is_empty() { n.to_owned() } else { format!("{prefix}::{n}") };
            match i {
                Item::Struct(t) => out.push((qualify(&t.ident.to_string()), "struct".into(), t.span())),
                Item::Enum(t) => out.push((qualify(&t.ident.to_string()), "enum".into(), t.span())),
                Item::Type(t) => out.push((qualify(&t.ident.to_string()), "alias".into(), t.span())),
                Item::Mod(m) => {
                    if let Some((_, items)) = &m.content {
                        visit(items, &qualify(&m.ident.to_string()), out)
                    }
                }
                _ => {}
            }
        }
    }
    let mut all = vec![];
    visit(&file.items, "", &mut all);
    let matches = all.iter().filter(|(n, _, _)| n == name).collect::<Vec<_>>();
    if matches.len() != 1 {
        return Err(format!("Expected unique exact type declaration, found {}", matches.len()));
    }
    let (n, k, s) = matches[0];
    Ok(
        json!({"rust_file":path,"rust_symbol":n,"kind":k,"start_line":s.start().line,"end_line":s.end().line,"source":span_text(src,*s)}),
    )
}
fn real_main() -> Result<(), String> {
    let a: Vec<String> = env::args().skip(1).collect();
    let value=match a.as_slice(){[mode,root,path,name]if mode=="type-source"=>{let s=source(root,path)?;type_source(&s,path,name)?},[mode,root,path]if mode=="inventory"=>{let s=source(root,path)?;json!(parse(&s)?.iter().map(|f|record(&s,path,f,None)).collect::<Vec<_>>())},[mode,root,path,namespace]if mode=="draft-all"=>{validate_ns(namespace)?;let s=source(root,path)?;json!(parse_context(&s,root,path)?.iter().map(|f|record(&s,path,f,Some(namespace))).collect::<Vec<_>>())},[mode,root,path,symbol,namespace]if mode=="draft"=>{validate_ns(namespace)?;let s=source(root,path)?;let f=parse_context(&s,root,path)?;let matches=f.iter().filter(|f|f.symbol==*symbol).collect::<Vec<_>>();if matches.len()!=1{return Err(format!("Expected unique exact symbol, found {}",matches.len()))}json!(record(&s,path,matches[0],Some(namespace)))},[mode,root,old,new,prefix]if mode=="diff"=>diff(root,old,new,prefix)?,[mode,blood,ws,rust,other,cases]if mode=="verify"=>verify(blood,ws,rust,other,cases)?,_=>return Err("Usage: hopper-port-assistant inventory ROOT FILE.rs | type-source ROOT FILE.rs TYPE | draft-all ROOT FILE.rs NAMESPACE | draft ROOT FILE.rs SYMBOL NAMESPACE | diff REPO OLD_REF NEW_REF PREFIX | verify ABS_BLOOD WORKSPACE ABS_RUST_ORACLE ABS_BLOOD_ORACLE CASES.json".into())};
    println!("{}", serde_json::to_string_pretty(&value).map_err(|e| e.to_string())?);
    if a.first().is_some_and(|x| x == "verify") && value["status"] != "differential_equal" {
        std::process::exit(2)
    }
    Ok(())
}
fn validate_ns(s: &str) -> Result<(), String> {
    if s.split('.').any(|x| {
        x.is_empty() || !x.as_bytes()[0].is_ascii_alphabetic() || !x.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'_')
    }) {
        Err("Invalid Blood namespace".into())
    } else {
        Ok(())
    }
}
fn main() {
    if let Err(e) = real_main() {
        eprintln!("{}", json!({"status":"error","message":e}));
        std::process::exit(1)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn one(source: &str) -> Draft {
        let functions = parse(source).unwrap();
        assert_eq!(functions.len(), 1);
        draft(&functions[0], "proof.assistant")
    }

    #[test]
    fn typed_field_projection_keeps_aliases_views_and_move_boundaries() {
        for src in [
            r#"use std::collections::{BTreeMap,BTreeSet};type Name<'a>=(&'a str,usize);struct State<'a>{map:BTreeMap<Name<'a>,String>,set:BTreeSet<usize>}impl<'a> State<'a>{fn get(&self,k:Name<'a>)->Option<&String>{self.map.get(&k)}}"#,
            r#"use std::collections::BTreeMap;type Alias<'a>=BTreeMap<&'a str,String>;struct State<'a>{map:Alias<'a>}impl<'a> State<'a>{fn clear(&mut self,k:&str){self.map.remove(k);}}"#,
            r#"use std::collections::{BTreeMap,BTreeSet};struct Payload{n:u64}struct State{map:BTreeMap<String,Payload>,set:BTreeSet<String>}impl State{fn add(&mut self,k:&str,v:Option<Payload>,flag:bool){self.map.extend(v.map(|v|(k.to_string(),v)));self.set.extend(flag.then(||k.to_string()));}}"#,
            r#"struct State{vals:Vec<usize>,other:Vec<usize>}impl State{fn cut(&mut self,(n,m): (usize,usize)){self.vals.truncate(n);self.other.truncate(m);}}"#,
        ] {
            let d = one(src);
            assert_eq!(d.status, "draft", "{src}");
            assert!(d.field_projection.is_some());
        }
        for src in [
            r#"use foreign::BTreeMap;struct State{map:BTreeMap<String,String>}impl State{fn clear(&mut self){self.map.clear();}}"#,
            r#"use std::collections::BTreeMap;struct State{#[cfg(windows)]map:BTreeMap<String,String>}impl State{fn clear(&mut self){self.map.clear();}}"#,
            r#"use std::collections::BTreeMap;struct State{map:BTreeMap<String,String>}impl State{fn clear(&self){self.map.clear();}}"#,
            r#"use std::collections::BTreeMap;struct State{map:BTreeMap<String,String>}impl State{fn clear(&mut self){self.map.clear();external(self);}}"#,
            r#"type A=B;type B=A;struct State{map:A}impl State{fn clear(&mut self){self.map.clear();}}"#,
            r#"use std::collections::BTreeMap;struct Hidden;struct State{map:BTreeMap<Hidden,String>}impl State{fn has(&self,k:Hidden)->bool{self.map.contains_key(&k)}}"#,
            r#"use std::collections::BTreeMap;struct State{map:BTreeMap<String,String>}impl State{fn add(&mut self,k:&str,v:Option<String>){self.map.extend(v.map(|v|(k.to_string(),v)));self.map.extend(v.map(|v|(k.to_string(),v)));}}"#,
            r#"use std::collections::BTreeMap;struct State{map:BTreeMap<String,String>}impl State{fn add(&mut self,k:&str,v:Option<String>){self.map.extend(v.map(|v|{println!("side");(k.to_string(),v)}));}}"#,
            r#"use std::collections::BTreeMap;struct Payload{}impl Drop for Payload{fn drop(&mut self){}}struct State{map:BTreeMap<String,Payload>}impl State{fn clear(&mut self){self.map.clear();}}"#,
            r#"use std::collections::BTreeMap;struct State{map:BTreeMap<String,String>}impl State{fn has(&self,k:&str)->bool{self.map.contains_key(k)&&external(k)}}"#,
        ] {
            let fs = parse(src).unwrap();
            let f = fs.iter().find(|f| f.symbol.starts_with("State::")).unwrap();
            let d = draft(f, "proof.fields");
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none());
        }
    }
    #[test]
    fn scalar_builder_bounds_mutability_case_and_imports() {
        for src in [
            r#"fn f(s:&str)->String{let mut out=String::new();let mut seen=false;for (i,c) in s.chars().enumerate(){if c.is_uppercase()&&seen{out.push('_');}seen=c.is_lowercase();if i>0{out.push(':');}out.extend(c.to_uppercase());}out}"#,
            r#"fn f(s:&str)->String{let text=s.replace(['x','y'],"xy");let mut it=text.chars();it.next().map(|c|c.to_uppercase().collect::<String>()+it.as_str()).unwrap_or_default()}"#,
            r#"fn f(s:&str)->String{let p=s.split('/').take_while(|p|!p.starts_with(char::is_lowercase));let (a,b)=s.split_at(p.map(|p|p.len()+1).sum::<usize>().min(s.len()));a.to_string()+&b.replace('/',"-")}"#,
            r#"use std::collections::{self,BTreeMap};fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){out.push(c);}out}"#,
        ] {
            let d = one(src);
            assert_eq!(d.status, "draft", "{src}");
        }
        for src in [
            r#"fn f(s:&str)->String{let mut out=s;for c in s.chars(){out.push(c);}out.to_string()}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();for c in out.chars(){out.push(c);}out}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){println!("{c}");out.push(c);}out}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){if c=='x'{continue}out.push(c);}out}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();for c in s.chars().rev(){out.push(c);}out}"#,
            r#"fn f(s:&str)->String{let p=s.split('漢').take_while(|p|!p.starts_with(char::is_uppercase));let (a,b)=s.split_at(p.map(|p|p.len()+1).sum::<usize>().min(s.len()));a.to_string()+&b.replace('漢',"-")}"#,
            r#"fn f(s:&str)->String{let p=s.split('/').take_while(|p|!p.starts_with(char::is_uppercase));let (a,b)=s.split_at(p.map(|p|p.len()+2).sum::<usize>().min(s.len()));a.to_string()+&b.replace('/',"-")}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){if outside(c){out.push(c);}}out}"#,
            r#"use foreign::*; fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){out.push(c);}out}"#,
            r#"type String=usize; fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){out.push(c);}out}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();for c in s.chars(){out=outside(c);}out}"#,
            r#"fn f(s:&str)->String{let mut out=String::new();let mut n=0;for c in s.chars(){n+=1;out.push(c);}out}"#,
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none());
        }
    }
    #[test]
    fn option_flow_scopes_local_helpers_and_lazy_closures() {
        let src = r#"fn owned(s:&str)->Option<String>{Some(format!("out:{s}"))}
        fn route(s:&str)->Option<String>{
          if let Some((a,b))=s.split_once('!') && a.starts_with("x") && let Some(name)=b.strip_suffix('!'){
              return owned(name);
          }
          None
        }"#;
        let candidates = parse(src).unwrap();
        let f = candidates.iter().find(|f| f.symbol == "route").unwrap();
        let d = draft(f, "proof.flow");
        assert_eq!(d.status, "draft");
        assert_eq!(d.supporting_functions, vec!["owned"]);
        let code = d.blood.unwrap();
        assert!(code.contains("pub fn owned(") && code.contains("proof.flow.owned("));
        for bad in [
            src.replace("return owned(name)", "return foreign(name)"),
            src.replace("return owned(name)", "return route(name)"),
            src.replace(r#"Some(format!("out:{s}"))"#, r#"{println!("side");Some(format!("out:{s}"))}"#),
            src.replace("fn owned(", "#[cfg(windows)]fn owned("),
            src.replace("fn owned(", "use foreign::owned; fn owned("),
        ] {
            let c = parse(&bad).unwrap();
            let d = draft(c.iter().find(|f| f.symbol == "route").unwrap(), "proof.refuse");
            assert_eq!(d.status, "refused", "{bad}");
            assert!(d.blood.is_none())
        }
        for src in [
            r#"fn f(a:&str,b:&str)->Option<String>{let q=a.strip_prefix('a').or_else(||b.strip_prefix('b'))?;Some(format!("{q}!"))}"#,
            r#"fn f(a:&str,b:&str)->Option<String>{let q=a.strip_prefix('a').or(Some(b.strip_prefix('b')?))?;Some(q.to_string())}"#,
            r#"fn f(a:&str)->Option<String>{let n=a.trim_end_matches(|c:char|c.is_ascii_digit());n.strip_suffix('V').filter(|_|!a.ends_with('V')).map(str::to_string)}"#,
        ] {
            let d = one(src);
            assert_eq!(d.status, "draft", "{src}");
        }
        for src in [
            r#"fn f(a:&str,b:&str)->Option<String>{let q=a.strip_prefix('a').or_else(||{println!("side");b.strip_prefix('b')})?;Some(q.to_owned())}"#,
            r#"fn f(a:&str)->Option<String>{let n=a.strip_prefix('x').filter(|x|external(x))?;Some(n.to_owned())}"#,
            r#"fn f(a:&str)->Option<String>{let n=a.strip_prefix('a').map(|n|{println!("side");n.to_owned()})?;Some(n)}"#,
            r#"fn f(a:&str)->Option<String>{let n=a.trim_end_matches(|c:char|external(c));Some(n.to_string())}"#,
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none())
        }
    }
    #[test]
    fn local_enum_queries_emit_structural_patterns_and_refuse_ambiguous_effects() {
        for src in [
            "enum Token{Literal(String), Named{kind:String}} fn f(xs:&[Token])->bool{xs.iter().any(|x|matches!(x,Token::Named{kind, ..} if kind==\"yes\"))}",
            "enum Token{One,Two}fn f(xs:&[Token])->bool{xs.iter().all(|x|matches!(x,Token::One|Token::Two))}",
            "enum Thing{One(String),Two{a:String}}fn f(xs:&[Thing],ys:&[Thing])->bool{for (x,y) in xs.iter().zip(ys){match (x,y){(Thing::One(a),Thing::One(b)) if a==b=>{},_=>return false}}xs.len()==ys.len()}",
        ] {
            let d = one(src);
            assert_eq!(d.status, "draft", "{src}");
            assert!(d.blood.unwrap().contains("pub enum"));
        }
        for src in [
            "enum Token{Literal(String), Named{kind:String}} fn f(xs:&[Token])->bool{xs.iter().any(|x|{println!(\"call\");matches!(x,Token::Literal(_))})}",
            "enum Token{Named{kind:String}} const v:&str=\"x\"; fn f(xs:&[Token])->bool{xs.iter().any(|x|matches!(x,Token::Named{kind:v}))}",
            "use imported::*;enum Token{Literal(String)} fn f(xs:&[Token])->bool{xs.iter().all(|x|matches!(x,Token::Literal(_)))}",
            "enum Token<T>{Literal(T)}fn f(xs:&[Token<String>])->bool{xs.iter().any(|x|matches!(x,Token::Literal(_)))}",
            "enum Token{#[cfg(windows)] One,Two}fn f(xs:&[Token])->bool{xs.iter().any(|x|matches!(x,Token::Two))}",
            "type String = usize; enum Token{Literal(String)}fn f(xs:&[Token])->bool{xs.iter().any(|x|matches!(x,Token::Literal(_)))}",
            "enum Token{Literal(String)} fn f(xs:&[Token])->bool{xs.iter().rev().any(|x|matches!(x,Token::Literal(_)))}",
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none());
        }
    }
    #[test]
    fn enum_entry_state_walk_requires_original_typed_map_and_exact_update() {
        let model = r#"use std::collections::BTreeMap;
enum Key{Plain(String),Other{label:String,kind:bool}}
struct Index{entries:BTreeMap<(usize,String),usize>}
impl Index{
fn add(&mut self,keys:&[Key])->Vec<usize>{
    let mut parent=0;
    let mut ids=Vec::with_capacity(keys.len());
    for key in keys{
        let (Key::Plain(label)|Key::Other{label,..})=key;
        let next=self.entries.len()+1;
        parent=*self.entries.entry((parent,label.clone())).or_insert(next);
        ids.push(if matches!(key,Key::Plain(_)){0}else{parent});
    }
    ids
}}"#;
        let yes = one(model);
        assert_eq!(yes.status, "draft");
        assert_eq!(yes.supporting_types, vec!["Key", "Index"]);
        for src in [
            model.replace("or_insert(next)", "or_insert(9)"),
            model.replace("len()+1", "len()+2"),
            model.replace("let (Key::Plain(label)|Key::Other{label,..})", "let Key::Plain(label)"),
            model.replace("BTreeMap<(usize,String),usize>", "BTreeMap<(usize,String),u64>"),
            model.replace("use std::collections::BTreeMap;", "use foreign::BTreeMap;"),
            model.replace("ids.push(if", "println!(\"x\");ids.push(if"),
            model.replace("if matches!(key,Key::Plain(_))", "if external(key)"),
        ] {
            let no = one(&src);
            assert_eq!(no.status, "refused", "{src}");
            assert!(no.blood.is_none())
        }
    }
    #[test]
    fn conditional_subtrees_and_trait_impls_remain_refused() {
        for src in [
            "#[cfg(windows)] mod named {pub fn f()->bool{true}}",
            "#[cfg(windows)] trait Demo {fn f()->bool{true}}",
            "struct X; #[cfg(windows)] impl X {fn f()->bool{true}}",
            "fn f(s:&str)->bool{s.split(';').any(|x|{#[cfg(windows)] let Some(x)=x.strip_prefix('a') else{return false}; x.is_empty()})}",
        ] {
            let d = one(src);
            assert!(d.blood.is_none());
            assert!(d.issues.iter().any(|i| i.construct == "cfg"));
        }
    }
    #[test]
    fn reports_canonical_and_anchored_legacy_trait_names_separately() {
        let src = "struct X<T>(T); trait Trait<U>{fn f()->bool;}\nimpl<T> Trait<T> for X<T> {\n/// docs\nfn f()->bool{true}}";
        let functions = parse(src).unwrap();
        let f = functions.iter().find(|f| f.kind == "trait_impl_method").unwrap();
        let r = record(src, "sample.rs", f, None);
        assert_eq!(r.trait_ledger_alias.as_deref(), Some("X as Trait::f"));
        assert_eq!(r.declaration_line, 4);
        assert!(r.rust_symbol.contains("< T >"));
        assert_ne!(r.rust_symbol, r.trait_ledger_alias.unwrap());
    }
    #[test]
    fn split_predicates_and_typed_classifier_refuse_effects() {
        let yes =
            one("fn f(s:&str)->bool {s.split('x').any(|r|{let Some(t)=r.strip_prefix('k') else{return false}; t.is_empty()})}");
        assert_eq!(yes.status, "draft");
        let no = one(
            "fn f(s:&str)->bool{s.split('x').any(|r|{let Some(t)=r.strip_prefix('k') else{println!(\"oops\");return false};t.is_empty()})}",
        );
        assert!(no.blood.is_none());
    }
    #[test]
    fn inner_shadow_does_not_change_outer_cast_type() {
        let d = one("fn f(x:u64)->u64 { {let x:u8=1;} x as u64 }");
        assert_eq!(d.status, "draft");
        let b = d.blood.unwrap();
        assert!(!b.contains(".to_u64()"), "{b}");
    }

    #[test]
    fn untyped_shadow_does_not_keep_cast_type() {
        let d = one("fn f(x:u64)->u64 { let x=1u8; x as u64 }");
        assert_eq!(d.status, "refused");
        assert!(d.blood.is_none());
    }

    #[test]
    fn ref_binding_is_not_a_draft() {
        let d = one("fn f(x:u64)->u64 { let ref y=x; 0 }");
        assert_eq!(d.status, "refused");
    }

    #[test]
    fn char_indices_find_map_preserves_scope_and_byte_offsets() {
        let d = one(
            "fn end_of_text(code: &str) -> Option<usize> { let mut skip = false; let mut letters = code.char_indices(); letters.find_map(|(i,c)| { let end = !skip && c == '\"'; skip = !skip && c == '\\\\'; end.then_some(i) }) }",
        );
        assert_eq!(d.status, "draft");
        assert!(d.blood.unwrap().contains("for (i, c) in letters"));
    }

    #[test]
    fn string_strip_and_ascii_have_verified_mappings() {
        let d = one("fn f(s:&str)->Option<&str>{s.strip_prefix('é')}");
        assert_eq!(d.status, "draft");
        assert!(d.blood.unwrap().contains("strip_prefix(\"é\")"));
        let d = one("fn f(s:&str)->String{s.strip_suffix(\".java\").unwrap_or(\"\").to_owned()}");
        assert_eq!(d.status, "draft");
        assert!(d.blood.unwrap().contains("?? \"\""));
        let d = one("fn f(s:&str)->bool{s.is_ascii()}");
        assert_eq!(d.status, "draft");
        assert!(d.blood.unwrap().contains("std.text.is_ascii(s)"));
    }

    #[test]
    fn guarded_match_only_admits_read_only_boolean_expressions() {
        let accepted = one(
            "fn f(s: &str, a: bool, b: bool)->Option<&str>{Some(match s { \"x\" if a && !b => \"first\", \"x\" | \"y\" => \"second\", _ => return None })}",
        );
        assert_eq!(accepted.status, "draft");
        assert!(accepted.blood.unwrap().contains(" if (a && (!b))"));
        let refused = one("fn f(s: &str)->u64{match s { _ if s.is_empty() => 1, _ => 0 }}");
        assert_eq!(refused.status, "refused");
        assert!(refused.blood.is_none());
    }

    #[test]
    fn split_next_question_only_elides_a_proven_total_char_split() {
        let accepted = one(
            "fn f(s: &str, hopper_split_source_0: &str)->Option<String>{Some(s.rsplit('é').next()?.split('漢').next()?.to_owned())}",
        );
        assert_eq!(accepted.status, "draft");
        let generated = accepted.blood.unwrap();
        assert!(generated.contains("let hopper_split_source_1"));
        assert!(generated.contains("std.text.rsplit_once"));
        assert!(generated.contains("std.text.split_once"));
        // The separate Option-flow module now preserves actual None return,
        // rather than treating a fallible strip as a total split.
        let fallible = one("fn f(s: &str)->Option<String>{Some(s.strip_prefix('x')?.to_owned())}");
        assert_eq!(fallible.status, "draft");
        assert!(fallible.blood.unwrap().contains("return Option.None<str>"));
        for source in [
            "fn f(s: &str)->Option<&str>{s.split(\"\").next()}",
            "fn f(s: &str)->Option<String>{Some(s.split(|c| c == 'x').next()?.to_owned())}",
            "fn f(s: &str)->Option<String>{Some(s.split('x').next_back()?.to_owned())}",
            "fn f(s: &str)->Option<String>{Some(s.strip_prefix(|c| c == 'x')?.to_owned())}",
        ] {
            let refused = one(source);
            assert_eq!(refused.status, "refused", "{source}");
            assert!(refused.blood.is_none());
        }
    }

    #[test]
    fn string_join_is_not_general_slice_join() {
        let accepted = one("fn f(s: &[String])->String{format!(\"{}: {}\", \"a\".repeat(s.len()), s.join(\"|\") )}");
        assert_eq!(accepted.status, "draft");
        let b = accepted.blood.unwrap();
        assert!(b.contains("std.text.repeat") && b.contains("std.text.join"));
        let refused = one("fn f(s:&[u8])->Vec<u8>{s.join(&0u8)}");
        assert_eq!(refused.status, "refused");
        assert!(refused.blood.is_none());
    }

    #[test]
    fn option_filter_and_eager_map_or_stay_narrow() {
        let accepted = one(
            "fn f(s: &str)->String{s.strip_suffix(\".java\").filter(|v| v.starts_with('é')).map_or(format!(\"{s} fallback\"), str::to_string)}",
        );
        assert_eq!(accepted.status, "draft");
        let generated = accepted.blood.unwrap();
        let default_at = generated.find("let hopper_map_fallback_0").unwrap();
        let match_at = generated.find("match hopper_map_option_0").unwrap();
        assert!(default_at < match_at, "the generated fallback must be eager");
        for source in [
            "fn f(s: &str)->Option<&str>{s.strip_suffix(\"x\").filter(|v| { print!(\"{}\", v); true })}",
            "fn f(s: &str,t: &str)->Option<&str>{s.strip_suffix(\"x\").filter(|v|v.starts_with(t))}",
            "fn f(s: &str)->String{s.strip_suffix(\"x\").map_or(\"default\".to_string(), |v|v.to_uppercase())}",
        ] {
            let rejected = one(source);
            assert_eq!(rejected.status, "refused", "{source}");
            assert!(rejected.blood.is_none());
        }
    }
    #[test]
    fn closed_string_iteration_is_not_arbitrary_iterator_translation() {
        let yes = one(
            r#"fn f(s:&str)->String{s.split('漢').map(|v| if v.is_empty(){String::new()}else{format!("x{v}")}).collect::<Vec<_>>().join("λ")}"#,
        );
        assert_eq!(yes.status, "draft");
        assert!(yes.blood.unwrap().contains("std.text.split(s, \"漢\")"));
        let yes =
            one("fn f(s:&str)->String{let v:String=s.chars().map(|c|if c.is_control(){' '}else{c}).take(10usize).collect();v}");
        assert_eq!(yes.status, "draft");
        assert!(yes.blood.unwrap().contains("std.text.push_scalar"));
        for src in [
            r#"fn f(s:&str,t:&str)->String{s.split('漢').map(|v|format!("{v}:{t}")).collect::<Vec<_>>().join("λ")}"#,
            "fn f(s:&str)->Vec<char>{let v:Vec<char>=s.chars().map(|c|c).take(10).collect();v}",
            "fn f(s:&str)->String{let v:String=s.chars().map(|c|{println!(\"{}\",c);c}).take(10).collect();v}",
            "fn f(s:&str,n:usize)->String{let v:String=s.chars().map(|c|c).take(n).collect();v}",
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none());
        }
    }

    #[test]
    fn byte_fold_only_accepts_verified_width_wrapping_and_endian() {
        let yes = one("fn f(s:&[u8])->[u8;8]{s.iter().fold(2u64,|acc,b|(acc ^ u64::from(*b)).wrapping_mul(5)).to_le_bytes()}");
        assert_eq!(yes.status, "draft");
        let blood = yes.blood.unwrap();
        assert!(blood.contains("wrapping_mul(5u64)") && blood.contains("store_u64_le_slice"));
        for src in [
            "fn f(s:&[u16])->[u8;8]{s.iter().fold(2u64,|acc,b|(acc ^ u64::from(*b)).wrapping_mul(5)).to_le_bytes()}",
            "fn f(s:&[u8])->[u8;8]{s.iter().fold(2u64,|acc,b|(acc ^ u64::from(*b))*5).to_le_bytes()}",
            "fn f(s:&[u8])->[u8;8]{s.iter().fold(2u64,|acc,b|(acc ^ u64::from(*b)).wrapping_mul(5)).to_be_bytes()}",
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none());
        }
    }

    #[test]
    fn rust_trim_is_not_blood_ascii_trim() {
        let d = one("fn f(s:&str,hopper_trim_src_0:u64)->String{s.trim().to_string()}");
        assert_eq!(d.status, "draft");
        let b = d.blood.unwrap();
        assert!(b.contains("let hopper_trim_src_1") && b.contains("char_indices()") && b.contains("12288u32"));
    }
    #[test]
    fn ascii_debug_requires_exact_literal_match_or_literal_value() {
        let d = one(r#"fn f(s:&str)->String{match s {"FOO"|"BAR"=>format!("{:?}",s.to_ascii_lowercase()),_=>"".to_string()}}"#);
        assert_eq!(d.status, "draft");
        assert!(d.blood.unwrap().contains("ascii_lower_str"));
        for src in [
            r#"fn f(s:&str)->String{format!("{:?}",s)}"#,
            r#"fn f(s:&str)->String{match s {"É"=>format!("{:?}",s),_=>"".to_string()}}"#,
            r#"fn f(s:&str)->String{match s {"A"=>{let s="é";format!("{:?}",s)},_=>"".to_string()}}"#,
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused", "{src}");
            assert!(d.blood.is_none())
        }
    }
    #[test]
    fn parsed_pair_preserves_width_and_rebinding() {
        let yes = one(
            "fn f(a:&str,b:&str)->bool{let (Ok(a),Ok(b))=(a.parse::<i32>(),b.parse::<i32>()) else{return false};a.checked_sub(b).is_none()}",
        );
        assert_eq!(yes.status, "draft");
        let blood = yes.blood.unwrap();
        assert!(blood.contains("Option<i32> = try std.num.parse_i32(a)") && blood.contains("std.i32.checked_sub"));
        for src in [
            "fn f(a:&str,b:&str)->bool{let (Ok(a),Ok(b))=(a.parse::<i64>(),b.parse::<i64>()) else{return false};a.checked_sub(b).is_none()}",
            "fn f(a:&str,b:&str)->bool{let (Ok(a),Ok(b))=(a.parse::<i32>(),b.parse::<i32>()) else{return true};a.checked_sub(b).is_none()}",
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused");
            assert!(d.blood.is_none())
        }
    }
    #[test]
    fn escaped_scalar_scan_refuses_different_consumption_or_external_capture() {
        let yes = one(
            "fn f(s:&str)->bool{let mut chars=s.chars();let mut escapes=std::iter::from_fn(||chars.find(|c|*c=='!').and_then(|_|chars.next()));escapes.all(|c|matches!(c,'a'|'b'))}",
        );
        assert_eq!(yes.status, "draft");
        assert!(yes.blood.unwrap().contains("escaped_pending"));
        for src in [
            "fn f(s:&str)->bool{let mut chars=s.chars();let mut escapes=std::iter::from_fn(||chars.find(|c|*c=='!').and_then(|_|chars.next_back()));escapes.all(|c|c=='a')}",
            "fn f(s:&str,t:char)->bool{let mut chars=s.chars();let mut escapes=std::iter::from_fn(||chars.find(|c|*c=='!').and_then(|_|chars.next()));escapes.all(|c|c==t)}",
        ] {
            let d = one(src);
            assert_eq!(d.status, "refused");
            assert!(d.blood.is_none())
        }
    }
    #[test]
    fn substring_boundary_query_only_accepts_verified_indices() {
        let yes = one(
            "fn f(s:&str,n:&str)->bool{let edge=|c:Option<char>|c.is_none_or(|c|!c.is_ascii_alphanumeric());s.match_indices(n).any(|(i,_)|edge(s[..i].chars().next_back())&&edge(s[i+n.len()..].chars().next()))}",
        );
        assert_eq!(yes.status, "draft");
        assert!(yes.blood.unwrap().contains("char_start_before"));
        let no = one(
            "fn f(s:&str,n:&str)->bool{let edge=|c:Option<char>|c.is_none_or(|c|!c.is_ascii_alphanumeric());s.match_indices(n).any(|(i,_)|edge(s[..i].chars().next_back())&&edge(s[i..].chars().next()))}",
        );
        assert_eq!(no.status, "refused");
        assert!(no.blood.is_none())
    }
}
