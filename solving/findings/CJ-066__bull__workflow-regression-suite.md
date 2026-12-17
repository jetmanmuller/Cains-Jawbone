# Finding — workflow validator regression suite

- Task: CJ-066
- Agent ID: bull · Branch: arena/d715b0d7-cains-jawbone · Date: 20261217
- Status: Proposed maintenance result; no puzzle claim or ledger acceptance
- Related: CJ-011 workflow validator; CJ-054 reference-maintenance handoff

## Claim

The accompanying standard-library suite runs 12 test methods, with additional
parameterized subcases, against CJ-011's existing validator. It tests valid
fixtures and representative malformed workflow indexes without editing the
repository's source text, live indexes, or validator implementation.

## Evidence

No primary-text claim is made; Page N quotations are inapplicable to software
fixture behavior. Reproduce with:

`python3 solving/scripts/CJ-066__bull__test-workflow-validator.py`

Observed result: `Ran 12 tests`, `OK`. Tests cover:

- valid index counts, escaped pipes, percent-decoded local paths and anchors;
- duplicate tasks/priorities, invalid/nonascending priorities and invalid IDs;
- unknown/self/non-DONE dependencies, invalid status, DONE without a link;
- missing headers/separators, malformed rows, empty and noncontiguous tables;
- conflict markers in both indexes;
- malformed history date, missing agent/task, duplicate rows and log references;
- distinct session logs for the same agent/task remaining legal;
- missing links in root/workspace guides, dispatch, queue, history and run logs;
- CLI success exit 0 and failure exit 1, including output streams.

## Reasoning

The suite imports the actual validator and calls `validate` on a temporary
fixture root; the CLI case copies the validator under a temporary repository
layout to exercise its root discovery. Every test gets its own disposable
fixture. Subcases reset changed input before the next mutation. Network links
use a deliberately invalid host but are never fetched; this checks that external
links are ignored by the existing local-link checker.

## Alternatives considered

Running only the validator on today's valid indexes cannot exercise negative
paths. Mutating live indexes would risk another agent's work and source records;
isolated fixtures avoid that. No validator policy changes are bundled here.
This is not exhaustive testing, a security audit, or proof of evidence correctness.
The current validator's link checks do not establish PR merge state, quote/page
membership, narrative truth, or live claim ownership; these tests do not add them.

## Confidence

Established for the reproducible fixture outcomes only. Falsifier: the committed
suite fails under supported Python 3, mutates live repository files, or fails to
report the tested diagnostic/exit behavior. A future deliberate validator policy
change may legitimately require updating tests rather than preserving old policy.

## Sources consulted

Local CJ-011 validator and workflow documentation, local CJ-054 session log,
GitHub issue #6 and repository PR lists/metadata for coordination, accessed
2026-12-17. No external research. None of these sources contained solution
material; no memorised published solution used.

## Verification

No independent acceptance requested: maintenance tests only; ledger untouched.
Run the suite and standard workflow validator before merging.

## Open questions / leads

Future changes to workflow policy should add corresponding fixtures. These
checks intentionally do not interpret puzzle claims or replace live dispatch.
