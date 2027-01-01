# Avoid repeated JAR work on bounded browser replies

Keep the same existing raw WASM ABI and 16MiB output cap. The synchronous JS adapter requests the bounded caller-owned scratch space once for JAR calls; if the allocator returns zero, preserve the former 1MiB initial path and exact retry. Scratch frees and trapped-instance behavior remain unchanged. There is no retained result, global token, new export, or cross-call content cache.

Measured actual pinned stock Rust web WASM (wasm-bindgen 0.2.100) and actual published Blood web WASM in the same Node 24 runtime, same public Checker methods, retained and fresh process separately. The modified JS uses exactly the same Blood WASM artifact. Full typed JSON parity and actual extracted ZIP members exact; actual safety proof exercised 1100 abandoned raw tiny-cap positive scans, mapping handle still available, single true dispatch on small and heavy replies, scratch cleanup, allocator-zero fallback and two validation negatives. Three starter ZIPs (25 extracted members) also exact.

Five paired pilot samples per group. Warm is the retained library, not full startup; fresh includes module, library and bridge initialization. Peak RSS is fresh process, not WASM linear memory alone.

| Workload | Rust warm p50 comparison | Previous Blood warm | New Blood warm | Previous Blood fresh | New Blood fresh | Previous/new Blood fresh peak RSS |
|---|---:|---:|---:|---:|---:|---:|
| Heavy mapping | 3.34x Rust/New | 482.07ms | 362.02ms | 1040.90ms | 829.66ms | 203.53/202.94 MiB |
| Small mixed | ~1x | 3.912ms | 3.494ms | 438.38ms | 398.64ms | 125.64/125.49 MiB |
| Starter3 | New slower than Rust | 10.087ms | 8.891ms | 413.80ms | 504.77ms | 127.39/127.31 MiB |

Heavy warm speed improved 1.33x versus prior Blood; heavy fresh 1.25x. Paired fresh Rust/Blood ratio 1.66x; still not 2x and still more RSS than Rust. Starter fresh timing noisy; no starter speed claim. The 16MiB request reserves up to 15MiB more than prior initial scratch; on measured fresh host peak RSS did not increase, but memory conditions vary. No claim about arbitrary devices or full survey.
