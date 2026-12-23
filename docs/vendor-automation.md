# Public vendor placement in CI

Ordinary push/PR CI restores locked files from explicit commit pins in
`vendor.lock.json`, verifies bytes with the shared `vendor_sync.py` tool, and
runs the existing Python test matrix against the verified snapshot. Existing
documentation-only change detection is retained.

`vendor.lock.json` is the only provenance record for vendored files (schema
`vendor-lock/1`). Each entry pins `repository`, full 40-hex `ref` and `commit`,
`source`, `destination`, Git `blob_sha`, and `sha256`. No per-file
`*.provenance.json` sidecars or local projection scripts are used.

The pinned shared stdlib tool is checked out from
`myon-bioinformatics/myon-bioinformatics` at commit
`1eda992aa6fa31a902e2c06428e53ab17e8fe3c1`. CI runs
`vendor_sync.py check --manifest vendor.lock.json` in the test matrix before the
suite, and `vendor-locked` `recreate`s the locked files from GitHub in parallel. Checkout credentials are not persisted; source acquisition uses
anonymous public Git.

Lock-derived evidence is staged with `vendor_stage.py` from the same parent
checkout. Artifacts retain `vendor-evidence.json` and copied
lock members; staging runs with `if: always()` and fails closed on missing or
modified bytes.

## Enrolled GHI

`vendor/gh_identity.py` and `vendor/gh_identity-LICENSE` are locked to reviewed
GHI commit `c6b52a29d8cd1dce0ebe0c4288cd16b0e4b84b96`. Their exact source and
LICENSE bytes remain protected by `.gitattributes` `-text` entries. GHI is
enrolled in the allowlist without becoming an `ascii_artist.py` runtime
dependency.

The primary Python matrix and the independent `vendor-locked` job verify
locked bytes; the matrix uses the actual repository diagnostics and JUnit importer.
The standalone `python -S` metadata equivalence test exercises the real
provider CLI; there is no separate capability-presence smoke command.

ALM agents can reproduce verification in a disposable checkout:

```bash
set -euo pipefail
git clone https://github.com/myon-bioinformatics/myon-bioinformatics.git .vendor-sync-tools
git -C .vendor-sync-tools checkout --detach 1eda992aa6fa31a902e2c06428e53ab17e8fe3c1
python -S .vendor-sync-tools/tools/vendor_sync.py check --manifest vendor.lock.json
python -S .vendor-sync-tools/tools/vendor_sync.py materialize --manifest vendor.lock.json
python -S .vendor-sync-tools/tools/vendor_sync.py check --manifest vendor.lock.json
```

Run the existing Python suite with its test-only dependencies after verification.

## What a green run covers

The primary Python job checks the checked-in vendor copies against the lock and tests
them, starting right after change detection. The
separate `vendor-locked` job regenerates the checked-in baseline from GitHub: verify,
materialize, verify again. Those are the lock's bytes, the ones the primary job already
runs the suite on, so the baseline does not repeat it. Locked evidence uses a
`locked-` artifact prefix.

Pages/Docker continue shipping checked-in bytes; no source is written back to
main.
