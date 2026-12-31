//! The game builds a starter project can target, per target game: Horizon's
//! (`data/builds.toml`, written by `scripts/update_builds.py`) and Sunrise's
//! (`data/sunrise/builds.toml`, written by `scripts/update_sunrise.py`). A mod API only grows,
//! so each build is the newest one minus what it `lacks`: the hooks, functions and types Hopper
//! writes that came later, or that the target doesn't have.

use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;
use std::sync::OnceLock;

const HORIZON_BUILDS: &str = include_str!("../data/builds.toml");
const HORIZON_HOOKS: &str = include_str!("../data/hooks.txt");
const HORIZON_CLIENT_HOOKS: &str = include_str!("../data/client_hooks.txt");
const SUNRISE_BUILDS: &str = include_str!("../data/sunrise/builds.toml");
const SUNRISE_HOOKS: &str = include_str!("../data/sunrise/hooks.txt");
const SUNRISE_CLIENT_HOOKS: &str = include_str!("../data/sunrise/client_hooks.txt");

/// The game a starter project is for. Sunrise is a fork of Horizon with the same kind of mod
/// API; its own crate, manifest and tool.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "lowercase")]
pub enum Target {
    #[default]
    Horizon,
    Sunrise,
}

impl Target {
    pub const ALL: [Target; 2] = [Target::Horizon, Target::Sunrise];

    /// As people write it: `Horizon`, `Sunrise`.
    pub fn name(self) -> &'static str {
        match self {
            Target::Horizon => "Horizon",
            Target::Sunrise => "Sunrise",
        }
    }

    /// `horizon` or `sunrise` (any case); empty is Horizon.
    pub fn parse(s: &str) -> Option<Target> {
        match s.trim().to_ascii_lowercase().as_str() {
            "" | "horizon" => Some(Target::Horizon),
            "sunrise" => Some(Target::Sunrise),
            _ => None,
        }
    }

    /// Lower case, for files and URLs: `horizon`, `sunrise`.
    pub fn id(self) -> &'static str {
        match self {
            Target::Horizon => "horizon",
            Target::Sunrise => "sunrise",
        }
    }

    /// Library text (written for Horizon) as it reads for the target: Sunrise's macro and name.
    /// Entries where Sunrise differs have their own `[sunrise]` note; the others say the same of
    /// both games (checked against Sunrise's mod API), so only the name changes.
    pub fn words(self, text: &str) -> String {
        match self {
            Target::Horizon => text.to_string(),
            Target::Sunrise => {
                let text = text.replace("#[mod_api::horizon_mod]", "#[mod_api::sunrise_mod]");
                // The whole word only: "Horizontal" stays as it is.
                let in_word = |c: char| c.is_alphanumeric() || c == '_';
                let mut out = String::with_capacity(text.len());
                let mut from = 0;
                for (at, name) in text.match_indices("Horizon") {
                    let end = at + name.len();
                    if !text[..at].ends_with(in_word) && !text[end..].starts_with(in_word) {
                        out.push_str(&text[from..at]);
                        out.push_str("Sunrise");
                        from = end;
                    }
                }
                out + &text[from..]
            }
        }
    }

    /// The hook signatures of the target's newest build: name → `fn name(&self, ...)`.
    pub fn hooks(self) -> &'static [(String, String)] {
        static HORIZON: OnceLock<Vec<(String, String)>> = OnceLock::new();
        static SUNRISE: OnceLock<Vec<(String, String)>> = OnceLock::new();
        let (cell, text) = match self {
            Target::Horizon => (&HORIZON, HORIZON_HOOKS),
            Target::Sunrise => (&SUNRISE, SUNRISE_HOOKS),
        };
        cell.get_or_init(|| {
            text.lines()
                .filter(|l| !l.starts_with('#'))
                .filter_map(|l| l.split_once('\t'))
                .map(|(n, s)| (n.to_string(), s.split('\t').next().unwrap_or(s).to_string()))
                .collect()
        })
    }

    /// Whether a hook with this signature is the client's: it is given a `ClientHost`, or it is one of
    /// those the SDK's source puts on the client without one (`create_skull_models`).
    pub fn client_hook(self, name: &str, sig: &str) -> bool {
        let others = match self {
            Target::Horizon => HORIZON_CLIENT_HOOKS,
            Target::Sunrise => SUNRISE_CLIENT_HOOKS,
        };
        sig.contains("ClientHost") || others.lines().any(|l| l == name)
    }

    /// The part each hook that isn't in the `Hooks` trait is a method of: `use_item_on` → `BlockPart`,
    /// the code of one block. The mod writes it in an `impl` of its own.
    pub fn parts(self) -> &'static BTreeMap<&'static str, &'static str> {
        static HORIZON: OnceLock<BTreeMap<&str, &str>> = OnceLock::new();
        static SUNRISE: OnceLock<BTreeMap<&str, &str>> = OnceLock::new();
        let (cell, text) = match self {
            Target::Horizon => (&HORIZON, HORIZON_HOOKS),
            Target::Sunrise => (&SUNRISE, SUNRISE_HOOKS),
        };
        cell.get_or_init(|| {
            text.lines()
                .filter(|l| !l.starts_with('#'))
                .filter_map(|l| {
                    let mut columns = l.split('\t');
                    Some((columns.next()?, columns.nth(1)?))
                })
                .collect()
        })
    }
}

#[derive(Clone, Debug, Deserialize, Serialize)]
pub struct Build {
    /// The game's commit, as the manifest pins it (`horizon = ...` or `sunrise = ...`).
    #[serde(alias = "horizon", alias = "sunrise")]
    pub commit: String,
    /// Which game it is a build of.
    #[serde(skip_deserializing, default)]
    pub target: Target,
    /// When it was built (YYYY-MM-DD).
    pub date: String,
    pub game: String,
    pub mixins: String,
    #[serde(default)]
    pub lacks: Vec<String>,
    /// The hooks this build has with another signature than the newest one, and that signature.
    #[serde(default, skip_serializing)]
    pub was: BTreeMap<String, String>,
}

impl Build {
    /// The short commit: `f1bb66f`.
    pub fn short(&self) -> &str {
        &self.commit[..self.commit.len().min(7)]
    }

    /// "Nov 22 (f1bb66f)".
    pub fn label(&self) -> String {
        const MONTHS: [&str; 12] = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
        let mut parts = self.date.split('-').skip(1);
        let month = parts.next().and_then(|m| m.parse::<usize>().ok()).and_then(|m| MONTHS.get(m.wrapping_sub(1)));
        let day = parts.next().and_then(|d| d.parse::<u32>().ok());
        match (month, day) {
            (Some(m), Some(d)) => format!("{m} {d} ({})", self.short()),
            _ => self.short().to_string(),
        }
    }

    /// Whether a mod file for the Minecraft versions `games` is for this build's: the same one, or
    /// another update of it (`26.4` and `26.4.1`). True when the file's versions aren't known.
    pub fn fits(&self, games: &[String]) -> bool {
        let drop = |g: &str| g.splitn(3, '.').take(2).map(str::to_string).collect::<Vec<_>>();
        games.is_empty() || games.iter().any(|g| drop(g) == drop(&self.game))
    }

    /// Whether this build has the hook or host function `name`.
    pub fn has(&self, name: &str) -> bool {
        !self.lacks.iter().any(|l| l == name)
    }
}

#[derive(Deserialize)]
struct File {
    build: Vec<Build>,
}

fn load(text: &str, target: Target) -> Vec<Build> {
    let mut builds = toml::from_str::<File>(text).map(|f| f.build).unwrap_or_default();
    builds.iter_mut().for_each(|b| b.target = target);
    builds
}

/// Every build of `target`, oldest first.
pub fn all(target: Target) -> &'static [Build] {
    static HORIZON: OnceLock<Vec<Build>> = OnceLock::new();
    static SUNRISE: OnceLock<Vec<Build>> = OnceLock::new();
    match target {
        Target::Horizon => HORIZON.get_or_init(|| load(HORIZON_BUILDS, target)),
        Target::Sunrise => SUNRISE.get_or_init(|| load(SUNRISE_BUILDS, target)),
    }
}

pub fn newest(target: Target) -> &'static Build {
    all(target).last().expect("each target's builds.toml lists at least one build")
}

/// The newest build of `target` for one of the Minecraft versions `games`, those of a mod's file;
/// the newest of all when there is none (see [`Build::fits`]).
pub fn newest_for(target: Target, games: &[String]) -> &'static Build {
    all(target).iter().rev().find(|b| b.fits(games)).unwrap_or_else(|| newest(target))
}

/// The build of `target` a commit names (7 or more characters of it); empty or `newest` is the newest.
pub fn find(target: Target, name: &str) -> Option<&'static Build> {
    let name = name.trim().to_ascii_lowercase();
    if name.is_empty() || name == "newest" {
        return Some(newest(target));
    }
    if name.len() < 7 {
        return None;
    }
    all(target).iter().find(|b| b.commit.starts_with(&name))
}

/// The oldest build of `target` that has every one of `names`.
pub fn oldest_with<'a>(target: Target, names: impl IntoIterator<Item = &'a str> + Clone) -> &'static Build {
    all(target).iter().find(|b| names.clone().into_iter().all(|n| b.has(n))).unwrap_or_else(|| newest(target))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn client_hooks_without_a_client_host_are_real_hooks() {
        for (target, text) in [(Target::Horizon, HORIZON_CLIENT_HOOKS), (Target::Sunrise, SUNRISE_CLIENT_HOOKS)] {
            let names: Vec<&str> = text.lines().filter(|l| !l.starts_with('#')).collect();
            assert!(names.contains(&"create_skull_models"), "{}", target.name());
            for name in names {
                assert!(target.hooks().iter().any(|(h, _)| h == name), "{name} on {}", target.name());
            }
        }
        assert!(!Target::Horizon.client_hook("server_tick", "fn server_tick(&self, host: &mut dyn ServerHost)"));
    }

    #[test]
    fn sunrise_words_change_only_the_name() {
        let text = "Horizon's #[mod_api::horizon_mod] on Horizon: Horizontal, HORIZONTAL and horizon stay.";
        assert_eq!(Target::Horizon.words(text), text);
        assert_eq!(
            Target::Sunrise.words(text),
            "Sunrise's #[mod_api::sunrise_mod] on Sunrise: Horizontal, HORIZONTAL and horizon stay."
        );
    }

    #[test]
    fn reads_the_builds() {
        let newest = newest(Target::Horizon);
        assert!(newest.lacks.is_empty(), "Horizon's newest build lacks nothing");
        let sdk = include_str!("../data/sdk.toml");
        assert!(sdk.contains(&newest.commit), "data/sdk.toml pins the newest build");
        assert_eq!(find(Target::Horizon, "").map(|b| &b.commit), Some(&newest.commit));
        assert_eq!(find(Target::Horizon, newest.short()).map(|b| &b.commit), Some(&newest.commit));
        assert!(find(Target::Horizon, "abc").is_none());
        for t in Target::ALL {
            assert!(all(t).windows(2).all(|w| w[0].date <= w[1].date));
            assert!(all(t).iter().all(|b| b.target == t && b.commit.len() == 40));
            assert!(!t.hooks().is_empty(), "{} has hook signatures", t.name());
        }
    }

    #[test]
    fn the_build_for_a_mods_minecraft_version() {
        let game = |t, games: &[&str]| newest_for(t, &games.iter().map(|g| g.to_string()).collect::<Vec<_>>());
        let h = Target::Horizon;
        // The newest one that plays it, not the newest of all.
        let old = game(h, &["26.2", "26.3"]);
        assert_eq!(old.game, "26.3");
        assert!(all(h).iter().all(|b| b.game != "26.3" || b.date <= old.date));
        assert_eq!(game(h, &["26.3", "26.4.1"]).commit, newest(h).commit);
        assert_eq!(game(h, &["26.4"]).commit, newest(h).commit, "26.4.1 is an update of 26.4");
        // None plays it, or the versions aren't known: the newest.
        assert_eq!(game(h, &["26.1"]).commit, newest(h).commit);
        assert_eq!(game(h, &[]).commit, newest(h).commit);
        assert!(!newest(h).fits(&["26.1".into()]) && newest(h).fits(&[]));
        assert!(!newest(h).fits(&["26.40".into()]), "26.40 isn't 26.4");
        assert_eq!(game(Target::Sunrise, &["26.4.1"]).commit, newest(Target::Sunrise).commit);
    }

    #[test]
    fn sunrise_is_a_target() {
        let s = newest(Target::Sunrise);
        assert_eq!(s.game, "26.3");
        // What Hopper writes for Horizon and Sunrise doesn't have: commented out in a Sunrise project.
        assert!(!s.has("command") && !s.has("consume_click"));
        assert!(s.has("client_tick_post") && s.has("render_gui_post"));
        assert!(Target::Sunrise.hooks().iter().any(|(n, _)| n == "client_tick_post"));
        assert_eq!(Target::parse("Sunrise"), Some(Target::Sunrise));
        assert_eq!(Target::parse(""), Some(Target::Horizon));
        assert_eq!(Target::parse("forge"), None);
    }

    #[test]
    fn a_newer_build_lacks_nothing_an_older_one_has() {
        for w in all(Target::Horizon).windows(2) {
            let regressed: Vec<&String> = w[1].lacks.iter().filter(|n| !w[0].lacks.contains(n)).collect();
            assert!(regressed.is_empty(), "{} lacks {regressed:?}, which the older {} has", w[1].label(), w[0].label());
        }
    }

    #[test]
    fn hooks_named_like_other_methods_are_new_in_the_build_that_declares_them() {
        // `map_color` and `mirror` are also plain methods of Horizon's types, so older builds
        // looked as if they had the hooks.
        for name in ["map_color", "mirror"] {
            assert!(!find(Target::Horizon, "7ec3f5b").unwrap().has(name), "{name} came after 7ec3f5b");
            assert!(newest(Target::Horizon).has(name));
        }
    }

    #[test]
    fn labels() {
        let b = Build {
            commit: "f1bb66f353".into(),
            target: Target::Horizon,
            date: "2026-11-22".into(),
            game: "26.3".into(),
            mixins: String::new(),
            lacks: vec![],
            was: BTreeMap::new(),
        };
        assert_eq!(b.label(), "Nov 22 (f1bb66f)");
    }

    #[test]
    fn sunrise_lacks_the_horizon_hooks_it_has_no_signature_for() {
        let sunrise = newest(Target::Sunrise);
        let own: Vec<&str> = Target::Sunrise.hooks().iter().map(|(n, _)| n.as_str()).collect();
        let unlisted: Vec<&str> =
            Target::Horizon.hooks().iter().map(|(n, _)| n.as_str()).filter(|n| !own.contains(n) && sunrise.has(n)).collect();
        assert!(unlisted.is_empty(), "Sunrise's `lacks` misses Horizon hooks it doesn't have: {unlisted:?}");
        let listed: Vec<&str> = own.iter().copied().filter(|n| !sunrise.has(n)).collect();
        assert!(listed.is_empty(), "Sunrise's `lacks` lists hooks its own SDK has: {listed:?}");
    }
}
