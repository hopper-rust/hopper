# Experimental immutable cache-only durable worker (Linux)

Default and custom/live library behavior remain the supervised one-shot worker; non-Linux remains one-shot. With immutable mappings, a caller can opt in explicitly on Linux. The worker keeps a bounded private parser process with a fingerprint-validated mapping snapshot and uses it only for known, verified full-metadata cache hits. All missing/integrity-invalid/effectful jobs fall back to the unchanged isolated one-shot path with the remaining per-job deadline. SHA-512 checks every complete cached source archive; no skipped scan or cached report.

To opt in, keep the library immutable for the worker run and calculate its identity with the helper from the project root (the child separately verifies every actual byte and rejects changed mappings on new generations):

```sh
FP=$(python3 scripts/immutable_library_fingerprint.py library)
export HOPPER_BLOOD_WORKER_IMMUTABLE_LIBRARY_SHA256="$FP"
# Run the ordinary native worker/survey driver with the same library.
```

One generation, one in-flight job, private staged report with matching generation and sequence, original remaining monotonic deadline, process-group abort/reap, no late final publication. Recycle after 32 jobs/512MiB/300s dispatch age; idle recycle at 20s parent or 30s child, Linux parent-death guard and hard 610s alarm. The successful acknowledgment boundary replaces individual process exit, comparable to the original persistent Rust worker; it is deliberately opt-in. Raw native code and files remain subject to existing trusted run policy. No claim of Windows/macOS durable support.

Full workspace check; snapshot1/1, digest/cache4/4, CLI49/49 native, 9/9 actual process integration (same PID 4/11, idle failure restart, wrong/mutated fingerprint refusal, 32-job recycle, exact cache-miss fallback, real supervisor SIGKILL and orphan cleanup, scaled 1.5s timeout returning124/no late report/restart). The production deadline is still 300s. Existing 6/6 protocol and 12/12 startup cases passed. C shim syntax check passed.

Actual direct worker only: original pinned Rust release, new compiled Blood default one-shot (same executable), new compiled Blood explicitly immutable opt-in. Five alternating paired samples per 4/11 admitted Ready fixtures, actual complete report/NDJSON/cache bytes exact, all selected verified hit mtimes refreshed, inherited kernel seccomp network denial and actual socket probe. Kernel ptrace unavailable; no claim of zero attempted network syscalls. Original Rust uses its native slim/FNV cache; Blood retains native full verified archives. Cache preparation is separate, no public metadata or download, no full survey.

| Jobs | Rust wall p50 / p95 | Default Blood wall p50 / p95 | Durable Blood wall p50 / p95 | Rust/Durable p50 | Rust / Durable peak individual child RSS p50 |
|---|---:|---:|---:|---:|---:|
| 4 | 705.51 / 1101.69 ms | 617.71 / 733.63 ms | 319.01 / 512.03 ms | 2.21x | 33172 / 42060 KiB |
| 11 | 840.20 / 880.22 ms | 1400.22 / 1486.83 ms | 313.06 / 421.75 ms | 2.68x | 33152 / 42112 KiB |

The 11-row wall target is met, including p95 <490ms, while peak individual child RAM remains higher than Rust. This is not aggregate simultaneous process RSS, a full survey result, or proof of arbitrary public-mod conversion. Continue eliminating allocations before the lower-RAM target.
