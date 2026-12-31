// Runs the check page's own script (server/static/index.html) against a stand-in for the browser,
// and checks that results show. CI runs it: `node --test scripts/test_check_page.js`.
"use strict";
const test = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const page = fs.readFileSync(path.join(__dirname, "../server/static/index.html"), "utf8");
const script = page.slice(page.indexOf("<script>") + "<script>".length, page.lastIndexOf("</script>"));

// As much of an element as the page uses to show a result.
class Element {
  constructor(tag) {
    Object.assign(this, { tag, className: "", children: [], dataset: {}, value: "", hidden: false });
    this.style = { setProperty() {} };
  }
  set textContent(text) { this.children = [String(text)]; }
  get textContent() { return this.children.map((c) => (typeof c === "string" ? c : c.textContent)).join(""); }
  append(...more) { this.children.push(...more); }
  replaceChildren(...now) { this.children = now; }
  setAttribute() {}
  addEventListener() {}
  // Only `.class`, which is all a check asks for.
  querySelector(selector) {
    for (const c of this.children) {
      if (typeof c === "string") continue;
      if (c.className.split(" ").includes(selector.slice(1))) return c;
      const found = c.querySelector(selector);
      if (found) return found;
    }
    return null;
  }
}

// Opens the page at `?mod=…`, with the browser checker answering `checked`.
async function show(checked) {
  const byId = {};
  const context = {
    document: { getElementById: (id) => (byId[id] ??= new Element("div")), createElement: (tag) => new Element(tag) },
    location: { search: "?mod=" + checked.slug + "&game=" },
    localStorage: { getItem: () => null, setItem() {} },
    URLSearchParams,
    // The builds answer; the survey and the version list never do.
    fetch: (url) => (url === "/api/builds" ? Promise.resolve({ json: async () => ({}) }) : new Promise(() => {})),
    Worker: class {
      postMessage() { setImmediate(() => this.onmessage({ data: { done: structuredClone(checked) } })); }
    },
  };
  vm.runInNewContext(script, context);
  for (let i = 0; i < 100 && byId.go.textContent !== "Check"; i++) await new Promise(setImmediate);
  const out = byId.out;
  assert.strictEqual(out.querySelector(".error"), null, "the page showed an error: " + out.textContent);
  assert.ok(out.querySelector(".verdict"), "no verdict: " + out.textContent);
  return out;
}

const mod = { slug: "toy", title: "Toy Mod", icon_url: null, version: null, file: null };

// A mod stopped at its license is never read, so its report has no scan.
for (const [kind, private_allowed] of [["a license that forbids ports", false], ["a custom license", true]]) {
  test("shows why a mod with " + kind + " can't be ported", async () => {
    const reason = "The license doesn't allow it.";
    const out = await show({
      ...mod,
      report: {
        license: { verdict: "stop", id: "LicenseRef-Toy", reason, private: private_allowed },
        scan: null,
        verdict: "cant_port",
        summary: reason,
      },
    });
    assert.strictEqual(out.querySelector(".verdict").textContent, "Can't port");
    assert.ok(out.textContent.includes("Toy Mod") && out.textContent.includes(reason), out.textContent);
    assert.strictEqual(out.textContent.includes("private port"), private_allowed);
  });
}

test("worker initialization failures request server fallback, but bad mod input does not", async () => {
  // The worker imports generated WASM glue which isn't built for this harness. Supply a stand-in
  // for that module; everything else here is the actual worker script.
  const workerScript = fs.readFileSync(path.join(__dirname, "../server/static/check-worker.js"), "utf8")
    .replace(/^import init, \* as hopper from .*;$/m, "");
  const run = async (init, Checker) => {
    const messages = [];
    const context = {
      init,
      hopper: { Checker, slug: () => undefined },
      postMessage: (message) => messages.push(message),
      // Give the checker an empty library, as a streamed HTTP response.
      fetch: async () => ({
        ok: true,
        body: { getReader: () => ({ read: async () => ({ done: true }) }) },
      }),
      AbortController, TextDecoder, setTimeout, clearTimeout,
    };
    vm.runInNewContext(workerScript, context);
    await context.onmessage({ data: { target: "bad input", game: "" } });
    return messages[0];
  };
  const unavailable = await run(async () => { throw new WebAssembly.CompileError("module unavailable"); }, class {});
  assert.strictEqual(unavailable.unreachable, true);
  const badLibrary = await run(async () => {}, class { constructor() { throw new Error("bad library"); } });
  assert.strictEqual(badLibrary.unreachable, true);
  const badInput = await run(async () => {}, class {});
  assert.strictEqual(badInput.error, "That isn't a Modrinth link or project name.");
});

test("shows the result of a mod that was read", async () => {
  const mapped = [{ fabric: "net.Thing", horizon: "mod_api::Thing", status: "direct", notes: "The same.", via: "class", entry: "types/thing" }];
  const out = await show({
    ...mod,
    version: "1.0",
    report: {
      license: { verdict: "ok", id: "MIT", reason: "", private: false },
      scan: {
        loader: "fabric", classes: 2, mixins: 0, environment: "client", bundled: [], unknown: [],
        unknown_mixins: [], requires: [], mapped,
      },
      verdict: "easy",
      summary: "Hopper knows it.",
      sunrise: { verdict: "easy", summary: "Hopper knows it.", mapped },
    },
  });
  assert.ok(out.querySelector(".verdict").textContent.startsWith("Easy"));
  assert.ok(out.textContent.includes("mod_api::Thing") && out.textContent.includes("100%"), out.textContent);
});

test("a starter download and a check do not replace each other's worker handlers", async () => {
  const byId = {};
  const sent = [];
  let instance;
  const context = {
    document: { getElementById: (id) => (byId[id] ??= new Element("div")), createElement: (tag) => new Element(tag) },
    location: { search: "" },
    localStorage: { getItem: () => null, setItem() {} },
    URLSearchParams,
    fetch: () => new Promise(() => {}),
    Worker: class {
      constructor() { instance = this; }
      postMessage(request) { sent.push(request); }
    },
  };
  vm.runInNewContext(script, context);

  const download = context.checkHere("first", "", () => {}, { target: "horizon", build: "" }, false);
  const check = context.checkHere("second", "", () => {}, undefined, false);
  await new Promise(setImmediate);
  assert.deepEqual(sent.map((r) => r.target), ["first"], "one message is in flight");
  const starter = { name: "first.zip", bytes: new Uint8Array([1, 2, 3]) };
  instance.onmessage({ data: { done: starter } });
  assert.strictEqual(await download, starter);
  await new Promise(setImmediate);
  assert.deepEqual(sent.map((r) => r.target), ["first", "second"]);
  const report = { slug: "second", report: {} };
  instance.onmessage({ data: { done: report } });
  assert.strictEqual(await check, report);

  // A failed request must also release the next one in the queue.
  const failed = context.checkHere("broken", "", () => {}, undefined, false);
  const next = context.checkHere("third", "", () => {}, undefined, false);
  await new Promise(setImmediate);
  instance.onmessage({ data: { error: "not found" } });
  await assert.rejects(failed, /not found/);
  await new Promise(setImmediate);
  const last = { slug: "third", report: {} };
  instance.onmessage({ data: { done: last } });
  assert.strictEqual(await next, last);
});
