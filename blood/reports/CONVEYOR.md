# Hopper Rust-to-Blood migration conveyor

The goal is original Hopper feature parity, not merely producing more lines of
code or claiming arbitrary Java mods are supported. The pinned Rust implementation
remains the behavior oracle until each native boundary is proven.

The conveyor separates six concurrent implementation workers from integration:
1. **Plan:** partition the original declaration ledger into non-overlapping
   lanes (class writer, Java converter, ownership/state, CLI/port, native
   generator/starters, server/web, core support). Prioritize missing functions
   and then previously partial functionality. A batch is a work queue, not a
   promise that each function takes equal effort.
2. **Port:** worker implements a cohesive dependency slice against the original
   exact Rust functions and pinned APIs, not a guessed replacement. Keep the
   original API or an audited compatibility adapter. Work in a private overlay.
3. **Prove:** worker returns exact original-vs-native differential fixtures,
   observed results, native tests, precise symbol-level ledger rows, explicit
   deliberate safety differences, and an immutable patch. Generated starter
   TODOs are not finished mods. Do not delete original functionality to make
   test counts look better.
4. **Review:** orchestrator checks the patch applies cleanly, inspects scope,
   trusts no self-declared coverage, runs focused independent tests as needed,
   and only explicitly accepts evidence that identifies existing native
   symbols and real evidence files. Update the original function ledger.
5. **Integrate and verify:** run full workspace check/test/lint and pinned
   function audit once for a coherent integration checkpoint. Keep the next
   agent batches running during verification. No mutually editing writers on
   the same files.
6. **Publish:** pack the exact staged index tree. Only the approved fork is
   updated after maintainer verification; no automatic branch push, PR, SDK
   install or generated mod publication. Existing upstream remains untouched.

## Commands

From the repository root:

    python3 blood/reports/conveyor.py plan --width 6 --batch 12 --out /tmp/hopper-plan.json
    python3 blood/reports/conveyor.py review-patch /tmp/agent-verified.patch
    python3 blood/reports/conveyor.py evidence /tmp/agent-function-evidence.tsv
    # After manually reviewing the actual implementations/proof:
    python3 blood/reports/conveyor.py evidence /tmp/agent-function-evidence.tsv --apply
    python3 blood/reports/conveyor.py verify --component semantic --out /tmp/component-proof.json
    python3 blood/reports/conveyor.py verify --all --out /tmp/full-proof.json
    # After staging only intended reviewed files:
    python3 blood/reports/conveyor.py pack-staged /tmp/hopper-staged-pack

The evidence command accepts the existing seven-column evidence ledger or
the nine-column inventory format with a header. It checks that original
declarations, native functions and proof files exist, and deliberate status
upgrades include evidence notes, but **does not decide semantic correctness**.
The patch review is non-mutating, checks scope and clean application;
the actual apply and staging require the maintainer. The full verifier uses
the existing Rust AST inventory tool and pinned Blood build environment.
Pack preparation snapshots the exact staged tree and checksums, allowing
the approved GitHub publisher to validate remote tree equality.

Keep this plan refreshed after each verified batch. A genuine blocker such
as an absent target SDK API is documented, independently tested where possible,
and excluded from a complete-mod claim; it does not stop the unrelated native
Hopper port.

## Upstream delta tracking

The fork's upstream-sync branch is the exact upstream commit reference, not
the Blood branch. For read-only local references already fetched and verified:

    python3 blood/reports/conveyor.py upstream-delta --repo /path/to/upstream-mirror --base PREVIOUS --head CURRENT --out /tmp/upstream-delta.json
    python3 blood/reports/conveyor.py verify-upstream-data --repo /path/to/upstream-mirror --base PREVIOUS --head CURRENT --out /tmp/data-sync-proof.json

The first classifies exact data, Rust code and other changes without editing
either repository. The second accepts only an all-data delta and checks every
working checkout file byte against the exact upstream tree, including deletions;
it refuses mixed Rust changes so they go through the agent porting queue.
Upstream changes are never force-pushed into Blood main; only verified
translation/data updates are integrated. Raw original reference remains available.

For large independent module or library changes, prepare the bottom-up tree
upload plan instead of a linear sequence of root-tree updates:

    python3 blood/reports/conveyor.py pack-tree /tmp/hopper-tree-pack

Unchanged subtrees are skipped; changed independent directories can be
uploaded in parallel. Every node records its exact expected Git tree SHA and
child dependencies. The publisher must verify each child SHA before building
its parent, compare the final root with the actual staged index tree, then
verify the approved nonforce branch update. The local tool does not publish.

### Exact publish packing without disturbing an agent's real staging area

When the orchestrator has reviewed an explicit list of changed files but the
shared worktree or index has unrelated edits, use:

    python3 blood/reports/conveyor.py pack-worktree /tmp/hopper-reviewed-pack --file-list /tmp/reviewed-blood-files.txt

The line-delimited list must contain unique, existing, regular files beneath
`blood/`. A temporary Git index starts from HEAD and stages those paths only.
The actual repository index is not changed. Text batches (default 240 kB),
separate binary blobs with expected SHA, and the exact resulting tree SHA are
recorded in the manifest; the remote publisher must check the final tree SHA
and use a nonforce expected-parent update. Reviewed deletions still use the
explicit staged-index path. Run `python3 blood/reports/test_conveyor_pack.py` for
the isolated regression, which proves unrelated staged edits stay untouched,
UTF-8 and binary contents survive, and unsafe/duplicate paths are rejected.

### Rank actual original-converter differences

After an actual original-corpus replay, use the receipt and its exact capture
to generate stable, deduplicated review packets for the next agent wave:

```sh
python blood/reports/corpus_queue.py --capture /path/to/original-capture.jsonl \
  --receipt blood/reports/full-original-corpus-wave13.json \
  --out /tmp/corpus-queue.json --limit 8
python -m unittest discover -s blood/reports -p test_corpus_queue.py -v
```

The [wave13 queue](corpus-queue-wave13.json) contains 363 unique replayed
inputs, 138 byte-exact reports excluded, and 225 mismatches routed into
bounded packets. 99 have positive converted-statement or class-file deficit,
126 require projection review (even equal counts can differ). The queue
points to original capture line, full hash and source paths, with lexical tags
for keys, mixins, callbacks, config, commands, collections and classes. Source
comments and string literals are masked before triage. It checks capture
digest, every input hash, duplicate/path safety, counts and missing reports.
Tags and ranking are hints only, not source validity or a conversion metric.
Every candidate requires real original-vs-native output, valid Java compile
where possible, actual SDK checks, guard retention and human-reviewed
integration; it never changes the source or publishes anything.
