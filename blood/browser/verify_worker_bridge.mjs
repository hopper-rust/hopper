// Actual served JS/WASM bridge through a loopback listener in Node's WASM engine.
// The unchanged worker's method signatures are exercised without external fetch.
import fs from "node:fs";
import assert from "node:assert/strict";
import crypto from "node:crypto";
const [base,jarPath,codeJarPath] = process.argv.slice(2);
const origin=new URL(base).origin;
assert.equal(new URL(base).hostname,"127.0.0.1");
globalThis.location={href:origin+"/web/check-worker.js",origin};
const js=await (await fetch(origin+"/web/hopper_web.js")).text();
const m=await import("data:text/javascript;base64,"+Buffer.from(js).toString("base64"));
await m.default({module_or_path:"/web/hopper_web_bg.wasm"});
const library=await (await fetch(origin+"/api/library/full")).text();
const checker=new m.Checker(library);
const parsedLibrary=JSON.parse(library);
assert(Array.isArray(parsedLibrary)&&parsedLibrary.length>0);
const libraryStats=await (await fetch(origin+"/api/library")).json();
assert.equal(libraryStats.entries,parsedLibrary.length);
assert.equal(checker.entries(),parsedLibrary.length);
if(process.env.HOPPER_EXPECTED_LIBRARY_ENTRIES) {
  assert.equal(checker.entries(),Number(process.env.HOPPER_EXPECTED_LIBRARY_ENTRIES));
}
assert.equal(m.slug("https://modrinth.com/mod/small"),"small");
assert.equal(m.project_url("small"),"https://api.modrinth.com/v2/project/small");
const jar=new Uint8Array(fs.readFileSync(jarPath));
const project=JSON.stringify({project_type:"mod",slug:"small",title:"Small",icon_url:"https://cdn.modrinth.com/icon.png",license:{id:"MIT"},source_url:"https://github.com/a/b",loaders:["fabric"],game_versions:["26.3"]});
const versions=JSON.stringify([{id:"smallv1",version_number:"1.0",loaders:["fabric"],game_versions:["26.3"],files:[{primary:true,filename:"small.jar",url:"https://cdn.modrinth.com/data/small.jar",size:jar.length,hashes:{sha512:crypto.createHash("sha512").update(jar).digest("hex")}}]}]);
assert(JSON.parse(checker.start(project,"small",undefined,false)).versions_url.startsWith("https://api.modrinth.com/v2/project/small/version"));
assert.equal(JSON.parse(checker.pick(project,"small",versions,undefined)).file_name,"small.jar");
const checked=JSON.parse(checker.check(project,"small",versions,undefined,jar,false));
assert.equal(checked.report.verdict,"fully_portable");
const starter=checker.port(project,"small",versions,undefined,jar,"horizon","",false);
assert.equal(starter.name,"small-horizon.zip");
assert.equal(Buffer.from(starter.bytes).subarray(0,4).toString("hex"),"504b0304");
assert.equal(starter.scope,"upstream_original_Rust_TODO_scaffold");
assert.equal(starter.port_verified,false);
starter.free();
if(codeJarPath){
  const codeJar=new Uint8Array(fs.readFileSync(codeJarPath));
  const selected=JSON.parse(versions);
  selected[0].files[0].size=codeJar.length;
  selected[0].files[0].hashes.sha512=crypto.createHash("sha512").update(codeJar).digest("hex");
  const scaffold=checker.port(project,"small",JSON.stringify(selected),undefined,codeJar,"horizon","",false);
  assert.equal(scaffold.scope,"upstream_original_Rust_TODO_scaffold");
  assert.equal(scaffold.port_verified,false);
  assert.equal(Buffer.from(scaffold.bytes).subarray(0,4).toString("hex"),"504b0304");
  scaffold.free();
}
assert.throws(()=>checker.port(),/needs original project/);
console.log("PASS HTTP-served Blood WASM, "+checker.entries().toLocaleString("en-US")+" library entries, original worker check, resource-only starter"+(codeJarPath?" and known direct Flow/key-capable code-bearing starter":"")+" call shapes");
