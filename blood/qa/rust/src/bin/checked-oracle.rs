// Compose public, offline upstream calls with the same saved answers as Blood.
use hopper_core::{library::Library,mod_page as m};
use serde_json::Value;
use std::{env,fs,path::Path,process::ExitCode};
fn run(a:&[String])->Result<String,String>{
    let input:Value=serde_json::from_slice(&fs::read(&a[3]).map_err(|e|e.to_string())?).map_err(|e|e.to_string())?;
    let raw=&input["project"];
    let p=m::read_project(raw,m::slug(input["slug"].as_str().unwrap_or_default()).ok_or("invalid slug")?)?;
    let private=a.get(4).is_some_and(|v|v=="--private");
    let result=if let Some(stopped)=m::stopped(&p,private) { stopped } else {
        let m::Resolved::Ready(p,v)=m::plan(raw,p,&input["versions"],input["game"].as_str(),200<<20)? else{unreachable!()};
        let bytes=fs::read(&a[2]).map_err(|e|e.to_string())?;
        let library=Library::load(Path::new(&a[1]))?;
        m::report(&library,&p,&v,&bytes,private)?
    };
    serde_json::to_string(&result).map_err(|e|e.to_string())
}
fn main()->ExitCode{match run(&env::args().collect::<Vec<_>>()){Ok(s)=>{println!("{s}");ExitCode::SUCCESS},Err(e)=>{eprintln!("{e}");ExitCode::FAILURE}}}
