//! Typed string dispatch with a local, closed ASCII Option classifier. These
//! rules operate on the AST: no original key names, key prefixes or result
//! strings are built into the recognizer.
use super::*;

fn unary_input(cl: &ExprClosure) -> bool {
    cl.capture.is_none()
        && cl.constness.is_none()
        && cl.asyncness.is_none()
        && cl.movability.is_none()
        && cl.lifetimes.is_none()
        && cl.inputs.len() == 1
        && matches!(cl.output, ReturnType::Default)
}

struct Classifier {
    method: &'static str,
    nonempty: bool,
}
impl Classifier {
    fn recognize(e: &Expr) -> Option<Self> {
        let Expr::Closure(cl) = unparen(e) else { return None };
        if !unary_input(cl) {
            return None;
        }
        let Pat::Type(p) = &cl.inputs[0] else { return None };
        let Type::Reference(r) = p.ty.as_ref() else { return None };
        let Type::Path(t) = r.elem.as_ref() else { return None };
        if r.mutability.is_some() || t.qself.is_some() || !t.path.is_ident("str") {
            return None;
        }
        let param = plain_binding(&p.pat)?;
        let opt = method_call(&cl.body, "then_some", 1)?;
        if !matches!(unparen(&opt.args[0]),Expr::Tuple(t) if t.elems.is_empty()) {
            return None;
        }
        let (all, nonempty) = if let Expr::Binary(bin) = unparen(&opt.receiver) {
            if !matches!(bin.op, BinOp::And(_)) {
                return None;
            }
            let Expr::Unary(not) = unparen(&bin.left) else { return None };
            if !matches!(not.op, UnOp::Not(_)) || !local_path(&method_call(&not.expr, "is_empty", 0)?.receiver, &param) {
                return None;
            }
            (&*bin.right, true)
        } else {
            (&*opt.receiver, false)
        };
        let all = method_call(all, "all", 1)?;
        if !local_path(&method_call(&all.receiver, "bytes", 0)?.receiver, &param) {
            return None;
        }
        let (cls, vars) = plain_closure(&all.args[0], 1)?;
        let Expr::MethodCall(pred) = unparen(&cls.body) else { return None };
        if !pred.args.is_empty() || pred.turbofish.is_some() || !local_path(&pred.receiver, &vars[0]) {
            return None;
        }
        let method = match pred.method.to_string().as_str() {
            "is_ascii_digit" => "is_ascii_digit",
            "is_ascii_alphabetic" => "is_ascii_alpha",
            "is_ascii_alphanumeric" => "is_ascii_alnum",
            "is_ascii_lowercase" => "is_ascii_lower",
            "is_ascii_uppercase" => "is_ascii_upper",
            "is_ascii_hexdigit" => "is_ascii_hexdigit",
            _ => return None,
        };
        Some(Self { method, nonempty })
    }
    fn call(&self, s: &str) -> String {
        // The synthetic byte name scopes only over the loop body; its
        // receiver is evaluated outside the loop's binding.
        let nonempty = if self.nonempty { format!("!({s}).is_empty() && ") } else { String::new() };
        format!(
            "({nonempty}(for hopper_guard_byte in std.bytes.of_str({s}) {{ if !std.text.{}(hopper_guard_byte) {{ break false }} }} else {{ true }}))",
            self.method
        )
    }
}
fn literal(e: &Expr) -> Option<String> {
    let Expr::Lit(l) = unparen(e) else { return None };
    match &l.lit {
        Lit::Char(c) => Some(bstr(&c.value().to_string())),
        Lit::Str(s) => Some(bstr(&s.value())),
        _ => None,
    }
}
fn prefix(e: &Expr, param: &str) -> Option<(String, String)> {
    for method in ["strip_prefix", "strip_suffix"] {
        if let Some(m) = method_call(e, method, 1) {
            if !local_path(&m.receiver, param) {
                return None;
            }
            return Some((method.into(), literal(&m.args[0])?));
        }
    }
    None
}
fn guard(e: &Expr, param: &str, name: &str, helper: &str, c: &Classifier) -> Option<String> {
    match unparen(e) {
        Expr::Binary(x) if matches!(x.op, BinOp::And(_) | BinOp::Or(_)) => Some(format!(
            "({} {} {})",
            guard(&x.left, param, name, helper, c)?,
            tokens(&x.op),
            guard(&x.right, param, name, helper, c)?
        )),
        Expr::Binary(x)
            if matches!(x.op, BinOp::Eq(_) | BinOp::Ne(_) | BinOp::Lt(_) | BinOp::Gt(_) | BinOp::Le(_) | BinOp::Ge(_)) =>
        {
            if !local_path(&method_call(&x.left, "len", 0)?.receiver, param) {
                return None;
            }
            let Expr::Lit(l) = unparen(&x.right) else { return None };
            let Lit::Int(n) = &l.lit else { return None };
            if !matches!(n.suffix(), "" | "usize") {
                return None;
            }
            Some(format!("(({name}).len() {} {}u64)", tokens(&x.op), n.base10_parse::<u64>().ok()?))
        }
        Expr::Unary(x) if matches!(x.op, UnOp::Not(_)) => Some(format!("!({})", guard(&x.expr, param, name, helper, c)?)),
        _ => {
            let some = method_call(e, "is_some", 0)?;
            if let Expr::Call(call) = unparen(&some.receiver) {
                if !local_path(&call.func, helper) || call.args.len() != 1 || !local_path(&call.args[0], param) {
                    return None;
                }
                return Some(c.call(name));
            }
            let and = method_call(&some.receiver, "and_then", 1)?;
            if !local_path(&and.args[0], helper) {
                return None;
            }
            let (method, pattern) = prefix(&and.receiver, param)?;
            Some(format!(
                "(match try ({name}).{method}({pattern}) {{ .Ok {{value}} => {}, .Err {{..}} => false }})",
                c.call("value")
            ))
        }
    }
}
fn pat_strings(p: &Pat) -> Option<Vec<String>> {
    match p {
        Pat::Lit(l) => {
            if let Lit::Str(s) = &l.lit {
                Some(vec![bstr(&s.value())])
            } else {
                None
            }
        }
        Pat::Or(o) => {
            let mut a = vec![];
            for p in &o.cases {
                a.extend(pat_strings(p)?)
            }
            Some(a)
        }
        _ => None,
    }
}
fn some_arg(e: &Expr) -> Option<&Expr> {
    let Expr::Call(s) = unparen(e) else { return None };
    if s.args.len() != 1 || !local_path(&s.func, "Some") {
        return None;
    }
    s.args.first()
}
fn string_expr(ctx: &mut E, e: &Expr, binding: Option<&str>) -> Option<String> {
    if !matches!(unparen(e), Expr::Lit(_) | Expr::Path(_) | Expr::Macro(_)) {
        return None;
    }
    let old = binding.map(|n| (n.to_string(), ctx.env.insert(n.to_string(), K::Str)));
    let text = (ctx.infer(e) == K::Str).then(|| ctx.expr(e));
    if let Some((k, old)) = old {
        if let Some(k0) = old {
            ctx.env.insert(k, k0);
        } else {
            ctx.env.remove(&k);
        }
    }
    text
}
fn arm_body(ctx: &mut E, e: &Expr, param: &str, src: &str, helper: &str, c: &Classifier) -> Option<String> {
    if let Some(text) = string_expr(ctx, e, None) {
        return Some(text);
    }
    let Expr::Block(b) = unparen(e) else { return None };
    if b.label.is_some() {
        return None;
    }
    let [Stmt::Local(l), Stmt::Expr(Expr::Return(ret), _)] = b.block.stmts.as_slice() else { return None };
    let (bind, init) = exact_init(l, false)?;
    let Expr::Try(t) = unparen(init) else { return None };
    let f = method_call(&t.expr, "filter", 1)?;
    let (method, pat) = prefix(&f.receiver, param)?;
    let (cl, vars) = plain_closure(&f.args[0], 1)?;
    if vars[0] == helper {
        return None;
    }
    // Rust's local name is introduced only after the initializer. The
    // generated match exits the Outer Option-returning function on None.
    let g = guard(&cl.body, &vars[0], &ident(&bind), helper, c)?;
    let result = string_expr(ctx, some_arg(ret.expr.as_deref()?)?, Some(&bind))?;
    Some(format!(
        "{{ let {dst}=match try ({src}).{method}({pat}) {{ .Ok {{value}} => value, .Err {{..}} => return .None }}; if !({g}) {{ return .None }}; return .Some({result}) }}",
        dst = ident(&bind)
    ))
}
/// Called only when the enclosing return type is a supported Option<str>.
pub(super) fn emit(ctx: &mut E, b: &Block) -> Option<String> {
    let [Stmt::Local(l), Stmt::Local(k), Stmt::Expr(last, None)] = b.stmts.as_slice() else { return None };
    let (helper, init) = exact_init(l, false)?;
    let classifier = Classifier::recognize(init)?;
    if ctx.env.contains_key(&helper) {
        return None;
    } // cannot shadow a captured argument
    let (key, dispatch) = exact_init(k, false)?;
    let Expr::Match(m) = unparen(dispatch) else { return None };
    let param = path_local(&m.expr)?;
    if ctx.env.get(&param) != Some(&K::Str) || param == helper || key == helper {
        return None;
    }
    let src = ident(&param);
    // Keep contiguous literal arms as one Blood match instead of nesting an
    // if per Java key name. Guarded groups stay in their original priority.
    enum Layer {
        Literals(Vec<(String, String)>),
        Guard(String, String),
    }
    let mut groups = Vec::new();
    let mut literals = Vec::new();
    let mut end = None;
    for (i, a) in m.arms.iter().enumerate() {
        if !a.attrs.is_empty() {
            return None;
        }
        let pattern = if matches!(a.pat, Pat::Wild(_)) { None } else { Some(pat_strings(&a.pat)?.join(" | ")) };
        let result = arm_body(ctx, &a.body, &param, &src, &helper, &classifier)?;
        if let Some((_, e)) = &a.guard {
            if !literals.is_empty() {
                groups.push(Layer::Literals(std::mem::take(&mut literals)))
            }
            let cond = guard(e, &param, &src, &helper, &classifier)?;
            let cond =
                if let Some(p) = pattern { format!("((match {src} {{ {p} => true, _ => false }}) && {cond})") } else { cond };
            groups.push(Layer::Guard(cond, result))
        } else if let Some(p) = pattern {
            literals.push((p, result))
        } else {
            if i + 1 != m.arms.len() {
                return None;
            }
            if !literals.is_empty() {
                groups.push(Layer::Literals(std::mem::take(&mut literals)))
            }
            end = Some(result)
        }
    }
    let mut branch = end?;
    for group in groups.into_iter().rev() {
        branch = match group {
            Layer::Guard(cond, val) => format!("if {cond} {{ {val} }} else {{ {branch} }}"),
            Layer::Literals(lits) => format!(
                "match {src} {{ {}, _ => {{ {branch} }} }}",
                lits.into_iter().map(|(p, v)| format!("{p} => {v}")).collect::<Vec<_>>().join(", ")
            ),
        }
    }
    let last = string_expr(ctx, some_arg(last)?, Some(&key))?;
    Some(format!("{{ let {}:str={branch}; .Some({last}) }}", ident(&key)))
}
