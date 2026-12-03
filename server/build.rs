//! Embeds the browser checker (`web/pkg`, from `scripts/build_web.sh`) when it was built: the
//! check page then runs checks in the visitor's browser. Without it the files are empty and the
//! page asks the server, as before.

use std::path::Path;

fn main() {
    let out = std::env::var("OUT_DIR").unwrap();
    let pkg = Path::new(env!("CARGO_MANIFEST_DIR")).join("../web/pkg");
    for name in ["hopper_web.js", "hopper_web_bg.wasm"] {
        let from = pkg.join(name);
        println!("cargo:rerun-if-changed={}", from.display());
        let bytes = std::fs::read(&from).unwrap_or_default();
        std::fs::write(Path::new(&out).join(name), bytes).unwrap();
    }
}
