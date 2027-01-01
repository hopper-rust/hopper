# Original generate.rs function ledger

All 41 non-test named function/method paths mapped to Blood implementations; equivalent role does not establish exhaustive branch proof. See UPSTREAM-PROJECT.md for exact 27-project end-to-end projection matrix and separately measured converter gap.

| Original Rust function | Blood implementation | Evidence / scope |
|---|---|---|
| `key_id` | `generator.key_id` | existing pure |
| `assign_key_ids` | `generator.assign_key_ids` | existing pure |
| `plain_lang` | `generator.plain_lang` | existing pure, shared wrapper in integration |
| `Project::zip` | `generator.upstream_project_zip` | actual ZIP member equality, Deflate, path/no-replace guards |
| `hook_signatures` | `hopper.checker.BuildCatalog.hooks` | actual pinned catalog |
| `side_fits` | `generator.up_side` | build/client-only filter |
| `calls` | `hopper.checker.upstream_calls` | shared generation policy |
| `apis` | `hopper.checker.upstream_apis` | shared generation policy |
| `leading_name` | `hopper.checker.generation_leading` | shared generation policy |
| `handle_method` | `hopper.checker.generation_handle` | shared generation policy |
| `for_build` | `generator.up_for_build` | target overrides; Sunrise rewrites |
| `sunrise_keys` | `hopper.checker.upstream_sunrise_keys` | shared generation policy |
| `needed` | `hopper.checker.generation_needed` | shared generation policy |
| `too_new` | `hopper.checker.upstream_newer` | shared generation policy |
| `horizon_id` | `generator.horizon_id` | existing pure |
| `toml_str` | `generator.toml_str` | existing pure |
| `link` | `generator.up_link` | actual README/AGENTS |
| `comment_line` | `generator.comment_line` | existing pure |
| `metadata` | `hopper.checker.generation_metadata` | bounded original JAR metadata |
| `generate` | `generator.generate_upstream_project` | full original starter workflow; no install or automatic compile |
| `license_files` | `hopper.checker.generation_license_files + upstream_bundle_license_files` | shared rank, case-collision and bundled fallback; matrix exercises ordinary notices only |
| `install_tool` | `hopper.checker.generation_install` | shared generation policy |
| `build_steps` | `hopper.checker.upstream_build_steps` | actual original README |
| `porting_md` | `generator.up_porting + up_limit + up_mapping` | actual original PORTING |
| `agents_md` | `hopper.checker.upstream_agents` | actual original AGENTS |
| `cargo_toml` | `generator.up_cargo` | actual original Cargo.toml |
| `manifest` | `generator.up_manifest` | actual original native manifest |
| `for_target` | `hopper.checker.target_words` | shared generation policy |
| `note_for` | `hopper.checker.generation_note` | shared generation policy |
| `said` | `hopper.checker.generation_said` | shared generation policy |
| `key_read` | `hopper.checker.upstream_key_read` | shared generation policy |
| `params` | `hopper.checker.upstream_params` | shared generation policy |
| `status` | `hopper.checker.status_text` | shared status formatting |
| `imports` | `hopper.checker.upstream_imports` | shared generation policy |
| `setting` | `generator.up_setting` | actual 9-project toggle/range/choice and language/side differential: 1,614 exact registrations, 6,336 repeated finite-float values; typed projection only |
| `lib_rs` | `generator.up_lib_rs + up_method` | exact generated source for all 27 fixture projections |
| `variables` | `generator.up_variables` | actual converted atomics and referenced declarations |
| `does_nothing` | `hopper.checker.upstream_default` | shared generation policy |
| `owner` | `hopper.checker.upstream_owner` | shared generation policy |
| `part_call` | `hopper.checker.upstream_part_call` | shared generation policy |
| `readme` | `generator.up_readme` | actual original README |
