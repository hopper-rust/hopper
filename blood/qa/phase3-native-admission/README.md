# Direct native source archive admission

The tiny Rust executable calls the official Horizon Package::read and index::native::Bundle::read from commit b7fad5b4222906033b3a3621924169e9256b1eee. This checks the original Blood-produced archive directly. It is not a substitute for launcher trust, signed SDK compilation or gameplay testing.

To reproduce, make a separate temporary Cargo project, substitute @HORIZON_MOD_PACKAGE@ in Cargo.toml.in with the local pinned Horizon checkout's crates/horizon-mod-package path, copy Cargo.lock and main.rs to src/main.rs, then run cargo run --locked -- PATH/TO/ARCHIVE.hmod. The SDK source itself is not distributed here.
