//! Oracle for the original web Checker::pick, using the unchanged upstream
//! mod_page::read_project and mod_page::plan operations called by its version method.
use hopper_core::{library::Library, mod_page as m};
use serde_json::{Value, json};
use std::{env, fs, path::Path};

fn original_pick(q: &Value) -> Result<Value, String> {
    let raw = &q["project"];
    let project = m::read_project(raw, q["slug"].as_str().unwrap_or_default())?;
    let game = q["game"].as_str().filter(|g| !g.trim().is_empty());
    let m::Resolved::Ready(_, version) = m::plan(raw, project, &q["versions"], game, 200 << 20)? else {
        return Err("the license stops the check".into());
    };
    Ok(json!({"file_url":version.file_url,"file_name":version.file_name,"version":version.number}))
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let args: Vec<String> = env::args().collect();
    match args.get(1).map(String::as_str) {
        Some("library") => {
            let l = Library::load(Path::new(&args[2]))?;
            println!("{}", serde_json::to_string(&l.entries)?);
        }
        Some("pick") => {
            let rows: Vec<Value> = serde_json::from_slice(&fs::read(&args[2])?)?;
            let out: Vec<Value> = rows.iter().map(|q| match original_pick(q) {
                Ok(value) => json!({"ok":true,"value":value}),
                Err(error) => json!({"ok":false,"error":error}),
            }).collect();
            println!("{}", serde_json::to_string(&out)?);
        }
        _ => return Err("usage: browser-pick-oracle library LIBRARY_DIR | pick CASES.json".into()),
    }
    Ok(())
}
