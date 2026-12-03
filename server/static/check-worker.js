// Hopper's checker, off the page: asks Modrinth, downloads the jar and reads it with the checker
// built to WebAssembly (web/), so a big mod never freezes the page. The page sends
// {target, game} for a check, and adds {port: {target, build}} for a starter project; this
// answers {say} while it works, then {done: report} or {done: {name, bytes}} (the project's zip),
// {error} for an answer to show, or {unreachable} when Modrinth or the library can't be reached.
import init, * as hopper from "/web/hopper_web.js";

let checker;

async function ready() {
  if (checker) return checker;
  await init({ module_or_path: "/web/hopper_web_bg.wasm" });
  const lib = await fetch("/api/library/full");
  if (!lib.ok) throw new Unreachable();
  checker = new hopper.Checker(await lib.text());
  return checker;
}

class Unreachable extends Error {}

async function modrinth(url) {
  let res;
  try { res = await fetch(url); } catch (e) { throw new Unreachable(); }
  if (res.status === 404) throw new Error("not found on Modrinth");
  if (!res.ok) throw new Unreachable();
  return res;
}

async function check(target, game, port) {
  const c = await ready();
  const slug = hopper.slug(target);
  if (!slug) throw new Error("That isn't a Modrinth link or project name.");
  const g = game || undefined;
  postMessage({ say: "Asking Modrinth…" });
  const project = await (await modrinth(hopper.project_url(slug))).text();
  const step = JSON.parse(c.start(project, slug, g));
  if (step.report) {
    if (port) throw new Error(step.report.report.summary);
    return step.report;
  }
  const versions = await (await modrinth(step.versions_url)).text();
  const file = JSON.parse(c.pick(project, slug, versions, g));
  postMessage({ say: "Downloading " + file.file_name + " from Modrinth…" });
  const jar = new Uint8Array(await (await modrinth(file.file_url)).arrayBuffer());
  if (port) {
    postMessage({ say: "Writing the project…" });
    const starter = c.port(project, slug, versions, g, jar, port.target, port.build || "");
    const out = { name: starter.name, bytes: starter.bytes };
    starter.free();
    return out;
  }
  postMessage({ say: "Reading the mod…" });
  return JSON.parse(c.check(project, slug, versions, g, jar));
}

onmessage = async (ev) => {
  try {
    postMessage({ done: await check(ev.data.target, ev.data.game, ev.data.port) });
  } catch (e) {
    postMessage(e instanceof Unreachable ? { unreachable: true } : { error: String(e && e.message || e) });
  }
};
