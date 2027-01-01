# Native original server concurrency and lifecycle parity

Pinned Blood 0.0.29, LLVM 19, actual unchanged optimized original Rust server used as localhost route oracle. This wave replaces the prior serialized preview check handling, without pretending full production or any game-port equivalence.

## Implementation

- Public/lightweight routes continue on the official pkg/http reactor. The explicit check and check-native routes use BodyPlan.Worker, official WorkerPool/WorkerHandler, and BoundServer. Workers resolve independently when the per-slug/game lookup entry is cold, as original server/src/main.rs lookup does.
- The same validated metadata-derived report key used by upstream is held in a short-mutex protected exact-key Set. The owner rechecks the cache, charges only a new report, acquires one of exactly four Semaphore permits, computes outside the runtime mutex, and publishes the verified envelope. Waiting tasks sleep for 2 ms (not a busy spin), release their claim on all recoverable exits, and retry when a previous attempt failed. The underlying compiler could not safely pass ambient effects through SingleFlight.run_cloned callbacks, so the explicit scoped claim implements per-key coalescing without making every network transfer serial. No FIFO waiter fairness claim.
- State mutex holds only lookup, rate and report-cache operations. Disk operations inside it are bounded but not fully asynchronous. The library is cloned from a short protected immutable startup snapshot for the actual report computation.
- Original HEAD/GET/POST canonical alias behavior: exact www.usehopper.dev -> fixed https://usehopper.dev + original path/query, 301 empty body and frame headers; legacy /ports[/...] redirects 308 empty body. Never reflect an arbitrary Host into a destination. This intentionally tightens the former original arbitrary-host redirect.
- Flag form accepts --listen 127.0.0.1:PORT, --library PATH, --cache DIR, --no-cache, ignored --ports VALUE, and optional --root PATH; prior positional preview invocation remains. Only loopback is accepted. Port 0 is valid in flag form. Actual bound port is logged.
- SIGINT/SIGTERM use SignalWatcher and BoundServer.run_on_signals, close the worker pool and join workers. Official reactor has a bounded drain deadline and bounded worker queue (64); arbitrary long operations, overload fairness and exact public reverse-proxy behavior remain unqualified. A disconnected client does not stop already started cache population.
- Explicit --trusted-cloudflare-proxy accepts only valid normalized CF-Connecting-IP addresses on a private trusted ingress. Default uses local regardless of spoofed headers. This is the original per-visitor algorithm with tightened IP validation and explicit opt-in. Do not expose the preview directly.
- Transport is now a shareable service, with stateless independent SystemCurl request storage. Blood Env is not shareable; Linux SystemCurl and the test-only loopback transport use unique private TempDir.new_in("/tmp", prefix) rather than capturing caller environment in a worker. This is a deliberate Linux-only transport constraint; the same trusted /usr/bin/curl, verified HTTPS policy, per-request limits, digest check, and no-follow reads remain. No arbitrary URL/TLS trust/proxy override.
- Existing disk-cache markers remain separate from Rust cache generations: native schema carries additional verification evidence. No migration of unverified Rust cache bytes. Public preview no-live default remains deliberate; --live-modrinth activates actual native transport. Use original backend if a capability is unproven.

## Actual proof

The actual compiled HTTP executable was exercised over TCP loopback. Delayed transport proof uses the exact production worker entry and a disposable synthetic transport that returns known authored JAR/metadata bytes with a 350-ms artificial delay and writes one unique start/end record per JAR transfer. No external network request or game run. It is not a benchmark of languages or live remote latency.

| Regression | Measured outcome |
|---|---|
| Original production canonical alias | 6/6 exact Rust status, Location, empty body and frame header incl. POST, HEAD, encoded query and trailing question mark |
| Unknown/foreign Host | no external redirect |
| Original localhost flags and safety | startup, SIGINT exit 0, nonloopback refused |
| Explicit private CF ingress | 30 units per valid visitor, new visitor separate, invalid value local, cache hits exempt |
| Same-key six parallel requests | 1 transfer, 1 miss, 5 hits; same returned report bytes |
| Eight distinct-key requests | 8 transfers, peak overlap exactly 4 |
| Static API while transfers pending | 0.338 ms observed, artificial transfer delay 350 ms |
| Concurrent report failure | 2 actual transfers with valid-but-wrong SHA-512, 422 twice, no stale error cache |
| First visitor disconnects midtransfer | subsequent visitor hits, 1 transfer |
| Active ordinary check during shutdown | response 200 completed, SIGTERM exit 0 |

Final native tests: 11/11 server, 37/37 network, selected pure VM build catalog 1/1; changed-file code lint zero findings, full workspace check, optimized executable built. Previous full real HTTP Rust differential rerun passes 11 JSON responses, five exact static assets, seven pages (excluding intentional preview notice/browser token), roadmap sections and fixture cache/rate/header/disk invalidation. Existing bounded synthetic live ready/stopped/digest/missing and cached report regression passed.

The local test evidence is in proof/concurrency-v3.json in the frozen integration handoff. Reproduce from the Blood workspace with trusted pinned toolchain/dependency cache:

    blood check
    blood test hopper.server --engine native
    blood test hopper.network --engine native
    blood build hopper.server.main --release -o /private/path/hopper-server-blood
    python3 server/build_concurrency_proof.py /private/path/hopper-server-proof /private/path/worker-audit
    python3 server/smoke_concurrency.py --blood /private/path/hopper-server-blood       --proof /private/path/hopper-server-proof --rust /private/path/original-hopper-server       --root /trusted/original/hopper --audit /private/path/worker-audit --out /private/path/new-work-results.json
    python3 server/smoke_phase3.py /private/path/hopper-server-blood /trusted/original/hopper --rust-server /private/path/original-hopper-server

Do not deploy the synthetic proof executable. The exact report worker checks are still limited by the existing native checker/network coverage. This work does not certify arbitrary original Java mods or remove the remaining explicit Rust compatibility path.
