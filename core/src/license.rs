//! Can a mod be ported? Decided from its license's SPDX id, before anything is downloaded.

use serde::Serialize;

#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Verdict {
    /// An open license that allows copying and changing, with credit.
    Ok,
    /// Copyleft: a port that reuses the mod's code must keep the same license.
    Careful,
    /// All rights reserved, custom, or unknown: Hopper doesn't port it.
    Stop,
}

#[derive(Clone, Debug, Serialize)]
pub struct LicenseCheck {
    pub id: String,
    pub verdict: Verdict,
    pub reason: String,
    /// A custom or unknown license that may still allow a private port, for the person's own
    /// use: they read the license and decide. Never for all rights reserved, no license, or
    /// licenses that forbid changes or commercial use.
    #[serde(skip_serializing_if = "std::ops::Not::not")]
    pub private: bool,
}

const PERMISSIVE: &[&str] = &[
    "MIT",
    "MIT-0",
    "Apache-2.0",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "ISC",
    "Zlib",
    "Unlicense",
    "CC0-1.0",
    "0BSD",
    "BSL-1.0",
    "CC-BY-4.0",
    "CC-BY-3.0",
    "WTFPL",
];

/// Copyleft families, matched by prefix (`GPL-3.0-only`, `LGPL-2.1-or-later`...).
const COPYLEFT: &[&str] = &["GPL-", "LGPL-", "AGPL-", "MPL-", "EUPL-", "OSL-", "CC-BY-SA-", "EPL-"];

/// A license's words in lower case, however someone wrote it: `cc-by-nc-4.0` is cc, by, nc, 4, 0.
/// Words of any alphabet: one Hopper can't read has to stay a word it doesn't know.
fn words(text: &str) -> Vec<String> {
    text.split(|c: char| !c.is_alphanumeric()).filter(|w| !w.is_empty()).map(str::to_lowercase).collect()
}

/// `ARR`, `LicenseRef-All-Rights-Reserved`, `All rights reserved`.
fn reserved(words: &[String]) -> bool {
    words.iter().any(|w| w == "arr") || words.windows(3).any(|w| w == ["all", "rights", "reserved"])
}

/// `CC-BY-NC-4.0`, `cc by-nd 4.0`. Whole words: "and" isn't "nd".
fn restricted(words: &[String]) -> bool {
    words.iter().any(|w| w == "nc" || w == "nd")
}

/// Licenses with versions that authors often leave out: `GPL` in a jar fits `GPL-3.0-only`. The
/// copyleft ones start at `gpl`.
const VERSIONED: &[&str] = &["cc0", "apache", "bsd", "gpl", "lgpl", "agpl", "mpl", "eupl", "osl", "epl"];

/// What a license is called, however it is written: `Apache License, Version 2.0` and `Apache-2.0`
/// are both apache, 2. `only` and `or later` aren't part of it (see [`later`]).
fn name(text: &str) -> Vec<String> {
    let mut text = text.to_ascii_lowercase();
    for (long, short) in [
        ("lesser general public license", "lgpl"),
        ("affero general public license", "agpl"),
        ("general public license", "gpl"),
        ("mozilla public license", "mpl"),
    ] {
        text = text.replace(long, short);
    }
    let mut name: Vec<String> = Vec::new();
    for word in words(&text) {
        // `lgplv3` is lgpl, 3.
        let letters = word.trim_end_matches(|c: char| c.is_ascii_digit());
        let (letters, digits) = match letters.strip_suffix('v').unwrap_or(letters) {
            family if VERSIONED.contains(&family) => (family, &word[letters.len()..]),
            _ => (word.as_str(), ""),
        };
        for part in [letters, digits] {
            let after_number = name.last().is_some_and(|w| w.bytes().all(|b| b.is_ascii_digit()));
            let dropped = matches!(part, "" | "the" | "license" | "licence" | "version" | "v" | "gnu" | "only" | "or" | "later")
                || (part == "0" && after_number);
            if !dropped {
                name.push(part.trim_start_matches('v').to_string());
            }
        }
    }
    name
}

/// Whether a license says later versions count too; None when it doesn't say.
fn later(text: &str) -> Option<bool> {
    let words = words(text);
    let says = |word: &str| words.iter().any(|w| w == word);
    if says("later") || text.trim_end().ends_with('+') { Some(true) } else { says("only").then_some(false) }
}

/// Whether `stated`, in its author's words, is the license `typed`.
fn same(stated: &str, typed: &str) -> bool {
    let (s, t) = (name(stated), name(typed));
    let no_version = s.len() == 1 && VERSIONED.contains(&s[0].as_str()) && t.first() == s.first();
    let versions = !matches!((later(stated), later(typed)), (Some(a), Some(b)) if a != b);
    !s.is_empty() && (s == t || no_version) && versions
}

/// `stated` without a last `(see LICENSE)`, which adds no terms: it only says where the text is. Any
/// other word in the brackets can be one, so then they stay.
fn without_pointer(stated: &str) -> &str {
    const POINTER: &[&str] = &["see", "the", "in", "file", "license", "licence", "txt", "md"];
    match stated.trim_end().strip_suffix(')').and_then(|s| s.rsplit_once('(')) {
        Some((name, inside)) if !name.trim().is_empty() && words(inside).iter().all(|w| POINTER.contains(&w.as_str())) => {
            name.trim_end()
        }
        _ => stated,
    }
}

/// The licenses in what a jar states: Fabric lists several with commas, SPDX with `OR` and `AND`.
fn parts(stated: &str) -> Vec<&str> {
    stated
        .split([',', '/', '(', ')'])
        .flat_map(|s| s.split(" OR "))
        .flat_map(|s| s.split(" AND "))
        .map(str::trim)
        .filter(|s| !s.is_empty())
        .collect()
}

/// Whether Hopper ports a mod under `stated`, in its author's words.
fn portable(stated: &str) -> bool {
    let name = name(stated);
    let words: Vec<&str> = name.iter().map(String::as_str).collect();
    // A name and its version, with nothing after them: more words can be more terms.
    let version = match words.as_slice() {
        ["cc", "by", "sa", version @ ..] => version,
        [family, version @ ..] if VERSIONED[3..].contains(family) => version,
        _ => return PERMISSIVE.iter().any(|p| same(stated, p)),
    };
    version.iter().all(|v| v.bytes().all(|b| b.is_ascii_digit()))
}

/// Why a jar that states the license `stated` can't be ported as `typed`, the license someone gave
/// for it; None when they agree, or the jar states none. Only for being stricter: what a jar states
/// never allows anything `typed` doesn't.
pub fn conflict(stated: &str, typed: &str) -> Option<String> {
    if stated.trim().is_empty() {
        return None;
    }
    let all = words(stated);
    let refused = || Some(format!("its license is \"{stated}\", so Hopper doesn't port it, whatever --license says"));
    if reserved(&all) || restricted(&all) || all.iter().any(|w| w == "proprietary") {
        return refused();
    }
    let short = without_pointer(stated);
    // A private port of a license Hopper doesn't know: the person read it, and nothing is copied.
    if check(typed).private || same(short, typed) {
        return None;
    }
    let parts = parts(short);
    // Without any words (`?`), it is a license Hopper doesn't know.
    if all.is_empty() || (!portable(short) && !parts.iter().all(|p| portable(p))) {
        return refused();
    }
    // Of several licenses, `typed` is one, and the others ask for no more than credit.
    let one = parts.iter().any(|p| same(p, typed));
    if one && parts.iter().all(|p| same(p, typed) || PERMISSIVE.iter().any(|known| same(p, known))) {
        return None;
    }
    Some(format!("its license is \"{stated}\", not {typed}: give the license the jar states"))
}

pub fn check(spdx: &str) -> LicenseCheck {
    let id = spdx.trim().to_string();
    // For a local jar someone types it, so it isn't always written the SPDX way.
    let words = words(&id);
    let mut private = false;
    let (verdict, reason) = if PERMISSIVE.iter().any(|p| p.eq_ignore_ascii_case(&id)) {
        (Verdict::Ok, "An open license: a port may copy and change the mod, crediting it.".to_string())
    } else if COPYLEFT.iter().any(|p| id.to_ascii_uppercase().starts_with(&p.to_ascii_uppercase())) {
        (
            Verdict::Careful,
            "A copyleft license: a port that reuses the mod's code must keep this license and credit the mod.".to_string(),
        )
    } else if id.contains("NC") || id.contains("ND") || restricted(&words) {
        (
            Verdict::Stop,
            "This license forbids commercial use or changes, so a port isn't allowed without asking the author.".to_string(),
        )
    } else {
        let (none, reserved) = (id.is_empty() || words == ["none"], reserved(&words));
        let what = match id.as_str() {
            _ if none => "This mod has no license".to_string(),
            _ if reserved => "This mod is all rights reserved".to_string(),
            s if s.starts_with("LicenseRef-") => "This mod has a custom license".to_string(),
            s => format!("Hopper doesn't know the license {s}"),
        };
        private = !none && !reserved;
        let mut reason = format!(
            "{what}, so it can't be ported. You can still write your own mod with the same idea from scratch, without its code or assets, and credit it as \"inspired by\"."
        );
        if private {
            reason +=
                " If its license allows it, you can also make a private port, for your own use only: read the license first.";
        }
        (Verdict::Stop, reason)
    };
    LicenseCheck { id, verdict, reason, private }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn sorts_licenses() {
        assert_eq!(check("MIT").verdict, Verdict::Ok);
        assert_eq!(check("Apache-2.0").verdict, Verdict::Ok);
        assert_eq!(check("LGPL-3.0-only").verdict, Verdict::Careful);
        assert_eq!(check("MPL-2.0").verdict, Verdict::Careful);
        assert_eq!(check("LicenseRef-All-Rights-Reserved").verdict, Verdict::Stop);
        assert_eq!(check("LicenseRef-Custom").verdict, Verdict::Stop);
        assert!(check("LicenseRef-Custom").private);
        assert!(check("Some-Odd-License").private);
        assert!(!check("LicenseRef-All-Rights-Reserved").private);
        assert!(!check("").private);
        assert!(!check("CC-BY-NC-4.0").private);
        assert!(!check("MIT").private);
        assert_eq!(check("CC-BY-NC-SA-4.0").verdict, Verdict::Stop);
        assert_eq!(check("").verdict, Verdict::Stop);
    }

    #[test]
    fn a_closed_license_is_closed_however_it_is_typed() {
        for typed in [
            "arr",
            "All Rights Reserved",
            "all-rights-reserved",
            "licenseref-all-rights-reserved",
            "LicenseRef-ARR",
            "cc-by-nc-4.0",
            "CC BY-ND 4.0",
            "none",
            "None",
        ] {
            let c = check(typed);
            assert!(c.verdict == Verdict::Stop && !c.private, "{typed}");
        }
        // Whole words: a custom license isn't closed for the "nd" in "and".
        assert!(check("LicenseRef-Free-and-Open").private && check("LicenseRef-Since-2020").private);
    }

    #[test]
    fn a_jar_and_a_typed_license_that_agree() {
        for (stated, typed) in [
            ("", "MIT"),
            ("MIT", "MIT"),
            (" ", "MIT"),
            ("The MIT License", "mit"),
            ("MIT (see LICENSE)", "MIT"),
            ("GNU LGPLv3", "LGPL-3.0-only"),
            ("Apache License, Version 2.0", "Apache-2.0"),
            ("Apache 2", "Apache-2.0"),
            ("BSD 3-Clause", "BSD-3-Clause"),
            ("LGPLv3", "LGPL-3.0-only"),
            ("GNU LGPL 3.0", "LGPL-3.0-or-later"),
            ("GNU Lesser General Public License v3.0", "LGPL-3.0-only"),
            ("GPL-3.0+", "GPL-3.0-or-later"),
            ("GPL", "GPL-3.0-only"),
            ("CC0-1.0", "CC0-1.0"),
            ("CC0", "CC0-1.0"),
            ("MIT License (see LICENSE)", "MIT"),
            ("GPL-3.0-only (see the LICENSE.txt file)", "GPL-3.0-only"),
            ("MIT, CC0-1.0", "MIT"),
            ("GPL-3.0-only, MIT", "GPL-3.0-only"),
            ("MIT OR Apache-2.0", "Apache-2.0"),
            // A private port copies nothing, and the person read the license.
            ("Custom, see the website", "LicenseRef-Custom"),
        ] {
            assert_eq!(conflict(stated, typed), None, "{stated} as {typed}");
        }
    }

    #[test]
    fn a_jar_and_a_typed_license_that_disagree() {
        for stated in [
            "All Rights Reserved.",
            "CC BY-NC-SA 4.0",
            "Proprietary",
            "PolyForm-Shield-1.0.0",
            "Custom - do not redistribute",
            "MIT, Proprietary",
            "MIT with additional terms",
            "GPL-3.0-only AND LicenseRef-Extra",
            "see LICENSE",
            "(see LICENSE)",
            "MIT (see LICENSE for more terms)",
            "Proprietary (see LICENSE)",
            // Other alphabets are words too.
            "版权所有",
            "Все права защищены",
            "ＡＲＲ",
            "MIT 禁止转载",
            "MIT（禁止转载）",
            "MIT, 版权所有",
            "MIT (版权所有)",
            // No words at all, which isn't the same as no license.
            "?",
            "-",
            ",",
        ] {
            assert!(conflict(stated, "MIT").is_some_and(|why| why.contains("whatever --license says")), "{stated}");
        }
        for (stated, typed) in [
            ("GPL-3.0-only", "MIT"),
            ("MIT, GPL-3.0-only", "MIT"),
            ("MIT", "GPL-3.0-only"),
            ("MIT", "MIT-0"),
            ("CC0", "MIT"),
            ("GPL-3.0-only (see LICENSE)", "MIT"),
            ("GPL-2.0-only", "GPL-3.0-only"),
            ("GPL-3.0-only", "GPL-3.0-or-later"),
            ("LGPL-3.0-only", "GPL-3.0-only"),
            ("BSD-2-Clause", "BSD-3-Clause"),
            ("CC-BY-4.0", "CC-BY-SA-4.0"),
        ] {
            assert!(conflict(stated, typed).is_some_and(|why| why.contains("give the license")), "{stated} as {typed}");
        }
        // Never for a private port either.
        assert!(conflict("Proprietary", "LicenseRef-Custom").is_some() && conflict("ARR", "LicenseRef-Custom").is_some());
    }
}
