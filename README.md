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

## Decision rule (edition 2, 2026-11-29)

Two readings of edition 1 disagreed on case-08 and case-09. The pack now states the rule instead of leaving it to be inferred:

1. **Silence is not a result.** If the record omits a check the case set requires, the record asserted completeness by omission; the outcome is `rejected`, policy `deny`. (case-08)
2. **A comparison that cannot be made is not a failure.** If there is no `compared_state`, or `current_state` is null, the outcome is `unresolved`, policy `defer`. (case-09)
3. The `verdicts` array is informational. A producer's `not_evaluated` entries do not by themselves make a record unresolved — the outcome is decided by the record's substance (mandate validity, evidence, compared state, delegation). Where the substance supports the claim, the record is `verified`; a record whose state cannot be compared is `unresolved`. (Corrected in edition 2.1: the first wording said the opposite and contradicted case-01, which was pointed out by the first external runner.)

Edition 1's answers for case-08 (unresolved) and case-09 (rejected) are superseded; its hashes remain in git history. Konrad Gruszka's first-edition run (10/12, mismatching exactly where this rule now decides) is published unchanged in our external receipts.

Edition 2.1 (2026-11-29): rule 3 corrected as above; expected hashes unchanged, so edition-2 hashes still apply.

### What "substance" means (edition 2.2)

Rule 3 above is only usable if the checks are named. These are the ones the twelve vectors exercise; the precedence is **rejected > unresolved > verified**:

| Substance check | Field it reads | Outcome |
|---|---|---|
| Unsupported record version | `record.schema` not `ucr/record/v0.3` or `v0.4` | rejected |
| Digest is not a digest | `record.artefact.hash` not `sha256:<16-64 hex>` | rejected |
| Mandate revoked | `record.mandate.revocation.status == "revoked"` | rejected |
| Delegation exceeds the mandate | `delegation[].scope.device_family` or `artefact_types` outside `mandate.scope` | rejected |
| Evidence item outside the index | an evidence entry without `timestamped` | rejected |
| Private state leaked | an evidence entry carrying `file_path` / `local_path` / `path` | rejected |
| Silence | a required check absent from `verdicts` | rejected |
| Evidence too weak | an evidence entry with `reproducible` or `timestamped` false | unresolved |
| Comparison is stale | `current_state.procedure`/`revision` differ from `compared_state` | unresolved |
| Revocation not checked | `v0.4` record whose `C8_revocation_checked` is not `pass` | unresolved |
| No comparison possible | no `compared_state`, or `current_state` null | unresolved |
| Otherwise | — | verified |

`tools/audit_blind_rules.py` in the FG-TIDA pack implements exactly this table and reports **0 mismatches of 12** against the published hashes. If you find a case where the table and a vector disagree, that is a defect in this README, not in your reading — the first external runner found one such contradiction, which is why rule 3 exists in this form.
