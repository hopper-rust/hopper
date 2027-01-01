#!/usr/bin/env python3
"""Original synthetic fixture of explicit Horizon registry and modern vanilla data codecs."""
import argparse,hashlib
from pathlib import Path
from create_mixed_fixture import fixture,write_jar,js
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def expanded(license):
    id='expanded_demo';a=f'assets/{id}/';d=f'data/{id}/';token=f'{id}:token';block=f'{id}:glowstone_sample'
    img=fixture(license)['assets/mixed_demo/textures/item/apple.png']
    r={'fabric.mod.json':js({'schemaVersion':1,'id':id,'version':'1.0.0','name':'Expanded Resource Fixture','authors':['Hopper test fixture'],'license':'MIT','depends':{'minecraft':'>=26.4.1'}}),'LICENSE':license,'pack.mcmeta':js({'pack':{'min_format':104,'max_format':129,'description':'Expanded schema fixture'}})}
    def add(path,obj):r[path]=js(obj)
    add(d+'horizon/item/token.json',{'template':'minecraft:stick','max_stack_size':16,'rarity':'uncommon','without_mod':'minecraft:stick'})
    add(d+'horizon/block/glowstone_sample.json',{'template':'minecraft:calcite','properties':{'hardness':1.5,'light':6},'item':True,'without_mod':'minecraft:calcite'})
    add(a+'lang/en_us.json',{f'item.{id}.token':'Fixture Token',f'block.{id}.glowstone_sample':'Fixture Luminous Calcite'})
    r[a+'textures/item/token.png']=img
    add(a+'models/item/token.json',{'parent':'minecraft:item/generated','textures':{'layer0':id+':item/token'}})
    add(a+'models/block/glowstone_sample.json',{'parent':'minecraft:block/cube_all','textures':{'all':'minecraft:block/calcite'}})
    add(a+'items/token.json',{'model':{'type':'minecraft:model','model':id+':item/token'}})
    add(a+'items/glowstone_sample.json',{'model':{'type':'minecraft:model','model':id+':block/glowstone_sample'}})
    add(a+'blockstates/glowstone_sample.json',{'variants':{'':{'model':id+':block/glowstone_sample'}}})
    add(d+'loot_table/blocks/glowstone_sample.json',{'type':'minecraft:block','pools':[{'condition':{'type':'minecraft:survives_explosion'},'entries':[{'type':'minecraft:item','name':block}],'rolls':1}],'random_sequence':id+':blocks/glowstone_sample'})
    add(d+'tags/item/materials.json',{'replace':False,'values':[token,'minecraft:iron_ingot']})
    add(d+'tags/item/nested.json',{'values':['#'+id+':materials']})
    add('data/c/tags/item/hopper_sample.json',{'values':['#'+id+':nested']})
    add('data/minecraft/tags/block/mineable/pickaxe.json',{'replace':False,'values':[block]})
    add(d+'tags/block/sample.json',{'values':[block,'#minecraft:mineable/pickaxe']})
    for typ,inp,out,cat,time in [('smelting','minecraft:iron_ingot',token,'misc',200),('blasting','minecraft:iron_ingot',token,'misc',100),('smoking','minecraft:potato','minecraft:baked_potato','food',100),('campfire_cooking','minecraft:potato','minecraft:baked_potato','food',600)]:
        add(d+'recipe/'+typ+'.json',{'type':'minecraft:'+typ,'ingredient':inp,'result':{'id':out},'category':cat,'experience':0.25,'cookingtime':time})
    add(d+'recipe/stonecutting.json',{'type':'minecraft:stonecutting','ingredient':'minecraft:calcite','result':{'id':block,'count':1}})
    add(d+'recipe/shapeless.json',{'type':'minecraft:crafting_shapeless','ingredients':['#c:hopper_sample','minecraft:calcite'],'result':{'id':block}})
    add(d+'recipe/shaped.json',{'type':'minecraft:crafting_shaped','pattern':['TT'],'key':{'T':token},'result':{'id':'minecraft:stick'}})
    add(d+'recipe/smithing.json',{'type':'minecraft:smithing_transform','template':'minecraft:netherite_upgrade_smithing_template','base':'minecraft:diamond_axe','addition':'minecraft:netherite_ingot','result':{'id':'minecraft:netherite_axe'}})
    add(d+'recipe/transmute.json',{'type':'minecraft:crafting_transmute','input':'minecraft:stick','material':'minecraft:red_dye','result':{'id':token}})
    return r
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('output',type=Path);ap.add_argument('--license',type=Path,default=ROOT/'LICENSE');a=ap.parse_args();write_jar(a.output,expanded(a.license.read_bytes()));print(hashlib.sha512(a.output.read_bytes()).hexdigest())
