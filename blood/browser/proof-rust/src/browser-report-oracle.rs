//! Offline oracle matching the original web Checker::start and Checker::check.
//! The exact same public library JSON goes into Rust and the Blood WASM object.
use hopper_core::{library::Library, mod_page as m};
use serde_json::{json, Value};
use std::{env, fs, io::Cursor};

fn metadata(q: &Value, key: &str) -> Result<Value, String> {
    match q.get(format!("{key}_json")) {
        Some(v) => serde_json::from_str(v.as_str().unwrap_or_default()).map_err(|_| "Modrinth's answer wasn't readable".into()),
        None => Ok(q[key].clone()),
    }
}

fn start(q: &Value) -> Result<Value, String> {
    let game = q["game"].as_str().filter(|g| !g.trim().is_empty());
    if game.is_some_and(|g| !m::game_ok(g)) {
        return Err("that isn't a Minecraft version".into());
    }
    let p = m::read_project(&metadata(q,"project")?, q["slug"].as_str().unwrap_or_default())?;
    Ok(match m::stopped(&p, q["private"].as_bool().unwrap_or(false)) {
        Some(checked) => json!({"report": checked}),
        None => json!({"versions_url": m::versions_url(&p, game)}),
    })
}

fn version(q: &Value) -> Result<(m::Project,m::Version), String> {
    let game = q["game"].as_str().filter(|g| !g.trim().is_empty());
    let raw=metadata(q,"project")?;
    let project = m::read_project(&raw, q["slug"].as_str().unwrap_or_default())?;
    let m::Resolved::Ready(p, v) = m::plan(&raw, project, &metadata(q,"versions")?, game, 200 << 20)? else {
        return Err("the license stops the check".into());
    };
    Ok((p,v))
}

fn pick(q: &Value) -> Result<Value,String> {
    let (_,v)=version(q)?;
    Ok(json!({"file_url":v.file_url,"file_name":v.file_name,"version":v.number}))
}

fn check(library: &Library, q: &Value) -> Result<Value, String> {
    let (p,v)=version(q)?;
    let jar = fs::read(q["jar"].as_str().ok_or("missing local JAR fixture")?).map_err(|e|e.to_string())?;
    let slim = m::slim(Cursor::new(jar))?;
    serde_json::to_value(m::report(library, &p, &v, &slim, q["private"].as_bool().unwrap_or(false))?).map_err(|e|e.to_string())
}

fn result(r: Result<Value, String>) -> Value {
    match r { Ok(value) => json!({"ok":true,"value":value}), Err(error) => json!({"ok":false,"error":error}) }
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let args: Vec<String> = env::args().collect();
    let library = Library::from_json(&fs::read_to_string(&args[1])?)?;
    let rows: Vec<Value> = serde_json::from_slice(&fs::read(&args[2])?)?;
    let results: Vec<Value> = rows.iter().map(|q| {
        let start = start(q);
        let next = match &start {
            Ok(value) if value.get("versions_url").is_some() => Some(result(check(&library,q))),
            _ if q["direct_check"].as_bool().unwrap_or(false)=>Some(result(check(&library,q))),
            _ => None,
        };
        let pick=q["probe_pick"].as_bool().unwrap_or(false).then(||result(pick(q)));
        json!({"start":result(start),"check":next,"pick":pick})
    }).collect();
    println!("{}", serde_json::to_string(&results)?);
    Ok(())
}
