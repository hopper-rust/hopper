# Upstream sync: 85a4651c (2027-01-01)

Official Hopper history verified from pinned 1b56e8e4 through 85a4651c: #444 corrects documentation in 14 existing mapping TOMLs, including Sunrise overrides; #445 extends the original Rust-compatible Linux server packaging matrix from ARM64 to x86-64 + ARM64. No Rust application source changes or new converter functions. Mapping notes are synced as exact upstream bytes, without adding speculative hooks.

Offline complete schema check: 6,343 entries, zero problems. Existing source-unchanged stock Rust release scanner and actual Blood report-lifetime native scanner compared over the identical updated mapping tree: all 24/24 complete positive raw/slim report rows exactly match; two of six existing group outputs changed from old notes as expected. Updated full immutable mapping fingerprint (6,343 regular files, 4,620,028 bytes): `943dc3aedcc4a3a9c77c98a8ea8c304ce7ee3ce92e6394dbe7a89e3cfe6124b0`. Previous benchmark receipts retain the old pinned mapping identity; new comparisons must use the updated same snapshot on both sides.

Server workflow sync, if present, builds the original Rust compatibility artifacts, not proof of Blood native ARM64 support. No manual CI or release invocation. No public survey performed by this sync.
