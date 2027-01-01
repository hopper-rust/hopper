// Calls the real pinned core. Canonical JSON only; no parallel selector.
use hopper_core::builds::{self,Target};
use serde_json::{Value,json};
use std::{env,fs};
fn strings(v:&Value)->Vec<String>{v.as_array().into_iter().flatten().filter_map(|x|x.as_str().map(str::to_owned)).collect()}
fn query(q:&Value)->Value{
    let t=Target::parse(q["target"].as_str().unwrap_or("")).unwrap();
    let name=q["name"].as_str().unwrap_or("");
    let symbol=q["symbol"].as_str().unwrap_or("");
    let sig=q["signature"].as_str().unwrap_or("");
    let gs=strings(&q["games"]);
    match q["op"].as_str().unwrap(){
        "all"=>json!(builds::all(t)), "newest"=>json!(builds::newest(t)),
        "oldest-with"=>json!(builds::oldest_with(t,strings(&q["symbols"]).iter().map(String::as_str))),
        "newest-for"=>json!(builds::newest_for(t,&gs)),"hooks"=>json!(t.hooks()), "parts"=>json!(t.parts()),
        "client-hook"=>json!(t.client_hook(symbol,sig)), "words"=>json!(t.words(name)),
        other=>{let Some(b)=builds::find(t,name) else{return Value::Null}; match other{
            "find"=>json!(b),"short"=>json!(b.short()),"label"=>json!(b.label()),
            "fits"=>json!(b.fits(&gs)),"has"=>json!(b.has(symbol)),"was"=>json!(b.was.get(symbol)),_=>panic!("unsupported query")
        }}
    }
}
fn main() {
    let cases:Vec<Value>=serde_json::from_str(&fs::read_to_string(env::args().nth(1).expect("query JSON")).unwrap()).unwrap();
    println!("{}",json!(cases.iter().map(query).collect::<Vec<_>>()));
}
