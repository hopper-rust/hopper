// Original web/src/lib.rs make_starter flow using the unmodified upstream core.
use hopper_core::{builds::{self,Target},generate::{self,Source},library::Library,mod_page as m};
use serde_json::Value;
use std::{env,fs,path::Path};
fn main()->Result<(),Box<dyn std::error::Error>>{
    let a:Vec<String>=env::args().collect();
    let v:Value=serde_json::from_slice(&fs::read(&a[2])?)?;
    let raw=&v["project"];
    let slug=v["slug"].as_str().ok_or("slug")?;
    let project=m::read_project(raw,slug)?;
    let game=v["game"].as_str();
    let m::Resolved::Ready(project,version)=m::plan(raw,project,&v["versions"],game,200<<20)? else{return Err("license stopped".into())};
    let target=Target::parse(v["target"].as_str().unwrap_or_default()).ok_or("target")?;
    let asked=v["build"].as_str().unwrap_or_default();
    let build=if asked.is_empty(){builds::newest_for(target,&version.games)}else{builds::find(target,asked).ok_or("build")?};
    let url=format!("https://modrinth.com/mod/{}",project.slug);
    let why=format!("This project was made on usehopper.dev, which doesn't read the mod's source code, so no code was converted. To have Hopper convert what it can from the source, run `hopper port {}` on Hopper's command line.",project.slug);
    let source=Source{title:&project.title,url:&url,license:&project.license,converted:None,unconverted:Some(&why),source_code:project.source_url.as_deref(),build,sha512:version.sha512.as_deref(),private:v["private"].as_bool().unwrap_or(false)};
    let library=Library::load(Path::new(&a[1]))?;
    let jar=fs::read(&a[3])?;
    let project=generate::generate(&library,&source,&jar)?;
    fs::write(&a[4],project.zip()?)?;
    println!("{}-{}.zip",project.id,target.id());
    Ok(())
}
