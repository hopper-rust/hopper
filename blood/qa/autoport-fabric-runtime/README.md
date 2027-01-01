# Actual publisher Fabric registry and Minecraft text supplement

This follow-up resolves the missing-transitive-class failure documented in the earlier
stateful QA. The exact official Mojang 26.3 and 26.4.1 version metadata SHA1 was checked,
then the 24 specified small Java dependency artifacts (Netty base, buffer, etc., JOML,
authlib, Commons IO/Lang) were obtained at their publisher SHA1 and size. No native
libraries or game launch. The script uses actual Fabric lifecycle/EventFactory and
actual Mojang Component/MutableComponent classes, **only Minecraft and LocalPlayer
host boundary doubles** to supply presence and record chat. No Fabric or text stubs.

The unchanged six primary original class JARs from `../autoport-stateful` registered
with the actual `END_CLIENT_TICK` event and invoked its actual invoker. All six ordinary
trace prefixes matched their separately recorded exact JVM traces **6/6**. The actual
renderer/player internals, game loop and runtime lifecycle are still not launched or
claimed. Second-factory resets and injected states were intentionally excluded from
this supplement. The SLF4J no-provider warning is expected; runtime exit zero.

The prior missing dependency experiments remain historical failures, not tests counted
as success. Reproduce with verified actual publisher APIs and separate extra-dependency
files described by `mojang-extra-deps-receipts.json` (copy it as `receipts.json` into a
private directory containing `{26.3,26.4.1}/<file>` for every receipt). No dependency
binary is included.

```sh
python3 fabric_event_trace_deps.py --fixtures "$COUNTER_FIXTURES" --jdk "$JDK25" --api-root "$OFFICIAL_API" --extra-deps "$EXTRA_DEPS" --out "$WORK/actual-fabric"
```
