#!/usr/bin/env node
// Compare full JSON Checker's original web report path on actual WASM with the
// unmodified Rust mod_page implementation. Entire QA corpus is generated in a
// temporary directory, never executed or downloaded. Keep safety refusals explicit.
import fs from "node:fs";
import path from "node:path";
import os from "node:os";
import crypto from "node:crypto";
import assert from "node:assert/strict";
import {fileURLToPath} from "node:url";
import {execFileSync} from "node:child_process";
import {BrowserBlood} from "./hopper_browser.mjs";

const [wasmPath, libraryDir, pickerOracle, reportOracle, output] = process.argv.slice(2);
assert(output,"usage: verify_checked_corpus.mjs MODULE.wasm LIBRARY_DIR PICKER_ORACLE REPORT_ORACLE OUTPUT.json");
const here=path.dirname(fileURLToPath(import.meta.url));
const bytes=fs.readFileSync(wasmPath);
assert.deepEqual(WebAssembly.Module.imports(new WebAssembly.Module(bytes)),[]);
const libraryJson=execFileSync(pickerOracle,["library",libraryDir],{encoding:"utf8",maxBuffer:20<<20});
const library=JSON.parse(libraryJson);
const blood=await BrowserBlood.fromBytes(bytes);
const checker=blood.checker(libraryJson);
assert.equal(checker.entries(),library.length);
const combined=fs.readFileSync(path.join(here,"hopper_browser.mjs"),"utf8")+fs.readFileSync(path.join(here,"upstream_bridge.mjs"),"utf8");
globalThis.location={origin:"https://local.invalid",href:"https://local.invalid/web/check-worker.js"};
const fetchOriginal=globalThis.fetch;
let moduleFetches=0;
globalThis.fetch=async url=>{
  assert.equal(String(url),"https://local.invalid/web/hopper_web_bg.wasm");
  moduleFetches++;
  return new Response(bytes);
};
const bridge=await import("data:text/javascript;base64,"+Buffer.from(combined).toString("base64"));
try{await bridge.default({module_or_path:"/web/hopper_web_bg.wasm"});}finally{globalThis.fetch=fetchOriginal;}
assert.equal(moduleFetches,1);
const worker=new bridge.Checker(libraryJson);
assert.equal(worker.entries(),library.length);
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"hopper-browser-report-"));
const equal=(a,b)=>{try{assert.deepEqual(a,b);return true;}catch{return false;}};
const result=(f)=>{try{return {ok:true,value:f()};}catch(error){return {ok:false,error:error.message};}};
const summaries=[];
const differences=[];
try {
  const fixtureScript=path.join(tmp,"fixtures.py");
  fs.copyFileSync(path.join(here,"../qa/fixtures.py"),fixtureScript);
  execFileSync("python3",[fixtureScript]);
  const folder=path.join(tmp,"fixtures");
  const manifest=JSON.parse(fs.readFileSync(path.join(folder,"manifest.json"),"utf8"));
  const cases=[];
  function add(name,spec,guard,alter){
    const jar=path.join(folder,spec.path),fileData=fs.readFileSync(jar);
    const project={project_type:"mod",slug:"qa-fixture",title:"Browser QA 🧪",license:{id:spec.spdx},icon_url:null,source_url:"https://github.com/qa/fixture",loaders:["fabric","neoforge"],game_versions:["26.3","26.4.1"]};
    const file={primary:true,filename:"Fixture.jar",url:"https://cdn.modrinth.com/data/qa/fixture.jar",size:fileData.length,hashes:{sha512:crypto.createHash("sha512").update(fileData).digest("hex")}};
    const row={name,project,slug:"qa-fixture",versions:[{id:"qav1",version_number:"1.0",loaders:["fabric","neoforge"],game_versions:["26.3","26.4.1"],files:[file]}],game:"26.4.1",private:spec.private,jar,guard};
    if(alter)alter(row,file);
    cases.push(row);
  }
  for(const [name,spec] of Object.entries(manifest)){
    const conflict=name==="license_conflict_metadata"||name==="license_conflict_file";
    add(name,spec,conflict?"embedded_license":undefined);
  }
  for(const name of ["data_recipe","data_translation","data_loot_modifiers","data_unknown_folder","fabric_known_api","bundle_same_mod","mixin_game"])
    add("private:"+name,{...manifest[name],spdx:"LicenseRef-QA",private:true});
  add("public_opt_in:recipe",{...manifest.data_recipe,private:true});
  add("no_game_filter",manifest.data_recipe,undefined,row=>delete row.game);
  add("blank_game_filter",manifest.data_recipe,undefined,row=>row.game=" ");
  add("invalid_game",manifest.data_recipe,undefined,row=>row.game="bad/version");
  add("absent_digest",manifest.data_recipe,"integrity",(row,file)=>delete file.hashes);
  add("wrong_digest",manifest.data_recipe,"integrity",(row,file)=>file.hashes.sha512="f".repeat(128));
  add("wrong_size",manifest.data_recipe,"integrity",(row,file)=>file.size++);
  add("closed_private",{...manifest.data_recipe,spdx:"All rights reserved",private:true});
  add("custom_without_opt_in",{...manifest.data_recipe,spdx:"LicenseRef-QA",private:false});
  add("raw:malformed_project",manifest.data_recipe,undefined,row=>Object.assign(row,{project_json:"{",probe_pick:true,direct_check:true}));
  add("raw:invalid_game_beats_malformed_project",manifest.data_recipe,undefined,row=>Object.assign(row,{project_json:"{",game:"bad/version",probe_pick:true}));
  add("raw:wrong_project_beats_malformed_versions",manifest.data_recipe,undefined,row=>Object.assign(row,{project_json:JSON.stringify({...row.project,project_type:"modpack"}),versions_json:"{",probe_pick:true,direct_check:true}));
  add("raw:malformed_versions",manifest.data_recipe,undefined,row=>Object.assign(row,{versions_json:"[",probe_pick:true,direct_check:true}));
  add("raw:valid_whitespace",manifest.data_recipe,undefined,row=>Object.assign(row,{project_json:" \n"+JSON.stringify(row.project)+"\t",versions_json:"\n"+JSON.stringify(row.versions)+"\r",probe_pick:true}));
  const libPath=path.join(tmp,"library.json"),specPath=path.join(tmp,"cases.json");
  fs.writeFileSync(libPath,libraryJson);
  fs.writeFileSync(specPath,JSON.stringify(cases));
  const original=JSON.parse(execFileSync(reportOracle,[libPath,specPath],{encoding:"utf8",maxBuffer:20<<20}));
  for(let i=0;i<cases.length;i++){
    const q=cases[i],r=original[i],data=new Uint8Array(fs.readFileSync(q.jar));
    const raw=q.name.startsWith("raw:");
    const projectJson=q.project_json??JSON.stringify(q.project),versionsJson=q.versions_json??JSON.stringify(q.versions);
    const start=result(()=>{const value=raw?checker.startOriginal(projectJson,q.slug,q.game,q.private):checker.start(q.project,q.slug,q.game,q.private);return value.report?{report:value.report.checked}:value;});
    const webStart=result(()=>JSON.parse(worker.start(projectJson,q.slug,q.game,q.private)));
    const row={case:q.name,start_exact:equal(start,r.start),bridge_start_exact:equal(webStart,start),outcome:null};
    if(!row.start_exact||!row.bridge_start_exact)differences.push({case:q.name,stage:"start",rust:r.start,blood:start,web:webStart});
    if(r.pick!==null){
      const pick=result(()=>checker.pickOriginal(projectJson,q.slug,versionsJson,q.game));
      const webPick=result(()=>JSON.parse(worker.pick(projectJson,q.slug,versionsJson,q.game)));
      row.pick_exact=equal(pick,r.pick)&&equal(webPick,r.pick);
      if(!row.pick_exact)differences.push({case:q.name,stage:"pick",rust:r.pick,blood:pick,web:webPick});
    }
    if(r.check!==null){
      let envelope;
      const checked=result(()=>{envelope=raw?checker.checkOriginal(projectJson,q.slug,versionsJson,q.game,data,q.private):checker.check(q.project,q.slug,q.versions,q.game,data,q.private);return envelope.checked;});
      const web=result(()=>JSON.parse(worker.check(projectJson,q.slug,versionsJson,q.game,data,q.private)));
      row.bridge_exact=equal(web,checked);
      if(!row.bridge_exact)differences.push({case:q.name,stage:"bridge",blood:checked,web});
      if(envelope){assert.equal(envelope.evidence.sha512_verified,true);assert.equal(envelope.evidence.port_verified,false);}
      if(equal(checked,r.check)){row.outcome=checked.ok?"exact_report":"exact_refusal";if(!checked.ok)row.blood_error=checked.error;}
      else if(!checked.ok&&!r.check.ok&&["bad_fabric_json","bad_neoforge_toml","metadata_nested","metadata_size"].includes(q.name)){
        row.outcome="different_refusal_text";row.rust_error=r.check.error;row.blood_error=checked.error;
      }
      else if(q.guard==="embedded_license"&&r.check.ok&&!checked.ok&&/license|all rights reserved/i.test(checked.error)){
        row.outcome="stronger_embedded_license_refusal";row.blood_error=checked.error;
      }else if(q.guard==="integrity"&&r.check.ok&&!checked.ok&&/SHA-512|file size/i.test(checked.error)){
        row.outcome="stronger_integrity_refusal";row.blood_error=checked.error;
      }else{row.outcome="unexpected_difference";differences.push({case:q.name,stage:"check",rust:r.check,blood:checked});}
    }else row.outcome=start.ok?"stopped_before_jar":"start_refusal";
    if(raw&&q.direct_check&&!r.check?.ok){
      // Malformed Modrinth metadata must refuse before starter generation too.
      const port=result(()=>worker.port(projectJson,q.slug,versionsJson,q.game,data,"horizon","",q.private));
      row.starter_refusal_exact=equal(port,r.check);
      if(!row.starter_refusal_exact)differences.push({case:q.name,stage:"port",rust_version_error:r.check,web:port});
    }
    summaries.push(row);
  }
} finally{checker.free();worker.free();fs.rmSync(tmp,{recursive:true,force:true});}
const tally=Object.fromEntries([...new Set(summaries.map(r=>r.outcome))].map(k=>[k,summaries.filter(r=>r.outcome===k).length]));
const report={node:process.version,wasm_sha256:crypto.createHash("sha256").update(bytes).digest("hex"),library_entries:library.length,imports:0,
  synthetic_cases:summaries.length,identical_start_responses:summaries.filter(r=>r.start_exact).length,
  bridge_start_and_check_matches:summaries.filter(r=>r.bridge_start_exact&&r.bridge_exact!==false).length,
  exact_raw_metadata_picks:summaries.filter(r=>r.pick_exact).length,exact_raw_metadata_starter_refusals:summaries.filter(r=>r.starter_refusal_exact).length,
  outcomes:tally,cases:summaries,differences};
fs.writeFileSync(output,JSON.stringify(report,null,2)+"\n");
console.log(JSON.stringify({...report,cases:undefined,differences:differences.map(d=>[d.case,d.stage])},null,2));
// Avoid a misleading pass if every fixture is accidentally rejected early.
if(differences.length||tally.exact_report!==36||tally.stronger_integrity_refusal!==3||tally.stronger_embedded_license_refusal!==2)process.exitCode=1;
