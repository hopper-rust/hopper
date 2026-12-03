//! Hopper's checker for the browser. The page does the fetching (Modrinth lets any site ask for
//! a project, its versions and its files) and hands the answers here; this decides which file to
//! check and reads it with the same code the server runs (`hopper_core::mod_page`, `check`).
//! Built with `scripts/build_web.sh`; the server serves the result from `/web/`.

use hopper_core::library::Library;
use hopper_core::mod_page::{self, Resolved};
use wasm_bindgen::prelude::*;

/// The biggest jar the page downloads, as on the server.
pub const MAX_JAR: u64 = 200 << 20;

fn err(e: impl std::fmt::Display) -> JsError {
    JsError::new(&e.to_string())
}

fn json(text: &str) -> Result<serde_json::Value, JsError> {
    serde_json::from_str(text).map_err(|_| err("Modrinth's answer wasn't readable"))
}

/// The project's slug or id from a Modrinth link or name, or undefined.
#[wasm_bindgen]
pub fn slug(target: &str) -> Option<String> {
    mod_page::slug(target).map(str::to_string)
}

/// Where to ask Modrinth about the project.
#[wasm_bindgen]
pub fn project_url(slug: &str) -> String {
    mod_page::project_url(slug)
}

/// The checker, holding the library (the JSON of `/api/library/full`).
#[wasm_bindgen]
pub struct Checker {
    library: Library,
}

#[wasm_bindgen]
impl Checker {
    #[wasm_bindgen(constructor)]
    pub fn new(library_json: &str) -> Result<Checker, JsError> {
        Ok(Checker { library: Library::from_json(library_json).map_err(err)? })
    }

    /// How many mappings the library has.
    pub fn entries(&self) -> usize {
        self.library.entries.len()
    }

    /// After the project's answer: `{"report": ...}` when its license stops the check (the
    /// finished report, nothing to download), else `{"versions_url": ...}`, the next thing to ask.
    pub fn start(&self, project: &str, slug: &str, game: Option<String>) -> Result<String, JsError> {
        let game = game.filter(|g| !g.trim().is_empty());
        if game.as_deref().is_some_and(|g| !mod_page::game_ok(g)) {
            return Err(err("that isn't a Minecraft version"));
        }
        let p = mod_page::read_project(&json(project)?, slug).map_err(err)?;
        let out = match mod_page::stopped(&p) {
            Some(checked) => serde_json::json!({ "report": checked }),
            None => serde_json::json!({ "versions_url": mod_page::versions_url(&p, game.as_deref()) }),
        };
        Ok(out.to_string())
    }

    /// After the versions' answer: `{"file_url", "file_name", "version"}`, the jar to download.
    pub fn pick(&self, project: &str, slug: &str, versions: &str, game: Option<String>) -> Result<String, JsError> {
        let v = self.version(project, slug, versions, game)?.1;
        Ok(serde_json::json!({ "file_url": v.file_url, "file_name": v.file_name, "version": v.number }).to_string())
    }

    /// The report for the downloaded jar, as `/api/check` answers it.
    pub fn check(&self, project: &str, slug: &str, versions: &str, game: Option<String>, jar: &[u8]) -> Result<String, JsError> {
        let (p, v) = self.version(project, slug, versions, game)?;
        let slim = mod_page::slim(std::io::Cursor::new(jar)).map_err(err)?;
        let checked = mod_page::report(&self.library, &p, &v, &slim).map_err(err)?;
        serde_json::to_string(&checked).map_err(err)
    }

    fn version(
        &self,
        project: &str,
        slug: &str,
        versions: &str,
        game: Option<String>,
    ) -> Result<(mod_page::Project, mod_page::Version), JsError> {
        let game = game.filter(|g| !g.trim().is_empty());
        let raw = json(project)?;
        let p = mod_page::read_project(&raw, slug).map_err(err)?;
        match mod_page::plan(&raw, p, &json(versions)?, game.as_deref(), MAX_JAR).map_err(err)? {
            Resolved::Ready(p, v) => Ok((p, v)),
            Resolved::Stopped(..) => Err(err("the license stops the check")),
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn checker() -> Checker {
        let dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../library");
        let library = Library::load(&dir).unwrap();
        Checker::new(&serde_json::to_string(&library.entries).unwrap()).unwrap()
    }

    #[test]
    fn reads_the_library_as_the_server_sends_it() {
        let dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../library");
        assert_eq!(checker().entries(), Library::load(&dir).unwrap().entries.len());
        assert_eq!(slug("https://modrinth.com/mod/sodium/versions").as_deref(), Some("sodium"));
    }

    #[test]
    fn an_open_license_asks_for_the_versions_and_a_closed_one_stops() {
        let c = checker();
        let open = r#"{"project_type":"mod","slug":"demo","title":"Demo","license":{"id":"MIT"}}"#;
        let step: serde_json::Value = serde_json::from_str(&c.start(open, "demo", Some("26.3".into())).unwrap()).unwrap();
        assert!(
            step["versions_url"].as_str().unwrap().contains("/project/demo/version?")
                && step["versions_url"].as_str().unwrap().contains("26.3")
        );
        let closed = r#"{"project_type":"mod","slug":"demo","title":"Demo","license":{"id":"ARR"}}"#;
        let step: serde_json::Value = serde_json::from_str(&c.start(closed, "demo", None).unwrap()).unwrap();
        assert_eq!(step["report"]["slug"], "demo");
    }
}
