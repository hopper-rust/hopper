#!/usr/bin/env python3
from pathlib import Path
from io import BytesIO
import json,struct,zipfile
HERE=Path(__file__).resolve().parent
FIX=HERE/'fixtures'; FIX.mkdir(exist_ok=True)
u2=lambda i:struct.pack('>H',i)
u4=lambda i:struct.pack('>I',i)
def cls(name,owner,member):
 def txt(v):
  b=v.encode();return b'\1'+u2(len(b))+b
 return bytes.fromhex('cafebabe000000410009')+txt(name)+b'\7\0\1'+txt(owner)+b'\7\0\3'+txt(member)+txt('()V')+b'\x0c\0\5\0\6\x0a\0\4\0\7'+u2(33)+u2(2)+u2(0)*5
def annot(name,ty,fields,inject=None):
 p=[None]
 def add(b):p.append(b);return len(p)-1
 def txt(v):
  b=v.encode();return add(b'\1'+u2(len(b))+b)
 def clazz(v):return add(b'\7'+u2(txt(v)))
 def val(v):
  if isinstance(v,list):return b'['+u2(len(v))+b''.join(map(val,v))
  t,x=v
  return b'e'+u2(txt('LDist;'))+u2(txt(x)) if t=='e' else t.encode()+u2(txt(x))
 def attr(t,fs):
  b=u2(1)+u2(txt(t))+u2(len(fs))+b''.join(u2(txt(k))+val(v) for k,v in fs.items())
  return u2(txt('RuntimeVisibleAnnotations'))+u4(len(b))+b
 this=clazz(name);parent=clazz('java/lang/Object');methods=u2(0)
 if inject:methods=u2(1)+u2(0)+u2(txt('patch'))+u2(txt('()V'))+u2(1)+attr('Lorg/spongepowered/asm/mixin/injection/Inject;',{'method':inject})
 attrs=u2(1)+attr(ty,fields)
 return bytes.fromhex('cafebabe00000041')+u2(len(p))+b''.join(p[1:])+u2(33)+u2(this)+u2(parent)+u2(0)*2+methods+attrs
def jar(items,comment=b'',compression=zipfile.ZIP_DEFLATED):
 mem=BytesIO()
 with zipfile.ZipFile(mem,'w',compression) as z:
  z.comment=comment
  for path,data in items:
   info=zipfile.ZipInfo(path,date_time=(1980,1,1,0,0,0));info.compress_type=compression;z.writestr(info,data)
 return mem.getvalue()
def meta(**v):
 d=dict(id='hopper_qa_fixture',name='QA fixture',version='1.0.0',license='MIT');d.update(v);return json.dumps(d,separators=(',',':')).encode()
def mod(items=(),**v):return jar([('fabric.mod.json',meta(**v)),*items])
def neo(extras=''):return ('license = "MIT"\n[[mods]]\nmodId = "hopper_qa_fixture"\nversion = "1.0"\ndisplayName = "QA"\n'+extras+'\n').encode()
resource=('data/hopper_qa_fixture/recipe/plain.json',b'{"type":"minecraft:crafting_shapeless","ingredients":[],"result":{"id":"minecraft:stone"}}')
good=('qa/Main.class',cls('qa/Main','net/minecraft/client/Minecraft','getInstance'))
missing=('qa/Main.class',cls('qa/Main','net/minecraft/client/Minecraft','doesNotExistQA'))
other=('qa/Main.class',cls('qa/Main','com/foreignmod/Unsupported','doIt'))
ep={'entrypoints':{'main':['qa.Main']}}
fixtures={}
def add(name,b,spdx='MIT',private=False):
 p=FIX/(name+'.jar');p.write_bytes(b);fixtures[name]=dict(path=p.name,spdx=spdx,private=private)
add('data_recipe',mod([resource]))
add('data_translation',mod([('assets/hopper_qa_fixture/lang/en_us.json',b'{"hello":"world"}')],environment='client'))
add('data_unknown_folder',mod([('data/hopper_qa_fixture/unknown_mod_data/foo.json',b'{}')]))
add('data_loot_modifiers',mod([('data/hopper_qa_fixture/loot_modifiers/item.json',b'{}')]))
add('data_requires_other',mod([resource],depends={'minecraft':'>=26.1','java':'>=21','fabricloader':'*','other_mod':'*'}))
add('data_no_version',mod([resource],version=''))
add('data_bad_id',mod([resource],id='x'))
add('plain_fabric',mod())
add('fabric_known_api',mod([good],**ep))
add('fabric_unknown_api',mod([missing],**ep))
add('fabric_foreign_code',mod([other],**ep))
add('fabric_optional_code',mod([good,('qa/Compat.class',cls('qa/Compat','com/foreignmod/Unsupported','doIt'))],**ep))
add('bad_class',mod([('qa/Main.class',b'\xca\xfe')],**ep))
add('obfuscated',mod([(f'qa/{c}.class',cls('qa/'+c,'net/minecraft/client/Minecraft','getInstance')) for c in 'abcdefghijkl']))
add('mixin_game',mod([('qa/Patch.class',annot('qa/Patch','Lorg/spongepowered/asm/mixin/Mixin;',{'value':[('c','Lnet/minecraft/client/Minecraft;')]},[('s','tick()V')]))]))
add('mixin_foreign',mod([('qa/Patch.class',annot('qa/Patch','Lorg/spongepowered/asm/mixin/Mixin;',{'value':[('c','Lcom/foreignmod/Foo;')]},[('s','tick()V')]))]))
add('old_version_metadata',mod([good],depends={'minecraft':'1.21.1'}))
add('old_intermediary',mod([('qa/Main.class',cls('qa/Main','net/minecraft/class_310','method_1551'))]))
add('bad_fabric_json',jar([('fabric.mod.json',b'{ broken json'),resource]))
add('no_metadata',jar([resource]))
add('neoforge_recipe',jar([('META-INF/neoforge.mods.toml',neo()),resource]))
add('forge_legacy',jar([('META-INF/mods.toml',neo()),resource]))
add('neoforge_client',jar([('META-INF/neoforge.mods.toml',neo()),('qa/Main.class',annot('qa/Main','Lnet/neoforged/fml/common/Mod;',{'value':('s','hopper_qa_fixture'),'dist':[('e','CLIENT')]}))]))
add('bad_neoforge_toml',jar([('META-INF/neoforge.mods.toml',b'not??? toml broken')]))
add('metadata_nested',jar([('META-INF/neoforge.mods.toml',neo(extras='[many]\nx='+'['*20+'0'+']'*20))]))
add('metadata_size',jar([('fabric.mod.json',b' '*65537)]))
add('metadata_size_exact',jar([('fabric.mod.json',meta()+b' '*(65536-len(meta()))),resource]))
add('metadata_manifest_long',jar([('META-INF/neoforge.mods.toml',neo().replace(b'1.0',b'$'+b'{file.jarVersion}')),('META-INF/MANIFEST.MF',b'Manifest-Version: 1.0\nImplementation-Version: 1.5\n\n'+b' '*70000),resource]))
add('broken_zip',b'not a zip')
add('zip_long_comment',jar([('fabric.mod.json',meta())],comment=b'x'*4097))
add('zip_padded',mod([resource])+b'\0'*32)
wire=bytearray(jar([('fabric.mod.json',meta()),resource],compression=zipfile.ZIP_STORED))
begin=30+len('fabric.mod.json');wire[begin]^=1
add('zip_corrupt_entry',wire)
inner=mod([good],**ep)
add('bundle_same_mod',mod([('META-INF/jars/part.jar',inner)],jars=[{'file':'META-INF/jars/part.jar'}]))
add('bundle_bad',mod([('META-INF/jars/broken.jar',b'bad')],jars=[{'file':'META-INF/jars/broken.jar'}]))
add('license_explicit_closed',b'not a zip','All rights reserved')
add('license_custom_private',mod([resource]),'LicenseRef-QA',True)
add('license_unknown',b'not a zip','Unknown')
add('license_conflict_metadata',mod([resource],license='All rights reserved'))
add('license_conflict_file',mod([resource,('LICENSE',b'All rights reserved. You may not distribute this mod.')]))
(FIX/'manifest.json').write_text(json.dumps(fixtures,indent=2))
print('fixtures',len(fixtures))
