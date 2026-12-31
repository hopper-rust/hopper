// Hopper's checker, off the page: asks Modrinth, downloads the jar and reads it with the checker
// built to WebAssembly (web/), so a big mod never freezes the page. The page sends
// {target, game} for a check, and adds {port: {target, build}} for a starter project, and
// {private: true} for a private port of a mod with a custom license; this
// answers {say} while it works, then {done: report} or {done: {name, bytes}} (the project's zip),
// {error} for an answer to show, or {unreachable} when the browser checker can't run or can't
// reach Modrinth or the library.
import init, * as hopper from "/web/hopper_web.js";

let checker;

async function ready() {
  if (checker) return checker;
  try {
    await init({ module_or_path: "/web/hopper_web_bg.wasm" });
    const lib = await get("/api/library/full");
    if (!lib.ok) { lib.quiet.done(); throw new Unreachable(); }
    checker = new hopper.Checker(await text(lib));
    return checker;
  } catch (e) {
    // A missing or incompatible WASM module, or an unreadable library, means the browser
    // checker can't start. Let the page use its server fallback for a public check.
    throw new Unreachable();
  }
}

class Unreachable extends Error {}

// How long a request may go without a word: no answer at all, or no new bytes of a download.
// A big jar may take longer in all, as long as it keeps coming.
const QUIET_MS = 30000;

// `fetch`, given up (as Unreachable) after QUIET_MS without an answer. The body is read with
// `bytes` or `text` below, which give up the same way when the download stalls.
async function get(url) {
  const stop = new AbortController();
  let timer = setTimeout(() => stop.abort(), QUIET_MS);
  const wait = () => { clearTimeout(timer); timer = setTimeout(() => stop.abort(), QUIET_MS); };
  try {
    const res = await fetch(url, { signal: stop.signal });
    wait();
    res.quiet = { wait, done: () => clearTimeout(timer) };
    return res;
  } catch (e) {
    clearTimeout(timer);
    throw new Unreachable();
  }
}

async function bytes(res) {
  const parts = [];
  let size = 0;
  try {
    const reader = res.body.getReader();
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      res.quiet.wait();
      parts.push(value);
      size += value.length;
    }
  } catch (e) {
    throw new Unreachable();
  } finally {
    res.quiet.done();
  }
  const out = new Uint8Array(size);
  let at = 0;
  for (const p of parts) { out.set(p, at); at += p.length; }
  return out;
}

async function text(res) {
  return new TextDecoder().decode(await bytes(res));
}

async function modrinth(url) {
  const res = await get(url);
  if (res.status === 404) { res.quiet.done(); throw new Error("This mod isn't on Modrinth. Check the name, or paste the link of its Modrinth page."); }
  if (!res.ok) { res.quiet.done(); throw new Unreachable(); }
  return res;
}

async function check(target, game, port, priv) {
  const c = await ready();
  const slug = hopper.slug(target);
  if (!slug) throw new Error("That isn't a Modrinth link or project name.");
  const g = game || undefined;
  postMessage({ say: "Asking Modrinth…" });
  const project = await text(await modrinth(hopper.project_url(slug)));
  const step = JSON.parse(c.start(project, slug, g, !!priv));
  if (step.report) {
    if (port) throw new Error(step.report.report.summary);
    return step.report;
  }
  const versions = await text(await modrinth(step.versions_url));
  const file = JSON.parse(c.pick(project, slug, versions, g));
  postMessage({ say: "Downloading " + file.file_name + " from Modrinth…" });
  const jar = await bytes(await modrinth(file.file_url));
  if (port) {
    postMessage({ say: "Writing the project…" });
    const starter = c.port(project, slug, versions, g, jar, port.target, port.build || "", !!priv);
    const out = { name: starter.name, bytes: starter.bytes };
    starter.free();
    return out;
  }
  postMessage({ say: "Reading the mod…" });
  return JSON.parse(c.check(project, slug, versions, g, jar, !!priv));
}

onmessage = async (ev) => {
  try {
    postMessage({ done: await check(ev.data.target, ev.data.game, ev.data.port, ev.data.private) });
  } catch (e) {
    postMessage(e instanceof Unreachable ? { unreachable: true } : { error: String(e && e.message || e) });
  }
};
