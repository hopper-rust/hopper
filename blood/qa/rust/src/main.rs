use std::{env, fs, path::Path, process::ExitCode};

fn run(a: &[String]) -> Result<String, String> {
    let [_, library, path, license, options @ ..] = a else {
        return Err("usage: hopper-qa-oracle LIBRARY JAR SPDX [--private] [--target horizon|sunrise | --bundled-unread]".into());
    };
    let library = hopper_core::library::Library::load(Path::new(library))?;
    let bytes = fs::read(path).map_err(|e| e.to_string())?;
    let private = options.iter().any(|f| f == "--private");
    let report = hopper_core::check_for(&library, license, Some(&bytes), private).map_err(|e| e.0)?;
    if options.iter().any(|f| f == "--bundled-unread") {
        let names = report.scan.as_ref().map(|s| s.bundled_unread()).unwrap_or_default();
        return serde_json::to_string(&names).map_err(|e| e.to_string());
    }
    let report = if let Some(i) = options.iter().position(|f| f == "--target") {
        let name = options.get(i + 1).ok_or("--target needs a game")?;
        report.for_game(hopper_core::builds::Target::parse(name).ok_or("unknown game")?)
    } else {
        report
    };
    serde_json::to_string(&report).map_err(|e| e.to_string())
}

fn main() -> ExitCode {
    match run(&env::args().collect::<Vec<_>>()) {
        Ok(s) => { println!("{s}"); ExitCode::SUCCESS }
        Err(e) => { eprintln!("{e}"); ExitCode::FAILURE }
    }
}
