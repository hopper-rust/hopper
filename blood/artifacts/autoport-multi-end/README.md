# Authored official-classpath ordered multi-END source-only stock fixtures

These synthetic MIT source fixtures use actual JDK25 official classpaths
and independently certified whole-source/JVM listener order. Authentic stock
tools compile/check ordinary Rust source; player launcher still compiles Rust.
No embedded binary, live game or registry release.

| Stock package | Bytes | SHA-256 |
|---|---:|---|
| [multi-two.smod](multi-two.smod) | 7078 | `73c867ae360f08eb50d03bfa20a7519f958d34f6204f8754e52c001b7117de3d` |
| [multi-three.smod](multi-three.smod) | 7104 | `f07371a01739b77d9945f2c88cb7b20ed6f157f4b8d41c2d04ce4e85cc9676fd` |
| [multi-four.smod](multi-four.smod) | 7160 | `147d3b976606dbdc87d948636c30a73a3c541eb683e0949e7339e2cb99dd1642` |
| [multi-three.hmod](multi-three.hmod) | 9911 | `aafce4bdae2c506ba7ccd5f56438cdda5cbe74218963fc0d32142ae6d2f2994b` |

[Whole-source/JVM/trace proof](../../generator/proof/autoport-multi-end-results.json),
[official event contract](../../generator/proof/autoport-multi-event-contract.json),
[actual Sunrise stock fit](../../generator/proof/autoport-multi-end-stock-sunrise-results.json),
[actual Horizon stock fit](../../generator/proof/autoport-multi-end-stock-horizon-results.json).
