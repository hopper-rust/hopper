# Authored runtime regression proof
The fixture is generated solely for this review; no external mod source or binaries are included. `probe-main.blood` and `probe-package.blood` were used in a disposable root package depending on the current `java-ast` package. Its native output for `Demo.java` is recorded in `demo.rs`. `Single.java` is the Java launchable fixture; `run.rs` uses the emitted Rust module.

To compare the retained traces with the recorded generated source, install OpenJDK 21 and Rust 1.101.0, then run in a writable copy:

    java Single.java > java-new.trace
    rustc --edition=2021 run.rs -o run-dev
    ./run-dev > rust-dev-new.trace
    rustc --edition=2021 -O run.rs -o run-release
    ./run-release > rust-release-new.trace
    cmp java-new.trace rust-dev-new.trace
    cmp java-new.trace rust-release-new.trace

The independent literal-zero probe uses `Zero.java` and `zero.rs`; the caught runtime exception/panic is reported as `true` in Java, Rust debug, and Rust optimized traces. The corresponding native Blood tests verify actual emitted expressions. No gameplay parity is claimed.
