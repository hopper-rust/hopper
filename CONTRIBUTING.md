# Contributing to Hopper

Hopper helps modders port Fabric and NeoForge client mods to Horizon and Sunrise. If you can explain how one Minecraft feature works in either game, you can help. **You can add a mapping without writing Rust.**

[Find an issue](https://github.com/hopper-rust/hopper/issues) · [See the most wanted mappings](https://usehopper.dev/survey) · [Ask on Discord](https://discord.gg/kKqTbptz2T)

## Pick a contribution

| I want to… | Start here | What you need |
| --- | --- | --- |
| Report a wrong result | [Describe what happened](#report-a-wrong-result) | A mod link or a small example |
| Add or correct a mapping | [Walk through one mapping](#your-first-mapping) | Python 3.11+, TOML and the relevant API references |
| Translate another Java pattern | [Add a converter rule](#add-a-converter-rule) | Rust and Java |
| Change the checker, generator, CLI or website | [Discuss the change](#work-on-hopper) | An issue describing your approach |

To take an open issue, comment `/claim`. If you need to step away, comment `/unclaim` so someone else can pick it up. For a small documentation fix, you can go straight to a pull request.

Before you start, read the [contribution rules](#contribution-rules). For security reports, use the [private reporting instructions](SECURITY.md).

## Report a wrong result

[Open an issue](https://github.com/hopper-rust/hopper/issues/new/choose) with the Modrinth link, mod version, loader, target game and build. Say what Hopper reported, what you expected and how you checked. If the project builds but behaves differently in game, describe the steps that show the difference.

A useful report can be as short as “The HUD counter appears twice after I reconnect. I expected one counter. It happens on the second join in the same session.” Include the versions alongside it. Leave out private paths, credentials and mod jars.

## Your first mapping

A mapping tells Hopper which target API a modder can use for a particular event, class, method or field. Start with one name you can verify.

### 1. Find a gap

Pick a name from the [survey](https://usehopper.dev/survey) ([the same list as text](survey/all/README.md)). It covers the Modrinth mods for Minecraft 26.x that run on the client. The names at the top come up in the most mods, so they help the most. Search the [library](https://usehopper.dev/library) for the name and its aliases first. If an entry exists, check whether you can correct it instead of adding a duplicate.

Fork the repository, clone your fork and run these commands from its root.

```sh
git switch -c mapping/my-first-entry
python -m pip install jsonschema
python scripts/check_library.py
```

Use Python 3.11 or newer. On Windows, you can replace `python` with `py -3.11` if that is how you launch Python. Running the check once before editing helps you spot setup problems.

### 2. Trace an existing example

Open [the library guide](library/README.md) and find the HUD callback example. Follow the three parts of the entry.

| Section | What to check |
| --- | --- |
| `[from]` | Fabric exposes the `EVENT` field on `HudRenderCallback`. Check the class and member against the relevant Fabric version. |
| `[to]` | Look up `render_gui_post` in [Horizon’s hook list](core/data/hooks.txt). Then check when the hook runs and what it passes to the mod. |
| `[info]` | Decide whether the behavior matches. Record the API version you checked and explain any differences a modder needs to handle. |

That example already exists. For your own entry, copy the structure of a similar hand-written file and replace the values with names you verified.

### 3. Write one entry

Use the [folder and field reference](library/README.md). Name the file after the source API in kebab case. Prefix NeoForge files with `neoforge-`. Put each source event in its own file, even when two events share a target hook.

- **Fabric and NeoForge** — Check the source for the Minecraft version you support. Keep earlier names as aliases where appropriate. Use `$` for nested classes, as in `ClientTickEvent$Post`. NeoForge's source for Minecraft 26.3 is the `26.3.x` branch of [neoforged/NeoForge](https://github.com/neoforged/NeoForge).
- **Minecraft** — Check class and member names with `javap -cp <client jar> <class>`, using the fully qualified class name. Horizon plays Minecraft 26.4.1 and Sunrise plays 26.3, so check both jars. If a name changed between them, put both in the entry. You need a JDK for this step.
- **Horizon and Sunrise** — Check the SDK signatures and behavior, including names used in notes. Host functions are in the SDK's `src/host/`. Set `since_api` to the API you verified. Follow the library guide for a `[sunrise]` override when Sunrise differs or lacks the API.

Choose the status by comparing behavior.

| Status | When to use it |
| --- | --- |
| `direct` | The target does the same thing at the same point in the game. |
| `partial` | A modder needs to adapt the behavior. Explain the difference and what to change in `notes`. |
| `missing` | The target has no suitable API. For Horizon, link the API request or use `"unrequested"` if there is no issue yet. |

For example, if a callback runs after an action, it cannot replace a callback that must cancel the action beforehand. Explain that limitation even if the names look similar.

Write `notes` for a modder, in short, plain words. Say what to write on the Horizon side.

**Leave `library/generated/` alone.** Add a hand-written entry in the appropriate folder to override a generated mapping. The generator skips that name on its next run.

### 4. Check and submit

```sh
python scripts/check_library.py
git diff --check
git status --short
```

The library check catches schema errors and unknown API names. You still need to verify behavior and the names in your notes. Review the new file, stage only the intended changes, commit and push your branch to your fork. Then [open a pull request](#open-a-pull-request). You can skip the Rust setup for a mapping-only change.

## Work on Hopper

For changes to the website (`server/`), CLI (`cli/`), checker or generator (`core/`), open an issue first so we can agree on the approach. Include a small example of what should change.

Install [stable Rust](https://rustup.rs/) and the Python tools from [the mapping setup](#1-find-a-gap). Run the relevant checks from the repository root.

```sh
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --all-features -- -D warnings
cargo test
python scripts/check_library.py
```

Run `cargo fmt --all` to fix formatting. To try the checker or start the local site, run either command below.

```sh
cargo run -q -p hopper-cli -- check https://modrinth.com/mod/commandkeys
cargo run -q -p hopper-server
```

The local site runs at <http://127.0.0.1:8080>.

## Add a converter rule

Start with a small, made-up Java example you wrote yourself, never one copied from a mod. Show the Rust you expect and add a test in [the converter tests](core/src/convert/tests.rs). Include a nearby case the rule should leave alone.

Use [the converter source](core/src/convert/) to find the right place.

| File | Responsibility |
| --- | --- |
| `mod.rs` | Event hooks, parameters, return behavior and cancellation |
| `java.rs` | Statements, expressions and method calls |
| `classes.rs` and `classes/` | A mod’s own classes, state and supported game types |
| `commands.rs` | Brigadier client commands |
| `copies.rs` | Selecting the right source copy across loaders and versions |

Convert a statement only when every part is understood. Preserve unsupported Java as a visible `// TODO (Java):` comment: a wrong conversion that compiles is worse than a TODO. For a class method, leave the whole method in Java if you cannot determine the types and translate it safely.

In the PR, identify mods that use the pattern and show how you checked the generated Rust against the SDK. For Horizon, use `cargo-horizon-mod horizon-mod check` or `cargo check` with the SDK in `.horizon/sdk`.

### Check generated projects

If the generator emits a new construct, add a small synthetic mod to [the starter examples](core/examples/starters.rs). The [starter workflow](.github/workflows/starters.yml) compiles generated projects against both SDKs. With the relevant mod tools installed, run the checks for the targets you changed.

```sh
cargo run -p hopper-core --features convert --example starters -- starters
python scripts/check_starters.py starters horizon
python scripts/check_starters.py starters sunrise
```

Report compilation and in-game testing separately. If you only compiled the project, say so.

## Open a pull request

Push your branch to your fork and [open a PR against Hopper’s main branch](https://github.com/hopper-rust/hopper/compare). Keep it focused on one change. A reviewer should be able to repeat your checks.

- [ ] Explain what changes for a modder and link the issue, if any.
- [ ] For mappings, cite the source API and target SDK versions and link the definitions you checked.
- [ ] For converter changes, include a test and a short example of the generated output.
- [ ] List the checks you ran, anything you could not test and any remaining limitations.
- [ ] Review the diff for unrelated changes, generated files and material you cannot redistribute.

After opening the PR, check the CI results. If a check fails and you need help, link the failing step in a comment. All required checks must pass before merge.

## Contribution rules

PRs that break these rules are closed, however good the rest is.

- Keep Hopper rule-based. Its code must never call an AI model.
- You may use AI to help prepare a contribution. Verify every claim and API name yourself and explain how you did it. Coding agents should read [AGENTS.md](AGENTS.md). We close PRs with invented classes, hooks or methods.
- Use your own work, public API references and material whose license permits the intended use. Do not decompile mods or use restricted mod code in mappings, notes, examples or tests. Keep Mojang mapping files out of the repository. Individual class and method names are fine.
- Make unfinished work visible. Preserve TODOs and explain differences that affect gameplay.
- Follow the [Code of Conduct](CODE_OF_CONDUCT.md). Ask questions in an issue or on [Discord](https://discord.gg/kKqTbptz2T).

By contributing to Hopper, you agree to release your contribution under the [MIT License](LICENSE).

## Maintainer reference

<details>
<summary>Refresh SDKs, generated entries and surveys</summary>

### Horizon builds

When a new Horizon build comes out:

1. `scripts/update_hooks.py` refreshes `core/data/hooks.txt` from the new build's SDK, and
   `core/data/sdk.toml` gets its pins.
2. `scripts/update_builds.py <launcher native folder>` refreshes `core/data/builds.toml`, the builds
   people can pick on the site, from the `sdk.json` and `surface.json` the Horizon launcher keeps of
   each build (`%APPDATA%/horizon-launcher/native` on Windows). It also writes `core/data/names.txt`,
   every name the newest build's API has. Each build is written as the newest
   one minus the hooks, functions, handle methods and types it doesn't have yet, of those the library
   and the converter name: run it again after you change library entries for the new build, or a port
   for an older build gets no warning about them. Read the names it
   prints: the newest build doesn't have them under that name. Give it the builds to list, and leave
   out those `cargo horizon-mod` can't fetch: the ones without `sdk-<commit>` in Horizon's signed
   list, https://dl.playhorizon.dev/dist/releases.json (its `payload` is base64). A release on
   Horizon's GitHub doesn't count.
3. Run `scripts/update_sunrise.py` again on the newest Sunrise SDK (see below). Sunrise's
   `core/data/sunrise/builds.toml` lists the Horizon hooks Sunrise doesn't have, so it goes stale
   whenever `core/data/hooks.txt` changes.
4. `scripts/closed_missing.py` lists the entries that are `missing` on Horizon while the Horizon issue
   they link is closed. The new build often has what such an issue asked for: read its SDK and
   rewrite those entries. Also search the new hooks for what the `unrequested` ones need.

### Sunrise builds

When a new Sunrise SDK comes out (a release `sdk-<commit>` of sunrise-org/sunrise): download its
`sdk.json`, `surface.json` and `api-source.tar.xz`, unpack the archive next to them, and run
`scripts/update_sunrise.py <that folder>`. It refreshes `core/data/sunrise/hooks.txt` (from the SDK's
`mod_api_generated.rs`), `core/data/sunrise/names.txt` (every name in `surface.json`) and
`core/data/sunrise/builds.toml`, with what Sunrise lacks of what Hopper
writes for Horizon. Where Sunrise has its own way, the library entry's `[sunrise]` table and the
generator write it; what Sunrise has no way for is kept as comments in a Sunrise project.

### After either SDK changes

After either one, run `scripts/update_client_hooks.py <Horizon's crates> <Sunrise's crates>` with the
`crates` folder of each SDK's `api-source.tar.xz`. It refreshes `core/data/client_hooks.txt` and
`core/data/sunrise/client_hooks.txt`: the client hooks whose signature has no `ClientHost`. The
generator leaves those out of a server-only mod.

After either update, `scripts/check_library.py` lists the entries that name something the new SDK no
longer has: look each up in the SDK's source and fix it. Then run `scripts/generate_library.py` again with the new SDK sources, the Minecraft
client jar and a NeoForge checkout (its `--help` says which folders). It rewrites `library/generated/`.

### Surveys

[survey/README.md](survey/README.md) lists the names the library doesn't know yet, by how many of the
most downloaded client mods use them. `scripts/survey.py` makes it: it runs the checker on the top mods
on Modrinth (build the CLI with `cargo build --release -p hopper-cli` first) and keeps each mod's report
under `survey/reports/`, so a second run only checks new mods. After adding entries, run it with `--fresh
--compare survey/baseline.json` to see which mods moved from *hard* to *partial* or *easy*. A fresh
run keeps its reports in a new folder, recorded in `mods.json`, so resuming it cannot count reports
from an earlier run. Older report folders can be removed when the new run is complete.

The big survey checks every mod instead of the top 100: `--mods all --scope client-only` (about 6,800
mods) or `--scope client` (about 16,900, mods for both sides too). It's run on Hopper's server, from the
`server-latest` release, which has the `hopper` command and the script. The first run downloads about 10 GB
of jars. What Hopper reads of them is kept in `jars/` (or the folder given with `--jars`), so the next runs
only ask Modrinth which mods have a new file, and take minutes. Those jars stay on that computer: they
never go into the repository or a release. The results are in
[survey/all/README.md](survey/all/README.md): the names at the top come up in over a thousand mods each,
so they're the entries that help the most.

</details>
