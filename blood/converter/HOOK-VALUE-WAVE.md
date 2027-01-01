# Listener values: original String methods, nested conditionals and unary minus

The native listener converter now recognizes five typed Java String operations on already-proven, non-null string values:

- `length()` counts UTF-16 code units, including surrogate pairs. It does not count UTF-8 bytes or Unicode scalar values.
- `trim()` strips code points at or below U+0020, not all Unicode whitespace. A result owns its bytes even when its receiver was temporary.
- `concat(String)` preserves argument order and allows a receiver or argument to be read again. `toString()` preserves the value without moving a live local.
- `replace(String, String)` handles exact nonempty literal targets, including repeated nonoverlapping matches. Unknown and empty targets are refused. An empty Java target can match between surrogate halves, unlike Rust's scalar-based empty-string replacement. The char overload is not admitted.

For a conditional expression, the parser now pairs each question mark with its own colon. The existing type, move, source size and nesting limits still apply. Both branches must be translatable, even when a known condition selects only one. Only the chosen Rust branch executes. Integer unary minus now negates int and long at their Java widths; minimum signed values wrap to themselves even with Rust overflow checks enabled.

These operations live in the shared hook conversion route, not in a per-fixture or per-mod rewrite. They do not add a game hook or claim full Java support. Arbitrary receivers, nullable strings, unproved branch effects, incompatible branch ownership, Java char replacement, and reference identity remain outside this batch.

## Reproduce

With Blood 0.0.29, a Java runtime with its source launcher, Rust, and an actual original Hopper executable compiled from the pinned repository:
```sh
cd blood
blood test converter -k 'hook value wave' --engine native --offline
blood build hopper.apps.converter.main --release -o /tmp/hopper-convert-values
python3 converter/hook_value_wave_proof.py \
  --blood /tmp/hopper-convert-values --rust-hopper /path/to/original/hopper
```
An optional `--baseline-blood /path/to/unmodified/convert` compares against the pre-patch native Blood converter. The oracle runs the real converter on full Java files, executes the original Java listener bodies in a minimal host, compiles and runs the emitted Horizon and Sunrise projections with Rust overflow checks, and compares observable chat transcripts. This is evidence for the tested value and control semantics, not an SDK build or gameplay claim. Original Hopper conversion counts and exact hook comparisons are reported separately from JVM runtime parity.
