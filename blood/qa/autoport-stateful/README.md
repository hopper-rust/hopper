# Stateful Java 25 counter: exact source archive traces

This reproducible corpus covers **an authored synthetic** narrow profile: one Fabric
client initializer, one player-null-guarded END_CLIENT_TICK callback, a private static
integer initialized to zero, postfix increment, positive equality threshold, one or
three ordered literal chat messages, and reset to zero. Every original class is
compiled against the actual publisher Mojang/Fabric API receipts used by `../autoport-wave2`;
OpenJDK 25 emits classfile major 69. Java fixtures contain no recording classes or
external game source. Recording Java execution classpath is separate and uses doubles.

The native trusted-local exporter was run for all 14 independently compiled inputs
with synthetic, digest-pinned capture metadata. No network tool was available on PATH.
Versions: 26.4.1 Horizon, 26.3 Sunrise. Thresholds 1, 3, 127, 128, 32768 and
2147483647 exercise iconst, bipush, sipush and ldc constants, plus repeated literal
messages. Each two-version fixture had identical class/JAR/source bytes. See manifests,
export receipts and hashes in the checked-in result files.

The **actual raw generator output** was read from each source candidate archive without
changing `src/lib.rs`, included into a standalone harness, linked by Rust 1.99.1 against
the official signed native SDK slices (Horizon `b7fad5b4222906033b3a3621924169e9256b1eee`,
Sunrise `814d486a73389a36d02a4e5b1e04e43edd13a439`). Actual `hooks()` macro factories,
`install_parts` and `dispatch_client_tick_post` run against recording host methods.
The real registrar has exactly one subscribed tick hook and no key mappings. The
archive cert and license files are verified before use. Actual original JVM traces
are compared event-for-event including integer fields and ordered messages:

* Primary 6/6 packages: 298/298 events (45/53/51 events per game).
* Boundary 8/8 packages: 376/376 events (47 each).
* Total **14/14 exact, 674/674 trace events**.

The Java recorder deliberately clears its listener roster before a second initializer
object; the actual Rust SDK harness instead installs two test-only hook objects and
enables only one at a time, then exercises a late factory creation. The static integer
survives both transitions. This models **module/class static state under serial tick
execution** only, not a real in-game reload, concurrency or multi-window policy.
Java and Rust reflection/same-module changes that inject `MAX_VALUE` and threshold-1
are explicitly test-only instrumentation, not ordinary reachable states for a
positive equality/reset profile. Absent-player ticks preserve the injected state;
present ticks wrap signed 32-bit values exactly and hit each threshold/reset as expected.
The ordinary proof is recorded before instrumentation.

A supplemental run tried the actual publisher Fabric event implementation, with no
Fabric API doubles. The standalone classpath lacks Mojang's transitive Netty codec
class, causing `NoClassDefFoundError` before any event trace; the failed result is
preserved. Do not count it as real Fabric event-runtime validation. No game launch,
installation, signed distributed package, general gameplay equivalence or concurrency
claim is inferred from this corpus. Stock package tooling is a separate integration.

## Reproduce

Requires actual publisher API/JDK receipts and helper scripts from `../autoport-wave2`,
a built native `hopper-network`, official mapping library, raw generated candidate
archives and verified signed native SDK slices (not supplied here). Use fresh output
paths for each script. The caller owns all source/metadata/JAR digests.

```sh
python3 build_counter.py --api-root "$OFFICIAL_API" --jdk "$JDK25" --out "$WORK/fixtures"
python3 build_counter_boundaries.py --api-root "$OFFICIAL_API" --jdk "$JDK25" --out "$WORK/boundaries"
python3 export_counter.py --fixtures "$WORK/fixtures" --network "$NETWORK" --library "$LIBRARY" --out "$WORK/analyses"
python3 export_counter.py --fixtures "$WORK/boundaries" --network "$NETWORK" --library "$LIBRARY" --out "$WORK/analyses-boundaries"
# Generate the exact raw source candidate archives with autoport-source for each input.
python3 trace_counter.py --fixtures "$WORK/fixtures" --archives "$ARCHIVES" --rustc "$RUSTC" --horizon-slice "$HORIZON_SLICE" --sunrise-slice "$SUNRISE_SLICE" --out "$WORK/traces"
python3 trace_counter.py --fixtures "$WORK/boundaries" --cases counter-127 counter-128 counter-32768 counter-2147483647 --archives "$ARCHIVES" --rustc "$RUSTC" --horizon-slice "$HORIZON_SLICE" --sunrise-slice "$SUNRISE_SLICE" --out "$WORK/traces-boundaries"
```

All JSON receipts are historical outputs from the cited immutable local fixtures.
No original game/client bytecode, JDK, SDK, proprietary assets, generated binaries,
or third-party source archives are distributed by this overlay.
