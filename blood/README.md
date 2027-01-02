# Hopper Blood — experimental migration (part 1/4)

This dependency-ordered series imports the experimental Blood port alongside the unchanged Rust implementation. Part 1 adds the JVM parser and archive reader, metadata and mapping checker, source and policy helpers, Java AST and semantic analysis, and ABI diagnostics. It does not install the complete CLI, converter or server.

Blood 0.0.29 is pinned. From `blood/`, run `python3 java-ast/materialize_vendor.py`, `blood pkg fetch`, `blood --frozen --all-errors check`, and `BLOOD_NO_VERDICT_CACHE=1 blood --frozen test`. The full port and its performance evidence arrive in later parts; this is not a full-product or gameplay parity claim. All stock Rust and mapping files remain unchanged.

## Runnable foundation commands

From the repository root (after preparing the pinned toolchain and fetching the frozen lock as described above):

```sh
(cd blood && mkdir -p bin && blood --frozen build hopper.foundation_apps.checker.main --release -o bin/hopper-checker)
(cd blood && mkdir -p bin && blood --frozen build hopper.foundation_apps.source.main --release -o bin/hopper-source)
(cd blood && mkdir -p bin && blood --frozen build hopper.server_data.main --release -o bin/hopper-server-data)
./blood/bin/hopper-checker ./library --known-classes
./blood/bin/hopper-server-data roadmap ROADMAP.md
```

The standalone foundation wrappers supply the root services needed by the reusable checker and source packages; their own package entries cannot both be built as workspace roots because other members import them. The checker wrapper supplies the task pool. No complete CLI or game port is installed here.

The [original part 1 native test receipt](reports/part1-original-native-tests.log) records 363/363 tests on the initial submitted revision `fb7f5f906ba1782b8fd54a4f841f27968d3f3903`. The output is the pinned compiler's compact summary and seeded-test details, not a per-test verbose transcript.

The remaining proof commands documented in individual packages that target `hopper.java_apps.*` require part 2 (converter and native Java apps; original series revision `f76179c569526bf46cb1855935de175abcad8338`); those targeting `hopper.apps.*`, the full `hopper.cli.main`, generator, or `blood/build.sh`/`blood/run.sh` require part 3 (integration; original series revision `d9b4b931166515463b6ad788be30b2d098343a56`). Historical differential receipts are kept as evidence for their stated revisions, not claimed as freshly reproduced in this foundation alone.

Continue reviewing the series in dependency order. No runtime AI calls, no raw third-party JARs or SDK caches are added.
