//! Checking a mod straight from Modrinth: its license first, then its newest Fabric jar (or
//! NeoForge jar, for a mod with no Fabric one) when the license allows porting. Behind the
//! `modrinth` feature (it needs the network).

use crate::Report;
use crate::library::Library;
use serde::Serialize;
use std::io::Read;

const USER_AGENT: &str = concat!("hopper-rust/hopper/", env!("CARGO_PKG_VERSION"), " (github.com/hopper-rust/hopper)");
const API: &str = "https://api.modrinth.com/v2";

/// What was checked, and the report.
#[derive(Debug, Serialize)]
pub struct Checked {
    pub slug: String,
    pub title: String,
    pub icon_url: Option<String>,
    /// The version and file checked; missing when the license stopped the check.
    pub version: Option<String>,
    pub file: Option<String>,
    pub report: Report,
}

/// `https://modrinth.com/mod/sodium/versions` or `sodium`: the project's slug or id. None when
/// it isn't one (only letters, digits, `-`, `_` and `.` can be).
pub fn slug(target: &str) -> Option<&str> {
    let t = target.trim().trim_end_matches('/');
    let s = match t.split_once("modrinth.com/") {
        Some((_, rest)) => rest.split('/').nth(1)?,
        None => t,
    };
    let s = s.split(['?', '#']).next()?;
    let ok = !s.is_empty() && s.len() <= 64 && s.chars().all(|c| c.is_ascii_alphanumeric() || "-_.".contains(c));
    ok.then_some(s)
}

/// A Minecraft version as Modrinth names them (`26.3`, `26.3-rc-2`).
fn game_ok(g: &str) -> bool {
    !g.is_empty() && g.len() <= 32 && g.chars().all(|c| c.is_ascii_alphanumeric() || "-_.".contains(c))
}

fn get(url: &str) -> Result<ureq::Response, String> {
    static AGENT: std::sync::LazyLock<ureq::Agent> = std::sync::LazyLock::new(|| {
        ureq::AgentBuilder::new()
            .user_agent(USER_AGENT)
            .timeout_connect(std::time::Duration::from_secs(10))
            .timeout(std::time::Duration::from_secs(60))
            .build()
    });
    AGENT.get(url).call().map_err(|e| match e {
        ureq::Error::Status(404, _) => "not found on Modrinth".to_string(),
        ureq::Error::Status(code, _) => format!("Modrinth answered {code}"),
        _ => "couldn't reach Modrinth".to_string(),
    })
}

fn json(url: &str) -> Result<serde_json::Value, String> {
    let body = get(url)?.into_string().map_err(|e| e.to_string())?;
    serde_json::from_str(&body).map_err(|e| e.to_string())
}

/// Checks `target` (a Modrinth link, slug or id), for Minecraft `game` when given. Jars larger
/// than `max_jar` bytes aren't downloaded.
pub fn check(library: &Library, target: &str, game: Option<&str>, max_jar: u64) -> Result<Checked, String> {
    fetch(library, target, game, max_jar).map(|f| f.checked)
}

/// What [`fetch`] got: the check, the project's license, and the jar when it was downloaded.
pub struct Fetched {
    pub checked: Checked,
    pub license: String,
    pub jar: Option<Vec<u8>>,
    /// The project's source code link, when it gives one.
    pub source_url: Option<String>,
}

/// [`check`], keeping the jar (for the generator).
pub fn fetch(library: &Library, target: &str, game: Option<&str>, max_jar: u64) -> Result<Fetched, String> {
    match resolve(target, game, max_jar)? {
        Resolved::Stopped(checked, project) => {
            Ok(Fetched { checked, license: project.license, jar: None, source_url: project.source_url })
        }
        Resolved::Ready(project, version) => {
            let jar = download(&version, max_jar)?;
            let checked = report(library, &project, &version, &jar)?;
            Ok(Fetched { checked, license: project.license, jar: Some(jar), source_url: project.source_url })
        }
    }
}

/// A Modrinth project, as far as Hopper needs it.
#[derive(Clone, Debug)]
pub struct Project {
    pub slug: String,
    pub title: String,
    pub icon_url: Option<String>,
    pub license: String,
    pub source_url: Option<String>,
}

/// The Fabric or NeoForge file of one version of a project.
#[derive(Clone, Debug)]
pub struct Version {
    /// Modrinth's id of the version: letters and digits, the same for as long as it exists.
    pub id: String,
    pub number: String,
    pub file_name: String,
    pub file_url: String,
}

/// What the network says before anything is downloaded.
#[derive(Debug)]
pub enum Resolved {
    /// The license stops the check: the report says why, and nothing is downloaded.
    Stopped(Checked, Project),
    /// The license allows porting: the version to check.
    Ready(Project, Version),
}

/// The version to check, from Modrinth's list of Fabric and NeoForge versions (newest first):
/// the newest Fabric one for the newest Minecraft version the mod has a file for, else the
/// newest file for it. Fabric first, because the library knows the most about Fabric; but not
/// an old Fabric file over a current NeoForge one. The newest Minecraft version, not the newest
/// upload: a backport for 1.21.1 published after the 26.3 file is not the one to check.
fn pick(versions: &[serde_json::Value]) -> Option<&serde_json::Value> {
    let has = |v: &serde_json::Value, loader: &str| v["loaders"].as_array().is_some_and(|l| l.iter().any(|x| x == loader));
    let games = |v: &serde_json::Value| v["game_versions"].as_array().cloned().unwrap_or_default();
    // A release's numbers (`26.1.2` → [26, 1, 2]); snapshots and other names don't count.
    let release = |g: &serde_json::Value| g.as_str()?.split('.').map(|n| n.parse::<u32>().ok()).collect::<Option<Vec<_>>>();
    let best = |v: &serde_json::Value| games(v).iter().filter_map(release).max().unwrap_or_default();
    // The first (newest uploaded) of the versions for the newest Minecraft.
    let newest = versions.iter().fold(None::<&serde_json::Value>, |top, v| match top {
        Some(t) if best(t) >= best(v) => Some(t),
        _ => Some(v),
    })?;
    let newest_games = games(newest);
    let same_game = |v: &serde_json::Value| games(v).iter().any(|g| newest_games.contains(g));
    versions.iter().find(|v| has(v, "fabric") && same_game(v)).or(Some(newest))
}

/// Why a project has no version Hopper can read: `loaders` are the ones the project has across
/// all its versions, so a Fabric mod for older Minecraft versions isn't called Forge-only.
fn no_version(title: &str, game: Option<&str>, loaders: &[&str]) -> String {
    let readable = loaders.iter().any(|l| matches!(*l, "fabric" | "neoforge"));
    let why = if readable {
        match game {
            Some(_) => " (its Fabric and NeoForge versions are for other Minecraft versions)",
            None => "",
        }
    } else if loaders.contains(&"forge") {
        " (it has Forge versions only: Hopper reads Fabric and NeoForge mods)"
    } else {
        ""
    };
    match game {
        Some(g) => format!("{title} has no Fabric or NeoForge version for {g} on Modrinth{why}"),
        None => format!("{title} has no Fabric or NeoForge version on Modrinth{why}"),
    }
}

/// Looks `target` up on Modrinth: its project, and (when the license allows porting) its newest
/// Fabric or NeoForge version for Minecraft `game`. Two small requests; nothing is downloaded.
pub fn resolve(target: &str, game: Option<&str>, max_jar: u64) -> Result<Resolved, String> {
    let slug = slug(target).ok_or("that isn't a Modrinth link or project name")?;
    if game.is_some_and(|g| !game_ok(g)) {
        return Err("that isn't a Minecraft version".into());
    }
    let p = json(&format!("{API}/project/{slug}"))?;
    if p["project_type"].as_str() != Some("mod") {
        return Err(format!("{slug} is a {}, not a mod", p["project_type"].as_str().unwrap_or("project")));
    }
    let slug = p["slug"].as_str().unwrap_or(slug).to_string();
    let project = Project {
        title: p["title"].as_str().unwrap_or(&slug).to_string(),
        icon_url: p["icon_url"].as_str().map(str::to_string),
        license: p["license"]["id"].as_str().unwrap_or_default().to_string(),
        source_url: p["source_url"].as_str().map(str::to_string),
        slug,
    };
    if let Ok(report) = crate::check(&Library::default(), &project.license, None) {
        let checked = Checked {
            slug: project.slug.clone(),
            title: project.title.clone(),
            icon_url: project.icon_url.clone(),
            version: None,
            file: None,
            report,
        };
        return Ok(Resolved::Stopped(checked, project));
    }
    let mut url = format!("{API}/project/{}/version?loaders=%5B%22fabric%22,%22neoforge%22%5D", project.slug);
    if let Some(g) = game {
        url += &format!("&game_versions=%5B%22{g}%22%5D");
    }
    let versions = json(&url)?;
    let v = versions.as_array().and_then(|v| pick(v)).ok_or_else(|| {
        let loaders: Vec<&str> = p["loaders"].as_array().into_iter().flatten().filter_map(|l| l.as_str()).collect();
        no_version(&project.title, game, &loaders)
    })?;
    let files = v["files"].as_array().ok_or("the version has no files")?;
    let file = files.iter().find(|f| f["primary"].as_bool() == Some(true)).or(files.first()).ok_or("the version has no files")?;
    let file_name = file["filename"].as_str().unwrap_or("mod.jar").to_string();
    let size = file["size"].as_u64().unwrap_or(0);
    if size > max_jar {
        return Err(format!("{file_name} is {} MB, more than Hopper downloads ({} MB)", size >> 20, max_jar >> 20));
    }
    let file_url = file["url"].as_str().ok_or("no file url")?.to_string();
    if !file_url.starts_with("https://cdn.modrinth.com/") {
        return Err("the file isn't on Modrinth's CDN".into());
    }
    let id = v["id"].as_str().unwrap_or_default().to_string();
    if id.is_empty() || !id.chars().all(|c| c.is_ascii_alphanumeric()) {
        return Err("Modrinth gave a version without a usable id".into());
    }
    let number = v["version_number"].as_str().unwrap_or_default().to_string();
    Ok(Resolved::Ready(project, Version { id, number, file_name, file_url }))
}

/// Downloads a version's jar (at most `max` bytes) and keeps only what Hopper reads (see
/// [`slim`]). The download goes to a temporary file, so a big mod full of textures and sounds
/// never sits in memory whole.
pub fn download(version: &Version, max: u64) -> Result<Vec<u8>, String> {
    let temp = TempFile::new()?;
    let mut file = std::fs::File::create(&temp.0).map_err(|e| format!("can't save the download: {e}"))?;
    let written = std::io::copy(&mut get(&version.file_url)?.into_reader().take(max + 1), &mut file)
        .map_err(|e| format!("the download failed: {e}"))?;
    if written > max {
        return Err(format!("{} is larger than Hopper downloads ({} MB)", version.file_name, max >> 20));
    }
    drop(file);
    let file = std::fs::File::open(&temp.0).map_err(|e| e.to_string())?;
    slim(std::io::BufReader::new(file))
}

/// A file in the temporary folder, deleted when dropped.
struct TempFile(std::path::PathBuf);

impl TempFile {
    fn new() -> Result<Self, String> {
        static NEXT: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);
        let n = NEXT.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
        let nanos = std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_nanos()).unwrap_or(0);
        Ok(Self(std::env::temp_dir().join(format!("hopper-{}-{nanos}-{n}.jar", std::process::id()))))
    }
}

impl Drop for TempFile {
    fn drop(&mut self) {
        let _ = std::fs::remove_file(&self.0);
    }
}

/// Whether Hopper reads this jar entry: classes, the loader's metadata, the license, the English
/// language file. Textures, sounds, models and the rest are left out.
fn kept(name: &str) -> bool {
    (name.ends_with(".class") && !name.starts_with("META-INF/"))
        || crate::meta::Files::wants(name)
        || (!name.contains('/') && (name.starts_with("LICENSE") || name.starts_with("COPYING")))
        || (name.starts_with("assets/") && name.ends_with("/lang/en_us.json"))
}

/// A copy of `jar` with only the entries Hopper reads, still compressed as they were (nothing
/// is unpacked). Bundled jars (`META-INF/jars/*.jar`) are kept by name only, empty: the checker
/// lists them, it doesn't read them.
pub fn slim(jar: impl Read + std::io::Seek) -> Result<Vec<u8>, String> {
    let mut zip = zip::ZipArchive::new(jar).map_err(|e| format!("not a jar: {e}"))?;
    let mut out = zip::ZipWriter::new(std::io::Cursor::new(Vec::new()));
    for i in 0..zip.len() {
        let file = zip.by_index_raw(i).map_err(|e| e.to_string())?;
        let name = file.name().to_string();
        if kept(&name) {
            out.raw_copy_file(file).map_err(|e| format!("{name}: {e}"))?;
        } else if name.starts_with("META-INF/jars/") && name.ends_with(".jar") {
            out.start_file(name, zip::write::SimpleFileOptions::default()).map_err(|e| e.to_string())?;
        }
    }
    Ok(out.finish().map_err(|e| e.to_string())?.into_inner())
}

/// The report for a downloaded jar.
pub fn report(library: &Library, project: &Project, version: &Version, jar: &[u8]) -> Result<Checked, String> {
    let report = crate::check(library, &project.license, Some(jar)).map_err(|e| e.0)?;
    Ok(Checked {
        slug: project.slug.clone(),
        title: project.title.clone(),
        icon_url: project.icon_url.clone(),
        version: Some(version.number.clone()),
        file: Some(version.file_name.clone()),
        report,
    })
}

/// `https://github.com/owner/repo` (maybe with `.git` or a `/tree/...` path): owner and repo.
pub fn github_repo(url: &str) -> Option<(&str, &str)> {
    let rest = url.trim().strip_prefix("https://github.com/")?;
    let mut parts = rest.split('/');
    let (owner, repo) = (parts.next()?, parts.next()?.trim_end_matches(".git"));
    let ok = |s: &str| !s.is_empty() && s.chars().all(|c| c.is_ascii_alphanumeric() || "-_.".contains(c));
    (ok(owner) && ok(repo)).then_some((owner, repo))
}

/// The folders of a multi-loader project that hold another loader's code than `loader`'s: a
/// Fabric port reads `common/` and `fabric/`, a NeoForge port `common/` and `neoforge/`.
fn other_loader_folder(segment: &str, loader: crate::meta::Loader) -> bool {
    use crate::meta::Loader;
    match loader {
        Loader::Fabric => matches!(segment, "forge" | "neoforge"),
        Loader::NeoForge => matches!(segment, "forge" | "fabric" | "quilt"),
    }
}

/// The Java files of a GitHub repository's default branch: path and text, without tests and
/// without the folders of other loaders than `loader` in a multi-loader project. At most `max`
/// bytes are downloaded.
pub fn java_sources(source_url: &str, loader: crate::meta::Loader, max: u64) -> Result<Vec<(String, String)>, String> {
    let (owner, repo) = github_repo(source_url).ok_or("Hopper reads source code from GitHub only, for now")?;
    let url = format!("https://codeload.github.com/{owner}/{repo}/zip/HEAD");
    let mut bytes = Vec::new();
    get(&url)
        .map_err(|e| format!("couldn't download the source: {e}"))?
        .into_reader()
        .take(max + 1)
        .read_to_end(&mut bytes)
        .map_err(|e| e.to_string())?;
    if bytes.len() as u64 > max {
        return Err("the source is larger than Hopper downloads".into());
    }
    let mut zip = zip::ZipArchive::new(std::io::Cursor::new(bytes)).map_err(|e| format!("the source isn't a zip: {e}"))?;
    let mut out = Vec::new();
    for i in 0..zip.len() {
        let mut f = zip.by_index(i).map_err(|e| e.to_string())?;
        // Paths start with the `<repo>-<branch>/` folder.
        let name = f.name().split_once('/').map_or("", |(_, rest)| rest).to_string();
        let skip = name.split('/').any(|seg| matches!(seg, "test" | "tests") || other_loader_folder(seg, loader));
        if !name.ends_with(".java") || skip || f.size() > 1 << 20 {
            continue;
        }
        let mut text = String::new();
        if f.read_to_string(&mut text).is_ok() {
            out.push((name, text));
        }
    }
    Ok(out)
}

#[cfg(test)]
mod tests {
    use super::{github_repo, no_version, pick, slim, slug};

    #[test]
    fn reads_the_ported_loaders_folders() {
        use crate::meta::Loader::*;
        assert!(super::other_loader_folder("neoforge", Fabric) && !super::other_loader_folder("fabric", Fabric));
        assert!(super::other_loader_folder("fabric", NeoForge) && !super::other_loader_folder("neoforge", NeoForge));
        assert!(!super::other_loader_folder("common", Fabric) && !super::other_loader_folder("common", NeoForge));
    }

    #[test]
    fn picks_fabric_then_neoforge() {
        let v: Vec<serde_json::Value> = serde_json::from_str(
            r#"[{"id":"n3","loaders":["neoforge"],"game_versions":["26.3"]},
                {"id":"f3","loaders":["fabric","quilt"],"game_versions":["26.2","26.3"]},
                {"id":"f1","loaders":["fabric"],"game_versions":["1.21.1"]}]"#,
        )
        .unwrap();
        // A Fabric file for the same Minecraft version wins over the newer NeoForge one...
        assert_eq!(pick(&v).unwrap()["id"], "f3");
        // ...but an old Fabric file doesn't.
        assert_eq!(pick(&[v[0].clone(), v[2].clone()]).unwrap()["id"], "n3");
        assert!(pick(&[]).is_none());
    }

    #[test]
    fn slims_a_jar_to_what_hopper_reads() {
        use std::io::{Read, Write};
        let mut z = zip::ZipWriter::new(std::io::Cursor::new(Vec::new()));
        let deflate = zip::write::SimpleFileOptions::default();
        for (name, body) in [
            ("fabric.mod.json", &b"{\"id\":\"demo\"}"[..]),
            ("com/demo/Demo.class", b"\xCA\xFE\xBA\xBE class bytes"),
            ("LICENSE", b"MIT"),
            ("assets/demo/lang/en_us.json", b"{}"),
            ("assets/demo/textures/big.png", &[7u8; 4096][..]),
            ("assets/demo/sounds/big.ogg", &[9u8; 4096][..]),
            ("META-INF/jars/library.jar", &[1u8; 4096][..]),
            ("META-INF/versions/9/module-info.class", b"skip"),
        ] {
            z.start_file(name, deflate).unwrap();
            z.write_all(body).unwrap();
        }
        let jar = z.finish().unwrap().into_inner();

        let small = slim(std::io::Cursor::new(&jar)).unwrap();
        let mut out = zip::ZipArchive::new(std::io::Cursor::new(&small)).unwrap();
        let mut names: Vec<String> = out.file_names().map(str::to_string).collect();
        names.sort();
        let want =
            ["LICENSE", "META-INF/jars/library.jar", "assets/demo/lang/en_us.json", "com/demo/Demo.class", "fabric.mod.json"];
        assert_eq!(names, want);
        // Kept entries read back unchanged; a bundled jar is only its name.
        let mut class = Vec::new();
        out.by_name("com/demo/Demo.class").unwrap().read_to_end(&mut class).unwrap();
        assert_eq!(class, b"\xCA\xFE\xBA\xBE class bytes");
        assert_eq!(out.by_name("META-INF/jars/library.jar").unwrap().size(), 0);
        assert!(small.len() < jar.len());
    }
    #[test]
    fn says_why_there_is_no_version() {
        // Fabric and NeoForge versions for older Minecraft: not "Forge only" (Cobblemon on 26.3).
        let other = no_version("Cobblemon", Some("26.3"), &["fabric", "forge", "neoforge"]);
        assert_eq!(
            other,
            "Cobblemon has no Fabric or NeoForge version for 26.3 on Modrinth (its Fabric and NeoForge versions are for other Minecraft versions)"
        );
        let forge = no_version("Old Mod", Some("26.3"), &["forge"]);
        assert!(forge.ends_with("(it has Forge versions only: Hopper reads Fabric and NeoForge mods)"), "{forge}");
        assert_eq!(no_version("Pack", None, &["datapack"]), "Pack has no Fabric or NeoForge version on Modrinth");
    }

    #[test]
    fn picks_the_newest_minecraft_not_the_newest_upload() {
        let v: Vec<serde_json::Value> = serde_json::from_str(
            r#"[{"id":"back","loaders":["fabric"],"game_versions":["1.21.1"]},
                {"id":"snap","loaders":["fabric"],"game_versions":["26.4-snapshot-2"]},
                {"id":"new","loaders":["fabric"],"game_versions":["26.1.2","26.3"]},
                {"id":"old","loaders":["fabric"],"game_versions":["26.3"]},
                {"id":"n10","loaders":["neoforge"],"game_versions":["26.10"]}]"#,
        )
        .unwrap();
        // A backport uploaded last isn't the one to check; 26.3 beats 1.21.1, the newest upload for it wins.
        assert_eq!(pick(&v[..4]).unwrap()["id"], "new");
        // 26.10 is newer than 26.3 (numbers, not text).
        assert_eq!(pick(&v).unwrap()["id"], "n10");
    }

    #[test]
    fn reads_github_links() {
        assert_eq!(github_repo("https://github.com/TerminalMC/CommandKeys/"), Some(("TerminalMC", "CommandKeys")));
        assert_eq!(github_repo("https://github.com/a/b.git"), Some(("a", "b")));
        assert_eq!(github_repo("https://github.com/a/b/tree/main/x"), Some(("a", "b")));
        assert_eq!(github_repo("https://codeberg.org/a/b"), None);
        assert_eq!(github_repo("https://github.com/a/b?x"), None);
    }

    #[test]
    fn reads_links_and_names() {
        assert_eq!(slug("https://modrinth.com/mod/commandkeys"), Some("commandkeys"));
        assert_eq!(slug("https://modrinth.com/mod/commandkeys/versions?l=fabric"), Some("commandkeys"));
        assert_eq!(slug("modrinth.com/mod/sodium/"), Some("sodium"));
        assert_eq!(slug("sodium"), Some("sodium"));
        assert_eq!(slug("a/../b"), None);
        assert_eq!(slug("x y"), None);
        assert_eq!(slug(""), None);
    }
}
