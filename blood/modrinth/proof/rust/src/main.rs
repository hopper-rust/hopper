// Offline oracle: only calls deterministic functions from the pinned original Rust Hopper core.
use hopper_core::modrinth as m;
use serde_json::{Value,json};
use std::{env,fs};

fn project(case:&Value)->Result<m::Project,String>{
    m::read_project(&case["project"],case["slug"].as_str().unwrap_or_default())
}
fn probe(c:&Value)->Result<Value,String>{
    let text=c["text"].as_str().unwrap_or_default();
    let game=c["game"].as_str();
    match c["op"].as_str().unwrap_or_default(){
        "slug"=>Ok(json!(m::slug(text))),
        "game_ok"=>Ok(json!(m::game_ok(text))),
        "github_repo"=>Ok(json!(m::github_repo(text).map(|(owner,repo)|json!({"owner":owner,"repo":repo})))),
        "project_url"=>Ok(json!(m::project_url(text))),
        "file_url"=>Ok(json!(m::file_url(text))),
        "read_project"=>{let p=project(c)?;Ok(json!({"slug":p.slug,"title":p.title,"icon_url":p.icon_url,"license":p.license,"source_url":p.source_url}))},
        "versions_url"=>Ok(json!(m::versions_url(&project(c)?,game))),
        "as_listed"=>Ok(json!(m::as_listed(c["versions"].as_array().cloned().unwrap_or_default()))),
        "settled"=>Ok(json!(m::settled(&c["project"],c["versions"].as_array().map(Vec::as_slice).unwrap_or_default()))),
        "plan"=>match m::plan(&c["project"],project(c)?,&c["versions"],game,c["max"].as_u64().unwrap_or(209715200))?{
            m::Resolved::Ready(_,v)=>Ok(json!({"id":v.id,"number":v.number,"file_name":v.file_name,"file_url":v.file_url,"size":v.size,"sha512":v.sha512,"games":v.games})),
            _=>Err("unexpected stopped plan".into()),
        },
        _=>Err("unsupported fixture operation".into())
    }
}
fn main(){
    let path=env::args().nth(1).expect("fixture path");
    let data:Value=serde_json::from_str(&fs::read_to_string(path).unwrap()).unwrap();
    let result:Vec<Value>=data.as_array().unwrap().iter().map(|c|match probe(c){
        Ok(value)=>json!({"ok":true,"value":value,"error":null}),
        Err(error)=>json!({"ok":false,"value":null,"error":error})
    }).collect();
    println!("{}",serde_json::to_string(&result).unwrap());
}
