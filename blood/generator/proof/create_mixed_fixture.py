#!/usr/bin/env python3
"""Create deterministic original synthetic MIT resource fixture; no game assets copied."""
import argparse,hashlib,json,struct,zipfile,zlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def js(x):return json.dumps(x,separators=(',',':')).encode()
def chunk(name,data):return struct.pack('>I',len(data))+name+data+struct.pack('>I',zlib.crc32(name+data)&0xffffffff)
def fixture(license):
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',16,16,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(b'\0'+bytes([214,51,47,255])*16 for _ in range(16))))+chunk(b'IEND',b'')
    meta={'schemaVersion':1,'id':'mixed_demo','version':'1.0.0','name':'Synthetic resource fixture','authors':['Hopper test fixture'],'license':'MIT','depends':{'minecraft':'>=26.4.1'}}
    return {'fabric.mod.json':js(meta),'LICENSE':license,'pack.mcmeta':js({'pack':{'min_format':104,'max_format':129,'description':'Synthetic mixed pack'}}),'data/mixed_demo/recipe/apple.json':js({'type':'minecraft:crafting_shapeless','ingredients':['minecraft:gold_ingot'],'result':{'id':'minecraft:apple','count':1}}),'assets/mixed_demo/lang/en_us.json':js({'item.minecraft.apple':'Test Apple'}),'assets/mixed_demo/textures/item/apple.png':png,'assets/mixed_demo/models/item/apple.json':js({'parent':'minecraft:item/generated','textures':{'layer0':'mixed_demo:item/apple'}}),'assets/minecraft/items/apple.json':js({'model':{'type':'minecraft:model','model':'mixed_demo:item/apple'}})}
def write_jar(path,entries):
    with zipfile.ZipFile(path,'x',zipfile.ZIP_DEFLATED) as z:
        for p,b in sorted(entries.items()):
            i=zipfile.ZipInfo(p,(2026,12,31,23,6,12));i.compress_type=zipfile.ZIP_DEFLATED;i.create_system=3;i.external_attr=0x1800000;z.writestr(i,b)
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('output',type=Path);ap.add_argument('--license',type=Path,default=ROOT/'LICENSE');a=ap.parse_args();write_jar(a.output,fixture(a.license.read_bytes()));print(hashlib.sha512(a.output.read_bytes()).hexdigest())
