# Native Blood server data algorithms (phase 2)

This package ports the **pure** logic in Hopper's Rust server modules at upstream commit
`188929e16228e38e2281a41d85bcfc52fd59d6f8`:

| Rust source | Blood counterpart |
| --- | --- |
| `server/src/roadmap.rs` | `roadmap.blood`: parse sections, steps, paragraphs and checkbox lists; progress; escaped inline markup; exact page fragments and template filling. |
| `server/src/survey.rs` | `survey.blood`: load the survey, normalize queries and rank exact/prefix/other matches, stable ordering and result caps; prepare page lists and filter names against the current mapping library. |
| `core/src/library.rs` lookup semantics used by survey | `library_index.blood`: native known-name index from the `/api/library/full` JSON projection; class fallback for calls, exact method or missing whole-class fallback for mixins; aliases and current missing IDs. |
| `server/src/limit.rs` | `limit.blood`: 30 work events per visitor per rolling 600-second window, stale visitor cleanup after 10,000 entries, trusted proxy header normalization. |

Everything here runs locally; there is no listening HTTP server, external network request,
TLS implementation, authentication, or actual rate-limit middleware.

## Build and verification

Use the pinned Blood 0.0.29 release, with its bundled std-store and Clang/lld for native tests.
The package has no external Blood dependencies.

```sh
blood --frozen check server-data
blood --frozen test server-data --engine vm
blood --frozen test server-data --engine native
blood --frozen lint server-data
blood --frozen build hopper.server_data.main --release -o ./hopper-server-data
```

Run these from `blood/`. The executable is then `blood/hopper-server-data`; the CLI examples below assume the current directory is `blood/`.
Keep Blood's cache directory outside the checkout. The scoped tests run only this dependency-free package
(10/10 on both VM and native at this stage), without the workspace's Java parser C service.
In the foundations stage, the scoped lint reports two unwired-export warnings for
`library_entry_fields` and `prepare_survey`; the server integration uses both in a later stage.

The CLI exposes JSON diagnostic interfaces; it is not a public web server:

```sh
./hopper-server-data roadmap /path/to/hopper/ROADMAP.md
./hopper-server-data roadmap-fill /path/to/hopper/ROADMAP.md /path/to/hopper/server/static/roadmap.html
./hopper-server-data survey-find /path/to/hopper/survey/all/survey.json "mining NO cooldown"
./hopper-server-data survey-page-library /path/to/hopper/survey/all/survey.json library-full.json
./hopper-server-data survey-page /path/to/hopper/survey/all/survey.json known-index.json
./hopper-server-data limit events.json
./hopper-server-data limit-state events.json
./hopper-server-data limiter-client header.txt
```

- `roadmap` returns `{intro,menu,now,body}` strings, identical to the original Rust renderer on the tested fixtures.
- `roadmap-fill` returns the filled HTML as a JSON string.
- `survey-find` returns `{date,total,mods}` (20 rows maximum); malformed survey text returns an empty finder.
- `survey-page-library` takes the actual public library JSON format used by `/api/library/full`. Blood computes the known-name and missing-ID index itself. The JSON needs to be a valid upstream library snapshot, not arbitrary, unvalidated library definitions.
- `survey-page` instead accepts a precomputed `{"members":[...],"mixins":[...],"missing_ids":[...]}` known-name intersection. This is also useful for dependency injection and isolated tests.
- `limit` accepts a JSON list of `{"client":"visitor","now_ns":123}` monotonic timestamp events and returns allow/deny booleans. `limit-state` also reports the number of tracked visitors. The mutable data model is pure; a real concurrent server must serialize access or wrap it in a mutex.
- `limiter-client` normalizes a **trusted ingress** header value read from a local text file. Do not treat a client-controlled header as a trusted identity. The upstream server trusts Cloudflare only because its tunnel overwrites this header.

## Original Rust differential oracle

```sh
# Rust 1.101.0 used for the local oracle; set CARGO_HOME / CARGO_TARGET_DIR
# to the already-populated Hopper cache if appropriate.
python3 server-data/differential.py ./hopper-server-data /path/to/pinned/hopper --offline
```

The script builds a temporary Rust oracle that imports the original roadmap and survey files
directly from the provided checkout. It copies the original limiter text into a temporary
crate only to append a small adapter accessing the private deterministic `allow_at` test
seam. It does not change the upstream source or execute a network request. Cargo can download
missing dependency archives if you omit `--offline`.

**Actual results** (Linux x86_64, Blood 0.0.29 native compiler; Rust 1.101.0):
- Blood check success; **7/7 VM tests and 7/7 native tests**, zero lint findings, release binary compiled.
- Exact equality of the real ROADMAP.md's four rendered fragments, exact filled roadmap.html, and 50 seeded synthetic Markdown fixtures including links, HTML escaping and Unicode.
- Search results from the real 17,404-mod survey matched for 12 queries (exact, mixed case, multiword, empty, absent, non-ASCII, emoji and over-length).
- The entire real survey page object matched the original Rust page data both with the oracle-provided known intersection and with **Blood computing the index from full upstream library JSON**.
- The limiter matched a 1,033-event randomized trace, a 10,002-event threshold cleanup trace, and three trusted-header normalization inputs.

An initial differential exposed that Blood's `char_width` represents terminal display columns,
not UTF-8 byte length. The search implementation now uses `char_indices` for Unicode-scalar
truncation; regression tests pass. Search ties preserve source order using the original index
as the final sorting key. The JSON decoder normalizes optional zero counters to the upstream
omitted representation while preserving `loader:null`.

The survey now retains only the best 20 search ranks and best 300 ranks per page group in
a bounded max-heap, instead of sorting every matching row. It counts all matches, retains the
same rank/download/source-index key, and sorts the retained rows before output. Ranking
storage is O(K) and rank-selection time is O(N log K) rather than sorting O(N) retained
matches. This does not change the full survey scanning or title normalization work. A focused
native regression compares all retained rows with a full stable sort over 5,000 candidates
with ties and caps of zero, one, 20, 300 and above the candidate count. See the sibling
server's `smoke_survey_query.py` for actual HTTP-level differential coverage.

## Remaining integration and security boundaries

The original Rust server owns HTTP request parsing, trusted-proxy configuration, its
single-flight cache, Modrinth network calls and concurrency. To use this data layer in a
Blood server, load the survey and full library once from verified local sources, retain the
Finder and index across requests, then call these pure functions. Use synchronized limiter
state with a real monotonic clock; count only the upstream billable operations, not cache hits.
These modules do not implement those surrounding protocols or middleware.

The roadmap parser intentionally implements only the upstream Markdown subset (not a general
Markdown parser). It preserves upstream link behavior (`https://` or leading slash) and is
intended for the trusted roadmap file. Valid pinned fixtures match; all malformed/adversarial
inputs, Unicode version differences between runtimes, and extreme counter overflow cases have
not been exhaustively proven. Do not expose the diagnostic executable as a public service.
