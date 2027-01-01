//! Typed field-projection drafts for Rust collection receivers.
//! The generated adapter takes the actually touched disjoint fields rather
//! than inventing a full port of the owner's other game/AST/ABI-dependent fields.
use super::*;

#[derive(Clone, Debug, PartialEq, Eq)]
enum TyP {
    Str,
    Bool,
    U64,
    Tuple(Vec<TyP>),
    Opt(Box<TyP>),
    Vec(Box<TyP>),
    Map(Box<TyP>, Box<TyP>),
    Set(Box<TyP>),
    Param(String),
    Struct(String),
}
impl TyP {
    fn blood(&self) -> String {
        match self {
            Self::Str => "str".into(),
            Self::Bool => "bool".into(),
            Self::U64 => "u64".into(),
            Self::Tuple(t) => format!("({})", t.iter().map(Self::blood).collect::<Vec<_>>().join(",")),
            Self::Opt(t) => format!("Option<{}>", t.blood()),
            Self::Vec(t) => format!("Vec<{}>", t.blood()),
            Self::Map(k, v) => format!("std.BTreeMap<{},{}>", k.blood(), v.blood()),
            Self::Set(t) => format!("std.BTreeSet<{}>", t.blood()),
            Self::Param(n) | Self::Struct(n) => n.clone(),
        }
    }
    fn collection(&self) -> bool {
        matches!(self, Self::Map(..) | Self::Set(..) | Self::Vec(..))
    }
}
#[derive(Serialize, Clone)]
pub(super) struct AliasEvidence {
    name: String,
    path: String,
    source: String,
}
#[derive(Serialize, Clone)]
pub(super) struct FieldEvidence {
    name: String,
    rust_type: String,
    blood_parameter: String,
    blood_type: String,
    mutable: bool,
}
#[derive(Serialize, Clone)]
pub(super) struct Projection {
    owner: String,
    fields: Vec<FieldEvidence>,
    opaque_payloads: BTreeMap<String, String>,
    aliases: Vec<AliasEvidence>,
    adapter_contract: String,
}
#[derive(Clone)]
struct Var {
    code: String,
    k: TyP,
}
type Env = BTreeMap<String, Var>;
struct FieldP {
    evidence: FieldEvidence,
    k: TyP,
}
fn harmless(a: &Attribute) -> bool {
    a.path().is_ident("doc") || a.path().is_ident("derive")
}
fn direct_type(t: &Type, n: &str) -> bool {
    matches!(t,Type::Path(p) if p.qself.is_none()&&p.path.is_ident(n))
}
fn one_path(p: &TypePath) -> Option<&PathSegment> {
    if p.qself.is_some() || p.path.leading_colon.is_some() || p.path.segments.len() != 1 {
        return None;
    }
    p.path.segments.first()
}
fn generic_types(seg: &PathSegment, n: usize) -> Option<Vec<&Type>> {
    let PathArguments::AngleBracketed(a) = &seg.arguments else { return None };
    if a.args.len() != n {
        return None;
    }
    a.args.iter().map(|x| if let GenericArgument::Type(t) = x { Some(t) } else { None }).collect()
}
fn named_field(e: &Expr) -> Option<String> {
    let Expr::Field(f) = unparen(e) else { return None };
    if !local_path(&f.base, "self") {
        return None;
    }
    let Member::Named(n) = &f.member else { return None };
    Some(n.to_string())
}
fn imports(items: &[Item]) -> BTreeMap<String, Vec<String>> {
    fn walk(t: &UseTree, mut prefix: Vec<String>, out: &mut BTreeMap<String, Vec<Vec<String>>>) {
        match t {
            UseTree::Path(p) => {
                prefix.push(p.ident.to_string());
                walk(&p.tree, prefix, out)
            }
            UseTree::Group(g) => {
                for t in &g.items {
                    walk(t, prefix.clone(), out)
                }
            }
            UseTree::Name(n) => {
                let name = n.ident.to_string();
                if name == "self" {
                    if let Some(last) = prefix.last() {
                        out.entry(last.clone()).or_default().push(prefix)
                    }
                } else {
                    prefix.push(name.clone());
                    out.entry(name).or_default().push(prefix)
                }
            }
            UseTree::Rename(n) => {
                prefix.push(n.ident.to_string());
                out.entry(n.rename.to_string()).or_default().push(prefix)
            }
            UseTree::Glob(_) => {}
        }
    }
    let mut collected = BTreeMap::new();
    for i in items {
        if let Item::Use(u) = i {
            if !u.attrs.iter().all(|a| a.path().is_ident("doc")) {
                continue;
            }
            walk(&u.tree, vec![], &mut collected);
        }
    }
    collected
        .into_iter()
        .filter_map(|(n, paths)| if paths.len() == 1 { Some((n, paths.into_iter().next().unwrap())) } else { None })
        .collect()
}
fn std_collection(items: &[Item], p: &TypePath, n: &str) -> bool {
    if imports(items).contains_key("std") || items.iter().any(|i| matches!(i,Item::Mod(m) if m.ident=="std")) {
        return false;
    }
    if p.qself.is_some() {
        return false;
    }
    let seg = &p.path.segments;
    if seg.len() == 3
        && seg[0].ident == "std"
        && seg[1].ident == "collections"
        && seg[2].ident == n
        && seg[0].arguments.is_none()
        && seg[1].arguments.is_none()
    {
        return true;
    }
    if seg.len() != 1 || p.path.leading_colon.is_some() || seg[0].ident != n {
        return false;
    }
    let im = imports(items);
    let direct = im.get(n).is_some_and(|s| s == &["std", "collections", n]);
    direct
        && !items.iter().any(|i| match i {
            Item::Type(t) => t.ident == n,
            Item::Struct(t) => t.ident == n,
            Item::Enum(t) => t.ident == n,
            _ => false,
        })
}
fn module_dir(path: &str) -> Option<std::path::PathBuf> {
    let path = Path::new(path);
    let parent = path.parent()?;
    if matches!(path.file_name()?.to_str()?, "mod.rs" | "lib.rs" | "main.rs") {
        Some(parent.to_path_buf())
    } else {
        Some(parent.join(path.file_stem()?))
    }
}
fn next_file(root: &str, path: &str, items: &[Item], segments: &[String]) -> Option<String> {
    if segments.len() < 2 {
        return None;
    }
    let mut base = module_dir(path)?;
    let mut at = 0usize;
    if segments[0]=="super"{
        while at+1<segments.len()&&segments[at]=="super"{if !base.pop(){return None}at+=1}
    }else if segments[0]=="self"{at=1}
    else if segments[0]=="crate"{
        let parts:Vec<_>=Path::new(path).components().collect();
        let pos=parts.iter().rposition(|p|p.as_os_str()=="src")?;
        base=parts[..=pos].iter().collect();at=1;
    }else if !items.iter().any(|i|matches!(i,Item::Mod(m) if m.ident==segments[0].as_str()&&m.content.is_none()&&m.attrs.iter().all(|a|a.path().is_ident("doc")))){return None}
    let names = &segments[at..segments.len() - 1];
    if names.is_empty() {
        return None;
    }
    for n in names {
        if !n.bytes().all(|c| c.is_ascii_alphanumeric() || c == b'_') {
            return None;
        }
        base.push(n)
    }
    let a = base.with_extension("rs");
    let b = base.join("mod.rs");
    let wanted = [a, b].into_iter().filter(|p| Path::new(root).join(p).is_file()).collect::<Vec<_>>();
    if wanted.len() != 1 {
        return None;
    }
    let path = wanted.first()?.to_str()?.to_owned();
    safe_rel(&path).ok()?;
    Some(path)
}
struct Alias {
    ty: Type,
    items: Vec<Item>,
    evidence: AliasEvidence,
}
fn alias_from(
    root: Option<&str>,
    path: &str,
    items: &[Item],
    source_text: Option<&str>,
    name: &str,
    depth: usize,
    seen: &mut BTreeSet<(String, String)>,
) -> Option<Alias> {
    if depth > 4 || !seen.insert((path.into(), name.into())) {
        return None;
    }
    let matches = items
        .iter()
        .filter_map(|i| if let Item::Type(t) = i { (t.ident == name).then_some(t) } else { None })
        .collect::<Vec<_>>();
    if matches.len() == 1 {
        let t = matches[0];
        if !t.attrs.iter().all(|a| a.path().is_ident("doc"))
            || !t.generics.params.iter().all(|p| matches!(p, GenericParam::Lifetime(_)))
            || t.generics.where_clause.is_some()
        {
            return None;
        }
        let source = source_text.map(|s| span_text(s, t.span())).unwrap_or_else(|| tokens(t));
        return Some(Alias {
            ty: (*t.ty).clone(),
            items: items.to_vec(),
            evidence: AliasEvidence { name: name.into(), path: path.into(), source },
        });
    }
    if !matches.is_empty() {
        return None;
    }
    let root = root?;
    let segments = imports(items).get(name)?.clone();
    let next = next_file(root, path, items, &segments)?;
    let src = source(root, &next).ok()?;
    let f = syn::parse_file(&src).ok()?;
    if f.attrs.iter().any(|a| a.path().is_ident("cfg") || a.path().is_ident("cfg_attr")) {
        return None;
    }
    alias_from(Some(root), &next, &f.items, Some(&src), segments.last()?, depth + 1, seen)
}
struct Lower<'a> {
    f: &'a Found,
    opaque: BTreeMap<String, String>,
    clones: BTreeSet<String>,
    consumed: BTreeSet<String>,
    concrete: BTreeMap<String, String>,
    aliases: BTreeMap<String, AliasEvidence>,
    fields: BTreeMap<String, FieldP>,
    vars: Env,
    serial: usize,
    mutable: bool,
}
impl Lower<'_> {
    fn fresh(&mut self) -> String {
        let n = self.serial;
        self.serial += 1;
        format!("hopper_field_{n}")
    }
    fn opaque(&mut self, t: &Type) -> TyP {
        let src = tokens(t);
        if let Some((name, _)) = self.opaque.iter().find(|(_, s)| *s == &src) {
            return TyP::Param(name.clone());
        }
        let name = format!("Payload{}", self.opaque.len());
        self.opaque.insert(name.clone(), src);
        TyP::Param(name)
    }
    fn simple(&mut self, t: &Type, items: &[Item], opaque: bool, depth: usize) -> Option<TyP> {
        if depth > 5 {
            return None;
        }
        match t {
            Type::Reference(r) if r.mutability.is_none() && direct_type(&r.elem, "str") => Some(TyP::Str),
            Type::Tuple(t) => {
                if t.elems.len() < 2 {
                    return None;
                }
                let parts = t.elems.iter().map(|t| self.simple(t, items, opaque, depth + 1)).collect::<Option<Vec<_>>>()?;
                Some(TyP::Tuple(parts))
            }
            Type::Path(p) => {
                if std_collection(items, p, "BTreeMap") {
                    let args = generic_types(p.path.segments.last()?, 2)?;
                    return Some(TyP::Map(
                        Box::new(self.simple(args[0], items, true, depth + 1)?),
                        Box::new(self.simple(args[1], items, true, depth + 1)?),
                    ));
                }
                if std_collection(items, p, "BTreeSet") {
                    let args = generic_types(p.path.segments.last()?, 1)?;
                    return Some(TyP::Set(Box::new(self.simple(args[0], items, true, depth + 1)?)));
                }
                let Some(s) = one_path(p) else { return opaque.then(|| self.opaque(t)) };
                let n = s.ident.to_string();
                // A known custom Rust destructor is an unported effect,
                // never silently represented by an ordinary opaque discard.
                if items.iter().any(|i|matches!(i,Item::Impl(im) if im.trait_.as_ref().is_some_and(|(_,p,_)|last_path(p)=="Drop")&&matches!(im.self_ty.as_ref(),Type::Path(p) if p.qself.is_none()&&last_path(&p.path)==n))){return None}
                match n.as_str() {
                    "String" if s.arguments.is_none() => Some(TyP::Str),
                    "usize" | "u64" if s.arguments.is_none() => Some(TyP::U64),
                    "bool" if s.arguments.is_none() => Some(TyP::Bool),
                    "Option" | "Vec" => {
                        let a = generic_types(s, 1)?;
                        let inner = self.simple(a[0], items, opaque, depth + 1)?;
                        Some(if n == "Option" { TyP::Opt(Box::new(inner)) } else { TyP::Vec(Box::new(inner)) })
                    }
                    _ => {
                        // Alias lifetimes are erased; never guess a type
                        // substitution or map an unverified external alias.
                        let lifetimes = match &s.arguments {
                            PathArguments::None => true,
                            PathArguments::AngleBracketed(a) => a.args.iter().all(|x| matches!(x, GenericArgument::Lifetime(_))),
                            _ => false,
                        };
                        if lifetimes {
                            let (root, path, src) = match &self.f.source_context {
                                Some((r, p)) => (Some(r.as_str()), p.as_str(), source(r, p).ok()),
                                None => (None, "<same-module>", None),
                            };
                            if let Some(alias) = alias_from(root, path, items, src.as_deref(), &n, 0, &mut BTreeSet::new()) {
                                let evidence = alias.evidence.clone();
                                self.aliases.insert(format!("{}:{}", evidence.path, evidence.name), evidence);
                                return self.simple(&alias.ty, &alias.items, opaque, depth + 1);
                            }
                        }
                        // A local record whose every field is a known simple
                        // value can be emitted as a real supporting struct.
                        if s.arguments.is_none() {
                            if let Some(st) = self.f.local_structs.get(&n).cloned() {
                                if self.map_struct(&st).is_some() {
                                    return Some(TyP::Struct(n));
                                }
                            }
                        }
                        opaque.then(|| self.opaque(t))
                    }
                }
            }
            _ => opaque.then(|| self.opaque(t)),
        }
    }
    fn map_struct(&mut self, st: &ItemStruct) -> Option<()> {
        let n = st.ident.to_string();
        if self.concrete.contains_key(&n) {
            return Some(());
        }
        if !st.generics.params.is_empty() || st.generics.where_clause.is_some() || !st.attrs.iter().all(harmless) {
            return None;
        }
        let syn::Fields::Named(fs) = &st.fields else { return None };
        let mut fields = vec![];
        for f in &fs.named {
            if !f.attrs.iter().all(|a| a.path().is_ident("doc")) {
                return None;
            }
            let name = f.ident.as_ref()?.to_string();
            if name != ident(&name) {
                return None;
            }
            // No recursive schema guesses, custom Drop/opaque payload type
            // translation: only literal-owned value fields.
            let ty = if is_str(&f.ty) {
                TyP::Str
            } else if direct_type(&f.ty, "usize") || direct_type(&f.ty, "u64") {
                TyP::U64
            } else if direct_type(&f.ty, "bool") {
                TyP::Bool
            } else {
                return None;
            };
            fields.push(format!("{name}:{}", ty.blood()))
        }
        self.concrete.insert(n.clone(), format!("pub struct {n}{{{}}}", fields.join(", ")));
        Some(())
    }
    fn field(&self, e: &Expr) -> Option<&FieldP> {
        self.fields.get(&named_field(e)?)
    }
    fn value(&mut self, e: &Expr) -> Option<Var> {
        match unparen(e) {
            Expr::Path(p) if p.qself.is_none() => self.vars.get(&p.path.get_ident()?.to_string()).cloned(),
            Expr::Lit(l) => match &l.lit {
                Lit::Str(s) => Some(Var { code: bstr(&s.value()), k: TyP::Str }),
                Lit::Bool(b) => Some(Var { code: b.value.to_string(), k: TyP::Bool }),
                Lit::Int(n) if matches!(n.suffix(), "" | "usize" | "u64") => {
                    Some(Var { code: format!("{}u64", n.base10_parse::<u64>().ok()?), k: TyP::U64 })
                }
                _ => None,
            },
            Expr::Reference(r) if r.mutability.is_none() => self.value(&r.expr),
            Expr::Tuple(t) => {
                if t.elems.len() < 2 {
                    return None;
                }
                let vals = t.elems.iter().map(|v| self.value(v)).collect::<Option<Vec<_>>>()?;
                Some(Var {
                    code: format!("({})", vals.iter().map(|v| v.code.clone()).collect::<Vec<_>>().join(",")),
                    k: TyP::Tuple(vals.into_iter().map(|v| v.k).collect()),
                })
            }
            Expr::Unary(u) if matches!(u.op, UnOp::Not(_)) => {
                let v = self.value(&u.expr)?;
                (v.k == TyP::Bool).then(|| Var { code: format!("!({})", v.code), k: TyP::Bool })
            }
            Expr::MethodCall(m) if m.turbofish.is_none() => {
                if let Some(f) = self.field(&m.receiver) {
                    let p = f.evidence.blood_parameter.clone();
                    let k = f.k.clone();
                    let n = m.method.to_string();
                    if m.args.is_empty() && matches!(n.as_str(), "len" | "is_empty") {
                        return Some(Var { code: format!("{p}.{n}()"), k: if n == "len" { TyP::U64 } else { TyP::Bool } });
                    }
                    if m.args.len() == 1 && matches!(n.as_str(), "contains_key" | "contains") {
                        let key = match (&k, n.as_str()) {
                            (TyP::Map(k, _), "contains_key") | (TyP::Set(k), "contains") => k.as_ref(),
                            _ => return None,
                        };
                        let a = self.value(&m.args[0])?;
                        if &a.k != key || !Self::ord_key(key) {
                            return None;
                        }
                        return Some(Var { code: format!("{p}.contains({})", a.code), k: TyP::Bool });
                    }
                    return None;
                }
                if m.args.is_empty() && matches!(m.method.to_string().as_str(), "to_string" | "to_owned" | "clone") {
                    let v = self.value(&m.receiver)?;
                    if v.k == TyP::Str {
                        return Some(Var { code: format!("({}).clone()", v.code), k: v.k });
                    }
                }
                None
            }
            _ => None,
        }
    }
    fn ord_key(k: &TyP) -> bool {
        match k {
            TyP::Str | TyP::Bool | TyP::U64 => true,
            TyP::Tuple(ts) => ts.iter().all(Self::ord_key),
            _ => false,
        }
    }
    fn mark_clone(&mut self, k: &TyP) -> Option<()> {
        match k {
            TyP::Param(n) => {
                self.clones.insert(n.clone());
                Some(())
            }
            TyP::Str | TyP::Bool | TyP::U64 => Some(()),
            TyP::Tuple(ts) => {
                for t in ts {
                    self.mark_clone(t)?
                }
                Some(())
            }
            TyP::Opt(t) => self.mark_clone(t),
            _ => None,
        }
    }
    fn mutation(&mut self, e: &Expr) -> Option<String> {
        if !self.mutable {
            return None;
        }
        let Expr::MethodCall(m) = unparen(e) else { return None };
        if m.turbofish.is_some() {
            return None;
        }
        let f = self.field(&m.receiver)?;
        let k = f.k.clone();
        let p = f.evidence.blood_parameter.clone();
        match (m.method.to_string().as_str(), m.args.len(), &k) {
            ("clear", 0, _) => Some(format!("{p}.clear();")),
            ("remove", 1, TyP::Map(key, _) | TyP::Set(key)) => {
                let v = self.value(&m.args[0])?;
                if &v.k != key.as_ref() || !Self::ord_key(key) {
                    return None;
                }
                Some(format!("let _={p}.remove({});", v.code))
            }
            ("truncate", 1, TyP::Vec(_)) => {
                let v = self.value(&m.args[0])?;
                if v.k != TyP::U64 {
                    return None;
                }
                Some(format!("{p}.truncate({});", v.code))
            }
            ("insert", 2, TyP::Map(key, val)) => {
                let a = self.value(&m.args[0])?;
                let b = self.value(&m.args[1])?;
                if &a.k != key.as_ref() || &b.k != val.as_ref() || !Self::ord_key(key) {
                    return None;
                }
                self.mark_clone(&b.k)?;
                Some(format!("{p}.insert(({}).clone(),({}).clone());", a.code, b.code))
            }
            ("extend", 1, TyP::Map(key, val)) => {
                // Option::map emits exactly one entry for Some; no eager
                // default, arbitrary iteration, or side effects.
                let map = method_call(&m.args[0], "map", 1)?;
                let option_name = path_local(&map.receiver)?;
                let opt = self.value(&map.receiver)?;
                if opt.k != TyP::Opt(val.clone()) {
                    return None;
                }
                let (cl, names) = plain_closure(&map.args[0], 1)?;
                let Expr::Tuple(t) = unparen(&cl.body) else { return None };
                if t.elems.len() != 2 || !local_path(&t.elems[1], &names[0]) {
                    return None;
                }
                let name = self.fresh();
                let old = self.vars.insert(names[0].clone(), Var { code: name.clone(), k: (**val).clone() });
                let a = self.value(&t.elems[0]);
                if let Some(old) = old {
                    self.vars.insert(names[0].clone(), old);
                } else {
                    self.vars.remove(&names[0]);
                }
                let a = a?;
                if &a.k != key.as_ref() || !Self::ord_key(key) {
                    return None;
                }
                self.vars.remove(&option_name)?;
                self.consumed.insert(opt.code.clone());
                Some(format!(
                    "match move {} {{ .Some({name})=>{{{p}.insert(({}).clone(),move {name})}}, .None=>{{}} }}",
                    opt.code, a.code
                ))
            }
            ("extend", 1, TyP::Set(key)) => {
                let then = method_call(&m.args[0], "then", 1)?;
                let cond = self.value(&then.receiver)?;
                if cond.k != TyP::Bool {
                    return None;
                }
                let Expr::Closure(cl) = unparen(&then.args[0]) else { return None };
                if cl.capture.is_some()
                    || cl.constness.is_some()
                    || cl.asyncness.is_some()
                    || cl.movability.is_some()
                    || cl.lifetimes.is_some()
                    || !cl.inputs.is_empty()
                    || !matches!(cl.output, ReturnType::Default)
                {
                    return None;
                }
                let val = self.value(&cl.body)?;
                if &val.k != key.as_ref() || !Self::ord_key(key) {
                    return None;
                }
                Some(format!("if {} {{let _={p}.insert(({}).clone())}}", cond.code, val.code))
            }
            _ => None,
        }
    }
    fn get(&mut self, e: &Expr) -> Option<(String, TyP, String)> {
        let get = method_call(e, "get", 1)?;
        let f = self.field(&get.receiver)?;
        let TyP::Map(key, val) = &f.k else { return None };
        let key = (**key).clone();
        let val = (**val).clone();
        let param = f.evidence.blood_parameter.clone();
        let arg = self.value(&get.args[0])?;
        if arg.k != key || !Self::ord_key(&key) {
            return None;
        }
        Some((format!("{param}.get_view({})", arg.code), val, param))
    }
    fn accessor(&mut self, e: &Expr, expected: &Type) -> Option<(String, String)> {
        // Direct borrowed map access; preserve actual lifetime provenance.
        if let Some((v, k, from)) = self.get(e) {
            // Return Option<&T>, not an arbitrary owned Option result.
            let Type::Path(p) = expected else { return None };
            let seg = one_path(p)?;
            if seg.ident != "Option" {
                return None;
            }
            let t = generic_types(seg, 1)?;
            let Type::Reference(r) = t[0] else { return None };
            if r.mutability.is_some() {
                return None;
            }
            let eq = self.simple(&r.elem, &self.f.local_items, true, 0)? == k;
            if !eq {
                return None;
            }
            return Some((v, format!("Option<view {}> from {{ {from} }}", k.blood())));
        }
        // State::variable style: borrow a concrete local struct String field,
        // returning a view with the map as lender.
        if let Some(m) = method_call(e, "map", 1) {
            let (v, k, from) = self.get(&m.receiver)?;
            let TyP::Struct(st) = k else { return None };
            let (cl, names) = plain_closure(&m.args[0], 1)?;
            let as_str = method_call(&cl.body, "as_str", 0)?;
            let Expr::Field(field) = unparen(&as_str.receiver) else { return None };
            if !local_path(&field.base, &names[0]) {
                return None;
            }
            let Member::Named(n) = &field.member else { return None };
            let schema = self.f.local_structs.get(&st)?;
            let syn::Fields::Named(fs) = &schema.fields else { return None };
            if !fs.named.iter().any(|f| f.ident.as_ref() == Some(n) && direct_type(&f.ty, "String")) {
                return None;
            }
            let Type::Path(p) = expected else { return None };
            let seg = one_path(p)?;
            if seg.ident != "Option"
                || !generic_types(seg, 1)?
                    .first()
                    .is_some_and(|t| matches!(t,Type::Reference(r) if r.mutability.is_none()&&direct_type(&r.elem,"str")))
            {
                return None;
            }
            let bind = self.fresh();
            return Some((
                format!("match {v} {{.Some({bind})=>.Some({bind}.{n}[..]),.None=>.None}}"),
                format!("Option<view str> from {{ {from} }}"),
            ));
        }
        // State::cast style: get a borrowed struct and return only a literal
        // result based on one exact str field. No mutable alias escapes.
        if let Expr::Match(m) = unparen(e) {
            let Expr::Field(field) = unparen(&m.expr) else { return None };
            let Expr::Try(t) = unparen(&field.base) else { return None };
            let (v, k, _) = self.get(&t.expr)?;
            let TyP::Struct(st) = k else { return None };
            let Member::Named(n) = &field.member else { return None };
            let schema = self.f.local_structs.get(&st)?;
            let syn::Fields::Named(fs) = &schema.fields else { return None };
            if !fs.named.iter().any(|f| f.ident.as_ref() == Some(n) && is_str(&f.ty)) {
                return None;
            }
            let Type::Path(p) = expected else { return None };
            let seg = one_path(p)?;
            if seg.ident!="Option"||!generic_types(seg,1)?.first().is_some_and(|t|matches!(t,Type::Reference(r) if r.mutability.is_none()&&r.lifetime.as_ref().is_some_and(|l|l.ident=="static")&&direct_type(&r.elem,"str"))){return None}
            let bind = self.fresh();
            let mut arms = vec![];
            for a in &m.arms {
                if a.guard.is_some() || !a.attrs.is_empty() {
                    return None;
                }
                let p = match &a.pat {
                    Pat::Lit(l) => {
                        let Lit::Str(s) = &l.lit else { return None };
                        bstr(&s.value())
                    }
                    Pat::Wild(_) => "_".into(),
                    _ => return None,
                };
                let result = if local_path(&a.body, "None") {
                    ".None".into()
                } else {
                    let Expr::Call(c) = unparen(&a.body) else { return None };
                    if !local_path(&c.func, "Some") || c.args.len() != 1 {
                        return None;
                    }
                    let Expr::Lit(l) = unparen(&c.args[0]) else { return None };
                    let Lit::Str(s) = &l.lit else { return None };
                    format!(".Some({})", bstr(&s.value()))
                };
                arms.push(format!("{p}=>{result}"))
            }
            return Some((
                format!(
                    "{{let {bind}=match {v} {{.Some(value)=>value,.None=>return .None}};match {bind}.{n}{{{}}}}}",
                    arms.join(",")
                ),
                "Option<str>".into(),
            ));
        }
        None
    }
}
fn is_str(t: &Type) -> bool {
    direct_type(t, "String") || matches!(t,Type::Reference(r) if r.mutability.is_none()&&direct_type(&r.elem,"str"))
}

pub(super) fn emit(f: &Found, ns: &str) -> Option<(String, Vec<String>, Projection)> {
    if f.kind != "method"
        || f.trait_ledger_alias.is_some()
        || f.glob_import
        || f.sig.asyncness.is_some()
        || f.sig.unsafety.is_some()
        || f.sig.constness.is_some()
        || f.sig.abi.is_some()
        || f.sig.variadic.is_some()
        || !f.sig.generics.params.is_empty()
        || f.sig.generics.where_clause.is_some()
        || f.attrs.iter().any(|a| !a.path().is_ident("doc") && !a.path().is_ident("inline"))
    {
        return None;
    }
    if ["String", "Vec", "Option", "usize", "u64", "str", "bool", "std", "Some", "None"]
        .iter()
        .any(|n| f.local_names.contains(*n))
    {
        return None;
    }
    let (owner, method) = f.symbol.rsplit_once("::")?;
    if owner.contains("::") {
        return None;
    }
    let st = f.local_structs.get(owner)?;
    if !st.attrs.iter().all(harmless)
        || st.generics.where_clause.is_some()
        || !st.generics.params.iter().all(|p| matches!(p, GenericParam::Lifetime(_)))
    {
        return None;
    }
    let syn::Fields::Named(fs) = &st.fields else { return None };
    let FnArg::Receiver(rec) = f.sig.inputs.first()? else { return None };
    if rec.reference.is_none() || rec.colon_token.is_some() {
        return None;
    }
    let body = f.body.as_ref()?;
    #[derive(Default)]
    struct FieldsUsed(BTreeSet<String>);
    impl<'ast> Visit<'ast> for FieldsUsed {
        fn visit_expr_field(&mut self, f: &'ast ExprField) {
            if let Some(n) = named_field(&Expr::Field(f.clone())) {
                self.0.insert(n);
            }
            visit::visit_expr_field(self, f);
        }
    }
    let mut found = FieldsUsed::default();
    found.visit_block(body);
    if found.0.is_empty() {
        return None;
    }
    let mutable = rec.mutability.is_some();
    let mut l = Lower {
        f,
        opaque: BTreeMap::new(),
        clones: BTreeSet::new(),
        consumed: BTreeSet::new(),
        concrete: BTreeMap::new(),
        aliases: BTreeMap::new(),
        fields: BTreeMap::new(),
        vars: Env::new(),
        serial: 0,
        mutable,
    };
    for field in &fs.named {
        let n = field.ident.as_ref()?.to_string();
        if !found.0.contains(&n) {
            continue;
        }
        if !field.attrs.iter().all(|a| a.path().is_ident("doc")) {
            return None;
        }
        let k = l.simple(&field.ty, &f.local_items, true, 0)?;
        if !k.collection() {
            return None;
        }
        let param = format!("field_{}", ident(&n));
        let e = FieldEvidence {
            name: n.clone(),
            rust_type: tokens(&field.ty),
            blood_parameter: param,
            blood_type: k.blood(),
            mutable,
        };
        l.fields.insert(n, FieldP { evidence: e, k });
    }
    if found.0.len() != l.fields.len() {
        return None;
    }
    let mut args = l
        .fields
        .values()
        .map(|f| format!("{}{}:{}", if mutable { "mut " } else { "" }, f.evidence.blood_parameter, f.k.blood()))
        .collect::<Vec<_>>();
    let mut pre = vec![];
    for a in f.sig.inputs.iter().skip(1) {
        let FnArg::Typed(arg) = a else { return None };
        let k = l.simple(&arg.ty, &f.local_items, true, 0)?;
        let temp = l.fresh();
        args.push(format!("{temp}:{}", k.blood()));
        match &*arg.pat {
            Pat::Ident(_) => {
                let n = plain_binding(&arg.pat)?;
                if l.vars.insert(n, Var { code: temp, k }).is_some() {
                    return None;
                }
            }
            Pat::Tuple(t) => {
                let TyP::Tuple(ks) = k else { return None };
                if t.elems.len() != ks.len() {
                    return None;
                }
                let mut names = vec![];
                for (p, k) in t.elems.iter().zip(ks) {
                    let n = plain_binding(p)?;
                    let v = l.fresh();
                    if l.vars.insert(n, Var { code: v.clone(), k }).is_some() {
                        return None;
                    }
                    names.push(v)
                }
                pre.push(format!("let ({})={temp};", names.join(",")))
            }
            _ => return None,
        }
    }
    let (code, ret) = match &f.sig.output {
        ReturnType::Default => {
            for st in &body.stmts {
                let Stmt::Expr(e, _) = st else { return None };
                pre.push(l.mutation(e)?)
            }
            (pre.join("\n    "), String::new())
        }
        ReturnType::Type(_, ret) if !mutable => {
            let e = single_tail(body)?;
            if let Some(v) = l.value(e) {
                if l.simple(ret, &f.local_items, true, 0)? != v.k {
                    return None;
                }
                pre.push(v.code);
                (pre.join("\n    "), format!(" -> {}", v.k.blood()))
            } else {
                let (v, k) = l.accessor(e, ret)?;
                pre.push(v);
                (pre.join("\n    "), format!(" -> {k}"))
            }
        }
        _ => return None,
    };
    for arg in &mut args {
        if l.consumed.iter().any(|n| arg.starts_with(&format!("{n}:"))) {
            *arg = format!("move {arg}")
        }
    }
    let generics = if l.opaque.is_empty() {
        String::new()
    } else {
        format!(
            "<{}>",
            l.opaque
                .keys()
                .map(|n| if l.clones.contains(n) { format!("{n}:std.Clone") } else { n.clone() })
                .collect::<Vec<_>>()
                .join(",")
        )
    };
    let structs = l.concrete.values().cloned().collect::<Vec<_>>().join("\n");
    let mut supporting = vec![owner.to_owned()];
    supporting.extend(l.concrete.keys().cloned());
    supporting.sort();
    supporting.dedup();
    let fields = l.fields.values().map(|f| f.evidence.clone()).collect();
    let projection=Projection{owner:owner.into(),fields,opaque_payloads:l.opaque,aliases:l.aliases.into_values().collect(),
        adapter_contract:"Pass the owner's exact touched fields as disjoint arguments. Opaque payloads must be their reviewed Blood value types (Discard; Clone only where declared; consumed Option entries are moved). Borrowing accessors return views from the corresponding map. Untouched owner fields are not replaced or invented.".into()};
    Some((
        format!(
            "namespace {ns}\n\n// DRAFT field projection: {}. Keep every untouched receiver field in its real owner.\n{structs}\npub fn {}{generics}({}){ret}{{\n    {code}\n}}\n",
            f.symbol,
            ident(method),
            args.join(", ")
        ),
        supporting,
        projection,
    ))
}
