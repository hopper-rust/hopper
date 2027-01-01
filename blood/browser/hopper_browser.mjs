// Experimental isolated Blood WebAssembly adapter. It does not automatically fetch
// or install anything; the caller supplies the module bytes and public metadata.
const enc = new TextEncoder();
const dec = new TextDecoder("utf-8", { fatal: true });
const MAX_INPUT = 16 << 20;
const MAX_OUTPUT = 16 << 20;
const MAX_JAR = 200 << 20;
// Keep raw JSON strings for the original worker's API. Blood parses them in
// original validation order and emits a stable Modrinth diagnostic, rather
// than exposing JSON.parse's engine-specific text or eagerly parsing versions.
const originalAnswer=(key,value)=>typeof value==="string"?{[key+"_json"]:value}:{[key]:value};
// Explicit free() is deterministic. Also release abandoned Checker handles when
// the JS engine supports finalization; never call back into a trapped instance.
const retainedLibraries=typeof FinalizationRegistry==="function" ? new FinalizationRegistry(({blood,handle})=>{
  try{blood.closeLibrary(handle);}catch{}
}) : null;

export class BrowserBlood {
  static async fromBytes(bytes) {
    const {instance} = await WebAssembly.instantiate(bytes, {});
    const e = instance.exports;
    if (!(e.memory instanceof WebAssembly.Memory) ||
        typeof e.blood_alloc !== "function" || typeof e.blood_free !== "function" ||
        typeof e.hopper_browser_request !== "function" || typeof e.hopper_browser_check !== "function" ||
        typeof e.hopper_browser_library_open !== "function" || typeof e.hopper_browser_library_close !== "function" ||
        typeof e.hopper_browser_check_cached !== "function") {
      throw new Error("Unsupported Blood browser ABI");
    }
    if (typeof e.__wasm_call_ctors === "function") e.__wasm_call_ctors();
    return new BrowserBlood(e);
  }
  constructor(exports) { this.e = exports; this.usable = true; }
  call(request, jar, handle) {
    const e=this.e;
    return this.invoke(enc.encode(JSON.stringify(request)),jar,(p,n,j,jn,out,size)=>jar===undefined
      ? e.hopper_browser_request(p,n,out,size)
      : handle===undefined
        ? e.hopper_browser_check(p,n,j,jn,out,size)
        : e.hopper_browser_check_cached(handle,p,n,j,jn,out,size));
  }
  openLibrary(library) {
    const e=this.e;
    // Match the original constructor's raw library JSON and avoid a redundant
    // full parse/stringify of the several-megabyte public mapping snapshot.
    const raw=enc.encode(typeof library==="string"?library:JSON.stringify(library));
    const value=this.invoke(raw,undefined,(p,n,_j,_jn,out,size)=>e.hopper_browser_library_open(p,n,out,size));
    return {handle:BigInt(value.handle),entries:value.entries};
  }
  closeLibrary(handle) {
    if (!this.usable) return false;
    try{return this.e.hopper_browser_library_close(handle)!==0;}
    catch(err){this.usable=false;throw err;}
  }
  invoke(input,jar,callExport) {
    if (!this.usable) throw new Error("A trapped WebAssembly instance must be discarded");
    if (input.length > MAX_INPUT) throw new Error("Browser request exceeds limit");
    if (jar !== undefined && !(jar instanceof Uint8Array)) throw new Error("Expected Uint8Array JAR");
    if (jar && jar.length > MAX_JAR) throw new Error("Browser JAR exceeds limit");
    const e = this.e;
    const allocations = [];
    const allocate = (bytes, size, allowUnavailable=false) => {
      const n = Math.max(1, size);
      const p = e.blood_alloc(n, 16) >>> 0;
      if (!p && allowUnavailable) return 0;
      if (!p) throw new Error("Blood WASM allocation failed");
      allocations.push([p,n]);
      // Creating views after allocation is mandatory: allocation may grow linear memory.
      if (bytes) new Uint8Array(e.memory.buffer,p,size).set(bytes);
      return p;
    };
    let raw;
    let trapped = false;
    try {
      const p = allocate(input,input.length);
      const j = jar === undefined ? 0 : allocate(jar,jar.length);
      // Caller-owned scratch only: accepting the full bounded JAR reply on its
      // first call avoids repeating a complete scan/digest/ZIP. No retained
      // result, global token, new export or cross-call content cache exists.
      let size = jar === undefined ? 1 << 20 : MAX_OUTPUT;
      let out = allocate(null,size,size>(1<<20));
      // The published allocator answers 0 for an ordinary unavailable buffer.
      // Keep prior low-memory behavior if the larger scratch cannot be acquired.
      // A trapped export still follows the existing discard-instance policy.
      if (!out) {size=1<<20;out=allocate(null,size);}
      const invoke = () => callExport(p,input.length,j,jar?.length??0,out,size);
      let n = invoke();
      if (n < 0) {
        size = -n;
        if (size > MAX_OUTPUT) throw new Error("Blood WASM reply exceeds limit");
        out = allocate(null,size);
        n = invoke();
      }
      if (n <= 0 || n > size) throw new Error("Invalid Blood WASM reply length");
      raw = dec.decode(new Uint8Array(e.memory.buffer,out,n));
    } catch (err) {
      // Never re-enter a trapped runtime, including through its free routine.
      if (err instanceof WebAssembly.RuntimeError) { this.usable=false; trapped=true; }
      throw err;
    } finally {
      if (!trapped) {
        try { for (const [ptr,n] of allocations.reverse()) e.blood_free(ptr,n); }
        catch (err) { this.usable=false; throw err; }
      }
    }
    const reply = JSON.parse(raw);
    if (!reply.ok) throw new Error(reply.error || "Blood browser request failed");
    return reply.value;
  }
  slug(text) { return this.call({op:"slug",text}); }
  project_url(text) { return this.call({op:"project_url",text}); }
  checker(library) { return new BloodChecker(this,library); }
}
export class BloodChecker {
  constructor(blood,library) {
    this.blood=blood;
    const {handle,entries}=blood.openLibrary(library);
    this.handle=handle;
    this.count=entries;
    retainedLibraries?.register(this,{blood,handle},this);
  }
  assertOpen() {if(this.handle===undefined)throw new Error("Browser checker is closed");}
  free() {
    if(this.handle===undefined)return;
    const handle=this.handle;
    this.handle=undefined;
    retainedLibraries?.unregister(this);
    this.blood.closeLibrary(handle);
  }
  entries() { this.assertOpen();return this.count; }
  start(project,slug,game,priv=false) {
    this.assertOpen();
    const p=typeof project==="string"?JSON.parse(project):project;
    return this.blood.call({op:"start",project:p,slug,game,private:priv});
  }
  startOriginal(project,slug,game,priv=false) {
    this.assertOpen();
    return this.blood.call({op:"start",...originalAnswer("project",project),slug,game,private:priv});
  }
  pick(project,slug,versions,game,priv=false) {
    this.assertOpen();
    const p=typeof project==="string"?JSON.parse(project):project;
    const v=typeof versions==="string"?JSON.parse(versions):versions;
    return this.blood.call({op:"pick_file",project:p,slug,versions:v,game,private:priv});
  }
  pickOriginal(project,slug,versions,game) {
    this.assertOpen();
    return this.blood.call({op:"pick_original",...originalAnswer("project",project),slug,...originalAnswer("versions",versions),game});
  }
  check(project,slug,versions,game,jar,priv=false) {
    this.assertOpen();
    if (!(jar instanceof Uint8Array)) throw new Error("Expected Uint8Array JAR");
    const p=typeof project==="string"?JSON.parse(project):project;
    const v=typeof versions==="string"?JSON.parse(versions):versions;
    return this.blood.call({op:"check",project:p,slug,versions:v,game,private:priv},jar,this.handle);
  }
  checkOriginal(project,slug,versions,game,jar,priv=false) {
    this.assertOpen();
    if (!(jar instanceof Uint8Array)) throw new Error("Expected Uint8Array JAR");
    return this.blood.call({op:"check",...originalAnswer("project",project),slug,...originalAnswer("versions",versions),game,private:priv},jar,this.handle);
  }
  portOriginal(project,slug,versions,game,jar,target,build="",priv=false) {
    return this.port(project,slug,versions,game,jar,target,build,priv,true);
  }
  port(project,slug,versions,game,jar,target,build="",priv=false,original=false) {
    this.assertOpen();
    if (!project || !versions || !(jar instanceof Uint8Array)) throw new Error("Native browser starter needs original project/version metadata and JAR bytes; other workloads require original Hopper.");
    const fields=original?{...originalAnswer("project",project),...originalAnswer("versions",versions)}
      :{project:typeof project==="string"?JSON.parse(project):project,versions:typeof versions==="string"?JSON.parse(versions):versions};
    const result=this.blood.call({op:original?"port_original":"port",...fields,slug,game,target,build,private:priv},jar,this.handle);
    const bytes=Uint8Array.from(atob(result.bytes_b64),c=>c.charCodeAt(0));
    return {name:result.name,bytes,scope:result.scope,port_verified:result.port_verified,free(){}};
  }
}
