# Trusted-local offline analysis export

The existing verified Java source autoporter consumes an analysis ZIP, the original JAR, an independently trusted original SHA-512, the source ZIP and its independently trusted SHA-512, and canonical publication/repository identity. This offline producer removes the need to fetch or hand-construct the analysis ZIP when those original inputs and an independently trusted local publication capture are already available.

## CLI

    mkdir -m 700 ./private-analysis
    hopper-network --export-local ./private-analysis analysis.zip library \
      original.jar TRUSTED_JAR_SHA512 source.zip TRUSTED_SOURCE_SHA512 \
      capture.json TRUSTED_CAPTURE_SHA512 horizon 2026-12-31 26.4.1

For Sunrise, use target sunrise, the selected build date (2026-12-02 for the pinned reference build), and exact publication game 26.3. Output is a private analysis ZIP, **not** a generated mod, not a stock SDK build, and not gameplay evidence.

All three SHA-512 digests must be obtained independently of the files being verified; hashing a file of untrusted origin and immediately considering that same hash trusted is not authentication. They are exact 128-character lowercase hexadecimal strings. The metadata capture is an explicit caller-supplied trust input: integrity verifies those captured bytes but does not establish who made the capture, whether it is truthful, or whether the remote version/ref currently exists. No remote registry, GitHub, Git refs or source fallback requests are made. Neither curl nor sha512sum is invoked by the local path: hashing uses the native Blood standard cryptographic implementation.

## Capture schema

The capture is one UTF-8 JSON document with schema 1, the canonical exact Modrinth publication project URL, the raw project object, the raw selected version object (not a list of plausible versions), and an explicit canonical source repository root/ref/license record:

    {
      "schema": 1,
      "modrinth_url": "https://modrinth.com/mod/your-exact-project-slug",
      "project": { "...": "raw official captured Modrinth project object" },
      "version": { "...": "raw official captured exact version object" },
      "source": {
        "repo": "https://github.com/owner/repository",
        "ref": { "name": "v1.0.0", "tag": true },
        "license": "MIT"
      }
    }

The example under proof/trusted-local-capture-example.json uses an authored synthetic fixture, not an actual registry publication. For a real input, retain the actual captured Modrinth project and version response fields and independently verify the original source repository/ref/digest and license. The project object must contain the actual project ID, matching slug/type/title, MIT license, GitHub source URL, loaders and game versions. The exact version must identify that same project ID, valid version ID/number, supported loader and game, and the selected primary JAR file with filename, CDN HTTPS URL, byte size and published SHA-512. More than one primary file is refused; the ordinary Hopper first-file rule applies only when no primary is named. Both original JAR/source archive need their own full canonical MIT notices, and the archive-declared license must agree with the capture. The source ref is explicitly a branch or tag, safely named, not a mutable default lookup.

The first local lane is intentionally strict: code-bearing, non-private MIT originals with MIT source, max 64 MiB per JAR/source/analysis ZIP (max 2 MiB captured JSON, 4096 archive entries), exact pinned target/game, safe portable archive entries, valid nested JSON with no duplicate keys, exact JAR metadata version/loader, and at least one existing selected source class. Additional unsupported source/classes/resources still prevent a complete certificate in the combined generator; static analysis is not itself the certificate. This workflow also accepts cross-file source inventories when the independent whole-source verifier supports the shape.

## Evidence and publication

- Static report/index schema and archive member names remain compatible with the existing independent complete-source generator. Existing remote report packing is unchanged.
- The report evidence is explicitly basis trusted_local_static_check, download_mode local_verified, zero successful remote range requests/bytes, sha512_verified true and port_verified false. Index note and README carry the source/capture digests and disclose local trust rather than remote publication verification.
- The local route never emits an external-JAR manifest: no live remote publication origin has been independently established. Existing resource selection/inspection and all root notices are retained.
- Original JAR, metadata and license are validated before reading the source ZIP. Archive inventory checks include ignored paths: traversal, DOS/alternate stream names, links/devices, duplicate/case-colliding entries, conflicting file/directory paths and multiple source ZIP roots are refused.
- Inputs are bounded regular-file reads that refuse final-component symlinks. Output must be in an existing mode-0700-style private directory and use a portable .zip leaf, not a path. The atomic publisher syncs a private 0600 staging file and uses a no-replace hard link; existing files are not overwritten. The summary reports cleanup and directory-sync status.
- The public typed function export_trusted_local in hopper.network needs only std.sys.Fs. It returns the verified hashes, canonical URLs, local basis, explicit remote_lookup false, and archive publication status; the unified CLI can use it directly without any network service.

This route is not evidence of a third-party license beyond the verifier's explicit scope. Never publish the private analysis archive or silently broaden the complete certificate.

## Verification

Blood 0.0.29: package check and native executable build passed; new trusted-local VM 4/4 and native 4/4; full native network suite 36/36 passed. Lint exit 0 (existing range advisory plus adjacent string parameters/manual search advice). The actual native CLI was executed with an intentionally unusable PATH for external tools. All eight original guard, modern key, multi-message key and cross-file tick fixture target cases produced local analysis ZIPs whose static checked projection, source index and selected source/license/resource bytes exactly matched actual earlier native loopback export, excluding the intentionally distinct provenance note and evidence. The actual certified native generator independently consumed all eight and emitted complete *restricted source candidates*. The 43 adversarial cases refused without publishing a candidate or overwriting a sentinel: wrong digest, duplicate/trailing/malformed capture, rehashed inconsistent project/version/loader/game/ref/license/file digest/size/origin, unsafe/missing source archive, source and input symlink, original license conflict, existing destination and unsafe/shared directory.

Saved evidence: proof/trusted-local-results.json. Reproduce the direct CLI + generator/tamper proof using proof/trusted_local_export.py and the actual synthetic fixture producer/analysis drivers in blood/qa/autoport and blood/qa/autoport-wave2. This proof does not require a public source or JAR download; public registry fields in its capture are synthetic fixture metadata and are clearly identified as such. SDK compilation and gameplay remain separate evidence.
