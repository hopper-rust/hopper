#!/usr/bin/env python3
"""Generate independent compiler/differential fixture from actual original Rust AST drafts.

No accepted Blood draft is manually rewritten. Rust oracle uses exact original
function source emitted by the AST extractor, isolated modules and literal constants.
Test input/output glue is generated, not used in production.
"""
import argparse,json,pathlib,subprocess,random
p=argparse.ArgumentParser();p.add_argument('--assistant',type=pathlib.Path,required=True);p.add_argument('--upstream',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();w=a.out;w.mkdir(parents=True,exist_ok=False);b=w/'blood';b.mkdir();r=w/'rust';(r/'src').mkdir(parents=True)
bs=chr(92)
selected=[
 ('core/src/mod_page.rs','project_url',['str'],[['a'],['x y'],['é/汉$'],['']]),
 ('core/src/mod_page.rs','file_url',['str'],[['abc'],['a?x=y'],[''],['λ']]),
 ('core/src/limits.rs','cost',['usize'],[[0],[1],[65536],[2**64-65]]),
 ('core/src/lib.rs','is_number',['str'],[[''],['0'],['12'],['01'],['-1'],['1.0'],['١٢'],['123\n']]),
 ('core/src/lib.rs','counted',['usize','str','str'],[[0,'one','many'],[1,'single','many'],[2,'a','b'],[999,'一','多$']]),
 ('core/src/generate.rs','link',['str','str'],[['Title',''],['Name','https://example.com/x'],['λ$','x)y']]),
 ('core/src/generate.rs','owner',['str'],[['BlockPart'],['BlockEntityPart'],['ItemPart'],['MenuPart'],['FluidPart'],['MobEffectPart'],['Other'],['']]),
 ('core/src/convert/java.rs','widened',['String'],[['x'],['a + b'],[''],['λ x']]),
 ('core/src/convert/commands.rs','parse',['str'],[['integer'],['boolean'],['number'],['other'],['']]),
 ('core/src/convert/classes.rs','link',['usize'],[[0],[1],[99]]),
 ('core/src/convert/classes/writer.rs','in_condition',['String'],[['x'],['if { x }'],['abc { def'],['λ$']]),
 ('core/src/convert/classes/game.rs','each',['str'],[['x'],['a + b'],['λ$'],['']]),
 ('server/src/roadmap.rs','escape',['str'],[['<>&"'],['already &amp;'],['λ$'],[''],['a\nb']]),
 ('server/src/roadmap.rs','kind',['str'],[['done'],['next'],['all-the-time'],['maybe-later'],['not-planned'],['unknown']]),
 ('core/src/mod_page.rs','game_ok',['str'],[['26.4.1'],['26.3-pre-1'],[''],['λ'],['a b'],['x'*32],['x'*33],['._-']]),
 ('core/src/convert/classes/writer.rs','end_of_text',['str'],[[''], ['abc'], ['"'], ['abc"'], ['é"'], ['漢字"'], ['😀"'], ['\\"'], ['\\"a"'], ['\\\\"'], ['\\\\\\"'], ['é\\"漢"']]),
 ('core/src/convert/mod.rs','hud_layer',['str','bool'],[
     [name,sunrise] for name in ('CROSSHAIR','HOTBAR','ARMOR_BAR','FOOD_BAR','AIR_BAR','HEALTH_BAR','MOUNT_HEALTH','INFO_BAR','EXPERIENCE_LEVEL','INFO_BAR_FOREGROUND','HELD_ITEM_TOOLTIP','MOB_EFFECTS','BOSS_BAR','SLEEP','SCOREBOARD','OVERLAY_MESSAGE','TITLE_AND_SUBTITLE','CHAT','PLAYER_LIST','SUBTITLES','UNKNOWN','armor_bar','','λ') for sunrise in (False,True)]),
 ('core/src/convert/mod.rs','neoforge_layer',['str','bool'],[
     [name,sunrise] for name in ('PLAYER_HEALTH','ARMOR_LEVEL','FOOD_LEVEL','AIR_LEVEL','CROSSHAIR','HOTBAR','VEHICLE_HEALTH','SELECTED_ITEM_NAME','EFFECTS','BOSS_OVERLAY','SLEEP_OVERLAY','SCOREBOARD_SIDEBAR','OVERLAY_MESSAGE','TITLE','CHAT','TAB_LIST','SUBTITLE_OVERLAY','unknown','','λ') for sunrise in (False,True)]),
 ('core/src/convert/commands.rs','kind',['str'],[[x] for x in ('integer','longArg','word','string','greedyString','bool','doubleArg','floatArg','unknown','','.', 'a.','..word', '.bool()','integer(2, 3)','greedyString(λ)','net.minecraft.Word.word()', 'x.string(a.b)', 'net.minecraft.', '(word)', 'λ.word()', '漢.word', 'word(', 'word((', 'word.λ')]),
 ('core/src/convert/java/kinds.rs','format',['str_slice'],[[x] for x in ([],['x'],['x','y'],['λ','a$b','{}'],[''],['a, b','"q"','\\n'],['漢字']*20)]),
 ('core/src/convert/classes/game.rs','styled',['str','str'],[
     ['', 'new_style'], ['source','t.style.color = Some("red".into())'],
     ['{ let mut t = source; t.style.bold = Some(true); t }', 't.style.italic = Some(true)'],
     ['{ let mut x = source; t }','s'], ['prefix; t }','x'],
     ['{ let mut t = λ$; t }', '漢字 $'], ['{ let mut t = "x"; t } ','m']]),
 ('core/src/jars.rs','checksum',['byte_slice'],[[x] for x in ([],[0],[1],[255],[0,255],list(range(256)),[255]*512,[0]*512,[i*73%256 for i in range(1009)],list("λ漢字😀".encode()),list(b"hello world"),list(b"PK\x03\x04\0\xff"))]),
 ('core/src/convert/classes/writer.rs','indent',['String'],[[x] for x in ('','a','a\n','\n','\n\n','a\n\nb','\na\n','\r\n','a\r\nb','a\nb\nc','  x ','λ漢😀\n$','\x00\n','\n'.join(str(i) for i in range(100)))]),
 ('core/src/convert/classes.rs','plain_text',['str'],[[x] for x in ('','abc','a`b','\x00a\x1fb\x7fc\x9fd','\t\n\r','  a  ','\u00a0abc\u3000','\u2000abc\u202f','\u1680abc\u205f','\u200babc\ufeff','😀'*60,'x'*59+'😀'+'y','x'*60+'y','汉'*61,'\x00'*60+'a',' '*59+'😀'+'x','\u2028λ\u2029','\u0085λ\u0085','\u001cλ\u001f',''.join(chr(i) for i in range(0,160)),'\u00a0'*60+'a','\u1680\u2000\u202f')] ),

 ('core/src/convert/classes/game.rs','style',['str'], [[x] for x in (
   'BOLD','ITALIC','UNDERLINE','STRIKETHROUGH','OBFUSCATED','BLACK','DARK_BLUE','DARK_GREEN','DARK_AQUA','DARK_RED','DARK_PURPLE','GOLD','GRAY','DARK_GRAY','BLUE','GREEN','AQUA','RED','LIGHT_PURPLE','YELLOW','WHITE','RESET','dark_blue','RED\n','é','漢','"RED"','')]),
 ('core/src/convert/java.rs','wraps',['str','str','str'], [[a,op,b] for (a,b) in (
     ('0','0'),('1','-1'),('2147483647','1'),('-2147483648','-1'),('2147483647','2147483647'),('-2147483648','2'),
     ('-2147483648','-2147483648'),('46340','46340'),('46341','46341'),('-2147483648','2147483647'),('2147483647','-1'),
     ('+2147483647','+1'),('-0','0001'),('','0'),('+','0'),(' 1','0'),('1 ','0'),('1_000','0'),('1.0','0'),('١','0'),('１２','0'),
     ('2147483648','1'),('-2147483649','1'),('0'*80+'2147483647','1'),('-'+'0'*80+'2147483648','-1'),('0'*100,'-1'),('9'*100,'1'),
     ('1',''),('1','\n2'),('1','++2'),('1','−2'),('0x10','1'),('000000000000001','2147483647'))
     for op in ('+','-','*','/','')]),
 ('core/src/convert/java/kinds.rs','is_same',['str'], [[x] for x in (
     '', 'alpha', '"text"', '"""text"""', '"""', '""', bs, bs*2, bs*3, bs+'n',bs+'t',bs+'r',bs*2,bs+'"',bs+"'", bs+'b',bs+'f',bs+'0',
     bs+'u0041','x'+bs+'nz'+bs+'t',bs+'n'+bs+'x',bs*2+'x','abc'+bs,'漢😀'+bs+'n',bs+'😀',bs+'漢',bs+'"'+bs+'n',bs*3+'q', bs+'n'+bs,bs*2+'n',bs+'"""',
     bs+chr(0),bs+chr(10),bs+chr(13),bs+chr(9),bs+'é',bs+'0'+bs+'n' )]),
 ('core/src/convert/java.rs','has_word',['str','str'], [[a,b] for a,b in (
     ('',''),('','a'),('a',''),(' ',''),
     ('foo','foo'),('foo bar','foo'),('foo_bar','foo'),('_foo','foo'),('foo_','foo'),('afoo','foo'),('foo2','foo'),
     ('afoo foo','foo'),('foo2 foo','foo'),('foo.foo','foo'),('foo-foo','foo'),('foo'+bs+'foo','foo'),('FOO','foo'),('foo','FOO'),
     ('λλfoo漢字','foo'),('λfooλ','foo'),('😀foo😀','foo'),('afoo😀','foo'),('😀foo_','foo'),('漢字','漢'),('漢字','字'),('e\u0301','e'),
     ('a漢b','漢'),('漢漢','漢'),('漢漢漢','漢漢'),('aaa','aa'),('aaaa','aa'),('aaa-aa','aa'),('aaaaa','aaa'),
     ('abc','abcd'),(' abc!','abc'),('abc','b'),('foo\x00bar','foo'),('foo\x00bar','bar'),('foo\nbar','bar'),('foo\nbar','foo\nbar'),
     ('','😀'),('😀',''),('a😀b',''),('aa',''),('ab cd',''),('a b',''),('😀😀',''),('_',''),('é',''),('aé',''),('aéb',''),
     ('a_a',''),('!a!',''),('!a',''),('a!',''),('aaéaa',''),('x'*128+' foo '+'x'*160,'foo'),('x'*128+' foo_','foo'),
     ('x'*200,'x'*64),('a'*300+'!','aa'),('aba','aba'),('abaaba','aba'),('xaba aba!','aba'),
     ('foo!foo','foo!foo'),('\x00',''),('é\u0301','\u0301'),('foo😀bar','😀'),('foo😀bar','foo😀bar')
 )]),

]
# Seeded differential cases cover nonoverlapping matches across ASCII, UTF-8,
# empty patterns, and punctuation. Select some needles from a real substring so
# these cases exercise actual boundary checks rather than predominantly misses.
rng=random.Random(20270101)
for _ in range(100):
 line=''.join(rng.choice('ab_A1漢😀é! ') for _ in range(rng.randrange(0,24)))
 if rng.choice((True,False)):
  lo=rng.randrange(len(line)+1); hi=rng.randrange(lo,len(line)+1); name=line[lo:hi]
 else: name=''.join(rng.choice('ab_A1漢😀é! ') for _ in range(rng.randrange(0,6)))
 selected[-1][3].append([line,name])
# The fifth added proof function was already draftable in wave 3, but not
# included in its original oracle. Preserve the exact associated fn source.
selected.append(('core/src/meta.rs','Files::wants',['str'],[[x] for x in (
 'fabric.mod.json','META-INF/neoforge.mods.toml','META-INF/mods.toml','META-INF/MANIFEST.MF',
 'quilt.mod.json','meta-inf/mods.toml','META-INF/manifest.mf','./fabric.mod.json','/fabric.mod.json',
 'assets/fabric.mod.json','fabric.mod.json.bak','fabric.mod.json\n','META-INF\\mods.toml','','漢fabric.mod.json','FABRIC.MOD.JSON')]))
# Wave 5: native source, no hand rewriting of accepted Blood expressions.
static_rows = [
    [src, cls, field]
    for src in ("", "import static a.C.x;", "import static C.*;", "package p;\n  import static a.b.C.x ;",
                "import static b.B.z;import static a.C.x;", "import static a.C.x; // trailing comment",
                "junk\r\n\r\n import static a.C.x\r\n", "import static a.C.λ", "import static .x",
                "import static  foo .x", "import static\ta.C.x", "import static a.C.*; import static b.B.z",
                "\u2007import static a.C.x\u3000;\u2028", "import static a.C.x\nnope", "import static a.C.x\n\r",
                "import static a.C.;;", "import static C", "import static C.", "import static a.C.x\u0000",
                "IMPORT STATIC a.C.x;", "import a.C.x;", "import static C.x;\r\nimport static D.x;")
    for cls, field in (("C","x"), ("B","z"), ("C","λ"), ("C","other"), ("","x"), ("C",""), ("C","*"))
]
selected.append(("core/src/convert/state.rs","imports_static",["str","str","str"],static_rows))
loader_ids = ["minecraft","java","fabric","fabric-api","fabric-api-base","fabricloader","fabric-loader",
              "fabric-language-kotlin","quilt_loader","mixinextras","neoforge","forge","kotlinforforge",
              "","x","fabric-","fabric-v1","FABRIC-base-v1","x-fabric-api-v1","fabric-x-V1"]
loader_ids += ["fabric-"+prefix+"-v"+v for prefix in ("api","", "an-api-v8","漢","x\n") for v in
               ("0","+0","000000000000000000000000000000000000000255","1","255","256","0256","99999999999999999",
                "+255","-0","0+","+","++1","_","1_2","","１","٣","1\n","\u00a01")]
selected.append(("core/src/meta.rs","part_of_the_loader",["str"],[[v] for v in loader_ids]))
spaces = [chr(c) for c in (*range(9,14),32,0x85,0xa0,0x1680,*range(0x2000,0x200b),0x2028,0x2029,
                           0x202f,0x205f,0x3000,0x1c,0x1f,0x200b,0xfeff)]
words = [""," one ","a  b\n", "漢字","\x00", "".join(spaces), "a"+"".join(spaces)+"b", "x"*2048]
words += [sp+"A"+sp+sp+"λ"+sp for sp in spaces]
selected.append(("core/src/generate.rs","comment_line",["str"],[[s] for s in words]))
keyboard_names = ("RETURN NUMPADENTER NUMPADCOMMA NUMPADEQUALS ADD MULTIPLY LSHIFT RSHIFT LCONTROL RCONTROL "
                  "LALT RALT LGUI RGUI LBRACKET RBRACKET GRAVE EQUALS PAGEUP PAGEDOWN CAPSLOCK SCROLLLOCK NUMLOCK "
                  "PRINTSCREEN ESCAPE SPACE TAB BACKSPACE DELETE INSERT HOME END PAUSE UP DOWN LEFT RIGHT MINUS "
                  "COMMA PERIOD SLASH BACKSLASH SEMICOLON APOSTROPHE").split()
keyboard_names += [chr(i) for i in range(128)]+["","UNKNOWN","return","\u00e9","漢","Ｆ１","F١","F","F0","F000",
                 "F+1","F-1","f12","F9999999999999999999999999","NUMPAD","NUMPAD0","NUMPAD9","NUMPAD10",
                 "NUMPADx","NUMPAD９","NUMPAD١","NUMPAD01","F1\x00","NUMPAD2\r"]
selected.append(("core/src/convert/mod.rs","input_key_name",["str"],[[x] for x in keyboard_names]))
cases=[];records=[];rmods=[];arms=[];barms=[]
for i,(path,symbol,types,inputs) in enumerate(selected):
 ns=f'proof.f{i}';q=subprocess.run([a.assistant,'draft',a.upstream,path,symbol,ns],text=True,capture_output=True,check=True);rec=json.loads(q.stdout);assert rec['draft']['status']=='draft',rec['draft'];assert rec['source'] and rec['signature'];records.append(rec);(b/f'f{i}.blood').write_text(rec['draft']['blood'])
 fname=symbol.split('::')[-1];constant='const API: &str = "https://api.modrinth.com/v2";\n' if symbol in ('project_url','file_url') else ''
 rargs=[];bargs=[]
 for j,ty in enumerate(types):
  expr=f'args[{j}]'
  rargs.append(expr+'.as_u64().unwrap() as usize' if ty=='usize' else expr+'.as_str().unwrap().to_owned()' if ty=='String' else expr+'.as_bool().unwrap()' if ty=='bool' else '&'+expr+'.as_array().unwrap().iter().map(|x|x.as_u64().unwrap() as u8).collect::<Vec<u8>>()' if ty=='byte_slice' else '&'+expr+'.as_array().unwrap().iter().map(|x|x.as_str().unwrap().to_owned()).collect::<Vec<String>>()' if ty=='str_slice' else expr+'.as_str().unwrap()')
  bargs.append(f'(c.args[{j}].as_u64() ?? 0u64)' if ty=='usize' else f'(c.args[{j}].as_bool() ?? false)' if ty=='bool' else f'std.json.decode<Vec<u8>>(std.json.encode(c.args[{j}]))?' if ty=='byte_slice' else f'std.json.decode<Vec<str>>(std.json.encode(c.args[{j}]))?' if ty=='str_slice' else f'(c.args[{j}].as_str() ?? "")')
 rust_source=rec["source"]
 rust_call=fname
 if symbol=="Files::wants":
  rust_source="struct Files; impl Files {"+rust_source+"\n}"
  rust_call="Files::wants"
 rmods.append(f'pub(super) mod f{i} {{ {constant}{rust_source}\npub fn run(args:&[serde_json::Value])->serde_json::Value {{ serde_json::json!({rust_call}({", ".join(rargs)})) }} }}')
 arms.append(f'{i} => convert::f{i}::run(args)');barms.append(f'{i}u64 => std.json.encode({ns}.{fname}({", ".join(bargs)})'+('.to_vec()' if fname=='checksum' else '')+')')
 cases.extend({'id':i,'ledger_id':rec['ledger_id'],'args':x} for x in inputs)
(r/'src/main.rs').write_text('mod convert {\n'+'\n'.join(rmods)+'\n}\nfn main(){use std::io::Read;let mut s=String::new();std::io::stdin().read_to_string(&mut s).unwrap();let input:serde_json::Value=serde_json::from_str(&s).unwrap();let out=input.as_array().unwrap().iter().map(|c|{let args=c["args"].as_array().unwrap();match c["id"].as_u64().unwrap(){'+','.join(arms)+',_=>panic!("unknown case")}}).collect::<Vec<_>>();println!("{}",serde_json::json!(out));}\n')
(r/'Cargo.toml').write_text('[package]\nname="assistant-rust-oracle"\nversion="0.1.0"\nedition="2024"\n[dependencies]\nserde_json="=1.0.157"\n')
(b/'package.blood').write_text('Package{name:"proof",version:"0.1.0",entry:"proof.main",toolchain:"0.0.29"}\n')
(b/'main.blood').write_text('''namespace proof
@derive(std.Json)
struct Case{id:u64,ledger_id:str,args:Vec<std.json.Value>}
pub fn main()->u8 needs {std.sys.Stdio}{
    try {let input=std.sys.Stdio.read_all_bytes(1048576u64)?;let cases=std.json.decode<Vec<Case>>(input.to_str()?)?;let out:Vec<std.json.Value>=[];for c in cases{let raw=match c.id{'''+',\n'.join(barms)+''',_=>"null"};out.push(std.json.decode<std.json.Value>(raw)?)};std.sys.Stdio.write_out(std.json.encode(out))?;0u8}catch{_=>1u8}
}
test "actual generated draft smoke" {
    assert proof.f2.cost(0u64)==64u64
    assert proof.f3.is_number("01")
    assert !proof.f3.is_number("١")
    assert proof.f13.kind("all-the-time")=="always"
    assert proof.f16.hud_layer("ARMOR_BAR",true)==.Some("armor_level")
    assert proof.f16.hud_layer("ARMOR_BAR",false)==.Some("player_health")
    assert proof.f17.neoforge_layer("PLAYER_HEALTH",false)==.None
    assert proof.f18.kind("x.word()")==.Some("word")
    assert proof.f18.kind("x.")==.None
    assert proof.f19.format(["λ", "x"])=="format!(\\"{}{}\\", λ, x)"
    assert proof.f20.styled("{ let mut t = source; t }","extra")=="{ let mut t = source; extra; t }"
    assert proof.f21.checksum([])==[37u8,35u8,34u8,132u8,228u8,156u8,242u8,203u8]
    assert proof.f22.indent("a\\n\\nb\\n")=="    a\\n\\n    b\\n"
    assert proof.f23.plain_text(" \u00a0汉\\n`a  ")=="汉  a"
    assert proof.f24.style("RED")==.Some("t.style.color = Some(\\"red\\".into())")
    assert proof.f25.wraps("2147483647","+","1")
    assert !proof.f25.wraps("2147483647","-","1")
    assert proof.f26.is_same("x")
    assert proof.f27.has_word("λfoo漢","foo")
    assert !proof.f27.has_word("afoo_","foo")
}
''')
(w/'cases.json').write_text(json.dumps(cases,ensure_ascii=False,indent=2)+'\n');(w/'drafts.json').write_text(json.dumps(records,indent=2)+'\n');print('drafts',len(records),'cases',len(cases))
