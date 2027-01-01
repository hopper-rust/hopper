# Class conversion function-level evidence

This ledger maps upstream function locations to concrete Blood counterpart locations and executable proof files. It is not a function-completeness percentage or a claim of line-by-line equivalence. Each bounded behavior row has explicit limits; unknown/private helper roles remain unclaimed.

## Counts

- bounded_behavior: 159
- not_demonstrated: 21
- not_ported: 14
- retained_rust_exact_helper: 6

Statuses: bounded_behavior = a specific supported behavior has a named Blood counterpart and checked fixture set; retained_rust_exact_helper = exact original Rust Kept helper used by generated Rust differential, not Blood ported code; not_ported = deliberate unsupported family; not_demonstrated = no direct evidence claim.

The JSON and TSV files contain individual upstream source line locations, Blood counterpart lines, fixture report names and limitations for all scanned functions in classes.rs, classes/writer.rs, classes/game.rs, classes/kept.rs and classes/kept.txt. Hashes identify the source files used. Unit and differential evidence are cumulative: a linked report proves the stated subset, not all branches.

Integration: use classes-function-evidence.json or .tsv for the larger upstream ledger. Record bounded_behavior as a partial implemented subset, not full parity. Do not close not_demonstrated rows merely because their source file includes converted behavior.
