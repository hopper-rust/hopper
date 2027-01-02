# Published JARs vs. prepared analysis archives

Hand a published JAR to the checker normally. A ZIP entry ending in `/` is just a directory. An empty resource directory is not evidence that a mod contains textures or other data. An actual resource file still counts, even if it is zero bytes. This distinction matters to the reported verdict.

From the repository root, use the standalone checker from [Build and run](README.md#build-and-run):

```sh
./blood/bin/hopper-checker ./library --jar-report published.jar MIT
```

Only when you **already have an analysis archive** produced by Rust's `hopper_core::mod_page::slim` or an equivalent trusted preprocessing step, set `--already-slimmed`. That compact format intentionally represents some real files as directory placeholders. Identical ZIP members can therefore have different meanings in the two modes. Hopper does not guess which mode produced a JAR.

```sh
./blood/bin/hopper-checker ./library --jar-report previously-slimmed.jar MIT --already-slimmed
```

For `--jar-batch`, use the boolean `already_slimmed` on individual input rows; its default is false. Continue to specify the actual license; this option does not circumvent or change license checks. Published Modrinth downloads and the ordinary local checker use the raw/default mode.

**Proof:** `proof/resource_directories.py` compares nine hand-built raw archives with real Rust slim→check results, then feeds the real Rust-prepared bytes to each checker, then verifies mixed-mode batch processing. `proof/upstream_scans.py` replays 209 original upstream scan inputs using their captured analysis-archive contract.
