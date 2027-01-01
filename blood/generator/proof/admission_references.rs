use std::{path::Path,process::ExitCode};
use horizon_mod_package::{Content,Package,content::references};
fn check(path:&Path)->Result<(),String>{
 let package=Package::read(path)?;if package.is_native()||package.manifest.wasm.is_some(){return Err("expected content-only archive".into())}
 let content=Content::read(path,&package.manifest)?;
 let report=references::check(&content,&package.manifest)?;
 for finding in &report.findings {println!("{:?}: {}",finding.severity,finding)}
 if report.has_errors(){return Err("offline reference checker reported errors".into())}
 println!("Package::read + Content::read + content::references::check PASS: id={}, resources={}, items={}, blocks={}, errors={}, warnings={}",package.manifest.id,content.files.len(),content.items.len(),content.blocks.len(),report.errors().count(),report.warnings().count());Ok(())
}
fn main()->ExitCode{for p in std::env::args().skip(1){if let Err(e)=check(Path::new(&p)){eprintln!("{}: {}",p,e);return ExitCode::FAILURE}}ExitCode::SUCCESS}
