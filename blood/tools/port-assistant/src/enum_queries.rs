//! Closed algebraic enum queries over original same-module declarations.
//! No Rust typechecker/trait resolution or guessed imported types. Every
//! emitted pattern is checked against the actual parsed variant/field shape.
use super::*;

#[derive(Clone, Debug, PartialEq, Eq)]
enum Kind {
    Text,
    Bool,
    U64,
    Optional(Box<Kind>),
    Enum(String),
    Slice(String),
    Tuple(Vec<Kind>),
}
impl Kind {
    fn blood(&self) -> String {
        match self {
            Self::Text => "str".into(),
            Self::Bool => "bool".into(),
            Self::U64 => "u64".into(),
            Self::Optional(v) => format!("Option<{}>", v.blood()),
            Self::Enum(name) => name.clone(),
            Self::Slice(name) => format!("[{name}]"),
            Self::Tuple(fields) => format!("({})", fields.iter().map(Self::blood).collect::<Vec<_>>().join(", ")),
        }
    }
    fn equality(&self) -> bool {
        match self {
            Self::Text | Self::Bool | Self::U64 => true,
            Self::Optional(k) => k.equality(),
            _ => false,
        }
    }
}
#[derive(Clone)]
enum Fields {
    Unit,
    Tuple(Vec<Kind>),
    Named(BTreeMap<String, Kind>),
}
struct Schema {
    name: String,
    variants: BTreeMap<String, Fields>,
    emitted: String,
}
fn simple_type(t: &Type) -> Option<Kind> {
    match t {
        Type::Reference(r) if r.mutability.is_none() => {
            if matches!(r.elem.as_ref(),Type::Path(p) if p.qself.is_none()&&p.path.is_ident("str")) {
                Some(Kind::Text)
            } else {
                None
            }
        }
        Type::Path(p) if p.qself.is_none() && p.path.leading_colon.is_none() && p.path.segments.len() == 1 => {
            let s = &p.path.segments[0];
            match s.ident.to_string().as_str() {
                "String" if s.arguments.is_none() => Some(Kind::Text),
                "bool" if s.arguments.is_none() => Some(Kind::Bool),
                "usize" | "u64" if s.arguments.is_none() => Some(Kind::U64),
                "Option" => {
                    let PathArguments::AngleBracketed(a) = &s.arguments else { return None };
                    if a.args.len() != 1 {
                        return None;
                    }
                    let GenericArgument::Type(t) = a.args.first()? else { return None };
                    Some(Kind::Optional(Box::new(simple_type(t)?)))
                }
                _ => None,
            }
        }
        _ => None,
    }
}
fn harmless(a: &Attribute) -> bool {
    a.path().is_ident("doc") || a.path().is_ident("derive")
}
impl Schema {
    fn parse(e: &ItemEnum) -> Option<Self> {
        if !e.generics.params.is_empty() || e.generics.where_clause.is_some() || !e.attrs.iter().all(harmless) {
            return None;
        }
        let name = e.ident.to_string();
        if name.is_empty()
            || !name.as_bytes()[0].is_ascii_uppercase()
            || !name.bytes().all(|c| c.is_ascii_alphanumeric() || c == b'_')
        {
            return None;
        }
        let mut variants = BTreeMap::new();
        let mut rendered = vec![];
        for v in &e.variants {
            if v.discriminant.is_some() || !v.attrs.iter().all(|a| a.path().is_ident("doc")) {
                return None;
            }
            let variant = v.ident.to_string();
            if variant.is_empty() || !variant.as_bytes()[0].is_ascii_uppercase() {
                return None;
            }
            let (fields, suffix) = match &v.fields {
                syn::Fields::Unit => (Fields::Unit, String::new()),
                syn::Fields::Unnamed(fs) => {
                    let ts = fs
                        .unnamed
                        .iter()
                        .map(|f| {
                            if !f.attrs.iter().all(|a| a.path().is_ident("doc")) {
                                return None;
                            }
                            simple_type(&f.ty)
                        })
                        .collect::<Option<Vec<_>>>()?;
                    let s = format!("({})", ts.iter().map(Kind::blood).collect::<Vec<_>>().join(", "));
                    (Fields::Tuple(ts), s)
                }
                syn::Fields::Named(fs) => {
                    let mut ts = BTreeMap::new();
                    let mut fields = vec![];
                    for f in &fs.named {
                        if !f.attrs.iter().all(|a| a.path().is_ident("doc")) {
                            return None;
                        }
                        let n = f.ident.as_ref()?.to_string();
                        if n != ident(&n) {
                            return None;
                        }
                        let kind = simple_type(&f.ty)?;
                        fields.push(format!("{n}:{}", kind.blood()));
                        if ts.insert(n, kind).is_some() {
                            return None;
                        }
                    }
                    (Fields::Named(ts), format!(" {{ {} }}", fields.join(", ")))
                }
            };
            rendered.push(format!("{variant}{suffix}"));
            if variants.insert(variant, fields).is_some() {
                return None;
            }
        }
        Some(Self { emitted: format!("pub enum {name} {{ {} }}", rendered.join(", ")), name, variants })
    }
}
type Env = BTreeMap<String, (String, Kind)>;
struct Lower {
    schemas: BTreeMap<String, Schema>,
    used: BTreeSet<String>,
    ambiguous: BTreeSet<String>,
    serial: usize,
}
impl Lower {
    fn fresh(&mut self) -> String {
        loop {
            let n = format!("hopper_enum_{}", self.serial);
            self.serial += 1;
            if self.used.insert(n.clone()) {
                return n;
            }
        }
    }
    fn kind(&self, t: &Type) -> Option<Kind> {
        if let Some(k) = simple_type(t) {
            return Some(k);
        }
        let (t, slice) = match t {
            Type::Reference(r) if r.mutability.is_none() => match r.elem.as_ref() {
                Type::Slice(s) => (s.elem.as_ref(), true),
                _ => return None,
            },
            _ => (t, false),
        };
        let Type::Path(p) = t else { return None };
        if p.qself.is_some() {
            return None;
        }
        let n = p.path.get_ident()?.to_string();
        if !self.schemas.contains_key(&n) {
            return None;
        }
        Some(if slice { Kind::Slice(n) } else { Kind::Enum(n) })
    }
    fn value(&mut self, e: &Expr, env: &Env) -> Option<(String, Kind)> {
        match unparen(e) {
            Expr::Path(p) if p.qself.is_none() => env.get(&p.path.get_ident()?.to_string()).cloned(),
            Expr::Lit(l) => match &l.lit {
                Lit::Str(s) => Some((bstr(&s.value()), Kind::Text)),
                Lit::Bool(b) => Some((b.value.to_string(), Kind::Bool)),
                Lit::Int(n) if matches!(n.suffix(), "" | "usize" | "u64") => {
                    Some((format!("{}u64", n.base10_parse::<u64>().ok()?), Kind::U64))
                }
                _ => None,
            },
            // Rust match ergonomics borrow primitive payloads. A comparison
            // against an immutable literal reference compares the value.
            Expr::Reference(r) if r.mutability.is_none() && matches!(unparen(&r.expr), Expr::Lit(_)) => self.value(&r.expr, env),
            Expr::Tuple(t) => {
                let items = t.elems.iter().map(|e| self.value(e, env)).collect::<Option<Vec<_>>>()?;
                Some((
                    format!("({})", items.iter().map(|x| x.0.clone()).collect::<Vec<_>>().join(", ")),
                    Kind::Tuple(items.into_iter().map(|x| x.1).collect()),
                ))
            }
            Expr::MethodCall(m) if m.args.is_empty() && m.turbofish.is_none() => {
                let (r, k) = self.value(&m.receiver, env)?;
                match (m.method.to_string().as_str(), k) {
                    ("len", Kind::Slice(_) | Kind::Text) => Some((format!("({r}).len()"), Kind::U64)),
                    ("is_empty", Kind::Slice(_) | Kind::Text) => Some((format!("({r}).is_empty()"), Kind::Bool)),
                    _ => None,
                }
            }
            Expr::Unary(u) if matches!(u.op, UnOp::Not(_)) => Some((format!("!({})", self.boolean(&u.expr, env)?), Kind::Bool)),
            Expr::Binary(b) => {
                let (l, lk) = self.value(&b.left, env)?;
                let (r, rk) = self.value(&b.right, env)?;
                if lk != rk {
                    return None;
                }
                let ok = match b.op {
                    BinOp::And(_) | BinOp::Or(_) => lk == Kind::Bool,
                    BinOp::Eq(_) | BinOp::Ne(_) => lk.equality(),
                    BinOp::Lt(_) | BinOp::Le(_) | BinOp::Gt(_) | BinOp::Ge(_) => lk == Kind::U64,
                    _ => false,
                };
                ok.then(|| (format!("({l} {} {r})", tokens(&b.op)), Kind::Bool))
            }
            Expr::Macro(m) if m.mac.path.is_ident("matches") => {
                let parser = |input: syn::parse::ParseStream| -> syn::Result<(Expr, Pat, Option<Expr>)> {
                    let e = input.parse()?;
                    input.parse::<Token![,]>()?;
                    let p = Pat::parse_multi_with_leading_vert(input)?;
                    let guard = if input.peek(Token![if]) {
                        input.parse::<Token![if]>()?;
                        Some(input.parse()?)
                    } else {
                        None
                    };
                    if input.peek(Token![,]) {
                        input.parse::<Token![,]>()?;
                    }
                    if !input.is_empty() {
                        return Err(input.error("unsupported matches predicate"));
                    }
                    Ok((e, p, guard))
                };
                let (e, p, g) = parser.parse2(m.mac.tokens.clone()).ok()?;
                let (s, k) = self.value(&e, env)?;
                let mut sub = env.clone();
                let pat = self.pattern(&p, &k, &mut sub, &mut BTreeSet::new())?;
                let cond = if let Some(g) = g { format!(" if {}", self.boolean(&g, &sub)?) } else { String::new() };
                Some((format!("(match {s} {{ {pat}{cond} => true, _ => false }})"), Kind::Bool))
            }
            Expr::Match(m) => {
                let (src, k) = self.value(&m.expr, env)?;
                let mut arms = vec![];
                let mut result = None;
                for a in &m.arms {
                    if !a.attrs.is_empty() {
                        return None;
                    }
                    let mut sub = env.clone();
                    let p = self.pattern(&a.pat, &k, &mut sub, &mut BTreeSet::new())?;
                    let cond =
                        if let Some((_, g)) = &a.guard { format!(" if {}", self.boolean(g, &sub)?) } else { String::new() };
                    let (v, ty) = self.value(&a.body, &sub)?;
                    if result.as_ref().is_some_and(|k| k != &ty) {
                        return None;
                    }
                    result = Some(ty);
                    arms.push(format!("{p}{cond} => {v}"));
                }
                Some((format!("(match {src} {{ {} }})", arms.join(", ")), result?))
            }
            _ => None,
        }
    }
    fn boolean(&mut self, e: &Expr, env: &Env) -> Option<String> {
        let (v, k) = self.value(e, env)?;
        (k == Kind::Bool).then_some(v)
    }
    fn variant<'a>(&self, path: &syn::Path, k: &Kind) -> Option<(&Fields, String)> {
        let Kind::Enum(name) = k else { return None };
        if path.leading_colon.is_some()
            || path.segments.len() != 2
            || path.segments.iter().any(|p| !p.arguments.is_none())
            || path.segments[0].ident != name.as_str()
        {
            return None;
        }
        let v = path.segments[1].ident.to_string();
        Some((self.schemas.get(name)?.variants.get(&v)?, v))
    }
    fn pattern(&mut self, p: &Pat, k: &Kind, env: &mut Env, declared: &mut BTreeSet<String>) -> Option<String> {
        match p {
            Pat::Wild(_) => Some("_".into()),
            Pat::Ident(_) => {
                let n = plain_binding(p)?;
                // A bare identifier matching an enum variant could resolve
                // to an imported constant/variant, not a Rust binding.
                if self.ambiguous.contains(&n)
                    || self.schemas.values().any(|s| s.variants.contains_key(&n))
                    || !declared.insert(n.clone())
                {
                    return None;
                }
                let fresh = self.fresh();
                env.insert(n, (fresh.clone(), k.clone()));
                Some(fresh)
            }
            Pat::Lit(l) => {
                let (v, lk) = self.value(&Expr::Lit(l.clone()), env)?;
                (k == &lk).then_some(v)
            }
            Pat::Path(p) if p.qself.is_none() => {
                let (fields, v) = self.variant(&p.path, k)?;
                matches!(fields, Fields::Unit).then(|| format!(".{v}"))
            }
            Pat::Tuple(t) => {
                let Kind::Tuple(ks) = k else { return None };
                if t.elems.len() != ks.len() {
                    return None;
                }
                let parts = t.elems.iter().zip(ks).map(|(p, k)| self.pattern(p, k, env, declared)).collect::<Option<Vec<_>>>()?;
                Some(format!("({})", parts.join(", ")))
            }
            Pat::TupleStruct(t) if t.qself.is_none() => {
                let (Fields::Tuple(ks), v) = self.variant(&t.path, k)? else { return None };
                let ks = ks.clone();
                if t.elems.len() != ks.len() {
                    return None;
                }
                let parts =
                    t.elems.iter().zip(&ks).map(|(p, k)| self.pattern(p, k, env, declared)).collect::<Option<Vec<_>>>()?;
                Some(format!(".{v}({})", parts.join(", ")))
            }
            Pat::Struct(s) if s.qself.is_none() => {
                let (Fields::Named(ks), v) = self.variant(&s.path, k)? else { return None };
                let ks = ks.clone();
                let mut seen = BTreeSet::new();
                let mut parts = vec![];
                for p in &s.fields {
                    let Member::Named(n) = &p.member else { return None };
                    let n = n.to_string();
                    if !seen.insert(n.clone()) {
                        return None;
                    }
                    parts.push(format!("{n}:{}", self.pattern(&p.pat, ks.get(&n)?, env, declared)?));
                }
                if s.rest.is_some() {
                    parts.push("..".into())
                } else if seen.len() != ks.len() {
                    return None;
                }
                Some(format!(".{v}{{{}}}", parts.join(", ")))
            }
            // Rust or-patterns can bind names. Only independently closed
            // alternatives are admitted; do not unify binding identities.
            Pat::Or(p) => {
                let mut parts = vec![];
                for pat in &p.cases {
                    let mut sub = env.clone();
                    let mut names = BTreeSet::new();
                    let q = self.pattern(pat, k, &mut sub, &mut names)?;
                    if !names.is_empty() {
                        return None;
                    }
                    parts.push(q)
                }
                Some(parts.join(" | "))
            }
            _ => None,
        }
    }
    fn slice(&mut self, e: &Expr, env: &Env, iter: bool) -> Option<(String, Kind)> {
        let src = if let Some(m) = method_call(e, "iter", 0) { &*m.receiver } else { if iter { return None } else { e } };
        let (v, k) = self.value(src, env)?;
        let Kind::Slice(n) = k else { return None };
        Some((v, Kind::Enum(n)))
    }
    fn any_all(&mut self, e: &Expr, env: &Env) -> Option<String> {
        let Expr::MethodCall(m) = unparen(e) else { return None };
        let any = m.method == "any";
        if (!any && m.method != "all") || m.args.len() != 1 || m.turbofish.is_some() {
            return None;
        }
        let (src, k) = self.slice(&m.receiver, env, true)?;
        let (cl, names) = plain_closure(&m.args[0], 1)?;
        let v = self.fresh();
        let mut sub = env.clone();
        sub.insert(names[0].clone(), (v.clone(), k));
        let pred = self.boolean(&cl.body, &sub)?;
        Some(format!("(for {v} in {src} {{ if {}({pred}) {{ break {any} }} }} else {{ {} }})", if any { "" } else { "!" }, !any))
    }
    fn statement(&mut self, e: &Expr, env: &Env) -> Option<String> {
        match unparen(e) {
            Expr::Return(r) => Some(format!("return {};", self.boolean(r.expr.as_deref()?, env)?)),
            Expr::Block(b) if b.label.is_none() && b.block.stmts.is_empty() => Some("{}".into()),
            Expr::Match(m) => {
                let (src, k) = self.value(&m.expr, env)?;
                let mut arms = vec![];
                for arm in &m.arms {
                    if !arm.attrs.is_empty() {
                        return None;
                    }
                    let mut sub = env.clone();
                    let p = self.pattern(&arm.pat, &k, &mut sub, &mut BTreeSet::new())?;
                    let cond =
                        if let Some((_, g)) = &arm.guard { format!(" if {}", self.boolean(g, &sub)?) } else { String::new() };
                    let body = self.statement(&arm.body, &sub)?;
                    arms.push(format!("{p}{cond} => {{ {body} }}"))
                }
                Some(format!("match {src} {{ {} }}", arms.join(", ")))
            }
            Expr::ForLoop(l) if l.label.is_none() && l.attrs.is_empty() => {
                let zip = method_call(&l.expr, "zip", 1)?;
                let (a, ak) = self.slice(&zip.receiver, env, true)?;
                let (b, bk) = self.slice(&zip.args[0], env, false)?;
                let Pat::Tuple(pair) = l.pat.as_ref() else { return None };
                if pair.elems.len() != 2 {
                    return None;
                }
                let names = pair.elems.iter().map(plain_binding).collect::<Option<Vec<_>>>()?;
                if names[0] == names[1] {
                    return None;
                }
                let index = self.fresh();
                let left = self.fresh();
                let right = self.fresh();
                let mut sub = env.clone();
                sub.insert(names[0].clone(), (left.clone(), ak));
                sub.insert(names[1].clone(), (right.clone(), bk));
                let body = self.statement(single_tail(&l.body)?, &sub)?;
                Some(format!(
                    "for {index} in 0u64..std.num.min({a}.len(), {b}.len()) {{ let {left}={a}[{index}]; let {right}={b}[{index}]; {body} }}"
                ))
            }
            _ => None,
        }
    }
}

pub(super) fn emit(f: &Found, namespace: &str) -> Option<(String, Vec<String>)> {
    if f.glob_import
        || ["std", "String", "Option", "Vec", "usize", "u64", "bool", "str", "matches"].iter().any(|n| f.local_names.contains(*n))
    {
        return None;
    }
    if f.kind == "method" {
        return emit_entry_walk(f, namespace);
    }
    // Only original local enum VALUE types; no imported/qualified/generic
    // types, receiver effect, aliases, externs or conditional declarations.
    if f.kind != "function" || f.sig.constness.is_some() || f.sig.generics.where_clause.is_some() {
        return None;
    }
    let schemas = f.local_enums.iter().filter_map(|(n, e)| Schema::parse(e).map(|s| (n.clone(), s))).collect();
    let mut l = Lower { schemas, used: BTreeSet::new(), ambiguous: f.local_names.clone(), serial: 0 };
    let mut env = Env::new();
    let mut used_schemas = BTreeSet::new();
    let mut args = vec![];
    for arg in &f.sig.inputs {
        let FnArg::Typed(t) = arg else { return None };
        let n = plain_binding(&t.pat)?;
        let k = l.kind(&t.ty)?;
        if let Kind::Slice(s) | Kind::Enum(s) = &k {
            used_schemas.insert(s.clone());
        }
        if env.contains_key(&n) || !l.used.insert(ident(&n)) {
            return None;
        }
        args.push(format!("{}:{}", ident(&n), k.blood()));
        env.insert(n.clone(), (ident(&n), k));
    }
    if used_schemas.is_empty() {
        return None;
    }
    let ReturnType::Type(_, t) = &f.sig.output else { return None };
    let ret = simple_type(t)?;
    let b = f.body.as_ref()?;
    let (Stmt::Expr(tail, None), prefix) = b.stmts.split_last()? else { return None };
    let mut body = vec![];
    if !prefix.is_empty() && ret != Kind::Bool {
        return None;
    }
    for st in prefix {
        let Stmt::Expr(e, _) = st else { return None };
        body.push(l.statement(e, &env)?)
    }
    let value = if ret == Kind::Bool {
        l.any_all(tail, &env).or_else(|| l.boolean(tail, &env))?
    } else {
        let (v, k) = l.value(tail, &env)?;
        if k != ret {
            return None;
        }
        v
    };
    body.push(value);
    let schemas = used_schemas
        .iter()
        .map(|n| {
            let s = l.schemas.get(n).unwrap();
            debug_assert_eq!(&s.name, n);
            s.emitted.clone()
        })
        .collect::<Vec<_>>()
        .join("\n");
    Some((
        format!(
            "namespace {namespace}\n\n// DRAFT only: {}. Same-module enum schema; translate ownership at the integration boundary.\n{schemas}\npub fn {}({}) -> {} {{\n    {}\n}}\n",
            f.symbol,
            ident(&f.sig.ident.to_string()),
            args.join(", "),
            ret.blood(),
            body.join("\n    ")
        ),
        used_schemas.into_iter().collect(),
    ))
}

// Recognize a closed, schema-backed map entry walk. Rust borrows the entry
// mutably and copies its u64 value. Blood owns the cloned string key before
// inserting or looking it up. Only this exact map state mutation is admitted.
fn integer(e: &Expr) -> Option<u64> {
    let Expr::Lit(l) = unparen(e) else { return None };
    let Lit::Int(n) = &l.lit else { return None };
    matches!(n.suffix(), "" | "usize" | "u64").then(|| n.base10_parse().ok()).flatten()
}
fn direct_field(e: &Expr, name: &str) -> bool {
    matches!(unparen(e),Expr::Field(f) if local_path(&f.base,"self") && matches!(&f.member,Member::Named(n) if n==name))
}
fn is_usize(t: &Type) -> bool {
    matches!(t,Type::Path(p) if p.qself.is_none()&&p.path.is_ident("usize"))
}
fn map_field(st: &ItemStruct, imported: bool) -> Option<String> {
    if !st.attrs.iter().all(harmless) || !st.generics.params.is_empty() || st.generics.where_clause.is_some() {
        return None;
    }
    let syn::Fields::Named(fields) = &st.fields else { return None };
    if fields.named.len() != 1 {
        return None;
    }
    let field = fields.named.first()?;
    if !field.attrs.iter().all(|a| a.path().is_ident("doc")) {
        return None;
    }
    let name = field.ident.as_ref()?.to_string();
    if name != ident(&name) {
        return None;
    }
    let Type::Path(t) = &field.ty else { return None };
    if t.qself.is_some() {
        return None;
    }
    let p = &t.path;
    let segments = &p.segments;
    let local = segments.len() == 1 && segments[0].ident == "BTreeMap" && imported;
    let full = segments.len() == 3
        && segments[0].ident == "std"
        && segments[0].arguments.is_none()
        && segments[1].ident == "collections"
        && segments[1].arguments.is_none()
        && segments[2].ident == "BTreeMap";
    if !local && !full {
        return None;
    }
    let PathArguments::AngleBracketed(args) = &segments.last()?.arguments else { return None };
    if args.args.len() != 2 {
        return None;
    }
    let GenericArgument::Type(Type::Tuple(key)) = &args.args[0] else { return None };
    if key.elems.len() != 2
        || !is_usize(&key.elems[0])
        || !matches!(&key.elems[1],Type::Path(t) if t.qself.is_none()&&t.path.is_ident("String"))
    {
        return None;
    }
    let GenericArgument::Type(val) = &args.args[1] else { return None };
    if !is_usize(val) {
        return None;
    }
    Some(name)
}
fn vec_usize(t: &Type) -> bool {
    let Type::Path(p) = t else { return false };
    if p.qself.is_some() || p.path.leading_colon.is_some() || p.path.segments.len() != 1 || p.path.segments[0].ident != "Vec" {
        return false;
    }
    let PathArguments::AngleBracketed(a) = &p.path.segments[0].arguments else { return false };
    a.args.len() == 1 && matches!(&a.args[0],GenericArgument::Type(t) if is_usize(t))
}
// Extract a single same-typed text binding in every variant alternative.
// The normalized match returns an owned String key, never a borrowed view.
fn common_text_binding(l: &mut Lower, p: &Pat, k: &Kind) -> Option<(String, String)> {
    let p = if let Pat::Paren(p) = p { p.pat.as_ref() } else { p };
    let Pat::Or(alts) = p else { return None };
    let Kind::Enum(ty) = k else { return None };
    let want = l.schemas.get(ty)?.variants.keys().cloned().collect::<BTreeSet<_>>();
    let mut seen = BTreeSet::new();
    let mut arms = vec![];
    let mut name = None;
    for pat in &alts.cases {
        let path = match pat {
            Pat::TupleStruct(t) => &t.path,
            Pat::Struct(s) => &s.path,
            _ => return None,
        };
        let (_, variant) = l.variant(path, k)?;
        if !seen.insert(variant) {
            return None;
        }
        let mut env = Env::new();
        let mut vars = BTreeSet::new();
        let code = l.pattern(pat, k, &mut env, &mut vars)?;
        if vars.len() != 1 {
            return None;
        }
        let var = vars.iter().next()?.clone();
        if name.as_ref().is_some_and(|n| n != &var) {
            return None;
        }
        let (rust, kind) = env.get(&var)?;
        if *kind != Kind::Text {
            return None;
        }
        name = Some(var);
        arms.push(format!("{code} => {rust}.clone()"));
    }
    if seen != want {
        return None;
    }
    Some((name?, arms.join(", ")))
}
fn emit_entry_walk(f: &Found, ns: &str) -> Option<(String, Vec<String>)> {
    if f.sig.constness.is_some() || f.sig.generics.where_clause.is_some() || f.trait_ledger_alias.is_some() {
        return None;
    }
    let (owner, _) = f.symbol.rsplit_once("::")?;
    if owner.contains("::") {
        return None;
    }
    let st = f.local_structs.get(owner)?;
    let field = map_field(st, f.btree_map_imported)?;
    if f.sig.inputs.len() != 2 {
        return None;
    }
    let FnArg::Receiver(rec) = &f.sig.inputs[0] else { return None };
    if rec.reference.is_none() || rec.mutability.is_none() || rec.colon_token.is_some() {
        return None;
    }
    let FnArg::Typed(arg) = &f.sig.inputs[1] else { return None };
    let parts = plain_binding(&arg.pat)?;
    let ReturnType::Type(_, ret) = &f.sig.output else { return None };
    if !vec_usize(ret) {
        return None;
    }
    let schemas = f.local_enums.iter().filter_map(|(n, e)| Schema::parse(e).map(|s| (n.clone(), s))).collect();
    let mut l = Lower { schemas, used: BTreeSet::new(), ambiguous: f.local_names.clone(), serial: 0 };
    let k = l.kind(&arg.ty)?;
    let Kind::Slice(en) = k else { return None };
    let kind = Kind::Enum(en.clone());
    let [Stmt::Local(at), Stmt::Local(order), Stmt::Expr(Expr::ForLoop(loop_), _), Stmt::Expr(tail, None)] =
        f.body.as_ref()?.stmts.as_slice()
    else {
        return None;
    };
    let (at, start) = exact_init(at, true)?;
    let start = integer(start)?;
    let (order, out_init) = exact_init(order, true)?;
    let Expr::Call(cap) = unparen(out_init) else { return None };
    if !exact_path(&cap.func, "Vec", "with_capacity")
        || cap.args.len() != 1
        || !local_path(&method_call(&cap.args[0], "len", 0)?.receiver, &parts)
    {
        return None;
    }
    if !local_path(tail, &order) || !local_path(&loop_.expr, &parts) || loop_.label.is_some() || !loop_.attrs.is_empty() {
        return None;
    }
    let part = plain_binding(&loop_.pat)?;
    // All state names must be distinct. In particular a loop parameter must
    // not shadow the outer counter or map owner.
    let base = [parts.clone(), at.clone(), order.clone(), part.clone()];
    if base.iter().collect::<BTreeSet<_>>().len() != base.len() {
        return None;
    }
    let [Stmt::Local(bind), Stmt::Local(next), Stmt::Expr(Expr::Assign(assign), _), Stmt::Expr(push, _)] =
        loop_.body.stmts.as_slice()
    else {
        return None;
    };
    let init = bind.init.as_ref()?;
    if init.diverge.is_some() || !local_path(&init.expr, &part) {
        return None;
    }
    let (name, arms) = common_text_binding(&mut l, &bind.pat, &kind)?;
    let (next, next_init) = exact_init(next, false)?;
    let Expr::Binary(add) = unparen(next_init) else { return None };
    if !matches!(add.op, BinOp::Add(_))
        || integer(&add.right)? != 1
        || !direct_field(&method_call(&add.left, "len", 0)?.receiver, &field)
    {
        return None;
    }
    let all_names = [&parts, &at, &order, &part, &name, &next];
    if all_names.iter().collect::<BTreeSet<_>>().len() != all_names.len() {
        return None;
    }
    if !local_path(&assign.left, &at) {
        return None;
    }
    let Expr::Unary(deref) = unparen(&assign.right) else { return None };
    if !matches!(deref.op, UnOp::Deref(_)) {
        return None;
    }
    let insert = method_call(&deref.expr, "or_insert", 1)?;
    if !local_path(&insert.args[0], &next) {
        return None;
    }
    let entry = method_call(&insert.receiver, "entry", 1)?;
    if !direct_field(&entry.receiver, &field) {
        return None;
    }
    let Expr::Tuple(key) = unparen(&entry.args[0]) else { return None };
    if key.elems.len() != 2
        || !local_path(&key.elems[0], &at)
        || !local_path(&method_call(&key.elems[1], "clone", 0)?.receiver, &name)
    {
        return None;
    }
    let push = method_call(push, "push", 1)?;
    if !local_path(&push.receiver, &order) {
        return None;
    }
    let Expr::If(i) = unparen(&push.args[0]) else { return None };
    let yes = integer(single_tail(&i.then_branch)?)?;
    let otherwise = &i.else_branch.as_ref()?.1;
    let otherwise = if let Expr::Block(b) = unparen(otherwise) {
        if b.label.is_some() {
            return None;
        }
        single_tail(&b.block)?
    } else {
        unparen(otherwise)
    };
    if !local_path(otherwise, &at) {
        return None;
    }
    // Closed predicate, no side-effecting external calls and no state access.
    let receiver = l.fresh();
    let sequence = l.fresh();
    let counter = l.fresh();
    let output = l.fresh();
    let item = l.fresh();
    let kname = l.fresh();
    let next_id = l.fresh();
    let map_key = l.fresh();
    let hit = l.fresh();
    let mut env = Env::new();
    env.insert(part, (item.clone(), kind));
    let pred = l.boolean(&i.cond, &env)?;
    let schema = &l.schemas.get(&en)?.emitted;
    Some((
        format!(
            "namespace {ns}\n\n// DRAFT only: {}. Rust &mut self is an explicit mut receiver parameter.\n{schema}\npub struct {owner} {{ {field}:std.BTreeMap<(u64,str),u64> }}\npub fn {}(mut {receiver}:{owner}, {sequence}:[{en}]) -> Vec<u64> {{\n    let {counter}={start}u64; let {output}:Vec<u64>=[];\n    for {item} in {sequence} {{\n        let {kname}=match {item} {{ {arms} }};\n        let {next_id}={receiver}.{field}.len()+1u64;\n        let {map_key}=({counter},{kname});\n        if {receiver}.{field}.get_cloned({map_key}) is .Some({hit}) {{ {counter}={hit} }} else {{ {receiver}.{field}.insert({map_key},{next_id}); {counter}={next_id} }};\n        {output}.push(if {pred} {{ {yes}u64 }} else {{ {counter} }})\n    }}; {output}\n}}\n",
            f.symbol,
            ident(&f.sig.ident.to_string())
        ),
        vec![en, owner.into()],
    ))
}
