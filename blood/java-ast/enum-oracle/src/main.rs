use std::io::Read;
use hopper_core::{convert::{JavaFile,convert},generate::key_id,library::Library};
use serde_json::{json,Value};
fn main(){
    let mut input=String::new();std::io::stdin().read_to_string(&mut input).unwrap();
    let value:Vec<Value>=serde_json::from_str(&input).unwrap();
    let files:Vec<JavaFile>=value.iter().map(|v|JavaFile{path:v["path"].as_str().unwrap().into(),text:v["text"].as_str().unwrap().into()}).collect();
    let lib=std::env::args().nth(1).map(|path|Library::load(std::path::Path::new(&path)).unwrap()).unwrap_or_default();
    let out=convert(&lib,&files,&key_id);
    let c=out.classes;
    println!("{}",json!({"files":c.files,"keeps":c.keeps,"draws":c.draws,"methods":c.methods,"statements":c.statements,"left":c.left}));
}
