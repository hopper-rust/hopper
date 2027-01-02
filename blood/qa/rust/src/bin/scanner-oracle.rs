use hopper_core::{library::Library,builds::Target};
use serde_json::{json,Value};
use std::{env,fs,path::Path};
fn main() {
    let args:Vec<String>=env::args().collect();
    if args.get(1).is_some_and(|s|s=="--slim") {
        let data=fs::read(&args[2]).unwrap();
        let slim=hopper_core::mod_page::slim(std::io::Cursor::new(&data)).unwrap();
        fs::write(&args[3],slim).unwrap();return;
    }
    let lib=if args[1].ends_with(".json") {Library::from_json(&fs::read_to_string(&args[1]).unwrap()).unwrap()} else {Library::load(Path::new(&args[1])).unwrap()};
    let cases:Vec<Value>=serde_json::from_slice(&fs::read(&args[3]).unwrap()).unwrap();
    let out:Vec<_>=cases.iter().map(|q|{
        let name=q["file"].as_str().unwrap();let path=Path::new(&args[2]).join(name);let spdx=q["spdx"].as_str().unwrap();
        let private=q["private"].as_bool().unwrap_or(false);
        let bytes=fs::read(&path).unwrap_or_else(|err| panic!("Cannot read fixture {}: {err}", path.display()));
        let bytes=if q["slim_first"].as_bool()==Some(true){hopper_core::mod_page::slim(std::io::Cursor::new(&bytes)).unwrap()}else{bytes};
        match hopper_core::check_for(&lib,spdx,Some(&bytes),private){
            Ok(r)=>{let r=if let Some(t)=q["target"].as_str(){r.for_game(Target::parse(t).unwrap())}else{r};json!({"file":name,"report":r,"error":null})}
            Err(e)=>json!({"file":name,"report":null,"error":e.0}),
        }
    }).collect();
    println!("{}",json!(out));
}
