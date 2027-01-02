# Hopper Blood — experimental migration (part 1/4)

This dependency-ordered series imports the experimental Blood port alongside the unchanged Rust implementation. Part 1 adds the JVM parser and archive reader, metadata and mapping checker, source and policy helpers, Java AST and semantic analysis, and ABI diagnostics. It does not install the complete CLI, converter or server.

Blood 0.0.29 is pinned. From `blood/`, run `python3 java-ast/materialize_vendor.py`, `blood pkg fetch`, `blood --frozen --all-errors check`, and `BLOOD_NO_VERDICT_CACHE=1 blood --frozen test`. The full port and its performance evidence arrive in later parts; this is not a full-product or gameplay parity claim. All stock Rust and mapping files remain unchanged.

Continue reviewing the series in dependency order. No runtime AI calls, no raw third-party JARs or SDK caches are added.
