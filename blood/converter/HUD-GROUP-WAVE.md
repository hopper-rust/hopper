# Callback grouping, declaration tidying and typed Graphics argument order

Three related original converter behaviors now run in the actual source-to-Rust HUD path rather than only as text helper candidates.

- **one_graphics:** the callback compiler records complete source-proven statement pieces. Each draw statement is wrapped in a scoped Graphics borrow; the original coalescing pass merges adjacent compatible blocks, including alternate callback graphics names. It cannot merge across a lexical declaration, TODO, an unrelated block, or a separate callback registration. The text helper conservatively refuses when a wrapper is incomplete or contains a top-level binding that could shadow another. Pose/clip stateful sequences remain one validated shared group and must balance; unknown shared effects retain the entire group as TODO.
- **tidy_once:** source-indexed local declarations using Graphics sizes are emitted as independent initializer scopes, retaining the local outside the borrow. Unused declarations and their dependent chains return to original Java TODO with exact translated-statement decrement. The usage scan excludes the selected declaration's own initializer, refuses ambiguous same-name declarations and never removes a malformed partial block. Reverse fixed-point tidying continues until rendered lines stabilize, not just until their number stabilizes. Existing mutable nested Text initializer behavior is preserved.
- **Writer::apart:** an already-proved static helper with a mutable Graphics parameter can accept explicit window/font size or clip-query scalar arguments. Evaluate all scalar arguments through the last read in original order before handing over the mutable Graphics borrow. Generated local names are collision-checked, and preceding String borrows are intentionally refused. Both callback and retained nested-class call sites use the same rule. Ordinary direct drawing methods use their own permitted receiver size reads. Arbitrary method/argument effects, general reordering, String lifetime repair and unknown receivers are not admitted.

## Actual results

Pinned native Blood 0.0.29 compiler and release build pass. Nineteen focused VM tests pass (8 new HUD group tests, 4 scope tests, 4 earlier owned HUD tests, original helper test and two existing postpass/typed Text tests). Prior width assertions now explicitly prove the independent initializer scope.

Five full source fixtures compared with actual original Hopper:
- Adjacent grouped drawing: 5/5 statements; two borrow groups separated by a lexical declaration.
- Dependent unused locals: both converters keep 2 of 4 converted and return the other two as Java TODO.
- Callback helper arguments and class helper arguments: previous Blood 0/1 each → 1/1 each, exactly original conversion counts.
- Two registrations: both retain two distinct callback blocks, 3/3 statements.

Both target Rust projections were compiled and executed with overflow checking using the original unchanged Graphics adapters and recording SDK doubles. All five original-vs-Blood traces matched for both targets. Original Java source-launch on OpenJDK matched complete read+draw transcripts for four full fixtures, and matched drawings for the unused-local fixture (Java still reads a deliberately retained unused source declaration). **21 drawing records per target** matched; read-order proof includes font:first → size → font:third and font:left → size → font:right. Five adversarial inputs remained inert TODO. Both pinned real official SDK source trees passed Cargo check on all five generated groups (10 source/target checks): Horizon b7fad5b4222906033b3a3621924169e9256b1eee and Sunrise 814d486a73389a36d02a4e5b1e04e43edd13a439, Rust 1.101.0. No game launch or package admission claimed.

Reproduce with the pinned Blood converter, original Hopper binary, Java, Rust and optional local official SDK source trees:

```sh
cd blood
blood test converter --offline --engine vm -k 'HUD group wave'
blood build hopper.apps.converter.main --release -o /tmp/hud-group-convert
python3 converter/hud_group_wave_proof.py --blood /tmp/hud-group-convert \
  --rust-hopper /path/to/original/hopper \
  --sdk-horizon /path/to/pinned/horizon --sdk-sunrise /path/to/pinned/sunrise
```

See hud-group-wave-proof.json for per-case counts, trace hashes, read order and guards. This is bounded source-level and generated-code runtime evidence, not general Graphics/Java semantic parity.
