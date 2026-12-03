//! The survey page's data, made once at start from the last big survey (`survey/all/survey.json`):
//! the mods closest to portable, and the names that block the most mods. Names the library maps
//! by now are left out, so the list only shows what is still to do.

use hopper_core::library::Library;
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
    easy.sort_by(|a, b| b.downloads.cmp(&a.downloads));
    // Partial mods with the fewest names Hopper doesn't know first, then the most downloaded.
    let mut partial: Vec<&Mod> = s.mods.iter().filter(|m| m.verdict == "partial").collect();
    partial.sort_by(|a, b| a.unknown.cmp(&b.unknown).then(b.downloads.cmp(&a.downloads)));
    let wanted = |list: &[(String, u32)]| -> Vec<Value> {
        list.iter().filter(|(name, _)| !known(library, name)).take(WANTED).map(|(name, mods)| json!([name, mods])).collect()
    };
    let out = json!({
        "date": s.date,
        "verdicts": s.verdicts,
        "easy": easy.iter().take(READY).map(|m| row(m)).collect::<Vec<_>>(),
        "partial": partial.iter().take(READY).map(|m| row(m)).collect::<Vec<_>>(),
        "members": wanted(&s.unknown_members),
        "mixins": wanted(&s.unknown_mixins),
        "missing": s.missing_apis.iter().take(WANTED).map(|(id, mods)| json!([id, mods])).collect::<Vec<_>>(),
    });
    serde_json::to_vec(&out).unwrap_or_default()
}

#[cfg(test)]
mod tests {
    use super::*;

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
        // Mapped since the survey, so no longer wanted.
        assert!(!data["members"].as_array().unwrap().iter().any(|i| i[0] == "net.minecraft.world.item.Item$Properties#<init>"));
    }
}
