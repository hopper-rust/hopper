import fs from "node:fs";
import assert from "node:assert/strict";
import crypto from "node:crypto";
import os from "node:os";
import path from "node:path";
import {execFileSync} from "node:child_process";
import { BrowserBlood } from "./hopper_browser.mjs";

const [wasmPath, jarPath, libraryPath, rustOracle] = process.argv.slice(2);
const wasm=fs.readFileSync(wasmPath);
const module=new WebAssembly.Module(wasm);
assert.deepEqual(WebAssembly.Module.imports(module),[]);
const b=await BrowserBlood.fromBytes(wasm);
assert.equal(b.slug("https://modrinth.com/mod/sodium"),"sodium");
assert.equal(b.slug("https://example.invalid/sodium"),null);
assert.equal(b.project_url("sodium"),"https://api.modrinth.com/v2/project/sodium");
const library=libraryPath?JSON.parse(fs.readFileSync(libraryPath,"utf8")):[];
const ck=b.checker(library);
assert.equal(ck.entries(),library.length);
const jar=new Uint8Array(fs.readFileSync(jarPath));
const sha512=crypto.createHash("sha512").update(jar).digest("hex");
const project={project_type:"mod",slug:"small",title:"Small",icon_url:"https://cdn.modrinth.com/icon.png",license:{id:"MIT"},source_url:"https://github.com/a/b",loaders:["fabric"],game_versions:["26.3"]};
const versions=[{id:"smallv1",version_number:"1.0",loaders:["fabric"],game_versions:["26.3"],files:[{primary:true,filename:"small.jar",url:"https://cdn.modrinth.com/data/small.jar",size:jar.length,hashes:{sha512}}]}];
assert.equal(ck.start(project,"small",undefined).versions_url,"https://api.modrinth.com/v2/project/small/version?loaders=%5B%22fabric%22,%22neoforge%22%5D&include_changelog=false");
assert.equal(ck.pick(project,"small",versions,undefined).file_name,"small.jar");
const checked=ck.check(project,"small",versions,undefined,jar);
assert.equal(checked.checked.report.verdict,"fully_portable");
assert.equal(checked.evidence.sha512_verified,true);
assert.equal(checked.evidence.port_verified,false);
const tampered=jar.slice();tampered[tampered.length-1]^=1;
assert.throws(()=>ck.check(project,"small",versions,undefined,tampered),/SHA-512 mismatch/);
const denied={...project,license:{id:"All-Rights-Reserved"}};
const stopped=ck.start(denied,"small",undefined).report;
assert.equal(stopped.checked.report.verdict,"cant_port");
assert.equal(stopped.evidence.sha512_verified,false);
assert.throws(()=>ck.pick(denied,"small",versions,undefined),/license stops/);
assert.throws(()=>ck.port(),/needs original project/);
assert.equal(b.slug("sodium"),"sodium");
let rustMatches=0;
if (rustOracle) {
  const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"hopper-browser-oracle-"));
  try {
    const input=path.join(tmp,"cases.json");
    fs.writeFileSync(input,JSON.stringify([{project,versions,slug:"small",jar:path.resolve(jarPath)},{project:denied,versions:[],slug:"small",jar:path.resolve(jarPath)}]));
    const rs=JSON.parse(execFileSync(rustOracle,[input],{encoding:"utf8"}));
    assert.equal(rs.length,2);
    assert.equal(rs[0].ok,true);
    assert.equal(rs[1].ok,true);
    assert.deepEqual(checked.checked,rs[0].value);
    assert.deepEqual(stopped.checked,rs[1].value);
    rustMatches=2;
  } finally {fs.rmSync(tmp,{recursive:true,force:true});}
}
console.log(JSON.stringify({passed:true,imports:0,wasm_bytes:wasm.length,library_entries:ck.entries(),rustMatches,checked,stopped}));
