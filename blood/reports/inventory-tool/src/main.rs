// Inventory source syntax, not lines that look like fn inside strings or test data.
use std::{env, fs, io, path::{Path, PathBuf}};
use syn::{Attribute, ItemFn, ImplItemFn, ItemImpl, ItemMod, TraitItemFn, ItemTrait, Type,
          visit::{self, Visit}, Signature};

fn test_only(attrs: &[Attribute]) -> bool {
    attrs.iter().any(|a| a.path().is_ident("test") ||
        (a.path().is_ident("cfg") && a.parse_args::<syn::Ident>().is_ok_and(|i| i == "test")))
}
struct Functions { file: String, stack: Vec<String> }
impl Functions {
    fn named(&mut self, sig: &Signature, kind: &str) {
        let id=sig.ident.to_string();
        self.stack.push(id);
        println!("{}\t{}\t{}\t{}", self.file, sig.ident.span().start().line, self.stack.join("::"), kind);
    }
}
impl<'a> Visit<'a> for Functions {
    fn visit_item_mod(&mut self, node: &'a ItemMod) {
        if test_only(&node.attrs) {return;} self.stack.push(node.ident.to_string());
        visit::visit_item_mod(self,node); self.stack.pop();
    }
    fn visit_item_fn(&mut self, node: &'a ItemFn) {
        if test_only(&node.attrs){return;} self.named(&node.sig,"function");
        visit::visit_item_fn(self,node); self.stack.pop();
    }
    fn visit_item_impl(&mut self, node: &'a ItemImpl) {
        if test_only(&node.attrs){return;}
        let mut name = match &*node.self_ty {
            Type::Path(p) => p.path.segments.last().unwrap().ident.to_string(),
            other => panic!("unsupported impl type in {}: {}",self.file,std::mem::size_of_val(other)),
        };
        if let Some((_,tr,_))=&node.trait_ { name=format!("{} as {}",name,tr.segments.last().unwrap().ident); }
        self.stack.push(name);visit::visit_item_impl(self,node);self.stack.pop();
    }
    fn visit_impl_item_fn(&mut self,node:&'a ImplItemFn) {
        if test_only(&node.attrs){return;} self.named(&node.sig,"method");
        visit::visit_impl_item_fn(self,node);self.stack.pop();
    }
    fn visit_item_trait(&mut self,node:&'a ItemTrait) {
        if test_only(&node.attrs){return;} self.stack.push(node.ident.to_string());
        visit::visit_item_trait(self,node);self.stack.pop();
    }
    fn visit_trait_item_fn(&mut self,node:&'a TraitItemFn) {
        if test_only(&node.attrs){return;} self.named(&node.sig,"trait-method");
        visit::visit_trait_item_fn(self,node);self.stack.pop();
    }
}
fn walk(dir:&Path,out:&mut Vec<PathBuf>)->io::Result<()> {
    for e in fs::read_dir(dir)? {let p=e?.path();if p.is_dir(){walk(&p,out)?}
        else if p.extension().is_some_and(|e|e=="rs")&&p.file_name().is_some_and(|f|f!="tests.rs"){out.push(p);}} Ok(())
}
fn main()->Result<(),Box<dyn std::error::Error>> {
    let root=PathBuf::from(env::args().nth(1).unwrap_or_else(||".".into()));
    let mut files=Vec::new();
    for d in ["core/src","core/examples","cli/src","server/src","web/src"] {walk(&root.join(d),&mut files)?;}
    files.push(root.join("server/build.rs"));files.sort();
    for path in files {let mut finder=Functions{file:path.strip_prefix(&root)?.display().to_string(),stack:vec![]};
        finder.visit_file(&syn::parse_file(&fs::read_to_string(&path)?)?);}
    Ok(())
}
