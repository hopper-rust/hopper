//! Closed aggregate drafts: resolve actual named records, algebraic enum
//! variants, and their local/imported methods. No dynamic calls or trait guesses.
use super::*;
#[path = "name_shapes.rs"]
mod name_shapes;

#[derive(Clone, Debug, PartialEq, Eq)]
enum A {
    Text,
    Bool,
    U8,
    U64,
    I32,
    Result(Box<A>, Box<A>),
    Option(Box<A>),
    Tuple(Vec<A>),
    Map(Box<A>, Box<A>),
    Set(Box<A>),
    Slice(Box<A>),
    Vec(Box<A>),
    Named(String),
    Boxed(Box<A>),
    Unit,
}
impl A {
    fn blood(&self) -> String {
        match self {
            A::Text => "str".into(),
            A::Bool => "bool".into(),
            A::U8 => "u8".into(),
            A::U64 => "u64".into(),
            A::I32 => "i32".into(),
            A::Result(a, b) => format!("Result<{},{}>", a.blood(), b.blood()),
            A::Option(a) => format!("Option<{}>", a.blood()),
            A::Tuple(xs) => format!("({})", xs.iter().map(A::blood).collect::<Vec<_>>().join(",")),
            A::Map(k, v) => format!("std.BTreeMap<{},{}>", k.blood(), v.blood()),
            A::Set(k) => format!("std.BTreeSet<{}>", k.blood()),
            A::Slice(k) => format!("[{}]", k.blood()),
            A::Vec(k) => format!("Vec<{}>", k.blood()),
            A::Named(n) => n.clone(),
            A::Boxed(a) => format!("Box<{}>", a.blood()),
            A::Unit => "()".into(),
        }
    }
    fn scalar(&self) -> bool {
        matches!(self, A::Text | A::Bool | A::U8 | A::U64 | A::I32)
    }
}
#[derive(Clone)]
struct V {
    code: String,
    k: A,
    owned: bool,
}
impl V {
    fn new(code: impl Into<String>, k: A) -> Self {
        Self { code: code.into(), k, owned: true }
    }
}
#[derive(Clone)]
struct Param {
    n: String,
    k: A,
    by_move: bool,
    mutable: bool,
}
#[derive(Clone)]
struct Function {
    module: String,
    owner: Option<String>,
    sig: Signature,
    body: Block,
    params: Vec<Param>,
    ret: A,
    src: String,
}
#[derive(Clone)]
enum Shape {
    Record(BTreeMap<String, A>),
    Enum(BTreeMap<String, Vec<A>>),
}
#[derive(Clone)]
struct Schema {
    module: String,
    shape: Shape,
    copy: bool,
    eq: bool,
    ord: bool,
    src: String,
    text: String,
}
#[derive(Serialize, Clone)]
pub(super) struct Evidence {
    pub path: String,
    pub symbol: String,
    pub source: String,
}
#[derive(Clone)]
struct Module {
    text: String,
    items: Vec<Item>,
    imports: BTreeMap<String, Vec<String>>,
}
fn doc(a: &Attribute) -> bool {
    a.path().is_ident("doc")
}
fn allowed(a: &Attribute) -> bool {
    doc(a) || a.path().is_ident("derive")
}
fn split_use(t: &UseTree, prefix: Vec<String>, out: &mut BTreeMap<String, Vec<Vec<String>>>, glob: &mut bool) {
    match t {
        UseTree::Path(p) => {
            let mut pre = prefix;
            pre.push(p.ident.to_string());
            split_use(&p.tree, pre, out, glob)
        }
        UseTree::Group(g) => {
            for t in &g.items {
                split_use(t, prefix.clone(), out, glob)
            }
        }
        UseTree::Name(n) => {
            let mut pre = prefix;
            let name = n.ident.to_string();
            if name == "self" {
                if let Some(n) = pre.last().cloned() {
                    out.entry(n).or_default().push(pre)
                }
            } else {
                pre.push(name.clone());
                out.entry(name).or_default().push(pre)
            }
        }
        UseTree::Rename(n) => {
            let mut pre = prefix;
            pre.push(n.ident.to_string());
            out.entry(n.rename.to_string()).or_default().push(pre)
        }
        UseTree::Glob(_) => *glob = true,
    }
}
fn moddir(path: &str) -> Option<std::path::PathBuf> {
    let p = Path::new(path);
    let par = p.parent()?;
    if matches!(p.file_name()?.to_str()?, "mod.rs" | "lib.rs" | "main.rs") {
        Some(par.to_owned())
    } else {
        Some(par.join(p.file_stem()?))
    }
}
fn lifetime_impl(im: &ItemImpl, own: &str) -> bool {
    if !im.attrs.iter().all(doc) || im.generics.where_clause.is_some() || im.trait_.is_some() {
        return false;
    }
    let Type::Path(p) = im.self_ty.as_ref() else { return false };
    if p.qself.is_some() || p.path.segments.len() != 1 || p.path.segments[0].ident != own {
        return false;
    }
    let names = im
        .generics
        .params
        .iter()
        .map(|p| match p {
            GenericParam::Lifetime(l) if l.bounds.is_empty() => Some(l.lifetime.ident.to_string()),
            _ => None,
        })
        .collect::<Option<Vec<_>>>();
    let Some(names) = names else { return false };
    match &p.path.segments[0].arguments {
        PathArguments::None => names.is_empty(),
        PathArguments::AngleBracketed(a) => {
            let actual = a
                .args
                .iter()
                .map(|a| match a {
                    GenericArgument::Lifetime(l) => Some(l.ident.to_string()),
                    _ => None,
                })
                .collect::<Option<Vec<_>>>();
            actual.is_some_and(|xs| {
                xs.iter().all(|x| x == "_" || names.contains(x))
                    && names.iter().all(|n| xs.iter().filter(|x| *x == n).count() == 1)
            })
        }
        _ => false,
    }
}
fn receiver_graph_scan(body: &Block, allow_mutable: bool) -> Option<(BTreeSet<String>, BTreeSet<String>, BTreeSet<String>)> {
    struct Scan {
        ok: bool,
        fields: BTreeSet<String>,
        calls: BTreeSet<String>,
        mutated: BTreeSet<String>,
    }
    impl<'a> Visit<'a> for Scan {
        fn visit_expr_method_call(&mut self, m: &'a ExprMethodCall) {
            if ["insert", "extend", "get_mut"].contains(&m.method.to_string().as_str()) {
                if let Expr::Field(f) = m.receiver.as_ref() {
                    if matches!(f.base.as_ref(),Expr::Path(p) if p.path.is_ident("self")) {
                        if let Member::Named(n) = &f.member {
                            self.mutated.insert(n.to_string());
                        }
                    }
                }
            }
            if matches!(m.receiver.as_ref(),Expr::Path(p) if p.path.is_ident("self")) {
                self.calls.insert(m.method.to_string());
                for a in &m.args {
                    self.visit_expr(a)
                }
            } else {
                visit::visit_expr_method_call(self, m)
            }
        }
        fn visit_expr_field(&mut self, f: &'a ExprField) {
            if matches!(f.base.as_ref(),Expr::Path(p) if p.path.is_ident("self")) {
                if let Member::Named(n) = &f.member {
                    self.fields.insert(n.to_string());
                } else {
                    self.ok = false
                }
            } else {
                visit::visit_expr_field(self, f)
            }
        }
        fn visit_expr_assign(&mut self, a: &'a ExprAssign) {
            if tokens(&a.left).split_whitespace().any(|n| n == "self") {
                self.ok = false
            }
            visit::visit_expr_assign(self, a)
        }
        fn visit_path(&mut self, p: &'a syn::Path) {
            if p.segments.iter().any(|s| s.ident == "self" || s.ident == "Self") {
                self.ok = false
            }
            visit::visit_path(self, p)
        }
        fn visit_macro(&mut self, m: &'a Macro) {
            fn bad(t: proc_macro2::TokenStream) -> bool {
                t.into_iter().any(|x| match x {
                    proc_macro2::TokenTree::Ident(i) => i == "self" || i == "Self",
                    proc_macro2::TokenTree::Group(g) => bad(g.stream()),
                    _ => false,
                })
            }
            if bad(m.tokens.clone()) {
                self.ok = false
            }
        }
    }
    let mut scan = Scan { ok: true, fields: BTreeSet::new(), calls: BTreeSet::new(), mutated: BTreeSet::new() };
    scan.visit_block(body);
    (scan.ok && (allow_mutable || scan.mutated.is_empty()) && (allow_mutable || scan.calls.is_empty() || scan.fields.is_empty()))
        .then_some((scan.fields, scan.calls, scan.mutated))
}
// Cheap fail-closed structural preflight prevents unsupported large Writer
// methods from repeatedly reparsing an entire source module.
fn closed_expr_subset(body: &Block) -> bool {
    struct Shape(bool);
    impl<'a> Visit<'a> for Shape {
        fn visit_expr(&mut self, e: &'a Expr) {
            if !matches!(
                e,
                Expr::Tuple(_)
                    | Expr::Path(_)
                    | Expr::Lit(_)
                    | Expr::Paren(_)
                    | Expr::Group(_)
                    | Expr::Reference(_)
                    | Expr::Field(_)
                    | Expr::Unary(_)
                    | Expr::Binary(_)
                    | Expr::MethodCall(_)
                    | Expr::Call(_)
                    | Expr::Struct(_)
                    | Expr::If(_)
                    | Expr::Block(_)
                    | Expr::Match(_)
                    | Expr::Macro(_)
                    | Expr::Return(_)
                    | Expr::Assign(_)
                    | Expr::Try(_)
                    | Expr::Closure(_)
                    | Expr::Let(_)
                    | Expr::ForLoop(_)
            ) {
                self.0 = false;
                return;
            }
            visit::visit_expr(self, e)
        }
        fn visit_macro(&mut self, m: &'a Macro) {
            if !m.path.is_ident("format") && !m.path.is_ident("matches") {
                self.0 = false
            }
        }
    }
    let mut s = Shape(true);
    s.visit_block(body);
    s.0
}
fn readonly_closure(e: &Expr) -> bool {
    struct Scan(bool);
    impl<'a> Visit<'a> for Scan {
        fn visit_expr(&mut self, e: &'a Expr) {
            if matches!(
                e,
                Expr::Assign(_)
                    | Expr::Return(_)
                    | Expr::Closure(_)
                    | Expr::Break(_)
                    | Expr::Continue(_)
                    | Expr::Loop(_)
                    | Expr::While(_)
                    | Expr::ForLoop(_)
                    | Expr::Try(_)
                    | Expr::Let(_)
            ) {
                self.0 = false;
                return;
            }
            if matches!(e,Expr::Reference(r) if r.mutability.is_some()) {
                self.0 = false;
                return;
            }
            visit::visit_expr(self, e)
        }
    }
    let mut scan = Scan(true);
    scan.visit_expr(e);
    scan.0
}
struct R {
    root: String,
    modules: BTreeMap<String, std::rc::Rc<Module>>,
    schemas: BTreeMap<String, Schema>,
    busy: BTreeMap<String, String>,
    functions: BTreeMap<String, Function>,
    rendered: BTreeMap<String, String>,
    rendering: BTreeSet<String>,
    root_fn: String,
    context_owner: Option<String>,
    context_fields: BTreeMap<String, A>,
    context_methods: BTreeMap<String, (String, BTreeSet<String>)>,
    context_mutations: BTreeMap<String, BTreeSet<String>>,
    mutable_mode: bool,
    evidence: BTreeMap<(String, String), Evidence>,
    helpers: BTreeMap<String, String>,
}
impl R {
    fn module(&mut self, path: &str) -> Option<std::rc::Rc<Module>> {
        if let Some(m) = self.modules.get(path) {
            return Some(m.clone());
        }
        if self.modules.len() > 16 {
            return None;
        }
        let text = source(&self.root, path).ok()?;
        let parsed = syn::parse_file(&text).ok()?;
        if !parsed.attrs.iter().all(doc) {
            return None;
        }
        let mut im = BTreeMap::new();
        let mut glob = false;
        for i in &parsed.items {
            if let Item::Use(u) = i {
                if u.attrs.iter().all(doc) && u.leading_colon.is_none() {
                    split_use(&u.tree, vec![], &mut im, &mut glob)
                } else {
                    return None;
                }
            }
        }
        if glob || im.values().any(|v| v.len() != 1) {
            return None;
        }
        let imports = im.into_iter().map(|(n, v)| (n, v.into_iter().next().unwrap())).collect();
        let m = std::rc::Rc::new(Module { text, items: parsed.items, imports });
        self.modules.insert(path.into(), m.clone());
        Some(m)
    }
    fn module_at(&self, dir: &Path) -> Option<String> {
        let a = dir.with_extension("rs");
        let b = dir.join("mod.rs");
        let found = [a, b].into_iter().filter(|p| Path::new(&self.root).join(p).is_file()).collect::<Vec<_>>();
        if found.len() != 1 {
            return None;
        };
        let x = found[0].to_str()?.to_owned();
        safe_rel(&x).ok()?;
        Some(x)
    }
    // Resolve type names from their actual defining module, following explicit
    // non-conditional module and re-export paths. Reject ambiguous names.
    fn resolve(&mut self, module: &str, name: &str, depth: usize) -> Option<(String, Item)> {
        if depth > 6 {
            return None;
        }
        let m = self.module(module)?;
        let defs = m
            .items
            .iter()
            .filter(|i| match i {
                Item::Struct(x) => x.ident == name,
                Item::Enum(x) => x.ident == name,
                Item::Type(x) => x.ident == name,
                Item::Fn(x) => x.sig.ident == name,
                _ => false,
            })
            .cloned()
            .collect::<Vec<_>>();
        if defs.len() == 1 && !m.imports.contains_key(name) {
            return Some((module.into(), defs[0].clone()));
        }
        if !defs.is_empty() {
            return None;
        }
        let imp = m.imports.get(name)?;
        if imp.len() < 2 {
            return None;
        }
        let mut base = moddir(module)?;
        let mut i = 0;
        match imp[0].as_str() {
            "super" => {
                while i + 1 < imp.len() && imp[i] == "super" {
                    if !base.pop() {
                        return None;
                    };
                    i += 1
                }
            }
            "self" => i = 1,
            _ => {}
        }
        // Path segments must be real module declarations (no rewriting aliases
        // into filenames based merely on the final type name).
        let mut cur = if i > 0 && imp[0] == "self" {
            module.into()
        } else if i > 0 {
            self.module_at(&base)?
        } else {
            module.into()
        };
        for seg in &imp[i..imp.len() - 1] {
            let parent = self.module(&cur)?;
            if !parent
                .items
                .iter()
                .any(|x| matches!(x,Item::Mod(m) if m.ident==seg.as_str()&&m.content.is_none()&&m.attrs.iter().all(doc)))
            {
                return None;
            }
            base.push(seg);
            cur = self.module_at(&base)?;
        }
        self.resolve(&cur, imp.last()?, depth + 1)
    }
    fn variant_import(&mut self, module: &str, variant: &str, owner: &str, depth: usize) -> Option<()> {
        if depth > 6 {
            return None;
        }
        let m = self.module(module)?;
        let imp = m.imports.get(variant)?;
        if imp.len() == 2 && imp[0] == owner && imp[1] == variant {
            let (defined, _) = self.resolve(module, owner, 0)?;
            return (self.schemas.get(owner)?.module == defined).then_some(());
        }
        if imp.last()?.as_str() != variant {
            return None;
        }
        let mut base = moddir(module)?;
        let mut i = 0;
        if imp.first()?.as_str() == "super" {
            while i + 1 < imp.len() && imp[i] == "super" {
                if !base.pop() {
                    return None;
                }
                i += 1
            }
        } else if imp.first()?.as_str() == "self" {
            i = 1
        } else {
            return None;
        }
        let mut cur = if imp[0] == "self" { module.into() } else { self.module_at(&base)? };
        for seg in &imp[i..imp.len() - 1] {
            let m = self.module(&cur)?;
            if !m
                .items
                .iter()
                .any(|it| matches!(it,Item::Mod(m) if m.ident==seg.as_str()&&m.content.is_none()&&m.attrs.iter().all(doc)))
            {
                return None;
            }
            base.push(seg);
            cur = self.module_at(&base)?;
        }
        self.variant_import(&cur, variant, owner, depth + 1)
    }
    fn unshadowed(&mut self, module: &str, n: &str) -> Option<()> {
        let m = self.module(module)?;
        if m.imports.contains_key(n)
            || m.items.iter().any(|i| match i {
                Item::Struct(x) => x.ident == n,
                Item::Enum(x) => x.ident == n,
                Item::Type(x) => x.ident == n,
                Item::Trait(x) => x.ident == n,
                Item::Mod(x) => x.ident == n,
                Item::Fn(x) => x.sig.ident == n,
                Item::Const(x) => x.ident == n,
                Item::Static(x) => x.ident == n,
                _ => false,
            })
        {
            None
        } else {
            Some(())
        }
    }
    fn kind(&mut self, module: &str, t: &Type, owner: Option<&str>) -> Option<A> {
        match t {
            Type::Reference(r) if r.mutability.is_none() => self.kind(module, &r.elem, owner),
            Type::Reference(r) if self.mutable_mode => {
                let k = self.kind(module, &r.elem, owner)?;
                matches!(k, A::Vec(_) | A::Map(..) | A::Set(..)).then_some(k)
            }
            Type::Slice(t) => Some(A::Slice(Box::new(self.kind(module, &t.elem, owner)?))),
            Type::Tuple(t) if t.elems.is_empty() => Some(A::Unit),
            Type::Tuple(t) if t.elems.len() >= 2 => {
                Some(A::Tuple(t.elems.iter().map(|x| self.kind(module, x, owner)).collect::<Option<Vec<_>>>()?))
            }
            Type::ImplTrait(t) => {
                // Explicit adapter: caller performs original Into<String>
                // coercion. Arbitrary trait code is never synthesized.
                if t.bounds.len() != 1 {
                    return None;
                }
                let TypeParamBound::Trait(tr) = t.bounds.first()? else { return None };
                if tr.modifier != TraitBoundModifier::None || tr.lifetimes.is_some() {
                    return None;
                }
                let seg = tr.path.segments.first()?;
                if tr.path.segments.len() != 1 || seg.ident != "Into" {
                    return None;
                }
                self.unshadowed(module, "Into")?;
                self.unshadowed(module, "String")?;
                let PathArguments::AngleBracketed(a) = &seg.arguments else { return None };
                if a.args.len() != 1
                    || !matches!(a.args.first()?,GenericArgument::Type(Type::Path(p)) if p.path.is_ident("String"))
                {
                    return None;
                }
                Some(A::Text)
            }
            Type::Path(p) if p.qself.is_none() && p.path.leading_colon.is_none() && p.path.segments.len() == 1 => {
                let s = p.path.segments.first()?;
                let n = s.ident.to_string();
                if ["BTreeMap", "BTreeSet"].contains(&n.as_str()) {
                    let m = self.module(module)?;
                    if m.imports.get(&n)? != &vec!["std".to_string(), "collections".to_string(), n.clone()]
                        || m.items.iter().any(|i| match i {
                            Item::Type(t) => t.ident == n,
                            Item::Struct(t) => t.ident == n,
                            Item::Enum(t) => t.ident == n,
                            _ => false,
                        })
                    {
                        return None;
                    }
                    let PathArguments::AngleBracketed(a) = &s.arguments else { return None };
                    let ts = a
                        .args
                        .iter()
                        .map(|x| match x {
                            GenericArgument::Type(t) => self.kind(module, t, owner),
                            _ => None,
                        })
                        .collect::<Option<Vec<_>>>()?;
                    return match (n.as_str(), ts.as_slice()) {
                        ("BTreeMap", [k, v]) if matches!(k, A::Text | A::U64) => {
                            Some(A::Map(Box::new(k.clone()), Box::new(v.clone())))
                        }
                        ("BTreeSet", [k]) if matches!(k, A::Text | A::U64) => Some(A::Set(Box::new(k.clone()))),
                        _ => None,
                    };
                }
                if n == "Vec"
                    || self
                        .module(module)?
                        .imports
                        .get(&n)
                        .is_some_and(|p| p == &vec!["std".to_string(), "vec".to_string(), "Vec".to_string()])
                {
                    if n == "Vec" {
                        self.unshadowed(module, "Vec")?;
                    } else {
                        let m = self.module(module)?;
                        if m.items.iter().any(|i| match i {
                            Item::Type(t) => t.ident == n,
                            Item::Struct(t) => t.ident == n,
                            Item::Enum(t) => t.ident == n,
                            _ => false,
                        }) {
                            return None;
                        }
                    }
                    let PathArguments::AngleBracketed(a) = &s.arguments else { return None };
                    if a.args.len() != 1 {
                        return None;
                    }
                    let GenericArgument::Type(t) = a.args.first()? else { return None };
                    return Some(A::Vec(Box::new(self.kind(module, t, owner)?)));
                }
                if n == "Option" || n == "Result" {
                    self.unshadowed(module, &n)?;
                    let PathArguments::AngleBracketed(a) = &s.arguments else { return None };
                    let ts = a
                        .args
                        .iter()
                        .map(|x| match x {
                            GenericArgument::Type(t) => self.kind(module, t, owner),
                            _ => None,
                        })
                        .collect::<Option<Vec<_>>>()?;
                    return match (n.as_str(), ts.as_slice()) {
                        ("Option", [a]) => Some(A::Option(Box::new(a.clone()))),
                        ("Result", [a, b]) => Some(A::Result(Box::new(a.clone()), Box::new(b.clone()))),
                        _ => None,
                    };
                }
                if !s.arguments.is_none() && n != "Box" {
                    let (path, item) = self.resolve(module, &n, 0)?;
                    let Item::Type(alias) = item else { return None };
                    // Original lifetime-only collection aliases: no type or
                    // const parameter substitution, no guessed imported layout.
                    if alias.attrs.iter().all(doc)
                        && alias.generics.where_clause.is_none()
                        && !alias.generics.params.is_empty()
                        && alias.generics.params.iter().all(|p| matches!(p,GenericParam::Lifetime(l) if l.bounds.is_empty()))
                    {
                        let PathArguments::AngleBracketed(args) = &s.arguments else { return None };
                        if args.args.len() != alias.generics.params.len()
                            || !args.args.iter().all(|x| matches!(x, GenericArgument::Lifetime(_)))
                        {
                            return None;
                        }
                        if !matches!(alias.ty.as_ref(),Type::Path(p) if p.path.segments.len()==1 && ["BTreeMap","BTreeSet"].contains(&p.path.segments[0].ident.to_string().as_str()))
                        {
                            return None;
                        }
                        let k = self.kind(&path, &alias.ty, owner)?;
                        if !matches!(k, A::Map(..) | A::Set(..)) {
                            return None;
                        }
                        let src = span_text(&self.module(&path)?.text, alias.span());
                        self.evidence.insert((path.clone(), n.clone()), Evidence { path, symbol: n, source: src });
                        return Some(k);
                    }
                    if !alias.attrs.iter().all(doc) || alias.generics.params.len() != 1 || alias.generics.where_clause.is_some() {
                        return None;
                    }
                    let GenericParam::Type(g) = alias.generics.params.first()? else { return None };
                    if !g.bounds.is_empty() || g.default.is_some() {
                        return None;
                    }
                    let Type::Path(p) = alias.ty.as_ref() else { return None };
                    if p.path.segments.len() != 1 || p.path.segments[0].ident != "Result" {
                        return None;
                    }
                    self.unshadowed(&path, "Result")?;
                    self.unshadowed(&path, "String")?;
                    let PathArguments::AngleBracketed(ps) = &p.path.segments[0].arguments else { return None };
                    if ps.args.len() != 2
                        || !matches!(&ps.args[0],GenericArgument::Type(Type::Path(p)) if p.path.is_ident(&g.ident))
                        || !matches!(&ps.args[1],GenericArgument::Type(Type::Path(p)) if p.path.is_ident("String"))
                    {
                        return None;
                    }
                    let PathArguments::AngleBracketed(a) = &s.arguments else { return None };
                    if a.args.len() != 1 {
                        return None;
                    };
                    let GenericArgument::Type(t) = a.args.first()? else { return None };
                    let value = self.kind(module, t, owner)?;
                    let src = span_text(&self.module(&path)?.text, alias.span());
                    self.evidence.insert((path.clone(), n.clone()), Evidence { path, symbol: n, source: src });
                    return Some(A::Result(Box::new(value), Box::new(A::Text)));
                }
                if n == "Box" {
                    self.unshadowed(module, "Box")?;
                    let PathArguments::AngleBracketed(a) = &s.arguments else { return None };
                    if a.args.len() != 1 {
                        return None;
                    }
                    let GenericArgument::Type(t) = a.args.first()? else { return None };
                    return Some(A::Boxed(Box::new(self.kind(module, t, owner)?)));
                }
                if !s.arguments.is_none() {
                    return None;
                }
                match n.as_str() {
                    "String" | "str" => {
                        self.unshadowed(module, &n)?;
                        Some(A::Text)
                    }
                    "bool" => Some(A::Bool),
                    "u8" => Some(A::U8),
                    "i32" => Some(A::I32),
                    "usize" | "u64" => Some(A::U64),
                    "Self" => Some(A::Named(owner?.into())),
                    _ => {
                        self.schema(module, &n)?;
                        Some(A::Named(n))
                    }
                }
            }
            _ => None,
        }
    }
    fn schema(&mut self, module: &str, n: &str) -> Option<()> {
        let (defined, item) = self.resolve(module, n, 0)?;
        // Renamed imports cannot change nominal identity.
        let id = match &item {
            Item::Struct(s) => s.ident.to_string(),
            Item::Enum(s) => s.ident.to_string(),
            _ => return None,
        };
        if id != n || !n.as_bytes().first()?.is_ascii_uppercase() {
            return None;
        }
        if let Some(s) = self.schemas.get(n) {
            return (s.module == defined).then_some(());
        }
        if let Some(p) = self.busy.get(n) {
            return (p == &defined).then_some(());
        }
        if self.schemas.len() + self.busy.len() > 12 {
            return None;
        }
        let m = self.module(&defined)?;
        let (attrs, generics) = match &item {
            Item::Struct(s) => (&s.attrs, &s.generics),
            Item::Enum(e) => (&e.attrs, &e.generics),
            _ => return None,
        };
        if !generics.params.is_empty() || generics.where_clause.is_some() || !attrs.iter().all(allowed) {
            return None;
        }
        let mut derives = BTreeSet::new();
        for a in attrs.iter().filter(|a| a.path().is_ident("derive")) {
            for p in a.parse_args_with(Punctuated::<syn::Path, Token![,]>::parse_terminated).ok()? {
                if p.segments.len() != 1 {
                    return None;
                }
                let v = p.segments[0].ident.to_string();
                if !["Debug", "Clone", "Copy", "PartialEq", "Eq", "PartialOrd", "Ord"].contains(&v.as_str()) {
                    return None;
                };
                derives.insert(v);
            }
        }
        if !derives.contains("Clone") {
            return None;
        }
        for i in &m.items {
            if let Item::Impl(im) = i {
                if matches!(im.self_ty.as_ref(),Type::Path(p) if p.path.is_ident(n)) {
                    if im.trait_.is_some() {
                        return None;
                    }
                    if !im.attrs.iter().all(doc) || !im.generics.params.is_empty() || im.generics.where_clause.is_some() {
                        return None;
                    }
                }
            }
        }
        let copy = derives.contains("Copy");
        let eq = derives.contains("Eq") && derives.contains("PartialEq");
        let ord = eq && derives.contains("Ord") && derives.contains("PartialOrd");
        self.busy.insert(n.into(), defined.clone());
        let prefix = match (copy, eq) {
            (true, true) => "@derive(Copy,Eq)\n",
            (true, false) => "@derive(Copy)\n",
            (false, true) => "@derive(Eq)\n",
            _ => "",
        };
        let (shape, text) = match &item {
            Item::Struct(s) => {
                let Fields::Named(fs) = &s.fields else { return None };
                let mut fields = BTreeMap::new();
                let mut render = vec![];
                for f in &fs.named {
                    if !f.attrs.iter().all(doc) || matches!(f.ty, Type::Reference(_)) {
                        return None;
                    }
                    let k = self.kind(&defined, &f.ty, Some(n))?;
                    let name = f.ident.as_ref()?.to_string();
                    if ident(&name) != name {
                        return None;
                    }
                    fields.insert(name.clone(), k.clone());
                    render.push(format!("pub {name}:{}", k.blood()));
                }
                (Shape::Record(fields), format!("{prefix}pub struct {n} {{ {} }}", render.join(", ")))
            }
            Item::Enum(e) => {
                let mut variants = BTreeMap::new();
                let mut render = vec![];
                for v in &e.variants {
                    if v.discriminant.is_some() || !v.attrs.iter().all(doc) {
                        return None;
                    }
                    let name = v.ident.to_string();
                    let mut fields = vec![];
                    match &v.fields {
                        Fields::Unit => {}
                        Fields::Unnamed(fs) => {
                            for f in &fs.unnamed {
                                if !f.attrs.iter().all(doc) || matches!(f.ty, Type::Reference(_)) {
                                    return None;
                                }
                                fields.push(self.kind(&defined, &f.ty, Some(n))?)
                            }
                        }
                        _ => return None,
                    }
                    render.push(if fields.is_empty() {
                        name.clone()
                    } else {
                        format!("{name}({})", fields.iter().map(A::blood).collect::<Vec<_>>().join(", "))
                    });
                    variants.insert(name, fields);
                }
                (Shape::Enum(variants), format!("{prefix}pub enum {n} {{ {} }}", render.join(", ")))
            }
            _ => return None,
        };
        self.busy.remove(n);
        self.schemas
            .insert(n.into(), Schema { module: defined, shape, copy, eq, ord, src: span_text(&m.text, item.span()), text });
        Some(())
    }
    fn error_helper(&mut self, module: &str, n: &str) -> Option<()> {
        let (path, item) = self.resolve(module, n, 0)?;
        let Item::Fn(f) = item else { return None };
        if f.sig.ident != n
            || !f.attrs.iter().all(doc)
            || f.sig.asyncness.is_some()
            || f.sig.unsafety.is_some()
            || f.sig.abi.is_some()
            || f.sig.generics.params.len() != 1
            || f.sig.generics.where_clause.is_some()
            || f.sig.inputs.len() != 1
        {
            return None;
        }
        let GenericParam::Type(g) = f.sig.generics.params.first()? else { return None };
        if !g.bounds.is_empty() || g.default.is_some() {
            return None;
        }
        let FnArg::Typed(arg) = f.sig.inputs.first()? else { return None };
        let Pat::Ident(p) = arg.pat.as_ref() else { return None };
        if p.by_ref.is_some() || p.mutability.is_some() || p.subpat.is_some() {
            return None;
        }
        if !matches!(arg.ty.as_ref(), Type::ImplTrait(_)) || self.kind(&path, &arg.ty, None)? != A::Text {
            return None;
        }
        let ReturnType::Type(_, t) = &f.sig.output else { return None };
        let Type::Path(ret) = t.as_ref() else { return None };
        if ret.path.segments.len() != 1 {
            return None;
        }
        let r = &ret.path.segments[0];
        let PathArguments::AngleBracketed(a) = &r.arguments else { return None };
        if a.args.len() != 1 || !matches!(a.args.first()?,GenericArgument::Type(Type::Path(p)) if p.path.is_ident(&g.ident)) {
            return None;
        }
        let alias = &r.ident;
        let synthetic: Type = parse_quote!(#alias<String>);
        if self.kind(&path, &synthetic, None)? != A::Result(Box::new(A::Text), Box::new(A::Text)) {
            return None;
        }
        self.unshadowed(&path, "Err")?;
        let [Stmt::Expr(Expr::Call(c), None)] = f.block.stmts.as_slice() else { return None };
        if !matches!(c.func.as_ref(),Expr::Path(p) if p.path.is_ident("Err")) || c.args.len() != 1 {
            return None;
        }
        let Expr::MethodCall(m) = c.args.first()? else { return None };
        if m.method != "into"
            || m.turbofish.is_some()
            || !m.args.is_empty()
            || !matches!(m.receiver.as_ref(),Expr::Path(x) if x.path.is_ident(&p.ident))
        {
            return None;
        }
        let src = span_text(&self.module(&path)?.text, f.span());
        self.evidence.insert((path.clone(), n.into()), Evidence { path, symbol: n.into(), source: src });
        Some(())
    }
    fn context_graph(&mut self, root_module: &str, owner_module: &str, own: &str, name: &str) -> Option<BTreeSet<String>> {
        let modules = BTreeSet::from([root_module.to_string(), owner_module.to_string()]);
        let mut methods: BTreeMap<String, (String, BTreeSet<String>, BTreeSet<String>, BTreeSet<String>, bool)> = BTreeMap::new();
        let mut work = vec![name.to_string()];
        while let Some(n) = work.pop() {
            if methods.contains_key(&n) {
                continue;
            }
            if methods.len() > 24 {
                return None;
            }
            let mut found = vec![];
            for path in &modules {
                let m = self.module(path)?;
                for i in &m.items {
                    if let Item::Impl(im) = i {
                        if !lifetime_impl(im, own) {
                            continue;
                        }
                        for it in &im.items {
                            if let ImplItem::Fn(f) = it {
                                if f.sig.ident == n {
                                    found.push((path.clone(), f.clone()))
                                }
                            }
                        }
                    }
                }
            }
            if found.len() != 1 {
                return None;
            }
            let (path, f) = found.pop()?;
            let mut_receiver = matches!(f.sig.inputs.first(),Some(FnArg::Receiver(r)) if r.mutability.is_some());
            if !f.attrs.iter().all(doc)
                || f.sig.asyncness.is_some()
                || f.sig.unsafety.is_some()
                || f.sig.abi.is_some()
                || !f.sig.generics.params.is_empty()
                || !matches!(f.sig.inputs.first(),Some(FnArg::Receiver(r)) if r.reference.is_some()&&(self.mutable_mode||r.mutability.is_none())&&r.colon_token.is_none())
                || !closed_expr_subset(&f.block)
            {
                return None;
            }
            let (fields, calls, mutated) = receiver_graph_scan(&f.block, self.mutable_mode && mut_receiver)?;
            work.extend(calls.iter().cloned());
            methods.insert(n, (path, fields, calls, mutated, mut_receiver));
        }
        if methods.get(name)?.0 != root_module {
            return None;
        }
        // Monotone finite union: recursion and repeated call sites share one
        // immutable projection; helper signatures retain only fields they use.
        let mut fields = methods.iter().map(|(n, (_, fs, _, _, _))| (n.clone(), fs.clone())).collect::<BTreeMap<_, _>>();
        let mut mutations = methods.iter().map(|(n, (_, _, _, ms, _))| (n.clone(), ms.clone())).collect::<BTreeMap<_, _>>();
        loop {
            let mut changed = false;
            for (n, (_, _, calls, _, _)) in &methods {
                let union = calls
                    .iter()
                    .map(|c| fields.get(c))
                    .collect::<Option<Vec<_>>>()?
                    .into_iter()
                    .flat_map(|s| s.iter().cloned())
                    .collect::<BTreeSet<_>>();
                let f = fields.get_mut(n)?;
                let before = f.len();
                f.extend(union);
                changed |= f.len() != before;
                let union = calls
                    .iter()
                    .map(|c| mutations.get(c))
                    .collect::<Option<Vec<_>>>()?
                    .into_iter()
                    .flat_map(|s| s.iter().cloned())
                    .collect::<BTreeSet<_>>();
                let ms = mutations.get_mut(n)?;
                let before = ms.len();
                ms.extend(union);
                changed |= ms.len() != before;
            }
            if !changed {
                break;
            }
        }
        let all = fields.get(name)?.clone();
        for (n, (path, _, _, _, mut_receiver)) in methods {
            let m = mutations.remove(&n)?;
            if !mut_receiver && !m.is_empty() {
                return None;
            }
            self.context_mutations.insert(n.clone(), m);
            self.context_methods.insert(n.clone(), (path, fields.remove(&n)?));
        }
        if self.mutable_mode && self.context_mutations.get(name)?.is_empty() {
            return None;
        }
        Some(all)
    }
    fn require_ord(&mut self, k: &A, seen: &mut BTreeSet<String>) -> Option<()> {
        match k {
            A::Bool | A::Text | A::U8 | A::U64 | A::I32 => Some(()),
            A::Boxed(a) => self.require_ord(a, seen),
            A::Named(n) => {
                if !seen.insert(n.clone()) {
                    return Some(());
                }
                let s = self.schemas.get(n)?.clone();
                if !s.ord {
                    return None;
                }
                let kinds = match s.shape {
                    Shape::Record(fs) => fs.into_values().collect::<Vec<_>>(),
                    Shape::Enum(v) => v.into_values().flatten().collect::<Vec<_>>(),
                };
                for k in &kinds {
                    self.require_ord(k, seen)?
                }
                let schema = self.schemas.get_mut(n)?;
                schema.text =
                    schema.text.replace("@derive(Copy,Eq)", "@derive(Copy,Eq,Ord)").replace("@derive(Eq)", "@derive(Eq,Ord)");
                Some(())
            }
            _ => None,
        }
    }
    fn copy(&self, k: &A) -> bool {
        match k {
            A::Bool | A::U8 | A::U64 | A::I32 | A::Unit => true,
            A::Named(n) => self.schemas.get(n).is_some_and(|s| s.copy),
            _ => false,
        }
    }
    fn fname(&self, key: &str) -> String {
        if key == self.root_fn {
            key.rsplit("::").next().unwrap().into()
        } else {
            format!("hopper_{}", key.replace("::", "_").to_ascii_lowercase())
        }
    }
    fn fn_load(&mut self, module: &str, own: Option<&str>, name: &str) -> Option<String> {
        let key = own.map(|o| format!("{o}::{name}")).unwrap_or_else(|| format!("free::{name}"));
        if let Some(f) = self.functions.get(&key) {
            return (f.module == module).then_some(key);
        }
        if self.functions.len() > 32 {
            return None;
        }
        let m = self.module(module)?;
        let context = own.is_some_and(|o| self.context_owner.as_deref() == Some(o));
        let mut candidates = vec![];
        for i in &m.items {
            match i {
                Item::Impl(im)
                    if own.is_some()
                        && im.trait_.is_none()
                        && (if context {
                            lifetime_impl(im, own.unwrap())
                        } else {
                            matches!(im.self_ty.as_ref(),Type::Path(p) if p.path.is_ident(own.unwrap()))
                        }) =>
                {
                    if !im.attrs.iter().all(doc)
                        || (!context && !im.generics.params.is_empty())
                        || im.generics.where_clause.is_some()
                    {
                        return None;
                    }
                    for it in &im.items {
                        if let ImplItem::Fn(f) = it {
                            if f.sig.ident == name {
                                candidates.push((f.attrs.clone(), f.sig.clone(), f.block.clone(), span_text(&m.text, f.span())))
                            }
                        }
                    }
                }
                Item::Fn(f) if own.is_none() && f.sig.ident == name => {
                    candidates.push((f.attrs.clone(), f.sig.clone(), *f.block.clone(), span_text(&m.text, f.span())))
                }
                _ => {}
            }
        }
        if candidates.len() != 1 {
            return None;
        }
        let (attrs, sig, body, src) = candidates.pop()?;
        if !attrs.iter().all(doc)
            || sig.asyncness.is_some()
            || sig.constness.is_some()
            || sig.unsafety.is_some()
            || sig.abi.is_some()
            || !sig.generics.params.is_empty()
            || sig.generics.where_clause.is_some()
            || sig.variadic.is_some()
        {
            return None;
        }
        let mut params = vec![];
        if context {
            let (path, fields) = self.context_methods.get(name)?;
            if path != module {
                return None;
            }
            for n in fields {
                let k = self.context_fields.get(n)?;
                params.push(Param {
                    n: format!("hopper_field_{n}"),
                    k: k.clone(),
                    by_move: false,
                    mutable: self.context_mutations.get(name)?.contains(n),
                })
            }
        }
        for p in &sig.inputs {
            match p {
                FnArg::Receiver(r) if context => {
                    if r.colon_token.is_some() || r.reference.is_none() || (r.mutability.is_some() && !self.mutable_mode) {
                        return None;
                    }
                }
                FnArg::Receiver(r) if r.colon_token.is_none() && !(r.reference.is_some() && r.mutability.is_some()) => params
                    .push(Param {
                        n: "self".into(),
                        k: A::Named(own?.into()),
                        by_move: r.reference.is_none(),
                        mutable: r.mutability.is_some(),
                    }),
                FnArg::Typed(t) => {
                    let Pat::Ident(p) = t.pat.as_ref() else { return None };
                    if p.by_ref.is_some() || p.subpat.is_some() {
                        return None;
                    }
                    let k = self.kind(module, &t.ty, own)?;
                    if p.ident.to_string().starts_with("hopper_") {
                        return None;
                    }
                    params.push(Param {
                        n: p.ident.to_string(),
                        k,
                        by_move: !matches!(t.ty.as_ref(), Type::Reference(_)),
                        mutable: p.mutability.is_some() || matches!(t.ty.as_ref(),Type::Reference(r) if r.mutability.is_some()),
                    })
                }
                _ => return None,
            }
        }
        let ret = match &sig.output {
            ReturnType::Default => A::Unit,
            ReturnType::Type(_, t) => self.kind(module, t, own)?,
        };
        if matches!(&sig.output,ReturnType::Type(_,t) if matches!(t.as_ref(),Type::Reference(r) if !matches!(r.elem.as_ref(),Type::Path(p) if p.path.is_ident("str")) || r.lifetime.as_ref().is_none_or(|lt| lt.ident!="static")))
        {
            return None;
        }
        self.functions
            .insert(key.clone(), Function { module: module.into(), owner: own.map(str::to_string), sig, body, params, ret, src });
        Some(key)
    }
    fn ensure(&mut self, key: &str) -> Option<()> {
        if self.rendered.contains_key(key) || self.rendering.contains(key) {
            return Some(());
        }
        self.rendering.insert(key.into());
        let f = self.functions.get(key)?.clone();
        let mut env = BTreeMap::new();
        let mut args = vec![];
        for p in &f.params {
            let n = var(&p.n);
            let prefix = if p.by_move && !self.copy(&p.k) {
                "move "
            } else if p.mutable {
                "mut "
            } else {
                ""
            };
            args.push(format!("{prefix}{n}:{}", p.k.blood()));
            env.insert(p.n.clone(), Binding { k: p.k.clone(), owned: p.by_move, mutable: p.mutable, code: n });
        }
        let mut lower = L { r: self, f: &f, env, closures: BTreeMap::new(), serial: 0 };
        let body = lower.block(&f.body, &f.ret)?;
        let name = lower.r.fname(key);
        let ret = if f.ret == A::Unit { String::new() } else { format!(" -> {}", f.ret.blood()) };
        let code = format!("pub fn {name}({}){ret} {body}", args.join(", "));
        lower.r.rendered.insert(key.into(), code);
        lower.r.rendering.remove(key);
        Some(())
    }
}
fn var(n: &str) -> String {
    if n == "self" { "hopper_self".into() } else { ident(n) }
}
#[derive(Clone)]
struct Binding {
    k: A,
    owned: bool,
    mutable: bool,
    code: String,
}
struct L<'a> {
    r: &'a mut R,
    f: &'a Function,
    env: BTreeMap<String, Binding>,
    closures: BTreeMap<String, ExprClosure>,
    serial: usize,
}
impl<'a> L<'a> {
    fn read(&mut self, e: &Expr, k: &A) -> Option<V> {
        let mut v = self.expr(e, Some(k))?;
        if v.k != *k && self.r.context_fields.values().any(|k| matches!(k, A::Map(..) | A::Set(..))) {
            v = self.autoderef(v)
        }
        (v.k == *k).then_some(v)
    }
    fn autoderef(&self, mut v: V) -> V {
        while let A::Boxed(k) = v.k {
            v.code = format!("{}.view()", v.code);
            v.k = *k;
            v.owned = false
        }
        v
    }
    fn call(&mut self, key: String, vals: Vec<V>) -> Option<V> {
        let f = self.r.functions.get(&key)?.clone();
        if f.params.len() != vals.len() {
            return None;
        }
        let mut args = vec![];
        for (v, p) in vals.into_iter().zip(&f.params) {
            if v.k != p.k {
                return None;
            }
            let prefix = if !p.by_move && p.mutable {
                if !self.env.values().any(|b| b.mutable && b.code == v.code) {
                    return None;
                }
                "mut "
            } else if p.by_move && !self.r.copy(&p.k) {
                if !v.owned {
                    return None;
                };
                "move "
            } else {
                ""
            };
            // Blood's move qualifier is used only on actual places; an owned
            // temporary already transfers to the by-move parameter.
            let prefix = if v.code.contains('(') || v.code.starts_with('"') || v.code.contains('{') { "" } else { prefix };
            args.push(format!("{prefix}{}", v.code));
        }
        self.r.ensure(&key)?;
        Some(V::new(format!("{}({})", self.r.fname(&key), args.join(", ")), f.ret))
    }
    fn variant(&mut self, path: &syn::Path, expected: Option<&A>) -> Option<(String, String, Vec<A>)> {
        let n = path.segments.last()?.ident.to_string();
        if path.segments.iter().any(|s| !s.arguments.is_none()) {
            return None;
        }
        let owner = if path.segments.len() == 2 {
            path.segments.first()?.ident.to_string()
        } else if path.segments.len() == 1 {
            if let Some(A::Named(t)) = expected {
                self.r.variant_import(&self.f.module, &n, t, 0)?;
                t.clone()
            } else if expected.is_none() && self.r.context_owner.is_some() {
                let schemas = self.r.schemas.keys().cloned().collect::<Vec<_>>();
                let matches = schemas
                    .into_iter()
                    .filter(|t| matches!(&self.r.schemas[t].shape,Shape::Enum(v) if v.contains_key(&n)))
                    .collect::<Vec<_>>();
                let mut resolved = vec![];
                for t in matches {
                    if self.r.variant_import(&self.f.module, &n, &t, 0).is_some() {
                        resolved.push(t)
                    }
                }
                if resolved.len() != 1 {
                    return None;
                }
                resolved.pop()?
            } else {
                return None;
            }
        } else {
            return None;
        };
        self.r.schema(&self.f.module, &owner)?;
        let Shape::Enum(v) = &self.r.schemas.get(&owner)?.shape else { return None };
        let ks = v.get(&n)?.clone();
        Some((owner, n, ks))
    }
    fn literal(&self, l: &Lit, expected: Option<&A>) -> Option<V> {
        Some(match l {
            Lit::Str(s) => V::new(bstr(&s.value()), A::Text),
            Lit::Char(c) => V::new(bstr(&c.value().to_string()), A::Text),
            Lit::Bool(b) => V::new(b.value.to_string(), A::Bool),
            Lit::Int(i) => {
                let k = match i.suffix() {
                    "u8" => A::U8,
                    "usize" | "u64" => A::U64,
                    "i32" => A::I32,
                    "" => expected?.clone(),
                    _ => return None,
                };
                if !matches!(k, A::U8 | A::U64 | A::I32) {
                    return None;
                }
                let x = i.base10_parse::<u64>().ok()?;
                if (k == A::U8 && x > 255) || (k == A::I32 && x > i32::MAX as u64) {
                    return None;
                }
                V::new(format!("{x}{}", k.blood()), k)
            }
            _ => return None,
        })
    }
    fn path(&mut self, p: &ExprPath, expected: Option<&A>) -> Option<V> {
        if p.qself.is_some() {
            return None;
        }
        if p.path.segments.len() == 1 {
            let n = p.path.segments[0].ident.to_string();
            if let Some(b) = self.env.get(&n) {
                return Some(V { code: b.code.clone(), k: b.k.clone(), owned: b.owned || self.r.copy(&b.k) });
            }
            let m = self.r.module(&self.f.module)?;
            let cs = m
                .items
                .iter()
                .filter_map(|i| match i {
                    Item::Const(c) if c.ident == n => Some(c),
                    _ => None,
                })
                .collect::<Vec<_>>();
            if cs.len() == 1 && !m.imports.contains_key(&n) && cs[0].attrs.iter().all(doc) {
                let k = self.r.kind(&self.f.module, &cs[0].ty, self.f.owner.as_deref())?;
                let Expr::Lit(l) = cs[0].expr.as_ref() else { return None };
                let v = self.literal(&l.lit, Some(&k))?;
                if v.k != k {
                    return None;
                }
                return Some(v);
            }
        }
        if p.path.is_ident("None") {
            self.r.unshadowed(&self.f.module, "Option")?;
            if let Some(A::Option(k)) = expected {
                return Some(V::new(".None", A::Option(k.clone())));
            }
        }
        let (o, n, ks) = self.variant(&p.path, expected)?;
        if !ks.is_empty() {
            return None;
        };
        Some(V::new(format!("{o}.{n}"), A::Named(o)))
    }
    fn condition(&mut self, e: &Expr) -> Option<String> {
        if let Expr::Let(l) = e {
            let v = self.expr(&l.expr, None)?;
            if v.owned && !self.r.copy(&v.k) {
                return None;
            }
            let p = self.pattern(&l.pat, &v.k)?;
            return Some(format!("{} is {p}", v.code));
        }
        if let Expr::Binary(b) = e {
            if matches!(b.op, BinOp::And(_)) && matches!(b.left.as_ref(), Expr::Let(_)) {
                let l = self.condition(&b.left)?;
                let r = self.condition(&b.right)?;
                return Some(format!("{l} && ({r})"));
            }
        }
        Some(self.read(e, &A::Bool)?.code)
    }
    fn filtered_map_loop(&mut self, loop_: &ExprForLoop) -> Option<V> {
        if !self.r.mutable_mode || loop_.label.is_some() {
            return None;
        }
        let Pat::Ident(binding) = loop_.pat.as_ref() else { return None };
        if binding.by_ref.is_some() || binding.mutability.is_some() || binding.subpat.is_some() {
            return None;
        }
        let loop_name = binding.ident.to_string();
        if self.env.contains_key(&loop_name) || loop_name.starts_with("hopper_") {
            return None;
        }
        let list = self.expr(&loop_.expr, None)?;
        let A::Slice(key) = list.k else { return None };
        // No generic iterator or mutable borrowed reference guessed here:
        // exact for/slice -> get_mut(key).filter(pred) -> assignment -> push.
        let [Stmt::Expr(Expr::If(cond), None)] = loop_.body.stmts.as_slice() else { return None };
        if cond.else_branch.is_some() {
            return None;
        }
        let Expr::Let(let_) = cond.cond.as_ref() else { return None };
        let Pat::TupleStruct(p) = let_.pat.as_ref() else { return None };
        if !p.path.is_ident("Some") || p.elems.len() != 1 {
            return None;
        }
        let Pat::Ident(bound) = p.elems.first()? else { return None };
        if bound.by_ref.is_some() || bound.mutability.is_some() || bound.subpat.is_some() {
            return None;
        }
        let bound_name = bound.ident.to_string();
        if self.env.contains_key(&bound_name) || bound_name.starts_with("hopper_") || bound_name == loop_name {
            return None;
        }
        let Expr::MethodCall(filter) = let_.expr.as_ref() else { return None };
        if filter.method != "filter" || filter.turbofish.is_some() || filter.args.len() != 1 {
            return None;
        }
        let Expr::MethodCall(get) = filter.receiver.as_ref() else { return None };
        if get.method != "get_mut"
            || get.turbofish.is_some()
            || get.args.len() != 1
            || !matches!(get.args.first()?,Expr::Path(p) if p.path.is_ident(&binding.ident))
        {
            return None;
        }
        let map = self.expr(&get.receiver, None)?;
        let A::Map(k, val) = map.k else { return None };
        if *k != *key || !self.env.values().any(|b| b.mutable && b.code == map.code) {
            return None;
        }
        let A::Named(record) = val.as_ref() else { return None };
        let Shape::Record(layout) = self.r.schemas.get(record)?.shape.clone() else { return None };
        // Clone a real, derived, non-Drop value because Blood BTreeMap has
        // no mutable entry view. Reinsert only when the predicate succeeds.
        let Expr::Closure(pred) = filter.args.first()? else { return None };
        if !readonly_closure(&pred.body)
            || pred.inputs.len() != 1
            || pred.capture.is_some()
            || pred.asyncness.is_some()
            || pred.constness.is_some()
            || pred.movability.is_some()
            || pred.lifetimes.is_some()
            || !matches!(pred.output, ReturnType::Default)
        {
            return None;
        }
        let Pat::Ident(p) = pred.inputs.first()? else { return None };
        if p.by_ref.is_some() || p.mutability.is_some() || p.subpat.is_some() {
            return None;
        }
        let predname = p.ident.to_string();
        if self.env.contains_key(&predname) || predname.starts_with("hopper_") || predname == loop_name {
            return None;
        }
        let [Stmt::Expr(Expr::Assign(assignment), Some(_)), Stmt::Expr(Expr::MethodCall(push), Some(_))] =
            cond.then_branch.stmts.as_slice()
        else {
            return None;
        };
        let Expr::Field(f) = assignment.left.as_ref() else { return None };
        if !matches!(f.base.as_ref(),Expr::Path(p) if p.path.is_ident(&bound.ident)) {
            return None;
        }
        let Member::Named(field) = &f.member else { return None };
        let field_kind = layout.get(&field.to_string())?.clone();
        if !self.r.copy(&field_kind) {
            return None;
        }
        // RHS must be a literal copy field value; this avoids reordered
        // effects or hidden aliases in the explicit reinsert boundary.
        if !matches!(assignment.right.as_ref(), Expr::Lit(_)) {
            return None;
        }
        if push.method != "push"
            || push.turbofish.is_some()
            || push.args.len() != 1
            || !matches!(push.args.first()?,Expr::Unary(u) if matches!(u.op,UnOp::Deref(_))&&matches!(u.expr.as_ref(),Expr::Path(p) if p.path.is_ident(&binding.ident)))
        {
            return None;
        }
        let output = self.expr(&push.receiver, None)?;
        if output.k != A::Vec(key.clone()) || !self.env.values().any(|b| b.mutable && b.code == output.code) {
            return None;
        }
        let id = self.serial;
        self.serial += 1;
        let kcode = format!("hopper_entry_key_{id}");
        let vcode = format!("hopper_entry_value_{id}");
        let old = self.env.clone();
        self.env.insert(loop_name, Binding { k: *key.clone(), owned: false, mutable: false, code: kcode.clone() });
        self.env.insert(predname, Binding { k: *val.clone(), owned: false, mutable: false, code: vcode.clone() });
        let condition = self.read(&pred.body, &A::Bool)?.code;
        self.env = old.clone();
        let rhs = self.read(&assignment.right, &field_kind)?.code;
        self.env = old;
        let map = map.code;
        let out = output.code;
        Some(V::new(
            format!(
                "for {kcode} in {}{{if {map}.get_cloned({kcode}) is .Some({vcode}){{if {condition}{{{vcode}.{field}={rhs};{map}.insert({kcode}.clone(),move {vcode});{out}.push({kcode}.clone())}}}}}}",
                list.code
            ),
            A::Unit,
        ))
    }
    fn expr(&mut self, e: &Expr, expected: Option<&A>) -> Option<V> {
        match e {
            Expr::ForLoop(loop_) => self.filtered_map_loop(loop_),
            Expr::Tuple(t) if t.elems.len() >= 2 => {
                let kinds = match expected {
                    Some(A::Tuple(xs)) if xs.len() == t.elems.len() => Some(xs),
                    None => None,
                    _ => return None,
                };
                let mut vals = vec![];
                for (i, e) in t.elems.iter().enumerate() {
                    vals.push(self.expr(e, kinds.map(|xs| &xs[i]))?)
                }
                let k = A::Tuple(vals.iter().map(|v| v.k.clone()).collect());
                Some(V {
                    code: format!("({})", vals.iter().map(|v| v.code.clone()).collect::<Vec<_>>().join(", ")),
                    k,
                    owned: vals.iter().all(|v| v.owned || self.r.copy(&v.k)),
                })
            }
            Expr::Path(p) => self.path(p, expected),
            Expr::Lit(l) => self.literal(&l.lit, expected),
            Expr::Paren(p) => self.expr(&p.expr, expected).map(|mut v| {
                v.code = format!("({})", v.code);
                v
            }),
            Expr::Group(p) => self.expr(&p.expr, expected),
            Expr::Reference(r) if r.mutability.is_none() => self.expr(&r.expr, expected).map(|mut v| {
                v.owned = false;
                v
            }),
            Expr::Field(f) => {
                if self.f.owner.as_ref() == self.r.context_owner.as_ref()
                    && self.r.context_owner.is_some()
                    && matches!(f.base.as_ref(),Expr::Path(p) if p.path.is_ident("self"))
                {
                    let Member::Named(n) = &f.member else { return None };
                    let k = self.r.context_fields.get(&n.to_string())?.clone();
                    return Some(V { code: format!("hopper_field_{n}"), owned: self.r.copy(&k), k });
                }
                let v = self.expr(&f.base, None)?;
                let v = self.autoderef(v);
                let A::Named(n) = &v.k else { return None };
                let Shape::Record(fields) = &self.r.schemas.get(n)?.shape else { return None };
                let Member::Named(n) = &f.member else { return None };
                let k = fields.get(&n.to_string())?.clone();
                Some(V { code: format!("{}.{}", v.code, n), owned: v.owned || self.r.copy(&k), k })
            }
            Expr::Unary(u) => match u.op {
                UnOp::Not(_) => Some(V::new(format!("!({})", self.read(&u.expr, &A::Bool)?.code), A::Bool)),
                UnOp::Deref(_) => {
                    let mut v = self.expr(&u.expr, None)?;
                    if let A::Boxed(k) = v.k {
                        v.k = *k;
                        v.code = format!("{}.view()", v.code)
                    } else if v.owned
                        && !matches!(u.expr.as_ref(),Expr::Path(p) if p.path.segments.len()==1&&self.env.get(&p.path.segments[0].ident.to_string()).is_some_and(|b|!b.owned))
                    {
                        return None;
                    }
                    v.owned = self.r.copy(&v.k);
                    Some(v)
                }
                _ => None,
            },
            Expr::Binary(b) => {
                let op = match b.op {
                    BinOp::And(_) => "&&",
                    BinOp::Or(_) => "||",
                    BinOp::Eq(_) => "==",
                    BinOp::Ne(_) => "!=",
                    BinOp::Lt(_) => "<",
                    BinOp::Le(_) => "<=",
                    BinOp::Gt(_) => ">",
                    BinOp::Ge(_) => ">=",
                    _ => return None,
                };
                let (l, r) = if op == "&&" || op == "||" {
                    (self.read(&b.left, &A::Bool)?, self.read(&b.right, &A::Bool)?)
                } else {
                    let l = self.expr(&b.left, None)?;
                    let r = self.read(&b.right, &l.k)?;
                    if !l.k.scalar() {
                        if ["==", "!="].contains(&op) {
                            if !matches!(&l.k,A::Named(n) if self.r.schemas.get(n).is_some_and(|s|s.eq)) {
                                return None;
                            }
                        } else {
                            self.r.require_ord(&l.k, &mut BTreeSet::new())?;
                        }
                    }
                    (l, r)
                };
                Some(V::new(format!("({} {op} {})", l.code, r.code), A::Bool))
            }
            Expr::MethodCall(m) => {
                if m.turbofish.is_some() {
                    return None;
                }
                if m.method == "any" && m.args.len() == 1 {
                    if let Expr::MethodCall(it) = m.receiver.as_ref() {
                        if it.method == "iter" && it.turbofish.is_none() && it.args.is_empty() {
                            let receiver = self.expr(&it.receiver, None)?;
                            let A::Map(key, value) = receiver.k else { return None };
                            let closure = match m.args.first()? {
                                Expr::Closure(c) => c.clone(),
                                Expr::Path(p) if p.path.segments.len() == 1 => {
                                    self.closures.get(&p.path.segments[0].ident.to_string())?.clone()
                                }
                                _ => return None,
                            };
                            if !readonly_closure(&closure.body)
                                || closure.capture.is_some()
                                || closure.asyncness.is_some()
                                || closure.constness.is_some()
                                || closure.movability.is_some()
                                || closure.lifetimes.is_some()
                                || closure.inputs.len() != 1
                                || !matches!(closure.output, ReturnType::Default)
                            {
                                return None;
                            }
                            let p = match closure.inputs.first()? {
                                Pat::Type(typed) => {
                                    let t = self.r.kind(&self.f.module, &typed.ty, self.f.owner.as_deref())?;
                                    if t != A::Tuple(vec![*key.clone(), *value.clone()]) {
                                        return None;
                                    }
                                    let Pat::Tuple(p) = typed.pat.as_ref() else { return None };
                                    p
                                }
                                Pat::Tuple(p) if self.r.mutable_mode => p,
                                _ => return None,
                            };
                            if p.elems.len() != 2 {
                                return None;
                            }
                            let mut ns = vec![];
                            for p in &p.elems {
                                let Pat::Ident(p) = p else { return None };
                                let n = p.ident.to_string();
                                if self.env.contains_key(&n)
                                    || n.starts_with("hopper_")
                                    || p.by_ref.is_some()
                                    || p.mutability.is_some()
                                    || p.subpat.is_some()
                                {
                                    return None;
                                }
                                ns.push(n)
                            }
                            if ns[0] == ns[1] {
                                return None;
                            }
                            let serial = self.serial;
                            self.serial += 1;
                            let keycode = format!("hopper_iter_key_{serial}");
                            let valcode = format!("hopper_iter_value_{serial}");
                            let found = format!("hopper_iter_found_{serial}");
                            let save = self.env.clone();
                            self.env
                                .insert(ns[0].clone(), Binding { k: *key, owned: false, mutable: false, code: keycode.clone() });
                            self.env.insert(
                                ns[1].clone(),
                                Binding { k: *value, owned: false, mutable: false, code: valcode.clone() },
                            );
                            let pred = self.read(&closure.body, &A::Bool)?.code;
                            self.env = save;
                            let map = receiver.code;
                            return Some(V::new(
                                format!(
                                    "({{let {found}=false;for {keycode} in {map}.keys_cloned(){{if {map}.get_view({keycode}) is .Some({valcode}){{if {pred}{{{found}=true;break}}}}}};{found}}})"
                                ),
                                A::Bool,
                            ));
                        }
                    }
                }

                if m.method == "is_ok" && m.args.is_empty() {
                    if let Expr::MethodCall(p) = m.receiver.as_ref() {
                        if p.method == "parse" && p.args.is_empty() {
                            let g = p.turbofish.as_ref()?;
                            if g.args.len() != 1 {
                                return None;
                            }
                            let GenericArgument::Type(Type::Path(t)) = g.args.first()? else { return None };
                            let bits = if t.path.is_ident("i8") {
                                8
                            } else if t.path.is_ident("i16") {
                                16
                            } else if t.path.is_ident("i32") {
                                32
                            } else {
                                return None;
                            };
                            let text = self.read(&p.receiver, &A::Text)?;
                            let helper = r#"priv fn hopper_signed_decimal_fits(s:str,positive:u64,negative:u64)->bool {
    if s.is_empty(){return false}
    let sign=s.starts_with("-")
    let start=if sign||s.starts_with("+"){1u64}else{0u64}
    if start==s.len(){return false}
    let limit=if sign{negative}else{positive}
    let n=0u64
    for (i,c) in s.char_indices(){
        if i<start{continue}
        if c<48u32||c>57u32{return false}
        let d=(c-48u32).to_u64()
        if n>(limit-d)/10u64{return false}
        n=n*10u64+d
    }
    true
}"#;
                            self.r.helpers.insert("signed_decimal_fits".into(), helper.into());
                            let limit = 1u64 << (bits - 1);
                            return Some(V::new(
                                format!("hopper_signed_decimal_fits({},{}u64,{}u64)", text.code, limit - 1, limit),
                                A::Bool,
                            ));
                        }
                    }
                }

                if self.f.owner.as_ref() == self.r.context_owner.as_ref()
                    && self.r.context_owner.is_some()
                    && matches!(m.receiver.as_ref(),Expr::Path(p) if p.path.is_ident("self"))
                {
                    let own = self.f.owner.as_ref()?;
                    let (module, fields) = self.r.context_methods.get(&m.method.to_string())?.clone();
                    let key = self.r.fn_load(&module, Some(own), &m.method.to_string())?;
                    let def = self.r.functions.get(&key)?.clone();
                    if def.params.len() != m.args.len() + fields.len() {
                        return None;
                    }
                    let mut vals = vec![];
                    for n in &fields {
                        let binding = self.env.get(&format!("hopper_field_{n}"))?;
                        vals.push(V { code: binding.code.clone(), k: binding.k.clone(), owned: self.r.copy(&binding.k) })
                    }
                    for (a, p) in m.args.iter().zip(def.params.iter().skip(fields.len())) {
                        vals.push(self.read(a, &p.k)?)
                    }
                    return self.call(key, vals);
                }
                let v = self.expr(&m.receiver, None)?;
                let method = m.method.to_string();
                if method == "clone" && matches!(v.k, A::Boxed(_)) {
                    return None;
                }
                let v = self.autoderef(v);
                match (method.as_str(), &v.k, m.args.len()) {
                    ("clone", _, 0) => {
                        return Some(V::new(
                            format!("{}.{}()", v.code, if v.code.contains(".view()") { "to_owned" } else { "clone" }),
                            v.k,
                        ));
                    }
                    ("into", &A::Text, 0) => {
                        return Some(if v.owned { v } else { V::new(format!("{}.clone()", v.code), A::Text) });
                    }
                    ("to_string", &A::Text, 0) => return Some(V::new(format!("{}.clone()", v.code), A::Text)),
                    ("starts_with" | "ends_with" | "contains", &A::Text, 1) => {
                        let a = self.read(m.args.first()?, &A::Text)?;
                        return Some(V::new(format!("{}.{method}({})", v.code, a.code), A::Bool));
                    }
                    ("is_empty", &A::Text, 0) => return Some(V::new(format!("{}.is_empty()", v.code), A::Bool)),
                    ("contains", A::Set(k), 1) => {
                        let a = self.read(m.args.first()?, k)?;
                        return Some(V::new(format!("{}.contains({})", v.code, a.code), A::Bool));
                    }
                    ("insert", A::Map(key, val), 2) if self.r.mutable_mode => {
                        if !self.env.values().any(|b| b.mutable && b.code == v.code) {
                            return None;
                        }
                        let k = self.read(&m.args[0], key)?;
                        let value = self.read(&m.args[1], val)?;
                        if !value.owned && !self.r.copy(val) {
                            return None;
                        }
                        let key = if self.r.copy(key) || k.owned { k.code } else { format!("{}.clone()", k.code) };
                        let move_prefix =
                            if !self.r.copy(val) && value.code.bytes().all(|b| b.is_ascii_alphanumeric() || b == b'_') {
                                "move "
                            } else {
                                ""
                            };
                        return Some(V::new(format!("{}.insert({key},{move_prefix}{})", v.code, value.code), A::Unit));
                    }
                    ("extend", A::Set(key), 1) if self.r.mutable_mode => {
                        if !self.env.values().any(|b| b.mutable && b.code == v.code) {
                            return None;
                        }
                        let other = self.read(m.args.first()?, &A::Set(key.clone()))?;
                        let name = format!("hopper_extend_{}", self.serial);
                        self.serial += 1;
                        return Some(V::new(
                            format!("{{for {name} in {}.to_vec_cloned(){{{}.insert({name}.clone())}}}}", other.code, v.code),
                            A::Unit,
                        ));
                    }
                    ("push", A::Vec(k), 1) if self.r.mutable_mode => {
                        if !self.env.values().any(|b| b.mutable && b.code == v.code) {
                            return None;
                        }
                        let item = self.read(m.args.first()?, k)?;
                        let code = if item.owned || self.r.copy(k) {
                            item.code
                        } else if **k == A::Text {
                            format!("{}.clone()", item.code)
                        } else {
                            return None;
                        };
                        return Some(V::new(format!("{}.push({code})", v.code), A::Unit));
                    }
                    ("join", A::Vec(k), 1) if **k == A::Text => {
                        let sep = self.read(m.args.first()?, &A::Text)?;
                        return Some(V::new(format!("std.text.join({},{})", v.code, sep.code), A::Text));
                    }
                    _ => {}
                }
                let A::Named(n) = &v.k else { return None };
                let module = self.r.schemas.get(n)?.module.clone();
                let key = self.r.fn_load(&module, Some(n), &method)?;
                let def = self.r.functions.get(&key)?.clone();
                if def.params.first()?.n != "self" || def.params.len() != m.args.len() + 1 {
                    return None;
                }
                let mut vals = vec![v];
                for (arg, p) in m.args.iter().zip(def.params.iter().skip(1)) {
                    vals.push(self.read(arg, &p.k)?)
                }
                self.call(key, vals)
            }
            Expr::Call(c) => {
                let Expr::Path(p) = c.func.as_ref() else { return None };
                let s = &p.path.segments;
                if s.iter().any(|s| !s.arguments.is_none()) {
                    return None;
                }
                if self.r.mutable_mode && s.len() == 2 && s[0].ident == "Vec" && s[1].ident == "new" && c.args.is_empty() {
                    self.r.unshadowed(&self.f.module, "Vec")?;
                    let k = if let Some(A::Vec(k)) = expected {
                        k.clone()
                    } else if let A::Vec(k) = &self.f.ret {
                        k.clone()
                    } else {
                        return None;
                    };
                    return Some(V::new(format!("[]"), A::Vec(k)));
                }
                if s.len() == 2 && s[0].ident == "String" && s[1].ident == "new" && c.args.is_empty() {
                    self.r.unshadowed(&self.f.module, "String")?;
                    return Some(V::new("\"\"", A::Text));
                }
                if s.len() == 1 && c.args.len() == 1 {
                    if self.r.mutable_mode {
                        if let Some(helper) = name_shapes::emit(self.r, &self.f.module, &s[0].ident.to_string()) {
                            let a = self.read(c.args.first()?, &A::Text)?;
                            return Some(V::new(format!("{helper}({})", a.code), A::Text));
                        }
                    }
                    let variant = s[0].ident.to_string();
                    let k = match (variant.as_str(), expected) {
                        ("Ok", Some(A::Result(a, _))) => Some((a.as_ref(), "Result")),
                        ("Err", Some(A::Result(_, b))) => Some((b.as_ref(), "Result")),
                        ("Some", Some(A::Option(a))) => Some((a.as_ref(), "Option")),
                        _ => None,
                    };
                    if let Some((k, prelude)) = k {
                        self.r.unshadowed(&self.f.module, prelude)?;
                        self.r.unshadowed(&self.f.module, &variant)?;
                        let v = self.read(c.args.first()?, k)?;
                        if !v.owned && !self.r.copy(k) {
                            return None;
                        }
                        return Some(V::new(format!(".{variant}({})", v.code), expected?.clone()));
                    }
                    if let Some(A::Result(_, err)) = expected {
                        if **err == A::Text && self.r.error_helper(&self.f.module, &variant).is_some() {
                            let v = self.read(c.args.first()?, &A::Text)?;
                            return Some(V::new(
                                format!(".Err({})", if v.owned { v.code } else { format!("{}.clone()", v.code) }),
                                expected?.clone(),
                            ));
                        }
                    }
                }
                if let Some((o, n, ks)) = self.variant(&p.path, expected) {
                    if ks.len() != c.args.len() {
                        return None;
                    }
                    let args =
                        c.args.iter().zip(ks.iter()).map(|(a, k)| self.read(a, k).map(|v| v.code)).collect::<Option<Vec<_>>>()?;
                    return Some(V::new(format!("{o}.{n}({})", args.join(", ")), A::Named(o)));
                }
                let key = if s.len() == 2 {
                    let own = if s[0].ident == "Self" { self.f.owner.clone()? } else { s[0].ident.to_string() };
                    self.r.schema(&self.f.module, &own)?;
                    let module = self.r.schemas.get(&own)?.module.clone();
                    self.r.fn_load(&module, Some(&own), &s[1].ident.to_string())?
                } else if s.len() == 1 {
                    {
                        let n = s[0].ident.to_string();
                        let (module, _) = self.r.resolve(&self.f.module, &n, 0)?;
                        self.r.fn_load(&module, None, &n)?
                    }
                } else {
                    return None;
                };
                let def = self.r.functions.get(&key)?.clone();
                if def.params.len() != c.args.len() {
                    return None;
                }
                let vals = c.args.iter().zip(&def.params).map(|(a, p)| self.read(a, &p.k)).collect::<Option<Vec<_>>>()?;
                self.call(key, vals)
            }
            Expr::Struct(s) => {
                if s.qself.is_some() || s.path.segments.len() != 1 {
                    return None;
                }
                let n = if s.path.is_ident("Self") { self.f.owner.clone()? } else { s.path.segments[0].ident.to_string() };
                self.r.schema(&self.f.module, &n)?;
                let Shape::Record(fields) = self.r.schemas.get(&n)?.shape.clone() else { return None };
                let mut found = BTreeSet::new();
                let mut out = vec![];
                for f in &s.fields {
                    let Member::Named(name) = &f.member else { return None };
                    let name = name.to_string();
                    if !found.insert(name.clone()) {
                        return None;
                    };
                    let k = fields.get(&name)?;
                    let v = self.read(&f.expr, k)?;
                    if !v.owned && !self.r.copy(k) {
                        return None;
                    };
                    out.push(format!("{name}: {}", v.code))
                }
                if let Some(rest) = &s.rest {
                    let v = self.read(rest, &A::Named(n.clone()))?;
                    if !v.owned {
                        return None;
                    };
                    out.push(format!("..{}", v.code))
                } else if fields.len() != found.len() {
                    return None;
                }
                Some(V::new(format!("{n} {{ {} }}", out.join(", ")), A::Named(n)))
            }
            Expr::If(i) => {
                let before = self.env.clone();
                let cond = self.condition(&i.cond)?;
                let k = if let Some(k) = expected {
                    k.clone()
                } else if self.r.context_owner.is_some() {
                    let (_, e) = i.else_branch.as_ref()?;
                    if let Expr::Block(b) = e.as_ref() {
                        let [Stmt::Expr(x, None)] = b.block.stmts.as_slice() else { return None };
                        self.expr(x, None)?.k
                    } else {
                        self.expr(e, None)?.k
                    }
                } else {
                    return None;
                };
                let then = self.block(&i.then_branch, &k)?;
                self.env = before;
                let other = if let Some((_, e)) = &i.else_branch {
                    let v = self.read(e, &k)?;
                    format!(
                        " else {}",
                        if matches!(e.as_ref(), Expr::Block(_) | Expr::If(_)) { v.code } else { format!("{{ {} }}", v.code) }
                    )
                } else {
                    if k != A::Unit {
                        return None;
                    };
                    String::new()
                };
                Some(V::new(format!("if {cond} {then}{other}"), k))
            }
            Expr::Block(b) => {
                let k = expected?.clone();
                Some(V::new(self.block(&b.block, &k)?, k))
            }
            Expr::Match(m) => {
                let v = self.expr(&m.expr, None)?;
                let v = self.autoderef(v);
                if v.owned && !self.r.copy(&v.k) {
                    return None;
                }
                let k = expected?.clone();
                let mut arms = vec![];
                for a in &m.arms {
                    if !a.attrs.is_empty() {
                        return None;
                    }
                    let save = self.env.clone();
                    let pat = self.pattern(&a.pat, &v.k)?;
                    let guard = if let Some((_, g)) = &a.guard { format!(" if {}", self.condition(g)?) } else { String::new() };
                    let body = self.read(&a.body, &k)?.code;
                    self.env = save;
                    arms.push(format!("{pat}{guard} => {body}"));
                }
                Some(V::new(format!("match {} {{ {} }}", v.code, arms.join(", ")), k))
            }
            Expr::Try(t) => {
                if let Expr::MethodCall(collect) = t.expr.as_ref() {
                    if collect.method == "collect" && collect.args.is_empty() {
                        let Expr::MethodCall(map) = collect.receiver.as_ref() else { return None };
                        if map.method != "map" || map.turbofish.is_some() || map.args.len() != 1 {
                            return None;
                        }
                        let Expr::MethodCall(iter) = map.receiver.as_ref() else { return None };
                        if iter.method != "iter" || iter.turbofish.is_some() || !iter.args.is_empty() {
                            return None;
                        }
                        let v = self.expr(&iter.receiver, None)?;
                        let (A::Slice(item) | A::Vec(item)) = v.k else { return None };
                        let Expr::Closure(c) = map.args.first()? else { return None };
                        if !readonly_closure(&c.body)
                            || c.capture.is_some()
                            || c.asyncness.is_some()
                            || c.constness.is_some()
                            || c.movability.is_some()
                            || c.lifetimes.is_some()
                            || c.inputs.len() != 1
                            || !matches!(c.output, ReturnType::Default)
                        {
                            return None;
                        }
                        let Pat::Ident(p) = c.inputs.first()? else { return None };
                        let n = p.ident.to_string();
                        if p.by_ref.is_some()
                            || p.mutability.is_some()
                            || p.subpat.is_some()
                            || n.starts_with("hopper_")
                            || self.env.contains_key(&n)
                        {
                            return None;
                        }
                        let generic = collect.turbofish.as_ref()?;
                        if generic.args.len() != 1 {
                            return None;
                        }
                        let GenericArgument::Type(Type::Path(result)) = generic.args.first()? else { return None };
                        if result.path.segments.len() != 1 {
                            return None;
                        }
                        let seg = &result.path.segments[0];
                        let PathArguments::AngleBracketed(a) = &seg.arguments else { return None };
                        if a.args.len() != 1 {
                            return None;
                        }
                        let GenericArgument::Type(Type::Path(vec)) = a.args.first()? else { return None };
                        if vec.path.segments.len() != 1 {
                            return None;
                        }
                        let vseg = &vec.path.segments[0];
                        let PathArguments::AngleBracketed(vargs) = &vseg.arguments else { return None };
                        if vargs.args.len() != 1 || !matches!(vargs.args.first()?, GenericArgument::Type(Type::Infer(_))) {
                            return None;
                        }
                        let rid = &seg.ident;
                        let vid = &vseg.ident;
                        let concrete: Type = parse_quote!(#rid<#vid<String>>);
                        if self.r.kind(&self.f.module, &concrete, self.f.owner.as_deref())?
                            != A::Result(Box::new(A::Vec(Box::new(A::Text))), Box::new(A::Text))
                        {
                            return None;
                        }
                        let A::Result(_, err) = &self.f.ret else { return None };
                        if **err != A::Text {
                            return None;
                        }
                        let serial = self.serial;
                        self.serial += 1;
                        let name = format!("hopper_map_item_{serial}");
                        let out = format!("hopper_map_out_{serial}");
                        let save = self.env.clone();
                        self.env.insert(n, Binding { k: *item, owned: false, mutable: false, code: name.clone() });
                        let body = self.read(&c.body, &A::Result(Box::new(A::Text), Box::new(A::Text)))?;
                        self.env = save;
                        if !body.owned {
                            return None;
                        }
                        return Some(V::new(
                            format!("({{let {out}:Vec<str>=[];for {name} in {}{{{out}.push(({})?)}};{out}}})", v.code, body.code),
                            A::Vec(Box::new(A::Text)),
                        ));
                    }
                }
                let v = self.expr(&t.expr, None)?;
                if !v.owned {
                    return None;
                }
                let A::Result(ok, err) = v.k else { return None };
                let A::Result(_, outer) = &self.f.ret else { return None };
                if err != *outer {
                    return None;
                };
                Some(V::new(format!("({})?", v.code), *ok))
            }
            Expr::Macro(m) => self.mac(&m.mac, expected),
            Expr::Return(r) => {
                let k = self.f.ret.clone();
                let v = self.read(r.expr.as_ref()?, &k)?;
                Some(V::new(format!("return {}", v.code), expected.cloned().unwrap_or(A::Unit)))
            }
            Expr::Assign(a) => {
                let root = match a.left.as_ref() {
                    Expr::Path(p) if p.path.segments.len() == 1 => p.path.segments[0].ident.to_string(),
                    Expr::Field(f) => match f.base.as_ref() {
                        Expr::Path(p) if p.path.segments.len() == 1 => p.path.segments[0].ident.to_string(),
                        _ => return None,
                    },
                    _ => return None,
                };
                if !self.env.get(&root)?.mutable {
                    return None;
                }
                let l = self.expr(&a.left, None)?;
                let v = self.read(&a.right, &l.k)?;
                if !v.owned && !self.r.copy(&v.k) {
                    return None;
                }
                Some(V::new(format!("{} = {}", l.code, v.code), A::Unit))
            }
            _ => None,
        }
    }
    fn pattern(&mut self, p: &Pat, k: &A) -> Option<String> {
        match p {
            Pat::Tuple(p) => {
                let A::Tuple(ks) = k else { return None };
                if p.elems.len() != ks.len() {
                    return None;
                }
                Some(format!(
                    "({})",
                    p.elems.iter().zip(ks).map(|(p, k)| self.pattern(p, k)).collect::<Option<Vec<_>>>()?.join(", ")
                ))
            }
            Pat::Lit(l) => {
                let v = self.literal(&l.lit, Some(k))?;
                (v.k == *k).then_some(v.code)
            }
            Pat::Wild(_) => Some("_".into()),
            Pat::Ident(i) if i.mutability.is_none() && i.by_ref.is_none() && i.subpat.is_none() => {
                let n = i.ident.to_string();
                if n.starts_with("hopper_") {
                    return None;
                }
                if let Some((o, n, ks)) = self.variant(&parse_quote!(#i), Some(k)) {
                    if ks.is_empty() {
                        return Some(format!("{o}.{n}"));
                    }
                    return None;
                }
                // Uppercase unqualified names must be a resolved unit variant.
                if n.as_bytes().first()?.is_ascii_uppercase() {
                    return None;
                }
                if self.env.contains_key(&n) {
                    return None;
                }
                self.env.insert(n.clone(), Binding { k: k.clone(), owned: false, mutable: false, code: var(&n) });
                Some(var(&n))
            }
            Pat::Path(p) => {
                let (o, n, ks) = self.variant(&p.path, Some(k))?;
                if !ks.is_empty() || *k != A::Named(o.clone()) {
                    return None;
                };
                Some(format!("{o}.{n}"))
            }
            Pat::TupleStruct(p) => {
                let (o, n, ks) = self.variant(&p.path, Some(k))?;
                if *k != A::Named(o.clone()) {
                    return None;
                }
                if p.elems.len() == 1 && matches!(p.elems.first()?, Pat::Rest(_)) {
                    return Some(format!("{o}.{n}({})", vec!["_"; ks.len()].join(", ")));
                }
                if ks.len() != p.elems.len() {
                    return None;
                }
                let ps = p.elems.iter().zip(&ks).map(|(p, k)| self.pattern(p, k)).collect::<Option<Vec<_>>>()?;
                Some(format!("{o}.{n}({})", ps.join(", ")))
            }
            Pat::Or(o) => {
                let before = self.env.clone();
                let mut ps = vec![];
                let mut after: Option<BTreeMap<String, Binding>> = None;
                for p in &o.cases {
                    self.env = before.clone();
                    ps.push(self.pattern(p, k)?);
                    if let Some(a) = &after {
                        if a.len() != self.env.len()
                            || a.iter().any(|(n, b)| self.env.get(n).is_none_or(|x| x.k != b.k || x.code != b.code))
                        {
                            return None;
                        }
                    } else {
                        after = Some(self.env.clone())
                    }
                }
                self.env = after?;
                Some(ps.join(" | "))
            }
            _ => None,
        }
    }
    fn mac(&mut self, m: &Macro, expected: Option<&A>) -> Option<V> {
        if m.path.is_ident("format") {
            let a = Punctuated::<Expr, Token![,]>::parse_terminated.parse2(m.tokens.clone()).ok()?;
            let Expr::Lit(l) = a.first()? else { return None };
            let Lit::Str(s) = &l.lit else { return None };
            let mut it = s.value().chars().collect::<Vec<_>>().into_iter().peekable();
            let mut out = String::from("\"");
            let mut pos = 1;
            while let Some(c) = it.next() {
                if c == '{' {
                    if it.peek() == Some(&'{') {
                        it.next();
                        out.push('{');
                        continue;
                    }
                    let mut key = String::new();
                    loop {
                        let c = it.next()?;
                        if c == '}' {
                            break;
                        }
                        key.push(c)
                    }
                    let v = if key.is_empty() {
                        let a = a.iter().nth(pos)?;
                        pos += 1;
                        self.expr(a, None)?
                    } else {
                        if key.is_empty() || !key.bytes().all(|c| c.is_ascii_alphanumeric() || c == b'_') {
                            return None;
                        }
                        let p: syn::Ident = syn::parse_str(&key).ok()?;
                        let e: Expr = parse_quote!(#p);
                        self.expr(&e, None)?
                    };
                    if !v.k.scalar() {
                        return None;
                    }
                    out.push_str(&format!("${{{}}}", v.code));
                } else if c == '}' {
                    if it.next() != Some('}') {
                        return None;
                    }
                    out.push('}')
                } else {
                    let b = bstr(&c.to_string());
                    out.push_str(&b[1..b.len() - 1])
                }
            }
            if pos != a.len() {
                return None;
            }
            out.push('"');
            return Some(V::new(out, A::Text));
        }
        if m.path.is_ident("matches") {
            let parse = |p: syn::parse::ParseStream| -> syn::Result<(Expr, Pat, Option<Expr>)> {
                let e = p.parse::<Expr>()?;
                p.parse::<Token![,]>()?;
                let pat = Pat::parse_multi_with_leading_vert(p)?;
                let g = if p.peek(Token![if]) {
                    p.parse::<Token![if]>()?;
                    Some(p.parse::<Expr>()?)
                } else {
                    None
                };
                if p.peek(Token![,]) {
                    p.parse::<Token![,]>()?;
                }
                if !p.is_empty() {
                    return Err(p.error("trailing tokens"));
                }
                Ok((e, pat, g))
            };
            let (e, p, g) = parse.parse2(m.tokens.clone()).ok()?;
            let v = self.expr(&e, None)?;
            let v = self.autoderef(v);
            let save = self.env.clone();
            let p = self.pattern(&p, &v.k)?;
            let guard = if let Some(g) = g { format!(" if {}", self.condition(&g)?) } else { String::new() };
            self.env = save;
            return Some(V::new(format!("(match {} {{ {p}{guard} => true, _ => false }})", v.code), A::Bool));
        }
        let _ = expected;
        None
    }
    fn block(&mut self, b: &Block, expected: &A) -> Option<String> {
        let save = self.env.clone();
        let old_closures = self.closures.clone();
        let mut out = vec![];
        for (i, s) in b.stmts.iter().enumerate() {
            let last = i + 1 == b.stmts.len();
            match s {
                Stmt::Local(l) => {
                    if !l.attrs.is_empty() {
                        return None;
                    };
                    let init = l.init.as_ref()?;
                    if let Pat::Ident(p) = &l.pat {
                        if p.by_ref.is_some() || p.subpat.is_some() || init.diverge.is_some() {
                            return None;
                        }
                        let n = p.ident.to_string();
                        if n.starts_with("hopper_") {
                            return None;
                        }
                        if let Expr::Closure(c) = init.expr.as_ref() {
                            // Only immediate tail consumption (no intervening
                            // mutation/shadowing of borrowed captures).
                            if i + 2 != b.stmts.len()
                                || p.mutability.is_some()
                                || self.env.contains_key(&n)
                                || self.closures.contains_key(&n)
                            {
                                return None;
                            }
                            self.closures.insert(n, c.clone());
                            continue;
                        }
                        let mut code = var(&n);
                        if self.env.contains_key(&n) {
                            code = format!("hopper_shadow_{}", n);
                            if self.env.values().any(|b| b.code == code) {
                                return None;
                            }
                        }
                        let v = self.expr(&init.expr, None).or_else(|| self.expr(&init.expr, Some(&A::Text))).or_else(||{
                            if matches!(init.expr.as_ref(),Expr::Match(m) if m.arms.iter().all(|a|matches!(a.body.as_ref(),Expr::Lit(l) if matches!(&l.lit,Lit::Int(n) if n.suffix().is_empty()))||matches!(a.body.as_ref(),Expr::Return(_)))) {
                                self.expr(&init.expr,Some(&A::I32))
                            }else{None}
                        }).or_else(||if self.r.context_owner.is_some(){self.expr(&init.expr,Some(&A::Bool))}else{None})?;
                        if !v.owned && !self.r.copy(&v.k) {
                            return None;
                        }
                        self.env.insert(
                            n.clone(),
                            Binding { k: v.k.clone(), owned: true, mutable: p.mutability.is_some(), code: code.clone() },
                        );
                        if v.code == "[]" && matches!(v.k, A::Vec(_)) {
                            out.push(format!("let {}:{} = []", code, v.k.blood()))
                        } else {
                            out.push(format!("let {} = {}", code, v.code));
                        }
                    } else if let Pat::Tuple(p) = &l.pat {
                        if init.diverge.is_some() {
                            return None;
                        }
                        let v = self.expr(&init.expr, None)?;
                        let A::Tuple(ks) = v.k else { return None };
                        if !v.owned || ks.len() != p.elems.len() {
                            return None;
                        }
                        let mut names = vec![];
                        let mut seen = BTreeSet::new();
                        for (pat, k) in p.elems.iter().zip(ks) {
                            let Pat::Ident(p) = pat else { return None };
                            if p.subpat.is_some() || p.by_ref.is_some() || p.mutability.is_some() {
                                return None;
                            }
                            let n = p.ident.to_string();
                            if !seen.insert(n.clone()) || n.starts_with("hopper_") {
                                return None;
                            }
                            let code = if self.env.contains_key(&n) { format!("hopper_shadow_{n}") } else { var(&n) };
                            if self.env.values().any(|b| b.code == code) {
                                return None;
                            }
                            self.env.insert(n, Binding { k, owned: true, mutable: false, code: code.clone() });
                            names.push(code)
                        }
                        out.push(format!("let ({}) = {}", names.join(", "), v.code));
                    } else {
                        let (_, diverge) = init.diverge.as_ref()?;
                        let v = self.expr(&init.expr, None)?;
                        let pre = self.env.clone();
                        if v.owned && !self.r.copy(&v.k) {
                            return None;
                        }
                        let p = self.pattern(&l.pat, &v.k)?;
                        let post = self.env.clone();
                        self.env = pre;
                        let e = self.read(diverge, &A::Unit)?;
                        self.env = post;
                        out.push(format!("let {p} = {} else {}", v.code, e.code));
                    }
                }
                Stmt::Expr(e, semi) => {
                    let k = if last && semi.is_none() { expected } else { &A::Unit };
                    let v = self.read(e, k).or_else(|| {
                        if self.r.mutable_mode && semi.is_some() && matches!(e, Expr::Try(_)) { self.expr(e, None) } else { None }
                    })?;
                    if last && semi.is_none() && k != &A::Unit && !v.owned && !self.r.copy(k) {
                        return None;
                    }
                    out.push(v.code)
                }
                _ => return None,
            }
        }
        if b.stmts.is_empty() && expected != &A::Unit {
            return None;
        }
        self.env = save;
        self.closures = old_closures;
        Some(format!("{{\n    {}\n}}", out.join("\n    ")))
    }
}
pub(super) fn emit(f: &Found, ns: &str) -> Option<(String, Vec<Evidence>)> {
    let (root, module) = f.source_context.as_ref()?;
    let (owner, name) = if f.kind == "method" && f.symbol.matches("::").count() == 1 {
        let (o, n) = f.symbol.split_once("::")?;
        (Some(o), n)
    } else if f.kind == "function" && !f.symbol.contains("::") {
        (None, f.symbol.as_str())
    } else {
        return None;
    };
    let record = owner.and_then(|o| f.local_structs.get(o)).is_some_and(|s| {
        s.generics.params.is_empty()
            && s.attrs.iter().any(|a| {
                a.path().is_ident("derive")
                    && a.parse_args_with(Punctuated::<syn::Path, Token![,]>::parse_terminated)
                        .ok()
                        .is_some_and(|ps| ps.iter().any(|p| p.is_ident("Clone")))
            })
    });
    let context = owner.is_some() && !record;
    if !record && !closed_expr_subset(f.body.as_ref()?) {
        return None;
    }
    let mutable_mode = context && matches!(f.sig.inputs.first(),Some(FnArg::Receiver(r)) if r.mutability.is_some());
    let (mut planned, _, _) = if context {
        receiver_graph_scan(f.body.as_ref()?, mutable_mode)?
    } else {
        (BTreeSet::new(), BTreeSet::new(), BTreeSet::new())
    };
    if context && (!matches!(f.sig.inputs.first(),Some(FnArg::Receiver(r)) if r.reference.is_some()&&r.colon_token.is_none())) {
        return None;
    }
    // Avoid repeatedly attempting primitive-only roots already owned by the
    // text/enum modules. Context-free helpers require a named aggregate input.
    if !record && planned.is_empty() && !f.sig.inputs.iter().any(|p|matches!(p,FnArg::Typed(t) if matches!(t.ty.as_ref(),Type::Reference(r) if matches!(r.elem.as_ref(),Type::Path(p) if p.path.segments.len()==1&&p.path.segments[0].ident.to_string().as_bytes().first().is_some_and(u8::is_ascii_uppercase))||matches!(r.elem.as_ref(),Type::Slice(t) if matches!(t.elem.as_ref(),Type::Path(p) if p.path.segments.len()==1&&p.path.segments[0].ident.to_string().as_bytes().first().is_some_and(u8::is_ascii_uppercase))))||matches!(t.ty.as_ref(),Type::Path(p) if p.path.segments.len()==1&&p.path.segments[0].ident.to_string().as_bytes().first().is_some_and(u8::is_ascii_uppercase)))){return None}
    let key = owner.map(|o| format!("{o}::{name}")).unwrap_or_else(|| format!("free::{name}"));
    let mut r = R {
        root: root.clone(),
        modules: BTreeMap::new(),
        schemas: BTreeMap::new(),
        busy: BTreeMap::new(),
        functions: BTreeMap::new(),
        rendered: BTreeMap::new(),
        rendering: BTreeSet::new(),
        root_fn: key.clone(),
        context_owner: if context { owner.map(str::to_string) } else { None },
        context_fields: BTreeMap::new(),
        context_methods: BTreeMap::new(),
        context_mutations: BTreeMap::new(),
        mutable_mode,
        evidence: BTreeMap::new(),
        helpers: BTreeMap::new(),
    };
    if let Some(owner) = owner {
        if record {
            r.schema(module, owner)?;
            if r.schemas.get(owner)?.module != *module || !matches!(r.schemas.get(owner)?.shape, Shape::Record(_)) {
                return None;
            }
        } else {
            let (path, item) = r.resolve(module, owner, 0)?;
            let Item::Struct(s) = item else { return None };
            if s.ident != owner
                || !s.attrs.iter().all(doc)
                || s.generics.where_clause.is_some()
                || !s.generics.params.iter().all(|p| matches!(p, GenericParam::Lifetime(_)))
            {
                return None;
            }
            planned = r.context_graph(module, &path, owner, name)?;
            let Fields::Named(fields) = &s.fields else { return None };
            for field in &fields.named {
                let n = field.ident.as_ref()?.to_string();
                if planned.contains(&n) {
                    if !field.attrs.iter().all(doc) || matches!(field.ty, Type::Reference(_)) {
                        return None;
                    }
                    let k = r.kind(&path, &field.ty, None)?;
                    if !r.copy(&k) && !matches!(k, A::Map(..) | A::Set(..)) {
                        return None;
                    }
                    r.context_fields.insert(n, k);
                }
            }
            if r.context_fields.keys().cloned().collect::<BTreeSet<_>>() != planned {
                return None;
            }
            let src = span_text(&r.module(&path)?.text, s.span());
            r.evidence.insert((path.clone(), owner.into()), Evidence { path, symbol: owner.into(), source: src });
        }
    }
    let k = r.fn_load(module, owner, name)?;
    let actual = r.functions.get(&k)?;
    if tokens(&actual.sig) != tokens(&f.sig) || tokens(&actual.body) != tokens(f.body.as_ref()?) {
        return None;
    }
    r.ensure(&key)?;
    if !r.busy.is_empty() || !r.rendering.is_empty() {
        return None;
    }
    let mut names = BTreeSet::new();
    if r.rendered.keys().any(|n| !names.insert(r.fname(n))) {
        return None;
    }
    let mut ev = vec![];
    let mut code = format!(
        "namespace {ns}\n\n// DRAFT only: closed aggregate {}; verify conversion boundaries, ownership and recursion.\n",
        f.symbol
    );
    for (n, s) in &r.schemas {
        code.push_str(&s.text);
        code.push('\n');
        ev.push(Evidence { path: s.module.clone(), symbol: n.clone(), source: s.src.clone() });
    }
    for (n, s) in &r.rendered {
        code.push_str(s);
        code.push('\n');
        let f = r.functions.get(n)?;
        ev.push(Evidence {
            path: f.module.clone(),
            symbol: if let Some(o) = &f.owner { format!("{o}::{}", f.sig.ident) } else { f.sig.ident.to_string() },
            source: f.src.clone(),
        });
    }
    if r.context_owner.is_some() {
        if r.mutable_mode {
            code.push_str(&format!("// Mutable receiver projection: exact fields {}; read-only/mutable signatures track original reachable effects. Other owner state is untouched.\n",r.context_fields.keys().cloned().collect::<Vec<_>>().join(", ")));
        } else if r.context_fields.is_empty() {
            code.push_str("// Receiver-free adapter: original immutable self is not accessed, including transitive calls.\n")
        } else {
            code.push_str(&format!(
                "// Read-only receiver projection: exact fields {}. Other owner state is untouched.\n",
                r.context_fields.keys().cloned().collect::<Vec<_>>().join(", ")
            ))
        }
    }
    for helper in r.helpers.values() {
        code.push_str(helper);
        code.push('\n');
    }
    ev.extend(r.evidence.into_values());
    Some((code, ev))
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::sync::atomic::{AtomicU64, Ordering};
    static SERIAL: AtomicU64 = AtomicU64::new(0);
    fn fixture(src: &str, name: &str) -> Option<(String, Vec<Evidence>)> {
        let root = std::env::temp_dir().join(format!(
            "hopper-aggregate-test-{}-{}",
            std::process::id(),
            SERIAL.fetch_add(1, Ordering::Relaxed)
        ));
        std::fs::create_dir(&root).unwrap();
        std::fs::write(root.join("lib.rs"), src).unwrap();
        let parsed = parse_context(src, root.to_str().unwrap(), "lib.rs").unwrap();
        let item = parsed.iter().find(|f| f.symbol == name).unwrap();
        let result = emit(item, "proof.fixture");
        std::fs::remove_dir_all(root).unwrap();
        result
    }
    #[test]
    fn closed_record_constructor_update_and_dependency() {
        let source = r#"#[derive(Clone,Debug)] struct A{code:String,flag:bool}
            impl A {
                fn new(code:impl Into<String>)->Self{Self{code:code.into(),flag:false}}
                fn update(code:impl Into<String>)->Self{A{flag:true,..Self::new(code)}}
            }"#;
        let (code, ev) = fixture(source, "A::update").unwrap();
        assert!(code.contains("pub struct A") && code.contains("hopper_a_new") && ev.iter().any(|e| e.symbol == "A::new"));
    }
    #[test]
    fn exact_recursive_variants_and_direct_methods() {
        let source = r#"#[derive(Clone,PartialEq,Eq)] enum T{A,B(Box<T>)}
            use T::{A,B};
            impl T{fn text(&self)->String{match self{A=>"a".into(),B(t)=>format!("<{}>",t.text())}}}
            #[derive(Clone)] struct P{v:T}
            impl P{fn display(&self)->String{self.v.text()}}"#;
        let (code, ev) = fixture(source, "P::display").unwrap();
        assert!(code.contains("Box<T>") && code.contains("hopper_t_text") && ev.iter().any(|e| e.symbol == "T::text"));
    }
    #[test]
    fn refuses_unresolved_effects_and_nonstandard_conversion() {
        for src in [
            r#"#[derive(Clone)] struct A{v:String} impl A{fn a(&self)->String{foreign::read()}}"#,
            r#"trait Into<T>{} #[derive(Clone)] struct A{v:String} impl A{fn a(v:impl Into<String>)->Self{Self{v:v.into()}}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl A{fn a(&self)->&str{&self.v}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl Drop for A{fn drop(&mut self){}} impl A{fn a(&self)->String{self.v.clone()}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl A{fn a(&mut self)->String{self.v.clone()}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl A{#[cfg(test)] fn h(&self)->String{self.v.clone()} fn a(&self)->String{self.h()}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl A{fn a(&self)->String{self.v}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl A{fn a(&self,hopper_self:String)->String{hopper_self}}"#,
            r#"#[derive(Clone)] struct A{v:String} impl A{fn a(&self)->String{let hopper_shadow_v=self.v.clone();hopper_shadow_v}}"#,
            r#"#[derive(Clone)] struct A{v:Unknown} impl A{fn a(&self)->bool{true}}"#,
            r#"#[derive(Clone)] struct A{v:Box<String>} impl A{fn a(&self)->Box<String>{self.v.clone()}}"#,
        ] {
            assert!(fixture(src, "A::a").is_none(), "accepted unsupported: {src}")
        }
    }
    #[test]
    fn receiver_free_context_with_lifetimes_and_exact_result_alias() {
        let source = r#"
            type Res<T>=Result<T,String>;
            fn no<T>(why:impl Into<String>)->Res<T>{Err(why.into())}
            #[derive(Clone)] struct Item{code:String}
            struct Owner<'a>{foreign:&'a str}
            impl<'a> Owner<'a>{
                fn call(&self,x:&Item)->Res<String>{if x.code.is_empty(){return no("empty")};Ok(x.code.clone())}
            }"#;
        let (blood, evidence) = fixture(source, "Owner::call").unwrap();
        assert!(
            blood.contains("pub fn call(x:Item) -> Result<str,str>")
                && blood.contains(".Err(")
                && !blood.contains("hopper_self:Owner")
        );
        assert!(
            evidence.iter().any(|e| e.symbol == "Owner")
                && evidence.iter().any(|e| e.symbol == "Res")
                && evidence.iter().any(|e| e.symbol == "no")
        );
    }
    #[test]
    fn copy_field_projection_and_recursive_receiver_audit() {
        let source = r#"
            #[derive(Clone,Copy,PartialEq,Eq)] struct Place{file:usize,class:Option<usize>}
            struct Owner<'a>{foreign:&'a str,place:Place}
            impl Owner<'_>{fn copy_place(&self,index:usize)->Place{Place{file:self.place.file,class:Some(index)}}}"#;
        let (code, evidence) = fixture(source, "Owner::copy_place").unwrap();
        assert!(
            code.contains("hopper_field_place:Place")
                && code.contains("exact fields place")
                && evidence.iter().any(|e| e.symbol == "Owner")
        );
        let source = r#"
            #[derive(Clone)] struct Item{code:String}
            struct Owner<'a>{foreign:&'a str}
            impl Owner<'_>{
                fn check(&self,x:&Item)->Result<bool,String>{
                    if x.code.is_empty(){return Ok(false)}
                    Ok(x.code.parse::<i16>().is_ok())
                }
            }"#;
        let (code, _) = fixture(source, "Owner::check").unwrap();
        assert!(code.contains("hopper_signed_decimal_fits") && code.contains("32767u64,32768u64"));
    }
    #[test]
    fn refuses_indirect_owner_effects_wrong_alias_and_unknown_parse() {
        for src in [
            r#"#[derive(Clone)] struct Item{code:String}
            struct Owner<'a>{foreign:&'a str}
            impl Owner<'_>{fn a(&self,x:&Item)->String{self.hidden(x)} fn hidden(&self,_:&Item)->String{self.foreign.to_string()}}"#,
            r#"#[derive(Clone)] struct Item{code:String}
            struct Owner<'a>{foreign:&'a str}
            impl Owner<'_>{fn a(&self,x:&Item)->String{format!("{self:?}")}}"#,
            r#"type Res<T>=Result<T,u64>; fn no<T>(why:impl Into<String>)->Res<T>{Err(1)}
            #[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn a(&self,x:&Item)->Res<String>{no(x.code.clone())}}"#,
            r#"type Res<T>=Result<T,String>; fn no<T>(why:impl Into<String>)->Res<T>{println!("effect");Err(why.into())}
            #[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn a(&self,x:&Item)->Res<String>{no(x.code.clone())}}"#,
            r#"#[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn a(&self,x:&Item)->bool{x.code.parse::<u32>().is_ok()}}"#,
            r#"#[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn a(&mut self,x:&Item)->bool{x.code.is_empty()}}"#,
            r#"#[derive(Clone)] struct Item{code:String} struct Owner{v:String}
            impl Owner{fn a(&self,x:&Item)->String{self.v.clone()}}"#,
            r#"#[derive(Clone)] struct Item{code:String} struct Owner{v:bool}
            impl Owner{fn a(&self,x:&Item)->bool{self.v&&self.b(x)} fn b(&self,x:&Item)->bool{x.code.is_empty()}}"#,
        ] {
            assert!(fixture(src, "Owner::a").is_none(), "accepted unsafe context draft: {src}")
        }
    }
    #[test]
    fn transitive_map_projection_and_borrowed_predicate() {
        let src = r#"use std::collections::{BTreeMap,BTreeSet};
            type Vars<'a>=BTreeMap<&'a str,Value>;
            #[derive(Clone)] struct Value{rust:String}
            #[derive(Clone)] struct Item{code:String}
            struct Owner<'a>{vars:Vars<'a>,changed:BTreeSet<&'a str>}
            impl<'a> Owner<'a>{
                fn changed(&self,e:&Item)->bool{let is=|(n,v):(&&str,&Value)|v.rust==e.code&&self.changed.contains(n);self.vars.iter().any(is)}
                fn query(&self,e:&Item)->bool{self.changed(e)}
            }"#;
        let (blood, ev) = fixture(src, "Owner::query").unwrap();
        assert!(
            blood.contains("hopper_field_changed:std.BTreeSet<str>")
                && blood.contains("keys_cloned()")
                && blood.contains("get_view")
                && ev.iter().any(|e| e.symbol == "Vars")
        );
    }
    #[test]
    fn collection_result_propagates_at_exact_try_site() {
        let src = r#"use std::vec::Vec as Many;
            type Res<T>=Result<T,String>;
            #[derive(Clone)] struct Item{code:String}
            struct Owner;
            impl Owner{
                fn show(&self,v:&Item)->Res<String>{Ok(v.code.clone())}
                fn all(&self,values:&[Item])->Res<String>{Ok(values.iter().map(|v|self.show(v)).collect::<Res<Many<_>>>()?.join(", "))}
            }"#;
        // Context owner must be a named struct with exact fields (including empty).
        let src = src.replace("struct Owner;", "struct Owner{}");
        let (blood, _) = fixture(&src, "Owner::all").unwrap();
        assert!(
            blood.contains("Vec<str>")
                && blood.contains("hopper_map_out")
                && blood.contains("std.text.join")
                && blood.contains("hopper_owner_show")
        );
    }
    #[test]
    fn rejects_effectful_or_noncanonical_collection_lowering() {
        for src in [
            r#"use std::collections::{BTreeMap,BTreeSet};type Vars<'t>=BTreeMap<&'t str,Item>;#[derive(Clone)] struct Item{code:String} struct Owner<'a>{vars:Vars<'a>,changed:BTreeSet<&'a str>}
            impl Owner<'_>{fn a(&self,e:&Item)->bool{let is=|(n,v):(&&str,&Item)|{println!("effect");v.code==e.code};self.vars.iter().any(is)}}"#,
            r#"use std::collections::BTreeMap;type Vars<'a>=Vars<'a>;#[derive(Clone)] struct Item{code:String} struct Owner<'a>{vars:Vars<'a>}
            impl Owner<'_>{fn a(&self,e:&Item)->bool{self.vars.iter().any(|(n,v):(&&str,&Item)|v.code==e.code)}}"#,
            r#"use std::vec::Vec as Many;type Res<T>=Result<T,String>;#[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn show(&self,v:&Item)->Res<String>{Ok(v.code.clone())}fn a(&self,values:&[Item])->Res<String>{Ok(values.iter().map(|v|self.show(v)).collect::<Res<Many<_>>>().unwrap().join(", "))}}"#,
            r#"use std::vec::Vec as Many;type Res<T>=Result<T,String>;#[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn show(&self,v:&Item)->Res<String>{Ok(v.code.clone())}fn a(&self,values:&[Item])->Res<String>{Ok(values.iter().map(|v|{println!("effect");self.show(v)}).collect::<Res<Many<_>>>()?.join(", "))}}"#,
            r#"use std::vec::Vec as Many;type Res<T>=Result<T,String>;#[derive(Clone)] struct Item{code:String} struct Owner{}
            impl Owner{fn show(&mut self,v:&Item)->Res<String>{Ok(v.code.clone())}fn a(&self,values:&[Item])->Res<String>{Ok(values.iter().map(|v|self.show(v)).collect::<Res<Many<_>>>()?.join(", "))}}"#,
        ] {
            assert!(fixture(src, "Owner::a").is_none(), "accepted unsupported {src}")
        }
    }
    #[test]
    fn mutable_set_and_filtered_owned_record_update() {
        let src = r#"use std::collections::{BTreeMap,BTreeSet};
            #[derive(Clone)] enum Ty{Plain,Maybe}
            use Ty::Maybe;
            #[derive(Clone)] struct Var{ty:Ty,there:bool}
            type Vars<'a>=BTreeMap<&'a str,Var>;
            struct Owner<'a>{vars:Vars<'a>,assigned:BTreeSet<&'a str>}
            impl<'a> Owner<'a>{
                fn changing(&mut self,names:&BTreeSet<&'a str>){self.assigned.extend(names);}
                fn there(&mut self,known:&[&'a str])->Vec<&'a str>{let mut new=Vec::new();for name in known{if let Some(var)=self.vars.get_mut(name).filter(|var|!var.there&&matches!(var.ty,Maybe)){var.there=true;new.push(*name);}}new}
            }"#;
        let (s, _) = fixture(src, "Owner::changing").unwrap();
        assert!(s.contains("mut hopper_field_assigned") && s.contains("to_vec_cloned"));
        let (s, _) = fixture(src, "Owner::there").unwrap();
        assert!(s.contains("mut hopper_field_vars") && s.contains("get_cloned") && s.contains("insert("));
    }
    #[test]
    fn transitive_mutable_projection_and_external_vector() {
        let src = r#"use std::collections::{BTreeMap,BTreeSet};type Res<T>=Result<T,String>;
            #[derive(Clone)] struct V{rust:String}
            struct Owner<'a>{vars:BTreeMap<&'a str,V>,assigned:BTreeSet<&'a str>}
            impl<'a> Owner<'a>{
                fn add(&mut self,n:&'a str)->Res<String>{self.vars.insert(n,V{rust:n.to_string()});Ok(n.to_string())}
                fn param(&mut self,n:&'a str,lines:&mut Vec<String>)->Res<String>{let r=self.add(n)?;if self.assigned.contains(n){lines.push(r.clone());}Ok(r)}
            }"#;
        let (s, _) = fixture(src, "Owner::param").unwrap();
        assert!(
            s.contains("mut hopper_field_vars")
                && s.contains("mut lines:Vec<str>")
                && s.contains("hopper_owner_add(mut hopper_field_vars")
        );
    }
    #[test]
    fn mutation_refusals_are_effect_and_shape_sensitive() {
        for src in [
            r#"use std::collections::BTreeSet;struct Owner<'a>{assigned:BTreeSet<&'a str>}impl Owner<'_>{fn a(&mut self,n:&BTreeSet<&str>){self.assigned.clear();}}"#,
            r#"use std::collections::BTreeMap;#[derive(Clone)]struct V{there:bool}struct Owner<'a>{vars:BTreeMap<&'a str,V>}impl<'a> Owner<'a>{fn a(&mut self,known:&[&'a str])->Vec<&'a str>{let mut new=Vec::new();for name in known{if let Some(v)=self.vars.get_mut(name).filter(|v|!v.there){new.push(*name);v.there=true;}}new}}"#,
            r#"use std::collections::BTreeMap;#[derive(Clone)]struct V{value:String}struct Owner<'a>{vars:BTreeMap<&'a str,V>}impl<'a> Owner<'a>{fn a(&mut self,known:&[&'a str])->Vec<&'a str>{let mut new=Vec::new();for name in known{if let Some(v)=self.vars.get_mut(name).filter(|v|v.value.is_empty()){v.value="hi".into();new.push(*name);}}new}}"#,
            r#"use std::collections::BTreeMap;#[derive(Clone)]struct V{there:bool}struct Owner<'a>{vars:BTreeMap<&'a str,V>}impl<'a> Owner<'a>{fn a(&mut self,known:&[&'a str])->Vec<&'a str>{let mut new=Vec::new();for name in known{if let Some(v)=self.vars.get_mut(name).filter(|v|!v.there){v.there=true;println!("effect");new.push(*name);}}new}}"#,
            r#"use std::collections::BTreeSet;struct Owner<'a>{assigned:BTreeSet<&'a str>}impl<'a> Owner<'a>{fn a(&mut self,n:&'a str,callback:impl FnOnce(&mut Self)){self.assigned.insert(n);callback(self);}}"#,
        ] {
            assert!(fixture(src, "Owner::a").is_none(), "accepted unsupported mutation {src}")
        }
    }
}
