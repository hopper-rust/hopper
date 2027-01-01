# Explicit offline source-candidate provenance

The source generator verifies original JAR and source ZIP digests itself;
the separately authorized local exporter verifies the captured metadata
digest supplied independently by the caller. A local analysis report is
not a live Modrinth or GitHub lookup.

For the exact trusted-local producer evidence shape, NOTICE-Port.txt
now appends an explicit offline origin marker, reported capture SHA-512,
the generator's capture-byte limitation, and no-live-lookup or publication
verification claim. The report note must agree exactly with verified source
digest, canonical reported capture hash, local download mode and zero range
requests/bytes. Inconsistent evidence refuses the complete route. The
trusted-local wrapper independently checks the exact reported capture
digest marker before stock SDK compilation. A raw generator call by itself
cannot independently attest the capture bytes it never receives.

Existing certificate fields and nine source archive entries are unchanged.
Actual eight offline candidate archives differ from historical remote only
in NOTICE-Port.txt, and all eight actual remote candidate bytes regenerate
exactly unchanged. Fourteen malformed/inconsistent evidence tests refuse
with no output. See proof/local-provenance-results.json and
proof/autoport_local_provenance.py. This is not a stock package or gameplay
claim.
