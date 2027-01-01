// Offline upstream report oracle, with original Rust ZIP slimming and complete Checked serialization.
// The JSON fixture contains official-shaped project and version responses and a local JAR path.
use hopper_core::{library::Library, modrinth as m};
use serde_json::{Value, json};
use std::{env, fs, io::Cursor, path::Path};
fn check(c:&Value)->Result<Value,String>{
    let project=m::read_project(&c["project"],c["slug"].as_str().unwrap_or_default())?;
    let private=c["private"].as_bool().unwrap_or(false);
    if let Some(stopped)=m::stopped(&project,private){
        return serde_json::to_value(stopped).map_err(|e|e.to_string());
    }
    let m::Resolved::Ready(project,version)=m::plan(&c["project"],project,&c["versions"],c["game"].as_str(),200<<20)? else {
        return Err("Unexpected stopped plan".into());
    };
    let bytes=fs::read(c["jar"].as_str().ok_or("Missing local fixture JAR")?).map_err(|e|e.to_string())?;
    let slim=m::slim(Cursor::new(bytes))?;
    let lib=if let Some(root)=c["library"].as_str(){Library::load(Path::new(root))?}else{Library::default()};
    serde_json::to_value(m::report(&lib,&project,&version,&slim,private)?).map_err(|e|e.to_string())
}
fn main(){
    let fixture:Value=serde_json::from_str(&fs::read_to_string(env::args().nth(1).expect("fixture")).unwrap()).unwrap();
    let out:Vec<Value>=fixture.as_array().unwrap().iter().map(|x|match check(x){
        Ok(v)=>json!({"ok":true,"value":v}),
        Err(e)=>json!({"ok":false,"error":e})
    }).collect();
    println!("{}",serde_json::to_string(&out).unwrap());
}
