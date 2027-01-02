# Generation policies for ports and agent handoff

From the repository root, build the standalone checker as in [Build and run](README.md#build-and-run):

```sh
./blood/bin/hopper-checker core/data --generation-policy policy.json
```

Give it a JSON array. It returns a JSON array in the same order. This is an offline, read-only native command. It reads the pinned build and hook tables supplied under `core/data`. It does not change a source project, install a toolchain, authorize use of third-party code, invoke Rust or output an installable mod. Each query selects `target` (default `horizon`, also `sunrise`) and optionally an exact or unique short `build` commit (default latest from the supplied catalog).

```json
[
  {"op":"agent-notes","target":"horizon","id":"demo","name":"Demo","license":"MIT",
   "url":"https://example.org/demo","source_code":"https://example.org/demo/source"},
  {"op":"build-steps","target":"horizon","id":"demo"},
  {"op":"side-fits","environment":"server","name":"client_tick_post","text":"fn client_tick_post(&self, host: &dyn ClientHost)"},
  {"op":"params","text":"fn render(&self, host: &dyn ClientHost, event: Event<'_>)"},
  {"op":"too-new","build":"REPLACE_WITH_A_REAL_PIN","strings":["host.close_screen();"]}
]
```

Choose an actual pin from the same catalog or omit `build`. For the first two rows `jq -r '.[0]'` gives an AGENTS.md draft and `jq -r '.[1]'` gives build instructions. The templates describe the upstream generated-project structure: **use actual, verified project metadata and review the text before placing it in an agent’s project**. No source URL, license or permission is authenticated by rendering text. Publicly closed licenses stop agent-note generation; a private-only exception requires both an eligible supplied license and explicit `private:true`.

| Operation | Inputs → result |
|---|---|
| `params`, `default` | Rust signature `text` → parameter names, or inert default Rust return expression/null |
| `imports` | Signature `strings`, optional `extra` names → sorted deduplicated mod_api import line |
| `side-fits` | `environment`, hook `name`, signature `text` → target/client compatibility |
| `calls`, `apis` | `text` → original host/graphics/handle call names, or `[lookup, written]` pairs |
| `leading-name`, `handle-method` | `text` (for a handle, text before the separator) and `other` (after) → identifier or mapped names |
| `owner`, `part-call` | Part name in `text` → owner description or registrar method name |
| `sunrise-keys`, `key-read` | Original Rust line or input action in `text` → Rust line for the appropriate game |
| `for-target`, `note-for` | `text` → platform wording or a note annotated with APIs missing from that pinned build |
| `too-new` | Block of generated Rust lines in `strings` → sorted unique referenced APIs absent on this pin |
| `link`, `install`, `build-steps` | Display `name` and `url`, target, or target and mod `id` → original Markdown/string |
| `agent-notes` | `id`, `name`, `url`, optionally `source_code`, `license`, `private`, target and build → original English AGENTS.md |

The [31,919-case direct Rust differential](proof/generation-policy-differential.json) compared the actual private functions of the pinned Rust core through a test-only adapter in a temporary source copy. Results were exact for all 19 behaviors: all 1,788 official hook declarations, 10,111 distinct mapping notes/targets, all 17 game build pins, and 204 complete agent-note renderings. Five separate invalid/policy cases failed explicitly. Reproduce with:

```sh
python3 blood/checker/proof/generation_policy_diff.py --blood blood/bin/hopper-checker
```

The test requires an already cached Rust toolchain and pinned Cargo dependencies; the production native command does not.
