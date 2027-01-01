//! Composable, fail-closed rules for read-only Rust string iterator predicates.
//! This is intentionally not a generic closure/borrow translator. Rust names are
//! bound to fresh Blood names, including in nested closures and let-else blocks.
use super::*;

type Bindings = BTreeMap<String, String>;

struct TextRules<'a> {
    env: &'a E,
    used: BTreeSet<String>,
    serial: usize,
}

impl<'a> TextRules<'a> {
    fn new(env: &'a E) -> Self {
        Self { env, used: env.env.keys().chain(env.constants.keys()).map(|s| ident(s)).collect(), serial: 0 }
    }
    fn fresh(&mut self) -> String {
        loop {
            let n = format!("hopper_text_it_{}", self.serial);
            self.serial += 1;
            if self.used.insert(n.clone()) {
                return n;
            }
        }
    }
    fn text(&self, e: &Expr, bindings: &Bindings) -> Option<String> {
        match unparen(e) {
            Expr::Lit(l) => {
                if let Lit::Str(s) = &l.lit {
                    Some(bstr(&s.value()))
                } else {
                    None
                }
            }
            Expr::Path(p) => {
                if p.qself.is_some() || p.path.segments.len() != 1 || p.path.leading_colon.is_some() {
                    return None;
                }
                let name = p.path.get_ident()?.to_string();
                bindings.get(&name).cloned().or_else(|| (self.env.env.get(&name) == Some(&K::Str)).then(|| ident(&name)))
            }
            Expr::MethodCall(m) if method_call(e, "trim", 0).is_some() => {
                Some(self.env.rust_trim(&self.text(&m.receiver, bindings)?, "trim"))
            }
            _ => None,
        }
    }

    // All accepted expressions are read-only. Never erase a side effect
    // to model a short circuit, a closure return, Result error, or None.
    fn boolean(&mut self, e: &Expr, b: &Bindings) -> Option<String> {
        let e = unparen(e);
        if let Expr::Lit(l) = e {
            if let Lit::Bool(v) = &l.lit {
                return Some(v.value.to_string());
            }
        }
        if let Expr::Block(x) = e {
            if x.label.is_some() {
                return None;
            }
            return self.statements(&x.block.stmts, b);
        }
        if let Expr::Unary(x) = e {
            if matches!(x.op, UnOp::Not(_)) {
                return Some(format!("!({})", self.boolean(&x.expr, b)?));
            }
        }
        if let Expr::Binary(x) = e {
            let op = tokens(&x.op);
            if matches!(x.op, BinOp::And(_) | BinOp::Or(_)) {
                return Some(format!("({} {op} {})", self.boolean(&x.left, b)?, self.boolean(&x.right, b)?));
            }
            if matches!(x.op, BinOp::Eq(_) | BinOp::Ne(_)) {
                if let (Some(l), Some(r)) = (self.text(&x.left, b), self.text(&x.right, b)) {
                    return Some(format!("({l} {op} {r})"));
                }
                for (first, other) in [(&*x.left, &*x.right), (&*x.right, &*x.left)] {
                    let Some((src, delim, reverse)) = split_first(first) else { continue };
                    let Expr::Call(some) = unparen(other) else { continue };
                    if some.args.len() != 1
                        || !matches!(unparen(&some.func),Expr::Path(p) if p.qself.is_none()&&p.path.is_ident("Some"))
                    {
                        continue;
                    }
                    let src = self.text(src, b)?;
                    let target = self.text(&some.args[0], b)?;
                    let mode = if reverse { "rsplit_once" } else { "split_once" };
                    let field = if reverse { "after" } else { "before" };
                    let part = self.fresh();
                    let input = self.fresh();
                    return Some(format!(
                        "({{ let {input}={src}; let {part}=match try std.text.{mode}({input},{sep}) {{ .Ok {{value}} => value.{field}, .Err {{..}} => {input}.clone() }}; {part} {op} {target} }})",
                        sep = bstr(&delim.to_string())
                    ));
                }
            }
            return None;
        }
        if let Some(m) = method_call(e, "is_empty", 0) {
            return Some(format!("({}).is_empty()", self.text(&m.receiver, b)?));
        }
        for name in ["starts_with", "ends_with", "contains", "eq_ignore_ascii_case"] {
            if let Some(m) = method_call(e, name, 1) {
                let s = self.text(&m.receiver, b)?;
                let v = literal_pattern(&m.args[0]).or_else(|| self.text(&m.args[0], b))?;
                return Some(if name == "eq_ignore_ascii_case" {
                    format!("(std.text.ascii_lower_str({s}) == std.text.ascii_lower_str({v}))")
                } else {
                    format!("({s}).{name}({v})")
                });
            }
        }
        if let Some(is_ok) = method_call(e, "is_ok", 0) {
            let Expr::MethodCall(parse) = unparen(&is_ok.receiver) else { return None };
            if parse.method != "parse" || !parse.args.is_empty() {
                return None;
            }
            let args = &parse.turbofish.as_ref()?.args;
            if args.len() != 1 {
                return None;
            }
            let GenericArgument::Type(Type::Path(p)) = &args[0] else { return None };
            if p.qself.is_some() {
                return None;
            }
            let max = match p.path.get_ident()?.to_string().as_str() {
                "u8" => u8::MAX as u64,
                "u16" => u16::MAX as u64,
                "u32" => u32::MAX as u64,
                "u64" => u64::MAX,
                _ => return None,
            };
            let s = self.text(&parse.receiver, b)?;
            let i = self.fresh();
            let n = self.fresh();
            let byte = self.fresh();
            let digit = self.fresh();
            let seen = self.fresh();
            // Check before multiply so even a u64 receiver cannot overflow.
            return Some(format!(
                "({{ let {i}=0u64; let {n}=0u64; let {seen}=false; for {byte} in std.bytes.of_str({s}) {{ if {i}==0u64 && {byte}==43u8 {{ {i}=1u64 }} else {{ if {byte}<48u8 || {byte}>57u8 {{ break false }}; let {digit}={byte}.to_u64()-48u64; if {n}>({max}u64-{digit})/10u64 {{ break false }}; {n}={n}*10u64+{digit}; {seen}=true; {i}=1u64 }} }} else {{ {seen} }} }})"
            ));
        }
        let some = method_call(e, "is_some_and", 1)?;
        let Expr::Closure(cl) = unparen(&some.args[0]) else { return None };
        if !simple_closure(cl) || cl.inputs.len() != 1 {
            return None;
        }
        let Pat::Tuple(pair) = &cl.inputs[0] else { return None };
        if pair.elems.len() != 2 {
            return None;
        }
        let got = self.fresh();
        let mut sub = b.clone();
        let mut names = BTreeSet::new();
        for (p, field) in pair.elems.iter().zip(["before", "after"]) {
            if matches!(p, Pat::Wild(_)) {
                continue;
            }
            let name = plain_binding(p)?;
            if !names.insert(name.clone()) {
                return None;
            }
            sub.insert(name, format!("{got}.{field}"));
        }
        let body = self.boolean(&cl.body, &sub)?;
        self.test_split(&some.receiver, b, &got, &body)
    }
    fn test_split(&mut self, e: &Expr, b: &Bindings, got: &str, body: &str) -> Option<String> {
        for name in ["split_once", "rsplit_once"] {
            if let Some(m) = method_call(e, name, 1) {
                let s = self.text(&m.receiver, b)?;
                let delim = nonempty_pattern(&m.args[0])?;
                return Some(format!(
                    "(match try std.text.{name}({s},{delim}) {{ .Ok {{value:{got}}} => {body}, .Err {{..}} => false }})"
                ));
            }
        }
        let m = method_call(e, "and_then", 1)?;
        let (cl, vars) = plain_closure(&m.args[0], 1)?;
        let opt = self.option_text(&m.receiver, b)?;
        let var = self.fresh();
        let mut local = b.clone();
        local.insert(vars[0].clone(), var.clone());
        let nested = self.test_split(&cl.body, &local, got, body)?;
        Some(format!("(match {opt} {{ .Some({var}) => {nested}, .None => false }})"))
    }
    fn statements(&mut self, stmts: &[Stmt], b: &Bindings) -> Option<String> {
        if let [Stmt::Expr(t, None)] = stmts {
            return self.boolean(t, b);
        }
        let (Stmt::Local(s), rest) = stmts.split_first()? else { return None };
        let Pat::TupleStruct(p) = &s.pat else { return None };
        if p.qself.is_some() || !p.path.is_ident("Some") || p.elems.len() != 1 {
            return None;
        }
        let name = plain_binding(&p.elems[0])?;
        let init = s.init.as_ref()?;
        // A local closure failure, not a return from the enclosing function.
        let Expr::Block(else_block) = unparen(&init.diverge.as_ref()?.1) else { return None };
        if else_block.label.is_some() {
            return None;
        }
        let [Stmt::Expr(Expr::Return(ret), _)] = else_block.block.stmts.as_slice() else { return None };
        let Expr::Lit(l) = unparen(ret.expr.as_deref()?) else { return None };
        let Lit::Bool(v) = &l.lit else { return None };
        let opt = self.option_text(&init.expr, b)?;
        let bind = self.fresh();
        let mut sub = b.clone();
        sub.insert(name, bind.clone());
        let yes = self.statements(rest, &sub)?;
        Some(format!("(match {opt} {{ .Some({bind}) => {yes}, .None => {} }})", v.value))
    }
    fn option_text(&mut self, e: &Expr, b: &Bindings) -> Option<String> {
        for name in ["strip_prefix", "strip_suffix"] {
            if let Some(m) = method_call(e, name, 1) {
                let s = self.text(&m.receiver, b)?;
                let delim = literal_pattern(&m.args[0])?;
                return Some(format!(
                    "(match try ({s}).{name}({delim}) {{ .Ok {{value}} => Option.Some<str>(value), .Err {{..}} => Option.None<str> }})"
                ));
            }
        }
        // Rust lines omits a terminal empty and removes CR before LF.
        // Both are observationally identical only for this trimmed and nonempty filter.
        let pick = method_call(e, "rfind", 1)?;
        let (cl, names) = plain_closure(&pick.args[0], 1)?;
        let Expr::Unary(not) = unparen(&cl.body) else { return None };
        if !matches!(not.op, UnOp::Not(_)) || !local_path(&method_call(&not.expr, "is_empty", 0)?.receiver, &names[0]) {
            return None;
        }
        let map = method_call(&pick.receiver, "map", 1)?;
        if !exact_path(&map.args[0], "str", "trim") {
            return None;
        }
        let lines = method_call(&map.receiver, "lines", 0)?;
        let s = self.text(&lines.receiver, b)?;
        let out = self.fresh();
        let line = self.fresh();
        let val = self.fresh();
        let t = self.env.rust_trim(&line, "trim");
        Some(format!(
            "({{ let {out}:Option<str>=.None; for {line} in std.text.split({s},\"\\n\") {{ let {val}={t}; if !{val}.is_empty() {{ {out}=.Some({val}) }} }}; {out} }})"
        ))
    }
}

fn simple_closure(c: &ExprClosure) -> bool {
    c.capture.is_none()
        && c.asyncness.is_none()
        && c.movability.is_none()
        && c.constness.is_none()
        && c.lifetimes.is_none()
        && matches!(c.output, ReturnType::Default)
}
fn literal_pattern(e: &Expr) -> Option<String> {
    let Expr::Lit(l) = unparen(e) else { return None };
    match &l.lit {
        Lit::Char(c) => Some(bstr(&c.value().to_string())),
        Lit::Str(s) => Some(bstr(&s.value())),
        _ => None,
    }
}
fn nonempty_pattern(e: &Expr) -> Option<String> {
    if matches!(unparen(e), Expr::Lit(l) if matches!(&l.lit,Lit::Str(s) if s.value().is_empty())) {
        return None;
    }
    literal_pattern(e)
}
fn vec_infer(m: &ExprMethodCall) -> bool {
    if m.method != "collect" || !m.args.is_empty() {
        return false;
    }
    let Some(a) = m.turbofish.as_ref() else { return false };
    let [GenericArgument::Type(Type::Path(p))] = a.args.iter().collect::<Vec<_>>().as_slice() else { return false };
    if p.qself.is_some() || p.path.leading_colon.is_some() || p.path.segments.len() != 1 || p.path.segments[0].ident != "Vec" {
        return false;
    }
    let PathArguments::AngleBracketed(a) = &p.path.segments[0].arguments else { return false };
    a.args.len() == 1 && matches!(a.args.first(), Some(GenericArgument::Type(Type::Infer(_))))
}

pub(super) fn emit(env: &E, m: &ExprMethodCall) -> Option<String> {
    let mut r = TextRules::new(env);
    let b = Bindings::new();
    if m.method == "is_some_and" {
        return r.boolean(&Expr::MethodCall(m.clone()), &b);
    }
    if m.method == "join" && m.args.len() == 1 && m.turbofish.is_none() {
        let Expr::MethodCall(coll) = unparen(&m.receiver) else { return None };
        if !vec_infer(coll) {
            return None;
        }
        let split = method_call(&coll.receiver, "split_whitespace", 0)?;
        let src = r.text(&split.receiver, &b)?;
        let Expr::Lit(l) = unparen(&m.args[0]) else { return None };
        let Lit::Str(sep) = &l.lit else { return None };
        let out = r.fresh();
        let cp = r.fresh();
        let gap = r.fresh();
        let ws = rust_whitespace(&cp);
        let sep = bstr(&sep.value());
        // No leading/trailing delimiter. One scalar scan, including Rust's
        // non-ASCII White_Space semantics, with no intermediate Vec allocation.
        return Some(format!(
            "({{ let {out}=\"\"; let {gap}=false; for {cp} in ({src}).chars() {{ if {ws} {{ {gap}=!{out}.is_empty() }} else {{ if {gap} {{ std.text.push(mut {out},{sep}); {gap}=false }}; std.text.push_scalar(mut {out},{cp}) }} }}; {out} }})"
        ));
    }
    let any = m.method == "any";
    if (!any && m.method != "all") || m.turbofish.is_some() || m.args.len() != 1 {
        return None;
    }
    let split = method_call(&m.receiver, "split", 1)?;
    let src = r.text(&split.receiver, &b)?;
    let delim = nonempty_pattern(&split.args[0])?;
    let (cl, names) = plain_closure(&m.args[0], 1)?;
    let var = r.fresh();
    let mut sub = b;
    sub.insert(names[0].clone(), var.clone());
    let pred = r.boolean(&cl.body, &sub)?;
    Some(format!(
        "(for {var} in std.text.split({src},{delim}) {{ if {}({pred}) {{ break {any} }} }} else {{ {} }})",
        if any { "" } else { "!" },
        !any
    ))
}
