# Reviewing and producing a port without implying full automation

## Review the original consent decision (no output)

```sh
HOPPER_BLOOD_NATIVE_PORT_REVIEW=online hopper port-review ./mod.jar \
  --license MIT --out /path/that/does/not/exist --json
```

This checks real Modrinth file identity before using a caller-supplied license, or resolves a remote slug and its selected JAR, using the same explicit network policy as native `check`. It never fetches Java source, writes a project, invokes Rust, or compiles anything. Existing outputs and invalid builds are rejected before network work. The text mode reproduces the original confirmation step and explicitly labels itself a dry run. `--yes` suppresses a confirmation only when there is no same-ID Modrinth project or its stated license matches. A contradictory same-ID project still requires a real answer. Only a single “y” (ignoring case and surrounding whitespace) confirms; a refusal cannot be overridden.

`--json` deliberately does **not** ask for input: the result records `required_input`, the original prompt, the projected report, and `wrote_project:false`, `compiled:false`. Rust `port` does not itself have this dry-review JSON contract; the nested report is compared with the actual Rust `check --json`. The downstream operation must still honor `required_input`. Reviewing an accepted local license by itself never authorizes a verified export.

## Write the one artifact proven by an export

```sh
HOPPER_BLOOD_GENERATOR_BIN=/absolute/path/to/hopper-generator \
  hopper port-verified ANALYSIS.zip ORIGINAL.jar TRUSTED_SHA512 \
  https://modrinth.com/mod/SLUG /path/to/new-basename
```

Use a locally captured compatible analysis export plus the exact original JAR, a SHA-512 known from a trusted independent source, and its canonical Modrinth URL. Do **not** trust a digest solely because it appears inside the candidate export. This command makes no network requests. The native generator checks identity, metadata and license, original notices, resource coverage and supported forms. The base should have no extension. By default the launcher asks before invoking the generator; pass `--yes` to affirm this specific write in automation.

* `basename.hmod` is the verified data-only resource package. It contains `horizon-mod.toml`, a license and the supported original resources. There is no Rust code to compile for this case.
* `basename.starter.zip` is an **incomplete Rust project**, not an installable mod. Its Cargo manifest, Rust source and `PORTING.md` explain what remains for a human. Follow the launcher's Rust build workflow for completed code-bearing projects.
* Either preexisting suffix prevents a write. Wrong provenance or failed license checks are not permission to create a starter. The launcher checks that exactly one nonempty regular file exists after success and opens its bounded ZIP directory to verify the expected structure. That structural test alone is not package admission or gameplay verification.
* Ordinary `hopper port` still visibly dispatches to the explicitly configured Rust backend. No source-only export is relabeled as a completed .hmod.

Proofs: `cli/proof/frontdoor.py --port-review-only --out port-review.json` compares the genuine Rust port command and its consent/refusal outcomes with native review in a loopback-only fixture. `cli/proof/port_verified.py --help` lists the generator producer fixture inputs for the data package, incomplete scaffold, and failure-path proof.
