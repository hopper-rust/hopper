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

    /// Whether `name`, an entry of a jar made for this loader, is a jar it bundles: each loader
    /// has its own folder for them.
    pub fn bundles(self, name: &str) -> bool {
        let folder = match self {
            Loader::Fabric => "META-INF/jars/",
            Loader::NeoForge => "META-INF/jarjar/",
        };
        name.starts_with(folder) && name.ends_with(".jar")
    }

    /// The file in a jar that says it is a mod for this loader.
    pub fn metadata_file(self) -> &'static str {
        match self {
            Loader::Fabric => "fabric.mod.json",
            Loader::NeoForge => "META-INF/neoforge.mods.toml",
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
    /// The license it states, in its author's words (an SPDX id or any text); empty when none.
    pub license: String,
    /// `client`, `server` or `*` (both). Fabric says it in `fabric.mod.json`; NeoForge mods say
    /// it with `@Mod(dist = Dist.CLIENT)`, which the scan reads from the classes.
    pub environment: String,
    /// The ids of the mods this one can't run without, sorted: not the game, its loader or Java
    /// (see [`part_of_the_loader`]), nor the mod itself.
    pub requires: Vec<String>,
}

/// Whether a required id is the game, a loader, its own API or a language adapter, rather than
/// another mod a port would have to replace.
fn part_of_the_loader(id: &str) -> bool {
    let fabric_module =
        id.strip_prefix("fabric-").and_then(|m| m.rsplit_once("-v")).is_some_and(|(_, v)| v.parse::<u8>().is_ok());
    fabric_module
        || matches!(
            id,
            "minecraft"
                | "java"
                | "fabric"
                | "fabric-api"
                | "fabric-api-base"
                | "fabricloader"
                | "fabric-loader"
                | "fabric-language-kotlin"
                | "quilt_loader"
                | "mixinextras"
                | "neoforge"
                | "forge"
                | "kotlinforforge"
        )
}

fn other_mods<'a>(own: &str, ids: impl Iterator<Item = &'a str>) -> Vec<String> {
    let ids: std::collections::BTreeSet<&str> =
        ids.filter(|id| !id.is_empty() && *id != own && !part_of_the_loader(id)).collect();
    ids.into_iter().map(str::to_string).collect()
}

/// The mods a `fabric.mod.json` requires: the ids in its `depends`.
pub fn fabric_requires(json: &serde_json::Value) -> Vec<String> {
    let own = json.get("id").and_then(|x| x.as_str()).unwrap_or_default();
    let depends = json.get("depends").and_then(|d| d.as_object());
    other_mods(own, depends.into_iter().flat_map(|d| d.keys()).map(String::as_str))
}

/// The `[[dependencies.<own>]]` of a `neoforge.mods.toml` of type `required`, which is also what no
/// type means: each one's mod id and version range.
fn neoforge_dependencies<'a>(toml: &'a toml::Table, own: &str) -> impl Iterator<Item = (&'a str, &'a str)> {
    let dependencies = toml.get("dependencies").and_then(|d| d.get(own)).and_then(|d| d.as_array());
    dependencies.into_iter().flatten().filter_map(|d| {
        let text = |k: &str| d.get(k).and_then(|x| x.as_str());
        let required = text("type").unwrap_or("required").eq_ignore_ascii_case("required");
        required.then_some((text("modId")?, text("versionRange").unwrap_or_default()))
    })
}

/// The mods a `neoforge.mods.toml` requires.
fn neoforge_requires(toml: &toml::Table, own: &str) -> Vec<String> {
    other_mods(own, neoforge_dependencies(toml, own).map(|(id, _)| id))
}

/// A mod bundled in another one's jar: its id and the mods it requires.
pub struct Bundled {
    pub id: String,
    pub requires: Vec<String>,
}

/// Reads a bundled mod's metadata file (`text`, the one [`Loader::metadata_file`] names). None when
/// it can't be read or the mod isn't for Minecraft `game`.
pub fn bundled(loader: Loader, text: &str, game: &str) -> Option<Bundled> {
    match loader {
        Loader::Fabric => {
            let json: serde_json::Value = serde_json::from_str(text).ok()?;
            let id = json["id"].as_str().unwrap_or_default().to_string();
            accepts(&json["depends"]["minecraft"], game).then(|| Bundled { id, requires: fabric_requires(&json) })
        }
        Loader::NeoForge => {
            let toml: toml::Table = text.trim_start_matches('\u{feff}').parse().ok()?;
            let id = toml.get("mods")?.as_array()?.first()?.get("modId")?.as_str()?.to_string();
            let accepts = neoforge_dependencies(&toml, &id).all(|(on, range)| on != "minecraft" || in_range(range, game));
            accepts.then(|| Bundled { requires: neoforge_requires(&toml, &id), id })
        }
    }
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
    loader_in(&crate::limits::Limits::default().open(std::io::Cursor::new(jar)).ok()?)
}

/// [`loader_of`], for a jar that is already open.
pub fn loader_in<R: std::io::Read + std::io::Seek>(zip: &zip::ZipArchive<R>) -> Option<Loader> {
    let has = |name: &str| zip.file_names().any(|n| n == name);
    if has("fabric.mod.json") {
        Some(Loader::Fabric)
    } else if has("META-INF/neoforge.mods.toml") {
        Some(Loader::NeoForge)
    } else {
        None
    }
}

/// `text` with a space for every line break and other control character.
pub(crate) fn one_line(text: &str) -> String {
    text.replace(char::is_control, " ")
}

impl Meta {
    /// A jar's names go into comments, credits and the terminal, so each stays on one line. The
    /// description may have several: it is only written as a quoted string.
    fn on_one_line(self) -> Self {
        Self {
            id: one_line(&self.id),
            name: one_line(&self.name),
            version: one_line(&self.version),
            authors: self.authors.iter().map(|a| one_line(a)).collect(),
            license: one_line(&self.license),
            ..self
        }
    }
}

/// Reads the jar's metadata: Fabric's when the jar has both.
pub fn read(files: &Files) -> Result<Meta, String> {
    if let Some(json) = &files.fabric {
        return fabric(json).map(Meta::on_one_line);
    }
    if let Some(toml) = &files.neoforge {
        return neoforge(toml, files.manifest.as_deref()).map(Meta::on_one_line);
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
    let license = match v.get("license") {
        Some(serde_json::Value::Array(all)) => all.iter().filter_map(|x| x.as_str()).collect::<Vec<_>>().join(", "),
        _ => text("license"),
    };
    Ok(Meta {
        loader: Loader::Fabric,
        id: text("id"),
        name: text("name"),
        version: text("version"),
        description: text("description"),
        authors,
        license,
        environment: v.get("environment").and_then(|x| x.as_str()).unwrap_or("*").to_string(),
        requires: fabric_requires(&v),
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
        license: v.get("license").and_then(|x| x.as_str()).unwrap_or_default().trim().to_string(),
        environment: "*".into(),
        requires: neoforge_requires(&v, &text("modId")),
    })
}

/// Whether a `fabric.mod.json` dependency on Minecraft (`depends.minecraft`) allows `game`:
/// a version or an array of them (any one will do), each a list of predicates that must all
/// hold (`>=26.1 <26.4`, `~26.3`, `^26.1`, `26.3.x`, `26.3`, `*`). No dependency allows any game.
pub fn accepts(dependency: &serde_json::Value, game: &str) -> bool {
    match dependency {
        serde_json::Value::Null => true,
        serde_json::Value::String(s) => s.split_whitespace().all(|p| predicate(p, game)),
        serde_json::Value::Array(any) => any.iter().any(|d| accepts(d, game)),
        _ => false,
    }
}

/// Whether a NeoForge `versionRange` holds `game`. It is written Maven's way: `[26.2,27)`, `[26,)`,
/// `[26.3]`, or several (`[1.21,1.22),[26.3,)`). No range allows any game, and so does a version
/// without brackets: it is what the mod would like, not a limit.
fn in_range(range: &str, game: &str) -> bool {
    use std::cmp::Ordering::*;
    let (game, _) = numbers(game);
    // One end of a range; an empty one has no limit.
    let holds = |end: &str, inside: std::cmp::Ordering, included: bool| {
        let (v, _) = numbers(end.trim());
        let ord = compare(&game, &v);
        end.trim().is_empty() || (!v.is_empty() && (ord == inside || (included && ord == Equal)))
    };
    let mut rest = range.trim();
    if !rest.starts_with(['[', '(']) {
        return true;
    }
    while rest.starts_with(['[', '(']) {
        let Some(close) = rest.find([']', ')']) else { return false };
        let ends = &rest[1..close];
        let (low, high) = ends.split_once(',').unwrap_or((ends, ends));
        if holds(low, Greater, rest.starts_with('[')) && holds(high, Less, rest[close..].starts_with(']')) {
            return true;
        }
        rest = rest[close + 1..].trim_start_matches([',', ' ']);
    }
    false
}

/// The numbers of a version, without its pre-release or build part (`26.1-alpha.9+x` is 26, 1).
/// A wildcard (`x`, `X`, `*`) ends it: the second value says one was there.
fn numbers(version: &str) -> (Vec<u64>, bool) {
    let core = version.split(['-', '+']).next().unwrap_or("");
    let mut out = Vec::new();
    for part in core.split('.') {
        if matches!(part, "x" | "X" | "*") {
            return (out, true);
        }
        let Ok(n) = part.parse() else { break };
        out.push(n);
    }
    (out, false)
}

fn compare(a: &[u64], b: &[u64]) -> std::cmp::Ordering {
    let len = a.len().max(b.len());
    let at = |v: &[u64], i: usize| v.get(i).copied().unwrap_or(0);
    (0..len).map(|i| at(a, i).cmp(&at(b, i))).find(|o| o.is_ne()).unwrap_or(std::cmp::Ordering::Equal)
}

fn predicate(p: &str, game: &str) -> bool {
    use std::cmp::Ordering::*;
    let (game, _) = numbers(game);
    let (op, version) = match p.find(|c: char| c.is_ascii_digit() || c == '*' || c == 'x' || c == 'X') {
        Some(i) => p.split_at(i),
        None => return false,
    };
    let (v, wildcard) = numbers(version);
    if wildcard {
        return matches!(op, "" | "=") && game.len() >= v.len() && game[..v.len()] == v[..];
    }
    if v.is_empty() {
        return false;
    }
    let ord = compare(&game, &v);
    match op {
        "" | "=" => ord == Equal,
        ">=" => ord != Less,
        ">" => ord == Greater,
        "<=" => ord != Greater,
        "<" => ord == Less,
        // ~1.2.3: 1.2.x from 1.2.3; ~1: 1.x. ^1.2: 1.x from 1.2.
        "~" | "^" => {
            let keep = if op == "~" && v.len() >= 2 { 2 } else { 1 };
            ord != Less && game.len() >= keep && game[..keep] == v[..keep]
        }
        _ => false,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn reads_minecraft_dependencies() {
        let yes = |d: serde_json::Value| accepts(&d, "26.3");
        use serde_json::json;
        assert!(yes(json!(null)) && yes(json!("*")) && yes(json!("26.3")) && yes(json!("26.3.x")) && yes(json!("~26.3")));
        assert!(yes(json!(">=26.3 <26.4")) && yes(json!(">=26.1-")) && yes(json!("^26.1")) && yes(json!(["1.21.11", "26.3"])));
        assert!(yes(json!(["~1.20.1", ">=26.3 <26.4-"])) && yes(json!(">=26.2 <26.4")) && yes(json!(">=26.1")));
        assert!(!yes(json!("~26.1")) && !yes(json!("~26.1.2")) && !yes(json!("~26.2-")) && !yes(json!("26.1")));
        assert!(!yes(json!(">=1.16.1 <26")) && !yes(json!(">=26.2 <26.3")) && !yes(json!("1.21.x")) && !yes(json!("<26.1")));
        assert!(!yes(json!(">=26.4 <26.5")) && !yes(json!(["1.21.1", "1.21"])) && !yes(json!(7)));
    }

    #[test]
    fn reads_maven_version_ranges() {
        let yes = |range: &str| in_range(range, "26.3");
        assert!(yes("[26.2,27)") && yes("[26,)") && yes("[26.3]") && yes("[26.3,26.4)") && yes("(,26.3]") && yes("[26.1, 27)"));
        assert!(yes("[1.21,1.22),[26.3,)") && yes("(26.2,26.4)") && yes("[26.3-rc-1,)") && yes("(,)"));
        // A bare version is what the mod would like, not a limit; no range allows any version.
        assert!(yes("26.1") && yes("*") && yes(""));
        assert!(!yes("[26.4,26.5)") && !yes("[26.1,26.3)") && !yes("(26.3,)") && !yes("[26.2]") && !yes("(,26.2]"));
        assert!(!yes("[1.21,1.22),[26.4,)") && !yes("[26.3") && !yes("[a,b]"));
    }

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

[[dependencies.zoomer]]
modId = "neoforge"
type = "required"

[[dependencies.zoomer]]
modId = "geckolib"
type = "required"

[[dependencies.zoomer]]
modId = "architectury"

[[dependencies.zoomer]]
modId = "jei"
type = "optional"

[[dependencies.other]]
modId = "curios"
type = "required"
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
        assert_eq!((m.description.as_str(), m.license.as_str()), ("Zooms in.", "MIT"));
        assert_eq!(m.requires, ["architectury", "geckolib"]);
    }

    #[test]
    fn reads_the_mods_a_fabric_mod_requires() {
        let json = r#"{"id":"a","depends":{"minecraft":"~26.3","java":">=25","fabricloader":"*","fabric-api":"*",
            "fabric-rendering-v1":"*","fabric-language-kotlin":"*","geckolib":">=5","architectury":"*","a":"*"},
            "recommends":{"modmenu":"*"},"suggests":{"sodium":"*"}}"#;
        let m = read(&Files { fabric: Some(json.into()), ..Files::default() }).unwrap();
        assert_eq!(m.requires, ["architectury", "geckolib"]);
        let several = read(&Files { fabric: Some(r#"{"id":"a","license":["MIT","CC0-1.0"]}"#.into()), ..Files::default() });
        assert_eq!((m.license.as_str(), several.unwrap().license.as_str()), ("", "MIT, CC0-1.0"));
        let none = read(&Files { fabric: Some(r#"{"id":"a"}"#.into()), ..Files::default() }).unwrap();
        assert!(none.requires.is_empty());
    }

    #[test]
    fn names_stay_on_one_line() {
        let fabric = r#"{"id":"a","name":"Toy\npub fn x() {}","authors":["Ana\u001b[31m"],"description":"One.\nTwo."}"#;
        let m = read(&Files { fabric: Some(fabric.into()), ..Files::default() }).unwrap();
        assert_eq!((m.name.as_str(), m.authors[0].as_str()), ("Toy pub fn x() {}", "Ana [31m"));
        assert_eq!(m.description, "One.\nTwo.");
        let neoforge = "[[mods]]\nmodId=\"a\"\ndisplayName=\"Toy\\npub fn x() {}\"\nauthors=\"Ana\\nBo\"\n";
        let m = read(&Files { neoforge: Some(neoforge.into()), ..Files::default() }).unwrap();
        assert_eq!((m.name.as_str(), m.authors[0].as_str()), ("Toy pub fn x() {}", "Ana Bo"));
        let stated = read(&Files { fabric: Some(r#"{"id":"a","license":"MIT\r\nx"}"#.into()), ..Files::default() }).unwrap();
        assert_eq!(stated.license, "MIT  x");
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
