fn main(){
    println!("namespace converter\n// Generated from pinned Rust char properties by reports/generate-converter-case.rs; UTF-8 scalar classification.");
    for (name,prop) in [("converter_lowercase", char::is_lowercase as fn(char)->bool),("converter_uppercase",char::is_uppercase)] {
        let mut spans:Vec<(u32,u32)>=vec![];
        for n in 0..=0x10ffffu32 {
            if !char::from_u32(n).is_some_and(prop){continue}
            if let Some(last)=spans.last_mut(){ if last.1+1==n {last.1=n;continue} }
            spans.push((n,n));
        }
        println!("priv fn {name}(c:u32)->bool{{\n    let ranges:[(u32,u32);{}]=[",spans.len());
        for chunk in spans.chunks(6){print!("        ");for (a,b) in chunk {print!("({a}u32,{b}u32),")}println!();}
        println!("    ]\n    let lo=0u64;let hi=ranges.len()\n    while lo<hi{{let mid=lo+(hi-lo)/2u64;let row=ranges[mid];if c<row.0{{hi=mid}}else if c>row.1{{lo=mid+1u64}}else{{return true}}}}\n    false\n}}");
    }
    // Lowercase projections only need the number of scalars and any ASCII
    // alphanumerics: the setting key replaces every other scalar with '_'.
    println!("priv fn converter_key_lower(s:str)->str{{\n    let out=\"\"\n    for c in s.chars(){{\n        match c{{");
    for n in 128..=0x10ffffu32{
        let Some(c)=char::from_u32(n) else {continue};
        let lower:Vec<_>=c.to_lowercase().collect();
        let mapped:String=lower.iter().map(|v|if v.is_ascii_alphanumeric(){*v}else{'_'}).collect();
        if mapped!="_" {println!("            {n}u32=>{{out.push({mapped:?})}},")}
    }
    println!("            _=>{{if c<128u32{{if c>=65u32&&c<=90u32{{out.push_byte((c+32u32).to_u8())}}else{{out.push_byte(c.to_u8())}}}}else{{out.push(\"_\")}}}}\n        }}\n    }}\n    out\n}}");
    // Full per-scalar uppercase only where several scalars are produced.
    println!("priv fn converter_upper_scalar(c:u32)->str{{\n    match c{{");
    for n in 0..=0x10ffffu32{
        let Some(c)=char::from_u32(n) else {continue};
        let upper:String=c.to_uppercase().collect();
        if upper.chars().count()>1 {println!("        {n}u32=>{upper:?},")}
    }
    println!("        _=>{{let result=\"\";std.text.push_scalar(mut result,std.text.upper_char(std.text.Char(c)));result}}\n    }}\n}}");
}
