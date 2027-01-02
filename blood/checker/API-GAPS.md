# Which Mod API calls does this port need?

From the repository root, build the standalone checker as in [Build and run](README.md#build-and-run) and run it against a local JAR and the repository’s mapping catalog:

```sh
printf '%s\n' '{"target":"horizon","build":"newest"}' > target.json
./blood/bin/hopper-checker ./library --api-gaps core/data original.jar MIT target.json
```

The last argument chooses Horizon or Sunrise and a real catalog build (e.g. a commit prefix instead of `newest`). Use a verified SPDX expression, not one inferred from a filename. A prohibited license returns `refused: true` without opening the JAR. Conflicting embedded license metadata and obfuscated inputs are also refused. For eligible private-only analysis set `"private":true`; converted code is not accepted on that path.

Read these JSON fields separately:

- `required`: unique, sorted hook and host names from this target’s mappings and any supplied converted blocks. `absent_on_selected_build` is the subset explicitly listed as absent by that build’s bundled catalog. It is not a live SDK check.
- `missing_mappings` and `partial_mappings`: source member, mapping ID, reason and selected build/target note. A partial mapping is not automatically a missing host call.
- `unmapped_java_classes`, `unmapped_mixin_targets`, `optional_other_mod_mixins`: distinct kinds of unresolved input; not proof of a missing Mod API. These can require a manual port even if the symbol absence list is empty.

Optional field `"converted_for_target":[{"hook":"client_tick_post","lines":["host.close_screen();"]}]` adds static evidence from existing, permitted conversion output for the **same target**. Text is scanned, never executed. No Java decompilation, compilation, installation, network lookup or gameplay test occurs. A clean static list does not establish that the port is complete.

## Differential proof

`proof/generation_needs.py --out results.json --checker /path/to/hopper-checker` builds isolated adapters to the actual private Rust `generate::needed` and `generate::said`. It compares 5,680 original mapping IDs using complete sweeps on three target/pin combinations and seeded samples across all 17 pins, plus local JARs containing missing, partial and unrecognized game references and a separate data-only JAR. The public native CLI is also checked, not just helpers. Results: [generation-needs-results.json](proof/generation-needs-results.json).
