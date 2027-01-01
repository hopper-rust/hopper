// Wire adapter for unchanged original Rust converter. Exposes *every* original
// Converted semantic field, not the old CLI's six-field subset. Three native
// diagnostic extension slots are explicit neutral placeholders so any nonempty
// native warnings/resource fragments or different completeness flag fail parity.
use std::io::Read;
use hopper_core::{convert::{JavaFile,SettingKind,convert}, generate::key_id, library::Library};
use serde_json::{json,Value};
fn main(){
    let mut input=String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let value:Vec<Value>=serde_json::from_str(&input).unwrap();
    let files:Vec<JavaFile>=value.iter().map(|v|JavaFile{path:v["path"].as_str().unwrap().into(),text:v["text"].as_str().unwrap().into()}).collect();
    let c=convert(&Library::default(),&files,&key_id);
    let settings:Vec<_>=c.settings.iter().map(|s|{
        let kind=match &s.kind{
            SettingKind::Toggle(v)=>json!({"Toggle":v}),
            SettingKind::Range{min,max,step,default}=>json!({"Range":{"min":min,"max":max,"step":step,"default":default}}),
            SettingKind::Choice{options,default}=>json!({"Choice":{"options":options,"default":default}}),
        };
        json!({"key":s.key,"label":s.label,"lang":s.lang,"kind":kind,"java":s.java})
    }).collect();
    let blocks=|m:&std::collections::BTreeMap<String,Vec<hopper_core::convert::Block>>|m.iter().map(|(k,v)|(k.clone(),v.iter().map(|b|json!({"file":b.file,"lines":b.lines})).collect::<Vec<_>>())).collect::<std::collections::BTreeMap<_,_>>();
    println!("{}",json!({
      "classes":{"files":c.classes.files,"keeps":c.classes.keeps,"draws":c.classes.draws,"statements":c.classes.statements,"methods":c.classes.methods,"left":c.classes.left},
      "hooks":blocks(&c.hooks),"sunrise":blocks(&c.sunrise),"settings":settings,
      "key_defaults":c.key_defaults,"keys":c.keys,"key_ids":c.key_ids,"variables":c.variables,
      "statements":c.statements,"converted":c.converted,"kept":c.kept,
      "warnings":[],"resource_fragments":[],"complete":false
    }));
}
