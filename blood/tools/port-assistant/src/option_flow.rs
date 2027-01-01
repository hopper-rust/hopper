//! Closed Option<String> flow lowering with exact local helper resolution.
//! No general Rust borrow checker: the admitted operations are read-only
//! and all extracted string pieces are owned at the Blood scope boundary.
use super::*;

#[derive(Clone, Debug, PartialEq, Eq)]
enum Kind {
    Str,
    Bool,
    Pair,
    OptStr,
    OptPair,
}
impl Kind {
    fn inner(&self) -> Option<Self> {
        match self {
            Self::OptStr => Some(Self::Str),
            Self::OptPair => Some(Self::Pair),
            _ => None,
        }
    }
    fn blood(&self) -> &'static str {
        match self {
            Self::Str => "str",
            Self::Bool => "bool",
            Self::Pair => "(str,str)",
            Self::OptStr => "Option<str>",
            Self::OptPair => "Option<(str,str)>",
        }
    }
    fn none(&self) -> String {
        format!("Option.None<{}>", self.inner().unwrap().blood())
    }
    fn some(&self, code: &str) -> String {
        format!("Option.Some<{}>({code})", self.inner().unwrap().blood())
    }
}
type Env = BTreeMap<String, (String, Kind)>;
struct Lower<'a> {
    owner: &'a Found,
    ns: &'a str,
    used: BTreeSet<String>,
    serial: usize,
    dependencies: BTreeMap<String, String>,
    upper: bool,
}
fn str_type(t: &Type) -> bool {
    matches!(t,Type::Reference(r) if r.mutability.is_none()&&matches!(r.elem.as_ref(),Type::Path(p) if p.qself.is_none()&&p.path.is_ident("str")))
        || matches!(t,Type::Path(p) if p.qself.is_none()&&p.path.is_ident("String"))
}
fn opt_string(t: &Type) -> bool {
    let Type::Path(p) = t else { return false };
    if p.qself.is_some() || p.path.leading_colon.is_some() || p.path.segments.len() != 1 || p.path.segments[0].ident != "Option" {
        return false;
    }
    let PathArguments::AngleBracketed(a) = &p.path.segments[0].arguments else { return false };
    a.args.len() == 1 && matches!(&a.args[0],GenericArgument::Type(Type::Path(t)) if t.qself.is_none()&&t.path.is_ident("String"))
}
fn literal(e: &Expr) -> Option<String> {
    let Expr::Lit(l) = unparen(e) else { return None };
    match &l.lit {
        Lit::Str(s) => Some(s.value()),
        Lit::Char(c) => Some(c.value().to_string()),
        _ => None,
    }
}
fn plain_closure0(e: &Expr) -> Option<&Expr> {
    let Expr::Closure(c) = unparen(e) else { return None };
    if c.capture.is_some()
        || c.asyncness.is_some()
        || c.movability.is_some()
        || c.constness.is_some()
        || c.lifetimes.is_some()
        || !matches!(c.output, ReturnType::Default)
        || !c.inputs.is_empty()
    {
        return None;
    }
    Some(&c.body)
}
fn closure_one(e: &Expr) -> Option<(&Expr, Option<String>)> {
    let Expr::Closure(c) = unparen(e) else { return None };
    if c.capture.is_some()
        || c.asyncness.is_some()
        || c.movability.is_some()
        || c.constness.is_some()
        || c.lifetimes.is_some()
        || !matches!(c.output, ReturnType::Default)
        || c.inputs.len() != 1
    {
        return None;
    }
    let p = c.inputs.first()?;
    Some((&c.body, if matches!(p, Pat::Wild(_)) { None } else { Some(plain_binding(p)?) }))
}
fn pat_some(p: &Pat) -> Option<&Pat> {
    let Pat::TupleStruct(t) = p else { return None };
    if t.qself.is_some() || !t.path.is_ident("Some") || t.elems.len() != 1 {
        return None;
    }
    t.elems.first()
}
fn pat_none(p: &Pat) -> bool {
    matches!(p,Pat::Ident(i) if i.ident=="None"&&i.by_ref.is_none()&&i.mutability.is_none()&&i.subpat.is_none())
        || matches!(p,Pat::Path(p) if p.qself.is_none()&&p.path.is_ident("None"))
}
fn char_predicate(e: &Expr) -> Option<&'static str> {
    let Expr::Closure(c) = unparen(e) else { return None };
    if c.inputs.len() != 1
        || c.capture.is_some()
        || c.constness.is_some()
        || c.asyncness.is_some()
        || c.movability.is_some()
        || c.lifetimes.is_some()
        || !matches!(c.output, ReturnType::Default)
    {
        return None;
    }
    let p = match &c.inputs[0] {
        Pat::Type(t) if matches!(t.ty.as_ref(),Type::Path(p) if p.qself.is_none()&&p.path.is_ident("char")) => t.pat.as_ref(),
        p => p,
    };
    let name = plain_binding(p)?;
    let m = method_call(&c.body, "is_ascii_digit", 0)?;
    local_path(&m.receiver, &name).then_some("is_ascii_digit")
}
impl Lower<'_> {
    fn fresh(&mut self) -> String {
        loop {
            let n = format!("hopper_opt_{}", self.serial);
            self.serial += 1;
            if self.used.insert(n.clone()) {
                return n;
            }
        }
    }
    fn maybe_binding(&mut self, p: &Pat, k: &Kind, env: &mut Env) -> Option<String> {
        match p {
            Pat::Wild(_) => Some("_".into()),
            Pat::Ident(_) => {
                let n = plain_binding(p)?;
                // An imported lower-case constant is a constant pattern in
                // Rust; don't mistakenly give it a fresh binding.
                if self.owner.local_names.contains(&n) || self.owner.local_functions.contains_key(&n) {
                    return None;
                }
                let v = self.fresh();
                env.insert(n, (v.clone(), k.clone()));
                Some(v)
            }
            Pat::Tuple(t) if *k == Kind::Pair && t.elems.len() == 2 => {
                let a = self.maybe_binding(&t.elems[0], &Kind::Str, env)?;
                let b = self.maybe_binding(&t.elems[1], &Kind::Str, env)?;
                Some(format!("({a},{b})"))
            }
            _ => None,
        }
    }
    fn one(&mut self, e: &Expr, env: &Env, want: Kind, allow_try: bool) -> Option<String> {
        let (s, k) = self.value(e, env, allow_try)?;
        (k == want).then_some(s)
    }
    fn opt_child(&mut self, e: &Expr, env: &Env, allow_try: bool) -> Option<(String, Kind)> {
        let (s, k) = self.value(e, env, allow_try)?;
        k.inner()?;
        Some((s, k))
    }
    fn value(&mut self, e: &Expr, env: &Env, allow_try: bool) -> Option<(String, Kind)> {
        match unparen(e) {
            Expr::Path(p) if p.qself.is_none() => {
                let n = p.path.get_ident()?.to_string();
                env.get(&n).cloned().or_else(|| (n == "None").then(|| (Kind::OptStr.none(), Kind::OptStr)))
            }
            Expr::Lit(l) => match &l.lit {
                Lit::Str(s) => Some((bstr(&s.value()), Kind::Str)),
                Lit::Bool(b) => Some((b.value.to_string(), Kind::Bool)),
                _ => None,
            },
            Expr::Unary(u) if matches!(u.op, UnOp::Not(_)) => {
                Some((format!("!({})", self.one(&u.expr, env, Kind::Bool, allow_try)?), Kind::Bool))
            }
            Expr::Binary(b) => {
                let (l, lk) = self.value(&b.left, env, allow_try)?;
                let (r, rk) = self.value(&b.right, env, allow_try)?;
                if lk != rk {
                    return None;
                }
                let eq = matches!(b.op, BinOp::Eq(_) | BinOp::Ne(_)) && matches!(lk, Kind::Str | Kind::Bool | Kind::OptStr);
                let logic = matches!(b.op, BinOp::And(_) | BinOp::Or(_)) && lk == Kind::Bool;
                (eq || logic).then(|| (format!("({l} {} {r})", tokens(&b.op)), Kind::Bool))
            }
            Expr::Try(t) if allow_try => {
                let (v, k) = self.opt_child(&t.expr, env, allow_try)?;
                let inner = k.inner()?;
                let n = self.fresh();
                Some((format!("(match {v} {{ .Some({n}) => {n}.clone(), .None => return {} }})", Kind::OptStr.none()), inner))
            }
            Expr::MethodCall(m) => self.method(m, env, allow_try),
            Expr::Macro(m) if m.mac.path.is_ident("format") => Some((self.format(m, env, allow_try)?, Kind::Str)),
            Expr::Call(c) => {
                let name = path_local(&c.func)?;
                if c.args.len() != 1 || env.contains_key(&name) || name != ident(&name) {
                    return None;
                }
                // Into's target type is not syntactically determined in
                // arbitrary chains. Here only Some(...into()) in the proven
                // Option<String> result is assigned String's conversion.
                if name == "Some" {
                    let value = if let Some(into) = method_call(&c.args[0], "into", 0) {
                        format!("({}).clone()", self.one(&into.receiver, env, Kind::Str, allow_try)?)
                    } else {
                        self.one(&c.args[0], env, Kind::Str, allow_try)?
                    };
                    return Some((Kind::OptStr.some(&value), Kind::OptStr));
                }
                if self.owner.local_names.contains(&name) {
                    return None;
                }
                let v = self.one(&c.args[0], env, Kind::Str, allow_try)?;
                let helper = self.owner.local_functions.get(&name)?;
                // Only one exact same-module, one-string Option<String>
                // helper. Reuse the actual existing drafter, with further
                // local resolution disabled (recursion and cycles refuse).
                if helper.sig.ident == self.owner.sig.ident || helper.sig.inputs.len() != 1 {
                    return None;
                }
                let FnArg::Typed(a) = &helper.sig.inputs[0] else { return None };
                if !str_type(&a.ty) || !matches!(&helper.sig.output,ReturnType::Type(_,t) if opt_string(t)) {
                    return None;
                }
                if !self.dependencies.contains_key(&name) {
                    let mut f = self.owner.clone();
                    f.symbol = name.clone();
                    f.sig = helper.sig.clone();
                    f.span = helper.span();
                    f.body = Some((*helper.block).clone());
                    f.attrs = helper.attrs.clone();
                    f.local_functions = std::rc::Rc::new(BTreeMap::new());
                    let d = draft(&f, self.ns);
                    if d.status != "draft" || !d.supporting_types.is_empty() || !d.supporting_functions.is_empty() {
                        return None;
                    }
                    let code = d.blood?;
                    let prefix = format!("namespace {}\n", self.ns);
                    let body = code.strip_prefix(&prefix)?.to_owned();
                    // Accept a helper that emitted exactly its own declaration.
                    // Extra generated support types/functions need an explicit
                    // bundle dependency identity, not inferred text renaming.
                    let expected = format!("pub fn {}(", name);
                    let declarations = body
                        .lines()
                        .filter(|line| line.starts_with("pub fn ") || line.starts_with("priv fn "))
                        .collect::<Vec<_>>();
                    if declarations.len() != 1 || !declarations[0].starts_with(&expected) {
                        return None;
                    }

                    // Assembly is exact and same namespace; no textual
                    // renaming/rebinding. The original helper name is kept.
                    self.dependencies.insert(name.clone(), body);
                }
                Some((format!("{}.{name}({v})", self.ns), Kind::OptStr))
            }
            Expr::Match(m) => {
                let (s, k) = self.opt_child(&m.expr, env, allow_try)?;
                let inner = k.inner()?;
                let mut arms = vec![];
                let mut ret = None;
                let mut saw_some = false;
                let mut saw_none = false;
                for a in &m.arms {
                    if a.guard.is_some() || !a.attrs.is_empty() {
                        return None;
                    }
                    let mut sub = env.clone();
                    let p = if let Some(p) = pat_some(&a.pat) {
                        if saw_some {
                            return None;
                        }
                        saw_some = true;
                        format!(".Some({})", self.maybe_binding(p, &inner, &mut sub)?)
                    } else if pat_none(&a.pat) {
                        if saw_none {
                            return None;
                        }
                        saw_none = true;
                        ".None".into()
                    } else {
                        return None;
                    };
                    let (v, k) = self.value(&a.body, &sub, allow_try)?;
                    if ret.as_ref().is_some_and(|r| r != &k) {
                        return None;
                    }
                    ret = Some(k);
                    arms.push(format!("{p} => {v}"))
                }
                if !saw_some || !saw_none {
                    return None;
                }
                Some((format!("(match {s} {{ {} }})", arms.join(", ")), ret?))
            }
            Expr::Block(b) if b.label.is_none() => self.value(single_tail(&b.block)?, env, allow_try),
            _ => None,
        }
    }
    fn method(&mut self, m: &ExprMethodCall, env: &Env, allow_try: bool) -> Option<(String, Kind)> {
        if m.turbofish.is_some() {
            return None;
        }
        let n = m.method.to_string();
        // split/rsplit nonempty char followed by next is total. No general
        // iterator state is guessed, nor omitted trailing empty fields.
        if n == "next" && m.args.is_empty() {
            let (src, delim, rev) = split_first(&Expr::MethodCall(m.clone())).map(|(s, d, r)| (s.clone(), d, r))?;
            let s = self.one(&src, env, Kind::Str, allow_try)?;
            let tmp = self.fresh();
            let val = self.fresh();
            let dir = if rev { "rsplit_once" } else { "split_once" };
            let side = if rev { "after" } else { "before" };
            return Some((
                format!(
                    "({{let {tmp}={s};match try std.text.{dir}({tmp},{}) {{.Ok{{value:{val}}} => {}, .Err{{..}} => {}}}}})",
                    bstr(&delim.to_string()),
                    Kind::OptStr.some(&format!("{val}.{side}")),
                    Kind::OptStr.some(&format!("{tmp}.clone()"))
                ),
                Kind::OptStr,
            ));
        }
        if n == "find_map" && m.args.len() == 1 {
            let iter = method_call(&m.receiver, "iter", 0)?;
            let Expr::Array(values) = unparen(&iter.receiver) else { return None };
            let list = values
                .elems
                .iter()
                .map(|e| {
                    let Expr::Lit(l) = unparen(e) else { return None };
                    let Lit::Str(s) = &l.lit else { return None };
                    Some(bstr(&s.value()))
                })
                .collect::<Option<Vec<_>>>()?;
            if list.is_empty() {
                return None;
            }
            let (cl, vars) = plain_closure(&m.args[0], 1)?;
            let tmp = self.fresh();
            let found = self.fresh();
            let mut sub = env.clone();
            sub.insert(vars[0].clone(), (tmp.clone(), Kind::Str));
            let v = self.one(&cl.body, &sub, Kind::OptStr, false)?;
            return Some((
                format!(
                    "(for {tmp} in [{}] {{match {v} {{.Some({found})=>break {},.None=>{{}}}}}} else {{{}}})",
                    list.join(", "),
                    Kind::OptStr.some(&format!("{found}.clone()")),
                    Kind::OptStr.none()
                ),
                Kind::OptStr,
            ));
        }
        let (r, k) = self.value(&m.receiver, env, allow_try)?;
        match (n.as_str(), k, m.args.len()) {
            ("split_once" | "rsplit_once", Kind::Str, 1) => {
                let pat = literal(&m.args[0])?;
                if pat.is_empty() {
                    return None;
                }
                let v = self.fresh();
                Some((
                    format!(
                        "(match try std.text.{n}({r},{}) {{ .Ok{{value:{v}}} => {}, .Err{{..}} => {} }})",
                        bstr(&pat),
                        Kind::OptPair.some(&format!("({v}.before,{v}.after)")),
                        Kind::OptPair.none()
                    ),
                    Kind::OptPair,
                ))
            }
            ("strip_prefix" | "strip_suffix", Kind::Str, 1) => {
                let p =
                    if let Some(p) = literal(&m.args[0]) { bstr(&p) } else { self.one(&m.args[0], env, Kind::Str, allow_try)? };
                let v = self.fresh();
                Some((
                    format!(
                        "(match try ({r}).{n}({p}) {{ .Ok{{value:{v}}} => {}, .Err{{..}} => {} }})",
                        Kind::OptStr.some(&v),
                        Kind::OptStr.none()
                    ),
                    Kind::OptStr,
                ))
            }
            ("filter", Kind::OptStr, 1) => {
                let (c, name) = closure_one(&m.args[0])?;
                let v = self.fresh();
                let mut sub = env.clone();
                if let Some(name) = name {
                    sub.insert(name, (v.clone(), Kind::Str));
                }
                let p = self.one(c, &sub, Kind::Bool, false)?;
                Some((
                    format!(
                        "(match {r} {{ .Some({v})=>if {p} {{{}}}else{{{}}}, .None=>{} }})",
                        Kind::OptStr.some(&format!("{v}.clone()")),
                        Kind::OptStr.none(),
                        Kind::OptStr.none()
                    ),
                    Kind::OptStr,
                ))
            }
            ("map", Kind::OptStr, 1) => {
                if exact_path(&m.args[0], "str", "to_string") {
                    return Some((r, Kind::OptStr));
                }
                let (cl, names) = plain_closure(&m.args[0], 1)?;
                let v = self.fresh();
                let mut sub = env.clone();
                sub.insert(names[0].clone(), (v.clone(), Kind::Str));
                let code = self.one(&cl.body, &sub, Kind::Str, false)?;
                Some((
                    format!("(match {r} {{.Some({v})=>{},.None=>{}}})", Kind::OptStr.some(&code), Kind::OptStr.none()),
                    Kind::OptStr,
                ))
            }
            ("or", Kind::OptStr, 1) => {
                let right = self.one(&m.args[0], env, Kind::OptStr, allow_try)?;
                let a = self.fresh();
                let b = self.fresh();
                let v = self.fresh();
                Some((
                    format!(
                        "({{let {a}={r};let {b}={right};match {a} {{.Some({v})=>{},.None=>{b}}}}})",
                        Kind::OptStr.some(&format!("{v}.clone()"))
                    ),
                    Kind::OptStr,
                ))
            }
            ("or_else", Kind::OptStr, 1) => {
                let cl = plain_closure0(&m.args[0])?;
                let code = self.one(cl, env, Kind::OptStr, false)?;
                let v = self.fresh();
                Some((
                    format!("(match {r} {{.Some({v})=>{},.None=>{code}}})", Kind::OptStr.some(&format!("{v}.clone()"))),
                    Kind::OptStr,
                ))
            }
            ("is_empty", Kind::Str, 0) => Some((format!("({r}).is_empty()"), Kind::Bool)),
            ("starts_with" | "ends_with", Kind::Str, 1) => {
                if n == "starts_with" && exact_path(&m.args[0], "char", "is_uppercase") {
                    self.upper = true;
                    let c = self.fresh();
                    return Some((
                        format!("(for {c} in ({r}).chars() {{break {}_uppercase({c})}}else{{false}})", self.upper_name()),
                        Kind::Bool,
                    ));
                }
                let p =
                    if let Some(p) = literal(&m.args[0]) { bstr(&p) } else { self.one(&m.args[0], env, Kind::Str, allow_try)? };
                Some((format!("({r}).{n}({p})"), Kind::Bool))
            }
            ("trim_end_matches", Kind::Str, 1) => {
                let tmp = self.fresh();
                let cp = self.fresh();
                let i = self.fresh();
                let end = self.fresh();
                let test = if char_predicate(&m.args[0]).is_some() {
                    format!("({cp}>=48u32&&{cp}<=57u32)")
                } else {
                    let Expr::Lit(l) = unparen(&m.args[0]) else { return None };
                    let Lit::Char(c) = &l.lit else { return None };
                    format!("({cp}=={}u32)", c.value() as u32)
                };
                let w = format!("if {cp}<128u32{{1u64}}else if {cp}<2048u32{{2u64}}else if {cp}<65536u32{{3u64}}else{{4u64}}");
                Some((
                    format!(
                        "({{let {tmp}={r};let {end}=0u64;for ({i},{cp}) in {tmp}.char_indices() {{if !{test}{{{end}={i}+({w})}}}};{tmp}[0u64..{end}].clone()}})"
                    ),
                    Kind::Str,
                ))
            }
            ("to_ascii_lowercase", Kind::Str, 0) => Some((format!("std.text.ascii_lower_str({r})"), Kind::Str)),
            ("to_string" | "to_owned" | "clone", Kind::Str, 0) => Some((format!("({r}).clone()"), Kind::Str)),
            ("replace", Kind::Str, 2) => {
                let p = literal(&m.args[0])?;
                if p.is_empty() {
                    return None;
                }
                let v = self.one(&m.args[1], env, Kind::Str, allow_try)?;
                Some((format!("({r}).replace({},{v})", bstr(&p)), Kind::Str))
            }
            _ => None,
        }
    }
    fn format(&mut self, m: &ExprMacro, env: &Env, allow_try: bool) -> Option<String> {
        let args = Punctuated::<Expr, Comma>::parse_terminated.parse2(m.mac.tokens.clone()).ok()?;
        let Expr::Lit(f) = unparen(args.first()?) else { return None };
        let Lit::Str(f) = &f.lit else { return None };
        let value = f.value();
        let mut chars = value.chars().peekable();
        let mut idx = 1;
        let mut out = String::from("\"");
        let mut plain = String::new();
        let flush = |out: &mut String, plain: &mut String| {
            let b = bstr(plain);
            out.push_str(&b[1..b.len() - 1]);
            plain.clear()
        };
        while let Some(c) = chars.next() {
            match c {
                '{' if chars.peek() == Some(&'{') => {
                    chars.next();
                    plain.push('{')
                }
                '}' if chars.peek() == Some(&'}') => {
                    chars.next();
                    plain.push('}')
                }
                '{' => {
                    let mut key = String::new();
                    loop {
                        let c = chars.next()?;
                        if c == '}' {
                            break;
                        }
                        key.push(c)
                    }
                    let code = if key.is_empty() {
                        let val = self.one(args.iter().nth(idx)?, env, Kind::Str, allow_try)?;
                        idx += 1;
                        val
                    } else {
                        let (v, k) = env.get(&key)?;
                        if *k != Kind::Str {
                            return None;
                        }
                        v.clone()
                    };
                    flush(&mut out, &mut plain);
                    out.push_str(&format!("${{{code}}}"));
                }
                '}' => return None,
                c => plain.push(c),
            }
        }
        if idx != args.len() {
            return None;
        }
        flush(&mut out, &mut plain);
        out.push('"');
        Some(out)
    }
    fn upper_name(&self) -> String {
        format!("hopper_option_{}", ident(&self.owner.sig.ident.to_string()))
    }
    fn upper_source(&self) -> String {
        let mut spans: Vec<(u32, u32)> = vec![];
        for n in 0u32..=0x10ffff {
            if !char::from_u32(n).is_some_and(char::is_uppercase) {
                continue;
            }
            if let Some(last) = spans.last_mut() {
                if last.1 + 1 == n {
                    last.1 = n;
                    continue;
                }
            }
            spans.push((n, n))
        }
        let data = spans.iter().map(|(a, b)| format!("({a}u32,{b}u32)")).collect::<Vec<_>>().join(",");
        let n = self.upper_name();
        format!(
            "priv fn {n}_uppercase(c:u32)->bool{{let ranges:[(u32,u32);{}]=[{data}];let lo=0u64;let hi=ranges.len();while lo<hi{{let mid=lo+(hi-lo)/2u64;let row=ranges[mid];if c<row.0{{hi=mid}}else if c>row.1{{lo=mid+1u64}}else{{return true}}}};false}}\n",
            spans.len()
        )
    }
    // Flatten Rust if-let chains without losing scope or short circuit.
    fn conditions<'a>(e: &'a Expr, out: &mut Vec<&'a Expr>) {
        if let Expr::Binary(b) = unparen(e) {
            if matches!(b.op, BinOp::And(_)) {
                Self::conditions(&b.left, out);
                Self::conditions(&b.right, out);
                return;
            }
        }
        out.push(e)
    }
    fn conditional(&mut self, conds: &[&Expr], env: &Env, body: &Block) -> Option<String> {
        let Some((first, rest)) = conds.split_first() else { return self.block(body, env, false) };
        if let Expr::Let(l) = unparen(first) {
            let p = pat_some(&l.pat)?;
            let (v, k) = self.opt_child(&l.expr, env, true)?;
            let inner = k.inner()?;
            let mut sub = env.clone();
            let pattern = self.maybe_binding(p, &inner, &mut sub)?;
            let next = self.conditional(rest, &sub, body)?;
            return Some(format!("match {v} {{ .Some({pattern})=> {next}, .None=>{{}} }}"));
        }
        let cond = self.one(first, env, Kind::Bool, true)?;
        let next = self.conditional(rest, env, body)?;
        Some(format!("if {cond} {{ {next} }}"))
    }
    fn block(&mut self, b: &Block, env: &Env, want_tail: bool) -> Option<String> {
        let mut env = env.clone();
        let mut lines = vec![];
        let mut tail = false;
        for (i, st) in b.stmts.iter().enumerate() {
            match st {
                Stmt::Local(l) => {
                    if !l.attrs.is_empty() {
                        return None;
                    }
                    let name = plain_binding(&l.pat)?;
                    let init = l.init.as_ref()?;
                    if init.diverge.is_some() {
                        return None;
                    }
                    let (v, k) = self.value(&init.expr, &env, true)?;
                    let tmp = self.fresh();
                    lines.push(format!("let {tmp}={v};"));
                    env.insert(name, (tmp, k));
                }
                Stmt::Expr(Expr::If(i), _) => {
                    if i.else_branch.is_some() {
                        return None;
                    }
                    let mut conds = vec![];
                    Self::conditions(&i.cond, &mut conds);
                    lines.push(self.conditional(&conds, &env, &i.then_branch)?);
                }
                Stmt::Expr(Expr::Return(r), _) => {
                    let v = self.one(r.expr.as_deref()?, &env, Kind::OptStr, true)?;
                    lines.push(format!("return {v};"));
                    tail = true;
                    if i + 1 != b.stmts.len() {
                        return None;
                    }
                }
                Stmt::Expr(e, None) if want_tail && i + 1 == b.stmts.len() => {
                    lines.push(self.one(e, &env, Kind::OptStr, true)?);
                    tail = true;
                }
                _ => return None,
            }
        }
        if want_tail && !tail {
            return None;
        }
        Some(format!("{{\n    {}\n}}", lines.join("\n    ")))
    }
}

pub(super) fn emit(f: &Found, ns: &str) -> Option<(String, Vec<String>)> {
    if f.kind != "function"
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
    // Only the real prelude types and standard operations. A same module
    // alias/import/macro named like these makes resolution ambiguous.
    if ["String", "Option", "Some", "None", "str", "char", "format", "std", "usize"].iter().any(|n| f.local_names.contains(*n)) {
        return None;
    }
    let ReturnType::Type(_, ret) = &f.sig.output else { return None };
    if !opt_string(ret) {
        return None;
    }
    let mut l = Lower { owner: f, ns, used: BTreeSet::new(), serial: 0, dependencies: BTreeMap::new(), upper: false };
    let mut env = Env::new();
    let mut args = vec![];
    for arg in &f.sig.inputs {
        let FnArg::Typed(a) = arg else { return None };
        if !str_type(&a.ty) {
            return None;
        }
        let name = plain_binding(&a.pat)?;
        let v = l.fresh();
        if env.insert(name, (v.clone(), Kind::Str)).is_some() {
            return None;
        }
        args.push(format!("{v}:str"))
    }
    if args.is_empty() {
        return None;
    }
    let body = l.block(f.body.as_ref()?, &env, true)?;
    if l.upper
        && (f.local_functions.contains_key(&format!("{}_uppercase", l.upper_name()))
            || f.local_names.contains(&format!("{}_uppercase", l.upper_name())))
    {
        return None;
    }
    let upper = if l.upper { l.upper_source() } else { String::new() };
    let deps = l.dependencies.values().cloned().collect::<Vec<_>>().join("\n");
    Some((
        format!(
            "namespace {ns}\n\n// DRAFT only: {}. Closed Option flow with owned string pieces.\n{upper}{deps}\npub fn {}({}) -> Option<str> {body}\n",
            f.symbol,
            ident(&f.sig.ident.to_string()),
            args.join(", ")
        ),
        l.dependencies.into_keys().collect(),
    ))
}
