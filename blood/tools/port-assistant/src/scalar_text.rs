//! Read-only UTF-8 scanning and String builder drafts. The admitted effects
//! are mutation of local primitive/String variables only. Unicode properties
//! and full scalar case expansion are derived from the actual Rust compiler.
use super::*;

#[derive(Clone, Copy, PartialEq, Eq)]
enum K {
    Text,
    Bool,
    Scalar,
    Index,
}
#[derive(Clone)]
struct Var {
    code: String,
    kind: K,
    mutable: bool,
}
type Env = BTreeMap<String, Var>;
struct Text<'a> {
    f: &'a Found,
    serial: usize,
    upper: bool,
    lower: bool,
    expand: bool,
}
fn literal(e: &Expr) -> Option<String> {
    let Expr::Lit(l) = unparen(e) else { return None };
    match &l.lit {
        Lit::Str(s) => Some(s.value()),
        Lit::Char(c) => Some(c.value().to_string()),
        _ => None,
    }
}
fn char_literal(e: &Expr) -> Option<char> {
    let Expr::Lit(l) = unparen(e) else { return None };
    let Lit::Char(c) = &l.lit else { return None };
    Some(c.value())
}
fn integer(e: &Expr) -> Option<u64> {
    let Expr::Lit(l) = unparen(e) else { return None };
    let Lit::Int(n) = &l.lit else { return None };
    matches!(n.suffix(), "" | "usize" | "u64").then(|| n.base10_parse().ok()).flatten()
}
fn is_str(t: &Type) -> bool {
    matches!(t,Type::Reference(r) if r.mutability.is_none()&&matches!(r.elem.as_ref(),Type::Path(p) if p.qself.is_none()&&p.path.is_ident("str")))
        || matches!(t,Type::Path(p) if p.qself.is_none()&&p.path.is_ident("String"))
}
fn width(cp: &str) -> String {
    format!("if {cp}<128u32{{1u64}}else if {cp}<2048u32{{2u64}}else if {cp}<65536u32{{3u64}}else{{4u64}}")
}
fn exact_item_type(t: &Type, name: &str) -> bool {
    matches!(t,Type::Path(p) if p.qself.is_none()&&p.path.is_ident(name))
}
fn collect_generic(m: &ExprMethodCall, name: &str) -> bool {
    if m.method != "collect" || !m.args.is_empty() {
        return false;
    }
    let Some(t) = &m.turbofish else { return false };
    t.args.len() == 1 && matches!(&t.args[0],GenericArgument::Type(t) if exact_item_type(t,name))
}
impl Text<'_> {
    fn fresh(&mut self) -> String {
        let n = self.serial;
        self.serial += 1;
        format!("hopper_scalar_{n}")
    }
    fn helper(&self, kind: &str) -> String {
        format!("hopper_scalar_{}_{}", ident(&self.f.sig.ident.to_string()), kind)
    }
    fn typed(&mut self, e: &Expr, env: &Env, want: K) -> Option<String> {
        let (s, k) = self.value(e, env)?;
        (k == want).then_some(s)
    }
    fn text(&mut self, e: &Expr, env: &Env) -> Option<String> {
        self.typed(e, env, K::Text)
    }
    fn boolean(&mut self, e: &Expr, env: &Env) -> Option<String> {
        self.typed(e, env, K::Bool)
    }
    // This new lowering deliberately does not infer Rust owned String
    // from a generic &str value. Mutating builder operations and Rust's
    // String + &str require an explicitly owned source construction.
    fn owned_text(e: &Expr) -> bool {
        match unparen(e) {
            Expr::Call(c)
                if (exact_path(&c.func, "String", "new") && c.args.is_empty())
                    || (exact_path(&c.func, "String", "from") && c.args.len() == 1) =>
            {
                true
            }
            Expr::MethodCall(m)
                if matches!(m.method.to_string().as_str(), "replace" | "to_string" | "to_owned")
                    && m.turbofish.is_none()
                    && !matches!(unparen(&m.receiver), Expr::Reference(_)) =>
            {
                true
            }
            _ => false,
        }
    }
    fn value(&mut self, e: &Expr, env: &Env) -> Option<(String, K)> {
        match unparen(e) {
            Expr::Path(p) if p.qself.is_none() => {
                let v = env.get(&p.path.get_ident()?.to_string())?;
                Some((v.code.clone(), v.kind))
            }
            Expr::Lit(l) => match &l.lit {
                Lit::Str(s) => Some((bstr(&s.value()), K::Text)),
                Lit::Bool(b) => Some((b.value.to_string(), K::Bool)),
                Lit::Char(c) => Some((format!("{}u32", c.value() as u32), K::Scalar)),
                Lit::Int(n) if matches!(n.suffix(), "" | "usize" | "u64") => {
                    Some((format!("{}u64", n.base10_parse::<u64>().ok()?), K::Index))
                }
                _ => None,
            },
            Expr::Reference(r) if r.mutability.is_none() => {
                let (s, k) = self.value(&r.expr, env)?;
                (k == K::Text).then_some((s, k))
            }
            Expr::Call(c) => {
                if c.args.is_empty() && exact_path(&c.func, "String", "new") {
                    return Some((bstr(""), K::Text));
                }
                if c.args.len() == 1 && exact_path(&c.func, "String", "from") {
                    return Some((format!("({}).clone()", self.text(&c.args[0], env)?), K::Text));
                }
                None
            }
            Expr::Unary(u) if matches!(u.op, UnOp::Not(_)) => Some((format!("!({})", self.boolean(&u.expr, env)?), K::Bool)),
            Expr::Binary(b) => {
                let (l, lk) = self.value(&b.left, env)?;
                let (r, rk) = self.value(&b.right, env)?;
                if lk != rk {
                    return None;
                }
                if matches!(b.op, BinOp::Add(_))
                    && lk == K::Text
                    && Self::owned_text(&b.left)
                    && matches!(unparen(&b.right),Expr::Reference(ref_) if ref_.mutability.is_none())
                {
                    let out = self.fresh();
                    return Some((format!("({{let {out}=({l}).clone();std.text.push(mut {out},{r});{out}}})"), K::Text));
                }
                let good = match b.op {
                    BinOp::And(_) | BinOp::Or(_) => lk == K::Bool,
                    BinOp::Eq(_) | BinOp::Ne(_) => true,
                    BinOp::Lt(_) | BinOp::Le(_) | BinOp::Gt(_) | BinOp::Ge(_) => matches!(lk, K::Scalar | K::Index),
                    _ => false,
                };
                good.then(|| (format!("({l} {} {r})", tokens(&b.op)), K::Bool))
            }
            Expr::MethodCall(m) => {
                if m.turbofish.is_some() {
                    return None;
                }
                let (r, k) = self.value(&m.receiver, env)?;
                let n = m.method.to_string();
                match (n.as_str(), k, m.args.len()) {
                    ("is_uppercase" | "is_lowercase", K::Scalar, 0) => {
                        let prop = if n == "is_uppercase" {
                            self.upper = true;
                            "upper_prop"
                        } else {
                            self.lower = true;
                            "lower_prop"
                        };
                        Some((format!("{}({r})", self.helper(prop)), K::Bool))
                    }
                    (
                        "is_ascii_uppercase"
                        | "is_ascii_lowercase"
                        | "is_ascii_digit"
                        | "is_ascii_alphanumeric"
                        | "is_ascii_alphabetic"
                        | "is_control",
                        K::Scalar,
                        0,
                    ) => {
                        let code = match n.as_str() {
                            "is_ascii_uppercase" => format!("({r}>=65u32&&{r}<=90u32)"),
                            "is_ascii_lowercase" => format!("({r}>=97u32&&{r}<=122u32)"),
                            "is_ascii_digit" => format!("({r}>=48u32&&{r}<=57u32)"),
                            "is_ascii_alphanumeric" => {
                                format!("(({r}>=48u32&&{r}<=57u32)||({r}>=65u32&&{r}<=90u32)||({r}>=97u32&&{r}<=122u32))")
                            }
                            "is_ascii_alphabetic" => format!("(({r}>=65u32&&{r}<=90u32)||({r}>=97u32&&{r}<=122u32))"),
                            _ => format!("({r}<=31u32||({r}>=127u32&&{r}<=159u32))"),
                        };
                        // Receiver is a variable/literal or pure value, with
                        // no effects, so repeated predicate reads are safe.
                        Some((code, K::Bool))
                    }
                    ("to_ascii_lowercase" | "to_ascii_uppercase", K::Scalar, 0) => {
                        let v = self.fresh();
                        let code = if n == "to_ascii_lowercase" {
                            format!("if {v}>=65u32&&{v}<=90u32{{{v}+32u32}}else{{{v}}}")
                        } else {
                            format!("if {v}>=97u32&&{v}<=122u32{{{v}-32u32}}else{{{v}}}")
                        };
                        Some((format!("({{let {v}={r};{code}}})"), K::Scalar))
                    }
                    ("to_ascii_lowercase" | "to_ascii_uppercase", K::Text, 0) => {
                        let std = if n == "to_ascii_lowercase" { "ascii_lower_str" } else { "ascii_upper_str" };
                        Some((format!("std.text.{std}({r})"), K::Text))
                    }
                    ("is_empty", K::Text, 0) => Some((format!("({r}).is_empty()"), K::Bool)),
                    ("starts_with" | "ends_with" | "contains", K::Text, 1) => {
                        let expr = if let Some(s) = literal(&m.args[0]) { bstr(&s) } else { self.text(&m.args[0], env)? };
                        Some((format!("({r}).{n}({expr})"), K::Bool))
                    }
                    ("to_string" | "to_owned" | "clone", K::Text, 0) => Some((format!("({r}).clone()"), K::Text)),
                    ("replace", K::Text, 2) => {
                        let replacement = self.text(&m.args[1], env)?;
                        if let Expr::Array(a) = unparen(&m.args[0]) {
                            let chars = a.elems.iter().map(char_literal).collect::<Option<Vec<_>>>()?;
                            if chars.is_empty() {
                                return None;
                            }
                            let cp = self.fresh();
                            let out = self.fresh();
                            let v = self.fresh();
                            let pred = chars.into_iter().map(|c| format!("{cp}=={}u32", c as u32)).collect::<Vec<_>>().join("||");
                            // Simultaneous char-pattern replacement, not a
                            // chain that accidentally re-replaces inserts.
                            return Some((
                                format!(
                                    "({{let {out}=\"\";let {v}={replacement};for {cp} in ({r}).chars(){{if {pred}{{std.text.push(mut {out},{v})}}else{{std.text.push_scalar(mut {out},{cp})}}}};{out}}})"
                                ),
                                K::Text,
                            ));
                        }
                        let p = literal(&m.args[0])?;
                        if p.is_empty() {
                            return None;
                        }
                        Some((format!("({r}).replace({},{replacement})", bstr(&p)), K::Text))
                    }
                    ("trim_end_matches", K::Text, 1) => {
                        let cp = self.fresh();
                        let idx = self.fresh();
                        let end = self.fresh();
                        let src = self.fresh();
                        let c = char_literal(&m.args[0])? as u32;
                        Some((
                            format!(
                                "({{let {src}={r};let {end}=0u64;for ({idx},{cp}) in {src}.char_indices(){{if {cp}!={c}u32{{{end}={idx}+({})}}}};{src}[0u64..{end}].clone()}})",
                                width(&cp)
                            ),
                            K::Text,
                        ))
                    }
                    _ => None,
                }
            }
            _ => None,
        }
    }
    fn define(&mut self, l: &Local, env: &mut Env) -> Option<String> {
        if !l.attrs.is_empty() {
            return None;
        }
        let Pat::Ident(p) = &l.pat else { return None };
        if p.by_ref.is_some() || p.subpat.is_some() {
            return None;
        }
        let n = p.ident.to_string();
        let init = l.init.as_ref()?;
        if init.diverge.is_some() {
            return None;
        }
        let (v, k) = self.value(&init.expr, env)?;
        if p.mutability.is_some() && k == K::Text && !Self::owned_text(&init.expr) {
            return None;
        }
        let temp = self.fresh();
        env.insert(n, Var { code: temp.clone(), kind: k, mutable: p.mutability.is_some() });
        Some(format!("let {temp}={v};"))
    }
    fn body(&mut self, b: &Block, env: &Env, tail: bool) -> Option<String> {
        let mut env = env.clone();
        let mut lines = vec![];
        let mut found = false;
        for (i, st) in b.stmts.iter().enumerate() {
            match st {
                Stmt::Local(l) => lines.push(self.define(l, &mut env)?),
                Stmt::Expr(e, None) if tail && i + 1 == b.stmts.len() => {
                    lines.push(self.text(e, &env)?);
                    found = true
                }
                Stmt::Expr(e, _) => lines.push(self.statement(e, &env)?),
                _ => return None,
            }
        }
        if tail && !found {
            return None;
        }
        Some(format!("{{\n    {}\n}}", lines.join("\n    ")))
    }
    fn statement(&mut self, e: &Expr, env: &Env) -> Option<String> {
        match unparen(e) {
            Expr::Assign(a) => {
                let var = env.get(&path_local(&a.left)?)?;
                if !var.mutable || var.kind == K::Text {
                    return None;
                }
                Some(format!("{}={};", var.code, self.typed(&a.right, env, var.kind)?))
            }
            Expr::MethodCall(m) => {
                if m.turbofish.is_some() || m.args.len() != 1 {
                    return None;
                }
                let var = env.get(&path_local(&m.receiver)?)?;
                if !var.mutable || var.kind != K::Text {
                    return None;
                }
                let n = m.method.to_string();
                let out = &var.code;
                let arg = &m.args[0];
                match n.as_str() {
                    "push" => Some(format!("std.text.push_scalar(mut {out},{});", self.typed(arg, env, K::Scalar)?)),
                    "push_str" => Some(format!("std.text.push(mut {out},{});", self.text(arg, env)?)),
                    "extend" => {
                        let inner = method_call(arg, "to_uppercase", 0)?;
                        let cp = self.typed(&inner.receiver, env, K::Scalar)?;
                        self.expand = true;
                        Some(format!("std.text.push(mut {out},{}({cp}));", self.helper("uppercase")))
                    }
                    _ => None,
                }
            }
            Expr::Block(b) if b.label.is_none() => self.body(&b.block, env, false),
            Expr::If(i) => {
                let c = self.boolean(&i.cond, env)?;
                let a = self.body(&i.then_branch, env, false)?;
                let other = if let Some((_, e)) = &i.else_branch {
                    let e = self.statement(e, env)?;
                    // Blood supports an else block independently of the
                    // nested branch's precise AST form.
                    format!("else{{{e}}}")
                } else {
                    String::new()
                };
                Some(format!("if {c} {a} {other}"))
            }
            Expr::ForLoop(l) if l.label.is_none() && l.attrs.is_empty() => {
                let (csrc, enumerate) =
                    if let Some(m) = method_call(&l.expr, "enumerate", 0) { (&*m.receiver, true) } else { (&*l.expr, false) };
                let chars = method_call(csrc, "chars", 0)?;
                // Don't hoist mutable source expressions into iterators.
                struct Reads<'a> {
                    env: &'a Env,
                    mutable: bool,
                }
                impl<'a, 'ast> Visit<'ast> for Reads<'a> {
                    fn visit_expr_path(&mut self, p: &'ast ExprPath) {
                        if p.qself.is_none()
                            && p.path.get_ident().is_some_and(|n| self.env.get(&n.to_string()).is_some_and(|v| v.mutable))
                        {
                            self.mutable = true
                        }
                    }
                }
                let mut reads = Reads { env, mutable: false };
                reads.visit_expr(&chars.receiver);
                if reads.mutable {
                    return None;
                }
                let src = self.text(&chars.receiver, env)?;
                let cp = self.fresh();
                let index = self.fresh();
                let mut sub = env.clone();
                let pre = if enumerate {
                    let Pat::Tuple(t) = l.pat.as_ref() else { return None };
                    if t.elems.len() != 2 {
                        return None;
                    }
                    let a = plain_binding(&t.elems[0])?;
                    let b = plain_binding(&t.elems[1])?;
                    if a == b {
                        return None;
                    }
                    sub.insert(a, Var { code: index.clone(), kind: K::Index, mutable: false });
                    sub.insert(b, Var { code: cp.clone(), kind: K::Scalar, mutable: false });
                    format!("let {index}=0u64;")
                } else {
                    let n = plain_binding(&l.pat)?;
                    sub.insert(n, Var { code: cp.clone(), kind: K::Scalar, mutable: false });
                    String::new()
                };
                let body = self.body(&l.body, &sub, false)?;
                let inc = if enumerate { format!("{index}={index}+1u64;") } else { String::new() };
                Some(format!("{{{pre}for {cp} in ({src}).chars(){{{body};{inc}}}}}"))
            }
            Expr::Match(m) => {
                let v = self.typed(&m.expr, env, K::Scalar)?;
                let mut arms = vec![];
                for a in &m.arms {
                    if !a.attrs.is_empty() {
                        return None;
                    }
                    let mut sub = env.clone();
                    let pattern = match &a.pat {
                        Pat::Lit(l) => {
                            let Lit::Char(c) = &l.lit else { return None };
                            format!("{}u32", c.value() as u32)
                        }
                        Pat::Ident(_) => {
                            let n = plain_binding(&a.pat)?;
                            if self.f.local_names.contains(&n) || self.f.local_functions.contains_key(&n) {
                                return None;
                            }
                            let v = self.fresh();
                            sub.insert(n, Var { code: v.clone(), kind: K::Scalar, mutable: false });
                            v
                        }
                        Pat::Wild(_) => "_".into(),
                        _ => return None,
                    };
                    let guard =
                        if let Some((_, g)) = &a.guard { format!(" if {}", self.boolean(g, &sub)?) } else { String::new() };
                    let body = self.statement(&a.body, &sub)?;
                    arms.push(format!("{pattern}{guard}=>{{{body}}}"));
                }
                Some(format!("match {v}{{ {} }}", arms.join(", ")))
            }
            _ => None,
        }
    }

    // Rust: a scalar iterator's first value plus the remaining UTF-8 bytes.
    // The closed mapper expands that one scalar to uppercase, then appends
    // chars.as_str(). Empty input must preserve unwrap_or_default.
    fn head(&mut self, b: &Block, env: &Env) -> Option<String> {
        let (Stmt::Expr(tail, None), prefix) = b.stmts.split_last()? else { return None };
        let (Stmt::Local(iter), locals) = prefix.split_last()? else { return None };
        let (it, init) = exact_init(iter, true)?;
        let chars = method_call(init, "chars", 0)?;
        let mut env = env.clone();
        let mut lines = vec![];
        for st in locals {
            let Stmt::Local(l) = st else { return None };
            lines.push(self.define(l, &mut env)?)
        }
        let src = self.text(&chars.receiver, &env)?;
        let fallback = method_call(tail, "unwrap_or_default", 0)?;
        let map = method_call(&fallback.receiver, "map", 1)?;
        let next = method_call(&map.receiver, "next", 0)?;
        if !local_path(&next.receiver, &it) {
            return None;
        }
        let (cl, names) = plain_closure(&map.args[0], 1)?;
        let Expr::Binary(add) = unparen(&cl.body) else { return None };
        if !matches!(add.op, BinOp::Add(_)) {
            return None;
        }
        let Expr::MethodCall(collect) = unparen(&add.left) else { return None };
        if !collect_generic(collect, "String") {
            return None;
        }
        let upper = method_call(&collect.receiver, "to_uppercase", 0)?;
        if !local_path(&upper.receiver, &names[0]) {
            return None;
        }
        let rest = method_call(&add.right, "as_str", 0)?;
        if !local_path(&rest.receiver, &it) {
            return None;
        }
        self.expand = true;
        let text = self.fresh();
        let cp = self.fresh();
        let out = self.fresh();
        lines.push(format!("let {text}={src};"));
        lines.push(format!("(for {cp} in {text}.chars(){{let {out}={}({cp});std.text.push(mut {out},{text}[({})..].clone());break {out}}}else{{\"\"}})",self.helper("uppercase"),width(&cp)));
        Some(format!("{{\n    {}\n}}", lines.join("\n    ")))
    }

    // Rust split(char).take_while(predicate).map(len + delimiter_width)
    // .sum::<usize>().min(source.len()) followed by split_at. All predicate
    // lengths are exact UTF-8 byte lengths; only the same immutable source
    // and an explicit ASCII delimiter width can be used for this rule.
    fn split_prefix(&mut self, b: &Block, env: &Env) -> Option<String> {
        let [Stmt::Local(iter), Stmt::Local(pair), Stmt::Expr(tail, None)] = b.stmts.as_slice() else { return None };
        let (iter_name, init) = exact_init(iter, false)?;
        let take = method_call(init, "take_while", 1)?;
        let split = method_call(&take.receiver, "split", 1)?;
        let delimiter = char_literal(&split.args[0])?;
        if !delimiter.is_ascii() {
            return None;
        }
        let source = path_local(&split.receiver)?;
        let src = self.text(&split.receiver, env)?;
        let (cl, names) = plain_closure(&take.args[0], 1)?;
        let Expr::Unary(not) = unparen(&cl.body) else { return None };
        if !matches!(not.op, UnOp::Not(_)) {
            return None;
        }
        let starts = method_call(&not.expr, "starts_with", 1)?;
        if !local_path(&starts.receiver, &names[0]) {
            return None;
        }
        let prop = if exact_path(&starts.args[0], "char", "is_uppercase") {
            self.upper = true;
            "upper_prop"
        } else if exact_path(&starts.args[0], "char", "is_lowercase") {
            self.lower = true;
            "lower_prop"
        } else {
            return None;
        };
        let Pat::Tuple(pair_pattern) = &pair.pat else { return None };
        if pair_pattern.elems.len() != 2 {
            return None;
        }
        let a = plain_binding(&pair_pattern.elems[0])?;
        let b = plain_binding(&pair_pattern.elems[1])?;
        if a == b {
            return None;
        }
        let p = pair.init.as_ref()?;
        if p.diverge.is_some() {
            return None;
        }
        let at = method_call(&p.expr, "split_at", 1)?;
        if !local_path(&at.receiver, &source) {
            return None;
        }
        let min = method_call(&at.args[0], "min", 1)?;
        if !local_path(&method_call(&min.args[0], "len", 0)?.receiver, &source) {
            return None;
        }
        let Expr::MethodCall(sum) = unparen(&min.receiver) else { return None };
        if sum.method != "sum" || !sum.args.is_empty() {
            return None;
        }
        let types = &sum.turbofish.as_ref()?.args;
        if types.len() != 1 || !matches!(&types[0],GenericArgument::Type(t) if exact_item_type(t,"usize")) {
            return None;
        }
        let map = method_call(&sum.receiver, "map", 1)?;
        if !local_path(&map.receiver, &iter_name) {
            return None;
        }
        let (cl, names) = plain_closure(&map.args[0], 1)?;
        let Expr::Binary(add) = unparen(&cl.body) else { return None };
        if !matches!(add.op, BinOp::Add(_))
            || integer(&add.right)? != 1
            || !local_path(&method_call(&add.left, "len", 0)?.receiver, &names[0])
        {
            return None;
        }
        let count = self.fresh();
        let segment = self.fresh();
        let cp = self.fresh();
        let first = self.fresh();
        let end = self.fresh();
        let left = self.fresh();
        let right = self.fresh();
        let mut sub = env.clone();
        sub.insert(a, Var { code: left.clone(), kind: K::Text, mutable: false });
        sub.insert(b, Var { code: right.clone(), kind: K::Text, mutable: false });
        let value = self.text(tail, &sub)?;
        // Empty/trailing final segment contributes its delimiter width, but
        // clamp at source.len exactly as Rust's min does.
        Some(format!(
            "{{let {count}=0u64;for {segment} in std.text.split({src},{}){{let {first}=(for {cp} in {segment}.chars(){{break {}({cp})}}else{{false}});if {first}{{break}};{count}=std.num.min({src}.len(),{count}+{segment}.len()+1u64)}};let {end}={count};let {left}={src}[0u64..{end}].clone();let {right}={src}[{end}..].clone();{value}}}",
            bstr(&delimiter.to_string()),
            self.helper(prop)
        ))
    }
    fn property_source(&self, which: &str, prop: fn(char) -> bool) -> String {
        let mut ranges: Vec<(u32, u32)> = vec![];
        for n in 0..=0x10ffffu32 {
            if !char::from_u32(n).is_some_and(prop) {
                continue;
            }
            if let Some(last) = ranges.last_mut() {
                if last.1 + 1 == n {
                    last.1 = n;
                    continue;
                }
            }
            ranges.push((n, n))
        }
        let data = ranges.iter().map(|(a, b)| format!("({a}u32,{b}u32)")).collect::<Vec<_>>().join(",");
        let name = self.helper(which);
        format!(
            "priv fn {name}(c:u32)->bool{{let ranges:[(u32,u32);{}]=[{data}];let lo=0u64;let hi=ranges.len();while lo<hi{{let mid=lo+(hi-lo)/2u64;let row=ranges[mid];if c<row.0{{hi=mid}}else if c>row.1{{lo=mid+1u64}}else{{return true}}}};false}}\n",
            ranges.len()
        )
    }
    fn expansion_source(&self) -> String {
        let mut ranges: Vec<(u32, u32, i64)> = vec![];
        let mut expansions = vec![];
        for cp in 0..=0x10ffffu32 {
            let Some(c) = char::from_u32(cp) else { continue };
            let upper: Vec<_> = c.to_uppercase().collect();
            if upper.len() != 1 {
                let s: String = upper.into_iter().collect();
                expansions.push(format!("{cp}u32=>{}", bstr(&s)));
                continue;
            }
            let delta = upper[0] as i64 - cp as i64;
            if delta == 0 {
                continue;
            }
            if let Some(last) = ranges.last_mut() {
                if last.1 + 1 == cp && last.2 == delta {
                    last.1 = cp;
                    continue;
                }
            }
            ranges.push((cp, cp, delta))
        }
        let data = ranges.iter().map(|(a, b, d)| format!("({a}u32,{b}u32,{d}i64)")).collect::<Vec<_>>().join(",");
        let name = self.helper("uppercase");
        format!(
            "priv fn {name}(c:u32)->str{{match c{{{},_=>{{let ranges:[(u32,u32,i64);{}]=[{data}];let lo=0u64;let hi=ranges.len();while lo<hi{{let mid=lo+(hi-lo)/2u64;let row=ranges[mid];if c<row.0{{hi=mid}}else if c>row.1{{lo=mid+1u64}}else{{return std.text.from_scalar((c.to_i64()+row.2).to_u32())}}}};std.text.from_scalar(c)}}}}}}\n",
            expansions.join(","),
            ranges.len()
        )
    }
}

pub(super) fn emit(f: &Found, ns: &str) -> Option<String> {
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
    if ["String", "str", "char", "std", "Option", "usize", "bool"].iter().any(|n| f.local_names.contains(*n)) {
        return None;
    }
    let ReturnType::Type(_, ret) = &f.sig.output else { return None };
    if !exact_item_type(ret, "String") {
        return None;
    }
    let mut t = Text { f, serial: 0, upper: false, lower: false, expand: false };
    let mut env = Env::new();
    let mut args = vec![];
    for arg in &f.sig.inputs {
        let FnArg::Typed(a) = arg else { return None };
        if !is_str(&a.ty) {
            return None;
        }
        let n = plain_binding(&a.pat)?;
        let v = t.fresh();
        if env.insert(n, Var { code: v.clone(), kind: K::Text, mutable: false }).is_some() {
            return None;
        }
        args.push(format!("{v}:str"))
    }
    if args.is_empty() {
        return None;
    }
    let b = f.body.as_ref()?;
    let body = t.body(b, &env, true).or_else(|| t.head(b, &env)).or_else(|| t.split_prefix(b, &env))?;
    let mut helpers = String::new();
    for name in ["upper_prop", "lower_prop", "uppercase"] {
        if f.local_names.contains(&t.helper(name)) || f.local_functions.contains_key(&t.helper(name)) {
            return None;
        }
    }
    if t.upper {
        helpers += &t.property_source("upper_prop", char::is_uppercase)
    }
    if t.lower {
        helpers += &t.property_source("lower_prop", char::is_lowercase)
    }
    if t.expand {
        helpers += &t.expansion_source()
    }
    Some(format!(
        "namespace {ns}\n\n// DRAFT only: {}. UTF-8 scalar iteration with closed local builder effects; Unicode tables from the compiling Rust toolchain.\n{helpers}pub fn {}({}) -> str {body}\n",
        f.symbol,
        ident(&f.sig.ident.to_string()),
        args.join(", ")
    ))
}
