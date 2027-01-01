# Typed compound-condition/else Java 25 fixture

An authored synthetic profile extends the static stateful fixture with an int local,
boolean short-circuit local, ordered `if`/`else`, and Java 32-bit addition/wrap:

```java
if (client.player == null) return;
int next = ticks + 1;
boolean reached = next >= 3 && next <= 5;
if (reached) {
    client.player.sendSystemMessage(Component.literal("Autoport typed"));
    ticks = 0;
} else {
    ticks = next;
}
```

The class-static int begins at zero. A second variant has three ordered literal
messages before reset. The exact sources and original classes are independently
compiled for 26.3 and 26.4.1 with official publisher Minecraft/Fabric API classpaths,
OpenJDK25 major 69, and match across game versions byte-for-byte. The exact JARs are
executed separately against ABI recording doubles; no fixture bundles those doubles.
The native trusted-local exporter processes all four cases with synthetic capture
metadata and caller-pinned digests; no network tools are present on PATH. Receipts
record original and source SHA-512, capture SHA-512, ZIP SHA and static scan.

The generated **actual raw candidate archives** are executed with `src/lib.rs`
unchanged, using Rust1.99.1 and official signed Horizon/Sunrise native SDKs. The
previous stateful harness exercises actual macro factories, registrar and dispatcher
with a recording host. Every original/target event is identical:

* 4/4 candidate source archives compiled and executed.
* 63/63 (one message) and 73/73 (three messages) per target, **272/272 events**.
* Java wrapping addition and Rust `wrapping_add` agree at explicitly injected MAX→MIN.
* Explicitly injected compound boundaries: next=2 false, 3 true, 5 true, 6 false.
* Ordinary absent-player, repeated thresholds, ordered messages/reset/else, second
  factory static-state retention all agree. The out-of-domain injected states and
  second test-only dispatcher remain labeled as in `../autoport-stateful`.

Compiler warnings report unused `mut` on emitted locals; no compile or runtime
errors. No general gameplay, ordering with unrelated mods, concurrency, installable
stock package, or actual Minecraft/Fabric runtime claim is inferred.

## Reproduce

Use verified official publisher API/JDK inputs and helper scripts from both earlier
QA directories, a native network exporter, mapping library, the actual generated raw
candidate archives and signed SDK slices. No downloaded API artifacts, original game
classes, generated binaries or source archives are bundled here.

```sh
python3 build_typed.py --api-root "$OFFICIAL_API" --jdk "$JDK25" --out "$WORK/fixtures"
python3 ../autoport-stateful/export_counter.py --fixtures "$WORK/fixtures" --network "$NETWORK" --library "$LIBRARY" --out "$WORK/analyses"
# Generate typed-horizon.hmod, typed-sunrise.smod, typed-multi-{horizon,sunrise}.
python3 trace_typed.py --fixtures "$WORK/fixtures" --archives "$ARCHIVES" --rustc "$RUSTC" --horizon-slice "$HORIZON_SLICE" --sunrise-slice "$SUNRISE_SLICE" --out "$WORK/traces"
```
