use std::io::Read;
use hopper_core::{convert::{JavaFile,SettingKind,convert,one_of_each}, generate::key_id, library::Library, meta::Loader};
use serde_json::{json,Value};
fn main(){
    let mut input=String::new();std::io::stdin().read_to_string(&mut input).unwrap();
    let request:Value=serde_json::from_str(&input).unwrap();
    let value=request.as_array().or_else(||request["files"].as_array()).unwrap();
    let mut files:Vec<JavaFile>=value.iter().map(|v|JavaFile{path:v["path"].as_str().unwrap().into(),text:v["text"].as_str().unwrap().into()}).collect();
    if let Some(game)=request.get("game").and_then(Value::as_str){
      let loader=match request["loader"].as_str().unwrap() {"fabric"=>Loader::Fabric,"neoforge"=>Loader::NeoForge,_=>panic!("loader")};
      files=one_of_each(files,game,loader);
    }
    let selected=files.iter().map(|f|f.path.clone()).collect::<Vec<_>>();
    let lib=std::env::args().nth(1).map(|path|Library::load(std::path::Path::new(&path)).unwrap()).unwrap_or_default();
    let c=convert(&lib,&files,&key_id);
    let settings:Vec<_>=c.settings.iter().map(|s|{
        let kind=match &s.kind{
            SettingKind::Toggle(v)=>json!({"Toggle":v}),
            SettingKind::Range{min,max,step,default}=>json!({"Range":{"min":min,"max":max,"step":step,"default":default}}),
            SettingKind::Choice{options,default}=>json!({"Choice":{"options":options,"default":default}}),
        };
        json!({"key":s.key,"label":s.label,"lang":s.lang,"kind":kind,"java":s.java})
    }).collect();
    let blocks=|m:&std::collections::BTreeMap<String,Vec<hopper_core::convert::Block>>|m.iter().map(|(k,v)|(k.clone(),v.iter().map(|b|json!({"file":b.file,"lines":b.lines})).collect::<Vec<_>>())).collect::<std::collections::BTreeMap<_,_>>();
    println!("{}",json!({"hooks":blocks(&c.hooks),"sunrise":blocks(&c.sunrise),"settings":settings,"key_defaults":c.key_defaults,"statements":c.statements,"converted":c.converted,"kept":c.kept,"classes":c.classes.files,"variables":c.variables,"selected_paths":selected}));
}
