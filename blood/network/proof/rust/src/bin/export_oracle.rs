// Independent offline oracle: the unmodified upstream Rust core builds its full generated
// project from the original slimmed JAR. Extract exact external-JAR and README fragments.
use hopper_core::{builds::{self, Target}, generate::{self, Source}, library::Library, modrinth as m};
use serde_json::{Value,json};
use std::{env, fs, io::Cursor};
fn checked(c:&Value)->Result<Value,String>{
    let project=m::read_project(&c["project"],c["slug"].as_str().unwrap_or_default())?;
    let m::Resolved::Ready(project,version)=m::plan(&c["project"],project,&c["versions"],None,200<<20)? else{return Err("Stopped".into())};
    let jar=fs::read(c["jar"].as_str().unwrap()).map_err(|e|e.to_string())?;
    let slim=m::slim(Cursor::new(jar))?;
    let library=Library::default();
    let checked=m::report(&library,&project,&version,&slim,false)?;
    let target=Target::parse(c["target"].as_str().unwrap()).unwrap();
    let mut build=builds::newest(target).clone();
    build.date=c["date"].as_str().unwrap().to_string();
    let source=Source{title:&project.title,url:"https://modrinth.com/mod/demo",license:&project.license,converted:None,
        unconverted:Some("Proof fixture"),source_code:project.source_url.as_deref(),build:&build,sha512:version.sha512.as_deref(),private:false};
    let p=generate::generate(&library,&source,&slim)?;
    let text=|name:&str| p.files.iter().find(|(n,_)|n==name).map(|(_,b)|String::from_utf8_lossy(b).into_owned()).unwrap_or_default();
    let manifest=text(&format!("{}-mod.toml",target.id()));
    let readme=text("README.md");
    let source_selection=if let Some(files)=c["source_files"].as_array(){
        let classes=c["classes"].as_array().unwrap().iter().map(|x|x.as_str().unwrap()).collect::<std::collections::BTreeSet<_>>();
        let files=files.iter().filter_map(|f|{
            let path=f["path"].as_str().unwrap();
            let name=path.strip_suffix(".java")?;
            let in_jar=classes.contains(name)||name.match_indices('/').any(|(i,_)|classes.contains(&name[i+1..]));
            in_jar.then(||hopper_core::convert::JavaFile{path:path.into(),text:f["text"].as_str().unwrap().into()})
        }).collect();
        let loader=hopper_core::meta::Loader::Fabric;
        let refs=m::Refs{default:"main".into(),all:vec![m::Ref{name:"main".into(),tag:false},m::Ref{name:"v1.0.0+26.3".into(),tag:true}]};
        let chosen=hopper_core::branches::fitting(&refs,"1.0.0","26.3",loader).map(|r|json!({"name":r.name,"tag":r.tag}));
        let files=hopper_core::convert::one_of_each(files,"26.3",loader).into_iter().map(|f|json!({"path":f.path,"text":f.text})).collect::<Vec<_>>();
        json!({"ref_value":chosen,"files":files})
    }else{Value::Null};
    Ok(json!({"checked":checked,"manifest":manifest,"readme":readme,"source":source_selection}))
}
fn main(){
    let fixture:Value=serde_json::from_str(&fs::read_to_string(env::args().nth(1).expect("fixture")).unwrap()).unwrap();
    let out:Vec<Value>=fixture.as_array().unwrap().iter().map(|x|match checked(x){Ok(v)=>json!({"ok":true,"value":v}),Err(e)=>json!({"ok":false,"error":e})}).collect();
    println!("{}",serde_json::to_string(&out).unwrap());
}
