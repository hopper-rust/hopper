# Signed i32 differential fixture

This compiles the real Hopper Blood typed translator to a static native library, emits Rust source through its existing parser, and evaluates the equivalent canonical Blood scalar calculation natively. The GCC host also tests a C oracle and trap status. An optimized Rust executable then evaluates the *emitted* Rust, not a separate handwritten copy.

The 2,000 data rows match exactly. Both output SHA-256 values are fa4a1de417bba8f5d3a07e9aef67d38313a65eb1f38829ed058dfe99fedd6e92. Blood reports a trap on addition overflow and signed minimum negation; generated Rust panics, caught in the Rust host. A succeeding call after either failure is verified. This demonstrates matching detection, not identical host unwinding semantics. No actual mod package or game launch occurs in this test.

Reproduce with official Blood 0.0.29, Rust 1.101.0 and GCC; run from any directory with a checkout containing the i32 typed generator patch:

    BLOOD=/path/to/blood RUSTC=/path/to/rustc ./run.sh

The script regenerates emitted Rust and both CSV files in an isolated temp directory, compares them and asserts the exact row count and observed SHA-256 before cleanup. No binaries or full output files are stored in the repository.
