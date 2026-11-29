//! A mod's own description of itself: `fabric.mod.json` for Fabric, `META-INF/neoforge.mods.toml`
//! for NeoForge. Read from the jar, without running anything.

use serde::Serialize;

/// The loader a jar is made for.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Loader {
    #[default]
    Fabric,
    NeoForge,
}

impl Loader {
    /// As people write it: `Fabric`, `NeoForge`.
    pub fn name(self) -> &'static str {
        match self {
            Loader::Fabric => "Fabric",
            Loader::NeoForge => "NeoForge",
        }
    }
}

#[derive(Clone, Debug, Default)]
pub struct Meta {
    pub loader: Loader,
    pub id: String,
    pub name: String,
    pub version: String,
    pub description: String,
    pub authors: Vec<String>,
    /// `client`, `server` or `*` (both). Fabric says it in `fabric.mod.json`; NeoForge mods say
    /// it with `@Mod(dist = Dist.CLIENT)`, which the scan reads from the classes.
    pub environment: String,
}

/// The metadata files of a jar, as far as [`read`] needs them.
#[derive(Default)]
pub struct Files {
    pub fabric: Option<String>,
    pub neoforge: Option<String>,
    /// `META-INF/mods.toml` without a `neoforge.mods.toml`: a Forge mod.
    pub forge: bool,
    /// `META-INF/MANIFEST.MF`, for NeoForge's `${file.jarVersion}`.
    pub manifest: Option<String>,
}

impl Files {
    /// Keeps `name`'s text when it is one of the files [`read`] uses; says whether it is.
    pub fn wants(name: &str) -> bool {
        matches!(name, "fabric.mod.json" | "META-INF/neoforge.mods.toml" | "META-INF/mods.toml" | "META-INF/MANIFEST.MF")
    }

    pub fn add(&mut self, name: &str, text: String) {
        match name {
            "fabric.mod.json" => self.fabric = Some(text),
            "META-INF/neoforge.mods.toml" => self.neoforge = Some(text),
            "META-INF/mods.toml" => self.forge = true,
            "META-INF/MANIFEST.MF" => self.manifest = Some(text),
            _ => {}
        }
    }
}

/// The loader a jar is made for, from its metadata files alone. None when it is neither.
pub fn loader_of(jar: &[u8]) -> Option<Loader> {
    let zip = zip::ZipArchive::new(std::io::Cursor::new(jar)).ok()?;
    let has = |name: &str| zip.file_names().any(|n| n == name);
    if has("fabric.mod.json") {
        Some(Loader::Fabric)
    } else if has("META-INF/neoforge.mods.toml") {
        Some(Loader::NeoForge)
    } else {
        None
    }
}

/// Reads the jar's metadata: Fabric's when the jar has both.
pub fn read(files: &Files) -> Result<Meta, String> {
    if let Some(json) = &files.fabric {
        return fabric(json);
    }
    if let Some(toml) = &files.neoforge {
        return neoforge(toml, files.manifest.as_deref());
    }
    if files.forge {
        return Err("this is a Forge mod: Hopper reads Fabric and NeoForge mods. Most Forge mods also have a NeoForge or Fabric version: check that one".into());
    }
    Err("no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods".into())
}

fn fabric(json: &str) -> Result<Meta, String> {
    // Fabric Loader accepts line breaks and tabs inside strings; strict JSON doesn't. Outside
    // strings they are whitespace either way, so spaces keep the file's meaning.
    let json: String = json.trim_start_matches('\u{feff}').chars().map(|c| if c.is_control() { ' ' } else { c }).collect();
    let v: serde_json::Value = serde_json::from_str(&json).map_err(|e| format!("fabric.mod.json: {e}"))?;
    let text = |k: &str| v.get(k).and_then(|x| x.as_str()).unwrap_or_default().to_string();
    let authors = v
        .get("authors")
        .and_then(|a| a.as_array())
        .map(|a| {
            a.iter()
                .filter_map(|x| x.as_str().map(str::to_string).or_else(|| x.get("name")?.as_str().map(str::to_string)))
                .collect()
        })
        .unwrap_or_default();
    Ok(Meta {
        loader: Loader::Fabric,
        id: text("id"),
        name: text("name"),
        version: text("version"),
        description: text("description"),
        authors,
        environment: v.get("environment").and_then(|x| x.as_str()).unwrap_or("*").to_string(),
    })
}

fn neoforge(text: &str, manifest: Option<&str>) -> Result<Meta, String> {
    let v: toml::Table = text.trim_start_matches('\u{feff}').parse().map_err(|e| format!("neoforge.mods.toml: {e}"))?;
    // A jar can hold several mods; the first is the jar's own.
    let first = v.get("mods").and_then(|m| m.as_array()).and_then(|m| m.first()).and_then(|m| m.as_table());
    let Some(m) = first else {
        return Err("neoforge.mods.toml lists no [[mods]]".into());
    };
    let text = |k: &str| m.get(k).and_then(|x| x.as_str()).unwrap_or_default().trim().to_string();
    let mut version = text("version");
    if version == "${file.jarVersion}" {
        version = manifest
            .and_then(|mf| mf.lines().find_map(|l| l.strip_prefix("Implementation-Version:")))
            .map(|s| s.trim().to_string())
            .unwrap_or_default();
    }
    let authors = match m.get("authors") {
        Some(toml::Value::String(s)) => s.split(',').map(|a| a.trim().to_string()).filter(|a| !a.is_empty()).collect(),
        Some(toml::Value::Array(a)) => a.iter().filter_map(|x| x.as_str().map(str::to_string)).collect(),
        _ => Vec::new(),
    };
    Ok(Meta {
        loader: Loader::NeoForge,
        id: text("modId"),
        name: text("displayName"),
        version,
        description: text("description"),
        authors,
        environment: "*".into(),
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_neoforge_mods_toml() {
        let toml = r#"
modLoader = "javafml"
loaderVersion = "[1,)"
license = "MIT"

[[mods]]
modId = "zoomer"
version = "${file.jarVersion}"
displayName = "Zoomer"
authors = "Ana, Bo"
description = '''
Zooms in.
'''
"#;
        let files = Files {
            neoforge: Some(toml.into()),
            manifest: Some("Manifest-Version: 1.0\r\nImplementation-Version: 2.1.0\r\n".into()),
            ..Files::default()
        };
        let m = read(&files).unwrap();
        assert_eq!(m.loader, Loader::NeoForge);
        assert_eq!((m.id.as_str(), m.name.as_str(), m.version.as_str()), ("zoomer", "Zoomer", "2.1.0"));
        assert_eq!(m.authors, ["Ana", "Bo"]);
        assert_eq!(m.description, "Zooms in.");
    }

    #[test]
    fn fabric_wins_and_forge_is_named() {
        let both =
            Files { fabric: Some(r#"{"id":"a","environment":"client"}"#.into()), neoforge: Some("x".into()), ..Files::default() };
        let m = read(&both).unwrap();
        assert_eq!((m.loader, m.environment.as_str()), (Loader::Fabric, "client"));
        let forge = Files { forge: true, ..Files::default() };
        assert!(read(&forge).unwrap_err().contains("Forge mod"));
        assert!(read(&Files::default()).is_err());
    }
}
