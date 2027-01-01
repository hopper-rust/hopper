// Tiny independent driver for the real pinned Rust converter and project renderer.
use hopper_core::{builds::{self,Target},convert::{self,JavaFile},generate::{self,Source},library::Library};
use serde_json::Value;
use std::path::Path;
fn main(){
    let args:Vec<_>=std::env::args().collect();
    let q:Value=serde_json::from_slice(&std::fs::read(&args[2]).unwrap()).unwrap();
    let target=match q["target"].as_str().unwrap(){"horizon"=>Target::Horizon,"sunrise"=>Target::Sunrise,_=>panic!("bad target")};
    let build=builds::find(target,q["build"].as_str().unwrap()).unwrap();
    let lib=Library::load(Path::new(&args[1])).unwrap();
    let inputs=q["java_files"].as_array().map(|files|files.iter().map(|f|JavaFile{path:f["path"].as_str().unwrap().into(),text:f["text"].as_str().unwrap().into()}).collect::<Vec<_>>());
    let converted=inputs.as_ref().map(|f|convert::convert(&lib,f,&generate::key_id)).or_else(||q["converted"].is_object().then(generate::Converted::default));
    let source=Source{title:q["title"].as_str().unwrap(),url:q["url"].as_str().unwrap_or(""),license:q["license"].as_str().unwrap(),
      converted:converted.as_ref().map(|c|(c,q["converted_from"].as_str().unwrap_or(""))),unconverted:q["unconverted"].as_str(),
      source_code:q["source_code"].as_str(),build,sha512:q["sha512"].as_str(),private:q["private"].as_bool().unwrap_or(false)};
    let jar=std::fs::read(&args[3]).unwrap();
    match generate::generate(&lib,&source,&jar){
       Ok(project)=>std::fs::write(&args[4],project.zip().unwrap()).unwrap(),
       Err(e)=>{eprintln!("{e}");std::process::exit(1)}
    }
}
