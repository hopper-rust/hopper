use horizon_mod_package::{Package,index::native::Bundle};
use std::path::Path;
fn main()->Result<(),String>{
  for name in std::env::args().skip(1) {
    let path=Path::new(&name);
    let package=Package::read(path)?;
    let bundle=Bundle::read(path)?;
    if !package.is_native(){return Err("not native".into())}
    let files=bundle.files.keys().map(String::as_str).collect::<Vec<_>>();
    assert!(files.contains(&"Cargo.toml")&&files.contains(&"src/lib.rs"));
    assert!(!files.iter().any(|f| f.ends_with(".blood")||f.ends_with(".a")||*f=="build.rs"));
    println!("Package::read + Bundle::read OK: {}, files={files:?}",bundle.manifest.id);
  }
  Ok(())
}
