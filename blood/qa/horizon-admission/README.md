# Reproducible archive verification using Horizon's official validator

Download the official snapshot `https://codeload.github.com/horizon-rust/horizon/tar.gz/b7fad5b4222906033b3a3621924169e9256b1eee` and extract it into the neighboring `blood/qa/source/` directory (`--strip-components=1`). It is not included in our fork. Rust 1.101.0 was used.

From the checkout root:

```sh
cd blood/qa/horizon-admission
cargo run --locked -- ../../artifacts/*.hmod
```

The Rust wrapper calls the unmodified `horizon_mod_package::Package::read` and `Content::read` for each file. It does not launch the game, compile native extensions, or register mods. The expected result is three successful admissions. Content packages do not contain native code.
