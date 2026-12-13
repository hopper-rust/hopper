//! The roadmap page, made from `ROADMAP.md` when the server starts, so the file stays the one
//! place to edit. Reads only what that file uses: `##` sections, `### N. Step` steps,
//! paragraphs, `-` lists with `[x]` / `[ ]` boxes, and `**bold**`, `*italic*`, `` `code` `` and
//! `[links](https://...)` inside text. All text is escaped.

use std::fmt::Write;

struct Item {
    /// `Some(true)` for `[x]`, `Some(false)` for `[ ]`, `None` for a plain item.
    checked: Option<bool>,
    text: String,
}

enum Block {
    Text(String),
    List(Vec<Item>),
}

struct Step {
    title: String,
    id: String,
    blocks: Vec<Block>,
}

struct Section {
    title: String,
    id: String,
    blocks: Vec<Block>,
    steps: Vec<Step>,
}

struct Roadmap {
    intro: Vec<Block>,
    sections: Vec<Section>,
}

/// `All the time` → `all-the-time`.
fn slug(s: &str) -> String {
    let mut out = String::new();
    for c in s.chars() {
        if c.is_ascii_alphanumeric() {
            out.push(c.to_ascii_lowercase());
        } else if !out.ends_with('-') && !out.is_empty() {
            out.push('-');
        }
    }
    out.trim_end_matches('-').to_string()
}

fn push_line(blocks: &mut Vec<Block>, line: &str) {
    let line = line.trim();
    if let Some(rest) = line.strip_prefix("- ") {
        let (checked, text) = match rest.get(..4) {
            Some("[x] " | "[X] ") => (Some(true), &rest[4..]),
            Some("[ ] ") => (Some(false), &rest[4..]),
            _ => (None, rest),
        };
        let item = Item { checked, text: text.to_string() };
        match blocks.last_mut() {
            Some(Block::List(items)) => items.push(item),
            _ => blocks.push(Block::List(vec![item])),
        }
    } else {
        blocks.push(Block::Text(line.to_string()));
    }
}

fn parse(md: &str) -> Roadmap {
    let mut map = Roadmap { intro: Vec::new(), sections: Vec::new() };
    for line in md.lines() {
        let line = line.trim_end();
        if line.trim().is_empty() || line.starts_with("# ") {
            continue;
        }
        if let Some(title) = line.strip_prefix("## ") {
            map.sections.push(Section { title: title.into(), id: slug(title), blocks: Vec::new(), steps: Vec::new() });
        } else if let Some(title) = line.strip_prefix("### ") {
            let Some(section) = map.sections.last_mut() else { continue };
            // `1. NeoForge mods`: the number is the step's place, which the page draws itself.
            let title = title.split_once(". ").filter(|(n, _)| n.chars().all(|c| c.is_ascii_digit())).map_or(title, |(_, t)| t);
            section.steps.push(Step { title: title.into(), id: slug(title), blocks: Vec::new() });
        } else {
            let blocks = match map.sections.last_mut() {
                Some(s) => match s.steps.last_mut() {
                    Some(step) => &mut step.blocks,
                    None => &mut s.blocks,
                },
                None => &mut map.intro,
            };
            push_line(blocks, line);
        }
    }
    map
}

pub(crate) fn escape(s: &str) -> String {
    s.replace('&', "&amp;").replace('<', "&lt;").replace('>', "&gt;").replace('"', "&quot;")
}

/// Text with `**bold**`, `*italic*`, `` `code` `` and `[links](url)`, as escaped HTML.
fn inline(s: &str) -> String {
    let mut out = String::new();
    let mut rest = s;
    let mut bold = false;
    let mut italic = false;
    while let Some(c) = rest.chars().next() {
        if c == '`' {
            if let Some(end) = rest[1..].find('`') {
                let _ = write!(out, "<code>{}</code>", escape(&rest[1..1 + end]));
                rest = &rest[end + 2..];
                continue;
            }
        } else if c == '[' {
            let link = rest.find("](").and_then(|mid| rest[mid..].find(')').map(|end| (mid, mid + end)));
            if let Some((mid, end)) = link {
                let url = &rest[mid + 2..end];
                if url.starts_with("https://") || url.starts_with('/') {
                    let _ = write!(out, "<a href=\"{}\">{}</a>", escape(url), inline(&rest[1..mid]));
                    rest = &rest[end + 1..];
                    continue;
                }
            }
        } else if rest.starts_with("**") {
            out.push_str(if bold { "</strong>" } else { "<strong>" });
            bold = !bold;
            rest = &rest[2..];
            continue;
        } else if c == '*' {
            out.push_str(if italic { "</em>" } else { "<em>" });
            italic = !italic;
            rest = &rest[1..];
            continue;
        }
        out.push_str(&escape(&rest[..c.len_utf8()]));
        rest = &rest[c.len_utf8()..];
    }
    // A marker left open by the file closes at the end of its text.
    if italic {
        out.push_str("</em>");
    }
    if bold {
        out.push_str("</strong>");
    }
    out
}

/// How a section looks, from its title: the five sections `ROADMAP.md` has, and a plain look
/// for any other.
fn kind(id: &str) -> &'static str {
    match id {
        "done" => "done",
        "next" => "next",
        "all-the-time" => "always",
        "maybe-later" => "maybe",
        "not-planned" => "no",
        _ => "other",
    }
}

fn blocks(out: &mut String, blocks: &[Block], kind: &str) {
    for b in blocks {
        match b {
            Block::Text(t) => {
                let _ = writeln!(out, "<p>{}</p>", inline(t));
            }
            Block::List(items) => {
                let _ = writeln!(out, "<ul class=\"rm-list rm-list-{kind}\">");
                for i in items {
                    let state = match i.checked {
                        Some(true) => " class=\"is-done\"",
                        Some(false) => " class=\"is-todo\"",
                        None => "",
                    };
                    let _ = writeln!(
                        out,
                        "<li{state}><span class=\"rm-icon\" aria-hidden=\"true\"></span><span>{}</span></li>",
                        inline(&i.text)
                    );
                }
                out.push_str("</ul>\n");
            }
        }
    }
}

/// How many of a step's boxes are ticked, of how many.
fn progress(step: &Step) -> (usize, usize) {
    let items = step.blocks.iter().filter_map(|b| if let Block::List(i) = b { Some(i) } else { None }).flatten();
    items.filter_map(|i| i.checked).fold((0, 0), |(d, t), c| (d + c as usize, t + 1))
}

fn items(section: &Section) -> usize {
    let listed: usize = section.blocks.iter().map(|b| if let Block::List(i) = b { i.len() } else { 0 }).sum();
    listed + section.steps.len()
}

/// A step's state, as the page shows it: done, being worked on, or waiting its turn.
fn state(done: usize, total: usize, current: bool) -> (&'static str, &'static str) {
    if total > 0 && done == total {
        ("done", "Done")
    } else if current {
        ("now", "Working on it")
    } else {
        ("later", "Up next")
    }
}

/// The page's pieces: the intro, the side menu, the "now" banner and the sections.
pub struct Page {
    pub intro: String,
    pub menu: String,
    pub now: String,
    pub body: String,
}

impl Page {
    /// `roadmap.html` with its pieces filled in.
    pub fn fill(&self, template: &str) -> String {
        template
            .replace("<!--RM-INTRO-->", &self.intro)
            .replace("<!--RM-MENU-->", &self.menu)
            .replace("<!--RM-NOW-->", &self.now)
            .replace("<!--RM-BODY-->", &self.body)
    }
}

pub fn render(md: &str) -> Page {
    let map = parse(md);
    let mut intro = String::new();
    let mut menu = String::new();
    let mut now = String::new();
    let mut body = String::new();
    blocks(&mut intro, &map.intro, "intro");
    for s in &map.sections {
        let k = kind(&s.id);
        let _ = write!(
            menu,
            "<a href=\"#{id}\" class=\"rm-k-{k}\"><span class=\"rm-dot\"></span><span class=\"rm-name\">{t}</span><span class=\"rm-n\">{n}</span></a>",
            id = s.id,
            t = escape(&s.title),
            n = items(s)
        );
        let _ = writeln!(
            body,
            "<section id=\"{id}\" class=\"rm-sec rm-k-{k}\">\n<h2><span class=\"rm-dot\"></span>{t}</h2>",
            id = s.id,
            t = escape(&s.title)
        );
        blocks(&mut body, &s.blocks, k);
        if !s.steps.is_empty() {
            // The first step not finished is the one being worked on.
            let current = s.steps.iter().position(|st| {
                let (d, t) = progress(st);
                t == 0 || d < t
            });
            menu.push_str("<div class=\"rm-sub\">");
            body.push_str("<ol class=\"rm-steps\">\n");
            for (n, st) in s.steps.iter().enumerate() {
                let (done, total) = progress(st);
                let (cls, label) = state(done, total, current == Some(n));
                let pct = if total == 0 { 0 } else { done * 100 / total };
                let _ = write!(menu, "<a href=\"#{}\" class=\"rm-s-{cls}\">{}. {}</a>", st.id, n + 1, escape(&st.title));
                let _ = writeln!(
                    body,
                    "<li id=\"{id}\" class=\"rm-step rm-s-{cls}\">\n<div class=\"rm-num\" aria-hidden=\"true\">{num}</div>\n<div class=\"rm-card\">\n<div class=\"rm-head\"><h3>{t}</h3><span class=\"rm-badge\">{label}</span></div>",
                    id = st.id,
                    num = n + 1,
                    t = escape(&st.title)
                );
                if total > 0 {
                    let _ = writeln!(
                        body,
                        "<div class=\"rm-bar\" role=\"progressbar\" aria-valuemin=\"0\" aria-valuemax=\"{total}\" aria-valuenow=\"{done}\" aria-label=\"{t}: {done} of {total} done\"><span style=\"width:{pct}%\"></span></div><p class=\"rm-pct\">{done} of {total} done</p>",
                        t = escape(&st.title)
                    );
                }
                blocks(&mut body, &st.blocks, "step");
                body.push_str("</div>\n</li>\n");
                if current == Some(n) {
                    let bar = if total > 0 { format!(" · {done} of {total} done") } else { String::new() };
                    let _ = write!(
                        now,
                        "<a class=\"rm-now\" href=\"#{id}\"><span class=\"rm-pulse\" aria-hidden=\"true\"></span><span>Working on now: <strong>{t}</strong>{bar}</span></a>",
                        id = st.id,
                        t = escape(&st.title)
                    );
                }
            }
            body.push_str("</ol>\n");
            menu.push_str("</div>");
        }
        body.push_str("</section>\n");
    }
    Page { intro, menu, now, body }
}

#[cfg(test)]
mod tests {
    use super::*;

    const MD: &str = "# Roadmap\n\nIntro with a [link](https://x.y) and `<code>`.\n\n## Done\n\n- **Library:** 230 *mappings*.\n- Checker.\n\n## Next\n\nIn this order.\n\n### 1. NeoForge mods\n\nWhy.\n\n- [x] read jars,\n- [X] pick files,\n- [ ] convert.\n\n### 2. Sunrise as a second target\n\nLater.\n\n## Not planned\n\n- <script>alert(1)</script>\n";

    #[test]
    fn reads_sections_steps_and_boxes() {
        let map = parse(MD);
        assert_eq!(map.intro.len(), 1);
        let ids: Vec<&str> = map.sections.iter().map(|s| s.id.as_str()).collect();
        assert_eq!(ids, ["done", "next", "not-planned"]);
        assert_eq!(items(&map.sections[0]), 2);
        let next = &map.sections[1];
        assert_eq!((next.steps[0].title.as_str(), next.steps[0].id.as_str()), ("NeoForge mods", "neoforge-mods"));
        assert_eq!(progress(&next.steps[0]), (2, 3));
        assert_eq!(progress(&next.steps[1]), (0, 0));
    }

    #[test]
    fn renders_text_safely() {
        assert_eq!(inline("**Library:** 230 *mappings*."), "<strong>Library:</strong> 230 <em>mappings</em>.");
        assert_eq!(inline("a `<b>` c"), "a <code>&lt;b&gt;</code> c");
        assert_eq!(inline("[Discord](https://d.gg/x)"), "<a href=\"https://d.gg/x\">Discord</a>");
        assert_eq!(inline("[bad](javascript:alert(1))"), "[bad](javascript:alert(1))");
        assert_eq!(inline("**open"), "<strong>open</strong>");
        let page = render(MD);
        assert!(!page.body.contains("<script>") && page.body.contains("&lt;script&gt;"));
        assert!(page.now.contains("NeoForge mods") && page.now.contains("2 of 3 done"));
        assert!(page.body.contains("rm-s-now") && page.body.contains("rm-s-later"));
        assert!(page.menu.contains("href=\"#not-planned\""));
        assert!(page.intro.contains("<a href=\"https://x.y\">link</a>") && !page.body.contains("Intro"));
        let filled = page.fill("<!--RM-INTRO-->|<!--RM-MENU-->|<!--RM-NOW-->|<!--RM-BODY-->");
        assert!(!filled.contains("<!--RM-"));
    }

    #[test]
    fn reads_the_real_roadmap() {
        let page = render(include_str!("../../ROADMAP.md"));
        for id in ["done", "next", "all-the-time", "maybe-later", "not-planned"] {
            assert!(page.menu.contains(&format!("href=\"#{id}\"")), "{id} missing from the menu");
        }
        assert!(!page.now.is_empty(), "no step is being worked on");
    }
}
