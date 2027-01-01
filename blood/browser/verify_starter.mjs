import fs from "node:fs";
import assert from "node:assert/strict";
import { BrowserBlood } from "./hopper_browser.mjs";
const [wasm,library,capture,jar,out,mode="success"]=process.argv.slice(2);
const source=JSON.parse(fs.readFileSync(capture,"utf8"));
const b=await BrowserBlood.fromBytes(fs.readFileSync(wasm));
const checker=b.checker(fs.readFileSync(library,"utf8"));
const bytes=new Uint8Array(fs.readFileSync(jar));
const run=()=>checker.port(source.project,source.slug,source.versions,source.game,bytes,source.target,source.build,!!source.private);
if(mode==="refusal"){
    assert.throws(run);
    console.log("PASS refused unsupported starter");
}else{
    const result=run();
    assert(result.name.endsWith(".zip")&&result.scope===(mode==="gaps"?"mapped_Fabric_Rust_TODO_scaffold_with_gaps":mode==="code"?"known_direct_Fabric_hook_Rust_TODO_scaffold":mode==="private"?"private_Rust_TODO_scaffold_no_copied_content":mode==="empty"?"empty_public_MIT_Fabric_Rust_TODO_scaffold":mode==="open"?"open_license_Fabric_Rust_TODO_scaffold":"resource_only_public_MIT_Fabric_Rust_source")&&!result.port_verified);
    assert.equal(Buffer.from(result.bytes).subarray(0,4).toString("hex"),"504b0304");
    fs.writeFileSync(out,result.bytes);
    result.free();
    console.log(result.name);
}
