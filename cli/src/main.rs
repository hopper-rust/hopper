//! Hopper on the command line: `hopper check` reports what of a Fabric or NeoForge mod maps to Horizon (or
//! Sunrise); `hopper port` also writes a starting Horizon (or Sunrise) project for it.

use hopper_core::library::{Library, Status};
use hopper_core::{Overall, Report, counted};
use std::path::{Path, PathBuf};
use std::process::ExitCode;

/// Jars larger than this aren't downloaded.
const MAX_JAR: u64 = 200 << 20;

const USAGE: &str = "\
Usage: hopper check <modrinth link | slug | file.jar> [options]
       hopper port <modrinth link | slug> --out <folder> [options]
       hopper convert <folder of Java source> [--json]
       hopper builds                    the Horizon builds and Sunrise SDKs `port --build` can target

Options:
  --out <folder>      where `port` writes the project (must not exist yet)
  --license <SPDX>    the license of a local jar (required for a jar)
  --game <version>    check the newest Fabric (else NeoForge) file for this Minecraft version
  --target <game>     the game to check or port for: horizon (the default) or sunrise
  --build <commit>    the build `port` targets (default: the newest; `builds` lists them)
  --library <dir>     the library folder (default: ./library, or the repo's)
  --json              print the report as JSON
  --all               list every unknown class, not just the first 15
  --private           for a mod with a custom license: check it and write a private port,
                      for your own use only (read its license first; nothing is copied from it)";

struct Args {
    port: bool,
    convert: bool,
    out: Option<PathBuf>,
    target: String,
    license: Option<String>,
    game: Option<String>,
    build: Option<String>,
    /// The game `check` answers for and `port` writes a project for.
    for_game: hopper_core::builds::Target,
    library: Option<PathBuf>,
    json: bool,
    all: bool,
    private: bool,
}

fn args() -> Result<Args, String> {
    let mut it = std::env::args().skip(1);
    let (port, convert) = match it.next().as_deref() {
        Some("check") => (false, false),
        Some("port") => (true, false),
        Some("convert") => (false, true),
        _ => return Err(USAGE.into()),
    };
    let mut a = Args {
        port,
        convert,
        out: None,
        target: String::new(),
        license: None,
        game: None,
        build: None,
        for_game: hopper_core::builds::Target::Horizon,
        library: None,
        json: false,
        all: false,
        private: false,
    };
    while let Some(arg) = it.next() {
        let mut value = || it.next().ok_or(format!("{arg} needs a value"));
        match arg.as_str() {
            "--license" => a.license = Some(value()?),
            "--game" => a.game = Some(value()?),
            "--build" => a.build = Some(value()?),
            "--target" => {
                let v = value()?;
                a.for_game = hopper_core::builds::Target::parse(&v).ok_or(format!("--target: {v} isn't horizon or sunrise"))?;
            }
            "--out" => a.out = Some(value()?.into()),
            "--library" => a.library = Some(value()?.into()),
            "--json" => a.json = true,
            "--all" => a.all = true,
            "--private" => a.private = true,
            s if s.starts_with("--") => return Err(format!("unknown option {s}\n\n{USAGE}")),
            s => a.target = s.to_string(),
        }
    }
    if a.target.is_empty() {
        return Err(USAGE.into());
    }
    Ok(a)
}

/// `./library`, or the repo's `library/` above the executable (for `cargo run`).
fn library_dir(given: Option<PathBuf>) -> PathBuf {
    if let Some(dir) = given {
        return dir;
    }
    let here = PathBuf::from("library");
    if here.is_dir() {
        return here;
    }
    let exe = std::env::current_exe().unwrap_or_default();
    exe.ancestors().map(|d| d.join("library")).find(|d| d.is_dir()).unwrap_or(here)
}

/// Prints a report made for `game` (see [`Report::for_game`]).
fn print(title: &str, file: Option<&str>, report: &Report, game: hopper_core::builds::Target, all: bool) {
    println!("{title}");
    if let Some(f) = file {
        println!("  file: {f}");
    }
    println!();
    let l = &report.license;
    let id = if l.id.is_empty() { "none" } else { &l.id };
    println!("License: {id} ({:?})", l.verdict);
    println!("  {}", l.reason);
    if let Some(s) = &report.scan {
        println!();
        println!("Loader: {}", s.loader.name());
        println!(
            "Size: {}, {}, side: {}",
            counted(s.classes, "class", "classes"),
            counted(s.mixins, "mixin", "mixins"),
            s.environment
        );
        if !s.bundled_read.is_empty() {
            println!("  read from bundled jars: {}", s.bundled_read.join(", "));
        }
        let unread = s.bundled_unread();
        if !unread.is_empty() {
            println!("  bundles (not checked): {}", unread.join(", "));
        }
        if s.obfuscated {
            println!("  obfuscated");
        }
        if !s.requires.is_empty() {
            let ids: Vec<String> =
                s.requires.iter().map(|r| if r.known { r.id.clone() } else { format!("{} (not checked)", r.id) }).collect();
            println!("  requires other mods: {}", ids.join(", "));
        }
        println!();
        println!("Maps to {}:", game.name());
        if s.mapped.is_empty() {
            println!("  nothing yet");
        }
        for m in &s.mapped {
            let tag = match m.status {
                Status::Direct => "direct ",
                Status::Partial => "partial",
                Status::Missing => "MISSING",
            };
            println!("  [{tag}] {} -> {}{}", m.fabric, m.horizon, if m.via == "mixin" { " (mixin)" } else { "" });
            if m.status != Status::Direct {
                println!("            {}", m.notes);
            }
        }
        let shown = if all { s.unknown.len() } else { 15.min(s.unknown.len()) };
        println!();
        println!("Not in the library yet: {}", counted(s.unknown.len(), "class", "classes"));
        for u in &s.unknown[..shown] {
            let members = if u.members.is_empty() { "used as a type".to_string() } else { u.members.join(", ") };
            println!("  {} ({members})", u.class);
        }
        if shown < s.unknown.len() {
            println!("  ... and {} more (--all lists them)", s.unknown.len() - shown);
        }
        if !s.unknown_mixins.is_empty() {
            println!();
            println!("Mixin targets not in the library yet:");
            for m in &s.unknown_mixins {
                println!("  {m}");
            }
        }
        if !s.compat_mixins.is_empty() {
            println!();
            println!("Mixins into other mods (not counted; only needed next to those mods):");
            for m in &s.compat_mixins {
                println!("  {m}");
            }
        }
    }
    println!();
    let verdict = match report.verdict {
        Overall::Easy => "easy",
        Overall::Partial => "partial",
        Overall::NeedsAPerson => "needs a person",
        Overall::CantPort => "can't port",
    };
    println!("Verdict: {verdict}");
    println!("  {}", report.summary);
}

fn run() -> Result<(), String> {
    if std::env::args().nth(1).as_deref() == Some("builds") {
        for t in hopper_core::builds::Target::ALL {
            println!("{} (--target {}):", t.name(), t.id());
            for b in hopper_core::builds::all(t).iter().rev() {
                let newest = if std::ptr::eq(b, hopper_core::builds::newest(t)) { "  (newest, the default)" } else { "" };
                println!("  {}  {}{newest}", b.short(), b.label());
            }
        }
        return Ok(());
    }
    let a = args()?;
    let dir = library_dir(a.library.clone());
    let library = Library::load(&dir)?;
    if a.port {
        return port(&library, &a);
    }
    if a.convert {
        return convert(&library, Path::new(&a.target), a.json);
    }
    let local = Path::new(&a.target);
    let (title, file, report) = if a.target.ends_with(".jar") && local.is_file() {
        let license = a.license.ok_or("a local jar needs --license <SPDX id>")?;
        let jar = std::fs::read(local).map_err(|e| format!("{}: {e}", local.display()))?;
        let report = hopper_core::check_for(&library, &license, Some(&jar), a.private).map_err(|e| e.0)?;
        (a.target.clone(), None, report)
    } else {
        let c = hopper_core::modrinth::fetch(&library, &a.target, a.game.as_deref(), MAX_JAR, a.private)?.checked;
        (c.title, c.file, c.report)
    };
    let report = report.for_game(a.for_game);
    if a.json {
        println!("{}", serde_json::to_string_pretty(&report).map_err(|e| e.to_string())?);
    } else {
        print(&title, file.as_deref(), &report, a.for_game, a.all);
    }
    Ok(())
}

/// `hopper convert`: what the converter makes of a folder of Java source, to try rules on.
fn convert(library: &Library, dir: &Path, json: bool) -> Result<(), String> {
    let mut files = Vec::new();
    let mut stack = vec![dir.to_path_buf()];
    while let Some(d) = stack.pop() {
        for e in std::fs::read_dir(&d).map_err(|e| format!("{}: {e}", d.display()))?.flatten() {
            let p = e.path();
            if p.is_dir() {
                stack.push(p);
            } else if p.extension().is_some_and(|x| x == "java") {
                let text = std::fs::read_to_string(&p).unwrap_or_default();
                let path = p.strip_prefix(dir).unwrap_or(&p).to_string_lossy().replace('\\', "/");
                files.push(hopper_core::convert::JavaFile { path, text });
            }
        }
    }
    files.sort_by(|a, b| a.path.cmp(&b.path));
    let c = hopper_core::convert::convert(library, &files, &hopper_core::generate::key_id);
    if json {
        let hooks: serde_json::Map<String, serde_json::Value> = c
            .hooks
            .iter()
            .map(|(h, blocks)| {
                (h.clone(), blocks.iter().map(|b| serde_json::json!({ "file": b.file, "lines": b.lines })).collect())
            })
            .collect();
        let out = serde_json::json!({ "statements": c.statements, "converted": c.converted, "key_defaults": c.key_defaults, "hooks": hooks });
        println!("{}", serde_json::to_string_pretty(&out).map_err(|e| e.to_string())?);
        return Ok(());
    }
    for (hook, blocks) in &c.hooks {
        for b in blocks {
            println!("{hook} (from {}):", b.file);
            for l in &b.lines {
                println!("    {l}");
            }
            println!();
        }
    }
    println!("{} of {} statements converted, from {} Java files.", c.converted, c.statements, files.len());
    Ok(())
}

/// `hopper port`: checks the mod, then writes the project.
fn port(library: &Library, a: &Args) -> Result<(), String> {
    let out = a.out.as_ref().ok_or("port needs --out <folder>")?;
    if out.exists() {
        return Err(format!("{} already exists", out.display()));
    }
    let build = hopper_core::builds::find(a.for_game, a.build.as_deref().unwrap_or(""))
        .ok_or(format!("--build: not a {} build Hopper knows (run `hopper builds`)", a.for_game.name()))?;
    let ported = hopper_core::port::port(library, &a.target, a.game.as_deref(), build, MAX_JAR, a.private)?;
    let (c, project) = (ported.checked, &ported.project);
    for (path, bytes) in &project.files {
        let path = out.join(path);
        if let Some(dir) = path.parent() {
            std::fs::create_dir_all(dir).map_err(|e| format!("{}: {e}", dir.display()))?;
        }
        std::fs::write(&path, bytes).map_err(|e| format!("{}: {e}", path.display()))?;
    }
    print(&c.title, c.file.as_deref(), &c.report.for_game(a.for_game), a.for_game, false);
    println!();
    if let Some(note) = &ported.source_note {
        println!("{note}");
    }
    println!("Wrote {} ({} files) to {}. Start with its README.md.", project.id, project.files.len(), out.display());
    Ok(())
}

fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            eprintln!("{e}");
            ExitCode::FAILURE
        }
    }
}
