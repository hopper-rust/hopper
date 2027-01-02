pub(super) fn probe_children<'t>(n:Node<'t>)->Vec<Node<'t>> {children(n)}
pub(super) fn probe_part<'t>(n:Node<'t>,field:&str)->Res<Node<'t>> {part(n,field)}
pub(super) fn probe_inner(n:Node)->Node {inner(n)}
pub(super) fn probe_all_nodes<'t>(n:Node<'t>)->Vec<Node<'t>> {all_nodes(n)}
pub(super) fn names(s:&str)->serde_json::Value{
    serde_json::json!({"class_pascal":pascal(s),"class_snake":snake(s),"class_variable":variable(s),"class_shout":shout(s)})
}
pub(super) fn layout<'t>(own:&Own<'t>,i:usize,skip:bool,ids:&std::collections::HashMap<Node<'t>,usize>)->serde_json::Value{
    let class=&own.classes()[i];
    let info=first_look(own,i,class,skip);
    let declared=class.declared.iter().map(|(name,(decl,own))| serde_json::json!({
        "java":name,"declaration":ids[decl],"own":ids[own],"ty":ids[&decl.child_by_field_name("type").unwrap()]
    })).collect::<Vec<_>>();
    let fields=info.fields.iter().map(|f|serde_json::json!({
        "java":f.java,"rust":f.rust,"fixed":f.fixed,"of_class":f.of_class,"value":f.value.map(|v|ids[&v]),"type_error":f.ty.as_ref().unwrap_err(),
        "nullable":f.nullable,"constant":f.constant
    })).collect::<Vec<_>>();
    let values=info.values.iter().map(|(java,rust,args)|serde_json::json!({
        "java":java,"rust":rust,"arguments":args.iter().map(|a|ids[a]).collect::<Vec<_>>()
    })).collect::<Vec<_>>();
    let components=components(own,i).iter().map(|(name,ty)|serde_json::json!({"name":name,"ty":ids[ty]})).collect::<Vec<_>>();
    serde_json::json!({"class":{"file":class.place.file,"node":ids[&class.node],"outer":class.place.class,"name":super::own::probe_name(class),
        "written":class.written,"interface":class.interface,"main":class.main,"mixin":class.mixin,"extends":super::own::probe_extends(class),"open":class.open,"declared":declared,"constants":class.constants},
        "layout":{"shape":format!("{:?}",info.shape),"record":info.record,"whole":info.whole,"plain":info.plain,"fields":fields,"values":values,"components":components}})
}

fn project_ty(ty:&Ty)->serde_json::Value{
    let (tag,class)=match ty{
        Ty::Enum(id)=>("Enum",Some(*id)),Ty::Value(id)=>("Value",Some(*id)),
        Ty::List(_)=>("List",None),Ty::Array(_)=>("Array",None),Ty::Set(_)=>("Set",None),Ty::Map(..)=>("Map",None),
        Ty::Maybe(_)=>("Maybe",None),Ty::Game(_)=>("Game",None),Ty::Byte=>("Byte",None),Ty::Short=>("Short",None),
        Ty::Int=>("Int",None),Ty::Long=>("Long",None),Ty::Float=>("Float",None),Ty::Double=>("Double",None),Ty::Bool=>("Bool",None),
        Ty::Str=>("Str",None),Ty::Builder=>("Builder",None)
    };
    serde_json::json!({"tag":tag,"debug":format!("{ty:?}"),"rust":ty.rust(),"borrowed":ty.borrowed(),"class_id":class,
        "copy":ty.is_copy(),"number":ty.is_number(),"whole":ty.is_whole(),"shared":ty.is_shared(),"key":ty.is_key(),
        "has_shared":ty.has_shared(),"lent":ty.is_lent(),"known":ty.is_known(),"zero":ty.zero()})
}
pub(super) fn typed_layouts<'t>(own:&Own<'t>,skip:bool,indexes:&[std::collections::HashMap<Node<'t>,usize>])->Vec<serde_json::Value>{
    let info=own.classes().iter().enumerate().map(|(i,c)|first_look(own,i,c,skip)).collect::<Vec<_>>();
    let mut all=All{own,classes:info};
    all.fields();
    all.classes.iter().enumerate().map(|(i,c)|{
        let fields=c.fields.iter().map(|f|match &f.ty{
            Ok(ty)=>serde_json::json!({"java":f.java,"ty":project_ty(ty),"error":null,"maybe":project_ty(&ty.clone().maybe())}),
            Err(e)=>serde_json::json!({"java":f.java,"ty":null,"error":e,"maybe":null})
        }).collect::<Vec<_>>();
        let original=&own.classes()[i];
        let ids=&indexes[original.place.file];
        let mut nodes=std::collections::BTreeMap::new();
        for (_, (decl,_)) in &original.declared{
            let ty=decl.child_by_field_name("type").unwrap();nodes.insert(ids[&ty],ty);
        }
        for (_,ty) in components(own,i){nodes.insert(ids[&ty],ty);}
        let queries=nodes.iter().map(|(id,ty)|match all.ty(i,*ty){
            Ok(ty)=>serde_json::json!({"node":id,"ty":project_ty(&ty),"error":null,"kept":!ty.is_lent()}),
            Err(e)=>serde_json::json!({"node":id,"ty":null,"error":e,"kept":false})
        }).collect::<Vec<_>>();
        serde_json::json!({"class_id":i,"shape":format!("{:?}",c.shape),"fields":fields,"queries":queries})
    }).collect()
}
