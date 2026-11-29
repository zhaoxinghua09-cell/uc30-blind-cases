# UC30 revocation / cascade case set — blind edition (2026-11-29)

Twelve frozen cases about one question: when a parent's status must be resolved before a descendant is used, what does a verifier record — and who carries the proof when the cascade cannot be completed?

## What is in this directory

- `case-01-valid.json` … `case-12-revocation-unchecked.json` — the cases. Each file has `record` and `current_state`, **no expected outcome**.
- `expected_hashes.json` — SHA-256 of the canonical JSON of each expected outcome. The answers themselves are **not** here; this lets you commit a verdict before anyone shows you the answers.
- `MANIFEST.sha256` — hashes of every file above (itself excluded).

## How to run it

1. Read `case-*.json`, decide `outcome` (`verified` / `rejected` / `unresolved`) and `policy_action` (`allow` / `deny` / `defer`) for each case, and write them to `verdicts.json`.
2. Record the SHA-256 of your `verdicts.json` and the time, before reading `expected_hashes.json`.
3. Only then compute the canonical JSON of your expected outcome per case (`json.dumps(sort_keys=True, separators=(',',':'))`, UTF-8) and compare with `expected_hashes.json`.

If you publish your run, please state: which cases you treated as blind, whether you had seen any answer before committing, and the timestamp of the commit. A run that reports 12/12 without those three is a harness check, not a conformance result — that is the point of the case set, not a formality.

## What this set does not claim

- No signatures or envelopes in the cases; signature verification is out of scope here.
- No date-format checks.
- Twelve cases are not a conformance suite; they are a fixture for a specific disagreement (issuer-side vs relying-party duty).

Correspondence: Xinghua Zhao.

## Conventions this pack must state, and now does

- `MANIFEST.sha256`: SHA-256 over every file in the pack except itself, **LF line endings** so `sha256sum -c` works on Linux.
- `payload_digest`: SHA-256 over the canonical payload of the record — every field **except** `reproducibility`, `attestation`, and (`case-11`, `case-12` only) `evaluator`. Where a record omits `compared_state`, the digest is computed with it as `null` (`case-09`); `case-05` carries a digest that deliberately differs, as its name says.
- `verdicts.json` keys are the file stem without `.json` (`case-01-valid`, ...), which is what `compare.py` compares.
