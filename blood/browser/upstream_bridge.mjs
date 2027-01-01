// Compatibility shim for the unchanged Hopper check-worker. Append to the
// self-contained hopper_browser.mjs when creating the explicit browser build.
// It exposes the pure original-format starter renderer; no gameplay translation or verified port claims.
let browserBlood;
let browserLoad;
export default async function init({module_or_path} = {}) {
  if (browserBlood) return;
  if (!module_or_path) throw new Error("Blood browser requires an explicit WASM URL");
  const url = new URL(module_or_path,globalThis.location.href);
  if (url.origin !== globalThis.location.origin) throw new Error("Blood browser WASM must be same-origin");
  if (!browserLoad) browserLoad=(async()=>{
    const response = await fetch(url,{credentials:"same-origin"});
    if (!response.ok) throw new Error("Blood browser WASM unavailable");
    browserBlood = await BrowserBlood.fromBytes(await response.arrayBuffer());
  })();
  const pending=browserLoad;
  try{await pending;}finally{if(browserLoad===pending)browserLoad=undefined;}
}
export function slug(text) { return browserBlood.slug(text) ?? undefined; }
export function project_url(text) { return browserBlood.project_url(text); }
export class Checker {
  constructor(library) {
    this.impl = browserBlood.checker(library);
  }
  entries() { return this.impl.entries(); }
  free() { this.impl.free(); }
  start(project,slug,game,priv) {
    const r = this.impl.startOriginal(project,slug,game,priv);
    return JSON.stringify(r.report ? {report:r.report.checked} : r);
  }
  pick(project,slug,versions,game) {
    return JSON.stringify(this.impl.pickOriginal(project,slug,versions,game));
  }
  check(project,slug,versions,game,jar,priv) {
    // Preserve original JSON for the unchanged existing worker; the standalone
    // BrowserBlood API returns the complete provenance envelope for developers.
    return JSON.stringify(this.impl.checkOriginal(project,slug,versions,game,jar,priv).checked);
  }
  port(project,slug,versions,game,jar,target,build,priv) {
    return this.impl.portOriginal(project,slug,versions,game,jar,target,build,priv);
  }
}
