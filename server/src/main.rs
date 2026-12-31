//! Hopper's website: the page, `GET /api/check?mod=<link or slug>&game=<version>`, which
//! answers the checker's report as JSON (the page checks in the browser first, and makes starter
//! projects there too). Reports are kept per mod version and its metadata (see `cache.rs`), so
//! unchanged versions are downloaded and checked once. Meant to run behind a reverse
//! proxy that adds HTTPS (see `server/README.md`).

mod cache;
mod limit;
mod roadmap;
mod survey;

use axum::extract::Request;
use axum::extract::rejection::QueryRejection;
use axum::extract::{Query, State};
use axum::http::{HeaderMap, HeaderValue, StatusCode, header};
use axum::middleware::{self, Next};
use axum::response::{IntoResponse, Redirect, Response};
use axum::routing::get;
use axum::{Json, Router};
use cache::Cache;
use hopper_core::library::{Library, Status};
use hopper_core::modrinth::{self, Resolved};
use serde::Deserialize;
use std::collections::HashMap;
use std::net::SocketAddr;
use std::path::PathBuf;
use std::sync::{Arc, Mutex};
use std::time::Instant;
use tokio::sync::Semaphore;

const CHECK_PAGE: &str = include_str!("../static/index.html");
const DOCS_PAGE: &str = include_str!("../static/docs.html");
const AUTO_PORTER_PAGE: &str = include_str!("../static/auto-porter.html");
const NOT_FOUND_PAGE: &str = include_str!("../static/not-found.html");
const LIBRARY_PAGE: &str = include_str!("../static/library.html");
const SURVEY_PAGE: &str = include_str!("../static/survey.html");
const ROADMAP_PAGE: &str = include_str!("../static/roadmap.html");
/// The roadmap's text: the page is made from it, so ROADMAP.md stays the one place to edit.
const ROADMAP: &str = include_str!("../../ROADMAP.md");
const NAV: &str = include_str!("../static/nav.html");
const FOOTER: &str = include_str!("../static/footer.html");
const STYLE: &str = include_str!("../static/site.css");
const LOGO: &[u8] = include_bytes!("../../assets/logo.png");
/// The picture link previews show (Discord, X, chat apps): `assets/og.svg`, rendered at 1200x630.
const PREVIEW_IMAGE: &[u8] = include_bytes!("../../assets/og.png");
/// Where the site lives, for link previews, which need full addresses.
const SITE: &str = "https://usehopper.dev";
/// The browser checker (see `build.rs`): empty when it wasn't built.
const WEB_JS: &[u8] = include_bytes!(concat!(env!("OUT_DIR"), "/hopper_web.js"));
const WEB_WASM: &[u8] = include_bytes!(concat!(env!("OUT_DIR"), "/hopper_web_bg.wasm"));
/// Runs the browser checker off the page.
const CHECK_WORKER: &str = include_str!("../static/check-worker.js");
/// The addresses the check page and its worker load the browser checker from. They're sent with
/// its version (see [`versioned`]), so a browser never runs old code with new.
const CHECKER_FILES: [&str; 4] = ["/web/check-worker.js", "/web/hopper_web.js", "/web/hopper_web_bg.wasm", "/api/library/full"];
/// Where to report a security problem (RFC 9116). Renew Expires before it passes.
const SECURITY_TXT: &str = include_str!("../static/security.txt");

/// Downloads and checks running at once; the rest wait their turn.
const AT_ONCE: usize = 4;
/// Jars larger than this aren't downloaded.
/// The biggest mod the site checks. A jar is saved to a temporary file and only its classes and
/// metadata are kept in memory (`modrinth::download`), so this guards download time, not memory.
const MAX_JAR: u64 = 200 << 20;
/// Why a mod couldn't be looked up or read ("no Fabric or NeoForge version for 26.3", "too
/// big"): 422, not 502, since Cloudflare replaces a 502's body with its own page and the
/// message would never reach the person.
const UNREADABLE_MOD: StatusCode = StatusCode::UNPROCESSABLE_ENTITY;

struct App {
    /// The pages, with the menu and footer filled in.
    pages: Pages,
    library: Library,
    /// Every mapping as the library page searches it, made once at startup.
    library_list: Vec<u8>,
    /// Every entry in full, for the browser checker.
    library_full: Vec<u8>,
    /// [`CHECK_WORKER`], loading this version of the browser checker.
    check_worker: String,
    /// The survey page's lists (`survey.rs`).
    survey: Vec<u8>,
    /// Every surveyed mod, to look one up by name.
    finder: survey::Finder,
    cache: Cache,
    /// Link and Minecraft version → what Modrinth said, for [`cache::LOOKUP`].
    lookups: Mutex<HashMap<String, (Instant, Arc<Resolved>)>>,
    turns: Arc<Semaphore>,
    /// How often each visitor may make Hopper ask Modrinth or download a mod.
    limiter: limit::Limiter,
}

#[derive(Deserialize)]
struct CheckQuery {
    #[serde(rename = "mod")]
    target: String,
    game: Option<String>,
}

fn error(code: StatusCode, message: impl Into<String>) -> Response {
    (code, Json(serde_json::json!({ "error": message.into() }))).into_response()
}

/// A report, saying whether it was kept from before (`X-Hopper-Cache: hit`) or made now.
fn answer(body: &[u8], hit: bool) -> Response {
    let cached = ("x-hopper-cache", if hit { "hit" } else { "miss" }.to_string());
    ([(header::CONTENT_TYPE.as_str(), "application/json".to_string()), cached], body.to_vec()).into_response()
}

/// What Modrinth says `slug` is: kept for a while, so a kept result costs no request at all.
#[allow(clippy::result_large_err)] // the error is the page to answer with, made once
async fn lookup(app: &Arc<App>, client: &str, slug: &str, game: Option<String>) -> Result<Arc<Resolved>, Response> {
    let key = format!("{}|{}", slug.to_ascii_lowercase(), game.as_deref().unwrap_or(""));
    {
        let mut lookups = app.lookups.lock().unwrap_or_else(|e| e.into_inner());
        lookups.retain(|_, (at, _)| at.elapsed() < cache::LOOKUP);
        if let Some((_, r)) = lookups.get(&key) {
            return Ok(r.clone());
        }
    }
    if !app.limiter.allow(client) {
        return Err(too_many());
    }
    let target = slug.to_string();
    let done = tokio::task::spawn_blocking(move || modrinth::resolve(&target, game.as_deref(), MAX_JAR, false)).await;
    match done {
        Ok(Ok(r)) => {
            let r = Arc::new(r);
            app.lookups.lock().unwrap_or_else(|e| e.into_inner()).insert(key, (Instant::now(), r.clone()));
            Ok(r)
        }
        Ok(Err(message)) => Err(error(UNREADABLE_MOD, message)),
        Err(_) => Err(error(StatusCode::INTERNAL_SERVER_ERROR, "The lookup failed.")),
    }
}

/// A version id stays the same when its project or version metadata changes on Modrinth. The
/// report includes that metadata and depends on the license and selected file, so those changes
/// must not return the old report after a fresh lookup.
fn report_key(project: &modrinth::Project, version: &modrinth::Version) -> String {
    let metadata = (
        &project.title,
        &project.icon_url,
        &project.license,
        &version.number,
        &version.file_name,
        &version.file_url,
        version.size,
        &version.sha512,
        &version.games,
    );
    let encoded = serde_json::to_vec(&metadata).expect("strings and integers are serializable");
    let hash = ring::digest::digest(&ring::digest::SHA256, &encoded);
    let stamp: String = hash.as_ref().iter().map(|b| format!("{b:02x}")).collect();
    format!("{}/{}/{stamp}/check.json", project.slug, version.id)
}

/// `/api/check`: the kept report for the mod's newest version, or made now.
async fn result(app: Arc<App>, client: String, q: CheckQuery) -> Response {
    let Some(slug) = modrinth::slug(&q.target) else {
        return error(StatusCode::BAD_REQUEST, "That isn't a Modrinth link or project name.");
    };
    let game = q.game.filter(|g| !g.trim().is_empty());
    let resolved = match lookup(&app, &client, slug, game).await {
        Ok(r) => r,
        Err(response) => return response,
    };
    let (project, version) = match &*resolved {
        Resolved::Stopped(checked, _) => return answer(&serde_json::to_vec(checked).unwrap_or_default(), true),
        Resolved::Ready(project, version) => (project.clone(), version.clone()),
    };
    let key = report_key(&project, &version);
    if let Some(body) = app.cache.get(&key) {
        return answer(&body, true);
    }
    // One request does the work; the others wait for it, then find it kept.
    let lock = app.cache.once(&key);
    let working = lock.lock_owned().await;
    if let Some(body) = app.cache.get(&key) {
        return answer(&body, true);
    }
    if !app.limiter.allow(&client) {
        return too_many();
    }
    let Ok(turn) = app.turns.clone().acquire_owned().await else {
        return error(StatusCode::SERVICE_UNAVAILABLE, "Hopper is shutting down.");
    };
    let worker = app.clone();
    let done = tokio::task::spawn_blocking(move || -> Result<Arc<Vec<u8>>, String> {
        // Held until the work ends, which a visitor who leaves doesn't stop.
        let _held = (working, turn);
        let jar = modrinth::download(&version, MAX_JAR)?;
        let checked = modrinth::report(&worker.library, &project, &version, &jar, false)?;
        Ok(worker.cache.put(&key, serde_json::to_vec(&checked).map_err(|e| e.to_string())?))
    })
    .await;
    match done {
        Ok(Ok(body)) => answer(&body, false),
        Ok(Err(message)) => error(UNREADABLE_MOD, message),
        Err(_) => error(StatusCode::INTERNAL_SERVER_ERROR, "The check failed."),
    }
}

async fn check(State(app): State<Arc<App>>, headers: HeaderMap, q: Result<Query<CheckQuery>, QueryRejection>) -> Response {
    let Ok(Query(q)) = q else {
        return error(StatusCode::BAD_REQUEST, "Say which mod to check, like /api/check?mod=sodium.");
    };
    result(app, limit::client(&headers), q).await
}

/// A visitor went over [`limit::PER_WINDOW`]. Kept results still answer them.
fn too_many() -> Response {
    error(
        StatusCode::TOO_MANY_REQUESTS,
        "You've checked a lot of new mods in a short time. Wait a few minutes and try again; mods someone already checked still answer right away.",
    )
}

/// The library's size, for the page.
async fn library_stats(State(app): State<Arc<App>>) -> Response {
    let count = |s: Status| app.library.entries.iter().filter(|e| e.info.status == s).count();
    // How many mods the last big survey checked, for the footer.
    let checked: u64 = serde_json::from_slice::<serde_json::Value>(&app.survey)
        .ok()
        .and_then(|d| d["verdicts"].as_object().map(|v| v.values().filter_map(|n| n.as_u64()).sum()))
        .unwrap_or(0);
    Json(serde_json::json!({
        "entries": app.library.entries.len(),
        "mods_checked": checked,
        "direct": count(Status::Direct),
        "partial": count(Status::Partial),
        "missing": count(Status::Missing),
    }))
    .into_response()
}

/// Every mapping, for the library page: its names, and what it becomes on each game. `sunrise`
/// is left out when it reads the same as Horizon.
fn library_list(library: &Library) -> Vec<u8> {
    use hopper_core::builds::Target;
    let side = |on: hopper_core::library::On<'_>, target: Target| serde_json::json!({ "to": target.words(&on.shown), "status": on.status, "notes": target.words(on.notes) });
    let list: Vec<_> = library
        .entries
        .iter()
        .map(|e| {
            let horizon = side(e.on(Target::Horizon), Target::Horizon);
            let sunrise = side(e.on(Target::Sunrise), Target::Sunrise);
            let names: Vec<String> = e.keys().map(|(c, m)| m.map_or_else(|| c.to_string(), |m| format!("{c}#{m}"))).collect();
            let mut out = serde_json::json!({ "id": e.id, "loader": e.from.loader, "names": names, "horizon": horizon });
            if sunrise != horizon {
                out["sunrise"] = sunrise;
            }
            if !e.info.seen_in.is_empty() {
                out["seen_in"] = serde_json::json!(e.info.seen_in);
            }
            out
        })
        .collect();
    serde_json::to_vec(&list).unwrap_or_default()
}

async fn library_entries(State(app): State<Arc<App>>) -> Response {
    ([(header::CONTENT_TYPE, "application/json"), (header::CACHE_CONTROL, "public, max-age=600")], app.library_list.clone())
        .into_response()
}

async fn full_library(State(app): State<Arc<App>>) -> Response {
    ([(header::CONTENT_TYPE, "application/json"), (header::CACHE_CONTROL, "public, max-age=600")], app.library_full.clone())
        .into_response()
}

/// A browser checker file, or 404 when the server was built without it.
fn web_file(bytes: &'static [u8], kind: &'static str) -> Response {
    if bytes.is_empty() {
        return StatusCode::NOT_FOUND.into_response();
    }
    ([(header::CONTENT_TYPE, kind), (header::CACHE_CONTROL, "public, max-age=600")], bytes).into_response()
}

async fn web_js() -> Response {
    web_file(WEB_JS, "text/javascript; charset=utf-8")
}

async fn check_worker(State(app): State<Arc<App>>) -> Response {
    if WEB_JS.is_empty() {
        return StatusCode::NOT_FOUND.into_response();
    }
    let headers = [(header::CONTENT_TYPE, "text/javascript; charset=utf-8"), (header::CACHE_CONTROL, "public, max-age=600")];
    (headers, app.check_worker.clone()).into_response()
}

async fn web_wasm() -> Response {
    web_file(WEB_WASM, "application/wasm")
}

/// The builds a port can target, per game, newest first: `{"horizon": [...], "sunrise": [...]}`.
async fn build_list() -> Response {
    let mut out = serde_json::Map::new();
    for t in hopper_core::builds::Target::ALL {
        let newest = hopper_core::builds::newest(t);
        let list: Vec<_> = hopper_core::builds::all(t)
            .iter()
            .rev()
            .map(|b| {
                serde_json::json!({
                    "commit": b.commit,
                    "short": b.short(),
                    "label": b.label(),
                    "date": b.date,
                    "game": b.game,
                    "newest": std::ptr::eq(b, newest),
                })
            })
            .collect();
        out.insert(t.id().to_string(), serde_json::Value::Array(list));
    }
    Json(out).into_response()
}

/// The old list of finished ports and its pages: the auto porter page took their place.
async fn old_ports() -> Redirect {
    Redirect::permanent("/auto-porter")
}

/// `www.<site>` sends visitors to the same page on `<site>`, so there's one address to share.
async fn no_www(request: Request, next: Next) -> Response {
    let host = request.headers().get(header::HOST).and_then(|h| h.to_str().ok()).unwrap_or("");
    if let Some(bare) = host.strip_prefix("www.") {
        let path = request.uri().path_and_query().map_or("/", |p| p.as_str());
        let to = format!("https://{bare}{path}");
        return (StatusCode::MOVED_PERMANENTLY, [(header::LOCATION, to)]).into_response();
    }
    next.run(request).await
}

/// No other site may show Hopper inside a frame of its own (clickjacking).
async fn no_framing(request: Request, next: Next) -> Response {
    let mut response = next.run(request).await;
    let headers = response.headers_mut();
    headers.insert(header::X_FRAME_OPTIONS, HeaderValue::from_static("DENY"));
    headers.insert(header::CONTENT_SECURITY_POLICY, HeaderValue::from_static("frame-ancestors 'none'"));
    response
}

struct Pages {
    check: String,
    docs: String,
    auto_porter: String,
    library: String,
    survey: String,
    roadmap: String,
    not_found: String,
}

/// The name of the page for addresses that don't exist. It has no address of its own.
const NOT_FOUND: &str = "not-found";

/// A short number that changes when any of `parts` does, to put in an address.
fn version_of(parts: &[&[u8]]) -> String {
    use std::hash::{Hash, Hasher};
    let mut h = std::collections::hash_map::DefaultHasher::new();
    parts.hash(&mut h);
    format!("{:x}", h.finish() & 0xffff_ffff)
}

/// `text` (the check page or its worker) with `?v=version` on each of [`CHECKER_FILES`].
fn versioned(text: &str, version: &str) -> String {
    CHECKER_FILES
        .iter()
        .fold(text.to_string(), |text, file| text.replace(&format!("\"{file}\""), &format!("\"{file}?v={version}\"")))
}

/// A page with the shared menu (its own link marked as the current page) and footer.
fn layout(page: &str, name: &str) -> String {
    let nav = NAV.replace(&format!("data-page=\"{name}\""), &format!("data-page=\"{name}\" aria-current=\"page\""));
    // The stylesheet's address changes with its content, so browsers don't keep an old one.
    let style = format!("href=\"/site.css?v={}\"", version_of(&[STYLE.as_bytes()]));
    page.replace("<!--NAV-->", &nav).replace("<!--FOOTER-->", FOOTER).replace("href=\"/site.css\"", &style).replacen(
        "</head>",
        &format!("{}</head>", if name == NOT_FOUND { String::new() } else { preview_tags(page, name) }),
        1,
    )
}

/// What a link to the page shows in Discord, X and chat apps: its title, description, address and
/// the preview picture, taken from the page's own `<title>` and description.
fn preview_tags(page: &str, name: &str) -> String {
    let between =
        |start: &str, end: &str| page.split_once(start).and_then(|(_, rest)| rest.split_once(end)).map_or("", |(v, _)| v);
    let title = between("<title>", "</title>");
    let title = if title.contains("Hopper") { title.to_string() } else { format!("{title} · Hopper") };
    let description = between("<meta name=\"description\" content=\"", "\"");
    let path = if name == "check" { String::new() } else { name.to_string() };
    // The picture's address changes with it, since Discord keeps a picture by its address.
    let picture = version_of(&[PREVIEW_IMAGE]);
    // What the site is, for search engines: on the home page only.
    let about = if name == "check" { ABOUT } else { "" };
    // No og:site_name: the titles already say Hopper, and Discord would show it twice.
    format!(
        "<link rel=\"canonical\" href=\"{SITE}/{path}\">\n\
         <meta property=\"og:type\" content=\"website\">\n\
         <meta property=\"og:title\" content=\"{title}\">\n\
         <meta property=\"og:description\" content=\"{description}\">\n\
         <meta property=\"og:url\" content=\"{SITE}/{path}\">\n\
         <meta property=\"og:image\" content=\"{SITE}/og.png?v={picture}\">\n\
         <meta property=\"og:image:width\" content=\"1200\">\n\
         <meta property=\"og:image:height\" content=\"630\">\n\
         <meta property=\"og:image:alt\" content=\"Fabric and NeoForge flowing through Hopper into Horizon and Sunrise\">\n\
         <meta name=\"twitter:card\" content=\"summary_large_image\">\n\
         <meta name=\"theme-color\" content=\"#d2602a\">\n{about}"
    )
}

/// Structured data for the home page (schema.org): Hopper is a free developer tool for Minecraft
/// mods, so search engines don't mix it up with other tools called Hopper.
const ABOUT: &str = r#"<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
{"@type":"WebSite","name":"Hopper","alternateName":"Hopper for Horizon","url":"https://usehopper.dev/"},
{"@type":"SoftwareApplication","name":"Hopper","url":"https://usehopper.dev/","applicationCategory":"DeveloperApplication","operatingSystem":"Web, Windows, Linux","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"license":"https://opensource.org/licenses/MIT","description":"A free, rule-based tool that helps port Minecraft mods from Fabric and NeoForge to Horizon and Sunrise, Rust reimplementations of Minecraft: Java Edition. It checks a mod's license, shows which parts map to their mod APIs, and writes a starter project.","about":[{"@type":"VideoGame","name":"Minecraft"}],"sameAs":["https://github.com/hopper-rust/hopper"]}
]}
</script>
"#;

/// Every page, for search engines.
const SITEMAP_PATHS: &[&str] = &["", "library", "survey", "docs", "auto-porter", "roadmap"];

async fn sitemap() -> Response {
    let mut xml = String::from(
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n",
    );
    for path in SITEMAP_PATHS {
        xml += &format!("  <url><loc>{SITE}/{path}</loc></url>\n");
    }
    xml += "</urlset>\n";
    ([(header::CONTENT_TYPE, "application/xml; charset=utf-8"), (header::CACHE_CONTROL, "public, max-age=86400")], xml)
        .into_response()
}

fn html(page: &str) -> Response {
    ([(header::CONTENT_TYPE, "text/html; charset=utf-8")], page.to_string()).into_response()
}

async fn check_page(State(app): State<Arc<App>>) -> Response {
    html(&app.pages.check)
}

async fn docs_page(State(app): State<Arc<App>>) -> Response {
    html(&app.pages.docs)
}

async fn auto_porter_page(State(app): State<Arc<App>>) -> Response {
    html(&app.pages.auto_porter)
}

/// Any address without a page. Programs ask under `/api/`, so there it's JSON like the other errors.
async fn not_found(State(app): State<Arc<App>>, uri: axum::http::Uri) -> Response {
    if uri.path().starts_with("/api/") {
        return error(StatusCode::NOT_FOUND, "there is nothing at this address");
    }
    (StatusCode::NOT_FOUND, html(&app.pages.not_found)).into_response()
}

async fn library_page(State(app): State<Arc<App>>) -> Response {
    html(&app.pages.library)
}

async fn survey_page(State(app): State<Arc<App>>) -> Response {
    html(&app.pages.survey)
}

#[derive(Deserialize)]
struct FindQuery {
    q: String,
}

/// Up to 20 surveyed mods matching a name, with their verdict on the survey's day.
async fn survey_find(State(app): State<Arc<App>>, f: Result<Query<FindQuery>, QueryRejection>) -> Response {
    let Ok(Query(f)) = f else {
        return error(StatusCode::BAD_REQUEST, "Say what to look for, like /api/survey/find?q=sodium.");
    };
    ([(header::CACHE_CONTROL, "public, max-age=600")], Json(app.finder.find(&f.q))).into_response()
}

async fn survey_data(State(app): State<Arc<App>>) -> Response {
    ([(header::CONTENT_TYPE, "application/json"), (header::CACHE_CONTROL, "public, max-age=600")], app.survey.clone())
        .into_response()
}

async fn roadmap_page(State(app): State<Arc<App>>) -> Response {
    html(&app.pages.roadmap)
}

async fn style() -> Response {
    ([(header::CONTENT_TYPE, "text/css; charset=utf-8"), (header::CACHE_CONTROL, "public, max-age=3600")], STYLE).into_response()
}

async fn security_txt() -> Response {
    ([(header::CONTENT_TYPE, "text/plain; charset=utf-8"), (header::CACHE_CONTROL, "public, max-age=86400")], SECURITY_TXT)
        .into_response()
}

async fn preview_image() -> Response {
    ([(header::CONTENT_TYPE, "image/png"), (header::CACHE_CONTROL, "public, max-age=86400")], PREVIEW_IMAGE).into_response()
}

async fn logo() -> Response {
    ([(header::CONTENT_TYPE, "image/png"), (header::CACHE_CONTROL, "public, max-age=86400")], LOGO).into_response()
}

struct Args {
    listen: SocketAddr,
    library: PathBuf,
    /// Where results are kept; None keeps them in memory only.
    cache: Option<PathBuf>,
}

fn args() -> Result<Args, String> {
    let mut a = Args { listen: ([127, 0, 0, 1], 8080).into(), library: PathBuf::from("library"), cache: Some("cache".into()) };
    let mut it = std::env::args().skip(1);
    while let Some(arg) = it.next() {
        let mut value = || it.next().ok_or(format!("{arg} needs a value"));
        match arg.as_str() {
            "--listen" => a.listen = value()?.parse().map_err(|e| format!("--listen: {e}"))?,
            "--library" => a.library = value()?.into(),
            // Read and ignored: a server may still be started with it, from when there was a list of ports.
            "--ports" => drop(value()?),
            "--cache" => a.cache = Some(value()?.into()),
            "--no-cache" => a.cache = None,
            _ => {
                return Err(
                    "Usage: hopper-server [--listen 127.0.0.1:8080] [--library ./library] [--cache ./cache | --no-cache]".into(),
                );
            }
        }
    }
    Ok(a)
}

#[tokio::main]
async fn main() -> Result<(), String> {
    let a = args()?;
    let library = Library::load(&a.library)?;
    let stamp = cache::stamp(&a.library);
    let kept = a.cache.as_ref().map_or("memory only".to_string(), |d| d.display().to_string());
    println!(
        "hopper-server: {} library entries, results kept in {kept} (stamp {stamp}), listening on http://{}",
        library.entries.len(),
        a.listen
    );
    let mut pages = Pages {
        check: layout(CHECK_PAGE, "check"),
        docs: layout(DOCS_PAGE, "docs"),
        auto_porter: layout(AUTO_PORTER_PAGE, "auto-porter"),
        not_found: layout(NOT_FOUND_PAGE, NOT_FOUND),
        library: layout(LIBRARY_PAGE, "library"),
        survey: layout(SURVEY_PAGE, "survey"),
        roadmap: layout(&roadmap::render(ROADMAP).fill(ROADMAP_PAGE), "roadmap"),
    };
    let library_list = library_list(&library);
    let survey = survey::page_data(&library);
    let library_full = serde_json::to_vec(&library.entries).map_err(|e| e.to_string())?;
    let checker = version_of(&[CHECK_WORKER.as_bytes(), WEB_JS, WEB_WASM, &library_full]);
    pages.check = versioned(&pages.check, &checker);
    let app = Arc::new(App {
        pages,
        library,
        library_list,
        library_full,
        check_worker: versioned(CHECK_WORKER, &checker),
        survey,
        finder: survey::Finder::load(),
        cache: Cache::new(a.cache, stamp),
        lookups: Mutex::default(),
        turns: Arc::new(Semaphore::new(AT_ONCE)),
        limiter: limit::Limiter::default(),
    });
    let router = Router::new()
        .route("/", get(check_page))
        .route("/docs", get(docs_page))
        .route("/auto-porter", get(auto_porter_page))
        .route("/ports", get(old_ports))
        .route("/ports/{*rest}", get(old_ports))
        .route("/roadmap", get(roadmap_page))
        .route("/site.css", get(style))
        .route("/logo.png", get(logo))
        // Browsers ask for this on their own; the PNG logo does for an icon.
        .route("/favicon.ico", get(logo))
        .route("/og.png", get(preview_image))
        .route("/.well-known/security.txt", get(security_txt))
        .route("/sitemap.xml", get(sitemap))
        .route("/api/check", get(check))
        .route("/library", get(library_page))
        .route("/survey", get(survey_page))
        .route("/api/survey", get(survey_data))
        .route("/api/survey/find", get(survey_find))
        .route("/api/library", get(library_stats))
        .route("/api/library/entries", get(library_entries))
        .route("/api/library/full", get(full_library))
        .route("/web/hopper_web.js", get(web_js))
        .route("/web/hopper_web_bg.wasm", get(web_wasm))
        .route("/web/check-worker.js", get(check_worker))
        .route("/api/builds", get(build_list))
        .fallback(not_found)
        .layer(middleware::from_fn(no_www))
        .layer(middleware::from_fn(no_framing))
        .with_state(app);
    let listener = tokio::net::TcpListener::bind(a.listen).await.map_err(|e| format!("{}: {e}", a.listen))?;
    axum::serve(listener, router)
        .with_graceful_shutdown(async {
            let _ = tokio::signal::ctrl_c().await;
        })
        .await
        .map_err(|e| e.to_string())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn refreshed_modrinth_metadata_does_not_reuse_an_old_report() {
        let project = modrinth::Project {
            slug: "toy".into(),
            title: "Toy mod".into(),
            icon_url: None,
            license: "MIT".into(),
            source_url: None,
        };
        let version = modrinth::Version {
            id: "abcdefgh".into(),
            number: "1.0".into(),
            file_name: "toy.jar".into(),
            file_url: "https://cdn.modrinth.com/toy.jar".into(),
            size: 100,
            sha512: Some("a".repeat(128)),
            games: vec!["26.3".into()],
        };
        let cache = Cache::new(None, "test".into());
        let original = report_key(&project, &version);
        cache.put(&original, b"old report".to_vec());
        assert!(cache.get(&report_key(&project.clone(), &version.clone())).is_some());

        // A refreshed lookup can change the report without changing the version id.
        let mut updated = project.clone();
        updated.license = "LGPL-3.0-only".into();
        assert!(cache.get(&report_key(&updated, &version)).is_none(), "license changed");
        updated = project.clone();
        updated.title = "New title".into();
        assert!(cache.get(&report_key(&updated, &version)).is_none(), "title changed");
        updated = project.clone();
        updated.icon_url = Some("https://cdn.modrinth.com/icon.png".into());
        assert!(cache.get(&report_key(&updated, &version)).is_none(), "icon changed");

        let mut changed = version.clone();
        changed.games.push("26.4".into());
        assert!(cache.get(&report_key(&project, &changed)).is_none(), "games changed");
        changed = version.clone();
        changed.number = "1.0.1".into();
        assert!(cache.get(&report_key(&project, &changed)).is_none(), "version name changed");
        changed = version.clone();
        changed.file_name = "new.jar".into();
        assert!(cache.get(&report_key(&project, &changed)).is_none(), "file name changed");
        changed = version.clone();
        changed.sha512 = Some("b".repeat(128));
        assert!(cache.get(&report_key(&project, &changed)).is_none(), "file changed");
    }

    #[test]
    fn every_page_has_a_link_preview() {
        let pages = [
            (CHECK_PAGE, "check"),
            (DOCS_PAGE, "docs"),
            (AUTO_PORTER_PAGE, "auto-porter"),
            (LIBRARY_PAGE, "library"),
            (SURVEY_PAGE, "survey"),
        ];
        for (page, name) in pages {
            let out = layout(page, name);
            assert!(out.contains("<meta property=\"og:image\" content=\"https://usehopper.dev/og.png?v="), "{name}");
            assert!(!out.contains("og:site_name"), "{name}: the title already says Hopper");
            assert!(!out.contains("og:title\" content=\"\""), "{name}: no title");
            assert!(!out.contains("og:description\" content=\"\""), "{name}: no description");
            assert_eq!(out.matches("og:title").count(), 1, "{name}");
        }
        assert!(layout(SURVEY_PAGE, "survey").contains("content=\"The survey · Hopper\""));
        assert!(layout(CHECK_PAGE, "check").contains("<meta property=\"og:url\" content=\"https://usehopper.dev/\">"));
        assert!(layout(DOCS_PAGE, "docs").contains("<link rel=\"canonical\" href=\"https://usehopper.dev/docs\">"));
        // The home page says what Hopper is, as JSON search engines read; the others don't repeat it.
        let home = layout(CHECK_PAGE, "check");
        let json = home.split_once("application/ld+json\">").unwrap().1.split_once("</script>").unwrap().0;
        let about: serde_json::Value = serde_json::from_str(json).unwrap();
        assert_eq!(about["@graph"][1]["name"], "Hopper");
        // What there is a download for (`cli.yml`), and the website.
        assert_eq!(about["@graph"][1]["operatingSystem"], "Web, Windows, Linux");
        assert!(!layout(DOCS_PAGE, "docs").contains("ld+json"));
        // Descriptions say Minecraft and have no apostrophe for a search engine to show escaped.
        for page in [CHECK_PAGE, LIBRARY_PAGE] {
            let d = page.split_once("name=\"description\" content=\"").unwrap().1.split_once('"').unwrap().0;
            assert!(d.contains("Minecraft") && !d.contains('\''), "{d}");
        }
    }

    #[test]
    fn the_checker_is_loaded_by_its_version() {
        let version = version_of(&[b"one build"]);
        assert_ne!(version, version_of(&[b"another build"]));
        let (page, worker) = (versioned(CHECK_PAGE, &version), versioned(CHECK_WORKER, &version));
        // Each file is loaded by the page or the worker, and only with its version.
        for file in CHECKER_FILES {
            let with = format!("\"{file}?v={version}\"");
            assert!(page.contains(&with) || worker.contains(&with), "{file}");
            assert!(!page.contains(&format!("\"{file}\"")) && !worker.contains(&format!("\"{file}\"")), "{file}");
        }
    }

    #[test]
    fn only_entries_with_a_link_say_they_are_used() {
        let library = Library::load(&std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../library")).unwrap();
        let list: Vec<serde_json::Value> = serde_json::from_slice(&library_list(&library)).unwrap();
        let linked = library.entries.iter().filter(|e| !e.info.seen_in.is_empty()).count();
        let shown: Vec<_> = list.iter().filter(|e| e.get("seen_in").is_some()).collect();
        assert!(linked > 0 && shown.len() == linked);
        assert!(shown.iter().all(|e| e["seen_in"][0].as_str().unwrap().contains("#L")));
    }

    #[test]
    fn library_page_uses_the_targets_macro_and_names() {
        let library = Library::load(&std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../library")).unwrap();
        let list: Vec<serde_json::Value> = serde_json::from_slice(&library_list(&library)).unwrap();
        let entry = list.iter().find(|e| e["id"] == "events/fabric-event-register").unwrap();
        assert_eq!(entry["horizon"]["to"], "Hooks (#[mod_api::horizon_mod])");
        assert_eq!(entry["sunrise"]["to"], "Hooks (#[mod_api::sunrise_mod])");

        // The library page should show the same target-specific notes as check reports.
        for (source, item) in library.entries.iter().zip(list.iter()) {
            let sunrise = source.on(hopper_core::builds::Target::Sunrise);
            let shown = item.get("sunrise").unwrap_or(&item["horizon"]);
            assert_eq!(shown["notes"], hopper_core::builds::Target::Sunrise.words(sunrise.notes), "{}", source.id);
        }
    }

    #[test]
    fn the_not_found_page_has_no_address() {
        let out = layout(NOT_FOUND_PAGE, NOT_FOUND);
        assert!(out.contains("noindex") && !out.contains("canonical") && !out.contains("og:url"));
        assert!(out.contains("site-nav") && !out.contains("<!--"), "the menu and the footer");
        assert!(!SITEMAP_PATHS.contains(&NOT_FOUND));
    }

    #[test]
    fn the_sitemap_lists_every_page() {
        for path in ["", "library", "survey", "docs", "auto-porter", "roadmap"] {
            assert!(SITEMAP_PATHS.contains(&path), "{path}");
        }
    }

    #[test]
    fn security_txt_has_what_rfc_9116_requires() {
        let lines: Vec<&str> = super::SECURITY_TXT.lines().collect();
        assert!(lines.iter().any(|l| l.starts_with("Contact: https://")));
        let expires = lines.iter().filter_map(|l| l.strip_prefix("Expires: ")).collect::<Vec<_>>();
        assert_eq!(expires.len(), 1, "exactly one Expires");
        assert!(expires[0].ends_with('Z') && expires[0].len() == 24, "an RFC 3339 UTC time: {}", expires[0]);
        assert!(lines.iter().any(|l| l == &"Canonical: https://usehopper.dev/.well-known/security.txt"));
    }
}
