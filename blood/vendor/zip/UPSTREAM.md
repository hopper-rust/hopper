Vendored exact public Blood ZIP package from the existing frozen package cache:
`https://github.com/anomalyco/blood.git`, tag v0.0.29, commit
`e81cbcb1b714fe58b5f7105029795fb684385674`, original package hash
`blake3:6546f0288eb64fd410a808b896ccfbdeb189500933ef398a24888cf8c888a05e`.
Copyright (c) 2026 Anomaly. MIT license retained in LICENSE.
Experimental local changes: share original checked ZIP layout between legacy
owned payload Archive and a separate immutable-backing IndexedArchive,
without retaining payload copies. Existing public Archive API unchanged.
Source-only candidate; compiler/proof not yet run. No publication.
