//! Porting a mod straight from Modrinth: check it, convert what its source allows, and generate
//! the project. Shared by the command line and the website.

use crate::builds::Build;
use crate::convert::{self, JavaFile};
use crate::generate::{self, Project, Source};
use crate::library::Library;
use crate::modrinth::{self, Checked};

/// The source zip is at most this big.
const MAX_SOURCE: u64 = 30 << 20;

pub struct Ported {
    pub checked: Checked,
    pub project: Project,
    /// Why the source wasn't converted, when it wasn't.
    pub source_note: Option<String>,
    /// The license is only what the person said: a local jar Modrinth doesn't know.
    pub unverified: bool,
    /// See [`Local::same_id`].
    pub same_id: Option<modrinth::Project>,
}

/// Ports `target`; `private` makes a private port when the license allows one (see
/// [`crate::check_for`]).
pub fn port(
    library: &Library,
    target: &str,
    game: Option<&str>,
    build: &Build,
    max_jar: u64,
    private: bool,
) -> Result<Ported, String> {
    let f = modrinth::fetch(library, target, game, max_jar, private)?;
    let Some(jar) = &f.jar else {
        return Err(f.checked.report.summary.clone());
    };
    let project = modrinth::Project {
        slug: f.checked.slug.clone(),
        title: f.checked.title.clone(),
        icon_url: f.checked.icon_url.clone(),
        license: f.license.clone(),
        source_url: f.source_url.clone(),
    };
    let (project, source_note) = generate_for(library, &project, jar, build, f.checked.report.private)?;
    Ok(Ported { checked: f.checked, project, source_note, unverified: false, same_id: None })
}

/// A jar from this computer, checked.
pub struct Local {
    pub checked: Checked,
    /// The license is only what the person said: Modrinth doesn't have the file.
    pub unverified: bool,
    /// A mod on Modrinth with the id of a jar it doesn't have: the jar may be a changed copy of it.
    pub same_id: Option<modrinth::Project>,
    project: modrinth::Project,
    /// What Hopper reads of the jar; empty when the license stopped the check.
    jar: Vec<u8>,
}

/// Checks a jar from this computer; `name` is its file name. A file Modrinth has is checked as from
/// its link: the license there counts, not `license`, which is what the person says it is and only
/// used for a file Modrinth doesn't know.
pub fn check_jar(library: &Library, jar: &[u8], name: &str, license: Option<&str>, private: bool) -> Result<Local, String> {
    let project = match modrinth::project_of(jar)? {
        Some(known) => known,
        None => modrinth::Project {
            slug: String::new(),
            title: crate::meta::one_line(name),
            icon_url: None,
            license: license.ok_or("Modrinth doesn't know this file: give its license with --license <SPDX id>")?.to_string(),
            source_url: None,
        },
    };
    let mut local = check_file(library, project, jar, name, private)?;
    if let Some(scan) = local.checked.report.scan.as_ref().filter(|_| local.unverified) {
        local.same_id = modrinth::project_named(&scan.mod_id)?;
    }
    Ok(local)
}

/// [`check_jar`], once Modrinth answered about the file. The license comes first here too: a jar
/// whose license stops porting isn't read.
fn check_file(library: &Library, p: modrinth::Project, jar: &[u8], name: &str, private: bool) -> Result<Local, String> {
    let unverified = p.slug.is_empty();
    if let Some(checked) = modrinth::stopped(&p, private) {
        return Ok(Local { checked, unverified, same_id: None, project: p, jar: Vec::new() });
    }
    let jar = modrinth::slim(std::io::Cursor::new(jar))?;
    let mut report = crate::check_for(library, &p.license, Some(&jar), private).map_err(|e| e.0)?;
    let scan = report.scan.as_ref().ok_or(report.summary.as_str())?;
    let title = if unverified && !scan.name.is_empty() { scan.name.clone() } else { p.title };
    let conflict =
        scan.stated_licenses.iter().find_map(|s| crate::license::conflict(&s.license, &p.license).map(|why| (s.clone(), why)));
    if let Some((stated, why)) = conflict.filter(|_| unverified) {
        report.summary =
            format!("In the jar, {} says {why}. If it is your mod, set its license there and build it again.", stated.file);
        // The jar's license, not the typed one: that isn't what stopped it.
        report.license.id = stated.license;
        report.license.verdict = crate::license::Verdict::Stop;
        report.license.private = false;
        report.license.reason = report.summary.clone();
        report.verdict = crate::Overall::CantPort;
        (report.scan, report.sunrise, report.private) = (None, None, false);
    }
    let project = modrinth::Project { title, ..p };
    let checked = Checked {
        slug: project.slug.clone(),
        title: project.title.clone(),
        icon_url: project.icon_url.clone(),
        version: None,
        file: Some(name.to_string()),
        report,
    };
    Ok(Local { checked, unverified, same_id: None, project, jar })
}

/// Ports a jar from this computer that [`check_jar`] checked: what stops the check stops the port.
pub fn port_jar(library: &Library, local: Local, build: &Build) -> Result<Ported, String> {
    let Local { checked, unverified, same_id, project, jar } = local;
    if checked.report.verdict == crate::Overall::CantPort {
        return Err(checked.report.summary);
    }
    let (project, source_note) = generate_for(library, &project, &jar, build, checked.report.private)?;
    Ok(Ported { checked, project, source_note, unverified, same_id })
}

/// The project for a downloaded jar: converts what the mod's public source allows (only called
/// once the license allowed the jar to be downloaded), then generates. Also gives why nothing
/// was converted, when nothing was. A private port reads no source.
pub fn generate_for(
    library: &Library,
    p: &modrinth::Project,
    jar: &[u8],
    build: &Build,
    private: bool,
) -> Result<(Project, Option<String>), String> {
    let url = if p.slug.is_empty() { String::new() } else { format!("https://modrinth.com/mod/{}", p.slug) };
    let (converted, source_note) = match p.source_url.as_deref() {
        _ if private => (None, Some("A private port: Hopper didn't read the mod's source code.".to_string())),
        None if p.slug.is_empty() => (None, Some("Hopper had only the mod's jar, so nothing was converted.".to_string())),
        None => (None, Some("The mod links no source code on Modrinth, so nothing was converted.".to_string())),
        Some(src) => match modrinth::java_sources(src, crate::meta::loader_of(jar).unwrap_or_default(), MAX_SOURCE) {
            Ok(files) => {
                let files: Vec<JavaFile> = files.into_iter().map(|(path, text)| JavaFile { path, text }).collect();
                (Some((convert::convert(library, &files, &generate::key_id), src.to_string())), None)
            }
            Err(e) => (None, Some(format!("Nothing was converted: {e}."))),
        },
    };
    let source = Source {
        title: &p.title,
        url: &url,
        license: &p.license,
        converted: converted.as_ref().map(|(c, src)| (c, src.as_str())),
        unconverted: source_note.as_deref(),
        source_code: p.source_url.as_deref(),
        build,
        private,
    };
    let project = generate::generate(library, &source, jar)?;
    Ok((project, source_note))
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::builds::{self, Target};
    use std::io::{Cursor, Write};

    /// A made-up jar: its metadata file, a language file, a license text, and `extra` files.
    fn jar(metadata: (&str, &str), extra: &[(&str, &str)]) -> Vec<u8> {
        let mut z = zip::ZipWriter::new(Cursor::new(Vec::new()));
        let files = [metadata, ("assets/demo/lang/en_us.json", r#"{"key.demo.go":"Go"}"#), ("LICENSE", "Made-up license text")];
        for (name, text) in files.into_iter().chain(extra.iter().copied()) {
            z.start_file(name, zip::write::SimpleFileOptions::default()).unwrap();
            z.write_all(text.as_bytes()).unwrap();
        }
        z.finish().unwrap().into_inner()
    }

    /// A Fabric jar that states `license`, or none.
    fn fabric(license: Option<&str>) -> Vec<u8> {
        let license = license.map(|l| format!(r#","license":"{l}""#)).unwrap_or_default();
        jar(("fabric.mod.json", &format!(r#"{{"id":"demo","name":"Demo","authors":["Ana"]{license}}}"#)), &[])
    }

    /// A jar Modrinth doesn't know, with the license someone typed.
    fn typed(license: &str) -> modrinth::Project {
        let (slug, title) = (String::new(), "demo-1.0.jar".to_string());
        modrinth::Project { slug, title, icon_url: None, license: license.into(), source_url: None }
    }

    /// The same mod when Modrinth has the file.
    fn known(license: &str) -> modrinth::Project {
        modrinth::Project { slug: "demo".into(), title: "Demo".into(), ..typed(license) }
    }

    fn made(p: modrinth::Project, jar: &[u8], private: bool) -> Result<Ported, String> {
        made_for(p, jar, builds::newest(Target::Horizon), private)
    }

    /// Checked, then ported: whatever is ported, the check calls portable.
    fn made_for(p: modrinth::Project, jar: &[u8], build: &Build, private: bool) -> Result<Ported, String> {
        let library = Library::default();
        port_jar(&library, check_file(&library, p, jar, "demo-1.0.jar", private)?, build)
    }

    fn file(p: &Ported, name: &str) -> Option<String> {
        p.project.files.iter().find(|(n, _)| n == name).map(|(_, b)| String::from_utf8_lossy(b).into_owned())
    }

    #[test]
    fn a_file_modrinth_has_is_ported_as_from_its_link() {
        let jar = fabric(None);
        let ported = made(known("MIT"), &jar, false).unwrap();
        let slim = modrinth::slim(Cursor::new(&jar)).unwrap();
        let link = generate_for(&Library::default(), &known("MIT"), &slim, builds::newest(Target::Horizon), false).unwrap();
        assert_eq!(ported.project.files, link.0.files);
        assert!(!ported.unverified && file(&ported, "README.md").unwrap().contains("https://modrinth.com/mod/demo"));
        // Its license there decides, private port or not.
        for private in [false, true] {
            assert!(made(known("LicenseRef-All-Rights-Reserved"), &jar, private).is_err());
        }
    }

    #[test]
    fn a_typed_license_goes_through_the_same_check() {
        for license in ["ARR", "All Rights Reserved", "", "none", "CC-BY-NC-4.0", "cc-by-nd-4.0"] {
            for private in [false, true] {
                // The license comes first: these bytes aren't even a jar.
                let refused = made(typed(license), b"not a jar", private).err().unwrap();
                assert!(!refused.contains("jar"), "{license}: {refused}");
            }
        }
        assert!(made(typed("LicenseRef-Custom"), &fabric(None), false).is_err());
        let ported = made(typed("MIT"), &fabric(None), false).unwrap();
        assert!(ported.unverified && file(&ported, "horizon-mod.toml").unwrap().contains("Port of Demo by Ana (MIT), started"));
        assert!(file(&ported, "assets/demo/lang/en_us.json").is_some() && file(&ported, "LICENSE").is_some());
    }

    #[test]
    fn a_private_port_of_a_local_jar_copies_nothing() {
        let ported = made(typed("LicenseRef-Custom"), &fabric(None), true).unwrap();
        assert!(file(&ported, "assets/demo/lang/en_us.json").is_none() && file(&ported, "LICENSE").is_none());
        assert!(file(&ported, "README.md").unwrap().contains("Private port: for your own use only"));
        assert!(file(&ported, "AGENTS.md").unwrap().contains("This is a private port"));
    }

    #[test]
    fn a_jar_that_says_it_is_closed_is_refused_whatever_was_typed() {
        let neoforge = "license=\"All Rights Reserved\"\n[[mods]]\nmodId=\"demo\"\ndisplayName=\"Demo\"\n";
        let closed = [
            fabric(Some("All Rights Reserved")),
            fabric(Some("ARR")),
            fabric(Some("CC BY-NC-SA 4.0")),
            jar(("META-INF/neoforge.mods.toml", neoforge), &[]),
        ];
        for jar in &closed {
            for (license, private) in [("MIT", false), ("LicenseRef-Custom", true)] {
                assert!(made(typed(license), jar, private).err().unwrap().contains("whatever --license says"));
            }
        }
        // An open license in the jar allows nothing by itself.
        assert!(made(typed("ARR"), &fabric(Some("CC0-1.0")), true).is_err());
    }

    #[test]
    fn a_jar_that_states_another_license_is_refused_by_the_check_and_the_port() {
        let library = Library::default();
        for stated in
            ["Proprietary", "PolyForm-Shield-1.0.0", "Custom - do not redistribute", "GPL-3.0-only", "All rights reserved"]
        {
            let jar = fabric(Some(stated));
            let report = check_file(&library, typed("MIT"), &jar, "demo-1.0.jar", false).unwrap().checked.report;
            assert!(report.verdict == crate::Overall::CantPort && report.license.verdict == crate::license::Verdict::Stop);
            assert!(report.scan.is_none() && report.summary.contains(stated), "{}", report.summary);
            assert!(report.license.id == stated && !report.license.private);
            assert_eq!(made(typed("MIT"), &jar, false).err(), Some(report.summary));
        }
        assert!(made(typed("GPL-3.0-only"), &fabric(Some("GPL-3.0-only")), false).is_ok());
        // For a file Modrinth has, the license there counts.
        assert!(made(known("MIT"), &fabric(Some("GPL-3.0-only")), false).is_ok());
    }

    /// A Fabric jar without code around the bundled mod `inner`.
    fn around(license: Option<&str>, inner: &[u8]) -> Vec<u8> {
        let license = license.map(|l| format!(r#","license":"{l}""#)).unwrap_or_default();
        let mut z = zip::ZipWriter::new(Cursor::new(Vec::new()));
        for (name, bytes) in
            [("fabric.mod.json", format!(r#"{{"id":"outer"{license}}}"#).as_bytes()), ("META-INF/jars/demo-core.jar", inner)]
        {
            z.start_file(name, zip::write::SimpleFileOptions::default()).unwrap();
            z.write_all(bytes).unwrap();
        }
        z.finish().unwrap().into_inner()
    }

    #[test]
    fn a_bundled_mod_that_is_read_counts_with_its_license() {
        for outer in [None, Some("MIT")] {
            let refused = made(typed("MIT"), &around(outer, &fabric(Some("ARR"))), false).err().unwrap();
            assert!(refused.contains("demo-core.jar's fabric.mod.json says its license is \"ARR\""), "{refused}");
            assert!(made(typed("MIT"), &around(outer, &fabric(Some("GPL-3.0-only"))), false).is_err());
            for inner in [None, Some("MIT")] {
                assert!(made(typed("MIT"), &around(outer, &fabric(inner)), false).is_ok());
            }
        }
        // The outer jar's own still counts, and so does a file for another loader in the bundled mod.
        assert!(made(typed("MIT"), &around(Some("ARR"), &fabric(Some("MIT"))), false).is_err());
        let both = jar(("fabric.mod.json", r#"{"id":"demo"}"#), &[("META-INF/neoforge.mods.toml", "license=\"ARR\"")]);
        assert!(made(typed("MIT"), &around(None, &both), false).is_err());
    }

    #[test]
    fn the_licenses_of_all_metadata_files_count() {
        let toml = "license=\"All Rights Reserved\"\n[[mods]]\nmodId=\"demo\"\n";
        for file in ["META-INF/neoforge.mods.toml", "META-INF/mods.toml"] {
            for json in [r#"{"id":"demo"}"#, r#"{"id":"demo","license":"MIT"}"#] {
                let refused = made(typed("MIT"), &jar(("fabric.mod.json", json), &[(file, toml)]), false).err().unwrap();
                assert!(refused.contains(&format!("{file} says its license is")), "{refused}");
                let open = toml.replace("All Rights Reserved", "MIT");
                assert!(made(typed("MIT"), &jar(("fabric.mod.json", json), &[(file, &open)]), false).is_ok());
            }
        }
    }

    #[test]
    fn a_license_that_is_not_text_is_refused() {
        for license in [r#"{"id":"ARR"}"#, r#"[{"id":"ARR"}]"#, r#"{"id":"MIT"}"#, r#"{"MIT":""}"#, r#"["MIT",{}]"#, "5", "null"]
        {
            let json = format!(r#"{{"id":"demo","license":{license}}}"#);
            assert!(made(typed("MIT"), &jar(("fabric.mod.json", &json), &[]), false).is_err(), "{license}");
        }
        let mods = "[[mods]]\nmodId=\"demo\"\nlicense=\"All Rights Reserved\"\n";
        for toml in [mods.to_string(), format!("license=\"MIT\"\n{mods}")] {
            assert!(made(typed("MIT"), &jar(("META-INF/neoforge.mods.toml", &toml), &[]), false).is_err(), "{toml}");
        }
        let list = jar(("fabric.mod.json", r#"{"id":"demo","license":["MIT"]}"#), &[]);
        assert!(made(typed("MIT"), &list, false).is_ok());
    }

    #[test]
    fn a_local_project_names_no_page_and_no_file() {
        for (license, private) in [("MIT", false), ("LicenseRef-Custom", true)] {
            for target in Target::ALL {
                let build = builds::newest(target);
                let p = made_for(typed(license), &fabric(None), build, private).unwrap();
                for (name, bytes) in &p.project.files {
                    let text = String::from_utf8_lossy(bytes);
                    for wrong in ["modrinth.com", "Modrinth", "]()", "()\u{2c}", " ()", ", )", "demo-1.0.jar"] {
                        assert!(!text.contains(wrong), "{name} has {wrong:?}: {text}");
                    }
                }
                assert!(file(&p, "README.md").unwrap().contains("couldn't check this license"));
            }
        }
    }

    #[test]
    fn a_local_jar_over_a_limit_is_refused() {
        let long = format!(r#"{{"id":"demo","description":"{}"}}"#, "x".repeat(1 << 20));
        let refused = made(typed("MIT"), &jar(("fabric.mod.json", &long), &[]), false).err().unwrap();
        assert!(refused.contains("more than Hopper reads"), "{refused}");
    }

    #[test]
    fn an_obfuscated_local_jar_is_refused() {
        let class = |name: &str| {
            let mut c = vec![0xCA, 0xFE, 0xBA, 0xBE, 0, 0, 0, 65, 0, 3, 1, 0, name.len() as u8];
            c.extend(name.as_bytes());
            c.extend([7, 0, 1, 0, 33, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]);
            c
        };
        let mut z = zip::ZipWriter::new(Cursor::new(Vec::new()));
        let o = zip::write::SimpleFileOptions::default();
        z.start_file("fabric.mod.json", o).unwrap();
        z.write_all(br#"{"id":"demo"}"#).unwrap();
        for name in ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k"] {
            z.start_file(format!("{name}.class"), o).unwrap();
            z.write_all(&class(name)).unwrap();
        }
        let jar = z.finish().unwrap().into_inner();
        assert!(made(typed("MIT"), &jar, false).err().unwrap().contains("obfuscated"));
    }
}
