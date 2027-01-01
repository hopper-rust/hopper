import fs from "node:fs";
import assert from "node:assert/strict";
import { BrowserBlood } from "./hopper_browser.mjs";
const [wasm,library,capture,jar,out,mode="success"]=process.argv.slice(2);
const q=JSON.parse(fs.readFileSync(capture,"utf8"));
const b=await BrowserBlood.fromBytes(fs.readFileSync(wasm));
const checker=b.checker(fs.readFileSync(library,"utf8"));
const bytes=new Uint8Array(fs.readFileSync(jar));
const invoke=()=>checker.portOriginal(q.project,q.slug,q.versions,q.game,bytes,q.target,q.build,!!q.private);
if(mode==="refuse") {assert.throws(invoke);console.log("REFUSED");}
else {
  const value=invoke();
  assert.equal(value.port_verified,false);
  assert.equal(value.scope,"upstream_original_Rust_TODO_scaffold");
  assert(value.name.endsWith(".zip"));
  fs.writeFileSync(out,value.bytes);value.free();console.log(value.name);
}
