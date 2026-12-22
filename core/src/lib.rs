//! Hopper's checker: reads a Fabric or NeoForge mod's jar and says what of it maps to Horizon.
//!
//! [`check`] takes the mod's license and its jar's bytes. The license is checked first; the
//! jar is only read for a license that allows porting.

pub mod builds;
pub mod classfile;
#[cfg(feature = "convert")]
pub mod convert;
pub mod generate;
pub mod library;
pub mod license;
pub mod meta;
pub mod mod_page;
#[cfg(feature = "modrinth")]
pub mod modrinth;
#[cfg(all(feature = "modrinth", feature = "convert"))]
pub mod port;
pub mod ports;

use builds::Target;
use classfile::Ref;
use library::{Library, Status};
use license::{LicenseCheck, Verdict};
use serde::Serialize;
use std::collections::{BTreeMap, BTreeSet};
use std::io::{Cursor, Read};

/// Packages whose names the library maps. Anything else (the mod's own code, Java, Kotlin,
/// other libraries) is left out of the report.
const MAPPED_PACKAGES: &[&str] = &[
    "net.minecraft.",
    "com.mojang.",
    "net.fabricmc.fabric.api.",
    "net.neoforged.neoforge.",
    "net.neoforged.bus.api.",
    "net.neoforged.fml.",
    "me.shedaniel.clothconfig2.",
    "me.shedaniel.autoconfig.",
    "dev.isxander.yacl3.",
    "com.terraformersmc.modmenu.",
];

#[derive(Debug, Serialize)]
pub struct Report {
    pub license: LicenseCheck,
    /// Missing when the license stops the check: the jar isn't read.
    pub scan: Option<Scan>,
    pub verdict: Overall,
    /// Why the verdict is what it is, in a sentence.
    pub summary: String,
    /// Checked for a private port: the license stops porting, but the person read it and
    /// asked anyway (see [`LicenseCheck::private`]).
    #[serde(skip_serializing_if = "std::ops::Not::not")]
    pub private: bool,
    /// The same mod on Sunrise: the rest of the report is for Horizon. Missing when the jar isn't
    /// read, and in a report [`Report::for_game`] made.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub sunrise: Option<OnSunrise>,
}

/// What a report says differently on Sunrise: some entries map to something else there, or have
/// another status, which can change the verdict.
#[derive(Debug, Serialize)]
pub struct OnSunrise {
    pub verdict: Overall,
    pub summary: String,
    /// [`Scan::mapped`], as it reads on Sunrise.
    pub mapped: Vec<Mapped>,
}

impl Report {
    /// The report for one game only: its verdict, summary and mappings, where Horizon's are.
    pub fn for_game(mut self, game: Target) -> Report {
        if let (Target::Sunrise, Some(on), Some(scan)) = (game, self.sunrise.take(), &mut self.scan) {
            self.verdict = on.verdict;
            self.summary = on.summary;
            scan.mapped = on.mapped;
        }
        self
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum Overall {
    Easy,
    Partial,
    NeedsAPerson,
    CantPort,
}

#[derive(Debug, Default, Serialize)]
pub struct Scan {
    /// The loader the jar is made for.
    pub loader: meta::Loader,
    pub mod_id: String,
    pub name: String,
    pub version: String,
    /// `client`, `server` or `*` (both): from `fabric.mod.json`, or a NeoForge mod's `@Mod(dist = ...)`.
    pub environment: String,
    pub classes: usize,
    pub mixins: usize,
    /// Jars bundled inside (jar-in-jar).
    pub bundled: Vec<String>,
    /// The bundled jars read as the mod: only when the jar has no code of its own, the copy for
    /// the newest Horizon build's Minecraft and the jars shared by every copy.
    #[serde(skip_serializing_if = "Vec::is_empty")]
    pub bundled_read: Vec<String>,
    pub obfuscated: bool,
    /// One row per library entry the mod uses.
    pub mapped: Vec<Mapped>,
    /// Classes the mod uses that the library doesn't know yet, with how many of their
    /// members it uses, most used first.
    pub unknown: Vec<Unknown>,
    /// Mixin targets the library doesn't know: `Class#method`.
    pub unknown_mixins: Vec<String>,
    /// Mixins into another mod's classes (or the mod's own): compatibility patches, needed only next to
    /// that other mod, so they don't count towards the verdict. `Class#method`.
    pub compat_mixins: Vec<String>,
    /// The other mods this one can't run without, from its metadata. They don't change the
    /// verdict: Hopper only says the port needs something in their place.
    pub requires: Vec<RequiredMod>,
}

impl Scan {
    /// The bundled jars that weren't read.
    pub fn bundled_unread(&self) -> Vec<&str> {
        self.bundled.iter().filter(|b| !self.bundled_read.contains(b)).map(String::as_str).collect()
    }
}

#[derive(Debug, PartialEq, Eq, Serialize)]
pub struct RequiredMod {
    pub id: String,
    /// The library maps this mod's names, so what the mod uses of it is in the report.
    pub known: bool,
}

#[derive(Clone, Debug, Serialize)]
pub struct Mapped {
    pub entry: String,
    /// The name the mod uses (`Class#member`), Fabric, NeoForge or Minecraft. Called `fabric` in
    /// the JSON the website reads, from when Hopper read Fabric mods only.
    pub fabric: String,
    /// What it becomes: on Sunrise in [`OnSunrise::mapped`], else on Horizon.
    pub horizon: String,
    pub status: Status,
    /// Missing, but the port can leave it out (see [`library::Info::minor`]).
    #[serde(skip_serializing_if = "std::ops::Not::not")]
    pub minor: bool,
    pub notes: String,
    /// How it is used: `call` (a reference in the code) or `mixin`.
    pub via: &'static str,
}

#[derive(Debug, Serialize)]
pub struct Unknown {
    pub class: String,
    pub members: Vec<String>,
}

#[derive(Debug)]
pub struct CheckError(pub String);

/// Checks a mod: `license` is its SPDX id (as Modrinth gives it), `jar` its Fabric or NeoForge jar. Pass no
/// jar to check only the license (Hopper downloads the jar only when the license allows it).
pub fn check(library: &Library, license: &str, jar: Option<&[u8]>) -> Result<Report, CheckError> {
    check_for(library, license, jar, false)
}

/// [`check`], for a private port when `private`: a license that stops porting but allows a
/// private port (custom or unknown) is read anyway. The survey never asks for this.
pub fn check_for(library: &Library, license: &str, jar: Option<&[u8]>, private: bool) -> Result<Report, CheckError> {
    let license = license::check(license);
    let private = license.verdict == Verdict::Stop && private && license.private;
    if license.verdict == Verdict::Stop && !private {
        return Ok(Report {
            summary: license.reason.clone(),
            license,
            scan: None,
            verdict: Overall::CantPort,
            private,
            sunrise: None,
        });
    }
    let Some(jar) = jar else {
        return Err(CheckError("the license allows porting, but no jar was given".into()));
    };
    let scan = scan(library, jar)?;
    let (verdict, summary) = judge(&scan, &scan.mapped, Target::Horizon);
    let mapped = on_sunrise(library, &scan.mapped);
    let (on_verdict, on_summary) = judge(&scan, &mapped, Target::Sunrise);
    let sunrise = Some(OnSunrise { verdict: on_verdict, summary: on_summary, mapped });
    Ok(Report { license, scan: Some(scan), verdict, summary, private, sunrise })
}

/// A scan's mappings as they are on Sunrise, sorted the same way.
fn on_sunrise(library: &Library, mapped: &[Mapped]) -> Vec<Mapped> {
    let entries: BTreeMap<&str, &library::Entry> = library.entries.iter().map(|e| (e.id.as_str(), e)).collect();
    let mut rows: Vec<Mapped> = mapped
        .iter()
        .filter_map(|m| {
            let e = entries.get(m.entry.as_str())?;
            let on = e.on(Target::Sunrise);
            Some(Mapped {
                horizon: Target::Sunrise.words(&on.shown),
                status: on.status,
                minor: e.info.minor && on.status == Status::Missing,
                notes: Target::Sunrise.words(on.notes),
                ..m.clone()
            })
        })
        .collect();
    sort_rows(&mut rows);
    rows
}

/// What works first, then by entry.
fn sort_rows(rows: &mut [Mapped]) {
    rows.sort_by(|a, b| a.status.cmp(&b.status).then(a.entry.cmp(&b.entry)));
}

fn mapped(class: &str) -> bool {
    MAPPED_PACKAGES.iter().any(|p| class.starts_with(p))
}

/// The ids of the library mods in [`MAPPED_PACKAGES`], as mods write them in their metadata.
const MAPPED_MODS: &[&str] = &[
    "cloth-config",
    "cloth-config2",
    "cloth_config",
    "autoconfig1u",
    "yet_another_config_lib_v3",
    "yet-another-config-lib",
    "modmenu",
];

/// The game, its loaders, Java and its libraries: a mixin into these patches the game itself, so it counts.
const GAME_PACKAGES: &[&str] = &[
    "net.minecraft.",
    "com.mojang.",
    "net.fabricmc.",
    "net.neoforged.",
    "java.",
    "javax.",
    "jdk.",
    "sun.",
    "com.sun.",
    "org.lwjgl.",
];

/// A mixin target outside the game: another mod's class (often an optional `@Pseudo` patch for when that
/// mod is installed, or a config library's screen), or one of the mod's own.
fn compat_target(class: &str) -> bool {
    !GAME_PACKAGES.iter().any(|p| class.starts_with(p))
}

/// What reading a jar's classes gathers.
#[derive(Default)]
struct Reading {
    classes: usize,
    mixins: usize,
    refs: BTreeSet<Ref>,
    mixin_uses: BTreeSet<(String, String)>,
    own_names: Vec<String>,
    neoforge_dist: Option<Vec<String>>,
    /// The mods the bundled copies that were read require.
    requires: BTreeSet<String>,
    /// The ids of those copies: one needing another isn't needing another mod.
    ids: BTreeSet<String>,
}

impl Reading {
    /// Reads one class file of the mod.
    fn class(&mut self, data: &[u8]) {
        let Ok(class) = classfile::parse(data) else { return };
        self.classes += 1;
        self.own_names.push(class.name.clone());
        if let Some(dist) = class.neoforge_mod {
            self.neoforge_dist.get_or_insert(dist);
        }
        if let Some(m) = &class.mixin {
            self.mixins += 1;
            for t in &m.targets {
                if m.methods.is_empty() {
                    self.mixin_uses.insert((t.clone(), String::new()));
                }
                for method in &m.methods {
                    self.mixin_uses.insert((t.clone(), method.clone()));
                }
            }
        }
        self.refs.extend(class.refs.into_iter().filter(|r| mapped(&r.class)));
    }

    /// Reads a bundled jar's classes when its metadata says it is a mod for `loader` and for `game`
    /// (or for any game). False when it isn't: a library, or a copy of the mod for another
    /// Minecraft.
    fn bundled(&mut self, jar: &[u8], loader: meta::Loader, game: &str) -> bool {
        let Ok(mut zip) = zip::ZipArchive::new(Cursor::new(jar)) else { return false };
        let Some(text) = read_text(&mut zip, loader.metadata_file()) else { return false };
        let Some(own) = meta::bundled(loader, &text, game) else { return false };
        self.requires.extend(own.requires);
        if !own.id.is_empty() {
            self.ids.insert(own.id);
        }
        for i in 0..zip.len() {
            let Ok(mut file) = zip.by_index(i) else { continue };
            if file.name().ends_with(".class") && !file.name().starts_with("META-INF/") {
                let mut data = Vec::with_capacity(file.size() as usize);
                if file.read_to_end(&mut data).is_ok() {
                    self.class(&data);
                }
            }
        }
        true
    }
}

fn read_text<R: Read + std::io::Seek>(zip: &mut zip::ZipArchive<R>, name: &str) -> Option<String> {
    let mut file = zip.by_name(name).ok()?;
    let mut text = String::new();
    file.read_to_string(&mut text).ok()?;
    Some(text)
}

pub fn scan(library: &Library, jar: &[u8]) -> Result<Scan, CheckError> {
    let mut zip = zip::ZipArchive::new(Cursor::new(jar)).map_err(|e| CheckError(format!("not a jar: {e}")))?;
    let mut scan = Scan::default();
    let mut read = Reading::default();
    let mut files = meta::Files::default();
    let mut inner: Vec<(String, Vec<u8>)> = Vec::new();
    let loader = meta::loader_in(&zip).unwrap_or_default();

    for i in 0..zip.len() {
        let mut file = zip.by_index(i).map_err(|e| CheckError(e.to_string()))?;
        let name = file.name().to_string();
        if meta::Files::wants(&name) {
            let mut bytes = Vec::new();
            file.read_to_end(&mut bytes).map_err(|e| CheckError(format!("{name}: {e}")))?;
            files.add(&name, String::from_utf8_lossy(&bytes).into_owned());
        } else if loader.bundles(&name) {
            let short = name.rsplit('/').next().unwrap_or(&name).to_string();
            if file.size() > 0 {
                let mut bytes = Vec::with_capacity(file.size() as usize);
                file.read_to_end(&mut bytes).map_err(|e| CheckError(format!("{name}: {e}")))?;
                inner.push((short.clone(), bytes));
            }
            scan.bundled.push(short);
        } else if name.ends_with(".class") && !name.starts_with("META-INF/") {
            let mut data = Vec::with_capacity(file.size() as usize);
            file.read_to_end(&mut data).map_err(|e| CheckError(e.to_string()))?;
            read.class(&data);
        }
    }
    // A jar with no code of its own that bundles the mod: one copy per Minecraft version, often
    // with a shared core. The copy for the newest Horizon build's game and the shared jars are
    // read as the mod.
    if read.classes == 0 {
        let game = &builds::newest(builds::Target::Horizon).game;
        for (name, jar) in &inner {
            if read.bundled(jar, loader, game) {
                scan.bundled_read.push(name.clone());
            }
        }
    }
    let Reading { classes, mixins, refs, mixin_uses, own_names, neoforge_dist, mut requires, ids } = read;
    scan.classes = classes;
    scan.mixins = mixins;

    let mut meta = meta::read(&files).map_err(CheckError)?;
    if meta.loader == meta::Loader::NeoForge {
        meta.environment = neoforge_environment(neoforge_dist.as_deref().unwrap_or_default()).into();
    }
    scan.loader = meta.loader;
    scan.mod_id = meta.id;
    scan.name = meta.name;
    scan.version = meta.version;
    scan.environment = meta.environment;
    requires.extend(meta.requires);
    requires.retain(|id| *id != scan.mod_id && !ids.contains(id));
    scan.requires = requires.into_iter().map(|id| RequiredMod { known: MAPPED_MODS.contains(&id.as_str()), id }).collect();
    scan.obfuscated = obfuscated(&own_names);

    // Code references: one row per entry; a class reference alone counts only when no member of it matched.
    let mut rows: BTreeMap<String, Mapped> = BTreeMap::new();
    let mut unknown: BTreeMap<String, BTreeSet<String>> = BTreeMap::new();
    for r in &refs {
        let found = library.find(&r.class, r.member.as_deref());
        if found.is_empty() {
            let members = unknown.entry(r.class.clone()).or_default();
            if let Some(m) = &r.member {
                members.insert(m.clone());
            }
            continue;
        }
        for e in found {
            rows.entry(e.id.clone()).or_insert_with(|| row(e, r, "call"));
        }
    }
    // A class named alone (only as a type) is unknown only when the library knows nothing about it:
    // no entry for the class, one of its members or a class nested in it. The modder ports the calls
    // made on it, and those are reported by member.
    let known = library.known_classes();
    unknown.retain(|class, members| !(members.is_empty() && known.contains(class.as_str())));

    for (class, method) in &mixin_uses {
        if compat_target(class) {
            scan.compat_mixins.push(if method.is_empty() { class.clone() } else { format!("{class}#{method}") });
            continue;
        }
        let member = (!method.is_empty()).then_some(method.as_str());
        let found = library.find(class, member);
        if found.is_empty() {
            scan.unknown_mixins.push(if method.is_empty() { class.clone() } else { format!("{class}#{method}") });
        }
        for e in found {
            let r = Ref { class: class.clone(), member: member.map(str::to_string) };
            rows.entry(e.id.clone()).or_insert_with(|| row(e, &r, "mixin"));
        }
    }

    scan.mapped = rows.into_values().collect();
    sort_rows(&mut scan.mapped);
    let mut unknown: Vec<Unknown> =
        unknown.into_iter().map(|(class, members)| Unknown { class, members: members.into_iter().collect() }).collect();
    unknown.sort_by(|a, b| b.members.len().cmp(&a.members.len()).then(a.class.cmp(&b.class)));
    scan.unknown = unknown;
    Ok(scan)
}

fn row(e: &library::Entry, r: &Ref, via: &'static str) -> Mapped {
    let fabric = match &r.member {
        Some(m) => format!("{}#{m}", r.class),
        None => r.class.clone(),
    };
    Mapped {
        entry: e.id.clone(),
        fabric,
        horizon: e.target(),
        status: e.info.status,
        minor: e.info.minor,
        notes: e.info.notes.clone(),
        via,
    }
}

/// `@Mod(dist = ...)` as an environment: `client` or `server` when it names one side only.
pub(crate) fn neoforge_environment(dist: &[String]) -> &'static str {
    match dist {
        [d] if d == "CLIENT" => "client",
        [d] if d == "DEDICATED_SERVER" => "server",
        _ => "*",
    }
}

/// Most of the mod's own classes named with one or two letters (`a`, `b`, `ab`): an obfuscator ran.
fn obfuscated(names: &[String]) -> bool {
    if names.len() < 10 {
        return false;
    }
    let short = names
        .iter()
        .filter(|n| {
            let simple = n.rsplit('.').next().unwrap_or(n);
            let simple = simple.split('$').next().unwrap_or(simple);
            simple.len() <= 2
        })
        .count();
    short * 2 > names.len()
}

/// `1 mixin`, `2 mixins`.
pub fn counted(n: usize, one: &str, many: &str) -> String {
    format!("{n} {}", if n == 1 { one } else { many })
}

/// The verdict and summary for a scan, with its mappings on `game`.
fn judge(scan: &Scan, mapped: &[Mapped], game: Target) -> (Overall, String) {
    if scan.obfuscated {
        return (
            Overall::CantPort,
            "Most of this mod's classes have one- or two-letter names: it is obfuscated, so Hopper doesn't port it.".into(),
        );
    }
    let count = |s: Status| mapped.iter().filter(|m| m.status == s).count();
    let (direct, partial, missing) = (count(Status::Direct), count(Status::Partial), count(Status::Missing));
    let unknown = scan.unknown.len() + scan.unknown_mixins.len();
    let minor = mapped.iter().filter(|m| m.status == Status::Missing && m.minor).count();
    let known = direct + partial;
    let total = known + missing + unknown;
    let mut summary = format!(
        "{direct} direct, {partial} partial and {missing} missing mappings; {} and {} the library doesn't know yet.",
        counted(scan.unknown.len(), "class", "classes"),
        counted(scan.unknown_mixins.len(), "mixin target", "mixin targets")
    );
    if !scan.compat_mixins.is_empty() {
        summary += &match scan.compat_mixins.len() {
            1 => " 1 mixin patches another mod (for when it is installed too); it isn't counted.".to_string(),
            n => format!(" {n} mixins patch other mods (for when those are installed too); they aren't counted."),
        };
    }
    let verdict = if total == 0 {
        summary = "This mod uses nothing Hopper maps: it may not need Minecraft at all, or it only bundles other mods.".into();
        Overall::NeedsAPerson
    } else if missing > minor {
        summary += &format!(" Something it does has no {} API yet.", game.name());
        Overall::NeedsAPerson
    } else if known * 10 >= total * 9 && minor == 0 {
        Overall::Easy
    } else if known * 10 >= total * 6 {
        Overall::Partial
    } else {
        Overall::NeedsAPerson
    };
    if minor > 0 && missing == minor {
        summary += &format!(" What has no {} API yet is small: a port can leave it out.", game.name());
    }
    (verdict, summary)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn mixins_into_other_mods_are_compatibility() {
        assert!(compat_target("com.terraformersmc.modmenu.event.ModMenuEventHandler"));
        assert!(compat_target("net.caffeinemc.mods.sodium.client.gui.SodiumOptionsGUI"));
        assert!(compat_target("me.fallenbreath.fastipping.utils.DummyClass"));
        assert!(!compat_target("net.minecraft.client.gui.Hud"));
        assert!(!compat_target("com.mojang.blaze3d.systems.RenderSystem"));
        assert!(!compat_target("org.lwjgl.glfw.GLFW"));
        assert!(!compat_target("java.lang.Thread"));
    }

    #[test]
    fn only_a_minor_missing_api_can_be_partial() {
        let mapped = |status, minor| Mapped {
            entry: String::new(),
            fabric: String::new(),
            horizon: String::new(),
            status,
            minor,
            notes: String::new(),
            via: "call",
        };
        let verdict = |known: usize, missing: &[bool], unknown: usize| {
            let mut scan = Scan::default();
            scan.mapped.extend((0..known).map(|_| mapped(Status::Direct, false)));
            scan.mapped.extend(missing.iter().map(|&minor| mapped(Status::Missing, minor)));
            scan.unknown.extend((0..unknown).map(|_| Unknown { class: String::new(), members: vec![] }));
            judge(&scan, &scan.mapped, Target::Horizon).0
        };
        assert_eq!(verdict(99, &[], 1), Overall::Easy);
        // Something is still missing: partial at best, even when all the rest is known.
        assert_eq!(verdict(99, &[true], 0), Overall::Partial);
        assert_eq!(verdict(99, &[false], 0), Overall::NeedsAPerson);
        assert_eq!(verdict(99, &[true, false], 0), Overall::NeedsAPerson);
        // Too little known is still too little.
        assert_eq!(verdict(5, &[true], 5), Overall::NeedsAPerson);
    }

    #[test]
    fn a_report_has_sunrises_own_answers() {
        let entry = |member: &str, rest: &str| {
            let mut e: library::Entry = toml::from_str(&format!(
                "[from]\nloader = \"fabric\"\nclass = \"net.minecraft.client.Minecraft\"\nmember = \"{member}\"\n\n{rest}"
            ))
            .unwrap();
            e.id = member.into();
            e
        };
        let info = |status: &str| format!("[info]\nstatus = \"{status}\"\nnotes = \"Horizon does it.\"\nsince_api = \"0.2\"\n");
        let library = Library {
            entries: vec![
                entry("same", &format!("[to]\nhost = \"host.same\"\n\n{}", info("direct"))),
                entry(
                    "toast",
                    &format!(
                        "[to]\nmissing = \"unrequested\"\n\n{}\n[sunrise]\nhost = \"host.add_toast\"\nstatus = \"direct\"\nnotes = \"Its own.\"\n",
                        info("missing")
                    ),
                ),
            ],
        };
        let jar = jar(&[
            ("fabric.mod.json", mod_json("demo", None)),
            ("demo/A.class", class("demo/A", "same")),
            ("demo/B.class", class("demo/B", "toast")),
        ]);
        let report = || check(&library, "MIT", Some(&jar)).unwrap();
        let r = report();
        assert_eq!(r.verdict, Overall::NeedsAPerson);
        assert!(r.summary.contains("no Horizon API yet"));
        let on = r.sunrise.as_ref().unwrap();
        assert_eq!(on.verdict, Overall::Easy);
        let rows: Vec<(&str, &str)> = on.mapped.iter().map(|m| (m.horizon.as_str(), m.notes.as_str())).collect();
        assert_eq!(rows, [("host.same", "Sunrise does it."), ("host.add_toast", "Its own.")]);

        // For one game, its answers take the main place and the other's are gone.
        let sunrise = report().for_game(Target::Sunrise);
        assert_eq!((sunrise.verdict, sunrise.sunrise.is_none()), (Overall::Easy, true));
        assert_eq!(sunrise.scan.unwrap().mapped.len(), 2);
        let horizon = report().for_game(Target::Horizon);
        assert_eq!((horizon.verdict, horizon.sunrise.is_none()), (Overall::NeedsAPerson, true));
        // A license that stops the check says the same for both.
        let stopped = check(&library, "ARR", None).unwrap();
        assert!(stopped.sunrise.is_none());
        assert_eq!(stopped.for_game(Target::Sunrise).verdict, Overall::CantPort);
    }

    #[test]
    fn what_sunrise_lacks_does_not_show_horizons_name() {
        let entry = |to: &str, status: &str, sunrise: &str| -> library::Entry {
            toml::from_str(&format!(
                "[from]\nloader = \"fabric\"\nclass = \"net.minecraft.client.Minecraft\"\n\n[to]\n{to}\n\n\
                 [info]\nstatus = \"{status}\"\nnotes = \"A note.\"\nsince_api = \"0.2\"\n{sunrise}"
            ))
            .unwrap()
        };
        // Only Horizon has it.
        let e = entry("hook = \"some_hook\"", "partial", "\n[sunrise]\nstatus = \"missing\"\nnotes = \"Not here.\"\n");
        assert_eq!(e.on(Target::Horizon).shown, "hook some_hook");
        let on = e.on(Target::Sunrise);
        assert_eq!((on.hook, on.host, on.shown.as_str(), on.notes), (None, None, "no Sunrise API yet", "Not here."));
        // Neither has it, and Horizon was asked for it.
        let e = entry("missing = \"https://example.com/issues/1\"", "missing", "");
        assert_eq!(e.on(Target::Horizon).shown, "no Horizon API yet (https://example.com/issues/1)");
        assert_eq!(e.on(Target::Sunrise).shown, "no Sunrise API yet");
        // A table with only notes keeps the mapping.
        let e = entry("hook = \"some_hook\"", "partial", "\n[sunrise]\nnotes = \"Differs.\"\n");
        assert_eq!(e.on(Target::Sunrise).hook, Some("some_hook"));
    }

    /// A class `name` that calls `net.minecraft.client.Minecraft.<member>()`.
    fn class(name: &str, member: &str) -> Vec<u8> {
        let utf8 = |s: &str| [&[1u8][..], &(s.len() as u16).to_be_bytes(), s.as_bytes()].concat();
        let mut c = vec![0xCA, 0xFE, 0xBA, 0xBE, 0, 0, 0, 65, 0, 9];
        c.extend(utf8(name));
        c.extend([7, 0, 1]);
        c.extend(utf8("net/minecraft/client/Minecraft"));
        c.extend([7, 0, 3]);
        c.extend(utf8(member));
        c.extend(utf8("()V"));
        c.extend([12, 0, 5, 0, 6, 10, 0, 4, 0, 7]);
        // Access, this, super, then no interfaces, fields, methods or attributes.
        c.extend([0, 33, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
        c
    }

    fn jar(entries: &[(&str, Vec<u8>)]) -> Vec<u8> {
        let mut out = zip::ZipWriter::new(Cursor::new(Vec::new()));
        for (name, bytes) in entries {
            out.start_file(*name, zip::write::SimpleFileOptions::default()).unwrap();
            std::io::Write::write_all(&mut out, bytes).unwrap();
        }
        out.finish().unwrap().into_inner()
    }

    fn mod_json(id: &str, minecraft: Option<&str>) -> Vec<u8> {
        let depends = minecraft.map(|m| format!(r#","depends":{{"minecraft":"{m}"}}"#)).unwrap_or_default();
        format!(r#"{{"id":"{id}","version":"1.0"{depends}}}"#).into_bytes()
    }

    fn requiring(id: &str, mods: &[&str]) -> Vec<u8> {
        let depends: Vec<String> = mods.iter().map(|m| format!(r#""{m}":"*""#)).collect();
        format!(r#"{{"id":"{id}","version":"1.0","depends":{{{}}}}}"#, depends.join(",")).into_bytes()
    }

    #[test]
    fn lists_required_mods_and_leaves_the_verdict_alone() {
        let code = || ("demo/Main.class", class("demo/Main", "getInstance"));
        let with = jar(&[("fabric.mod.json", requiring("demo", &["minecraft", "geckolib", "cloth-config"])), code()]);
        let without = jar(&[("fabric.mod.json", requiring("demo", &["minecraft"])), code()]);
        let read = |jar: &[u8]| scan(&Library::default(), &mod_page::slim(Cursor::new(jar)).unwrap()).unwrap();
        let (with, without) = (read(&with), read(&without));
        let found: Vec<(&str, bool)> = with.requires.iter().map(|r| (r.id.as_str(), r.known)).collect();
        assert_eq!(found, [("cloth-config", true), ("geckolib", false)]);
        assert!(without.requires.is_empty());
        let verdict = |s: &Scan| judge(s, &s.mapped, Target::Horizon);
        assert_eq!(verdict(&with), verdict(&without));
    }

    #[test]
    fn a_bundle_lists_what_its_copies_require() {
        let bundle = jar(&[
            ("fabric.mod.json", requiring("demo-bundle", &["demo-core"])),
            (
                "META-INF/jars/demo-core.jar",
                jar(&[
                    ("fabric.mod.json", requiring("demo-core", &["geckolib"])),
                    ("demo/Core.class", class("demo/Core", "getInstance")),
                ]),
            ),
        ]);
        let scan = scan(&Library::default(), &mod_page::slim(Cursor::new(&bundle)).unwrap()).unwrap();
        assert_eq!(scan.requires, [RequiredMod { id: "geckolib".into(), known: false }]);
    }

    fn members(scan: &Scan) -> Vec<String> {
        scan.unknown.iter().flat_map(|u| u.members.clone()).collect()
    }

    #[test]
    fn reads_the_copy_a_bundle_has_for_the_newest_game() {
        let game = &builds::newest(builds::Target::Horizon).game;
        let bundle = jar(&[
            ("fabric.mod.json", mod_json("demo-bundle", None)),
            (
                "META-INF/jars/demo-core.jar",
                jar(&[("fabric.mod.json", mod_json("demo-core", None)), ("demo/Core.class", class("demo/Core", "getInstance"))]),
            ),
            (
                "META-INF/jars/demo-f0.jar",
                jar(&[("fabric.mod.json", mod_json("demo", Some("~1.21"))), ("demo/Old.class", class("demo/Old", "oldName"))]),
            ),
            (
                "META-INF/jars/demo-f4.jar",
                jar(&[
                    ("fabric.mod.json", mod_json("demo", Some(&format!("~{game}")))),
                    ("demo/New.class", class("demo/New", "getWindow")),
                ]),
            ),
            ("META-INF/jars/library.jar", jar(&[("lib/Lib.class", class("lib/Lib", "libraryName"))])),
        ]);
        // As the site and the command line read it: slimmed first.
        let slim = mod_page::slim(Cursor::new(&bundle)).unwrap();
        let scan = scan(&Library::default(), &slim).unwrap();
        assert_eq!(scan.bundled_read, ["demo-core.jar", "demo-f4.jar"]);
        assert_eq!(scan.bundled.len(), 4);
        assert_eq!(scan.classes, 2);
        assert_eq!(members(&scan), ["getInstance", "getWindow"]);
        assert_eq!(scan.mod_id, "demo-bundle");
    }

    #[test]
    fn a_jar_with_its_own_code_reads_no_bundled_jar() {
        let with_code = jar(&[
            ("fabric.mod.json", mod_json("demo", None)),
            ("demo/Main.class", class("demo/Main", "getInstance")),
            (
                "META-INF/jars/other-mod.jar",
                jar(&[("fabric.mod.json", mod_json("other", None)), ("o/O.class", class("o/O", "getWindow"))]),
            ),
        ]);
        let slim = mod_page::slim(Cursor::new(&with_code)).unwrap();
        let scan = scan(&Library::default(), &slim).unwrap();
        assert!(scan.bundled_read.is_empty());
        assert_eq!(scan.bundled, ["other-mod.jar"]);
        assert_eq!(members(&scan), ["getInstance"]);
    }

    fn neoforge_toml(id: &str, rest: &str) -> Vec<u8> {
        format!("[[mods]]\nmodId = \"{id}\"\nversion = \"1.0\"\n{rest}").into_bytes()
    }

    #[test]
    fn lists_the_jars_a_neoforge_mod_bundles() {
        let with_code = jar(&[
            ("META-INF/neoforge.mods.toml", neoforge_toml("demo", "")),
            ("demo/Main.class", class("demo/Main", "getInstance")),
            ("META-INF/jarjar/metadata.json", b"{}".to_vec()),
            ("META-INF/jarjar/library.jar", jar(&[("lib/Lib.class", class("lib/Lib", "libraryName"))])),
            // Fabric's folder: NeoForge doesn't load it.
            ("META-INF/jars/fabric-only.jar", jar(&[("f/F.class", class("f/F", "fabricName"))])),
        ]);
        let slim = mod_page::slim(Cursor::new(&with_code)).unwrap();
        for jar in [&with_code, &slim] {
            let scan = scan(&Library::default(), jar).unwrap();
            assert_eq!(scan.bundled, ["library.jar"]);
            assert!(scan.bundled_read.is_empty());
            assert_eq!(members(&scan), ["getInstance"]);
        }
    }

    /// A bundled NeoForge mod `id` for the Minecraft versions in `range`, requiring `mods`.
    fn neoforge_copy(id: &str, range: &str, mods: &[&str], classes: &[(&str, Vec<u8>)]) -> Vec<u8> {
        let mut rest = format!("[[dependencies.{id}]]\nmodId = \"minecraft\"\ntype = \"required\"\nversionRange = \"{range}\"\n");
        for m in mods {
            rest += &format!("[[dependencies.{id}]]\nmodId = \"{m}\"\ntype = \"required\"\n");
        }
        let mut entries = vec![("META-INF/neoforge.mods.toml", neoforge_toml(id, &rest))];
        entries.extend(classes.iter().cloned());
        jar(&entries)
    }

    #[test]
    fn reads_the_mods_a_neoforge_bundle_holds() {
        let game = &builds::newest(builds::Target::Horizon).game;
        let bundle = jar(&[
            ("META-INF/neoforge.mods.toml", neoforge_toml("demo_bundle", "")),
            ("META-INF/jarjar/metadata.json", b"{}".to_vec()),
            (
                "META-INF/jarjar/demo-core.jar",
                neoforge_copy("demo_core", "[26,)", &["geckolib"], &[("demo/Core.class", class("demo/Core", "getInstance"))]),
            ),
            (
                "META-INF/jarjar/demo-screen.jar",
                neoforge_copy(
                    "demo_screen",
                    &format!("[{game}]"),
                    &["demo_core"],
                    &[("demo/Screen.class", class("demo/Screen", "getWindow"))],
                ),
            ),
            (
                "META-INF/jarjar/demo-old.jar",
                neoforge_copy("demo_old", "[1.21,1.22)", &["curios"], &[("demo/Old.class", class("demo/Old", "oldName"))]),
            ),
            ("META-INF/jarjar/library.jar", jar(&[("lib/Lib.class", class("lib/Lib", "libraryName"))])),
        ]);
        let slim = mod_page::slim(Cursor::new(&bundle)).unwrap();
        let scan = scan(&Library::default(), &slim).unwrap();
        assert_eq!(scan.loader, meta::Loader::NeoForge);
        assert_eq!(scan.mod_id, "demo_bundle");
        assert_eq!(scan.bundled_read, ["demo-core.jar", "demo-screen.jar"]);
        assert_eq!(scan.bundled_unread(), ["demo-old.jar", "library.jar"]);
        assert_eq!(scan.classes, 2);
        assert_eq!(members(&scan), ["getInstance", "getWindow"]);
        assert_eq!(scan.requires, [RequiredMod { id: "geckolib".into(), known: false }]);
    }
}
