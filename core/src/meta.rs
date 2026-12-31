//! A mod's own description of itself: `fabric.mod.json` for Fabric, `META-INF/neoforge.mods.toml`
//! for NeoForge. Read from the jar, without running anything.

use serde::Serialize;
use std::collections::BTreeSet;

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

/// The bundles a jar declares. For Fabric, paths in `jars` are relative to the jar root;
/// when the list is absent, also recognize jars in Loom's usual folder.
pub(crate) struct BundlePaths {
    loader: Loader,
    declared: Option<BTreeSet<String>>,
}

impl BundlePaths {
    pub fn new(loader: Loader, metadata: &str) -> Self {
        let declared = if loader == Loader::Fabric {
            lenient(metadata).ok().and_then(|v| {
                v.get("jars")?
                    .as_array()
                    .map(|jars| jars.iter().filter_map(|j| j.get("file")?.as_str().map(str::to_string)).collect())
            })
        } else {
            None
        };
        Self { loader, declared }
    }

    pub fn has(&self, name: &str) -> bool {
        // Fabric ignores declared entries that do not end in .jar.
        self.declared.as_ref().map_or_else(|| self.loader.bundles(name), |paths| name.ends_with(".jar") && paths.contains(name))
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
    /// Fabric's build tool wrote the metadata, for a jar that had none. Its id is then the jar's group
    /// and name together (`com_example_demo-common`).
    generated: bool,
    minecraft: Minecraft,
}

/// The Minecraft versions a mod says it is for.
enum Minecraft {
    /// `depends.minecraft` of a `fabric.mod.json`.
    Fabric(serde_json::Value),
    /// The version ranges in a `neoforge.mods.toml`.
    NeoForge(Vec<String>),
}

impl Minecraft {
    fn holds(&self, game: &str) -> bool {
        match self {
            Minecraft::Fabric(dependency) => accepts(dependency, game),
            Minecraft::NeoForge(ranges) => ranges.iter().all(|range| in_range(range, game)),
        }
    }

    /// The newest version written in it that it holds: `1.21.11` in `>=1.21.11 <1.22`.
    fn named(&self) -> Option<String> {
        self.versions().into_iter().find(|v| self.holds(v))
    }

    /// The versions written in it, newest first: the first [`MAX_NAMED`] different ones.
    fn versions(&self) -> Vec<String> {
        let text = match self {
            Minecraft::Fabric(dependency) => dependency.to_string(),
            Minecraft::NeoForge(ranges) => ranges.join(" "),
        };
        let written = text.split(|c: char| !c.is_ascii_digit() && c != '.').map(|v| v.trim_matches('.'));
        let mut versions: Vec<_> = written.filter(|v| v.contains('.')).map(|v| (numbers(v).0, v)).collect();
        versions.sort_by(|(a, _), (b, _)| compare(b, a));
        versions.dedup_by(|(a, _), (b, _)| compare(a, b).is_eq());
        versions.into_iter().take(MAX_NAMED).map(|(_, v)| v.to_string()).collect()
    }
}

/// How many of the versions a mod names are tried.
const MAX_NAMED: usize = 16;

/// Reads a mod's metadata file (`text`, the one [`Loader::metadata_file`] names). None when it can't be
/// read.
fn bundled(loader: Loader, text: &str) -> Option<Bundled> {
    match loader {
        Loader::Fabric => {
            let json = lenient(text).ok()?;
            Some(Bundled {
                id: json["id"].as_str().unwrap_or_default().to_string(),
                requires: fabric_requires(&json),
                generated: json["custom"]["fabric-loom:generated"].as_bool() == Some(true),
                minecraft: Minecraft::Fabric(json["depends"]["minecraft"].clone()),
            })
        }
        Loader::NeoForge => {
            let toml: toml::Table = text.trim_start_matches('\u{feff}').parse().ok()?;
            let id = toml.get("mods")?.as_array()?.first()?.get("modId")?.as_str()?.to_string();
            let ranges = neoforge_dependencies(&toml, &id).filter(|(on, _)| *on == "minecraft");
            let minecraft = Minecraft::NeoForge(ranges.map(|(_, range)| range.to_string()).collect());
            Some(Bundled { requires: neoforge_requires(&toml, &id), id, generated: false, minecraft })
        }
    }
}

/// The ids a bundled jar answers to, with its metadata `text`: the mod's own and those it `provides`, or
/// each of a NeoForge jar's mods.
pub fn bundled_ids(loader: Loader, text: &str) -> Vec<String> {
    let ids: Vec<Option<String>> = match loader {
        Loader::Fabric => {
            let Ok(json) = lenient(text) else { return Vec::new() };
            let provides = json["provides"].as_array().into_iter().flatten();
            std::iter::once(&json["id"]).chain(provides).map(|id| id.as_str().map(str::to_string)).collect()
        }
        Loader::NeoForge => {
            let Ok(toml) = text.trim_start_matches('\u{feff}').parse::<toml::Table>() else { return Vec::new() };
            let mods = toml.get("mods").and_then(|m| m.as_array()).into_iter().flatten();
            mods.map(|m| Some(m.get("modId")?.as_str()?.to_string())).collect()
        }
    };
    ids.into_iter().flatten().filter(|id| !id.is_empty()).collect()
}

/// How deep bundled jars are looked for in one another, for their ids. The deepest seen: 3.
pub const MAX_BUNDLED: usize = 8;

/// Minecraft versions without a build of their own that a mod's file can be for.
const OTHER_GAMES: &[&str] = &["26.4", "26.2", "26.1.2", "26.1.1", "26.1"];

/// Which of the jars bundled in a mod's jar are read as the mod. [`crate::scan`] and
/// [`crate::mod_page::slim`] both ask it, so they read the same ones.
pub struct Parts {
    loader: Loader,
    /// The jar's mod id when it has code of its own: only bundled jars that are part of that mod are
    /// read, since the others are other mods. None when it has no code and only bundles the mod: one
    /// copy per Minecraft version, often with a shared core.
    own: Option<String>,
    /// The Minecraft version whose copies are read: the newest build's that the jar itself is for, else
    /// one the jar names.
    game: String,
}

impl Parts {
    /// `text` is the outer jar's own metadata file.
    pub fn of(loader: Loader, own_code: bool, text: &str) -> Parts {
        let builds = crate::builds::Target::ALL.map(|t| crate::builds::newest(t).game.as_str());
        let outer = bundled(loader, text);
        let game = outer.as_ref().and_then(|outer| {
            let mut listed = builds.into_iter().chain(OTHER_GAMES.iter().copied());
            listed.find(|game| outer.minecraft.holds(game)).map(str::to_string).or_else(|| outer.minecraft.named())
        });
        let own = own_code.then(|| outer.map(|b| b.id).unwrap_or_default());
        Parts { loader, own, game: game.unwrap_or_else(|| builds[0].to_string()) }
    }

    /// The bundled mod in the file `jar` with the metadata `text`, when it is read as part of the outer
    /// one.
    pub fn read(&self, jar: &str, text: &str) -> Option<Bundled> {
        let inner = bundled(self.loader, text).filter(|b| b.minecraft.holds(&self.game))?;
        self.own.as_ref().is_none_or(|own| part_of(own, &inner, jar)).then_some(inner)
    }
}

/// Whether a bundled mod is a part of the mod `own`, by its id: the same one, or that and more
/// (`demo-common` of `demo`). The version and the package say nothing: separate mods of one author
/// share them.
fn part_of(own: &str, inner: &Bundled, jar: &str) -> bool {
    let words = |id: &str| format!("{}_", id.to_ascii_lowercase().replace(['-', '.'], "_"));
    let (own, id) = (words(own), words(&inner.id));
    if own.len() < 2 || !inner.generated {
        return own.len() > 1 && id.starts_with(&own);
    }
    // The build tool put the author's group in front. The file's name starts with the jar's own name, so
    // that tells where the group ends.
    let file = words(jar.rsplit('/').next().unwrap_or(jar));
    let starts = std::iter::once(0).chain(id.match_indices('_').map(|(i, _)| i + 1));
    let Some(at) = starts.filter(|&i| i < id.len()).find(|&i| file.starts_with(&id[i..])) else { return false };
    let (group, name) = id.split_at(at);
    // Only the mod's name isn't enough: `com.typesafe:config` is no part of a mod `config`.
    if name.len() > own.len() && name.starts_with(&own) {
        return true;
    }
    // A group of the mod's own (`me.towdium.jecharacters`), not its author's, who can have the same name
    // (`com.wynntils`, `io.github.wynntils`).
    let hosts = ["io_github_", "com_github_", "io_gitlab_", "com_gitlab_"];
    let author = if hosts.iter().any(|host| group.starts_with(host)) { 3 } else { 2 };
    group.strip_suffix(&own).is_some_and(|before| before.ends_with('_') && before.matches('_').count() >= author)
}

/// Whether a bundled jar that wasn't read might still be part of the mod: its file name has the mod's id
/// or name in it. Too little to read it as the mod, enough to say so.
pub fn maybe_part_of(id: &str, name: &str, jar: &str) -> bool {
    let plain = |s: &str| s.chars().filter(char::is_ascii_alphanumeric).collect::<String>().to_ascii_lowercase();
    let jar = plain(jar);
    [id, name].into_iter().map(plain).any(|own| own.len() >= 4 && jar.contains(&own))
}

/// The metadata files of a jar, as far as [`read`] needs them.
#[derive(Default)]
pub struct Files {
    pub fabric: Option<String>,
    pub neoforge: Option<String>,
    /// `META-INF/mods.toml`: without one of the other two, a Forge mod.
    pub forge: Option<String>,
    /// `META-INF/MANIFEST.MF`, for NeoForge's `${file.jarVersion}`.
    pub manifest: Option<String>,
}

impl Files {
    /// The text of the file that says the jar is a mod for `loader`.
    pub fn of(&self, loader: Loader) -> Option<&str> {
        match loader {
            Loader::Fabric => self.fabric.as_deref(),
            Loader::NeoForge => self.neoforge.as_deref(),
        }
    }

    /// Keeps `name`'s text when it is one of the files [`read`] uses; says whether it is.
    pub fn wants(name: &str) -> bool {
        matches!(name, "fabric.mod.json" | "META-INF/neoforge.mods.toml" | "META-INF/mods.toml" | "META-INF/MANIFEST.MF")
    }

    pub fn add(&mut self, name: &str, text: String) {
        match name {
            "fabric.mod.json" => self.fabric = Some(text),
            "META-INF/neoforge.mods.toml" => self.neoforge = Some(text),
            "META-INF/mods.toml" => self.forge = Some(text),
            "META-INF/MANIFEST.MF" => self.manifest = Some(text),
            _ => {}
        }
    }

    /// The licenses the files state: all of them, since a jar for several loaders has a file for each,
    /// and [`read`] takes only one. A file that can't be read states one Hopper doesn't know.
    pub fn licenses(&self) -> Vec<Stated> {
        let fabric = self.fabric.as_ref().map(|text| {
            let license = lenient(text).map(|v| v.get("license").map(license_text).into_iter().collect());
            ("fabric.mod.json", license.unwrap_or_else(|_| vec![UNREADABLE.to_string()]))
        });
        let toml = |name, text: &Option<String>| text.as_ref().map(|t| (name, toml_licenses(t)));
        let files = [fabric, toml("META-INF/neoforge.mods.toml", &self.neoforge), toml("META-INF/mods.toml", &self.forge)];
        files
            .into_iter()
            .flatten()
            .flat_map(|(file, all)| all.into_iter().map(|l| Stated { file: file.into(), license: one_line(&l) }))
            .filter(|s| !s.license.trim().is_empty())
            .collect()
    }
}

/// A license a jar states, in its author's words (an SPDX id or any text), and the file that says so.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Stated {
    pub file: String,
    pub license: String,
}

/// The license of a metadata file Hopper can't read. Like [`license_text`]'s own words, it is no
/// license's name, so [`crate::license::conflict`] never takes it for one.
const UNREADABLE: &str = "not readable";

/// What a `license` says: text, or a list of only text. Anything else (`{"id": "ARR"}`) is no license
/// Hopper knows, whatever is in it.
fn license_text(value: &serde_json::Value) -> String {
    let list = value.as_array().and_then(|all| all.iter().map(|x| x.as_str()).collect::<Option<Vec<_>>>());
    match (value.as_str(), list) {
        (Some(text), _) => text.to_string(),
        (_, Some(list)) => list.join(", "),
        _ => format!("not text: {value}"),
    }
}

/// The licenses in a `neoforge.mods.toml` or `mods.toml`: the file's, and those its `[[mods]]` give.
fn toml_licenses(text: &str) -> Vec<String> {
    let parsed = text.trim_start_matches('\u{feff}').parse::<toml::Table>().ok();
    let Some(v) = parsed.and_then(|t| serde_json::to_value(t).ok()) else { return vec![UNREADABLE.to_string()] };
    let mods = v.get("mods").map(|m| m.as_array().map_or(std::slice::from_ref(m), Vec::as_slice)).unwrap_or_default();
    std::iter::once(&v).chain(mods).filter_map(|t| t.get("license")).map(license_text).collect()
}

/// What a `fabric.mod.json` has a loader or Mixin start.
#[derive(Default)]
pub(crate) struct Starts {
    /// The classes its entry points name, each with the key it is under.
    pub entry_points: Vec<(String, String)>,
    /// The classes of its language adapters.
    pub adapters: Vec<String>,
    /// The files of its mixin configs.
    pub configs: BTreeSet<String>,
}

pub(crate) fn starts(json: &str) -> Starts {
    let Ok(v) = lenient(json) else { return Starts::default() };
    let object = |key: &str| v.get(key).and_then(|o| o.as_object()).into_iter().flatten();
    // As text, or an object's `value`, which can go on with a member (`demo.Main::init`).
    let class = |e: &serde_json::Value| {
        let name = e.as_str().or_else(|| e.get("value")?.as_str())?;
        Some(name.split("::").next().unwrap_or(name).replace('/', "."))
    };
    let entry_points = object("entrypoints").flat_map(|(key, list)| {
        list.as_array().into_iter().flatten().filter_map(class).map(|class| (key.clone(), class)).collect::<Vec<_>>()
    });
    let configs = v.get("mixins").and_then(|m| m.as_array()).into_iter().flatten();
    Starts {
        entry_points: entry_points.collect(),
        adapters: object("languageAdapters").filter_map(|(_, c)| c.as_str().map(str::to_string)).collect(),
        configs: configs.filter_map(|c| c.as_str().or_else(|| c.get("config")?.as_str())).map(str::to_string).collect(),
    }
}

/// The class a mixin config names as its plugin. An error when it can't be read.
pub(crate) fn mixin_plugin(config: &str) -> Result<Option<String>, serde_json::Error> {
    #[derive(serde::Deserialize)]
    struct Config {
        plugin: Option<String>,
    }
    Ok(serde_json::from_str::<Config>(config.trim_start_matches('\u{feff}'))?.plugin)
}

/// Whether a bundled jar's metadata says it is Fabric API or one of its modules.
pub(crate) fn fabric_api(json: &str) -> bool {
    lenient(json).is_ok_and(|v| v["id"] == "fabric-api" || !v["custom"]["fabric-api:module-lifecycle"].is_null())
}

/// The loader a jar is made for, from its metadata files alone. None when it is neither.
pub fn loader_of(jar: &[u8]) -> Option<Loader> {
    loader_in(&crate::limits::Limits::default().open(std::io::Cursor::new(jar)).ok()?)
}

/// [`loader_of`], for a jar that is already open.
pub fn loader_in<R: std::io::Read + std::io::Seek>(zip: &zip::ZipArchive<R>) -> Option<Loader> {
    let has = |name: &str| zip.file_names().flatten().any(|n| n == name);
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
    if files.forge.is_some() {
        return Err("this is a Forge mod: Hopper reads Fabric and NeoForge mods. Most Forge mods also have a NeoForge or Fabric version: check that one".into());
    }
    Err("no fabric.mod.json or neoforge.mods.toml: Hopper reads Fabric and NeoForge mods".into())
}

/// Parses a `fabric.mod.json`. Fabric Loader accepts line breaks and tabs inside strings; strict JSON
/// doesn't. Outside strings they are whitespace either way, so spaces keep the file's meaning.
fn lenient(json: &str) -> Result<serde_json::Value, serde_json::Error> {
    let json: String = json.trim_start_matches('\u{feff}').chars().map(|c| if c.is_control() { ' ' } else { c }).collect();
    serde_json::from_str(&json)
}

fn fabric(json: &str) -> Result<Meta, String> {
    let v = lenient(json).map_err(|e| format!("fabric.mod.json: {e}"))?;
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
    fn only_some_of_the_versions_a_mod_names_are_tried() {
        let same = |range: &str| vec![range.to_string(); 7000];
        let different = |before: &str, after: &str| (0..7000).map(|i| format!("{before}1.{i}{after}")).collect::<Vec<_>>();
        let fabric = |all: Vec<String>| Minecraft::Fabric(all.into());
        let neoforge = |all: Vec<String>| Minecraft::NeoForge(vec![all.join(",")]);
        for all in [fabric(same("<1.1")), neoforge(same("(,1.1)"))] {
            assert_eq!(all.versions(), ["1.1"]);
        }
        for all in [fabric(different("<", "")), neoforge(different("(,", ")"))] {
            let versions = all.versions();
            assert_eq!((versions.len(), versions[0].as_str()), (MAX_NAMED, "1.6999"));
        }
        assert_eq!(fabric(vec![">=1.21.9 <1.22".into(), "~1.21.11".into()]).named().as_deref(), Some("1.21.11"));
    }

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
    fn reads_every_license_the_files_state() {
        let fabric = |license: &str| {
            let files = Files { fabric: Some(format!(r#"{{"id":"a"{license}}}"#)), ..Files::default() };
            files.licenses().into_iter().map(|s| s.license).collect::<Vec<_>>()
        };
        assert!(fabric("").is_empty() && fabric(r#","license":" ""#).is_empty() && fabric(r#","license":[]"#).is_empty());
        assert_eq!(fabric(r#","license":["MIT","CC0-1.0"]"#), ["MIT, CC0-1.0"]);
        assert_eq!(fabric(r#","license":"MIT\r\nx""#), ["MIT  x"]);
        assert_eq!(fabric(r#","license":{"id":"ARR"}"#), [r#"not text: {"id":"ARR"}"#]);
        assert_eq!(fabric(r#","license":["MIT",{"id":"ARR"}]"#), [r#"not text: ["MIT",{"id":"ARR"}]"#]);
        let toml = "license=\"MIT\"\n[[mods]]\nmodId=\"a\"\nlicense=\"ARR\"\n[[mods]]\nmodId=\"b\"\nlicense=5\n";
        let files = Files {
            fabric: Some(r#"{"id":"a","license":"Zlib"}"#.into()),
            neoforge: Some(toml.into()),
            forge: Some("not = [toml".into()),
            manifest: None,
        };
        let (json, neo, forge) = ("fabric.mod.json", "META-INF/neoforge.mods.toml", "META-INF/mods.toml");
        let all = files.licenses();
        let all: Vec<_> = all.iter().map(|s| (s.file.as_str(), s.license.as_str())).collect();
        assert_eq!(all, [(json, "Zlib"), (neo, "MIT"), (neo, "ARR"), (neo, "not text: 5"), (forge, UNREADABLE)]);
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
        assert_eq!(m.description, "Zooms in.");
        assert_eq!(m.requires, ["architectury", "geckolib"]);
    }

    #[test]
    fn reads_the_mods_a_fabric_mod_requires() {
        let json = r#"{"id":"a","depends":{"minecraft":"~26.3","java":">=25","fabricloader":"*","fabric-api":"*",
            "fabric-rendering-v1":"*","fabric-language-kotlin":"*","geckolib":">=5","architectury":"*","a":"*"},
            "recommends":{"modmenu":"*"},"suggests":{"sodium":"*"}}"#;
        let m = read(&Files { fabric: Some(json.into()), ..Files::default() }).unwrap();
        assert_eq!(m.requires, ["architectury", "geckolib"]);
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
    }

    #[test]
    fn fabric_wins_and_forge_is_named() {
        let both =
            Files { fabric: Some(r#"{"id":"a","environment":"client"}"#.into()), neoforge: Some("x".into()), ..Files::default() };
        let m = read(&both).unwrap();
        assert_eq!((m.loader, m.environment.as_str()), (Loader::Fabric, "client"));
        let forge = Files { forge: Some(String::new()), ..Files::default() };
        assert!(read(&forge).unwrap_err().contains("Forge mod"));
        assert!(read(&Files::default()).is_err());
    }
}
