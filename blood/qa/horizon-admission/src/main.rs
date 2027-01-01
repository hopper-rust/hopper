use std::{path::Path, process::ExitCode};
use horizon_mod_package::{Content, Package};

fn check(path: &Path) -> Result<(), String> {
    let package = Package::read(path)?;
    if package.is_native() || package.manifest.wasm.is_some() { return Err("expected content-only artifact".into()); }
    let content = Content::read(path, &package.manifest)?;
    println!("{}: Package::read + Content::read OK; manifest id={}, resources={}, blocks={}", path.display(), package.manifest.id, content.files.len(), content.blocks.len());
    Ok(())
}
fn main() -> ExitCode {
    for a in std::env::args().skip(1) {
        if let Err(e)=check(Path::new(&a)) {eprintln!("{a}: {e}");return ExitCode::FAILURE;}
    }
    ExitCode::SUCCESS
}
