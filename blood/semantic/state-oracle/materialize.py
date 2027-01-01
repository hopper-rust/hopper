#!/usr/bin/env python3
"""Materialize literal original state.rs and Ready algorithms against real Rust Java AST.

The class writer's already-produced Ready item dependency/site inventory is
provided as data by the fixture; the original Ready and Check functions run
unchanged. The oracle uses actual original Own/Finder sources and Tree-sitter,
not an approximation of original ownership resolution.
"""
import argparse,hashlib,json,pathlib
p=argparse.ArgumentParser();p.add_argument("--upstream",required=True,type=pathlib.Path);a=p.parse_args()
src=a.upstream/"core/src/convert";dest=pathlib.Path(__file__).resolve().parent/"src"
state=(src/"state.rs").read_text();classes=(src/"classes.rs").read_text();kept=(src/"classes/kept.rs").read_text()
def between(s,x,y):
    i=s.index(x);return s[i:s.index(y,i)]
def method(s,x):
    i=s.index(x);return s[i:s.index("\n    }",i)+6]
prefix=(dest.parent.parent/"oracle/src/main.rs").read_text().split("#[derive(serde::Deserialize)]\nstruct Input")[0]
(dest/"own.rs").write_bytes((src/"own.rs").read_bytes())
written=between(state,"pub(super) type Field", "/// A variable of the port.")
check=between(state,"struct Check<'o, 't>", "#[cfg(test)]")
imports=between(state,"fn imports_static(", "/// `fooBar`")
stale=method(state,"pub fn stale(")
(dest/"state.rs").write_text('''use super::{Own,Finder,text,walk,mixin::annotations,own::{is,simple},classes::{Ready,Used}};
use std::collections::{BTreeMap,BTreeSet};
use tree_sitter::Node;
'''+written+'''pub struct State<'t>(std::marker::PhantomData<&'t ()>);
impl<'t> State<'t>{'''+stale+"\n}\n"+imports+check+r'''
use serde_json::{Value,json};
pub fn check_projection<'t>(own:&Own<'t>,nodes:&[Vec<Node<'t>>],written:&Written,ready:&Ready<'t>,fields:&[(usize,Field<'t>)],queries:&[Value],vars:&[usize],previous:&[usize],round:usize)->Value{
    let mut check=Check::new(own,nodes,written);
    check.methods=ready.methods().collect();
    let site_queries:Vec<_>=queries.iter().map(|q|{let file=q["file"].as_u64().unwrap() as usize;let node=q["node"].as_u64().unwrap() as usize;
      let n=nodes[file][node];json!({"node":q,"converted":check.is_converted(file,n),"runs_converted":check.runs_converted(file,n,&mut BTreeSet::new())})}).collect();
    let plain=Check::new(own,nodes,written);
    let field_queries:Vec<_>=vars.iter().map(|id|{let f=fields.iter().find(|(i,_)|i==id).unwrap().1;
      json!({"field_id":id,"only_converted":plain.only_converted(f)})}).collect();
    let original=State::stale(own,nodes,written,ready);
    let mut stale:Vec<_>=original.into_iter().map(|f|fields.iter().find(|(_,v)|*v==f).unwrap().0).collect();stale.sort();
    let mut more:Vec<_>=stale.iter().filter(|f|!previous.contains(f)).copied().collect();more.sort();
    let mut next_stale=previous.to_vec();next_stale.extend(&more);next_stale.sort();
    let mut kept_vars=Vec::new();let mut removed=Vec::new();
    for id in vars{let f=fields.iter().find(|(i,_)|i==id).unwrap().1;if plain.only_converted(f){kept_vars.push(*id)}else{removed.push(*id)}}
    let converged=removed.is_empty()&&more.is_empty();let r=if converged{round}else{round+1};
    if !converged&&r==8{kept_vars.clear()}
    json!({"site_queries":site_queries,"field_queries":field_queries,"stale":stale,"round":{"variables":kept_vars,"stale":next_stale,"removed":removed,"new_stale":more,"round":r,"converged":converged,"classes_enabled":r<8}})
}
''')
item=between(classes,"enum Item {","struct Field<'t>")
ready_methods="\n".join(method(classes,x) for x in ["fn all_needed(","pub fn changing(","pub fn methods("])
(dest/"classes.rs").write_text('''use super::{own::Own,state};use tree_sitter::Node;use std::collections::{BTreeMap,BTreeSet};
use serde_json::{Value,json};
#[derive(Debug,Clone,Copy,PartialEq,Eq,PartialOrd,Ord)]
'''+item+'''#[derive(Debug,Clone,Copy,PartialEq,Eq,PartialOrd,Ord)]
pub(super) struct Used(Item);
struct Field<'t>{java:&'t str,sites:Vec<(usize,Node<'t>)>}
struct Info<'t>{fields:Vec<Field<'t>>}
struct Method<'t>{class:usize,node:Node<'t>}
struct All<'t>{own:&'t Own<'t>,classes:Vec<Info<'t>>,methods:Vec<Method<'t>>}
struct W{needs:BTreeSet<Item>}
struct Done{written:BTreeMap<Item,W>}
pub(super) struct Ready<'t>{all:All<'t>,done:Done}
impl<'t> Ready<'t>{
'''+ready_methods+'''\n}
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
''')
# Literal original kept use and mutation classification, no alternate Java parser.
uses=between(kept,"pub(super) struct Use", "/// Marks the fields")
# MAX_LEVELS uses super::MAX_HEIGHT from original class writer.
may=between(kept,"fn may_change(", "/// Finds the methods")
(dest/"kept.rs").write_text('''use super::{own::{Own,simple},Finder,text,state};use std::collections::BTreeSet;use tree_sitter::Node;use serde_json::{Value,json};
'''+uses+may+'''
pub(super) fn sites<'t>(own:&Own<'t>,nodes:&[Vec<Node<'t>>],field:state::Field<'t>,shared:bool,has_shared:bool)->Value{
   let of_class=&own.classes()[field.0];
   let mut known_all=true;let mut found=Vec::new();
   for of in uses(own,nodes).iter().filter(|u|u.name==field.1){
       let src=own.files[of.file].text;
       if of.deep{known_all=false;break;}
       let known=match of.of{
           Some(other) if other!=field=>continue,
           Some(_)=>true,
           None if of.node.kind()=="identifier"=>{
               let (one,every)=(format!("{}.{};",of_class.written,field.1),format!("{}.*;",of_class.written));
               if of.file!=of_class.place.file&&!src.contains(&one)&&!src.contains(&every){continue;}false
           },
           None=>{
               let object=of.node.child_by_field_name("object").map_or("",|o|text(o,src));
               if simple(object)!=of_class.written&&object!="this"{continue;}false
           }
       };
       if !has_shared&&!may_change(of,shared,src){continue;}
       found.push(json!({"file":of.file,"node":nodes[of.file].iter().position(|n|n.id()==of.node.id()).unwrap()}));
       let mut up=of.node.parent();let mut method=false;
       while let Some(n)=up{if n.kind()=="method_declaration"||n.kind()=="constructor_declaration"{method=true;break;}up=n.parent();}
       if !known||!method {known_all=false;break}
   }
   json!({"sites":found,"known":known_all})
}
''')
(dest/"main.rs").write_text(prefix+r'''
mod classes;mod state;mod kept;const MAX_HEIGHT:usize=64;
use serde_json::{Value,json};
use classes::{item,item_json};
fn num(v:&Value,key:&str)->usize{v[key].as_u64().unwrap() as usize}
fn at(v:&Value)->state::At{(num(v,"file"),num(v,"byte"))}
fn at_json(v:state::At)->Value{json!({"file":v.0,"byte":v.1})}
fn range(v:&Value)->(usize,std::ops::Range<usize>){(num(v,"file"),num(v,"start")..num(v,"end"))}
fn range_json(v:&(usize,std::ops::Range<usize>))->Value{json!({"file":v.0,"start":v.1.start,"end":v.1.end})}
fn written(v:&Value)->state::Written{state::Written{
converted:v["converted"].as_array().unwrap_or(&vec![]).iter().map(at).collect(),
kept:v["kept"].as_array().unwrap_or(&vec![]).iter().map(range).collect(),
used:v["used"].as_array().unwrap_or(&vec![]).iter().map(item).collect(),
listeners:v["listeners"].as_array().unwrap_or(&vec![]).iter().map(at).collect(),
given:v["given"].as_array().unwrap_or(&vec![]).iter().map(at).collect()}}
fn written_json(w:&state::Written)->Value{json!({"converted":w.converted.iter().copied().map(at_json).collect::<Vec<_>>(),"kept":w.kept.iter().map(range_json).collect::<Vec<_>>(),"used":w.used.iter().copied().map(item_json).collect::<Vec<_>>(),"listeners":w.listeners.iter().copied().map(at_json).collect::<Vec<_>>(),"given":w.given.iter().copied().map(at_json).collect::<Vec<_>>()})}
fn main(){
 use std::io::Read;let mut input=String::new();std::io::stdin().read_to_string(&mut input).unwrap();let v:Value=serde_json::from_str(&input).unwrap();
 if v["mode"]=="written-state"{
   let mut w=written(&v["written"]);let mut steps=Vec::new();
   for a in v["actions"].as_array().unwrap(){
      let before=w.len();let op=a["op"].as_str().unwrap();let mut suffix=None;
      let n=&a["checkpoint"];
      match op{"cut"=>w.cut((num(n,"converted"),num(n,"kept"),num(n,"used"))),"split"=>suffix=Some(written_json(&w.split((num(n,"converted"),num(n,"kept"),num(n,"used"))))),"add"=>w.add(written(&a["other"])),"len"=>{},_=>panic!()}
      steps.push(json!({"op":op,"before":{"converted":before.0,"kept":before.1,"used":before.2},"after":written_json(&w),"suffix":suffix}));
   }
   println!("{}",json!(steps));return;
 }
 let inputs:Vec<(String,String)>=v["files"].as_array().unwrap().iter().map(|f|(f["path"].as_str().unwrap().to_string(),f["text"].as_str().unwrap().to_string())).collect();
 let mut parser=tree_sitter::Parser::new();parser.set_language(&tree_sitter_java::LANGUAGE.into()).unwrap();
 let files:Vec<_>=inputs.iter().map(|(path,text)|Source{path,text,tree:parser.parse(text,None).unwrap()}).collect();
 let mut extended=BTreeSet::new();
 for f in &files{let mut ns=Vec::new();walk(f.tree.root_node(),&mut ns);for n in ns{
  if n.kind()=="superclass"{extended.extend(n.named_child(0).map(|t|own::simple(text(t,f.text))));}
  if n.kind()=="object_creation_expression"&&n.named_children(&mut n.walk()).any(|c|c.kind()=="class_body"){let ty=n.child_by_field_name("type").map(|t|text(t,f.text)).unwrap_or("");extended.insert(own::simple(ty));}
 }}
 let own=Own::new(&files,files.iter().map(|f|imports(f.tree.root_node(),f.text)).collect(),&extended);
 let nodes=state::nodes(&own);
 let class_for=|r:&Value|{let file=num(r,"file");let node=nodes[file][num(r,"node")];own.classes().iter().position(|c|c.place.file==file&&c.node.id()==node.id()).unwrap()};
 let fields:Vec<_>=v["field_ids"].as_array().unwrap().iter().map(|f|{let class=class_for(&f["owner"]);let name=f["name"].as_str().unwrap();let name=*own.classes()[class].declared.keys().find(|s|**s==name).unwrap();(num(f,"id"),(class,name))}).collect();
 let methods:Vec<_>=v["method_ids"].as_array().unwrap().iter().map(|m|{let class=class_for(&m["owner"]);let at=&m["at"];let node=nodes[num(at,"file")][num(at,"node")];(num(m,"id"),class,node)}).collect();
 let w=written(&v["written"]);let ready=classes::make(&own,&nodes,&v["ready"],&fields,&methods);
 let vars:Vec<_>=v["variables"].as_array().unwrap_or(&vec![]).iter().map(|n|n.as_u64().unwrap() as usize).collect();
 let previous:Vec<_>=v["stale"].as_array().unwrap_or(&vec![]).iter().map(|n|n.as_u64().unwrap() as usize).collect();
 let queries=v["queries"].as_array().unwrap_or(&vec![]).clone();
 let mut result=state::check_projection(&own,&nodes,&w,&ready,&fields,&queries,&vars,&previous,v["round"].as_u64().unwrap_or(0) as usize);
 result["nodes"]=json!(nodes.iter().enumerate().map(|(file,n)|n.iter().enumerate().map(|(i,_)|json!({"file":file,"node":i})).collect::<Vec<_>>()).collect::<Vec<_>>());
 result["needed"]=classes::needed_json(&ready,w.used.clone());
 result["changing"]=classes::changing_json(&ready,w.used.clone(),&fields,&v["ready"],&nodes);
 result["method_ranges"]=json!(ready.methods().map(|(f,r)|range_json(&(f,r))).collect::<Vec<_>>());
 result["field_sites"]=json!(v["retained_fields"].as_array().unwrap_or(&vec![]).iter().map(|p|{
   let id=num(p,"field_id");let field=fields.iter().find(|(i,_)|*i==id).unwrap().1;
   let mut out=kept::sites(&own,&nodes,field,p["shared"].as_bool().unwrap(),p["has_shared"].as_bool().unwrap());out["field_id"]=json!(id);out
 }).collect::<Vec<_>>());
 println!("{}",result);
}
''')
proof={"source_sha256":{n:hashlib.sha256((src/n).read_bytes()).hexdigest() for n in ["state.rs","classes.rs","classes/kept.rs","own.rs","mod.rs","mixin.rs"]},"literal_functions":["Written","Check","State::stale","state::nodes","Ready::all_needed","Ready::changing","Ready::methods","kept::uses","kept::may_change"],"note":"Ready writer inventory supplied to actual original algorithms; kept site selection driver mirrors original changes loop for explicitly supplied shared flags."}
(dest.parent/"source-proof.json").write_text(json.dumps(proof,indent=2)+"\n")
