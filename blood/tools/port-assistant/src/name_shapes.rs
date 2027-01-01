//! Exact AST shapes for the two original ASCII name splitters and the
//! keyword-escaping composition. Refuse modified bodies or nonstandard
//! source resolution; keyword literals are extracted from the real AST.
use super::*;
fn original(r: &mut R, module: &str, name: &str) -> Option<(String, ItemFn)> {
    let (path, item) = r.resolve(module, name, 0)?;
    let Item::Fn(f) = item else { return None };
    if f.sig.ident != name
        || !f.attrs.iter().all(doc)
        || f.sig.asyncness.is_some()
        || f.sig.unsafety.is_some()
        || f.sig.abi.is_some()
        || !f.sig.generics.params.is_empty()
        || f.sig.inputs.len() != 1
    {
        return None;
    }
    let FnArg::Typed(t) = f.sig.inputs.first()? else { return None };
    let expected: Type = parse_quote!(&str);
    if tokens(&t.ty) != tokens(&expected)
        || !matches!(t.pat.as_ref(),Pat::Ident(p) if p.ident=="name"&&p.by_ref.is_none()&&p.mutability.is_none()&&p.subpat.is_none())
    {
        return None;
    }
    if !matches!(&f.sig.output,ReturnType::Type(_,t) if matches!(t.as_ref(),Type::Path(p) if p.path.is_ident("String"))) {
        return None;
    }
    r.unshadowed(&path, "String")?;
    Some((path, f))
}
fn remember(r: &mut R, path: &str, f: &ItemFn, fun: &str, code: String) -> Option<String> {
    let n = f.sig.ident.to_string();
    let source = span_text(&r.module(path)?.text, f.span());
    r.evidence.insert((path.into(), n.clone()), Evidence { path: path.into(), symbol: n, source });
    r.helpers.insert(fun.into(), code);
    Some(fun.into())
}
fn shape(f: &ItemFn, body: Block) -> bool {
    tokens(&f.block) == tokens(&body)
}
fn class_snake(r: &mut R, path: &str, f: &ItemFn) -> Option<String> {
    let expected: Block = parse_quote!({
        let letters: Vec<char> = name.replace('$', "_").chars().collect();
        let mut out = String::new();
        for (i, c) in letters.iter().enumerate() {
            let before = i.checked_sub(1).map(|i| letters[i]);
            let next = letters.get(i + 1).is_some_and(char::is_ascii_lowercase);
            let starts = c.is_ascii_uppercase() && before.is_some_and(|b| !b.is_ascii_uppercase() || next);
            if (starts || *c == '_') && !out.ends_with('_') {
                out.push('_');
            }
            if *c != '_' {
                out.push(c.to_ascii_lowercase());
            }
        }
        out
    });
    if !shape(f, expected) {
        return None;
    }
    r.unshadowed(path, "Vec")?;
    let name = "hopper_name_acronym_snake";
    let code = r#"priv fn hopper_name_acronym_snake(name:str)->str{
    let letters:Vec<u32>=[]
    for (_,c) in name.char_indices(){letters.push(if c==36u32{95u32}else{c})}
    let out=""
    for i in 0u64..letters.len(){
        let c=letters[i]
        let uppercase=c>=65u32&&c<=90u32
        let next=i+1u64<letters.len()&&letters[i+1u64]>=97u32&&letters[i+1u64]<=122u32
        let starts=uppercase&&i>0u64&&(!(letters[i-1u64]>=65u32&&letters[i-1u64]<=90u32)||next)
        if (starts||c==95u32)&&!out.ends_with("_"){out.push("_")}
        if c!=95u32{out.push(std.text.from_scalar(if uppercase{c+32u32}else{c}))}
    }
    out
}"#;
    remember(r, path, f, name, code.into())
}
fn java_snake(r: &mut R, path: &str, f: &ItemFn) -> Option<String> {
    let expected: Block = parse_quote!({
        let mut out = String::new();
        for (i, c) in name.chars().enumerate() {
            if c.is_ascii_uppercase() {
                if i > 0 {
                    out.push('_');
                }
                out.push(c.to_ascii_lowercase());
            } else {
                out.push(c);
            }
        }
        out
    });
    if !shape(f, expected) {
        return None;
    }
    let name = "hopper_name_each_upper_snake";
    remember(
        r,
        path,
        f,
        name,
        r#"priv fn hopper_name_each_upper_snake(name:str)->str{
    let out=""
    for (i,c) in name.char_indices(){
        if c>=65u32&&c<=90u32{
            if i>0u64{out.push("_")}
            out.push(std.text.from_scalar(c+32u32))
        }else{out.push(std.text.from_scalar(c))}
    }
    out
}"#
        .into(),
    )
}
fn keyword(r: &mut R, path: &str, f: &ItemFn) -> Option<String> {
    let Some(Stmt::Item(Item::Const(k))) = f.block.stmts.first() else { return None };
    let ty: Type = parse_quote!(&[&str]);
    if k.ident != "TAKEN" || !k.attrs.iter().all(doc) || tokens(&k.ty) != tokens(&ty) {
        return None;
    }
    let Expr::Reference(re) = k.expr.as_ref() else { return None };
    if re.mutability.is_some() {
        return None;
    }
    let Expr::Array(arr) = re.expr.as_ref() else { return None };
    let mut words = vec![];
    for a in &arr.elems {
        let Expr::Lit(l) = a else { return None };
        let Lit::Str(s) = &l.lit else { return None };
        let word = s.value();
        if word.is_empty() || !word.bytes().all(|b| b.is_ascii_alphabetic() || b == b'_') || words.contains(&word) {
            return None;
        }
        words.push(word)
    }
    let rest: Block = Block { brace_token: f.block.brace_token, stmts: f.block.stmts.iter().skip(1).cloned().collect() };
    let expected: Block = parse_quote!({
        let name = snake(name).replace('$', "_");
        if name == "invocation" || TAKEN.contains(&name.as_str()) { name + "_" } else { name }
    });
    if tokens(&rest) != tokens(&expected) {
        return None;
    }
    let (snake_path, snake) = original(r, path, "snake")?;
    let dependency = java_snake(r, &snake_path, &snake)?;
    words.push("invocation".into());
    let tags = words.iter().map(|x| bstr(x)).collect::<Vec<_>>().join(" | ");
    let name = "hopper_name_keyword_variable";
    let code = format!(
        "priv fn {name}(name:str)->str{{ let n={dependency}(name).replace(\"$$\",\"_\"); if match n{{{tags}=>true,_=>false}}{{\"${{n}}_\"}}else{{n}} }}"
    );
    remember(r, path, f, name, code)
}
pub(super) fn emit(r: &mut R, module: &str, n: &str) -> Option<String> {
    let (path, f) = original(r, module, n)?;
    if let Some(c) = class_snake(r, &path, &f) {
        return Some(c);
    }
    if let Some(c) = java_snake(r, &path, &f) {
        return Some(c);
    }
    if let Some(c) = keyword(r, &path, &f) {
        return Some(c);
    }
    let expected: Block = parse_quote!({ java::variable(&snake(name)) });
    if !shape(&f, expected) {
        return None;
    }
    let m = r.module(&path)?;
    let imp = m.imports.get("java")?;
    // Explicit, direct parent java module import, not inferred basename.
    if imp != &vec!["super".to_string(), "java".to_string()] {
        return None;
    }
    let mut parent = moddir(&path)?;
    if !parent.pop() {
        return None;
    }
    let p = r.module_at(&parent)?;
    let pm = r.module(&p)?;
    if !pm.items.iter().any(|i| matches!(i,Item::Mod(m) if m.ident=="java"&&m.content.is_none()&&m.attrs.iter().all(doc))) {
        return None;
    }
    let java = r.module_at(&parent.join("java"))?;
    let (dep_path, dep) = original(r, &java, "variable")?;
    let (snake_path, snake) = original(r, &path, "snake")?;
    let snake_name = class_snake(r, &snake_path, &snake)?;
    let dep_name = keyword(r, &dep_path, &dep)?;
    let name = "hopper_name_composed_variable";
    remember(r, &path, &f, name, format!("priv fn {name}(name:str)->str{{ {dep_name}({snake_name}(name)) }}"))
}
