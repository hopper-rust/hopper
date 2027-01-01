use super::{own::Own,state};use tree_sitter::Node;use std::collections::{BTreeMap,BTreeSet};
use serde_json::{Value,json};
#[derive(Debug,Clone,Copy,PartialEq,Eq,PartialOrd,Ord)]
enum Item {
    /// A method or constructor, by its number.
    Method(usize),
    /// A constant, or an enum's field, by its class and number there.
    Field(usize, usize),
    /// `new()` of a class that has no constructor.
    New(usize),
}

#[derive(Debug,Clone,Copy,PartialEq,Eq,PartialOrd,Ord)]
pub(super) struct Used(Item);
struct Field<'t>{java:&'t str,sites:Vec<(usize,Node<'t>)>}
struct Info<'t>{fields:Vec<Field<'t>>}
struct Method<'t>{class:usize,node:Node<'t>}
struct All<'t>{own:&'t Own<'t>,classes:Vec<Info<'t>>,methods:Vec<Method<'t>>}
struct W{needs:BTreeSet<Item>}
struct Done{written:BTreeMap<Item,W>}
pub(super) struct Ready<'t>{all:All<'t>,done:Done}
impl<'t> Ready<'t>{
fn all_needed(&self, used: impl Iterator<Item = Used>) -> BTreeSet<Item> {
        let (mut next, mut seen): (Vec<Item>, _) = (used.map(|u| u.0).collect(), BTreeSet::new());
        while let Some(item) = next.pop() {
            if seen.insert(item) {
                next.extend(self.done.written.get(&item).into_iter().flat_map(|w| &w.needs));
            }
        }
        seen
    }
pub fn changing(&self, used: impl Iterator<Item = Used>) -> Vec<(super::state::Field<'t>, &[(usize, Node<'t>)])> {
        let kept = self.all_needed(used).into_iter().filter_map(|item| match item {
            Item::Field(class, i) => Some((class, &self.all.classes[class].fields[i])),
            _ => None,
        });
        kept.filter(|(_, f)| !f.sites.is_empty()).map(|(class, f)| ((class, f.java), &f.sites[..])).collect()
    }
pub fn methods(&self) -> impl Iterator<Item = (usize, std::ops::Range<usize>)> + '_ {
        self.done.written.keys().filter_map(|item| match item {
            Item::Method(m) => {
                let of = &self.all.methods[*m];
                Some((self.all.own.classes()[of.class].place.file, of.node.byte_range()))
            }
            _ => None,
        })
    }
}
pub(super) fn item(v:&Value)->Used{let k=v["kind"].as_u64().unwrap();let owner=v["owner"].as_u64().unwrap() as usize;let i=v["index"].as_u64().unwrap() as usize;Used(match k{0=>Item::Method(i),1=>Item::Field(owner,i),2=>Item::New(owner),_=>panic!()})}
pub(super) fn item_json(v:Used)->Value{match v.0{Item::Method(i)=>json!({"kind":0,"owner":0,"index":i}),Item::Field(c,i)=>json!({"kind":1,"owner":c,"index":i}),Item::New(c)=>json!({"kind":2,"owner":c,"index":0})}}
pub(super) fn make<'t>(own:&'t Own<'t>,nodes:&[Vec<Node<'t>>],input:&Value,fields:&[(usize,state::Field<'t>)],methods:&[(usize,usize,Node<'t>)])->Ready<'t>{
    let mut cs:Vec<_>=own.classes().iter().map(|_|Info{fields:Vec::new()}).collect();
    for f in input["fields"].as_array().unwrap(){
        let id=f["field_id"].as_u64().unwrap() as usize;let field=fields.iter().find(|(i,_)|*i==id).unwrap().1;
        let Item::Field(c,i)=item(&f["item"]).0 else{panic!()};assert_eq!(field.0,c);
        while cs[c].fields.len()<=i{cs[c].fields.push(Field{java:"",sites:Vec::new()})}
        let sites=f["sites"].as_array().unwrap().iter().map(|s|{
           let file=s["file"].as_u64().unwrap() as usize;let n=s["node"].as_u64().unwrap() as usize;(file,nodes[file][n])}).collect();
        cs[c].fields[i]=Field{java:field.1,sites};
    }
    let mut ms=Vec::new();
    for m in input["methods"].as_array().unwrap(){
        let id=m["method_id"].as_u64().unwrap() as usize;let (_,class,node)=*methods.iter().find(|(i,_,_)|*i==id).unwrap();
        let Item::Method(i)=item(&m["item"]).0 else{panic!()};
        while ms.len()<=i{ms.push(Method{class:0,node:nodes[0][0]})}
        ms[i]=Method{class,node};
    }
    let written=input["written"].as_array().unwrap().iter().map(|v|(item(&v["item"]).0,W{needs:v["needs"].as_array().unwrap().iter().map(|v|item(v).0).collect()})).collect();
    Ready{all:All{own,classes:cs,methods:ms},done:Done{written}}
}
pub(super) fn needed_json(ready:&Ready,used:Vec<Used>)->Value{
    json!(ready.all_needed(used.into_iter()).into_iter().map(|i|item_json(Used(i))).collect::<Vec<_>>())
}
pub(super) fn changing_json<'t>(ready:&Ready<'t>,used:Vec<Used>,fields:&[(usize,state::Field<'t>)],ids:&Value,nodes:&[Vec<Node<'t>>])->Value{
    json!(ready.changing(used.into_iter()).into_iter().map(|(field,sites)|{
        let id=fields.iter().find(|(_,f)|*f==field).unwrap().0;
        let item=ids["fields"].as_array().unwrap().iter().find(|f|f["field_id"].as_u64()==Some(id as u64)).unwrap()["item"].clone();
        let sites:Vec<_>=sites.iter().map(|(file,node)|json!({"file":file,"node":nodes[*file].iter().position(|n|n.id()==node.id()).unwrap()})).collect();
        json!({"item":item,"field_id":id,"sites":sites})
    }).collect::<Vec<_>>())
}
