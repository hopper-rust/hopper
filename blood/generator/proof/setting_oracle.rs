// Input fixture driver for the original MIT Hopper core::generate implementation.
// This file does not copy the implementation or independently predict the generated
// statements: generate::generate is the actual unchanged Rust oracle.
use hopper_core::{
    builds::{self, Target},
    generate::{self, Converted, Setting, SettingKind, Source},
    library::Library,
};
use serde_json::{Value, json};
use std::{fs, path::Path};

fn project_kind(k: &SettingKind) -> Value {
    match k {
        SettingKind::Toggle(v) => json!({"Toggle": v}),
        SettingKind::Range { min, max, step, default } => json!({"Range":{"min":min,"max":max,"step":step,"default":default}}),
        SettingKind::Choice { options, default } => json!({"Choice":{"options":options,"default":default}}),
    }
}
fn sample(settings: &mut Vec<Setting>, kind: SettingKind, lang: Vec<String>, label: &str) {
    let key = format!("setting_{}", settings.len());
    settings.push(Setting { key: key.clone(), label: label.into(), lang, kind, java: format!("demo.Config.{key}") });
}

fn main() {
    let args: Vec<_> = std::env::args().collect();
    let [_, root, target, build, jar, out] = args.as_slice() else { panic!("usage: oracle ROOT TARGET BUILD JAR OUT") };
    let out = Path::new(out);
    fs::create_dir(out).unwrap();
    let library = Library::load(&Path::new(root).join("library")).unwrap();
    let build = builds::find(Target::parse(target).unwrap(), build).unwrap();
    let mut c = Converted::default();
    sample(&mut c.settings, SettingKind::Toggle(true), vec!["missing".into(), ".alpha".into()], "fallback");
    sample(&mut c.settings, SettingKind::Toggle(false), vec!["actual.key".into(), ".alpha".into()], "fallback");
    sample(&mut c.settings, SettingKind::Toggle(true), vec![".missing".into()], "Fallback \"quoted\" \\ newline\n☀");
    sample(
        &mut c.settings,
        SettingKind::Choice {
            options: vec!["plain".into(), "with \"quote\"".into(), "multi\nline".into(), "日本語".into(), "slash\\back".into()],
            default: 4,
        },
        vec![".alpha".into()],
        "Choice",
    );
    sample(
        &mut c.settings,
        SettingKind::Choice { options: vec!["zero".into(), "one".into()], default: 0 },
        vec![],
        "Another choice",
    );
    // Boundary probes deliberately use a typed converter projection to isolate the
    // renderer; no assertion that these are all valid Java configurations or SDK
    // ranges. The first two ranges are ordinary useful settings.
    let edges = [
        -10.0,
        10.0,
        0.1,
        -0.0,
        0.0,
        1000.0,
        1.0,
        42.0,
        1e-4,
        1e-5,
        -1.234e-5,
        1.5e-7,
        1e15,
        1e16,
        1e20,
        -1e300,
        f64::MAX,
        f64::MIN_POSITIVE,
        f64::from_bits(1),
        -f64::from_bits(1),
        f64::from_bits(0x3fefffffffffffff),
        f64::from_bits(0x3ff0000000000001),
        9007199254740992.0,
        0.30000000000000004,
        1e-6,
        1e-7,
        1.2e-4,
        1.2e-5,
        123456789012345680.0,
        1.2345e50,
        2.5e-320,
        1e-310,
    ];
    let mut values = edges.to_vec();
    let mut state = 20270101u64;
    // 1024 deterministic finite-bit-pattern probes, covering both signs and all
    // exponent bands without choosing examples to fit either formatter.
    while values.len() < edges.len() + 1024 {
        state = state.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        let v = f64::from_bits(state);
        if v.is_finite() {
            values.push(v);
        }
    }
    for v in values.chunks_exact(4) {
        sample(&mut c.settings, SettingKind::Range { min: v[0], max: v[1], step: v[2], default: v[3] }, vec![], "Numeric range");
    }
    let source = Source {
        title: "Setting oracle",
        url: "",
        license: "MIT",
        converted: Some((&c, "https://example.invalid/synthetic")),
        unconverted: None,
        source_code: None,
        build,
        sha512: None,
        private: false,
    };
    let project = generate::generate(&library, &source, &fs::read(jar).unwrap()).unwrap();
    let projection = c
        .settings
        .iter()
        .map(|s| json!({"key":s.key,"label":s.label,"lang":s.lang,"kind":project_kind(&s.kind),"java":s.java}))
        .collect::<Vec<_>>();
    let req = json!({"target":target,"build":build.commit,"title":"Setting oracle","url":"","license":"MIT","converted_from":"https://example.invalid/synthetic","converted":{
        "classes":{"files":[],"keeps":false,"draws":false,"statements":0,"methods":0,"left":0},
        "hooks":{},"sunrise":{},"key_defaults":{},"keys":[],"key_ids":{},"variables":[],"settings":projection,"statements":0,"converted":0,"kept":0
    }});
    fs::write(out.join("request.json"), serde_json::to_vec(&req).unwrap()).unwrap();
    for (name, bytes) in project.files {
        let path = out.join("project").join(name);
        fs::create_dir_all(path.parent().unwrap()).unwrap();
        fs::write(path, bytes).unwrap();
    }
    fs::write(
        out.join("count.json"),
        serde_json::to_string(&json!({"settings":c.settings.len(),"float_values":values.len(),"edge_values":edges.len()}))
            .unwrap(),
    )
    .unwrap();
}
