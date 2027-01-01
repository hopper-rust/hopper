use hopper_core::{license,meta};
use serde_json::{Value,json};
use std::{env,fs};
fn text(q:&Value,k:&str)->Option<String>{q[k].as_str().map(str::to_owned)}
fn query(q:&Value)->Value {
    let files=meta::Files{fabric:text(q,"fabric"),neoforge:text(q,"neoforge"),forge:text(q,"forge"),manifest:text(q,"manifest")};
    let txt=q["text"].as_str().unwrap_or("");
    match q["op"].as_str().unwrap() {
        "read"=>match meta::read(&files){
          Ok(m)=>json!({"ok":true,"error":null,"data":{"loader":m.loader,"id":m.id,"name":m.name,"version":m.version,"description":m.description,"authors":m.authors,"environment":m.environment,"requires":m.requires}}),
          Err(e)=>json!({"ok":false,"data":null,"error":e})},
        "licenses"=>json!(files.licenses().iter().map(|s|json!({"file":s.file,"license":s.license})).collect::<Vec<_>>()),
        "check"=>json!(license::check(txt)), "closed-text"=>json!(license::closed_text(txt)),
        "conflict"=>json!(license::conflict(txt,q["typed"].as_str().unwrap_or(""))),
        unknown=>panic!("unknown operation: {unknown}")
    }
}
fn main(){
    let a:Vec<String>=env::args().collect();
    if a[1]=="--loader-of"{println!("{}",json!(meta::loader_of(&fs::read(&a[2]).unwrap())));return;}
    let q:Vec<Value>=serde_json::from_slice(&fs::read(&a[1]).unwrap()).unwrap();
    println!("{}",json!(q.iter().map(query).collect::<Vec<_>>()));
}
