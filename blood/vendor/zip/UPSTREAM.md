Vendored exact public Blood ZIP package from the existing frozen package cache:
`https://github.com/anomalyco/blood.git`, tag v0.0.29, commit
`e81cbcb1b714fe58b5f7105029795fb684385674`, original package hash
`blake3:6546f0288eb64fd410a808b896ccfbdeb189500933ef398a24888cf8c888a05e`.
Copyright (c) 2026 Anomaly. MIT license retained in LICENSE.
Experimental local changes: share original checked ZIP layout between legacy
owned payload Archive and a separate immutable-backing IndexedArchive,
without retaining payload copies. Existing public Archive API unchanged.
The local review fix also shares the checked descriptor-width matcher between directory coverage and final entry parsing.
Source-only vendored package; published with the experimental Hopper foundation. The pinned Blood 0.0.29 workspace check passed, and all 363 initial foundation native tests passed, including the ZIP seeded directory/layout cases (see [original test receipt](../../reports/part1-original-native-tests.log)). This is not a claim that the upstream ZIP package itself has been published or upstreamed with local changes.
