//! Finished ports: Fabric and NeoForge mods someone ported to Horizon and tested in game, published on the
//! Horizon registry or released with their source anywhere public (hopper-rust/ports for the Hopper team's).
//! One TOML file per port in `ports/` (see `ports/README.md`); Hopper points to the finished mod instead of
//! starting a new port.

use serde::{Deserialize, Serialize};
use std::path::Path;

#[derive(Clone, Debug, Deserialize, Serialize)]
pub struct Port {
    /// The file name without `.toml`.
    #[serde(default, skip_deserializing)]
    pub id: String,
    pub original: Original,
    pub horizon: Horizon,
    pub info: PortInfo,
    /// Whether `ports/<id>.png` gives it an icon (served at `/ports/<id>/icon.png`).
    #[serde(default, skip_deserializing)]
    pub icon: bool,
    /// That icon's bytes: a PNG of at most [`ICON_MAX`] bytes.
    #[serde(skip)]
    pub icon_png: Option<Vec<u8>>,
}

/// The largest port icon Hopper serves, in bytes.
pub const ICON_MAX: usize = 256 * 1024;

#[derive(Clone, Debug, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Original {
    /// The original mod's Modrinth slug, whatever its loader.
    pub modrinth: String,
    /// Its name as people know it ("Simple Voice Chat"); the slug when empty.
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub name: String,
    /// The original's versions the port covers; empty means all.
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub versions: Vec<String>,
}

#[derive(Clone, Debug, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct Horizon {
    /// The port's id on the Horizon registry (horizon-rust/horizon-mods), if it's there.
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub registry: String,
    /// For a port that isn't on the registry: the https page its `.hmod` is downloaded from (a release).
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub download: String,
    /// Its source code (https), required with `download`.
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub source: String,
    /// The port's name ("Earshot"); the file name when empty.
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub name: String,
    /// The port's newest version ("2.1.6").
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub version: String,
    /// The Horizon build it's made for, in words, with its commit: "Nightly Dec 13 (7ec3f5b)". The
    /// website compares the commit with the newest build to say whether it's the latest Nightly.
    pub builds: String,
}

#[derive(Clone, Debug, Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
pub struct PortInfo {
    pub ported_by: String,
    /// When someone last tested it in game (YYYY-MM-DD).
    pub tested: String,
    #[serde(default, skip_serializing_if = "String::is_empty")]
    pub notes: String,
}

#[derive(Debug, Default, Serialize)]
pub struct Ports {
    pub ports: Vec<Port>,
}

impl Ports {
    /// Reads every `*.toml` in `dir`; a missing folder is an empty list.
    pub fn load(dir: &Path) -> Result<Self, String> {
        let mut ports = Vec::new();
        let Ok(items) = std::fs::read_dir(dir) else { return Ok(Self::default()) };
        for item in items {
            let path = item.map_err(|e| e.to_string())?.path();
            if path.extension().is_none_or(|e| e != "toml") {
                continue;
            }
            let text = std::fs::read_to_string(&path).map_err(|e| format!("{}: {e}", path.display()))?;
            let mut port: Port = toml::from_str(&text).map_err(|e| format!("{}: {e}", path.display()))?;
            port.id = path.file_stem().map(|s| s.to_string_lossy().into_owned()).unwrap_or_default();
            let h = &port.horizon;
            if h.registry.is_empty() && h.download.is_empty() {
                return Err(format!("{}: give [horizon] registry or download", path.display()));
            }
            if !h.download.is_empty() && h.source.is_empty() {
                return Err(format!("{}: a download needs its source too", path.display()));
            }
            for url in [&h.download, &h.source] {
                if !url.is_empty() && !url.starts_with("https://") {
                    return Err(format!("{}: {url} isn't an https link", path.display()));
                }
            }
            port.icon_png = icon(&path.with_extension("png"))?;
            port.icon = port.icon_png.is_some();
            ports.push(port);
        }
        ports.sort_by(|a, b| a.id.cmp(&b.id));
        Ok(Self { ports })
    }

    /// The port with this id.
    pub fn get(&self, id: &str) -> Option<&Port> {
        self.ports.iter().find(|p| p.id == id)
    }

    /// The ports of the mod with this Modrinth slug.
    pub fn find(&self, slug: &str) -> Vec<&Port> {
        self.ports.iter().filter(|p| p.original.modrinth.eq_ignore_ascii_case(slug)).collect()
    }
}

/// A port's icon: none when the file is missing, an error when it isn't a small PNG.
fn icon(path: &Path) -> Result<Option<Vec<u8>>, String> {
    let Ok(bytes) = std::fs::read(path) else { return Ok(None) };
    if !bytes.starts_with(&[0x89, b'P', b'N', b'G', 0x0d, 0x0a, 0x1a, 0x0a]) {
        return Err(format!("{}: not a PNG", path.display()));
    }
    if bytes.len() > ICON_MAX {
        return Err(format!("{}: {} bytes, the most is {ICON_MAX}", path.display(), bytes.len()));
    }
    Ok(Some(bytes))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_a_port() {
        let port: Port = toml::from_str(
            r#"
[original]
modrinth = "showfps"
[horizon]
registry = "showfps"
builds = "Nov 22+"
[info]
ported_by = "someone"
tested = "2026-11-25"
"#,
        )
        .unwrap();
        let ports = Ports { ports: vec![port] };
        assert_eq!(ports.find("ShowFPS").len(), 1);
        assert!(ports.find("other").is_empty());
    }

    #[test]
    fn reads_the_icons_in_ports() {
        let ports = Ports::load(&Path::new(env!("CARGO_MANIFEST_DIR")).join("../ports")).unwrap();
        for port in &ports.ports {
            assert_eq!(port.icon, port.icon_png.is_some(), "{}", port.id);
        }
        let earshot = ports.get("earshot").unwrap();
        assert!(earshot.icon);
        assert_eq!(earshot.horizon.name, "Earshot");
        let zoom = ports.get("logical_zoom").unwrap();
        assert!(zoom.horizon.registry.is_empty());
        assert!(zoom.horizon.download.ends_with("/releases/tag/logical_zoom-v1.0.0"));
    }

    #[test]
    fn refuses_a_port_with_nowhere_to_get_it() {
        let dir = std::env::temp_dir().join(format!("hopper-ports-test-{}", std::process::id()));
        for (name, horizon) in [
            (
                "both",
                "registry = \"a\"
release = \"a-v1.0.0\"",
            ),
            ("neither", ""),
        ] {
            let _ = std::fs::create_dir_all(&dir);
            let file = dir.join("p.toml");
            std::fs::write(
                &file,
                format!(
                    "[original]
modrinth = \"abc\"
[horizon]
{horizon}
builds = \"x\"
[info]
ported_by = \"a\"
tested = \"2026-12-09\"
"
                ),
            )
            .unwrap();
            assert!(Ports::load(&dir).is_err(), "{name}");
            std::fs::remove_file(&file).unwrap();
        }
        let _ = std::fs::remove_dir(&dir);
    }
}
