#[derive(serde::Deserialize)]
struct Input {path:String,text:String}
#[derive(serde::Deserialize)]
struct Request {files:Vec<Input>,skip:bool,probes:bool,lines:Vec<String>,names:Vec<String>,most:Vec<usize>}
fn main(){
    use std::io::Read;
    let mut stdin=String::new();std::io::stdin().read_to_string(&mut stdin).unwrap();
    let req:Request=serde_json::from_str(&stdin).unwrap();
    let mut parser=tree_sitter::Parser::new();
    parser.set_language(&tree_sitter_java::LANGUAGE.into()).unwrap();
    let files:Vec<_>=req.files.iter().map(|f| Source{path:&f.path,text:&f.text,tree:parser.parse(&f.text,None).unwrap()}).collect();
    let mut extended=BTreeSet::new();
    let mut full_nodes=Vec::new();let mut indexes=Vec::new();
    for Source{text:src,tree,..} in &files{
        let mut nodes=Vec::new();walk(tree.root_node(),&mut nodes);
        // The original overview's extension discovery (exact expressions).
        for node in nodes.iter().copied(){
            if node.kind()=="superclass"{
                extended.extend(node.named_child(0).map(|t|own::simple(text(t,src))));
            }
            if node.kind()!="object_creation_expression"{continue}
            let ty=node.child_by_field_name("type").map(|t|text(t,src)).unwrap_or("");
            if node.named_children(&mut node.walk()).any(|c|c.kind()=="class_body"){extended.insert(own::simple(ty));}
        }
        indexes.push(nodes.iter().enumerate().map(|(i,n)|(*n,i)).collect::<std::collections::HashMap<_,_>>());
        full_nodes.push(nodes);
    }
    let import=files.iter().map(|f|imports(f.tree.root_node(),f.text)).collect();
    let own=Own::new(&files,import,&extended);
    let classes=own.classes().iter().enumerate().map(|(i,c)|classes::layout(&own,i,req.skip,&indexes[c.place.file])).collect::<Vec<_>>();
    let mut probes=Vec::new();
    if req.probes{
        for (i,f) in files.iter().enumerate(){
            let ids=&indexes[i];
            let map=|ns:Vec<Node>|ns.iter().map(|n|ids[n]).collect::<Vec<_>>();
            let list=full_nodes[i].iter().map(|&n|{
                let mut walked=Vec::new();walk(n,&mut walked);
                let parts=["name","body","value","type","parameters","arguments","superclass","interfaces","object","field","condition","label","missing"].into_iter().map(|field|{
                    match classes::probe_part(n,field){
                        Ok(id)=>serde_json::json!({"field":field,"node":ids[&id],"error":null}),
                        Err(e)=>serde_json::json!({"field":field,"node":null,"error":e})
                    }
                }).collect::<Vec<_>>();
                let modifiers=["abstract","public","static","private","final","synchronized","native"].into_iter().map(|w|own::is(n,w)).collect::<Vec<_>>();
                serde_json::json!({"node":ids[&n],"text":text(n,f.text),"java_named":map(java::probe_named(n)),
                    "own_children":map(own::probe_children(n)),"class_children":map(classes::probe_children(n)),
                    "walk":map(walked),"all_nodes":map(classes::probe_all_nodes(n)),"inner":ids[&classes::probe_inner(n)],
                    "heights":req.most.iter().map(|m|java::height(n,*m)).collect::<Vec<_>>(),"is_code":java::probe_is_code(n),
                    "parts":parts,"modifiers":modifiers})
            }).collect::<Vec<_>>();
            probes.push(list);
        }
    }
    let names=req.names.iter().map(|s|{
        let mut out=classes::names(s);
        let obj=out.as_object_mut().unwrap();
        obj.insert("input".into(),serde_json::json!(s));
        obj.insert("simple".into(),serde_json::json!(own::simple(s)));
        obj.insert("java_snake".into(),serde_json::json!(java::snake(s)));
        obj.insert("java_variable".into(),serde_json::json!(java::variable(s)));
        out
    }).collect::<Vec<_>>();
    let size=code_size(&req.lines);
    // Charging expression is the original kept_registration/listeners rule.
    let room=[0usize,1,(4<<20)-1,4<<20].map(|x|x.saturating_sub(size));
    println!("{}",serde_json::json!({"typed_classes":classes::typed_layouts(&own,req.skip,&indexes),"classes":classes,"extended":extended,"nodes":probes,"names":names,"code_size":size,"room":room}));
}
