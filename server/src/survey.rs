//! The survey page's data, made once at start from the last big survey (`survey/all/survey.json`):
//! the mods closest to portable, and the names that block the most mods. Names the library maps
//! by now are left out, so the list only shows what is still to do.

use hopper_core::library::{Library, Status};
use serde::Deserialize;
use serde_json::{Value, json};

const SURVEY: &str = include_str!("../../survey/all/survey.json");
/// How many mods and names the page lists.
const READY: usize = 300;
const WANTED: usize = 100;

#[derive(Deserialize)]
struct Survey {
    date: String,
    mods: Vec<Mod>,
    verdicts: Value,
    unknown_members: Vec<(String, u32)>,
    unknown_mixins: Vec<(String, u32)>,
    missing_apis: Vec<(String, u32)>,
}

#[derive(Deserialize)]
struct Mod {
    slug: String,
    title: String,
    downloads: u64,
    verdict: String,
    loader: Option<String>,
    unknown: u32,
}

/// Every mod the last big survey checked, for looking one up by name on the survey page.
pub struct Finder {
    date: String,
    /// Each mod with its title and slug in lower case, for matching.
    mods: Vec<(Mod, String)>,
}

/// How many mods one lookup returns, and the longest search it reads.
const FOUND: usize = 20;
const MAX_QUERY: usize = 80;

impl Finder {
    /// Reads the survey once, at start. An unreadable file gives a finder that finds nothing.
    pub fn load() -> Finder {
        let Ok(s) = serde_json::from_str::<Survey>(SURVEY) else {
            return Finder { date: String::new(), mods: Vec::new() };
        };
        let mods = s.mods.into_iter().map(|m| {
            let hay = format!("{} {}", m.title.to_lowercase(), m.slug.to_lowercase());
            (m, hay)
        });
        Finder { date: s.date, mods: mods.collect() }
    }

    /// The mods whose title or slug has every word of `query`: an exact name first, then names
    /// that start with it, then the most downloaded.
    pub fn find(&self, query: &str) -> Value {
        let q: String = query.trim().to_lowercase().chars().take(MAX_QUERY).collect();
        let words: Vec<&str> = q.split_whitespace().collect();
        if words.is_empty() {
            return json!({ "date": self.date, "total": 0, "mods": [] });
        }
        let rank = |m: &Mod| {
            let (title, slug) = (m.title.to_lowercase(), m.slug.to_lowercase());
            if title == q || slug == q {
                0
            } else if title.starts_with(&q) || slug.starts_with(&q) {
                1
            } else {
                2
            }
        };
        let mut found: Vec<&Mod> =
            self.mods.iter().filter(|(_, hay)| words.iter().all(|w| hay.contains(w))).map(|(m, _)| m).collect();
        found.sort_by(|a, b| rank(a).cmp(&rank(b)).then(b.downloads.cmp(&a.downloads)));
        let rows: Vec<Value> = found
            .iter()
            .take(FOUND)
            .map(|m| json!({ "slug": m.slug, "title": m.title, "downloads": m.downloads, "verdict": m.verdict, "loader": m.loader, "unknown": m.unknown }))
            .collect();
        json!({ "date": self.date, "total": found.len(), "mods": rows })
    }
}

/// Whether the library maps `name` (`Class` or `Class#member`) by now.
fn known(library: &Library, name: &str) -> bool {
    match name.split_once('#') {
        Some((class, member)) => !library.find(class, Some(member)).is_empty(),
        None => library.entries.iter().any(|e| e.keys().any(|(c, m)| c == name && m.is_none())),
    }
}

/// The page's JSON, or an empty object when the file can't be read.
pub fn page_data(library: &Library) -> Vec<u8> {
    let Ok(s) = serde_json::from_str::<Survey>(SURVEY) else {
        return b"{}".to_vec();
    };
    let row =
        |m: &Mod| json!({ "slug": m.slug, "title": m.title, "downloads": m.downloads, "loader": m.loader, "unknown": m.unknown });
    let mut easy: Vec<&Mod> = s.mods.iter().filter(|m| m.verdict == "easy").collect();
    easy.sort_by_key(|m| std::cmp::Reverse(m.downloads));
    // Partial mods with the fewest names Hopper doesn't know first, then the most downloaded.
    let mut partial: Vec<&Mod> = s.mods.iter().filter(|m| m.verdict == "partial").collect();
    partial.sort_by(|a, b| a.unknown.cmp(&b.unknown).then(b.downloads.cmp(&a.downloads)));
    let wanted = |list: &[(String, u32)]| -> Vec<Value> {
        list.iter().filter(|(name, _)| !known(library, name)).take(WANTED).map(|(name, mods)| json!([name, mods])).collect()
    };
    // An entry can get a Horizon API (and move) after the survey ran.
    let still_missing = |id: &str| library.entries.iter().any(|e| e.id == id && e.info.status == Status::Missing);
    let missing: Vec<&(String, u32)> = s.missing_apis.iter().filter(|(id, _)| still_missing(id)).take(WANTED).collect();
    let out = json!({
        "date": s.date,
        "verdicts": s.verdicts,
        "easy": easy.iter().take(READY).map(|m| row(m)).collect::<Vec<_>>(),
        "partial": partial.iter().take(READY).map(|m| row(m)).collect::<Vec<_>>(),
        "members": wanted(&s.unknown_members),
        "mixins": wanted(&s.unknown_mixins),
        "missing": missing,
    });
    serde_json::to_vec(&out).unwrap_or_default()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn any_surveyed_mod_can_be_found() {
        let finder = Finder::load();
        assert!(finder.mods.len() > 15_000);
        // An exact name comes first, even when a more downloaded mod has the word too.
        let found = finder.find("Sodium");
        assert_eq!(found["mods"][0]["slug"], "sodium");
        // Every word has to match, in any order and case.
        let found = finder.find("mining NO cooldown");
        assert!(found["mods"].as_array().unwrap().iter().any(|m| m["slug"] == "no-mining-cooldown"));
        assert!(found["mods"].as_array().unwrap().len() <= FOUND);
        assert_eq!(finder.find("   ")["total"], 0);
        assert_eq!(finder.find("zzqq-no-such-mod")["total"], 0);
    }

    #[test]
    fn the_survey_reads_and_mapped_names_are_left_out() {
        let dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../library");
        let library = Library::load(&dir).unwrap();
        let data: Value = serde_json::from_slice(&page_data(&library)).unwrap();
        assert!(data["easy"].as_array().is_some_and(|l| !l.is_empty()));
        for list in ["members", "mixins"] {
            for item in data[list].as_array().unwrap() {
                assert!(!known(&library, item[0].as_str().unwrap()), "{item}");
            }
        }
        let missing = data["missing"].as_array().unwrap();
        assert!(!missing.is_empty());
        for item in missing {
            let entry = library.entries.iter().find(|e| item[0] == e.id.as_str());
            assert!(entry.is_some_and(|e| e.info.status == Status::Missing), "{item}");
        }
        // Mapped since the survey, so no longer wanted.
        assert!(!data["members"].as_array().unwrap().iter().any(|i| i[0] == "net.minecraft.world.item.Item$Properties#<init>"));
    }
}
