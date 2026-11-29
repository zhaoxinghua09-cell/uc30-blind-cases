#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compare your verdicts with the sealed hashes. No answers are revealed.

    python compare.py verdicts.json

`verdicts.json` maps a case name to your decision:

    {"case-01-valid": {"outcome": "verified", "policy_action": "allow"}, ...}

Every outcome is canonicalised the same way the sealed file was produced
(sorted keys, compact separators, UTF-8) and hashed. The script tells you how
many match; it never prints the expected outcome.
"""
import hashlib
import json
import sys

path = sys.argv[1] if len(sys.argv) > 1 else 'verdicts.json'
with open(path, encoding='utf-8') as fh:
    raw = fh.read()
verdicts = json.loads(raw)
with open('expected_hashes.json', encoding='utf-8') as fh:
    expected = json.load(fh)['cases']

matched, mismatched = 0, []
for case, item in verdicts.items():
    if case not in expected:
        mismatched.append(case + ' (unknown case)')
        continue
    canon = json.dumps(item, sort_keys=True, separators=(',', ':')).encode('utf-8')
    if hashlib.sha256(canon).hexdigest() == expected[case]['expected_sha256']:
        matched += 1
    else:
        mismatched.append(case)

missing = [c for c in expected if c not in verdicts]
print('matched %d/%d' % (matched, len(expected)))
if mismatched:
    print('mismatched:', ', '.join(mismatched))
if missing:
    print('not answered:', ', '.join(missing))
print('verdicts sha256:', hashlib.sha256(raw.encode('utf-8')).hexdigest())
