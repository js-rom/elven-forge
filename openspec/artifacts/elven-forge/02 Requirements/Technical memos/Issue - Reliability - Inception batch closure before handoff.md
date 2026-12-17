# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Inception batch closure before handoff. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Inception batch closure before handoff

## Solution Summary

`closeInception` runs only after every approved artifact of the inception batch is persisted and
`verifyBatch` returns `batchComplete=true`. An incomplete batch keeps the failed artifact in `approved`,
writes an `incompleteBatch` journal entry, reports `pendingArtifacts` and blocks the handoff until retry
persists the pending artifacts.

## Factors

- Inception persists its approved artifacts as an automatic batch before the handoff.
- Files in git have no transaction manager; idempotent per-artifact retry converges.
- A phase handoff with approved-but-unpersisted artifacts would lose work silently.
- The journal is the append-only evidence for the iteration.

## Solution

The batch persistence operation resolves each artifact path from the active schema, writes files,
records a journal entry; then `verifyBatch(approvedArtifacts, persistedArtifacts)` compares approved and
persisted sets. Only `batchComplete=true` allows `closeInception`; otherwise the batch result reports
pending artifacts and retry only writes those. The behavior is constrained by I12 and I28 and implemented
by AD-012, reusing AD-004.

## Motivation

Inception is the first handoff to elaboration; an incomplete batch would seed later steps with missing
artifacts. Explicit batch verification keeps the handoff honest and leaves an auditable journal trail.

## Unresolved Issues

- Strict all-or-nothing batch atomicity remains EP-006.
- Aggregate persisted hash in batch mode remains EP-004.

## Alternatives Considered

- Close inception with warnings for missing artifacts: rejected because the handoff would rely on incomplete memory.
- Implicit close on the last approval: rejected because approval and persistence are separate acts.
- Retry the whole batch blindly: rejected because idempotent retry should touch only pending artifacts.
