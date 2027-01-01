#!/usr/bin/env node
// Run the actual release WASM, original-compatibility JS methods, and the
// unchanged Rust web selection policy. All inputs are synthetic/local; no JAR
// downloads or game execution. Compare legacy stateless and retained WASM paths.
import assert from "node:assert/strict";
import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import {execFileSync} from "node:child_process";
import {performance} from "node:perf_hooks";
import {fileURLToPath} from "node:url";
import {BrowserBlood} from "./hopper_browser.mjs";

const [wasmPath,jarPath,libraryDir,rustOracle]=process.argv.slice(2);
if(!rustOracle)throw new Error("usage: verify_retained_library.mjs MODULE.wasm FIXTURE.jar LIBRARY_DIR RUST_ORACLE");
const bytes=fs.readFileSync(wasmPath);
assert.deepEqual(WebAssembly.Module.imports(new WebAssembly.Module(bytes)),[]);
const module=await BrowserBlood.fromBytes(bytes);
// Deliberately undersized open output must report required capacity and never
// leave a usable unreported handle. The normal API allocates a larger buffer.
const e=module.e;
const p=e.blood_alloc(2,16)>>>0,o=e.blood_alloc(1,16)>>>0;
new Uint8Array(e.memory.buffer,p,2).set(new TextEncoder().encode("[]"));
assert(e.hopper_browser_library_open(p,2,o,1)<0);
e.blood_free(o,1);e.blood_free(p,2);
assert.equal(module.closeLibrary(0n),false);
const libraryJSON=execFileSync(rustOracle,["library",libraryDir],{encoding:"utf8",maxBuffer:20<<20});
const library=JSON.parse(libraryJSON);
assert(library.length>1000);
const jar=new Uint8Array(fs.readFileSync(jarPath));
const sha512=crypto.createHash("sha512").update(jar).digest("hex");
const project={project_type:"mod",slug:"small",title:"Small",license:{id:"MIT"},loaders:["fabric","neoforge"],game_versions:["26.3","26.4.1"]};
const file={primary:true,filename:"small.jar",url:"https://cdn.modrinth.com/data/small.jar",size:jar.length,hashes:{sha512}};
const versions=[{id:"one",version_number:"1.0",loaders:["fabric"],game_versions:["26.3"],files:[file]},
                {id:"two",version_number:"2.0",loaders:["neoforge"],game_versions:["26.4.1"],files:[file]}];
const custom={...project,license:{id:"LicenseRef-Custom"}};
const closed={...project,license:{id:"ARR"}};
const q={project,slug:"small",versions,game:"26.3"};
const stateless={op:"check",...q,private:false};
const raw=()=>module.call({...stateless,library},jar);
const started=performance.now();
const ck=module.checker(libraryJSON);
const openMs=performance.now()-started;
assert.equal(ck.entries(),library.length);
const retained=()=>ck.check(project,"small",versions,"26.3",jar);
const first=retained();
assert.deepEqual(first,raw());
assert.equal(first.evidence.sha512_verified,true);
assert.equal(first.evidence.port_verified,false);
const independent=module.checker([]);
assert.equal(independent.entries(),0);
assert.equal(ck.entries(),library.length);
independent.free();independent.free();
assert.throws(()=>independent.entries(),/closed/);
assert.deepEqual(first,retained());

// Repeated and standalone choices are pure, including private metadata. No
// check or starter may use a gated license without its explicit private flag.
assert(ck.start(custom,"small","26.3",true).versions_url);
assert(ck.start(closed,"small","26.3",true).report);
assert.throws(()=>ck.pick(custom,"small",versions,"26.3"),/license stops/);
assert.throws(()=>ck.pick(closed,"small",versions,"26.3",true),/license stops/);
assert.throws(()=>ck.check(closed,"small",versions,"26.3",jar,true),/license stops/);
assert.throws(()=>ck.portOriginal(closed,"small",versions,"26.3",jar,"horizon","",true),/license stops/);
assert.throws(()=>ck.check(custom,"small",versions,"26.3",jar,false),/license stops/);
assert.throws(()=>ck.portOriginal(custom,"small",versions,"26.3",jar,"horizon","",false),/license stops/);
const cases=[q,{...q,game:"26.4.1"},{...q,game:null},{...q,game:" "},{...q,project:custom},
  {...q,project:closed},{...q,project:custom,game:"26.4.1"},{...q,project:custom},
  {...q,game:"0.0"},{...q,versions:[]},{...q,versions:[{...versions[0],files:[]}]},
  {...q,versions:[{...versions[0],files:[{...file,url:"https://example.invalid/file"}]}]},
  {...q,versions:[{...versions[0],id:"bad/id"}]},
  {...q,versions:[{...versions[0],files:[{...file,size:201<<20}]}]}];
// The actual concatenated compatibility bridge must also match these rows,
// even when no prior start call, a different start, or a repeated pick exists.
// Its module fetch is injected with the same real local WASM bytes; no external
// network or synthetic module is used.
const here=path.dirname(fileURLToPath(import.meta.url));
globalThis.location={origin:"https://local.invalid",href:"https://local.invalid/web/check-worker.js"};
const savedFetch=globalThis.fetch;
let moduleFetches=0;
globalThis.fetch=async url=>{
  assert.equal(String(url),"https://local.invalid/web/hopper_web_bg.wasm");
  moduleFetches++;
  return new Response(bytes);
};
const combined=fs.readFileSync(path.join(here,"hopper_browser.mjs"),"utf8")+fs.readFileSync(path.join(here,"upstream_bridge.mjs"),"utf8");
const bridge=await import("data:text/javascript;base64,"+Buffer.from(combined).toString("base64"));
try{await Promise.all([bridge.default({module_or_path:"/web/hopper_web_bg.wasm"}),bridge.default({module_or_path:"/web/hopper_web_bg.wasm"})]);}finally{globalThis.fetch=savedFetch;}
assert.equal(moduleFetches,1);
const compatibility=new bridge.Checker("[]");
assert.equal(compatibility.entries(),0);
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"hopper-browser-pick-"));
try {
  const input=path.join(tmp,"cases.json");fs.writeFileSync(input,JSON.stringify(cases));
  const rust=JSON.parse(execFileSync(rustOracle,["pick",input],{encoding:"utf8"}));
  const actual=cases.map(x=>{try{return {ok:true,value:ck.pickOriginal(x.project,x.slug,x.versions,x.game)};}
    catch(e){return {ok:false,error:e.message};}});
  assert.deepEqual(actual,rust);
  assert(JSON.parse(compatibility.start(JSON.stringify(custom),"small","26.4.1",true)).versions_url);
  assert(JSON.parse(compatibility.start(JSON.stringify(closed),"small","26.3",false)).report);
  const wrapped=cases.map(x=>{try{return {ok:true,value:JSON.parse(compatibility.pick(JSON.stringify(x.project),x.slug,JSON.stringify(x.versions),x.game))};}
    catch(e){return {ok:false,error:e.message};}});
  assert.deepEqual(wrapped,rust);
  compatibility.free();
  assert.throws(()=>compatibility.pick(JSON.stringify(project),"small",JSON.stringify(versions),"26.3"),/closed/);
} finally{fs.rmSync(tmp,{recursive:true,force:true});}

// Both target starter zip bytes match the legacy stateless path exactly.
for(const target of ["horizon","sunrise"]){
  const rawStarter=module.call({op:"port_original",...q,target,build:"",private:false,library},jar);
  const cached=ck.portOriginal(project,"small",versions,"26.3",jar,target,"",false);
  assert.equal(cached.name,rawStarter.name);
  assert.equal(cached.scope,rawStarter.scope);
  assert.equal(cached.port_verified,false);
  assert.deepEqual(Buffer.from(cached.bytes),Buffer.from(rawStarter.bytes_b64,"base64"));
  cached.free();
}
const tampered=jar.slice();tampered[tampered.length-1]^=1;
assert.throws(()=>ck.check(project,"small",versions,"26.3",tampered),/SHA-512 mismatch/);

// Time repeated identical single-jar checks in one release WASM instance.
// Opening the retained index is separately measured, not hidden in warm samples.
const timings={stateless:[],retained:[]};
for(let i=0;i<2;i++){assert.deepEqual(first,raw());assert.deepEqual(first,retained());}
for(let i=0;i<7;i++)for(const [name,run] of i%2?[["stateless",raw],["retained",retained]]:[["retained",retained],["stateless",raw]]){
  const t=performance.now();const result=run();timings[name].push(performance.now()-t);assert.deepEqual(result,first);
}
const p50=a=>[...a].sort((x,y)=>x-y)[Math.floor(a.length/2)];
const handle=ck.handle;
ck.free();ck.free();
assert.throws(()=>retained(),/closed/);
assert.equal(module.closeLibrary(handle),false);
assert.throws(()=>module.call(stateless,jar,handle),/Invalid or closed browser library/);
const replacement=module.checker(library);
assert.notEqual(replacement.handle,handle);
assert.deepEqual(first,replacement.check(project,"small",versions,"26.3",jar));
replacement.free();
console.log(JSON.stringify({node:process.version,architecture:process.arch,cpu:os.cpus()[0].model,
  fixture_bytes:jar.length,fixture_sha512:sha512,wasm_sha256:crypto.createHash("sha256").update(bytes).digest("hex"),
  library_entries:library.length,wasm_bytes:bytes.length,imports:0,
  rust_picker_cases:cases.length,compatibility_picker_cases:cases.length,exact_check_and_starter_targets:2,stale_handle_refused:true,
  license_and_digest_guards:true,library_open_ms:openMs,samples_ms:timings,
  p50_ms:{stateless:p50(timings.stateless),retained:p50(timings.retained)},
  retained_request_bytes:Buffer.byteLength(JSON.stringify(stateless)),
  stateless_request_bytes:Buffer.byteLength(JSON.stringify({...stateless,library}))},null,2));
