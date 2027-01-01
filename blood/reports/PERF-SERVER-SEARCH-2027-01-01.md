# Server query and response optimization

Reuse typed survey/library projection, prefilter impossible substrings with exact-preserving byte signatures, encode sorted public responses directly, and reuse constant secure headers/length-only HEAD. The exact substring/ranking predicate remains authoritative. No query-result cache or skipped validation.

31 relevant native tests passed; 216 exact GET and 32 HEAD functional comparisons preserve response bodies, ranking, headers, lengths and deliberately stricter parser boundaries.

Five-pair short same-window pilot, median wall milliseconds (prior Blood -> optimized Blood): startup 260.5 -> 160.3; Sodium search 0.974 -> 0.360; mod search 2.578 -> 0.602; multiword 2.036 -> 0.320; emoji 1.493 -> 0.323; mixed concurrency 4 35.555 -> 13.782; concurrency 8 35.281 -> 13.928. Optimized vs pinned Rust mixed concurrency 1/4/8: 3.14x / 2.16x / 2.13x. Broad search concurrency 1/4/8: 15.79x / 7.28x / 5.76x. Startup RSS 77.4 -> 60.7 MiB; warm full high-water 106.9 -> 88.3 MiB.

All compared body bytes equal. Only specific stronger security headers differ from original Rust. Large library GET still ranges 0.79–1.18x vs Rust in the batch pilot; no uniform 2x claim. Requires larger matched confirmation.
