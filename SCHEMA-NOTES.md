# Schema and manifest notes after the first external run (2026-11-30)

> Context: Konrad Gruszka's independent 12-case run matched all 12 outcomes and raised five below-outcome differences. This file records what is fixed here and what lives outside this repository.

## Fixed in this repository

- **MANIFEST.sha256**: regenerated over every file except itself, LF-normalised; 16/16 verify. Commit `fa0e48a`.

## Already stated in README (edition 2.1)

- **`payload_digest`**: excludes `reproducibility`, `attestation`, and (`case-11`/`case-12` only) `evaluator`; where `compared_state` is omitted it is hashed as `null` (`case-09`); `case-05` deliberately differs.
- **Decision rule**: silence is `rejected/deny` (case-08); an impossible comparison is `unresolved/defer` (case-09); `verdicts` is informational (case-01).

## Outside this repository

These belong to the packaged schema set, not to the case-only pack:

1. `schema/ucr-v0.4.schema.json` line 20 has `"const": "ucr/record/v0.3"`; the README ties v0.4 to `ucr/record/v0.4`. Applied literally, case-11/12 fail C1.
2. `reason_code` enum lacks `schema_mismatch`, `verdict_missing`, `private_state_reference`, `mandate_revoked`, `revocation_unchecked`, `revocation_unverified`.

Both are documentation/schema defects; neither changes the 12 outcomes. They must be fixed in the package that ships the schemas, not by editing case files.

## Boundary

This pack is 12 frozen vectors, not a conformance suite; no signatures, no date-format checks, no adoption claim.
